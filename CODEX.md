# Vartha — Capture the Conversation
## Master build plan and cross-agent operating instructions

Version 1.8 • Phase 01 bilingual evaluation • Owner Nihal T • Created 2026-12-26 IST
Deadline: Wednesday, 20 January 2027, 23:59 IST (confirmed in the official sprint guide on 2026-12-26; see docs/requirements.md).
State — Phase 00 approved. Phase 01 BLOCKED. Required 1/10, optional 0/2. Follow [RESUME.md](RESUME.md) for the active experiment and [PROGRESS.md](PROGRESS.md) for remaining gates.
Working title: Vartha (provisional; check naming before public release).
Primary platforms remain macOS and Windows. Mobile is future scope. Phase 02 is not authorized.

## 1. Original challenge (user supplied)

**CAPTURE THE CONVERSATION**

Talks, meetups and late-night discussions happen around us every day, and almost none of it is recorded. Build a cheap, easy way to capture a discussion and turn it into something people can read later.

MUST HAVE:
- Records a real discussion of 2 minutes or more with several speakers and produces a readable record (transcript or timestamped summary).
- A finished, usable tool: a packaged device or an app someone else can install, not a loose script.
- An organiser who is not technical can set it up in under 5 minutes.
- Everyone being recorded can see it is on and has agreed to it.

STRETCH:
- Speaker labels
- Works offline
- Handles Malayalam and Manglish
- A visible "recording" light for consent
- Publishes notes automatically

STARTING POINTS: Hardware or software-only entries both count: an ESP32 with an I2S microphone, a Raspberry Pi running Whisper, or a phone or laptop app.

WHY IT MATTERS HERE: Off-the-shelf tools still struggle with mixed Malayalam and English speech. This is a real local problem, not a toy one.

Final deadline Wed 20 Jan, 23:59 IST.

## 2. Product definition

Build a privacy-first, installable desktop conversation recorder and transcript editor. Start on the available Mac, maintain a shared architecture, build and test Windows early, and deliver a real installer for each verified target. Do not build a mobile app this cycle. No external backend, accounts, or paid APIs required for the core workflow. An opt-in embedded LAN server for approved transcript sharing is planned only after the core passes its gates. Offline processing after model provisioning is a product priority, even though it is listed as a stretch in the challenge. Do not claim zero-internet installation unless a bundled/local-file model setup was actually tested.

Core flow: install → launch → model readiness and microphone check → explain recording and obtain affirmative participant consent → record (visible indicator and elapsed time) → stop → local processing → editable timestamped transcript → preview and export. The organizer controls recording, playback, deletion, export and explicit approval/revocation of later LAN transcript sharing. Save sessions locally. The default is private: no cloud upload, analytics, or publishing.

Priorities:
- P0 mandatory: packaged install, 120+ second real discussion with several consenting speakers, readable record, recording indicator/consent, under-five-minute measured setup.
- P1 differentiators: offline processing, Malayalam/English code-switching, editable Malayalam and optional Manglish representation, speaker labels when reliable. Owner-required host-controlled LAN transcript sharing is a later product gate (07A), after core recording/transcription/packaging and Phase 07 verification; it must not delay proving P0.
- P2 stretch: richer notes/action items, real-time transcription, advanced noise mitigation. Online sharing/publishing is an optional future extension with separate authorization and design. Never sacrifice P0 for P2.

Non-goals: mobile builds, custom hardware, required external web backend, training an ASR foundation model, identifying people from voiceprints, silent recording, automatic cloud sharing by default. No facial recognition, background surveillance or recording without notice.

## 3. Proposed stack and architecture (validate, don't blindly lock)

