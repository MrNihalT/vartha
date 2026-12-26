# Evidence rules

Commit sanitized reports with phase, timestamp, exact command, per-command exit codes, host/target, limitations and artifact references. A successful report-generation command is not proof that its probes or acceptance gate passed. Preserve dated results; use a new filename on rerun.

Phase 00 uses [the environment inventory](phase-00/environment.json), [starter file hashes](phase-00/starter-sha256.json) and [gate report](phase-00/gate.md). The initial Git failure is preserved in [repository-init.txt](phase-00/repository-init.txt).

Later evaluation reports must identify engine/model version and SHA-256, license/source, settings, fixture authorization, duration, wall time, real-time factor, memory measurement method, language/reference normalization and reviewer findings. Compare models on identical files. Synthetic compiler/audio fixtures cannot pass a real-discussion gate.

Keep real audio, transcripts, consent records with personal information, reviewer-only videos and private screenshots outside the repository. Use anonymous fixture IDs and consented/redacted summaries here. Only explicitly approved, licensed synthetic or consented fixtures may be checked in. No raw environment dumps or secrets. Check Git status and staged diff before commits; ignore rules cannot identify every sensitive file.
