# Vartha · Phase 01 technical feasibility

**BLOCKED** · Required 1/10 · Optional 0/2 · Updated 2026-12-27T03:10:58.589043+05:30

[Resume here](RESUME.md) · [Gate](evidence/phase-01/gate.md) · HND-0037 · DEC-0026 · CHG-0046

Main implementation checkpoint `4a541dd`. Documentation follows in the transfer commit. Run `git status --short --branch` and `git log -2 --oneline` to confirm local state. The prior subject “complete phase 2” does not indicate gate approval.

## Next experiment

Score a consented, independently transcribed natural Malayalam–English take on the same cuts using Bilingual, Strict and Full phrases. Check final consonants and both words beside each switch. Without a reference, use [fresh public rows](docs/bilingual.md#review-across-adjacent-sections) and keep natural accuracy open.

## Verified and remaining

- [Full phrases](evidence/phase-01/context.json) reduced word errors on constructed pairs from 74 to 70 in 263 reference words versus Strict. One pair regressed. The private mixed sample showed two suggestions. No human reference validates either change.
- Rust CPU decoding and the Python speech lab run on the provisioned Mac. The [baseline report](docs/phase-01-pair.md) and [third sample](evidence/phase-01/sample-003.json) document earlier failures. No production selection.
- The [transfer tests](docs/development.md) passed on this Mac. Windows access, real Metal execution, clean setup, license review, repeat measurements and packaged offline validation remain open. Development downloads are permitted. Runtime must stay offline.

| Phase | State | Current gate |
| --- | --- | --- |
| 00 Bootstrap | PASSED | Approved; existing evidence preserved |
| 01 Feasibility | BLOCKED | CPU build/models and three-clip measurements verified; output quality/full multilingual/platform evidence incomplete |
| 02 App foundation | NOT_STARTED | No Tauri UI |
| 03 Recording/consent | NOT_STARTED | Development test only, product consent gate open |
| 04 Offline transcription/editor | NOT_STARTED | No UI workflow |
| 05 Distribution | NOT_STARTED | No installer |
| 06 Real-world validation | NOT_STARTED | No packaged real120+sec/3+speaker or novice setup test |
| 07 Reliability | NOT_STARTED | Installed cross-platform QA pending |
| 07A LAN transcript sharing | NOT_STARTED | Specification only, required after00–07 pass |
| 08 Speaker/language enhancements | NOT_STARTED | Optional |
| 09 Notes/publishing | NOT_STARTED | Optional, online sharing future scope |
| 10 Final release | NOT_STARTED | All required gates/owner approval pending |

## Historical checkpoints

The [change history](CHANGELOG.md), [decisions](DECISIONS.md) and [handoffs](HANDOFF.md) retain the investigation sequence. Earlier notes below predate the transfer and describe their own working trees.

Repository: /Users/nihalt/Documents/projects/vartha main a910546, prior edits preserved. See HND-0022.

[Two-recording report](docs/phase-01-pair.md) and [sanitized evidence](evidence/phase-01/pair/results.json). Next, review the ignored private/phase-01/pair/review.md locally against the recordings with human references. Review sample 003 against a human reference and confirm natural mixing in sample 001. Preserve earlier trials, all originals and all dirty work. No Git/DNS repairs, publication or Phase 02. Development downloads permitted. Runtime must stay offline.

Verified resources: CMake4.5.2, Rust/Cargo1.99.1 observed host, cached whisper-rs0.16.0/sys0.15.0/native whisper.cpp1.8.3. Both local model byte counts/SHA match manifest (Small487601967, TurboQ5_0 574041195). Manifest's old local_status fields are stale metadata, not current installation evidence. Locked offline CPU release builds, seven Rust tests and Clippy -Dwarnings pass. No frontend/installer build. Current host macOS arm64, CPU/Accelerate BLAS,4 decoder threads, no GPU requested. Full source/license/clean-checkout reproducibility review remains pending.

Unmet/untested: independent source/ref/readability verification; original-script/code-switch quality and repetition/encoding/hallucination fixes; separate English/Malayalam/natural-mixed corpus and repeat trials; real supported Metal run; packaged offline verification; Windows compilation/runtime (no access arranged); full provenance/licenses and later installer/consent/setup tests. Three short clips cannot satisfy the complete multilingual or real120+sec challenge gate. No Phase02 or unrelated feature work.

Twelve explicit ml tests on clip 1 failed to recover readable Malayalam. Small produced no Malayalam characters in three windows. Turbo repeated only 3, 2 and 1 distinct Malayalam characters respectively. Disabling BLAS and Accelerate together or disabling timestamps separately yielded zero Malayalam characters for both models. A Malayalam script prompt gave one whitespace token per model, with only five distinct Malayalam characters for Small and none for Turbo. No new fixture, WER/CER or default change. [Evidence](evidence/phase-01/ml-check.json).

[Sample 003](evidence/phase-01/sample-003.json). Small detected ml (0.984945) but produced zero Malayalam characters in both modes and rejected 41–43 s. Turbo detected en (0.585187) and produced zero Malayalam characters automatically. Explicit ml gave 218 Malayalam-block characters with only three distinct code points and a rejected 30–60 s segment. Neither produced readable Malayalam. No reference or independent listening review, WER/CER or baseline selection.

## Plan — 2026-12-27T02:17:39.171648+05:30 — Phase 01 — Codex

Received HND-0029 on dirty main a910546. Owner likes Bilingual and requests further improvement. Preserve its decoder as a selectable baseline, evaluate an alternative with identical inputs and new reference rows, and verify the local UI. No private uploads, Git/DNS repairs or gate changes.

## Decoder checkpoint — 2026-12-27T02:22:41.147948+05:30 — Phase 01 — Codex

Owner identified Malayalam endings and switches. Added an experimental plus route in tools/live-test/refined.py, aggregate check_refined.py and a longer phrase option. Offset 50 initial attempt regressed paired WER from 22.6% to 32.7%. Restored acoustic pause detection before language selection. test_refined.py initially failed adjacent word protection, then passed all five after matching the nearest equal neighbour over a wider range. node --check tools/live-test/app.js exited 0. Offline evaluations and UI checks pending. Baseline route preserved.

## Testing — 2026-12-27T02:26:21.238993+05:30 — Phase 01 — Codex

Offline offsets 50, 60, 70 exited 0. Intermediate offset 70 paired WER 25.0% vs 30.5%, exact join words tied 6/10. Browser check node .cache/refined-check.cjs exited 0 for simulated mic, consent, sample replay, reference scoring, long phrases, WAV, clear and narrow viewport. It exposed a wrong script on the English control. Private drafts in private/phase-01/lab-refined are intermediate. Restored English agreement on short sparse phrases, allowed tightly aligned English and protected adjacent terms. Recheck of sample 2 in private/phase-01/refined-recheck showed no Malayalam. Eight unit tests exited 0. Final offset 80 underway.

## Final checkpoint — 2026-12-27T02:27:44.278159+05:30 — Phase 01 — Codex

The [Bilingual+ trial](docs/bilingual.md) targets Malayalam endings and switches. The lab opens with original Bilingual first, Bilingual+ second and optional longer phrases. Final paired WER 29.3% vs 26.7%, exact joins 5/10 vs 4/10. Neither has proven natural switch quality. Next compare a consented natural take with a human reference and inspect exact words around switches. Offline runtime, development downloads allowed.

Preserved uncommitted inherited work on main a910546 in /Users/nihalt/Documents/projects/vartha. Updated tools/live-test (refined.py, test_refined.py, check_refined.py, bilingual.py, server.py, index.html, app.js, style.css), docs/bilingual.md, docs/live-test.md, evidence/phase-01/refined.json, gate.md and trackers. Mac CPU offline sandbox-exec check_refined.py 80, test_refined.py (8 tests) and private/phase-01/verify-refined.py lab-refined-final exited 0. Final private drafts in private/phase-01/lab-refined-final. All 20 windows produced text per mode. No human references or uploads. Browser smoke on prior iteration passed with simulated microphone. Rechecked final decoder separately offline, opened Vartha Test.command and verified served model order via loopback, exit 0. Existing sessions retained. No physical mic test, Rust rerun, Git or DNS repair or phase advance.

Next run git status --short --branch and read RESUME.md. Phase 01 BLOCKED, 1/10 required, 0/2 optional. Natural quality, repeatability, licensing, Metal, packaged offline and Windows checks pending.

## Plan — 2026-12-27T02:33:59.052148+05:30 — Phase 01 — Codex

Received HND-0031 on dirty main a910546. Owner requests a second correction pass. Test audio-backed revision on fresh local references and expose a comparison with the untouched draft. Preserve inherited work and privacy. Phase 01 remains BLOCKED.

## Second pass checkpoint — 2026-12-27T02:36:41.985071+05:30 — Phase 01 — Codex

Extends DEC-0023. Check first-column text against a second local decode of the same section with silence padding. Use Gama and the relevant specialist to limit unsupported substitutions. A free-form text rewrite risks changing the speaker's meaning. Keep both original and proposed drafts available. Offset 90 exploratory check_review.py exited 0 with three improved drafts out of 30, none worse by WER. Added a chillu check and a guard against flipping English-only drafts into Malayalam. Eight review unit tests passed. Fresh evaluation and UI checks pending.

## Review verification — 2026-12-27T02:38:42.970487+05:30 — Phase 01 — Codex

[Second pass](docs/bilingual.md) now checks Bilingual drafts offline against the audio and highlights proposed words. Bilingual+ remains available. Fresh paired WER fell from 25.4% to 21.7% with exact joins unchanged at 5/10. No changes on the three owner recordings. Next evaluate natural switches against human references. Phase 01 BLOCKED, required 1/10 and optional 0/2.

Dirty main a910546 in /Users/nihalt/Documents/projects/vartha, inherited changes preserved. Added tools/live-test/review.py, check_review.py, test_review.py and updated server.py, app.js, index.html, style.css, docs/bilingual.md, docs/live-test.md, evidence/phase-01/review.json, gate and trackers. Mac CPU, offline sandbox-exec check_review.py 100 exited 0. Eight review tests passed. node .cache/review-check.cjs and .cache/review-real.cjs exited 0 using isolated Chrome, simulated mic, saved and imported samples, replay, scoring, long phrases, clear, narrow viewport and actual highlighted public Malayalam revision. Private drafts under private/phase-01/lab-checked. Test listener stopped. Opened Vartha Test.command, prior sessions retained. Physical mic, Rust and packaging checks unrun. No uploads or Git/DNS repairs.

Next run git status --short --branch and read RESUME.md. No phase advance. Remaining natural accuracy, repeatability, Metal, Windows, packaged offline and licensing gates unchanged.

## Plan — 2026-12-27T02:42:12.270649+05:30 — Phase 01 — Codex

Received HND-0033. Owner reports identical second drafts. Preserve existing comparison, test review across adjacent cuts and surface alternate readings for manual verification. Check fresh reference speech, private samples and loopback UI. Dirty main a910546, Phase 01 BLOCKED.

## Verification — 2026-12-27T02:46:20.126165+05:30 — Phase 01 — Codex

[Full phrases](docs/bilingual.md) checks across adjacent sections after Stop, with alternate and undo controls. Browser showed two highlighted words in the mixed sample. Natural correctness unverified. Development pairs WER 28.1% Strict vs 26.6% Full phrases. One pair regressed. Phase 01 BLOCKED, required 1/10 and optional 0/2.

On dirty main a910546 at /Users/nihalt/Documents/projects/vartha. Prior work preserved. Updated tools/live-test app, server, styles and HTML, added context_review.py, check_context.py, score_context.py and test_context.py. See docs/bilingual.md, docs/live-test.md, evidence/phase-01/context.json. Offline macOS sandbox-exec check_context.py -1 and 110 exited 0. Pair flags reconstructed from the same local lengths with private/phase-01/context-metadata.py before adding them to collector. score_context.py 110 -tagged exited 0. Browser node .cache/context-check.cjs exited 0 on simulated mic, replay, scoring, alternate/undo, longer phrases, three samples, WAV and mobile width. Private drafts in private/phase-01/lab-context. Test listener stopped. Launcher opened, previous sessions retained. Clear triggered a broken pipe trace in testing. Added cancellation handling after launch, verified with a mock and 20 offline unit tests passing. New trace handling takes effect on next launch. Physical microphone and Rust checks not run. No uploads or Git/DNS changes.

Next run git status --short --branch and read RESUME.md. Check natural switch references and unused rows before any selection. Remaining gate includes multilingual accuracy, repeatability, Metal, Windows, packaging and licensing. No Phase 02.

## Transfer plan — 2026-12-27T03:09:01.923079+05:30 — Phase 01 — Codex

Received HND-0035. Owner requests all project Markdown updated, a session handoff, commit and push. Main and origin/main both start at a910546. Preserve the accumulated Phase 01 implementation and history. Verify the transfer instructions, stage source and sanitized evidence, check privacy and push only this checkpoint. Phase 01 remains BLOCKED.
