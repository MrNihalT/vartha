# Evidence rules

Commit sanitized reports with phase, timestamp, exact command, per-command exit codes, host/target, limitations and artifact references. A successful report-generation command is not proof that its probes or acceptance gate passed. Preserve dated results; use a new filename on rerun.

Current Phase 00 evidence: [fresh inventory](phase-00/environment-recheck-20261226.json), [executed 8/8 validation](phase-00/validation-recheck-20261226.json), [starter file hashes](phase-00/starter-sha256.json) and [passed gate report](phase-00/gate-recheck-20261226.md). The [first inventory](phase-00/environment.json) and [historical blocked gate](phase-00/gate.md) remain preserved. The initial Git failure is preserved in [repository-init.txt](phase-00/repository-init.txt).

Later evaluation reports must identify engine/model version and SHA-256, license/source, settings, fixture authorization, duration, wall time, real-time factor, memory measurement method, language/reference normalization and reviewer findings. Compare models on identical files. Synthetic compiler/audio fixtures cannot pass a real-discussion gate.

Keep real audio, transcripts, consent records with personal information, reviewer-only videos and private screenshots outside the repository. Use anonymous fixture IDs and consented/redacted summaries here. Only explicitly approved, licensed synthetic or consented fixtures may be checked in. No raw environment dumps or secrets. Check Git status and staged diff before commits; ignore rules cannot identify every sensitive file.

Historical Phase 01 provisioning evidence includes [blocked gate](phase-01/gate.md), [failed provisioning](phase-01/provision-attempts.json), [engineering checks](phase-01/checks-increment2.json), [live access recheck](phase-01/access-recheck.json) and [unmeasured benchmark status](phase-01/benchmark-status.json). This early snapshot predates the speech benchmarks. When actual runs become possible, the harness writes private transcripts/logs/measurements under ignored private/phase-01/; review/redact before publishing aggregates. Model metadata is not local-byte verification, requested Metal is not verified execution, and build attempts stopping at dependency resolution are not compilation.

The [two-recording measurements](phase-01/pair/results.json) and [report](../docs/phase-01-pair.md) follow the [pause manifest](phase-01/pause-20261227.json).

## Current Phase 01 evidence

Read the [gate](phase-01/gate.md), [combined review counts](phase-01/context.json) and [comparison protocol](../docs/bilingual.md#review-across-adjacent-sections). The earlier [strict review](phase-01/review.json) used whole clips. Compare modes on identical inputs within a report. Participant recordings remain unscored without human references.
