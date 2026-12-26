> [Current comparison](../../docs/phase-01-pair.md). Phase 01 remains BLOCKED after two recordings. English trials completed. Eight direct native comparisons matched Rust exactly, including the first recording’s failures. No default model selected.

# Phase 01 acceptance gate — BLOCKED after two recordings

2026-12-27 IST. Phase00 remains approved/PASSED; Phase01 incomplete (1/10 required,0/2 optional). No Phase02. Owner defers Git/DNS repair; no retries this session.

| Requirement | Current evidence | Remaining |
| --- | --- | --- |
| Preserve/checkpoint | Existing dirty work, original audio and Phase00 backups preserved | Git checkpoint deferred, not retried |
| Native prerequisites | Existing CMake4.5.2/cache/lock used; locked offline CPU builds pass | Full reproducible clean-checkout/toolchain review |
| Rust whisper-rs integration | CPU library/CLI executes actual Small/Turbo;7 tests/Clippy/build pass | Readable, faithful, safely timestamped transcripts not yet demonstrated |
| Models | Both actual byte counts and SHA-256 match expected values | Complete native/dependency/license provenance review; no distribution claim |
| Authorized language evaluation | Two private recordings including the new English trial | Separate English/Malayalam/natural-mixed samples and human references/readability |
| Time/RTF/memory | Eight Rust rows across both clips with isolated getrusage RSS; [exact comparison](single-audio/comparison.json) | Repeated/broader measurements; no WER/CER without references |
| Original script/code switching | First clip greedy outputs have zero Malayalam-block characters; Small corrupt tail, Turbo poor text | Quality investigation and source/reference confirmation |
| Offline operation | Build offline; runtime used only existing local weights, no upload | Independent disconnected or enforced no-network validation unrun |
| Metal | Not attempted this session; CPU only | Real available device execution/performance evidence |
| Windows | No access arranged, no new claim | Native build and separate runtime validation |
| Baseline recommendation | Withheld; faster Small still fails quality on this clip | Measured corpus-based reliable baseline |

[First recording](../../docs/phase-01-single-recording.md). Earlier zero-run/blocked reports are historical, not current counters. Seven earlier engine invocations include three earlier problematic attempts and four final diagnostic comparisons, not a full multilingual benchmark. Raw conversation data is private, no output approved for sharing. Do not mark passed from execution success or tune away recorded failures.
