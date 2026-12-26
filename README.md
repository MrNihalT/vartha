# Vartha

**[Resume the current session](RESUME.md)** · [Mac app guide](docs/mac-evaluation.md) · [Phase 01 gate](evidence/phase-01/gate.md)

Vartha is an offline speech recorder and transcript editor for Malayalam, English and mixed conversations. The current native Mac build is a local evaluation app. **The Mac source, training files and newest handoff are uncommitted.** Continue in the existing working folder on this Mac.

## Use the Mac app

Open `~/Applications/Vartha Mixed 4.app` in Finder. Choose **Malayalam**, **Malayalam + English** or **English**. Import a recording or obtain consent from everyone before recording. Stop to transcribe. Replay and edit the draft, then save text before clearing or rerunning. The app bundles the recognizers and runtime. It needs no browser or internet connection.

For Malayalam, start with **Spelling on** and **Tuned Malayalam off**. The [trained decoder](docs/mac-evaluation.md#training-and-evaluation) used 814 public clips. It did not consistently improve word accuracy. The next task is to check everyday Malayalam, endings and language switches against independently reviewed speech while keeping English stable.

## Development status

Phase 00 passed. Phase 01 remains blocked on quality and platform checks. The SwiftUI app is an Apple Silicon experiment. The separate [browser lab](docs/live-test.md) supports live comparisons via **Vartha Test.command**. The planned cross-platform product retains the Rust core. No production model, distributable installer or Phase 02 approval exists.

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

The developer lab supports local microphone and file tests. Physical microphone capture and distribution packaging still need validation. The required design obtains affirmative consent before capture, keeps a visible recording indicator, and processes locally after model provisioning. No audio was recorded or uploaded during bootstrap. Host-approved browser/LAN transcript sharing is a later required feature, with expiring codes, local URL/QR, read-only downloads and revocation; it is specified but unimplemented. Do not add participant recordings, transcripts, credentials, weights or generated binaries to Git. `.gitignore` is a guardrail; review every staged change.

The [official challenge](https://makerfaire.in/makewithmakey/challenges/1) and [sprint guide](https://makerfaire.in/makewithmakey/guide) were checked on 2026-12-26. The verified deadline is 2027-01-20 at 23:59 IST. Submission preparation remains Phase 10; no registration, publication or submission has occurred. An open-source license must be selected before publication; no project license is granted by this bootstrap.

AI disclosure: OpenAI Codex assisted with bootstrap research, Rust PoC source and developer evaluation tooling. This includes the Mac evaluation app, Malayalam training pipeline and browser lab. Three private recordings were tested without human references. Public reference measurements are development checks. No fabricated transcripts or benchmarks. Expand this disclosure as development proceeds.
