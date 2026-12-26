# Vartha — Capture the Conversation
## Master build plan and cross-agent operating instructions

Version: 1.2 (Phase 00 verification) | Owner: Nihal T | Created: 2026-12-26 (IST)
Deadline: Wednesday, 20 January 2027, 23:59 IST (confirmed in the official sprint guide on 2026-12-26; see docs/requirements.md).
Working title: Vartha (provisional; check naming before public release).
Primary platforms: macOS and Windows; mobile is future scope.
State: Phase 00 bootstrap; environment/compiler evidence exists, but Git initialization is blocked by workspace permissions. No application or model exists. Current gate/status evidence is in PROGRESS.md and evidence/phase-00/gate.md.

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

Build a privacy-first, installable desktop conversation recorder and transcript editor. Start on the available Mac, maintain a shared architecture, build and test Windows early, and deliver a real installer for each verified target. Do not build a mobile app this cycle. No backend, accounts, or paid APIs required for the core workflow. Offline processing after model provisioning is a product priority, even though it is listed as a stretch in the challenge. Do not claim zero-internet installation unless a bundled/local-file model setup was actually tested.

Core flow: install → launch → model readiness and microphone check → explain recording and obtain affirmative participant consent → record (visible indicator and elapsed time) → stop → local processing → editable timestamped transcript → preview and export. The organizer controls recording, playback, deletion and export. Save sessions locally. The default is private: no cloud upload, analytics, or publishing.

Priorities:
- P0 mandatory: packaged install, 120+ second real discussion with several consenting speakers, readable record, recording indicator/consent, under-five-minute measured setup.
- P1 differentiators: offline processing, Malayalam/English code-switching, editable Malayalam and optional Manglish representation, speaker labels when reliable.
- P2 stretch: richer notes/action items, explicit publishing workflow, real-time transcription, advanced noise mitigation. Never sacrifice P0 for P2.

Non-goals: mobile builds, custom hardware, web backend, training an ASR foundation model, identifying people from voiceprints, silent recording, automatic cloud sharing by default. No facial recognition, background surveillance or recording without notice.

## 3. Proposed stack and architecture (validate, don't blindly lock)

Rust is the primary implementation language, per owner instruction. Proposed desktop stack: Tauri (evaluate v2), React + TypeScript and Vite for the webview UI; Rust owns audio capture, consent/state enforcement, persistence, local processing orchestration, exports, model lifecycle and operating-system integration. No external HTTP server. Use narrow typed Tauri commands/events; never expose arbitrary shell, file or network access to the UI. Candidate crates: cpal for microphone capture, hound for WAV, rusqlite for SQLite, serde for typed serialization; evaluate whisper-rs (Rust bindings to whisper.cpp) for ASR. Native model engines may contain C/C++ internally; the application is Rust-first, not a promise of an entirely pure-Rust dependency tree. Compare a Rust-compatible alternative if whisper-rs packaging/accuracy fails. Run inference on a bounded background worker, or use an isolated Rust worker executable with a typed JSON/JSONL IPC contract if crash isolation is useful. Avoid holding the UI or mic callback thread during decoding; use bounded buffering, explicit cancellation semantics and safe state transitions. Optional ONNX speaker diarization can evaluate ort (after ASR works); extractive timestamp-linked notes are the baseline, and optional local LLM integration needs a measured feasibility and license gate. Use pinned Cargo.lock and frontend lockfile, minimum capability permissions and a reproducible release build. Compiler, Rust/Cargo, Node, CMake/native compiler and OS prerequisites are developer-only; end users must not install them, Python, Ollama or FFmpeg. Verify actual official documentation, target support, dependency versions and redistribution rights (including model weights), then record decisions. Start CPU-first, measure Metal or other platform acceleration only where supported and verified. Future mobile portability is a design goal, not a promised build. A Rust-only UI framework such as Iced can be evaluated if the owner wants no TypeScript, but do not change from Tauri without a recorded decision.

