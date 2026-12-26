# Vartha

**[Resume the project](RESUME.md)** · [Current gate](evidence/phase-01/gate.md) · [Run the local lab](docs/live-test.md)

On the provisioned Mac, open **Vartha Test.command**. Bilingual provides the live draft. Full phrases checks neighboring sections after Stop. Replay suggestions before accepting them. The [development results](docs/bilingual.md#review-across-adjacent-sections) include regressions. Human-reviewed conversational accuracy remains open.

Vartha is a planned offline-first desktop recorder and transcript editor for the Capture the Conversation challenge. It is intended to help organizers turn consenting multilingual discussions into readable, editable records, with Malayalam, English and mixed-language speech as priorities.

Phase 00 bootstrap is **PASSED** after verified Git initialization and 8/8 bootstrap checks. Phase 01 remains BLOCKED: the Rust CPU CLI now builds offline, both local model weights pass integrity checks, and three supplied recordings have real measurements. The first and third recordings fail quality checks and the multilingual/platform gate is incomplete. No desktop app or installer exists. Phase 02 is not authorized.

The intended stack is Rust with Tauri 2 and React/TypeScript. Rust will own recording consent, audio, local persistence and inference. Whisper Small (multilingual) and Whisper Large V3 Turbo Q5_0 are initial evaluation candidates, not validated dependencies or quality claims. CPU inference is the first baseline; acceleration requires measurements.

Start with [AGENTS.md](AGENTS.md), [CODEX.md](CODEX.md), [PROGRESS.md](PROGRESS.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and the latest [HANDOFF.md](HANDOFF.md).

- [Developer setup and current commands](docs/development.md)
- [First recording results](docs/phase-01-single-recording.md)
- [Phase 01 feasibility history](docs/phase-01-feasibility.md)
- [Phase 01 resume/build/evaluation runbook](docs/phase-01-runbook.md)
- [Actual host inventory and missing tools](docs/environment.md)
- [Windows build and runtime plan](docs/platform-plan.md)
- [Planned host-controlled LAN transcript sharing (Phase 07A)](docs/lan-sharing.md)
- [Requirements and submission traceability](docs/requirements.md)
- [Evidence handling](evidence/README.md)
- [Phase 00 gate report](evidence/phase-00/gate-recheck-20261226.md)

The developer lab supports local microphone and file tests. Product recording and packaging remain future work. The required design obtains affirmative consent before capture, keeps a visible recording indicator, and processes locally after model provisioning. No audio was recorded or uploaded during bootstrap. Host-approved browser/LAN transcript sharing is a later required feature, with expiring codes, local URL/QR, read-only downloads and revocation; it is specified but unimplemented. Do not add participant recordings, transcripts, credentials, weights or generated binaries to Git. `.gitignore` is a guardrail; review every staged change.

The [official challenge](https://makerfaire.in/makewithmakey/challenges/1) and [sprint guide](https://makerfaire.in/makewithmakey/guide) were checked on 2026-12-26. The verified deadline is 2027-01-20 at 23:59 IST. Submission preparation remains Phase 10; no registration, publication or submission has occurred. An open-source license must be selected before publication; no project license is granted by this bootstrap.

AI disclosure: OpenAI Codex assisted with bootstrap research, Rust PoC source and developer evaluation tooling. This includes the local speech lab and its evaluation scripts. Three private recordings were tested without human references. Public reference measurements are development checks. No fabricated transcripts or benchmarks. Expand this disclosure as development proceeds.