Rust is the primary implementation language, per owner instruction. Proposed desktop stack: Tauri (evaluate v2), React + TypeScript and Vite for the webview UI; Rust owns audio capture, consent/state enforcement, persistence, local processing orchestration, exports, model lifecycle and operating-system integration. No external HTTP service for recording/transcription. A separately enabled embedded Rust LAN server (Axum candidate) is allowed only for the later approved sharing workflow; it is off by default. Use narrow typed Tauri commands/events; never expose arbitrary shell, file or network access to the UI. Candidate crates: cpal for microphone capture, hound for WAV, rusqlite for SQLite, serde for typed serialization; evaluate whisper-rs (Rust bindings to whisper.cpp) for ASR. Native model engines may contain C/C++ internally; the application is Rust-first, not a promise of an entirely pure-Rust dependency tree. Compare a Rust-compatible alternative if whisper-rs packaging/accuracy fails. Run inference on a bounded background worker, or use an isolated Rust worker executable with a typed JSON/JSONL IPC contract if crash isolation is useful. Avoid holding the UI or mic callback thread during decoding; use bounded buffering, explicit cancellation semantics and safe state transitions. Optional ONNX speaker diarization can evaluate ort (after ASR works); extractive timestamp-linked notes are the baseline, and optional local LLM integration needs a measured feasibility and license gate. Use pinned Cargo.lock and frontend lockfile, minimum capability permissions and a reproducible release build. Compiler, Rust/Cargo, Node, CMake/native compiler and OS prerequisites are developer-only; end users must not install them, Python, Ollama or FFmpeg. Verify actual official documentation, target support, dependency versions and redistribution rights (including model weights), then record decisions. Start CPU-first, measure Metal or other platform acceleration only where supported and verified. Future mobile portability is a design goal, not a promised build. A Rust-only UI framework such as Iced can be evaluated if the owner wants no TypeScript, but do not change from Tauri without a recorded decision.

Architecture:
- UI (Tauri webview, React/TypeScript): onboarding, device/model settings, consent screen, session recorder, processing state, transcript editor, history and exports.
- Rust application domain: session state machine, timestamps, participants/consent attestations, storage, job cancellation/retry, transcript edits and exports.
- Rust audio adapter: capture selected microphone, monitor levels, persist audio incrementally; normalize for ASR with a verified sample rate/format. Preserve original audio unless user deletes it.
- Rust ASR adapter: local model registry + worker, explicit multilingual mode/auto detection, segment start/end and text, errors, progress where available. No forced language without evidence; don't auto-translate original speech. UI stays responsive, processing can be cancelled and retried safely.
- Optional diarizer: time-aligned anonymous Speaker 1/2 labels, unknown/overlap allowed; editable names; never infer real identity. Keep labeling separate from transcript and disclose uncertainty.
- Notes/export: timestamped transcript is sufficient for MVP. Export TXT, Markdown and SRT/VTT; PDF optional. Separate original transcript and human edits; generated notes may be wrong; provide review before saving/sharing.
- Platform: microphone permissions, app data directories, native worker/library discovery, packaging, CPU fallback, verified hardware acceleration where available.
- Host-controlled LAN sharing (Phase 07A only): embedded Rust/Axum candidate with local assets, read-only approved revision snapshots and transcript downloads; host-generated expiring session code, local URL and locally generated QR; per-peer/global rate limits and bounded resources; revocation of codes and derived browser access on every read/download. Bind only an approved LAN interface, no external backend/internet, raw audio/files, remote administration or automatic publication. See section 3.1 and docs/lan-sharing.md.
- Model manifest: model ID, version/build/hash, local file, size, license/source, expected hardware, install status. Download only with user action, verify hash, use atomic installation, support local-file import/bundled model where feasible. No network dependency after provisioning.

### 3.1 Host-controlled transcript sharing — planned requirement

After the packaged core is verified, the host may preview a saved transcript revision and explicitly approve sharing with the intended participants, then generate a session access code, local URL and QR code. A participant uses a normal browser on the same Wi-Fi; no Vartha install or internet/backend is needed. Include read-only viewing, approved transcript downloads, finite expiry, rate limiting, code rotation and host-controlled revocation. Recording consent alone does not authorize sharing. Private revisions and raw recordings are never exposed; nothing is published automatically.