Architecture:
- UI (Tauri webview, React/TypeScript): onboarding, device/model settings, consent screen, session recorder, processing state, transcript editor, history and exports.
- Rust application domain: session state machine, timestamps, participants/consent attestations, storage, job cancellation/retry, transcript edits and exports.
- Rust audio adapter: capture selected microphone, monitor levels, persist audio incrementally; normalize for ASR with a verified sample rate/format. Preserve original audio unless user deletes it.
- Rust ASR adapter: local model registry + worker, explicit multilingual mode/auto detection, segment start/end and text, errors, progress where available. No forced language without evidence; don't auto-translate original speech. UI stays responsive, processing can be cancelled and retried safely.
- Optional diarizer: time-aligned anonymous Speaker 1/2 labels, unknown/overlap allowed; editable names; never infer real identity. Keep labeling separate from transcript and disclose uncertainty.
- Notes/export: timestamped transcript is sufficient for MVP. Export TXT, Markdown and SRT/VTT; PDF optional. Separate original transcript and human edits; generated notes may be wrong; provide review before saving/sharing.
- Platform: microphone permissions, app data directories, native worker/library discovery, packaging, CPU fallback, verified hardware acceleration where available.
- Model manifest: model ID, version/build/hash, local file, size, license/source, expected hardware, install status. Download only with user action, verify hash, use atomic installation, support local-file import/bundled model where feasible. No network dependency after provisioning.

Suggested layout (adapt as needed, do not create gratuitous folders):
src/ (React + TypeScript UI)
src-tauri/ (Tauri entry, typed commands/events, capabilities, packaging)
crates/core/ (Rust session domain, storage and consent)
crates/audio/ (Rust capture and normalization)
crates/asr/ (Rust inference adapter/model registry)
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
6. Gate states: NOT_STARTED, IN_PROGRESS, BLOCKED, PASSED, DEFERRED (stretch only). PASSED means evidence exists and checks executed. Progress = passed required phases / 9 required phases (00–07 and 10), plus separately passed optional phases / 2. No arbitrary percentages within phases. Report checkpoint counts and optional work separately; a release with unmet mandatory gates is not complete.
7. Phase tests must run on actual target(s) for corresponding claims. CI build is not proof of runtime usability. If Windows test machine unavailable, mark Windows runtime unverified, ask owner to test installer and capture evidence. Do not mark cross-platform gate passed from Mac.
8. After code changes run relevant Rust checks (cargo fmt --all -- --check, cargo clippy --workspace --all-targets -- -D warnings, cargo test --workspace; adapt flags to actual target/features), pinned frontend typecheck/lint/tests and Tauri build; inspect relevant UI and verify accessibility and real flows. Pin dependency/engine/model versions and lockfiles. Use official docs and credible sources when selecting dependencies; record URLs/version/date. Never expose test secrets, participant data, or private recordings to third parties.
9. User should be updated by agent at each gate: completed work, evidence, failed/unrun checks, changed files, current milestone and next action. No automatic advance until user says continue (unless they specifically authorize multiple named phases). If no usage warning is available, checkpoint periodically anyway.

## 5. Detailed phases and acceptance gates

