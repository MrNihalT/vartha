# Phase 01 — single-recording local probe

> Historical single-recording study. Later work includes the [paired diagnostic](phase-01-pair.md) and [bilingual comparison](bilingual.md#review-across-adjacent-sections). See [RESUME.md](../RESUME.md) for next steps.

2026-12-26 IST. **Phase 01 remains BLOCKED.** This is one owner-supplied recording, not a complete multilingual benchmark, acceptable transcript or application demo. No Phase 02 work. Earlier blocked/build-failure artifacts remain historical evidence.

## Recording and conversion

Located one audio file at `private/audio/malayalam.opus` (70,887 bytes; .DS_Store excluded). The owner describes Malayalam and English and supplied no reference transcript. No independent listening/reference review was performed; automatic model detections disagree. User authorization covers this local evaluation, not public sharing or proof of participant/publication consent.

The source is mono Ogg/Opus with a 48 kHz input-rate header and 48 kHz decode clock. Container end timestamp is 29.860 seconds. Decoded PCM duration is **29.8535 seconds** after accounting for the 312-sample pre-skip and nonzero initial granule. No silence was fabricated to fill the difference. [RFC 7845 sections 4.2–4.5](https://www.rfc-editor.org/rfc/rfc7845.html#section-4.5) informed trimming.

Apple afinfo/afconvert could not open the original Ogg, and available browser automation was unusable. Conversion succeeded using the Opus decoder already installed with Firefox 162.0, followed by Apple afconvert PCM resampling at quality 127. The decoder reports its version as unknown; its binary SHA-256 is preserved. This is a one-off developer conversion, **not a Firefox/browser/Python runtime requirement for Vartha**. No new tools were installed or audio uploaded. Ogg page CRC was not independently verified; all 249 packets decoded with expected frame counts and no concealment requested.

The original SHA-256 remains `a0da65172455e7c99575b3e8f890c851a347cabe963191f69a7e1ee8a515412d`. Normalized audio is private `sample-001-16k-mono.wav`: PCM16, mono, 16,000 Hz, 477,656 frames, SHA-256 `6621b56e9928606ab02b9a878629d04e0fc31f8e1f076ab8cbf12cadeba57f08`. The original was never overwritten. [Conversion evidence](../evidence/phase-01/single-audio/audio-conversion.json).

## Existing resources and actual Rust integration

CMake 4.5.2, Cargo.lock, cached packages and both weights were already present on entry, contrary to the prior handoff. They were preserved; no Git writes, DNS repair, downloads, package installation or permission changes were attempted. Existing local Small (487,601,967 bytes) and Turbo Q5_0 (574,041,195 bytes) match both expected SHA-256 values. [Actual local integrity report](../evidence/phase-01/single-audio/model-integrity.json). The old manifest's local-status labels are stale metadata, not evidence of current installation.

The Rust CPU CLI built successfully using `--locked --offline`, whisper-rs 0.16.0 and native whisper.cpp 1.8.3. Native execution logs show GPU disabled and CPU/BLAS selected. The host inventory is macOS arm64 / Apple M5 / 16 GiB; decoder thread count is 4, which is not a bound on internal BLAS threading. Native source and the owner-supplied lock/cache still need complete provenance/license/reproducibility review before a release claim.

## Measured comparison

One fresh process per row, same normalized file, CPU, greedy best_of=1, temperature 0/no fallback, no context carry/prompt, translation disabled in configuration. Primary condition is automatic language. Explicit Malayalam is a paired secondary diagnostic, not another recording, tuned winner or extra benchmark language case. File cache was not cleared; results are not cold-cache claims or statistically stable estimates.

| Model | Language setting | Process wall seconds | Decode seconds | Process RTF | Peak RSS MiB |
| --- | --- | ---: | ---: | ---: | ---: |
| Small | auto | 4.914 | 3.599 | 0.165 | 741.266 |
| Turbo Q5_0 | auto | 7.261 | 6.127 | 0.243 | 922.312 |
| Small | ml, diagnostic | 3.894 | 2.962 | 0.130 | 741.156 |
| Turbo Q5_0 | ml, diagnostic | 7.932 | 6.819 | 0.266 | 1266.234 |

Process wall includes file verification/model load/decode and process lifecycle. RTF uses the exact 29.8535-second WAV duration. Peak RSS uses macOS `getrusage(RUSAGE_CHILDREN).ru_maxrss` in bytes, with a separate fresh Python parent and exactly one ASR child per row; MiB = bytes/1,048,576. It is neither virtual memory nor GPU/unified-memory usage. [Exact measurements, hashes, commands and methods](../evidence/phase-01/single-audio/comparison.json).

## Actual output quality and code switching

- **Small/auto:** auto-detected ml (native probability 0.994652), but emitted English prose followed by corrupt repeated symbols. The tail has invalid UTF-8 and a native segment from 29 to 59 seconds, outside the input. That segment remains rejected; its raw values/text are retained privately for diagnosis.
- **Turbo/auto:** auto-detected en (0.906705) and returned only hyphens. Timestamp/UTF-8 validation alone cannot make this a readable speech record.
- **Small/ml:** similar English prose and corrupt tail; explicit language did not resolve encoding, timestamp or original-script concerns.
- **Turbo/ml:** returned English sentences with substantial repetition. It is more legible than hyphens but remains unverified and does not demonstrate faithful Malayalam preservation.

All four full native outputs contain **zero Malayalam-block code points**. Since the owner describes Malayalam/English speech, these probes do not establish successful code-switch transcription. Do not relabel the English output as a correct translation or assert source accuracy without a reference/listening review. Readability findings are output-only engineering review, not a human-validated transcript or WER/CER score. **WER/CER remain unmeasured**.

Actual JSON, native logs, measurements and a side-by-side `comparison.md` remain under ignored `private/phase-01/single-audio/`; conversation text is not copied to Git evidence. No output is approved for sharing. Small was faster/lower-RSS here; **neither model is qualified as the default** from these results.

## Failures preserved and safeguards

Two initial time-l probes exposed Small's strict UTF-8 extraction failure and Turbo's hyphen output. macOS time-l also failed on denied kern.clockrate access and supplied no RSS; those wrapper exits are not successful measurements. An intermediate UTF-8-fixed Small probe then failed timestamp bounds. Those three attempts are preserved separately and excluded from the final four-row comparison. Total actual engine invocations this session: seven; final comparable measurements: four.

The adapter now exposes malformed-text warnings/raw bytes and literal concatenation of native segment bytes. Valid concatenation can recover a code point split at a boundary, but this sample still has genuine invalid bytes. Timestamp validation was **not relaxed**: rejected segments are separated from validated segments and full native text remains explicitly unapproved diagnostic output. A zero CLI exit means decoding/diagnostic export completed, not that quality passed. Future application integration must respect these flags.

Seven Rust tests, including two encoding regressions, pass. Offline workspace Clippy with warnings denied and release builds pass. [Final native checks](../evidence/phase-01/single-audio/native-checks-preserve-rejections.json). Earlier failed probes/logs remain available; no results were fabricated or replaced with edited prose.

## Remaining gate

1. Obtain independent source listening/reference review; investigate spontaneous English output, automatic-language disagreement, repetition, invalid bytes and out-of-range hallucinated tail. Evaluate decoding/fallback policies symmetrically on both candidates, preserving this initial result rather than choosing a flattering configuration.
2. Add separate authorized English, Malayalam and natural mixed samples with human references/readability review. One recording or its language-hint variants cannot complete that benchmark.
3. Measure repeated trials, broader memory/latency behavior and real Metal execution on supported/available hardware. No Metal run was attempted this session.
4. Verify inference under a documented disconnected or OS-enforced no-network condition. Builds were offline and inference used local weights, but physical disconnection/network denial was not independently established here.
5. Obtain native Windows compilation evidence and later actual runtime checks; no access is arranged. Complete dependency/native-source/license review and later clean-checkout reproducibility.
6. Leave Git/DNS restrictions alone under the current owner instruction. Preserve the old requested checkpoint as pending, do not attempt remediation, and do not advance Phase 02.