Proposed adapter: an embedded Rust web server using Axum/Tokio and Tower middleware, isolated from local Tauri administration and filesystem access. Serve only local browser assets and immutable approved transcript/export snapshots. Use unpredictable ephemeral codes and share-scoped browser authorization; check approval/revision, expiry and revocation on every protected request, including downloads and existing browser sessions. Stop on restart/close and default to no listener. Code/QR generation, credential redaction, selected-interface binding, Host/Origin/CSRF checks, resource limits, safe text rendering and no-store responses are part of the design. Plain LAN HTTP is not encrypted and requires a trusted-network disclosure; assess usable offline TLS before implementation. Previously delivered/downloaded text cannot be recalled.

The architecture, lifecycle, transport limits and acceptance matrix SH-01–SH-11 are specified in [docs/lan-sharing.md](docs/lan-sharing.md). This is a requirement/design record only: do not create crates, listeners, dependencies or QR implementation now. Evaluate maintained versions/licenses and actual macOS/Windows packaging in 07A. Optional online sharing remains a separate future extension; do not make it a dependency for LAN mode.

Suggested layout (adapt as needed, do not create gratuitous folders):
src/ (React + TypeScript UI)
src-tauri/ (Tauri entry, typed commands/events, capabilities, packaging)
crates/core/ (Rust session domain, storage and consent)
crates/audio/ (Rust capture and normalization)
crates/asr/ (Rust inference adapter/model registry)
crates/sharing/ (future Phase 07A embedded LAN adapter only; do not create now)
crates/worker/ (optional isolated Rust worker; create only if selected)
Cargo.toml / Cargo.lock (Rust workspace)
package.json / frontend lockfile (pinned UI dependencies)
scripts/ (setup/build/test/package)
tests/ (integration, audio fixtures, goldens)
docs/ (architecture, user guide, privacy, decision details)
evidence/ (sanitized commands, results, test reports)
models/ (manifest only, ignore weights)
releases/ (release manifest, not necessarily binaries)
AGENTS.md CODEX.md PROGRESS.md DECISIONS.md CHANGELOG.md HANDOFF.md PROMPTS.md
README.md (user/developer instructions)
Keep actual audio, personal data, model binaries, generated caches, credentials, build outputs out of Git unless explicitly approved and licensed. Retain reproducible synthetic/consented fixtures and hashes; do not publish real participant recordings by default.

## 4. Agent continuity and working rules (Codex, Antigravity, Claude, others)

1. Open the Vartha project root, NOT an unrelated repository. Read AGENTS.md, this file, PROGRESS.md, DECISIONS.md, latest HANDOFF.md, relevant CHANGELOG entries, and actual files. Inspect git status, current branch/commit, environment; never assume prior chat memory. If docs disagree with code/tests, record discrepancy and verify before continuing.
2. Work on the earliest unpassed P0/required phase in PROGRESS.md unless owner explicitly selects a different task. Only work on one phase per requested turn; stop at its gate for owner review. Independent non-destructive work may proceed around a blocker only if authorized and recorded. Never restart previous phases gratuitously.
3. At start write a small plan: phase, entry state, target artifacts, planned checks, blockers. Implement in small reviewable increments. Preserve changes from previous agents or the user; never reset, force push, discard, or overwrite dirty files. Check diff and status. Commit logical checkpoints if available/authorized; no automatic push, paid downloads, code signing purchases, external recording upload, public release or submission.
4. Every meaningful completed increment updates PROGRESS.md (current snapshot) and appends CHANGELOG.md. Append decisions to DECISIONS.md, including alternatives, reasons, trade-offs, source/verification and superseding decision ID. Append a handoff at every session stop and phase boundary. Record commands, exit codes, relevant output/evidence paths and environment; mark tests unrun or failed honestly. No invented demos, accuracy, screenshots or completion claims.
5. Usage limit/context switching: checkpoint immediately after changes and test runs, not just at end. Before approaching quota, write HANDOFF.md with exact next command/file/line, dirty paths, commit, known partial changes, errors and remaining gate. If session is abruptly cut off, next agent reconciles Git/diffs and latest written checkpoint; don't assume final handoff exists. Only one agent edits at a time. Agent receiving handoff appends receipt after validating, then resumes. All instructions live in repository, not chat context. Keep logs append-only (fix incorrect entries via new entries); PROGRESS is editable. Never store secrets or personal audio/transcripts in handoff.
6. Gate states: NOT_STARTED, IN_PROGRESS, BLOCKED, PASSED, DEFERRED (stretch only). PASSED means evidence exists and checks executed. Progress = passed required phases / 10 required phases (00–07, 07A and 10), plus separately passed optional phases / 2. No arbitrary percentages within phases. Report checkpoint counts and optional work separately; a release with unmet mandatory gates is not complete.
7. Phase tests must run on actual target(s) for corresponding claims. CI build is not proof of runtime usability. If Windows test machine unavailable, mark Windows runtime unverified, ask owner to test installer and capture evidence. Do not mark cross-platform gate passed from Mac.
8. After code changes run relevant Rust checks (cargo fmt --all -- --check, cargo clippy --workspace --all-targets -- -D warnings, cargo test --workspace; adapt flags to actual target/features), pinned frontend typecheck/lint/tests and Tauri build; inspect relevant UI and verify accessibility and real flows. Pin dependency/engine/model versions and lockfiles. Use official docs and credible sources when selecting dependencies; record URLs/version/date. Never expose test secrets, participant data, or private recordings to third parties.
9. User should be updated by agent at each gate: completed work, evidence, failed/unrun checks, changed files, current milestone and next action. No automatic advance until user says continue (unless they specifically authorize multiple named phases). If no usage warning is available, checkpoint periodically anyway.

