> See the [current comparison](phase-01-pair.md) and [resume guide](../RESUME.md). Earlier checkpoints below are historical. No Git/DNS repairs or downloads.

> Current update: [the single-recording CPU probe](phase-01-single-recording.md) supersedes the historical resource-blocked details below. Local native build and both model integrity checks now pass, and four real diagnostic measurements exist. Output quality, multilingual coverage, reference accuracy, independent offline validation and platform gates remain unmet. Phase 01 stays BLOCKED.

# Phase 01 technical feasibility — blocked checkpoint

2026-12-26 IST; Codex. **BLOCKED, not accepted.** Phase 00 is approved/passed. Required progress remains 1/10; optional 0/2. This report separates executed engineering checks, metadata research and unbuilt native ASR. It is not an offline or cross-platform product success claim.

## Repository and environment

Requested Phase 00 staging failed exit 128: `.git/index.lock: Operation not permitted`. The [snapshot](../evidence/phase-01/phase00-snapshot.json), [patch](../evidence/phase-01/phase00-working-tree.patch) and ignored archive preserve all 16 approved dirty files; every archive hash matches. HEAD remains `7dd01ff812c149c1240a9241ba61ae921c7f4365` on main. No commit, push, reset or alternate metadata directory was used.

CMake is missing and no Cargo registry was cached. Shell DNS fails for registry/model hosts. Actual online Cargo resolution failed exit 101; Small provisioning failed exit 1; offline Cargo operations failed exit 101 at missing hound before compilation. No lock can honestly be generated here. No tools or privileged installs were performed. [Raw provisioning failures](../evidence/phase-01/provision-attempts.json). The owner plans to enable permissions/network; this needs live verification.

## Source implementation and provenance

Added a reusable Rust `vartha-asr` library and single-job JSON CLI: local model/hash checks, strict normalized WAV input, CPU/Metal requests, original-script decoding options, raw/normalized timestamps and timings. **The adapter has not been type-checked against dependencies, linked or run.** Direct manifest pins: whisper-rs 0.16.0, hound 3.5.1, sha2 0.10.9, serde_json 1.0.157. No resolved lock/native graph exists. No UI, recording, diarization, summaries or LAN sharing.

| Candidate | Expected upstream bytes | Expected upstream SHA-256 | Local status |
| --- | ---: | --- | --- |
| Small multilingual, ggml-small.bin | 487601967 | 1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b | NOT PROVISIONED |
| Large V3 Turbo Q5_0, ggml-large-v3-turbo-q5_0.bin | 574041195 | 394221709cd5ad1f40c46e6031ca61bce88931e6e088c188294c6d5a55ffa7e2 | NOT PROVISIONED |

