# Resume Vartha • HND-0018

Phase 01 remains BLOCKED after two recordings. English trials completed. Eight direct native comparisons matched Rust exactly, including the first recording’s failures. No default model selected. Read AGENTS.md, CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and latest HANDOFF.md first. See [Two-recording report](docs/phase-01-pair.md). The upstream CLI source was absent. The direct probe uses the same native archives.

Next, review the ignored private/phase-01/pair/review.md locally against the recordings with human references. Obtain a separate authorized Malayalam fixture and confirm natural mixing. Preserve earlier trials, both originals and all dirty work. No Git/DNS repairs, downloads, publication or Phase 02.

## Historical HND-0016 instructions, superseded by HND-0018

### Transfer snapshot

Checkpoint: 2026-12-27 IST. Owner requested a stop and transfer to another session. **Phase 01 remains BLOCKED; Phase 02 is not approved.** No new experiments should run until the owner asks to resume.

## Read first

Open `/Users/nihalt/Documents/projects/vartha`. Read AGENTS.md, CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and the **latest HANDOFF.md entry, HND-0016**. Then read [the previous real results](docs/phase-01-single-recording.md). All source and tracking changes are uncommitted; preserve them. Do not reinitialize/reset/stash away work or repeat Phase 00.

Current owner constraints: use available local resources; **do not attempt Git permission or DNS repairs**, fetch/download new dependencies, or advance Phase 02. Recording/transcript data stays in ignored `private/`; do not upload it to cloud services or publish it.

## Pending task — not executed yet

The owner requested:

1. Convert `private/audio/english.opus` to 16 kHz mono PCM16 WAV, preserving the original.
2. Run both exact models, Whisper Small multilingual and Whisper Large V3 Turbo Q5_0, with identical documented settings.
3. Investigate the prior Malayalam/English clip's unexpected English output, repetition, invalid bytes and out-of-range timestamps. Verify conversion, effective Rust/native configuration, language detection, translation flags and decoding strategy.
4. Where cached source permits, build/run the **same vendored whisper.cpp version's upstream CLI** with the same audio/model/settings to separate integration issues from model/decoding behavior. Do not assume Whisper cannot recognize Malayalam from the first clip.

The stop arrived after read-only instruction/status review. **The English clip has not been converted, listened to, transcribed, timed or benchmarked. Upstream CLI availability/build/comparison has not been investigated or executed.** File presence/hash only was checked for this checkpoint:

| Original | Bytes | SHA-256 |
| --- | ---: | --- |
| private/audio/english.opus | 28508 | 4c65e9048ccebc1bbe1412a940b5e5c1197c69e5c338d3c22c8ddd2a60824d57 |
| private/audio/malayalam.opus | 70887 | a0da65172455e7c99575b3e8f890c851a347cabe963191f69a7e1ee8a515412d |

Do not infer the new clip's actual format, duration or language solely from its name. No reference transcript is available for the first clip; references for the English clip have not been supplied/verified.

## Existing working resources and evidence

- Rust CPU CLI: `target/cpu/release/vartha-asr`; CMake 4.5.2; `Cargo.lock`; local Cargo cache `.cache/cargo`; whisper-rs 0.16.0 / sys 0.15.0 / native whisper.cpp 1.8.3. Direct manifests and model manifest are already present.
- Existing model files: `models/weights/ggml-small.bin` and `ggml-large-v3-turbo-q5_0.bin`, verified in `evidence/phase-01/single-audio/model-integrity.json`. Do not download them again. Old manifest local-status labels are stale metadata.
- First converted clip: `private/phase-01/single-audio/sample-001-16k-mono.wav`, 29.8535 seconds, 477656 frames. Original preserved. Prior converter `normalize-opus.py` **hardcodes the first source and output names and refuses overwrite**; do not run it blindly on the English clip. Generalize/copy safely into a new private output directory, preserving every prior artifact.
- Prior converter used existing Firefox libgkcodecs/libmozglue Opus decoding and Apple afconvert PCM resampling. This is developer-only, not an app dependency. Decoder version unknown; binary hash/trim policy preserved in conversion evidence. Initial Ogg granule offset/pre-skip both 312; do not apply that value blindly to the second file.
- CPU builds, seven Rust tests and Clippy last passed in `evidence/phase-01/single-audio/native-checks-preserve-rejections.json`. No tests were rerun during the pause.
- Full first-clip results: `evidence/phase-01/single-audio/comparison.json`; actual text/logs and `comparison.md` under `private/phase-01/single-audio/`. Four final matched conditions plus three earlier problematic attempts are preserved. Automatic Small: 4.913756 s / 741.266 MiB; automatic Turbo: 7.261045 s / 922.312 MiB. These are one-run measurements, not general model rankings.
- Small emitted English plus a corrupt tail and a rejected 29–59 second segment; Turbo automatic returned hyphens; explicit ml produced repetitive English. These are unresolved observations, **not proof of Malayalam incapability or a confirmed root cause**. WER/CER unmeasured. Nothing approved for sharing.
- The adapter preserves native invalid-byte/timestamp diagnostics without relaxing bounds. Inspect `crates/asr/src/engine.rs`, `domain.rs` and `tools/asr-cli/src/main.rs`. A zero diagnostic CLI exit does not mean transcript quality passed.

## Safe continuation order

After owner says resume:

```sh
cd /Users/nihalt/Documents/projects/vartha
git status --short --branch
cat RESUME.md
```

Verify actual artifacts before new work. Use new trial labels/directories; keep old evidence unchanged. The tested build environment is:

```sh
export CARGO_HOME="$PWD/.cache/cargo"
export CARGO_TARGET_DIR="$PWD/target/cpu"
export CARGO_NET_OFFLINE=true
export LIBCLANG_PATH=/Library/Developer/CommandLineTools/usr/lib
```

Inspect format/duration and independently validate conversion where available, including pre-skip/end trimming, waveform/sample-rate/PCM checks. Audit actual configuration rather than trusting hardcoded JSON descriptions. For upstream comparison, first inspect the cached `whisper-rs-sys-0.15.0/whisper.cpp` source tree and help/source options; build in a **separate target directory**, using matching CPU/BLAS/GPU settings, without changing the existing Rust native build tree or fetching sources. Keep primary matched runs separate from explicitly labeled language/strategy ablations.

For memory, use the tested fresh-parent/single-child macOS `getrusage(RUSAGE_CHILDREN).ru_maxrss` method. `time -l` failed on denied kern.clockrate. The private `measure-one.py` is a reference, but it hardcodes the first WAV; adapt safely rather than overwriting it. The older full benchmark helper assumes three language categories and its old time-l RSS path is not validated here.

Update tracking files at each meaningful step, save real outputs privately and sanitized metrics publicly, then stop at the Phase 01 gate. Full corpus/reference review, repeated measurements, independently verified offline runtime, actual Metal, Windows access, provenance/licenses and reproducibility remain open. No Git/DNS remediation or Phase 02 without owner authorization.

## Paste into the next session

> Continue Vartha Phase 01 from `/Users/nihalt/Documents/projects/vartha/RESUME.md` and HANDOFF.md HND-0016. Read project instructions and verify/preserve all dirty work. Resume the pending English recording test and investigation of the earlier Malayalam/English failures, comparing the cached upstream whisper.cpp CLI where available. The English recording has not been tested yet. Preserve both originals and all earlier evidence; do not repair Git/DNS, fabricate results, assume Malayalam incapability, mark Phase 01 passed prematurely or begin Phase 02.