| Phase | Deliverable | Required gate |
| --- | --- | --- |
| 00 — Bootstrap | Project root, Git, toolchain inventory, challenge traceability, platform plan, initial docs | Repository isolated; actual OS/arch/RAM/free-space and Rust/Cargo, Node/package manager, Tauri prerequisites, CMake/native compiler/toolchain versions or missing tools recorded; target Windows runner/device plan; initial docs and setup commands; official challenge/submission rules verified if available, otherwise outstanding risk logged. |
| 01 — Technical feasibility | Minimal macOS and Windows-compatible ASR worker proof, model registry and engine comparison | Decode authorized small audio offline locally; timestamps and original script; compare candidate tiny/base/small or another suitable model on at least one code-switch example; record speed/memory on actual host, licenses, model size; pin baseline; obtain Windows build smoke result or explicitly block cross-platform claim. Fixture/synthetic test does not satisfy challenge! |
| 02 — App foundation | Tauri desktop shell with Rust core and React/TypeScript UI, local storage, model onboarding, microphone permission/device selection, UI navigation | Clean build on Mac; Windows CI/debug build or equivalent evidence; core domain tests; onboarding can detect missing/corrupt model; no developer tools required at runtime design; no network calls for core UI. |
| 03 — Recording and consent | Recording flow and audio playback, consent workflow, visible persistent recording state | App blocks start without affirmative consent attestation; indicator/timer visible to participants, separate high-visibility recording view, stop/pause controls (resume respects consent), permission denied/no device/disk failure handled; duration ≥ 120 sec test recording saved/playable, valid header/duration, no hidden capture, stop releases mic, crash recovery tested. Real multi-person challenge recording still required Phase 06. |
| 04 — Offline transcription and editor | Native inference integration, jobs, transcript editor, session history, exports | Real model runs from UI with network disconnected after provisioning; segment bounds monotonic where appropriate and within audio; multilingual output preserves original speech; retry/cancel and model missing/error states; no fake progress or transcripts; edit/save/reopen; TXT + timestamped Markdown or SRT export matches actual segment data; UI remains responsive. |
| 05 — Distribution | Installable macOS (target architecture(s) verified) and Windows x64 packages, instructions, model provisioning | Release build from pinned clean checkout; install/launch as normal user without developer tools on actual Mac and Windows (or mark platform blocked); microphone/worker/SQLite paths work in installed app, no hidden absolute dev paths; model download/local import verified; note signing/notarization/SmartScreen realities, never bypass OS security or claim signatures absent proof; checksum and package manifest. |
| 06 — Real-world validation | Consented real discussion ≥ 120 sec with ≥ 3 speakers (our conservative interpretation of several), timed nontechnical setup, language evaluation | Record consent before capture; no synthetic/fake conversation for challenge gate. Demonstrate record → readable transcript and export from packaged app; participant-present visible indicator; nontechnical organizer independently completes setup under 300 sec; log definition of start/end and whether download was included; offline end-to-end test; recorded artifact duration, platform, models, processing time and human readability review. Keep personal data private unless explicit sharing permission. |
| 07 — Reliability and cross-platform QA | Critical bugs fixed, accessibility, release readiness and privacy review | Test installed binaries on both OSs; empty/short/long recordings, non-ASCII paths, restart, missing permission/model/disk, worker failure, corrupted file, cancel, delete, export, multiple sessions, offline and consent checks; privacy review and no dependency on external API; accurate documentation and known limitations; repeat any affected Phase 06 checks. |
| 08 — Speaker labels and Malayalam/Manglish enhancement (optional) | Diarization adapter, edit speaker assignments, transliteration and model comparison | Evaluate on real consented mixed-language sample with manual reference; report diarization limitations, overlap and uncertainty; preserve original Malayalam/English; separate editable Manglish transliteration; never invent names or claim accuracy without measurements. Defer if not reliable. |
| 09 — Notes and publishing (optional) | Local timestamp-grounded summary/action items, export/publish preview | Check each generated claim against transcript; no invented action items; explicit approval and destination selection before online publish; offline mode remains usable; no network or personal data transmission unless chosen. Defer automatic publish if consent/hosting/security not verified. |
| 10 — Final release and submission | Release binaries, readable sample, demo video/screens, README, submission checklist | Requirements traceable to verified evidence; re-run installed golden flow after last change; final checksums and release notes; demo shows real 2+ minute recording, consent/indicator, setup and resulting transcript; organizer confirms submission requirements, owner approves and submits before deadline. No actual submission claim without receipt. |

Phases 08 and 09 are optional and can be attempted only after core Phase 06 works, and after required Phase 07 when practical. If time is tight defer both with rationale, go to Phase 10. An optional feature that changes core code requires rerunning impacted earlier checks.

### Target schedule (not a prediction)
- Dec 26–29: 00–01; prove local ASR, Windows strategy, model choice.
- Dec 30–Jan 4: 02–03; functioning recording/consent.
- Jan 5–9: 04; end-to-end offline transcript.
- Jan 10–13: 05–06; packaged test and real participants.
- Jan 14–16: 07; platform reliability, reserve time for problems.
- Jan 17–18: optional 08/09 only if P0 passed.
- Jan 19: 10 release freeze and user review; Jan 20 buffer and submission before 23:59 IST.
If schedule slips, defer stretch features, not the recording/consent/install/setup gates. If Windows fails, disclose it and seek owner scope decision; never silently claim both OSs work.

## 6. Test and evaluation protocol

Initial owner-selected evaluation candidates are multilingual Whisper Small and Whisper Large V3 Turbo Q5, compared on the same authorized English, Malayalam and mixed-language files. Exact engine/model releases, Q5 variant, hashes, licensing and baseline selection remain Phase 01 work; neither candidate is already validated.

