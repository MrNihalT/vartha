use crate::{
    Result, VerifiedModel,
    domain::{Backend, DecodeOptions, Segment, decode_native_text},
};
use std::{
    path::Path,
    time::{Duration, Instant},
};
use whisper_rs::{FullParams, SamplingStrategy, WhisperContext, WhisperContextParameters};

pub struct AudioBuffer {
    samples: Vec<f32>,
    pub duration_ms: u64,
}

impl AudioBuffer {
    /// Strict normalized format for the feasibility comparison. No lossy resampler.
    pub fn read_wav(path: &Path) -> Result<Self> {
        let mut reader = hound::WavReader::open(path)?;
        let spec = reader.spec();
        if spec.channels != 1
            || spec.sample_rate != 16000
            || spec.bits_per_sample != 16
            || spec.sample_format != hound::SampleFormat::Int
        {
            return Err(
                "expected 16 kHz mono PCM16 WAV; prepare a separate normalized copy".into(),
            );
        }
        // A bounded PoC is not yet a long-conversation streaming implementation.
        if reader.len() == 0 || u64::from(reader.len()) > 16000 * 60 * 10 {
            return Err("audio must be nonempty and at most 10 minutes for this PoC".into());
        }
        let samples = reader
            .samples::<i16>()
            .map(|sample| sample.map(|n| f32::from(n) / 32768.0))
            .collect::<std::result::Result<Vec<_>, _>>()?;
        let duration_ms = samples.len() as u64 * 1000 / 16000;
        if duration_ms == 0 {
            return Err("audio is shorter than one millisecond".into());
        }
        Ok(Self {
            samples,
            duration_ms,
        })
    }
}

pub struct WhisperEngine {
    context: WhisperContext,
    pub load_time: Duration,
    pub requested_backend: Backend,
}

pub struct DecodeResult {
    pub segments: Vec<Segment>,
    pub decode_time: Duration,
    pub detected_language_id: i32,
    pub detected_language: Option<&'static str>,
    pub transcript_text: String,
    pub transcript_had_invalid_utf8: bool,
    pub text_encoding_warnings: Vec<(usize, usize, String)>,
    pub rejected_segments: Vec<RejectedSegment>,
}

pub struct RejectedSegment {
    pub native_index: usize,
    pub raw_start_cs: i64,
    pub raw_end_cs: i64,
    pub text: String,
    pub reason: String,
}

impl WhisperEngine {
    pub fn load(model: &VerifiedModel, backend: Backend) -> Result<Self> {
        if backend == Backend::Metal && !cfg!(all(target_os = "macos", feature = "metal")) {
            return Err(
                "Metal requires a macOS build with the metal feature; actual device execution still needs verification"
                    .into(),
            );
        }
        let started = Instant::now();
        let mut parameters = WhisperContextParameters::default();
        parameters.use_gpu(backend == Backend::Metal);
        parameters.flash_attn(false);
        let path = model
            .path
            .to_str()
            .ok_or("model path is not valid Unicode")?;
        let context = WhisperContext::new_with_params(path, parameters)?;
        Ok(Self {
            context,
            load_time: started.elapsed(),
            requested_backend: backend,
        })
    }

    pub fn transcribe(&self, audio: &AudioBuffer, options: DecodeOptions) -> Result<DecodeResult> {
        let options = options.validate()?;
        let started = Instant::now();
        let mut state = self.context.create_state()?;
        let mut parameters = FullParams::new(SamplingStrategy::Greedy { best_of: 1 });
        parameters.set_n_threads(i32::from(options.threads));
        parameters.set_language(options.language.code());
        parameters.set_translate(false);
        parameters.set_no_context(true);
        parameters.set_no_timestamps(false);
        parameters.set_temperature(0.0);
        parameters.set_temperature_inc(0.0);
        parameters.set_print_progress(false);
        parameters.set_print_realtime(false);
        parameters.set_print_timestamps(false);
        parameters.set_print_special(false);
        state.full(parameters, &audio.samples)?;
        let mut segments = Vec::new();
        let mut all_native_bytes = Vec::new();
        let mut text_encoding_warnings = Vec::new();
        let mut rejected_segments = Vec::new();
        for (native_index, native) in state.as_iter().enumerate() {
            let bytes = native.to_bytes()?;
            all_native_bytes.extend_from_slice(bytes);
            let (text, invalid_at) = decode_native_text(bytes);
            if let Some(offset) = invalid_at {
                text_encoding_warnings.push((
                    native_index,
                    offset,
                    bytes.iter().map(|byte| format!("{byte:02x}")).collect(),
                ));
            }
            let checked = Segment::from_centiseconds(
                native.start_timestamp(),
                native.end_timestamp(),
                audio.duration_ms,
                text.clone(),
            )
            .and_then(|segment| {
                if segments
                    .last()
                    .is_some_and(|last: &Segment| last.start_ms > segment.start_ms)
                {
                    Err("nonmonotonic native segment starts".into())
                } else {
                    Ok(segment)
                }
            });
            match checked {
                Ok(segment) => segments.push(segment),
                Err(reason) => rejected_segments.push(RejectedSegment {
                    native_index,
                    raw_start_cs: native.start_timestamp(),
                    raw_end_cs: native.end_timestamp(),
                    text,
                    reason,
                }),
            }
        }
        let (transcript_text, transcript_invalid_at) = decode_native_text(&all_native_bytes);
        let detected_language_id = state.full_lang_id_from_state();
        Ok(DecodeResult {
            segments,
            decode_time: started.elapsed(),
            detected_language_id,
            detected_language: whisper_rs::get_lang_str(detected_language_id),
            transcript_text,
            transcript_had_invalid_utf8: transcript_invalid_at.is_some(),
            text_encoding_warnings,
            rejected_segments,
        })
    }
}