## 5. Detailed phases and acceptance gates

| Phase | Deliverable | Required gate |
| --- | --- | --- |
| 00 — Bootstrap | Project root, Git, toolchain inventory, challenge traceability, platform plan, initial docs | Repository isolated; actual OS/arch/RAM/free-space and Rust/Cargo, Node/package manager, Tauri prerequisites, CMake/native compiler/toolchain versions or missing tools recorded; target Windows runner/device plan; initial docs and setup commands; official challenge/submission rules verified if available, otherwise outstanding risk logged. |
| 01 — Technical feasibility | Minimal macOS and Windows-compatible ASR worker proof, model registry and engine comparison | Decode authorized small audio offline locally; timestamps and original script; compare exact multilingual Whisper Small and Whisper Large V3 Turbo Q5_0 on identical authorized English, Malayalam and naturally mixed speech; score WER/CER where human references exist and review original-script readability; measure actual host CPU time/RTF/memory/local file size and evaluate real Metal execution where available; verify licenses/byte integrity and pin measured baseline; obtain Windows build smoke result or explicitly block cross-platform claim. Fixture/synthetic test does not satisfy challenge! |
| 02 — App foundation | Tauri desktop shell with Rust core and React/TypeScript UI, local storage, model onboarding, microphone permission/device selection, UI navigation | Clean build on Mac; Windows CI/debug build or equivalent evidence; core domain tests; onboarding can detect missing/corrupt model; no developer tools required at runtime design; no network calls for core UI. |
| 03 — Recording and consent | Recording flow and audio playback, consent workflow, visible persistent recording state | App blocks start without affirmative consent attestation; indicator/timer visible to participants, separate high-visibility recording view, stop/pause controls (resume respects consent), permission denied/no device/disk failure handled; duration ≥ 120 sec test recording saved/playable, valid header/duration, no hidden capture, stop releases mic, crash recovery tested. Real multi-person challenge recording still required Phase 06. |
| 04 — Offline transcription and editor | Native inference integration, jobs, transcript editor, session history, exports | Real model runs from UI with network disconnected after provisioning; segment bounds monotonic where appropriate and within audio; multilingual output preserves original speech; retry/cancel and model missing/error states; no fake progress or transcripts; edit/save/reopen; TXT + timestamped Markdown or SRT export matches actual segment data; UI remains responsive. |
| 05 — Distribution | Installable macOS (target architecture(s) verified) and Windows x64 packages, instructions, model provisioning | Release build from pinned clean checkout; install/launch as normal user without developer tools on actual Mac and Windows (or mark platform blocked); microphone/worker/SQLite paths work in installed app, no hidden absolute dev paths; model download/local import verified; note signing/notarization/SmartScreen realities, never bypass OS security or claim signatures absent proof; checksum and package manifest. |
| 06 — Real-world validation | Consented real discussion ≥ 120 sec with ≥ 3 speakers (our conservative interpretation of several), timed nontechnical setup, language evaluation | Record consent before capture; no synthetic/fake conversation for challenge gate. Demonstrate record → readable transcript and export from packaged app; participant-present visible indicator; nontechnical organizer independently completes setup under 300 sec; log definition of start/end and whether download was included; offline end-to-end test; recorded artifact duration, platform, models, processing time and human readability review. Keep personal data private unless explicit sharing permission. |
| 07 — Reliability and cross-platform QA | Critical bugs fixed, accessibility, release readiness and privacy review | Test installed binaries on both OSs; empty/short/long recordings, non-ASCII paths, restart, missing permission/model/disk, worker failure, corrupted file, cancel, delete, export, multiple sessions, offline and consent checks; privacy review and no dependency on external API; accurate documentation and known limitations; repeat any affected Phase 06 checks. |
| 07A — Host-controlled LAN transcript sharing (required, after 00–07 PASSED) | Embedded Rust server; host approval, expiring code/URL/QR, browser read/download and revocation | Pass SH-01–SH-11 in docs/lan-sharing.md on installed macOS and Windows hosts with a second browser device and WAN disconnected but LAN enabled. Prove approved snapshot isolation, no raw recordings, code and existing-browser expiry/revocation, rate/resource limits, LAN interface/firewall/lifecycle behavior, no external requests and core regressions. No implementation until owner authorizes this phase. |
| 08 — Speaker labels and Malayalam/Manglish enhancement (optional) | Diarization adapter, edit speaker assignments, transliteration and model comparison | Evaluate on real consented mixed-language sample with manual reference; report diarization limitations, overlap and uncertainty; preserve original Malayalam/English; separate editable Manglish transliteration; never invent names or claim accuracy without measurements. Defer if not reliable. |
| 09 — Notes and publishing (optional; online sharing is future scope) | Local timestamp-grounded summary/action items and export preview; any online extension needs separate design/approval | Check each generated claim against transcript; no invented action items; explicit approval and destination selection before online publish; offline mode remains usable; no network or personal data transmission unless chosen. Defer automatic publish if consent/hosting/security not verified. |
| 10 — Final release and submission | Release binaries, readable sample, demo video/screens, README, submission checklist | Requirements traceable to verified evidence; re-run installed golden flow after last change; final checksums and release notes; demo shows real 2+ minute recording, consent/indicator, setup and resulting transcript; organizer confirms submission requirements, owner approves and submits before deadline. No actual submission claim without receipt. |