For language feasibility record a small consented or licensed corpus with English, Malayalam, and naturally code-switched speech; reserve at least one real discussion for final demonstration. For engineering fixtures use generated tones or clearly labeled test audio. For evaluation use manual reference transcriptions, consistent Unicode normalization and documented tokenization; compute WER/CER as appropriate, report sample size and error examples. Malayalam script and Romanized Manglish are different representations: evaluate transcription and transliteration separately; do not treat English translation as Manglish. Test intelligibility of mixed speech, names/numbers, noise, multiple voices. Record engine/model hash, decode settings, actual platform/hardware, audio duration, wall time and real-time factor (processing seconds/audio seconds), peak memory if measurable, and limitations. No target accuracy is guaranteed; choose the best practical measured baseline. Compare alternatives on the same files. Use anonymous Speaker N, document overlap and mislabels; report diarization metrics only with suitable annotated reference. Human readability review is necessary.

Setup test: a novice begins at installer/package and ends when recording can start. Record installer size, model download/provisioning time, platform, user prompts and full elapsed time; if separately measuring preprovisioned offline install, label it clearly. Do not use engineering setup time as proof of novice setup.

Privacy and consent: explain purpose, local storage, export/sharing and deletion; obtain affirmative consent from every participant before start, offer withdrawal/stop if anyone objects or new participant joins, no covert controls. The app records organizer attestation, not proof of legal compliance. For the demo, get separate consent for publication/screenshots. Use high-contrast recording indicator not color-only, accessible labels, big timer, visible stop. Do not claim encryption at rest unless implemented and tested; document OS protection, data directory, deletion behavior and backups. Never hold mic during processing. Offline validation disconnect network and test recording, transcription, edit/save/export. Publishing is not offline.

## 7. Data and release standards

Use per-session stable ID, UTC timestamps plus display timezone, audio duration and path, status, selected engine/model/version, language mode, consent attestation (not sensitive names by default), transcript segments {id, start_ms, end_ms, text, speaker_id?}, user edits, notes and export metadata. Use safe paths, atomic writes, schema migrations, cancellation and retry states. Distinguish recording duration from processing time. Don't expose raw logs to UI by default; avoid personal speech in debugging logs. Local deletion should clearly specify whether it removes audio/transcript/notes; do not promise secure erasure from SSD/backups. Use synthetic or explicit-authorized fixtures for published repo. Final release includes model licenses/NOTICE, third-party attributions, SHA-256 package hashes, OS requirements, install/uninstall instructions, offline limitations and error help. Signing/download hosting costs require owner approval. Generate Windows package with appropriate installer system after confirming support; macOS app/DMG per architecture only as actually built. No developer dependencies on end-user path. Windows VM/CI builds are useful, but fresh-device runtime test is separate evidence.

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

## 9. First executable task
Start Phase 00 only. Ask owner only when required for permissions or ambiguity; don't run destructive commands or paid actions. Inspect environment and Git, validate exact project root, check the actual deadline/criteria if organizer link supplied, initialize the repository if empty and appropriate, record missing tools without claiming they exist, define Windows test path, create minimal README/.gitignore and evidence plan. Check these docs against current fixtures and git state. Update all trackers and stop at Phase 00 gate for review. Do not install every dependency at once or start UI/ASR implementation in Phase 00. Document actual environment with rustc --version, cargo --version, node --version, the selected package manager version, OS/arch, native compiler and CMake availability. Verify Tauri platform prerequisites against the official docs before installing. For Windows investigate MSVC/native build tools and WebView runtime/bundling requirements; do not assert compatibility before a real test. Always honor owner approval for environment changes where required.

## 10. Phase 00 verification addendum — 2026-12-26

The canonical project root is /Users/nihalt/Documents/projects/vartha; starter documents were moved here without discarding history. See docs/environment.md for measured tools, docs/development.md for setup and the outstanding Git command, docs/platform-plan.md for the unprovisioned Windows build/runtime path, docs/requirements.md for official-source traceability, and evidence/README.md for data handling. The official guide adds a public repository/open license, demo/photos, cost documentation and AI disclosure to Phase 10 preparation; private proof must stay private. Authenticated submission fields remain unverified. No dependency/model install, CI configuration, UI or ASR implementation is part of Phase 00. A missing Git repository blocks the Phase 00 gate; no owner approval for Phase 01 has been given.
