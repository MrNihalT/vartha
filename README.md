# Vartha

Vartha is a planned offline-first desktop recorder and transcript editor for the Capture the Conversation challenge. It is intended to help organizers turn consenting multilingual discussions into readable, editable records, with Malayalam, English and mixed-language speech as priorities.

Phase 00 bootstrap is **BLOCKED on Git initialization** in the agent workspace. There is no application, installer, transcription engine or downloaded model yet. Phase 01 requires owner approval after the Phase 00 gate passes.

The intended stack is Rust with Tauri 2 and React/TypeScript. Rust will own recording consent, audio, local persistence and inference. Whisper Small (multilingual) and Whisper Large V3 Turbo Q5 are initial evaluation candidates, not validated dependencies or quality claims. CPU inference is the first baseline; acceleration requires measurements.

Start with [AGENTS.md](AGENTS.md), [CODEX.md](CODEX.md), [PROGRESS.md](PROGRESS.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and the latest [HANDOFF.md](HANDOFF.md).

- [Developer setup and current commands](docs/development.md)
- [Actual host inventory and missing tools](docs/environment.md)
- [Windows build and runtime plan](docs/platform-plan.md)
- [Requirements and submission traceability](docs/requirements.md)
- [Evidence handling](evidence/README.md)
- [Phase 00 gate report](evidence/phase-00/gate.md)

Recording and processing functionality is future work. The required design obtains affirmative consent before capture, keeps a visible recording indicator, and processes locally after model provisioning. No audio was recorded or uploaded during bootstrap. Do not add participant recordings, transcripts, credentials, weights or generated binaries to Git. `.gitignore` is a guardrail; review every staged change.

The [official challenge](https://makerfaire.in/makewithmakey/challenges/1) and [sprint guide](https://makerfaire.in/makewithmakey/guide) were checked on 2026-12-26. The verified deadline is 2027-01-20 at 23:59 IST. Submission preparation remains Phase 10; no registration, publication or submission has occurred. An open-source license must be selected before publication; no project license is granted by this bootstrap.

AI disclosure: OpenAI Codex assisted with Phase 00 document review, environment inspection and bootstrap documentation. No AI-generated application behavior or ASR evaluation is claimed. Expand this disclosure as development proceeds.