Phase 07A is a new owner-required product gate, scheduled after all core Phases 00–07 pass and before Phase 10. Existing phase IDs remain stable; required count rises from 9 to 10, optional count stays 2. Phases 08 and 09 remain optional, lower priority than 07A; defer those first if time is tight. Deferring the new required LAN-sharing gate requires an explicit owner scope decision, never silent completion. Online sharing is a future extension, not part of the 07A gate. Any sharing/optional feature that changes core code requires rerunning impacted earlier checks.

### Target schedule (not a prediction)
- Dec 26–29: 00–01; prove local ASR, Windows strategy, model choice.
- Dec 30–Jan 4: 02–03; functioning recording/consent.
- Jan 5–9: 04; end-to-end offline transcript.
- Jan 10–13: 05–06; packaged test and real participants.
- Jan 14–16: 07; platform reliability, reserve time for problems.
- Jan 17–18: required 07A only after 00–07 pass; optional 08/09 only if core plus 07A pass and time remains. This is a target, not feasibility evidence; seek an owner scope/schedule decision if 07A cannot be completed.
- Jan 19: 10 release freeze and user review; Jan 20 buffer and submission before 23:59 IST.
If schedule slips, defer stretch features, not the recording/consent/install/setup gates. If Windows fails, disclose it and seek owner scope decision; never silently claim both OSs work.

## 6. Test and evaluation protocol

