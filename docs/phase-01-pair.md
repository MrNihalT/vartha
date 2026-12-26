# Phase 01 • Two local recordings • 27 December 2026 IST

> Historical CPU diagnostic. The English recording test is complete. Continue with [natural references](../RESUME.md) and the [later lab comparison](bilingual.md#review-across-adjacent-sections).

**BLOCKED.** All eight matched native calls reproduced Rust's language ID, segment bytes and raw centisecond boundaries exactly. That includes Small's invalid UTF-8 and 29–59 second segment on a 29.8535 second input. Rust text conversion and timestamp arithmetic cannot explain those failures. Both paths share native code, CPU kernels, weights and input. Their agreement leaves the underlying cause open.

## English recording

One fresh macOS arm64 process per row on the M5, 16 GiB. Wall includes model verification, loading and decoding. RTF divides wall by 12.3335 seconds. Each fresh Python parent measured one child using macOS getrusage peak RSS in bytes divided by 1,048,576. No cache flush. [Exact measurements and commands](../evidence/phase-01/pair/results.json).

| Model | Mode | Native language | Wall s | Decode s | RTF | Peak MiB |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Small multilingual | auto | ml (0.754733) | 2.332 | 1.381 | 0.189 | 738.5 |
| Large V3 Turbo Q5_0 | auto | en (0.993522) | 7.202 | 6.007 | 0.584 | 919.3 |
| Small multilingual | explicit en | en | 1.830 | 0.813 | 0.148 | 738.5 |
| Large V3 Turbo Q5_0 | explicit en | en | 4.272 | 3.075 | 0.346 | 919.2 |

All four returned ASCII text with 17 words, 15 distinct, no encoding warnings and no rejected segments. Comparing lowercase Python regex `\w+` tokens by position, the models agreed at 16 of 17 positions. Each model kept its word sequence with explicit English. Turbo's end of 12.34 s falls within the existing 10 ms tolerance. The English designation comes from the owner. No independent listening or reference review, WER, CER or model ranking. Review the private output locally.

## Conversion controls

[English conversion](../evidence/phase-01/pair/audio-conversion.json) used Firefox libgkcodecs and Apple afconvert SRC 127. Mono Ogg Opus, 48 kHz header, 103 complete packets, 592320 decoded frames. The first audio page implies an initial offset of 312. The last granule 592632 minus offset and 312 pre-skip leaves 592008 frames, yielding 197336 mono PCM16 frames at 16 kHz. Both originals remain intact.

[Waveform checks](../evidence/phase-01/pair/pcm.json) supersede the converter's CRC limitation. All 19 and 9 page checksums passed. Neither final page sets EOS. Every audio page matches cumulative packet duration plus 312, so no additional end trim is indicated by available pages. Missing trailing pages cannot be excluded. The first WAV has one full-scale sample, the second none.

Direct 16 kHz Opus decoding with the same library and 104 samples skipped produced identical frame counts. Unshifted waveform cosine similarities were 0.9887 and 0.9934. [Bypassing afconvert on clip 1](../evidence/phase-01/pair/direct.json) changed Small's failure to invalid text ending at 30 s. Turbo still yielded zero word tokens. Both retained the same automatic language choices. Resampling affects details but bypassing it did not restore transcription. This shares the Opus decoder and packet parser.

## Native comparison

The cached whisper-rs-sys 0.15.0 tree omits examples/cli and whisper-cli was absent from PATH. The [direct C API probe](../evidence/phase-01/pair/probe.cpp) links the same whisper.cpp 1.8.3 release archives, independently reading PCM extracted with Python wave. This bypasses hound, whisper-rs 0.16.0, Rust validation and JSON serialization. Upstream CLI parity remains untested.

```sh
clang++ -std=c++17 -O2 -Wall -Wextra -Werror -I target/cpu/release/build/whisper-rs-sys-*/out/include evidence/phase-01/pair/probe.cpp -L target/cpu/release/build/whisper-rs-sys-*/out/lib -lwhisper -lggml -lggml-cpu -lggml-blas -lggml-base -framework Accelerate -o target/pair/probe
```

Run from root with an unused output directory and private redirects. The preserved private scripts under private/phase-01/pair/ were run with python3 in order, normalize-opus.py, measure-one.py MODEL LANGUAGE r1 (auto then en, Small then Turbo), native.py greedy beam, check.py, report.py and direct.py. All final exits 0. Use new paths for repeats. The first check.py stopped on missing EOS, then recorded the flag explicitly. Native arguments were model file, extracted PCM, language, strategy. Only Rust trials were timed. Compare [prior clip results](phase-01-single-recording.md). Native bounds in results.json are centiseconds. Invalid bytes were compared using private hex before replacement.

The CLI parses auto/en/ml, domain maps auto to None, and whisper_params.rs maps None to null. In cached src/whisper.cpp lines 6812–6826 null triggers identification. The default detect_language=false allows decoding to continue. Explicit language IDs reflect hints. Lines 6959–6964 select transcribe because engine.rs sets translate=false. No translation was requested. Both paths divide signed samples by 32768, disable GPU and flash attention, use Apple Accelerate BLAS, four decoder threads, greedy best_of 1, temperature and increment zero, no fallback, no prompt or context carry, timestamps enabled. Native code initializes a 30 s seek delta and can emit remaining text ending at seek + delta (lines 7072 and 7674–7696). This is consistent with the observed overshoot. The internal branch was not traced.

Separate beam size 5 trials on clip 1 kept temperature zero. Small returned just three distinct tokens among 16 in both modes and ended at 30 s. Turbo auto returned 19 distinct tokens among 131. Turbo ml contained 72 Malayalam-block characters with invalid UTF-8 and ended at 30 s. Script counts alone cannot establish readability. Neither strategy demonstrated reliable mixed speech. Keep strict bounds, private diagnostics and the existing baseline policy. See the [gate](../evidence/phase-01/gate.md).
