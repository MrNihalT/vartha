use serde_json::json;
use std::{
    collections::BTreeMap,
    io::{self, Write},
    path::Path,
    time::Instant,
};
use vartha_asr::{
    AudioBuffer, VerifiedModel, WHISPER_CPP_VERSION, WhisperEngine,
    domain::{Backend, DecodeOptions, Language},
};

const USAGE: &str = "vartha-asr --model small|large-v3-turbo-q5_0|small-manglish --model-path FILE --audio PCM16_WAV [--backend cpu|metal] [--language auto|en|ml] [--threads 4] [--timing native|windows]";

fn main() {
    if let Err(error) = run() {
        eprintln!("vartha-asr failed: {error}");
        std::process::exit(1);
    }
}

fn run() -> vartha_asr::Result<()> {
    let mut arguments = std::env::args().skip(1);
    let mut values = BTreeMap::new();
    while let Some(key) = arguments.next() {
        if key == "--help" {
            println!("{USAGE}");
            return Ok(());
        }
        if ![
            "--model",
            "--model-path",
            "--audio",
            "--backend",
            "--language",
            "--threads",
            "--timing",
        ]
        .contains(&key.as_str())
        {
            return Err(format!("unknown argument; {USAGE}").into());
        }
        let value = arguments.next().ok_or(USAGE)?;
        if values.insert(key, value).is_some() {
            return Err("duplicate argument".into());
        }
    }
    let required = |key: &str| values.get(key).map(String::as_str).ok_or(USAGE);
    let model_id = required("--model")?;
    let model_path = Path::new(required("--model-path")?);
    let audio_path = Path::new(required("--audio")?);
    let backend_text = values.get("--backend").map_or("cpu", String::as_str);
    let backend = Backend::parse(backend_text)?;
    let language_text = values.get("--language").map_or("auto", String::as_str);
    let options = DecodeOptions {
        threads: values
            .get("--threads")
            .map_or("4", String::as_str)
            .parse()?,
        language: Language::parse(language_text)?,
    }
    .validate()?;
    let total = Instant::now();
    let model = VerifiedModel::open(model_id, model_path)?;
    let verification_ms = total.elapsed().as_secs_f64() * 1000.0;
    let audio = AudioBuffer::read_wav(audio_path)?;
    let engine = WhisperEngine::load(&model, backend)?;
    let timing = values.get("--timing").map_or("native", String::as_str);
    if timing == "windows" {
        let result = engine.transcribe_windows(&audio, options)?;
        let windows = result.windows;
        let retries: Vec<_> = result
            .retries
            .iter()
            .map(|w| {
                json!({
                    "start_ms": w.start_ms, "end_ms": w.end_ms, "invalid_utf8_hex": w.invalid_bytes
                })
            })
            .collect();
        let rows: Vec<_> = windows
            .iter()
            .map(|w| {
                json!({
                    "start_ms": w.start_ms, "end_ms": w.end_ms, "language": w.language,
                    "text": w.text, "invalid_utf8_hex": w.invalid_bytes
                })
            })
            .collect();
        let output = json!({
            "schema_version": 2, "retried_windows": retries, "timing": "input_windows_only", "windows": rows,
            "model_id": model.spec.id, "model_sha256": model.spec.sha256,
            "native_engine_version": WHISPER_CPP_VERSION, "language_mode": language_text,
            "audio_duration_ms": audio.duration_ms, "translate": false,
            "transcript_review_required": true,
            "transcript_had_invalid_utf8": windows.iter().any(|w| w.invalid_bytes.is_some()),
            "total_seconds": total.elapsed().as_secs_f64()
        });
        serde_json::to_writer_pretty(io::stdout().lock(), &output)?;
        return Ok(());
    }
    if timing != "native" {
        return Err("timing must be native or windows".into());
    }
    let result = engine.transcribe(&audio, options)?;
    let segments: Vec<_> = result.segments.iter().enumerate().map(|(id, segment)| json!({
        "id": id, "start_ms": segment.start_ms, "end_ms": segment.end_ms,
        "raw_start_cs": segment.raw_start_cs, "raw_end_cs": segment.raw_end_cs, "text": segment.text
    })).collect();
    let total_seconds = total.elapsed().as_secs_f64();
    let encoding_warnings: Vec<_> = result
        .text_encoding_warnings
        .iter()
        .map(|(segment, offset, raw)| {
            json!({
                "segment_index": segment, "first_invalid_byte": offset, "raw_native_text_hex": raw
            })
        })
        .collect();
    let rejected_segments: Vec<_> = result
        .rejected_segments
        .iter()
        .map(|segment| {
            json!({
                "native_index": segment.native_index, "raw_start_cs": segment.raw_start_cs,
                "raw_end_cs": segment.raw_end_cs, "text": segment.text, "reason": segment.reason
            })
        })
        .collect();
    let output = json!({
        "schema_version": 1, "engine": "whisper-rs", "engine_version": "0.16.0",
        "native_engine_version": WHISPER_CPP_VERSION,
        "model_id": model.spec.id, "model_sha256": model.spec.sha256, "model_bytes": model.spec.size_bytes,
        "requested_backend": backend_text,
        "acceleration_verified": false,
        "acceleration_note": "Requested backend only; native device logs must verify actual Metal execution before claiming acceleration.",
        "language_mode": language_text, "detected_language_id": result.detected_language_id,
        "detected_language": result.detected_language,
        "transcript_text": result.transcript_text,
        "transcript_had_invalid_utf8": result.transcript_had_invalid_utf8,
        "text_encoding_warnings": encoding_warnings,
        "rejected_segments": rejected_segments,
        "has_segment_validation_errors": !result.rejected_segments.is_empty(),
        "transcript_review_required": true,
        "diagnostic_note": "transcript_text includes all native bytes, including rejected segments; warnings are not an approved transcript. segments contains only validated bounds.",
        "threads": options.threads, "sampling": "greedy-best_of-1-temperature-0-no-fallback", "translate": false,
        "audio_duration_ms": audio.duration_ms, "model_verify_ms": verification_ms,
        "model_load_ms": engine.load_time.as_secs_f64() * 1000.0,
        "decode_ms": result.decode_time.as_secs_f64() * 1000.0,
        "total_seconds": total_seconds, "total_rtf": total_seconds / (audio.duration_ms as f64 / 1000.0),
        "decode_rtf": result.decode_time.as_secs_f64() / (audio.duration_ms as f64 / 1000.0),
        "peak_rss_bytes": null, "peak_rss_note": "Use the benchmark harness OS process measurement; not a guess or allocation count.",
        "segments": segments
    });
    let mut stdout = io::stdout().lock();
    serde_json::to_writer_pretty(&mut stdout, &output)?;
    writeln!(stdout)?;
    Ok(())
}