Initial owner-selected evaluation candidates are multilingual Whisper Small and Whisper Large V3 Turbo Q5_0, compared on the same authorized English, Malayalam and mixed-language files. Direct crate candidates and expected weight hashes/sizes/revision are now recorded in Cargo.toml and models/manifest.json. Local package/model/native-source verification, complete license inventory, resolved Cargo.lock and measured baseline selection remain Phase 01 work; neither candidate is validated.

For language feasibility record a small consented or licensed corpus with English, Malayalam, and naturally code-switched speech; reserve at least one real discussion for final demonstration. For engineering fixtures use generated tones or clearly labeled test audio. For evaluation use manual reference transcriptions, consistent Unicode normalization and documented tokenization; compute WER/CER as appropriate, report sample size and error examples. Malayalam script and Romanized Manglish are different representations: evaluate transcription and transliteration separately; do not treat English translation as Manglish. Test intelligibility of mixed speech, names/numbers, noise, multiple voices. Record engine/model hash, decode settings, actual platform/hardware, audio duration, wall time and real-time factor (processing seconds/audio seconds), peak memory if measurable, and limitations. No target accuracy is guaranteed; choose the best practical measured baseline. Compare alternatives on the same files. Use anonymous Speaker N, document overlap and mislabels; report diarization metrics only with suitable annotated reference. Human readability review is necessary.

Setup test: a novice begins at installer/package and ends when recording can start. Record installer size, model download/provisioning time, platform, user prompts and full elapsed time; if separately measuring preprovisioned offline install, label it clearly. Do not use engineering setup time as proof of novice setup.

Privacy and consent: explain purpose, local storage, export/sharing and deletion; obtain affirmative consent from every participant before start, offer withdrawal/stop if anyone objects or new participant joins, no covert controls. The app records organizer attestation, not proof of legal compliance. For the demo, get separate consent for publication/screenshots. Use high-contrast recording indicator not color-only, accessible labels, big timer, visible stop. Do not claim encryption at rest unless implemented and tested; document OS protection, data directory, deletion behavior and backups. Never hold mic during processing. Offline validation disconnect network and test recording, transcription, edit/save/export. Internet publishing is not offline. The later LAN-sharing test disconnects WAN while retaining same-Wi-Fi peer connectivity and uses no external assets or backend.

## 7. Data and release standards

Use per-session stable ID, UTC timestamps plus display timezone, audio duration and path, status, selected engine/model/version, language mode, consent attestation (not sensitive names by default), transcript segments {id, start_ms, end_ms, text, speaker_id?}, user edits, notes and export metadata. For 07A, track share ID, approved session/revision and export snapshot, host approval timestamp, selected interface, finite expiry and revocation/generation; ephemeral codes/authorization must not reactivate after restart or enter logs/evidence. See docs/lan-sharing.md for the access boundary. Use safe paths, atomic writes, schema migrations, cancellation and retry states. Distinguish recording duration from processing time. Don't expose raw logs to UI by default; avoid personal speech in debugging logs. Local deletion should clearly specify whether it removes audio/transcript/notes; do not promise secure erasure from SSD/backups. Use synthetic or explicit-authorized fixtures for published repo. Final release includes model licenses/NOTICE, third-party attributions, SHA-256 package hashes, OS requirements, install/uninstall instructions, offline limitations and error help. Signing/download hosting costs require owner approval. Generate Windows package with appropriate installer system after confirming support; macOS app/DMG per architecture only as actually built. No developer dependencies on end-user path. Windows VM/CI builds are useful, but fresh-device runtime test is separate evidence.

## 8. Cross-agent status protocol

PROGRESS.md: one authoritative current snapshot: active phase/state, table of all phases, required/optional counts, last verified checkpoint, branch+commit/dirtiness, exact next task, blockers, known limitations, test evidence, latest CHG/HND IDs. Update during the work, not just afterward.

CHANGELOG.md: append-only change entries:
- ISO timestamp with IST offset, agent, phase, CHG ID.
- Goal, exact files/behavior changed, why, decisions linked.
- Commands and exit status, evidence paths, unrun/failed checks.
- Risks, impact on previous gates, commit hash or uncommitted, next step.

DECISIONS.md: append-only decisions (DEC ID, timestamp, phase, agent, issue, options, adopted choice, rationale, verification sources, consequences, revisit trigger). Don't rewrite older decisions.

