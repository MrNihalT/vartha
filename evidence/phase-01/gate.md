# Phase 01 acceptance gate — BLOCKED

[Resume](../../RESUME.md) · [Mac evaluation](../../docs/mac-evaluation.md) · [Browser lab comparison](../../docs/bilingual.md#review-across-adjacent-sections) · [Aggregate counts](context.json)

On ten constructed pairs Full phrases reduced errors from 74 to 70 out of 263 words compared with Strict. One pair regressed. The three private recordings have no human reference scores. Natural Malayalam endings and switches require independent review. The lab is a development tool and no production decoder has been selected.

## Earlier measurements

> [Second pass](review.json) reduced paired edits from 70 to 60. Exact joins stayed at 5/10. Natural quality remains unresolved.

> [Bilingual+ comparison](refined.json) improved overall paired error but lost one exact join match. Natural switching and endings remain unresolved.

> [Bilingual lab results](../../docs/bilingual.md). Phase 01 remains BLOCKED pending natural reference scoring and remaining technical gates.

> [Mixed model follow-up](../../docs/phase-01-manglish.md). Baseline results below remain historical.

> [Current comparison](../../docs/phase-01-pair.md). Phase 01 remains BLOCKED after three recordings. The new Malayalam control also failed transcription. Eight direct native comparisons matched Rust exactly, including the first recording’s failures. No default model selected.

## Baseline checks

2026-12-27 IST. Phase00 remains approved/PASSED; Phase01 incomplete (1/10 required,0/2 optional). No Phase02. Owner defers Git/DNS repair; no retries this session.

| Requirement | Current evidence | Remaining |
| --- | --- | --- |
| Preserve/checkpoint | Implementation checkpoint `4a541dd`, private data excluded | Verify the latest docs commit and local setup on transfer |
| Native prerequisites | Existing CMake4.5.2/cache/lock used; locked offline CPU builds pass | Full reproducible clean-checkout/toolchain review |
| Rust whisper-rs integration | CPU library/CLI executes actual Small/Turbo. Eight Rust tests passed at transfer | Readable, faithful, safely timestamped transcripts not yet demonstrated |
| Models | Both actual byte counts and SHA-256 match expected values | Complete native/dependency/license provenance review; no distribution claim |
| Authorized language evaluation | Three private recordings including [sample 003](sample-003.json) | Separate English/Malayalam/natural-mixed samples and human references/readability |
| Time/RTF/memory | Twelve Rust rows across three clips with isolated getrusage RSS; [exact comparison](single-audio/comparison.json) | Repeated/broader measurements; no WER/CER without references |
| Original script/code switching | First clip greedy outputs have zero Malayalam-block characters; Small corrupt tail, Turbo poor text | Quality investigation and source/reference confirmation |
| Offline operation | [Manglish CLI ran with network denied](manglish.json) | Packaged end-to-end verification pending |
| Metal | Not attempted this session; CPU only | Real available device execution/performance evidence |
| Windows | No access arranged, no new claim | Native build and separate runtime validation |
| Baseline recommendation | Withheld; faster Small still fails quality on this clip | Measured corpus-based reliable baseline |

[First recording](../../docs/phase-01-single-recording.md). Earlier zero-run/blocked reports are historical, not current counters. Seven earlier engine invocations include three earlier problematic attempts and four final diagnostic comparisons, not a full multilingual benchmark. Raw conversation data is private, no output approved for sharing. Do not mark passed from execution success or tune away recorded failures.

## Native Mac evaluation

[Experiment](../../docs/mac-evaluation.md) · [Counts](mac-ml-v1.json). Offline file decoding worked on this host. Natural speech accuracy and the remaining gates are open.

### Mixed 6 · 2026-12-27

[Offline checks](mac-mixed6.json) · [Method and limits](../../docs/mac-evaluation.md). Private boundary control repaired with both originals retained. Reused constructed pairs still have 160 word edits in 557 words. The 144.48 s speaker test repeats public recordings and cannot establish diarization correctness or qualify as a real meeting. No product gate advances. No independent human conversational reference, novice setup timing, live group consent evidence, Windows proof or distribution approval.

### Mixed 7 · 2026-12-27

[Week 1 checklist](../../docs/week-1-review.md) · [Results](mac-mixed7.json). The two-voice synthetic test reproduced a merge with Auto. A known count of two recovered the expected sequence. The installed repeated public control matched Mixed 6 after narrowing the pause rule. No live group test or novice timing. Original code now has an MIT licence locally. Third-party review and other Phase 01 requirements remain open.