Values come from upstream [Small](https://huggingface.co/ggerganov/whisper.cpp/raw/main/ggml-small.bin) and [Turbo Q5_0](https://huggingface.co/ggerganov/whisper.cpp/raw/main/ggml-large-v3-turbo-q5_0.bin) pointers, checked 2026-12-26. They are not downloaded-file measurements. [Upstream history](https://huggingface.co/ggerganov/whisper.cpp/commit/5359861c739e955e79d9a303bcbc70fb988958b1) supplies the revision pinned in [manifest.json](../models/manifest.json). Web retrieval of exact-revision raw pointers failed; actual pinned downloads must still verify full bytes. No mirror substituted. Integrity code was tested only with engineering fixtures.

[OpenAI Whisper](https://github.com/openai/whisper#license) declares code/weights MIT; the converted repository labels MIT. [whisper-rs package metadata](https://docs.rs/crate/whisper-rs/latest/source/Cargo.toml) declares Unlicense, the maintained Codeberg repository and sys ^0.15. Its [GitHub mirror](https://github.com/tazz4843/whisper-rs) explicitly migrated. Full transitive/native identities, package checksums, license texts and redistribution notices remain pending fetch/build; the project's own open license is undecided. This is metadata review, not complete provenance/redistribution verification.

[Native build source](https://docs.rs/crate/whisper-rs-sys/latest/source/build.rs) and [platform guidance](https://docs.rs/crate/whisper-rs/latest/source/BUILDING.md) informed CMake/bindgen/Metal prerequisites. Public APIs for context/state decoding, original-script text and centisecond timestamps were reviewed. API research does not prove integration correctness. Manifest minimum Rust 1.88 is based on upstream utility requirements; only host 1.99.1 was observed.

## Executed checks

- Formatting and no-dependency workspace metadata: exit 0.
- Eleven Python engineering tests passed: reference normalization/denominators/missing-reference handling, partial/corrupt bytes, no implicit downloads, mocked corrupt-download cleanup/atomic installation and unapproved-fixture refusal. [Increment 2 evidence](../evidence/phase-01/checks-increment2.json). These are not model/ASR tests.
- Five dependency-free Rust domain tests compiled with rustc and passed: thread/language/backend validation, multilingual text preservation and timestamp bounds/overflow/rounding. They do not compile the native adapter. [Initial raw checks](../evidence/phase-01/checks-increment1.json).
- Cargo lock/Clippy/workspace tests/Windows cross-target attempt: exit 101 on registry resolution, before native compilation; not passing integration checks.
- Native Metal probe: compile exit 0, execution exit 2, no device exposed to this process. [Raw evidence](../evidence/phase-01/metal-device-probe.json). This does not imply physical M5 hardware lacks Metal. No GPU inference or acceleration measurement.

## Speech benchmark and platform status

| Execution | Small: English / Malayalam / mixed | Turbo Q5_0: English / Malayalam / mixed | Time / RTF / memory / accuracy |
| --- | --- | --- | --- |
| CPU | NOT RUN / NOT RUN / NOT RUN | NOT RUN / NOT RUN / NOT RUN | Not measured |
| Metal | NOT RUN / NOT RUN / NOT RUN | NOT RUN / NOT RUN / NOT RUN | Not measured |

Actual inference runs: **0**. The owner confirmed all three language categories and will add recordings later; exact paths, authorization basis and reference text are pending. No speech was synthesized/downloaded/recorded as a substitute. No raw ASR output exists. [Benchmark status](../evidence/phase-01/benchmark-status.json) uses null measurements; sizes above are upstream expectations only.

Prepared benchmark helpers require authorized natural mixed speech and reviewed Cargo.lock, keep raw output private, and record hashes/timings/RTF/available macOS RSS. Supplied-reference WER/CER must use a frozen Unicode policy; human Malayalam readability review is still necessary. Requested acceleration flags never establish execution. See [the runbook](phase-01-runbook.md).

Offline inference is **NOT RUN**: no executable/models/speech. Local-only code or failed DNS does not prove offline ASR. Execute OS-denied-network and genuinely disconnected checks after provisioning.

Windows compatibility is **BLOCKED**; owner confirms no Windows access arranged. Only the Mac Rust target is installed. The cross-target attempt stopped before compilation. [Native Windows script](../scripts/check-windows.ps1) is prepared, not executed or parsed on Windows. Even a later successful build/help launch would not prove actual model inference, UI, microphone or installer runtime.

## Recommendation and gate

**No evidence-based initial model recommendation yet.** Retain both exact candidates and select only after identical authorized-language CPU comparisons, actual integrity/build/offline verification and readable original-script output. Vendor timings, weight sizes and engineering tests cannot stand in for measurements. Evaluate Metal only where execution is proven.

[The gate](../evidence/phase-01/gate.md) stays blocked. [Resume commands](phase-01-runbook.md) cover the Git checkpoint, CMake, build/provisioning, fixtures, benchmarks and Windows. Resolve environment/resources, finish Phase 01 only, checkpoint real evidence and stop for owner review. Phase 02 is not authorized.