HANDOFF.md: append-only entries (HND ID, timestamp, agent → next agent):
- Current phase and gate state; passed phases and evidence.
- Actual repository root, branch, HEAD, git status, dirty/untracked files and attribution.
- Completed changes, incomplete work, exact resume file/line and safe next command.
- Tests run/results, evidence artifacts and paths, commands still to run, known errors.
- Pinned environment/model/dependency details; limitations and open decisions.
- What must not be repeated, and what owner must provide.
- Receiver receipt with checked status/discrepancies.
Use placeholder "not yet measured" only for initial templates. On receiving handoff don't assume files exist: inspect them. If interrupted mid-command, check whether outputs and background jobs actually exist before restarting.

## 9. Historical bootstrap task (completed)

Sections 9–17 preserve earlier instructions and results. For continuation use section 18 and the latest handoff.
Start Phase 00 only. Ask owner only when required for permissions or ambiguity; don't run destructive commands or paid actions. Inspect environment and Git, validate exact project root, check the actual deadline/criteria if organizer link supplied, initialize the repository if empty and appropriate, record missing tools without claiming they exist, define Windows test path, create minimal README/.gitignore and evidence plan. Check these docs against current fixtures and git state. Update all trackers and stop at Phase 00 gate for review. Do not install every dependency at once or start UI/ASR implementation in Phase 00. Document actual environment with rustc --version, cargo --version, node --version, the selected package manager version, OS/arch, native compiler and CMake availability. Verify Tauri platform prerequisites against the official docs before installing. For Windows investigate MSVC/native build tools and WebView runtime/bundling requirements; do not assert compatibility before a real test. Always honor owner approval for environment changes where required.

## 10. Phase 00 verification addendum — 2026-12-26

The canonical project root is /Users/nihalt/Documents/projects/vartha; starter documents were moved here without discarding history. See docs/environment.md for measured tools, docs/development.md for setup and Git verification, docs/platform-plan.md for the unprovisioned Windows build/runtime path, docs/requirements.md for official-source traceability, and evidence/README.md for data handling. The official guide adds a public repository/open license, demo/photos, cost documentation and AI disclosure to Phase 10 preparation; private proof must stay private. Authenticated submission fields remain unverified. No dependency/model install, CI configuration, UI or ASR implementation is part of Phase 00. The original missing-Git blocker is historical: owner initialized main at 7dd01ff812c149c1240a9241ba61ae921c7f4365 with an origin remote, verified locally during revalidation. See current gate evidence in PROGRESS.md. Owner subsequently approved Phase 00 and authorized Phase 01; see section 11 and latest trackers. The new required Phase 07A is specified only, not implemented.

## 11. Phase 01 checkpoint — 2026-12-26

Owner approved Phase00 and authorized Phase01 only, including a logical Git checkpoint, whisper-rs offline PoC, Small vs exact Turbo Q5_0 comparison, CPU/Metal and Windows build investigation. Current source/library/CLI and developer provisioning/evaluation tools are unbuilt against native dependencies; formatting and independent engineering tests are not native integration evidence. See docs/phase-01-feasibility.md and docs/phase-01-runbook.md. Eleven Python tests and five Rust-domain tests pass; no model decode or accuracy/performance measurement exists.

Git writes remain denied (index.lock), shell registry/model DNS fails, CMake absent; original16 Phase00 dirty files preserved with hashes/patch/local archive. User intends to enable permissions/network, not yet demonstrated by live recheck. User confirmed all3 language categories but will add recordings later; exact paths/authorization/reference text pending. User confirms no Windows access arranged. Metal device probe compiled but exposed no device to this process; do not infer physical GPU support or acceleration. Phase01 gate remains BLOCKED, progress1/10; no baseline recommendation or Phase02 advance until missing evidence is obtained. All source changes uncommitted, initial main HEAD unchanged. No UI/recording/diarization/summary/LAN-sharing implementation.

## 12. Single-recording continuation — 2026-12-26

Latest owner instruction forbids Git/DNS remediation for now. Use current local resources; do not replay older repair/provisioning commands. CMake4.5.2/cache/Cargo.lock/two exact model files now exist, supplied outside this agent turn. Both real files passed expected byte counts/SHA; locked offline Rust CPU build/test/Clippy succeeded (7 tests). A source Ogg/Opus recording is preserved and converted privately to29.8535sec PCM16 mono16kHz. Owner describes Malayalam/English; no reference.

Four final one-run CPU measurements (auto and paired explicit ml per model) and three earlier problematic attempts are documented in docs/phase-01-single-recording.md. Small auto4.914sec/741.266MiB produced English plus invalid-symbol tail/rejected29–59sec segment; Turbo auto7.261sec/922.312MiB produced hyphens. Explicit ml did not demonstrate Malayalam-script preservation. Raw text/logs stay private, warnings/rejected segments remain explicit, and zero exit is not transcript approval. No WER/CER, full multilingual benchmark, actual Metal/Windows result, independently enforced offline run or baseline recommendation. Phase01 BLOCKED, 1/10; no Phase02.

## 13. Owner pause / next-session task — 2026-12-27

Owner requested a second recording test (private/audio/english.opus), plus investigation of conversion, effective Rust/native transcription/translation/language/decoding configuration and upstream whisper.cpp CLI comparison where locally available. The owner then stopped work to switch sessions. English presence/hash only verified; no conversion, duration/language inspection, model run or CLI comparison performed. Do not infer general Malayalam incapability from the first failed clip.

Read RESUME.md and HANDOFF.md HND-0016 for the complete current checkpoint and exact pending steps. Resume only on owner request; preserve all uncommitted source, both original recordings and earlier measurements. No Git/DNS repairs, downloads/new dependency work or Phase02 under current scope. No new tests/experiments at this pause; phase gate remains BLOCKED, counts1/10 and0/2.

## 14. Two recordings — 2026-12-27T00:29:47.838770+05:30 — Phase 01 — Codex

[Two-recording report](docs/phase-01-pair.md). Next, review the ignored private/phase-01/pair/review.md locally against the recordings with human references. Review sample 003 against a human reference and confirm natural mixing in sample 001. Preserve earlier trials, all originals and all dirty work. No Git/DNS repairs, publication or Phase 02. Development downloads permitted. Runtime must stay offline.

## 15. Mixed speech continuation

Development downloads are authorized. Inference must work offline. [Manglish trial](docs/phase-01-manglish.md) verified CPU inference with networking denied. Mixed output contains both scripts. Accuracy and English-only behavior remain unresolved. No default selected. DEC-0016 supersedes historical download restrictions. No Phase 02.

## 16. Owner-requested Phase 01 testing interface

[Vartha speech lab](docs/live-test.md) is ready for owner testing. Run Vartha Test.command on this Mac. The owner found previous Manglish output unsatisfactory. Compare Malayalam CTC, Manglish and English on matching audio. Accuracy remains unverified. Developer evaluation only, no product gate advance.

## 17. Bilingual evaluation

The [bilingual lab](docs/bilingual.md) compares Bilingual · ML + EN with Gama · Mixed. Owner reports good Malayalam from IndicConformer but poor English and weak Malayalam from Manglish. New drafts require human review. Development downloads allowed, offline inference required. Phase 01 remains BLOCKED. No approval to advance.

## 18. Historical browser lab transfer · HND-0037

The owner authorized committing and pushing this Phase 01 checkpoint. Future pushes require their own authorization. Use the [lab](docs/live-test.md) to evaluate the first draft, Strict and Full phrases on identical consented speech. Only human-verified references can establish the accuracy of natural language switches. Development downloads are permitted, inference stays offline. The Python lab is an experiment. Rust remains the product core. No Phase 02 or distribution approval.

## 19. Native Mac evaluation · Phase 01

Use [RESUME.md](RESUME.md) and the latest handoff. The owner authorized an offline Mac evaluation app and Malayalam training on public material. The [native app](docs/mac-evaluation.md) is the current experiment. The browser lab remains a separate comparison tool. Preserve the local sources, app, training artifacts and original weights. This work does not pass the Phase 01 gate or authorize a push.
