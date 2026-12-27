# Cross-agent handoff (append only)

## HND-0000 — 2026-12-26 IST — Planning assistant → Codex
Phase 00 NOT_STARTED; 0/9 required and 0/2 optional phases passed. This is a documentation-only starter kit. No Vartha Git commit, toolchain, installed model, or code has been verified. Extract into a dedicated Vartha repository, not the research repository. Inspect actual files, branch and environment. No known partial software changes. Start Phase 00 only using CODEX.md. Do not claim any implemented features. Organizer submission link and Windows testing access need verification.

Receipt template: timestamp | receiving agent | observed root/branch/HEAD/status | reconciliation/discrepancies | active phase and exact resume task.

Session handoff template:
- HND-ID / ISO timestamp / agent → next agent
- Phase, gate state, required and optional counts
- Root/branch/HEAD; dirty and untracked files
- Verified work and evidence paths
- Incomplete work, exact file/line/command
- Tests executed, exits, failures, commands still needed
- Toolchain/model/manifest versions
- Risks, decisions, do-not-repeat work, owner actions
- Next smallest task and expected result

## HND-0001 — 2026-12-26 IST — Planning assistant → Codex
Rust-first revision per owner request; Phase 00 NOT_STARTED, 0/9 required and 0/2 optional phases passed. Preferred core Rust, Tauri UI with React/TypeScript, candidate whisper-rs/cpal/rusqlite crates. No code or tools verified. Start Phase 00 toolchain and platform inventory in the dedicated Vartha folder. Do not continue with Flutter or require developer tools on user devices. See DEC-0001 and CHG-0001.

## HND-0002 — 2026-12-26T22:17:15.204878+05:30 — Codex receipt and bootstrap checkpoint
Validated all nine starter documents; actual workspace /Users/nihalt/Documents/projects/vartha was not a Git repository (exit 128). Documents were nested one directory too deep; moved them to root preserving original bytes (hash inventory in evidence/phase-00/starter-sha256.json). No previous code or completed phases to repeat. Phase 00 IN_PROGRESS, 0/9 required, 0/2 optional. Next: git init -b main; persist inventory and complete Phase 00 documentation/checks. No models/audio/dependencies acquired. Windows access not confirmed.

## HND-0003 — 2026-12-26T22:21:00.970262+05:30 — Codex interim checkpoint
Phase 00 BLOCKED, 0/9 required, 0/2 optional. Actual root /Users/nihalt/Documents/projects/vartha; no Git branch/HEAD/status exists because git init -b main was denied by .git write restriction (exit 1). No bypass attempted. New bootstrap docs, inventory script, raw evidence and ignore/attribute rules exist; root trackers and CODEX.md updated (CHG-0003, DEC-0002–0004). All files remain uncommitted. Environment persisted at evidence/phase-00/environment.json; four compiler smoke commands passed, missing/error probes retained. Official challenge and 2027 deadline verified, Windows access unassigned. No application/model or installation. Exact next task: finish independent relative-link/provenance/privacy-ignore and gate checks, write evidence/phase-00/gate.md, then update final trackers. Owner needs to initialize Git or enable metadata writes before Phase 00 can pass; do not start Phase 01.

## HND-0004 — 2026-12-26T22:23:24.334713+05:30 — Codex → owner / next agent — Phase 00 final checkpoint

- Phase 00 **BLOCKED** solely on missing root Git repository; 0/9 required and 0/2 optional phases passed. All other Phase 00 bootstrap checks complete. No Phase 01 permission or implementation. Read PROGRESS.md and evidence/phase-00/gate.md first.
- Root: /Users/nihalt/Documents/projects/vartha. Branch: none; HEAD: none; no commits or remotes. git init -b main failed exit 1 (Operation not permitted); Git read probes exit 128. Managed workspace .git writes are denied. No escalation/review rejection or alternative metadata directory was used. Status/diff unavailable without a repository; all project files uncommitted. Preexisting .DS_Store preserved, excluded by .gitignore.
- Completed: all nine starter docs read before work, normalized to root with original SHA-256 provenance; README, privacy/build ignores and line-ending rules; reproducible sanitized inventory; actual toolchain compiler smoke checks; official Tauri prerequisite review; challenge and year/deadline/submission traceability; Windows native build/runtime plan; evidence policy and gate report. CODEX.md 1.2 reflects verified deadline and explicit Small/Large V3 Turbo Q5 comparison. Decisions DEC-0002–0004; changes CHG-0002–0004. No application/model/dependency installation, remote, push, recording, publishing or submission.
- Evidence: evidence/phase-00/environment.json (per-probe exits), repository-init.txt, starter-sha256.json, gate.md, validation.json and validation-final.json. Inventory script exit 0, four Rust/Clang compile/run checks exit 0. Final validation 7/8: sole outstanding actual_repository_isolation failure (exit 128). First Markdown scan flagged its own report before generation; rerun passed all links; original retained. All 31 ignore cases passed in a disposable isolated fixture, then removed. Direct sysctl probes failed exit 1; Node os API supplied hardware. CMake absent; xcodebuild exit 1 with CLT selected. No Tauri/ASR/application or Windows tests run.
- Environment: macOS 27.3.1 arm64, Apple M5/10 logical CPUs/16 GiB, free disk 798,720,000,000 bytes at inventory; rustc/cargo 1.99.1, stable-aarch64-apple-darwin (only target installed), rustfmt/clippy available; Node 24.22.1/npm 11.19.1; Apple clang 21, CLT macOS SDK 27.3. These are observations, not committed dependency pins. Models/engine: none selected or installed; Whisper Small and Large V3 Turbo Q5 candidates require Phase 01 releases/hashes/licenses/quantization/settings and authorized identical language fixtures.
- Exact next command, from a normal terminal with root Git-metadata write permission: cd /Users/nihalt/Documents/projects/vartha then git init -b main. Alternatively enable permitted agent metadata writes. Follow docs/development.md, section Resolve the Git blocker: git rev-parse --show-toplevel; git status --short --branch; git remote -v. Expected root is this directory, branch main, no unexpected remote. Inspect/stage only reviewed safe files if committing is permitted. Record actual exits/status/commit and append new CHG/HND entries. Only then mark 00 PASSED and report for owner approval. Do not repeat init unchanged under the current restriction; do not continue Phase 01 on the basis of this checkpoint.
- Open resources/decisions: Windows x64 runner/device/tester not assigned; no CI/remote provisioned. Organizer URL was found independently; authenticated submission fields remain unverified. Confirm software-only photos/BOM expectations, public code license (not yet granted), naming and signing/hosting before release. Official deadline is 2027-01-20 at 23:59 IST; recheck rules before submission. Owner must authorize the next phase after gate completion.
- Do not repeat completed bootstrap, restore nested starter folder, introduce Flutter, use synthetic evidence for a real-discussion gate, or claim Windows compatibility/ASR results. Keep participant data private and recording consent mandatory.

Files present and uncommitted at handoff (all attributable to starter move/Phase 00; no application code):

- .gitattributes
- .gitignore
- AGENTS.md
- CHANGELOG.md
- CLAUDE.md
- CODEX.md
- DECISIONS.md
- GEMINI.md
- HANDOFF.md
- PROGRESS.md
- PROMPTS.md
- README.md
- docs/development.md
- docs/environment.md
- docs/platform-plan.md
- docs/requirements.md
- evidence/README.md
- evidence/phase-00/environment.json
- evidence/phase-00/gate.md
- evidence/phase-00/repository-init.txt
- evidence/phase-00/starter-sha256.json
- evidence/phase-00/validation-final.json
- evidence/phase-00/validation.json
- scripts/inventory_environment.py

## HND-0005 — 2026-12-26T22:30:27.786670+05:30 — Codex receipt / Phase 00 revalidation
Read current Markdown and inspected actual Git. Owner resolved prior Git blocker outside the agent: root /Users/nihalt/Documents/projects/vartha, main tracking origin/main, HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365 (Initial commit). Entry status clean; local tracking ref counts 0 ahead/0 behind (no network fetch). Existing origin https://github.com/MrNihalT/vartha.git observed, not created/fetched/pushed by this agent. Previous BLOCKED snapshots are historical, pending full revalidation before PASSED. Plan: rerun inventory/compiler probes, actual-root ignore/provenance/links/isolation checks; document owner-requested LAN sharing and tests in future required Phase 07A after Phase 07; synchronize docs/trackers, then wait before Phase 01. No sharing implementation or phase advance authorized.

## HND-0006 — 2026-12-26T22:33:25.702632+05:30 — Codex interim specification checkpoint
Phase 00 IN_PROGRESS, 0/10 required, 0/2 optional. Git entry receipt in HND-0005; main/HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365 unchanged, documentation/evidence edits uncommitted. Fresh inventory saved to evidence/phase-00/environment-recheck-20261226.json (exit 0; compiler smokes all pass; known CMake/sysctl/CLT findings retained). CODEX.md 1.3, DEC-0005 and docs/lan-sharing.md specify required future Phase 07A after core 00–07 with SH-01–SH-11 tests; optional online extension remains future scope. No listener/crate/dependency/QR or sharing tests implemented. Next: rerun actual-root Phase 00 checks, then save gate pass only if all execute successfully, update snapshot/README/gate/handoff and stop before 01.

## HND-0007 — 2026-12-26T22:36:33.462706+05:30 — Codex → owner / next agent — Phase 00 PASSED

- Phase 00 PASSED after executed 8/8 bootstrap checks; required 1/10, optional 0/2. Phase 01 NOT_STARTED and explicitly awaiting owner approval. Do not treat this handoff as approval. New required Phase 07A sharing is specified only, after core 00–07 pass, before final 10; optional 08/09 unchanged and optional online extension remains future scope.
- Actual root /Users/nihalt/Documents/projects/vartha; main, HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365 (Initial commit); metadata inside this root/.git. Owner resolved earlier Git init failure and added existing origin https://github.com/MrNihalT/vartha.git. Entry clean, local HEAD...origin/main refs 0/0. No fetch/push, remote visibility check, init retry, metadata mutation or commit by agent. New docs/evidence uncommitted; full dirty list below. No other owner edits were present or discarded.
- Verified work: fresh sanitized tool/compiler inventory, actual-repository isolation/ignore checks, provenance and links, official challenge/submission/Tauri-source recheck, current setup/requirements/platform docs, CODEX.md 1.3, DEC-0005 LAN requirement and DEC-0006 gate closure, CHG-0005–0007. Prior blocked evidence and append-only history retained.
- Evidence: evidence/phase-00/environment-recheck-20261226.json (inventory exit 0, per-probe exits retained), validation-recheck-20261226.json (validator exit 0, 8/8 pass, exact Git/ignore commands), gate-recheck-20261226.md (current gate); original reports remain historical. All 31 actual-root ignore cases pass, four entry hashes unchanged, all nine starter docs retained, fresh Rust/Clang compile/run probes exit 0. git diff --check exit 0 during checks. No application/UI/ASR/model/install/Windows/sharing tests executed.
- Environment unchanged: macOS 27.3.1 arm64, Apple M5/10 logical CPUs/16 GiB RAM, free 798,720,000,000 bytes; Rust/Cargo 1.99.1, Node24.22.1/npm11.19.1, Apple clang21, CLT SDK27.3. Only Rust aarch64-apple-darwin target. CMake/Ninja/Tauri CLI absent from PATH; direct sysctl denied, Node os API supplied hardware; xcodebuild fails with CLT selected. No tools/models installed. These are inventory, not dependency pins.
- Sharing requirement: docs/lan-sharing.md and CODEX.md section3.1/Phase07A specify embedded Rust/Axum candidate with local assets, explicit host approval of immutable transcript snapshots, expiring access code/local URL/locally generated QR, read-only browser viewing/approved downloads, per-peer/global resource/rate limits, selected LAN-interface binding, revocation of codes plus derived browsers, no raw recordings/host files/Tauri administration and no automatic publication. Separate recording/sharing permission, HTTP trust limits and inability to recall recipient copies are explicit. SH-01–SH-11 acceptance tests all NOT RUN. Axum0.8.9/Tower0.5.3 docs observed; no dependencies pinned/installed and no sharing crate, server, QR, code or route created. Optional online sharing needs future design/approval.
- Exact next action: wait for owner Phase01 approval. After approval run git status --short --branch; read CODEX.md Phase01 and latest PROGRESS/DECISIONS/HANDOFF before edits. Then verify needed ASR native prerequisites and authorized identical English/Malayalam/code-switch fixtures, compare multilingual Whisper Small and Large V3 Turbo Q5 with real versions/hashes/licenses/settings/timing/memory, and obtain Windows smoke evidence or explicitly block cross-platform claim. Do not implement sharing during Phase01. No ASR engine/model baseline exists yet.
- Owner resources later: Windows runner/device/tester unassigned; no CI configured; authenticated submission fields/software-only photos/BOM interpretation, open-license selection, naming/signing/hosting remain unresolved. Official deadline 2027-01-20 23:59 IST confirmed; no registration/submission/account action. Missing tools/resources do not waive future gates.
- Do not restart 00, reinitialize Git, rewrite past failures, claim remote/public visibility or passed Windows/ASR/sharing tests, or expose private recordings. No real participant data acquired.

Git status --short at checkpoint (all changes from this session):

```text
 M CHANGELOG.md
 M CODEX.md
 M DECISIONS.md
 M HANDOFF.md
 M PROGRESS.md
 M README.md
 M docs/development.md
 M docs/environment.md
 M docs/platform-plan.md
 M docs/requirements.md
 M evidence/README.md
 M evidence/phase-00/gate.md
?? docs/lan-sharing.md
?? evidence/phase-00/environment-recheck-20261226.json
?? evidence/phase-00/gate-recheck-20261226.md
?? evidence/phase-00/validation-recheck-20261226.json
```

Final post-documentation audit — 2026-12-26T22:37:10.791554+05:30: inline Python audit exit 0; all 18 Markdown files have resolving relative links, append-only CHANGELOG/DECISIONS/HANDOFF prefixes and all original raw evidence bytes preserved, historical gate body retained, Python syntax valid, 11 future sharing acceptance rows present/unrun, no application manifests/crates/models, current progress/gate consistent; git diff --check exit 0. No additional dirty paths created by this audit.

## HND-0008 — 2026-12-26T22:40:57.564822+05:30 — Codex Phase 01 receipt
Owner approved Phase 00 and authorized Phase 01 only. Read all 18 project Markdown files and verified main/HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365. Entry dirty paths match all 16 Phase 00 changes from HND-0007; none discarded. Requested git add checkpoint failed exit 128: cannot create .git/index.lock (Operation not permitted). Backup: evidence/phase-01/phase00-snapshot.json, phase00-working-tree.patch and ignored .cache/checkpoints/phase00-approved.tar.gz. These are not a commit. CMake not on PATH or known app/Homebrew locations, no cached Cargo registry; shell curl crates.io fails DNS exit 6. No escalation attempted. Plan: inspect upstream versions/APIs/licenses/model metadata; implement minimal reusable Rust adapter and evaluation tooling as environment permits; request authorized language/reference fixtures and Windows access; run actual tests, persist raw failures/results and never pass the gate without real inference. Network/metadata permissions are pending; no paid or elevated installs authorized automatically.

## HND-0009 — 2026-12-26T22:49:27.974192+05:30 — Codex Phase01 source/testing checkpoint
Phase01 IN_PROGRESS but native build/provisioning/resources blocked, 1/10 required,0/2 optional. Phase00 approved and preserved in evidence/phase-01/phase00-snapshot.json plus phase00-working-tree.patch and ignored archive. No commit: .git/index.lock forbidden. Source workspace and modular native adapter/CLI plus model manifest/provision/accuracy/benchmark helpers exist; exact files CHG-0009. Native integration unbuilt, no lock or local models. Evidence checks-increment1.json (fmt0, Python9pass, Rust-domain5pass; Cargo operations101 missing hound); provision-attempts.json (online Cargo101 DNS; Small download1 DNS); metal-device-probe.json (compile0, run2 no exposed device). Windows PowerShell check prepared, unrun, cross-target check blocked before compilation. Current docs still need final 01 snapshot/feasibility report/runbook and gate update; do not claim passed. Owner async requests for authorized language/reference files, Windows access and Git/network permissions remain unresolved. Resume with environment/resources if supplied, otherwise finish honest BLOCKED report/hand-off. Do not add desktop, diarization, summaries or sharing.

## HND-0010 — 2026-12-26T22:58:26.885797+05:30 — Codex report/resource checkpoint
Phase01 acceptance BLOCKED; source/helper independent checks pass, native integration unbuilt. Owner async answers: evaluate all3 languages, recordings will be added later (paths/authorization/reference text pending); no Windows access arranged; will enable workspace Git/network (not yet proven). Do not repeat sample request now. Feasibility/runbook/gate/status/source metadata saved; exact normal-terminal Phase00 commit recipe uses frozen indexed patch without overwriting Phase01 working tree. CHG-0010 records UTF-8/lock provenance and11 Python tests. Original5 Rust-domain tests pass; Cargo native tests remain resolution-blocked101; no model or recommendation. Current main/HEAD initial, all work uncommitted, Phase00 artifacts preserved. Next: one actual Git/network availability recheck if owner changed access, finish final tracker/README/CODEX sync and audits; if still blocked, save final handoff. No Phase02 advance.

## HND-0011 — 2026-12-26T23:02:15.596350+05:30 — Codex → next agent — Phase 01 BLOCKED, resumable

- Scope/authorization: owner approved Phase 00 and requested Phase 01 only. Phase 00 remains PASSED; Phase 01 BLOCKED, required 1/10, optional 0/2. Do not mark native PoC or gate complete or advance 02. No desktop, capture, diarization, summary or LAN implementation.
- Actual root /Users/nihalt/Documents/projects/vartha; main, HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365 (Initial commit), origin unchanged. Git staging and frozen-patch actual index application denied exit 128 (.git/index.lock); no commit/push/metadata workaround. A read-only git apply --cached --check succeeds. Latest live recheck still curl exit 6 (index.crates.io DNS) and CMake absent. Raw access-recheck.json. Owner says they will enable permissions/network; do not assume done.
- Preserve prior work: all 16 approved Phase 00 dirty paths were snapshotted before Phase 01 updates in evidence/phase-01/phase00-snapshot.json and phase00-working-tree.patch, plus ignored .cache/checkpoints/phase00-approved.tar.gz. Every archive member verified against original hash; no reset/discard. Runbook gives normal Git indexed-patch recipe to commit just the frozen Phase 00 content while retaining current Phase 01 working files. If HEAD/index changed, reconcile instead.
- Source checkpoint: root Cargo workspace, crates/asr (domain/model/WAV/Whisper engine) and tools/asr-cli; exact direct whisper-rs 0.16.0, hound 3.5.1, sha2 0.10.9, serde_json 1.0.157. Declared minimum Rust 1.88; actual host 1.99.1. No Cargo.lock: both offline and online generation failed registry resolution. Native adapter/CLI not type-checked, linked or run. Actual compile/API errors may remain; do not trust format/metadata as integration. PoC synchronous/bounded, no download/network during inference source path, strict 16 kHz mono PCM16 WAV up to 10 min, auto language/no translation and original-script segments. Timestamp/raw-bound rules tested independently. Metal feature requests GPU but cannot verify actual execution; acceleration_verified false until logs prove it.
- Developer tools: scripts/provision_models.py (explicit download, streamed hash/size, atomic installation), evaluation.py (NFC/casefold, punctuation spaces, preserve marks/joiners, WER and code-point CER), benchmark_asr.py (authorized all-three-language fixtures, reviewed lock, private raw stdout/stderr/measurements, warm-up + three trials, OS-deny-network mode and available macOS RSS), check-windows.ps1 (native MSVC build/help smoke). PowerShell unparsed/unrun here; no Windows access. Python helpers never end-user dependencies. tests/fixtures.manifest.example.json is pending and intentionally rejected, not actual data.
- Models: models/manifest.json pins observed upstream revision 5359861c739e955e79d9a303bcbc70fb988958b1 and expected Small bytes 487601967 / SHA 1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b; Turbo Q5_0 bytes 574041195 / SHA 394221709cd5ad1f40c46e6031ca61bce88931e6e088c188294c6d5a55ffa7e2. These are pointer metadata, not local hash results. Exact-revision pointer web access failed, pinned file download still must verify. Explicit Small download attempt failed DNS; no weights/partial files installed. Maintained wrapper upstream Codeberg, package Unlicense; weights/code MIT metadata reviewed. Full fetched transitive/native license/source identity and notices remain pending. No measured baseline chosen.
- Executed tests/evidence: evidence/phase-01/checks-increment1.json (format0, Python9 pass, Rust-domain5 pass; native lock/clippy/test/Windows target attempts101 missing hound); checks-increment2.json (expanded Python11 pass, metadata/fmt0, patch stat parse0, all16 archive hashes match, diff check0); provision-attempts.json (online Cargo101 DNS, Small provision1 DNS, Mac-only installed target); metal-device-probe.json (native probe compile0/run2 no device exposed). This says nothing about physical M5 Metal capability or GPU inference. final-audit.json passes source/docs audit: 21 Markdown files linked, Python/TOML syntax, private-ignore/preservation/format checks; native integration remains UNBUILT. No actual speech results; benchmark-status.json says0 runs/null time/RTF/RSS/WER/CER. No model recommendation. No raw ASR benchmarks exist to preserve yet.
- Owner replies: all three languages in scope; recordings will be added later. Exact audio paths, participant consent or dataset-license basis and human references pending. Do not repeat the request now or synthesize a substitute. Owner confirms no Windows build access arranged. Owner intends to enable Git/network, but last measured recheck still restricted. No elevated installation or automatic approval-review rejection occurred. Future CMake installer privilege requirements need actual assessment/approval if elevated.
- Resume exactly: docs/phase-01-runbook.md, starting Frozen Phase 00 checkpoint. Wait for changed access/resources; then git status --short --branch, verify HEAD/index, apply reviewed frozen patch to index and commit if permitted. Resolve CMake in a permitted user-local/normal setup, generate/review Cargo.lock, fetch native sources and run real fmt/clippy/test/build. Then obtain authorized identical English/Malayalam/natural-mixed WAV/reference fixtures, verify both model files, run CPU and actual supported Metal comparisons with network denied/disconnected, measure time/RTF/RSS/accuracy and human readability. Obtain native Windows build report or explicitly retain platform block; successful compilation is separate from actual inference/installed runtime. Update the report/gate with genuine results before recommending a model. Stop for owner review after 01 eventually passes.
- Current report/docs: docs/phase-01-feasibility.md, docs/phase-01-runbook.md, evidence/phase-01/gate.md; master CODEX.md1.4 and DEC-0007–0008. Latest CHG-0011; final source audit details below. Original Phase 00 raw evidence/history unchanged. Current dirty paths follow; all are approved Phase 00 work plus this Phase 01 session.

```text
 M .gitignore
 M CHANGELOG.md
 M CODEX.md
 M DECISIONS.md
 M HANDOFF.md
 M PROGRESS.md
 M README.md
 M docs/development.md
 M docs/environment.md
 M docs/platform-plan.md
 M docs/requirements.md
 M evidence/README.md
 M evidence/phase-00/gate.md
?? Cargo.toml
?? crates/asr/Cargo.toml
?? crates/asr/src/domain.rs
?? crates/asr/src/engine.rs
?? crates/asr/src/lib.rs
?? crates/asr/src/model.rs
?? docs/lan-sharing.md
?? docs/phase-01-feasibility.md
?? docs/phase-01-runbook.md
?? evidence/phase-00/environment-recheck-20261226.json
?? evidence/phase-00/gate-recheck-20261226.md
?? evidence/phase-00/validation-recheck-20261226.json
?? evidence/phase-01/access-recheck.json
?? evidence/phase-01/benchmark-status.json
?? evidence/phase-01/checks-increment1.json
?? evidence/phase-01/checks-increment2.json
?? evidence/phase-01/final-audit.json
?? evidence/phase-01/gate.md
?? evidence/phase-01/metal-device-probe.json
?? evidence/phase-01/phase00-snapshot.json
?? evidence/phase-01/phase00-working-tree.patch
?? evidence/phase-01/provision-attempts.json
?? evidence/phase-01/upstream-metadata.json
?? models/manifest.json
?? scripts/benchmark_asr.py
?? scripts/check-windows.ps1
?? scripts/evaluation.py
?? scripts/provision_models.py
?? tests/fixtures.manifest.example.json
?? tests/test_phase01_tools.py
?? tools/asr-cli/Cargo.toml
?? tools/asr-cli/src/main.rs
```

## HND-0012 — 2026-12-26T23:19:29.065213+05:30 — Codex single-recording receipt
Read instructions/current trackers/handoff and verified read-only Git status. Preserve all existing dirty changes and newly owner-supplied Cargo.lock/cache/weights. User explicitly authorizes local evaluation of one file in private/audio/ and forbids Git/DNS repair now; this overrides older resume steps. Found private/audio/malayalam.opus (original preserved); local CMake, Cargo.lock, 50 cached crates and both exact-size candidate weights now exist. Validate rather than assume build/integrity. Plan receipt evidence/phase-01/single-audio/receipt.json. Initial file detects Ogg/Opus mono48k input header; afinfo cannot open (exit1), so inspect container and seek existing local decoder. No language inferred from filename. Next verify hashes/offline build, normalize privately using available decoder, actual model comparison if possible; no cloud, new audio capture, download, Git write or phase advance.

## HND-0013 — 2026-12-26T23:32:01.346338+05:30 — Codex actual-decode checkpoint
Preserve original private/audio/malayalam.opus and new owner-supplied cache/lock/weights. Offline CPU build0, both local model integrity checks pass. Private conversion script private/phase-01/single-audio/normalize-opus.py used existing installed decoder (Firefox162, Opus version unknown; binary hash recorded), Apple SRC127, pre-skip/initial granule per RFC7845; normalized sample-001-16k-mono.wav29.8535sec and original hash unchanged. First runs preserved: Small actually decoded/detectedml then strict native UTF-8 failed; Turbo auto en output hyphens. time-l failed kern.clockrate RSS query, exit1. New source diagnostics/tests just patched (domain/engine/lib/CLI), not yet validated. Next cargo fmt/test/clippy/build strictly offline, then one-child-per-run resource measurements and inspect actual private text/encoding diagnostics. Do not confuse first timings/failures with final comparison, do not repair Git/DNS, do not infer full multilingual results or advance02.

## HND-0014 — 2026-12-26T23:42:58.421131+05:30 — Codex single-recording result checkpoint
All real initial/final runs saved. Final code preserves invalid UTF-8/raw bytes/rejected timestamps as diagnostics; does not relax bounds or approve text. native-checks-preserve-rejections.json shows7 tests/Clippy/release all pass. Actual model invocations7 incl3 initial problematic attempts,4 final paired auto/ml rows in comparison.json. Automatic Small4.913756sec741.266MiB (English prose + corrupt invalid-byte tail, native29–59sec rejected); Turbo7.261045sec922.312MiB (hyphens). Explicit ml diagnostics English/repetitive, all4 outputs0 Malayalam code points. Owner reports Malayalam/English/no reference. Original unchanged, normalized29.8535sec. All raw text/logs/measurements and comparison.md private under private/phase-01/single-audio. Report docs/phase-01-single-recording.md. DEC-0010/CHG-0014, gate BLOCKED/no02. Current remaining task: sync stale snapshot/report/gate/README/runbook pointers to new evidence and final docs/ignore/source-preservation audit, then final resumable HND. Do not start more model tuning or Git/DNS repair.

## HND-0015 — 2026-12-26T23:46:53.994288+05:30 — Codex → next agent — Single-recording probe complete, Phase 01 BLOCKED

- Scope: owner requested initial local evaluation of one new recording, preserving original. Explicitly no Git permission/DNS remediation now. Follow this newer constraint over old checkpoint/runbook repair recipes. Phase 00 approved/PASSED, Phase 01 BLOCKED, required1/10, optional0/2. No Phase02/UI/recording/diarization/summary/LAN implementation. No model qualifies as default.
- Root /Users/nihalt/Documents/projects/vartha, main, HEAD7dd01ff812c149c1240a9241ba61ae921c7f4365 unchanged. All earlier dirty work preserved, including owner-supplied new Cargo.lock/cache/weights/CMake. No staging/commit/index-lock tests, fetch/push, DNS probes/repair, downloads/installations or permission changes this session. Read-only status/ignore/diff used only. Prior frozen Phase00 patch/archive still intact; logical commit stays deferred.
- Audio: private/audio/malayalam.opus,70887bytes, original SHA a0da65172455e7c99575b3e8f890c851a347cabe963191f69a7e1ee8a515412d unchanged. Owner describes Malayalam and English; no reference transcript. No independent source listening/accuracy review. Original Ogg/Opus mono48k header; last PCM timestamp29.860sec, normalized decoded PCM29.8535sec after pre-skip312 and initial granule312. Private source/converted files never committed/uploaded; no new audio capture.
- Successful conversion: existing Firefox162 libgkcodecs/libmozglue used through libopus API, then Apple afconvert SRC127 on decoded PCM. Decoder reports version unknown; binary hash in audio-conversion.json. All249 packets returned expected frame counts, no concealment requested. RFC7845 pre-skip applies even with nonzero initial granule; no silence padding. Ogg CRC not independently verified. One-off converter private/phase-01/single-audio/normalize-opus.py; outputs sample-001-decoded-48k-mono.wav and sample-001-16k-mono.wav. The16k file is monoPCM16,477656frames, SHA6621b56e9928606ab02b9a878629d04e0fc31f8e1f076ab8cbf12cadeba57f08. Converter refuses overwrite: do not rerun blindly. Earlier afinfo/afconvert source-open failures, Chrome CLI abort and unavailable browser host did not convert or upload anything; successful local decoder route is documented. This is not a Vartha Firefox/Python/browser runtime dependency.
- Actual current resources: CMake4.5.2, project .cache/cargo, existing Cargo.lock, both model weights. Small487601967bytes and TurboQ5_0 574041195bytes match manifest SHA values, evidence model-integrity.json. Old registry local_status labels are stale metadata, not runtime truth. Native package whisper-rs0.16.0/sys0.15.0 embeds whisper.cpp1.8.3. CPU release binary target/cpu/release/vartha-asr actually builds/runs from cached dependencies under --locked --offline, CARGO_HOME=.cache/cargo, CARGO_TARGET_DIR=target/cpu, CARGO_NET_OFFLINE=true, LIBCLANG_PATH=/Library/Developer/CommandLineTools/usr/lib,4 build jobs. Full dependency/native/license/clean-checkout review still pending.
- Native source changes: domain.rs decode_native_text explicitly flags malformed bytes; two regression tests cover invalid UTF8 and split code points. engine.rs collects literal joined native text, language code, encoding warnings/raw hex and rejected native segments. Domain timestamp bounds unchanged; rejected segments are not in validated segments. CLI exports native version/detection/diagnostics with transcript_review_required=true. Exit0 means diagnostic execution succeeded, not transcript approval. Raw rejected/unapproved output must not be published or treated as corrected transcript.
- Executed checks: locked offline CPU build0; seven native Rust tests pass; workspace Clippy all-targets -Dwarnings0; fmt0. Raw evidence/phase-01/single-audio/cpu-build.*, native-checks-after-encoding-fix.json and native-checks-preserve-rejections.json. No Tauri/installer/Windows/Metal execution. Host macOS arm64/AppleM5/16GiB observed inventory; native CPU/BLAS logs with GPU disabled,4 decoder threads (not a global BLAS thread bound).
- Real run accounting: seven actual model invocations. Two initial time-l probes: Small decoded/detectedml but strict UTF8 extraction failed; Turbo emitted JSON/hyphens but time-l failed kern.clockrate access, no RSS. One intermediate UTF8-fixed Small probe then rejected timestamp bounds. Retain all three failures/probes, excluded from final comparison. Four final same-file measurements: auto and explicit ml diagnostic for each candidate, one run/condition, no cache clearing/statistical claims. Isolated Python parent per run has exactly one ASR child; getrusage(RUSAGE_CHILDREN).ru_maxrss bytes is actual process high-water RSS, not VM/GPU memory.
- Final numbers: Small auto wall4.913756s/decode3.599071s/RTF0.164596/777273344bytes(741.266MiB); Turbo auto7.261045s/6.127221s/0.243223/967114752bytes(922.312MiB). Small ml-hint3.894253s/2.961713s/0.130445/777158656bytes; Turbo ml-hint7.932269s/6.818926s/0.265707/1327742976bytes. Exact methods/commands/hashes in comparison.json. Hint variants are not extra corpus languages or new recordings.
- Quality: Small auto detectedml(nativep0.994652), output English prose + corrupt repeated-symbol tail, invalid UTF8 and rejected29–59sec segment outside29.8535sec input. Small ml similar. Turbo auto detecteden(p0.906705), hyphens only. Turbo ml yields heavily repetitive English, not demonstrated Malayalam preservation. All four native full texts0 Malayalam-block characters. Owner describes ml/en but no reference/listening comparison; no WER/CER or successful code-switch accuracy claim. Text-only engineering readability review is not independent human validation. Small faster/lower RSS here, neither acceptable baseline.
- Private evidence: private/phase-01/single-audio/comparison.md holds actual side-by-side outputs; per-run JSON/stdout/stderr and .measurement.json preserved there. measure-one.py worker reproduces one model/language/trial with a unique label, e.g. python3 private/phase-01/single-audio/measure-one.py small auto NEW_LABEL (do not overwrite prior runs or call repeats a complete benchmark). Public/sanitized evidence under evidence/phase-01/single-audio/: receipt.json, audio-conversion.json, model-integrity.json, initial-cpu-runs.json, postfix-cpu-runs.json(intermediatefailure), diagnostic-cpu-runs.json, malayalam-hint-cpu-runs.json, comparison.json, native checks/build logs and final-audit.json. No raw conversation prose in public project evidence.
- Current docs/tracking: docs/phase-01-single-recording.md is latest; older feasibility/runbook have historical/supersession banners. CODEX1.5, current PROGRESS/Phase01 gate/README updated, DEC-0009–0010 and CHG-0012–0015 appended. Final audit passes22 Markdown relative links, original audio/owner lock/measured binary unchanged, four actual measurement rows, validated bounds/flags and privacy ignore checks, fmt/diff0. Do not rewrite earlier raw failures.
- Exact next action: read docs/phase-01-single-recording.md and private comparison.md, then inspect local decoder behavior at crates/asr/src/engine.rs::transcribe and CLI diagnostic contract. A safe first command is rg -n 'transcribe|rejected_segments|decode_native_text' crates/asr/src/engine.rs crates/asr/src/domain.rs tools/asr-cli/src/main.rs. Obtain independent source listening/reference review and investigate unintended English output, language disagreement, repetition and corrupt/padded tail while preserving these initial outcomes. Compare any proposed decode policy symmetrically across both models, then additional authorized English/Malayalam/natural-mixed fixtures with references and repeat trials. Existing full benchmark helper still assumes three language categories and time-l RSS; do not mislabel one file or rely on its failed RSS path. Native measurement worker is the tested method here. No current permission to retry Git/DNS/provisioning.
- Remaining gates: original-script/code-switch/readability and encoding/timestamp quality, full corpus/reference WER/CER, repeated speed/memory assessment, real supported Metal, independent disconnected/enforced no-network validation (runtime local-file only is not that proof), native Windows compile and later runtime(no access), provenance/license/reproducibility, later product/consent/packaging. This29.85sec clip is not the120+sec real-discussion challenge gate. Stop at Phase01 for owner review when it eventually passes; do not advance02.

Actual dirty state at final checkpoint:

```text
 M .gitignore
 M CHANGELOG.md
 M CODEX.md
 M DECISIONS.md
 M HANDOFF.md
 M PROGRESS.md
 M README.md
 M docs/development.md
 M docs/environment.md
 M docs/platform-plan.md
 M docs/requirements.md
 M evidence/README.md
 M evidence/phase-00/gate.md
?? Cargo.lock
?? Cargo.toml
?? crates/asr/Cargo.toml
?? crates/asr/src/domain.rs
?? crates/asr/src/engine.rs
?? crates/asr/src/lib.rs
?? crates/asr/src/model.rs
?? docs/lan-sharing.md
?? docs/phase-01-feasibility.md
?? docs/phase-01-runbook.md
?? docs/phase-01-single-recording.md
?? evidence/phase-00/environment-recheck-20261226.json
?? evidence/phase-00/gate-recheck-20261226.md
?? evidence/phase-00/validation-recheck-20261226.json
?? evidence/phase-01/access-recheck.json
?? evidence/phase-01/benchmark-status.json
?? evidence/phase-01/checks-increment1.json
?? evidence/phase-01/checks-increment2.json
?? evidence/phase-01/final-audit.json
?? evidence/phase-01/gate.md
?? evidence/phase-01/metal-device-probe.json
?? evidence/phase-01/phase00-snapshot.json
?? evidence/phase-01/phase00-working-tree.patch
?? evidence/phase-01/provision-attempts.json
?? evidence/phase-01/single-audio/audio-conversion.json
?? evidence/phase-01/single-audio/comparison.json
?? evidence/phase-01/single-audio/cpu-build.json
?? evidence/phase-01/single-audio/cpu-build.stderr.txt
?? evidence/phase-01/single-audio/cpu-build.stdout.txt
?? evidence/phase-01/single-audio/diagnostic-cpu-runs.json
?? evidence/phase-01/single-audio/final-audit.json
?? evidence/phase-01/single-audio/initial-cpu-runs.json
?? evidence/phase-01/single-audio/malayalam-hint-cpu-runs.json
?? evidence/phase-01/single-audio/model-integrity.json
?? evidence/phase-01/single-audio/native-checks-after-encoding-fix.json
?? evidence/phase-01/single-audio/native-checks-preserve-rejections.json
?? evidence/phase-01/single-audio/postfix-cpu-runs.json
?? evidence/phase-01/single-audio/receipt.json
?? evidence/phase-01/upstream-metadata.json
?? models/manifest.json
?? scripts/benchmark_asr.py
?? scripts/check-windows.ps1
?? scripts/evaluation.py
?? scripts/provision_models.py
?? tests/fixtures.manifest.example.json
?? tests/test_phase01_tools.py
?? tools/asr-cli/Cargo.toml
?? tools/asr-cli/src/main.rs
```

## HND-0016 — 2026-12-27T00:21:04.870113+05:30 — Phase 01 — Codex — Owner-requested stop/session transfer

**PAUSED BY OWNER. Phase 01 remains BLOCKED; Phase 02 is not approved.** Resume only when the owner asks. Read [RESUME.md](RESUME.md), AGENTS.md, CODEX.md, PROGRESS.md, DECISIONS.md and CHANGELOG.md before any further work. The guide contains a ready-to-paste next-session prompt. Previous HND-0015 remains historical evidence; this entry controls current next steps.

### Pending request: English test and integration investigation — NOT STARTED

Owner added `private/audio/english.opus`, requested preservation/conversion to 16 kHz mono PCM16 WAV and matched tests with Whisper Small and Large V3 Turbo Q5_0. Also requested investigation of the earlier Malayalam/English clip's English output, repetition, invalid bytes and incorrect timestamps: validate conversion, effective Rust/native language/detection/translation/decoding settings and compare the same audio/model with the same-version cached upstream whisper.cpp CLI wherever available. Do not infer that Whisper cannot recognize Malayalam from the failed first clip. No root cause is established.

The owner stopped work after read-only review. English format/duration/language inspection, listening, conversion, inference, measurements and upstream CLI source/build/comparison are **NOT STARTED**. Inventory/hash only: English original 28508 bytes, SHA256 `4c65e9048ccebc1bbe1412a940b5e5c1197c69e5c338d3c22c8ddd2a60824d57`; Malayalam-named original 70887 bytes, SHA256 `a0da65172455e7c99575b3e8f890c851a347cabe963191f69a7e1ee8a515412d`. Both originals verified unchanged at this checkpoint. File names are not independent language/format verification. No reference for English supplied/verified; owner described first clip as Malayalam and English, with no reference transcript.

### Existing results and local resources

- Workspace `/Users/nihalt/Documents/projects/vartha`; branch `main` tracking origin/main; HEAD `7dd01ff812c149c1240a9241ba61ae921c7f4365`. All existing dirty work preserved, no Git metadata writes/commit/staging or DNS repairs attempted. Required gates passed 1/10, optional 0/2. Phase 00 approved; do not restart it.
- CMake 4.5.2, Rust CPU CLI `target/cpu/release/vartha-asr`, `Cargo.lock`, `.cache/cargo`, both model weights exist. whisper-rs0.16.0 / sys0.15.0 / native whisper.cpp1.8.3. Weights previously hash-verified in `evidence/phase-01/single-audio/model-integrity.json`; old manifest local-status labels are stale. Do not download again. Provenance/license/reproducibility gates still incomplete.
- Last actual CPU source validation: seven Rust tests, Clippy and release build passed, recorded in `evidence/phase-01/single-audio/native-checks-preserve-rejections.json`. No tests or experiments rerun for this pause.
- First normalized audio `private/phase-01/single-audio/sample-001-16k-mono.wav`: 29.8535 seconds, 477656 frames. Conversion via existing Firefox Opus libraries plus Apple afconvert, developer-only path. Granule/pre-skip both312 for that file; independently inspect second clip rather than copying trim values. Ogg CRC independently unchecked; decoder version unknown, library hash recorded.
- Four final condition rows plus three initial failed probes preserved. Automatic Small wall4.913756s / peak741.266MiB; automatic Turbo wall7.261045s / peak922.312MiB. Explicit ml Small wall3.894253s /741.156MiB; explicit ml Turbo wall7.932269s /1266.234MiB. These isolated single-run observations are not a multilingual benchmark or general ranking. No WER/CER without reference.
- Small produced English/corrupt repetition and an invalid29–59sec segment, Turbo automatic hyphens and explicit ml repetitive English. All four full texts contained zero Malayalam-block characters. These unresolved observations do not establish model incapability or confirmed translation/config/conversion cause. Neither model is qualified as default. Rust diagnostics retain invalid byte hex and rejected segments without relaxing valid timestamp bounds; CLI exit0 means diagnostic export, not transcript approval.
- Public measurements in `evidence/phase-01/single-audio/`, report [docs/phase-01-single-recording.md](docs/phase-01-single-recording.md). Actual private outputs, logs and comparison.md in `private/phase-01/single-audio/`. Preserve all prior evidence unchanged; do not publish private conversation text/audio.

### Resume procedure and exact remaining tasks

Start with `cd /Users/nihalt/Documents/projects/vartha`, `git status --short --branch`, and `cat RESUME.md`. Read current files rather than assuming chat history is evidence. Use existing local resources; owner explicitly disallowed Git/DNS permission repairs. No installs/downloads attempted at this pause. Do not start Phase02, the desktop UI, diarization, summaries or LAN sharing.

For future offline builds use `CARGO_HOME=$PWD/.cache/cargo`, `CARGO_TARGET_DIR=$PWD/target/cpu`, `CARGO_NET_OFFLINE=true`, `LIBCLANG_PATH=/Library/Developer/CommandLineTools/usr/lib`, and `CARGO_BUILD_JOBS=4`. Do not run builds merely to resume context.

1. Independently inspect English format/duration and safely normalize into a new private directory. Existing `private/phase-01/single-audio/normalize-opus.py` hardcodes the first input/output and refuses overwrite; generalize/copy safely, preserve both originals and old WAV/results.
2. Inspect actual `crates/asr/src/engine.rs`, `domain.rs` and CLI configuration, cached whisper-rs/native defaults and argument effects. Validate translation flag, language identification/explicit language behavior, strategy/fallbacks and conversion PCM/trim handling. Treat potential causes as hypotheses until tested.
3. Inspect cached `whisper-rs-sys-0.15.0/whisper.cpp` source availability; build its matching-version upstream CLI in a **separate build directory** without fetching or mutating the measured Rust native build. Compare identical audio/model and effective CPU/BLAS/GPU/decoding settings; document differences. This comparison has not yet run.
4. Run both models on English with identical documented settings and new labels; separate primary comparisons from language/strategy ablations. Use fresh parent/single-child macOS getrusage RSS as previously tested, not failed `/usr/bin/time -l` kern.clockrate path. Existing private measure-one.py hardcodes first WAV; adapt without replacing old runs. Older scripts/benchmark_asr.py assumes three fixtures and an unvalidated time-l path; do not fake fixtures or treat hints as distinct languages.
5. Preserve actual raw output privately and sanitized evidence publicly; compare readability/timing/memory and assess code-switching only where supported. Update all tracking documents with actual findings, no fabricated accuracy. Full representative English/Malayalam/natural-mixed corpus and references/repeats, independent offline-runtime enforcement/disconnection, actual supported Metal inference, Windows build/runtime access, provenance/license/reproducibility gates remain open. No Windows access arranged; compilation is distinct from runtime. Single first clip cannot satisfy multilingual or120+sec challenge validation.

### Checkpoint artifacts and validation

Documentation-only session transfer updated RESUME.md, CODEX1.6, PROGRESS, README, PROMPTS, relevant development/runbook/report/gate pointers, evidence index, DEC-0011 and CHG-0016. Generic AGENTS/CLAUDE/GEMINI entry instructions remain applicable. No inference/build/conversion launched in the interrupted turn; no known active tool sessions. System-wide process enumeration was denied EPERM before ps launched, so externally started job state is unverified.

Checkpoint metadata: `evidence/phase-01/pause-20261227.json`. Frozen current source archive: `.cache/checkpoints/phase01-pause-20261227/source-at-pause.tar.gz`, SHA256 `6f7e5c3406cb181b466e2c52151edd01a44626445bc58fa3a3eb278f8cf77a41`. Saved measured CPU executable: `.cache/checkpoints/phase01-pause-20261227/vartha-asr-cpu`, SHA256 `87dd677e2b66c58b895f85d61af42dd2690358de738f8911cb07e747542aa7cb`. Both snapshots are ignored local files; they are not a Git commit or portable backup, so retain this workspace when changing sessions. Pause audit verified both original hashes, all17 source hashes/archive members, and saved/current CPU executable hash. No source changes made during checkpoint.

Dirty state captured read-only at checkpoint (includes prior Phase00/01 work; do not discard):

```text
 M .gitignore
 M CHANGELOG.md
 M CODEX.md
 M DECISIONS.md
 M HANDOFF.md
 M PROGRESS.md
 M PROMPTS.md
 M README.md
 M docs/development.md
 M docs/environment.md
 M docs/platform-plan.md
 M docs/requirements.md
 M evidence/README.md
 M evidence/phase-00/gate.md
?? Cargo.lock
?? Cargo.toml
?? RESUME.md
?? crates/asr/Cargo.toml
?? crates/asr/src/domain.rs
?? crates/asr/src/engine.rs
?? crates/asr/src/lib.rs
?? crates/asr/src/model.rs
?? docs/lan-sharing.md
?? docs/phase-01-feasibility.md
?? docs/phase-01-runbook.md
?? docs/phase-01-single-recording.md
?? evidence/phase-00/environment-recheck-20261226.json
?? evidence/phase-00/gate-recheck-20261226.md
?? evidence/phase-00/validation-recheck-20261226.json
?? evidence/phase-01/access-recheck.json
?? evidence/phase-01/benchmark-status.json
?? evidence/phase-01/checks-increment1.json
?? evidence/phase-01/checks-increment2.json
?? evidence/phase-01/final-audit.json
?? evidence/phase-01/gate.md
?? evidence/phase-01/metal-device-probe.json
?? evidence/phase-01/pause-20261227.json
?? evidence/phase-01/phase00-snapshot.json
?? evidence/phase-01/phase00-working-tree.patch
?? evidence/phase-01/provision-attempts.json
?? evidence/phase-01/single-audio/audio-conversion.json
?? evidence/phase-01/single-audio/comparison.json
?? evidence/phase-01/single-audio/cpu-build.json
?? evidence/phase-01/single-audio/cpu-build.stderr.txt
?? evidence/phase-01/single-audio/cpu-build.stdout.txt
?? evidence/phase-01/single-audio/diagnostic-cpu-runs.json
?? evidence/phase-01/single-audio/final-audit.json
?? evidence/phase-01/single-audio/initial-cpu-runs.json
?? evidence/phase-01/single-audio/malayalam-hint-cpu-runs.json
?? evidence/phase-01/single-audio/model-integrity.json
?? evidence/phase-01/single-audio/native-checks-after-encoding-fix.json
?? evidence/phase-01/single-audio/native-checks-preserve-rejections.json
?? evidence/phase-01/single-audio/postfix-cpu-runs.json
?? evidence/phase-01/single-audio/receipt.json
?? evidence/phase-01/upstream-metadata.json
?? models/manifest.json
?? scripts/benchmark_asr.py
?? scripts/check-windows.ps1
?? scripts/evaluation.py
?? scripts/provision_models.py
?? tests/fixtures.manifest.example.json
?? tests/test_phase01_tools.py
?? tools/asr-cli/Cargo.toml
?? tools/asr-cli/src/main.rs
```

Checkpoint-only audit — 2026-12-27T00:21:26.707878+05:30: all23 public Markdown files checked,99 relative links resolve; git diff --check exit0. Both original audio hashes,17 source/archive members and saved/current CPU binary verified unchanged; private recordings/local snapshots remain Git-ignored. HND-0016/DEC-0011/CHG-0016 present. No tests, inference, conversion, builds or dependency/network operations run for this pause. Phase01 remains BLOCKED; owner stop honored.

## HND-0017 — Receipt of HND-0016 — 2026-12-27T00:26:01+05:30 — Codex
Owner resumed Phase 01 only. BLOCKED. Verified main at 7dd01ff, inherited dirty tree and both original, model and CPU binary hashes. Cached sys package lacks examples/cli. Plan private conversion, CRC and waveform checks, matched CPU trials, direct native comparison and sanitized evidence. No Git/DNS repair, fetch or Phase 02.

## HND-0018 — 2026-12-27T00:29:47.838770+05:30 — Phase 01 — Codex

Phase 01 remains BLOCKED after two recordings. English trials completed. Eight direct native comparisons matched Rust exactly, including the first recording’s failures. No default model selected. Required 1/10, optional 0/2. Phase 00 approved. At /Users/nihalt/Documents/projects/vartha main 7dd01ff812c149c1240a9241ba61ae921c7f4365, git status --short --branch shows inherited HND-0016 changes plus CHG-0017–0019 edits and new report and pair evidence. No Git writes. See DEC-0012.

Start with git status --short --branch and read RESUME.md line 1 and [Two-recording report](docs/phase-01-pair.md). HND-0016 environment and pins retained. CPU binary and both weights verified. Four Rust English and 14 direct calls exited 0. Upstream examples absent, no upstream CLI run. Both streams lack EOS, available CRCs valid. Private scripts, WAV, review and logs under private/phase-01/pair/. No active task jobs. Rust tests unchanged from prior run. No human accuracy review, representative repeats, verified offline isolation, Metal, Windows access or complete provenance/reproducibility. Next, review the ignored private/phase-01/pair/review.md locally against the recordings with human references. Obtain a separate authorized Malayalam fixture and confirm natural mixing. Preserve earlier trials, both originals and all dirty work. No Git/DNS repairs, downloads, publication or Phase 02.

Final audit passed for both original and WAV hashes, eight matched comparisons, four English measurement records, 55 ignored private artifacts, local Markdown links and git diff --check.

## HND-0019 — 2026-12-27T01:11:42+05:30 — Phase 01 — Codex

Received HND-0018. Clean main now a910546 despite older dirty-state record. Commit title does not change gate. BLOCKED. Test clip 1 windows and a separate cached CPU build without BLAS/Accelerate. Keep data private and record sanitized counts.

## HND-0020 — 2026-12-27T01:13:24.289853+05:30 — Phase 01 — Codex

Twelve explicit ml tests on clip 1 failed to recover readable Malayalam. Small produced no Malayalam characters in three windows. Turbo repeated only 3, 2 and 1 distinct Malayalam characters respectively. Disabling BLAS and Accelerate together or disabling timestamps separately yielded zero Malayalam characters for both models. A Malayalam script prompt gave one whitespace token per model, with only five distinct Malayalam characters for Small and none for Turbo. No new fixture, WER/CER or default change. Retain DEC-0007 and strict safeguards. [Evidence and commands](evidence/phase-01/ml-check.json). Cached whisper.cpp 1.8.3 builds and probes exited 0. No Rust edits or test rerun. Raw data ignored under private/phase-01/ml-check/. Main a910546, uncommitted tracker, RESUME and ml-check.json updates only. Phase 01 BLOCKED, required 1/10, optional 0/2. Next run git status --short --branch and read RESUME.md line 1. Seek a short authorized Malayalam-only control with verbatim reference before further tuning. HND-0018 platform and privacy constraints remain. No downloads, Git/DNS repair or Phase 02.

## HND-0021 — 2026-12-27T01:16:36+05:30 — Phase 01 — Codex

Received HND-0020. Main a910546 with earlier edits intact. Owner added Malayalam AAC. afinfo failed to open. Check ADTS framing, normalize privately and test auto/ml on both CPU candidates. BLOCKED pending quality and references.

## HND-0022 — 2026-12-27T01:18:24.629681+05:30 — Phase 01 — Codex

Small detected ml (0.984945) but produced zero Malayalam characters in both modes and rejected 41–43 s. Turbo detected en (0.585187) and produced zero Malayalam characters automatically. Explicit ml gave 218 Malayalam-block characters with only three distinct code points and a rejected 30–60 s segment. Neither produced readable Malayalam. No reference or independent listening review, WER/CER or baseline selection. Retain DEC-0007. Treat owner-described Malayalam as a third local trial pending reference review. [Sanitized evidence](evidence/phase-01/sample-003.json) counts whitespace tokens and U+0D00–U+0D7F across full output including rejects.

Apple afinfo and direct afconvert failed to open the AAC. Initial OBS library load lacked rpath. DYLD_LIBRARY_PATH=/Applications/OBS.app/Contents/Frameworks python3 private/phase-01/sample-003/convert.py exited 0 using existing OBS decoder. All 1990 frames decoded, 1024 samples per channel each, stereo averaged, no manual padding trim, Apple PCM SRC 127 to 679253 samples. Original hash unchanged. In that private folder python3 measure-one.py MODEL MODE r1 ran Small then Turbo for auto then ml, four exits 0. Same CPU configuration as HND-0018. python3 review.py exit 0, private files ignored. No Rust changes or rebuild.

Main a910546 with HND-0020 edits retained. Uncommitted trackers, README, CODEX, PROMPTS, RESUME, gate and new sample evidence. Start with git status --short --branch and RESUME.md line 1. Review private/phase-01/sample-003/review.md locally with a verbatim reference. Phase 01 BLOCKED 1/10 required, 0/2 optional. Platform, provenance and quality gates remain. No downloads, Git/DNS work, uploads or Phase 02.

## HND-0023 — 2026-12-27T01:23:48.834600+05:30 — Phase 01 — Codex

Received HND-0022 at main a910546 with its dirty work intact. Research only. Select [IndicConformer Malayalam INT8](https://huggingface.co/akm9191/sherpa-onnx-indicconformer-ml-int8) as first Malayalam trial candidate. Its community export of the [120M model](https://huggingface.co/ai4bharat/indicconformer_stt_ml_hybrid_ctc_rnnt_large) has 137677591 bytes, a restricted Malayalam vocabulary and corrected subsampling metadata. The author reports 26.7% WER and 5.8% CER on 60 FLEURS clips. The corrected FP32 comparison had lower WER (25.3%) and higher CER (6.1%). Prefer the smaller ready export for feasibility. [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) supports macOS arm64 and Rust. For switches, evaluate [Whisper Small Manglish](https://huggingface.co/jona276/whisper-small-manglish) separately. Its author reports 44.38% WER on 500 different clips. These scores cannot rank models across datasets.

system_profiler SPHardwareDataType and uname -m confirmed M5, 10 cores, 16 GB, arm64 after sysctl denial. No matching weights found in project or checked caches. No sherpa_onnx in active Python. No downloads, audio access, inference, code tests or Git changes to the index. Only PROGRESS, RESUME and append-only logs updated. BLOCKED 1/10 required, 0/2 optional. DEC-0007 baseline unchanged. Next read RESUME.md line 1 and git status --short --branch. Owner authorization needed to lift no-download constraint before fetching the model and runtime. Verify hashes, upstream terms and attribution, segment sample 003 at speech pauses for offline CTC, measure actual performance and compare with human reference before selecting. No Phase 02.

## HND-0024 — 2026-12-27T01:27:24+05:30 — Phase 01 — Codex

Received HND-0023 at a910546. Owner permits development downloads and requires offline runtime. Supersedes prior download restriction. Preserve dirty work and Git/DNS constraints. For mixed speech test jona276/whisper-small-manglish before Malayalam-only candidates. Pin and verify weights, integrate locally, test with network denied and preserve private outputs. Phase 01 BLOCKED.

## HND-0025 — 2026-12-27T01:34:19.087585+05:30 — Phase 01 — Codex

Development downloads are authorized. Inference must work offline. [Manglish trial](docs/phase-01-manglish.md) verified CPU inference with networking denied. Mixed output contains both scripts. Accuracy and English-only behavior remain unresolved. No default selected. Retain DEC-0007 defaults. Offer --timing windows for models without reliable timestamps. Explicit ml yielded 249 Malayalam code points and 50 ASCII letters in 9.235 s on clip 001. Malformed bytes from the first attempt remain in retried_windows. Approximate input ranges only. Review before any use.

Main a910546 under /Users/nihalt/Documents/projects/vartha. HND-0023 changes preserved. Uncommitted changes in models/manifest.json, scripts/convert_manglish.py, crates/asr/src/engine.rs and model.rs, tools/asr-cli/src/main.rs, docs and trackers. [Evidence](evidence/phase-01/manglish.json). New target/manglish release, original target/cpu preserved. Offline locked build, eight Rust tests, Clippy with warnings denied, fmt after formatting and eleven Python tests passed. All 18 private diagnostics exited 0. No Git writes or DNS repairs.

Start with git status --short --branch and RESUME.md line 1. Review ignored private/phase-01/manglish/review.md with owner references before scoring. Development downloads approved, no audio upload. No default or approval for Phase 02. Phase 01 BLOCKED pending quality, repeats, Metal, Windows and reproducibility/licensing. Required 1/10 and optional 0/2.

## HND-0026 — 2026-12-27T01:38:26+05:30 — Phase 01 — Codex

Received HND-0025, dirty main preserved. Owner rejects mixed output and requests real-time UI for testing. Build a developer-only loopback test page with explicit consent, chunked microphone, playback, file comparison, local workers and Malayalam CTC. No change to planned desktop stack, LAN or phase gate. Check offline models, UI and privacy.

## HND-0027 — 2026-12-27T01:44:23.699190+05:30 — Phase 01 — Codex

[Vartha speech lab](docs/live-test.md) is ready for owner testing. Run Vartha Test.command on this Mac. The owner found previous Manglish output unsatisfactory. Compare Malayalam CTC, Manglish and English on matching audio. Accuracy remains unverified. DEC-0018. Main a910546, inherited dirty work preserved. Added Vartha Test.command, tools/live-test/ server, HTML, JS worklet, page and CSS, docs/live-test.md and [sanitized evidence](evidence/phase-01/live-test.json). Updated startup pointers. No Rust edits in this increment.

Development downloads and local listener required scoped access after sandbox DNS/bind failures. Verify hashes at startup. Offline private/phase-01/live-check.py under network denial exited 0. Chrome .cache/live-ui-check.cjs exit 0, node --check, py_compile with workspace cache after system cache denial, zsh -n and git diff --check passed. Test instance closed. Launcher opened via macOS open, loopback listener verified. Stop with Control-C in launcher Terminal. Audio, raw output and temporary access key remain ignored. Original recordings intact.

Next run git status --short --branch then read RESUME.md line 1 and docs/live-test.md. Test actual mic with explicit consent and review matched drafts with human references. Required 1/10, optional 0/2. Phase 01 BLOCKED on quality, repeated measures, provenance, Metal and Windows. No Git/DNS repair, publication or advancement to Phase 02.

## HND-0028 — 2026-12-27T01:50:42+05:30 — Phase 01 — Codex

Received HND-0027, prior dirty main preserved. Owner finds Malayalam CTC good for Malayalam but poor for English and mixed Whisper weak in Malayalam. Evaluate a joint model on local controls, integrate viable candidate in lab. Gama reports mixed Malayalam read speech results. Inspect pinned archive before use. Phase 01 BLOCKED.

## HND-0029 — 2026-12-27T02:09:36.472353+05:30 — Phase 01 — Codex

Keep Bilingual and Gama in the [lab](docs/bilingual.md) as experimental choices. Final FLEURS offset 40 yielded 30.4% paired WER vs 46.9% Manglish. Malayalam alone regressed to 66.0% vs 47.9% IndicConformer. English alone 6.0% vs 5.4% Parakeet. Do not treat constructed read-speech switches as natural conversation quality. No production default. New private drafts in private/phase-01/lab-bilingual/review.md. No owner audio upload.

Main a910546 with all prior work preserved, uncommitted. Updated Vartha Test.command, tools/live-test, docs/live-test.md, docs/bilingual.md, evidence/phase-01/bilingual.json, gate and trackers. Offline check_languages.py 40 and verify-combo.py lab-bilingual exited 0 under macOS network denial. Scoped downloads for development only. Earlier first-rows endpoint failed 501, used public parquet shards. Browser smoke passed simulated mic, sample playback, clear, scoring, WAV and narrow layout before final routing refinement. Final decoder separately tested offline. Launched new loopback lab, prior user session retained. No Rust changes or reruns this increment.

Next read RESUME.md and git status --short --branch. Use human references to inspect natural switches and false English replacements. Phase 01 remains BLOCKED, required 1/10, optional 0/2. Outstanding quality, repeatability, accelerator, Windows and licensing checks unchanged. No Git/DNS repairs or phase advance.

## HND-0030 — 2026-12-27T02:17:39.172718+05:30 — Phase 01 — Codex

Received HND-0029 on dirty main a910546. Owner likes Bilingual and requests further improvement. Preserve its decoder as a selectable baseline, evaluate an alternative with identical inputs and new reference rows, and verify the local UI. No private uploads, Git/DNS repairs or gate changes.

## HND-0031 — 2026-12-27T02:27:44.278159+05:30 — Phase 01 — Codex

The [Bilingual+ trial](docs/bilingual.md) targets Malayalam endings and switches. The lab opens with original Bilingual first, Bilingual+ second and optional longer phrases. Final paired WER 29.3% vs 26.7%, exact joins 5/10 vs 4/10. Neither has proven natural switch quality. Next compare a consented natural take with a human reference and inspect exact words around switches. Offline runtime, development downloads allowed.

Preserved uncommitted inherited work on main a910546 in /Users/nihalt/Documents/projects/vartha. Updated tools/live-test (refined.py, test_refined.py, check_refined.py, bilingual.py, server.py, index.html, app.js, style.css), docs/bilingual.md, docs/live-test.md, evidence/phase-01/refined.json, gate.md and trackers. Mac CPU offline sandbox-exec check_refined.py 80, test_refined.py (8 tests) and private/phase-01/verify-refined.py lab-refined-final exited 0. Final private drafts in private/phase-01/lab-refined-final. All 20 windows produced text per mode. No human references or uploads. Browser smoke on prior iteration passed with simulated microphone. Rechecked final decoder separately offline, opened Vartha Test.command and verified served model order via loopback, exit 0. Existing sessions retained. No physical mic test, Rust rerun, Git or DNS repair or phase advance.

Next run git status --short --branch and read RESUME.md. Phase 01 BLOCKED, 1/10 required, 0/2 optional. Natural quality, repeatability, licensing, Metal, packaged offline and Windows checks pending.

## HND-0032 — 2026-12-27T02:33:59.050878+05:30 — Phase 01 — Codex

Received HND-0031 on dirty main a910546. Owner requests a second correction pass. Test audio-backed revision on fresh local references and expose a comparison with the untouched draft. Preserve inherited work and privacy. Phase 01 remains BLOCKED.

## HND-0033 — 2026-12-27T02:38:42.970487+05:30 — Phase 01 — Codex

[Second pass](docs/bilingual.md) now checks Bilingual drafts offline against the audio and highlights proposed words. Bilingual+ remains available. Fresh paired WER fell from 25.4% to 21.7% with exact joins unchanged at 5/10. No changes on the three owner recordings. Next evaluate natural switches against human references. Phase 01 BLOCKED, required 1/10 and optional 0/2.

Dirty main a910546 in /Users/nihalt/Documents/projects/vartha, inherited changes preserved. Added tools/live-test/review.py, check_review.py, test_review.py and updated server.py, app.js, index.html, style.css, docs/bilingual.md, docs/live-test.md, evidence/phase-01/review.json, gate and trackers. Mac CPU, offline sandbox-exec check_review.py 100 exited 0. Eight review tests passed. node .cache/review-check.cjs and .cache/review-real.cjs exited 0 using isolated Chrome, simulated mic, saved and imported samples, replay, scoring, long phrases, clear, narrow viewport and actual highlighted public Malayalam revision. Private drafts under private/phase-01/lab-checked. Test listener stopped. Opened Vartha Test.command, prior sessions retained. Physical mic, Rust and packaging checks unrun. No uploads or Git/DNS repairs.

Next run git status --short --branch and read RESUME.md. No phase advance. Remaining natural accuracy, repeatability, Metal, Windows, packaged offline and licensing gates unchanged.

## HND-0034 — 2026-12-27T02:42:12.270041+05:30 — Phase 01 — Codex

Received HND-0033. Owner reports identical second drafts. Preserve existing comparison, test review across adjacent cuts and surface alternate readings for manual verification. Check fresh reference speech, private samples and loopback UI. Dirty main a910546, Phase 01 BLOCKED.

## HND-0035 — 2026-12-27T02:46:20.126165+05:30 — Phase 01 — Codex

[Full phrases](docs/bilingual.md) checks across adjacent sections after Stop, with alternate and undo controls. Browser showed two highlighted words in the mixed sample. Natural correctness unverified. Development pairs WER 28.1% Strict vs 26.6% Full phrases. One pair regressed. Phase 01 BLOCKED, required 1/10 and optional 0/2.

On dirty main a910546 at /Users/nihalt/Documents/projects/vartha. Prior work preserved. Updated tools/live-test app, server, styles and HTML, added context_review.py, check_context.py, score_context.py and test_context.py. See docs/bilingual.md, docs/live-test.md, evidence/phase-01/context.json. Offline macOS sandbox-exec check_context.py -1 and 110 exited 0. Pair flags reconstructed from the same local lengths with private/phase-01/context-metadata.py before adding them to collector. score_context.py 110 -tagged exited 0. Browser node .cache/context-check.cjs exited 0 on simulated mic, replay, scoring, alternate/undo, longer phrases, three samples, WAV and mobile width. Private drafts in private/phase-01/lab-context. Test listener stopped. Launcher opened, previous sessions retained. Clear triggered a broken pipe trace in testing. Added cancellation handling after launch, verified with a mock and 20 offline unit tests passing. New trace handling takes effect on next launch. Physical microphone and Rust checks not run. No uploads or Git/DNS changes.

Next run git status --short --branch and read RESUME.md. Check natural switch references and unused rows before any selection. Remaining gate includes multilingual accuracy, repeatability, Metal, Windows, packaging and licensing. No Phase 02.

## HND-0036 — 2026-12-27T03:09:01.922106+05:30 — Phase 01 — Codex

Received HND-0035. Owner requests all project Markdown updated, a session handoff, commit and push. Main and origin/main both start at a910546. Preserve the accumulated Phase 01 implementation and history. Verify the transfer instructions, stage source and sanitized evidence, check privacy and push only this checkpoint. Phase 01 remains BLOCKED.

## HND-0037 — 2026-12-27T03:11:58.090786+05:30 — Phase 01 — Codex

Owner requested a Markdown refresh, handoff, commit and push. Repository `/Users/nihalt/Documents/projects/vartha`, branch `main`, remote `origin/main`. Starting local and remote HEAD `a910546`. Implementation committed as `4a541dd`. This entry is in the following documentation commit. The only pending changes at handoff preparation were the 27 Markdown files. Verify the actual top two commits and branch state on entry.

**Phase 01 BLOCKED** · Required 1/10 and optional 0/2. Phase 00 approved. Preserve all existing work. Development downloads permitted, inference offline. No Phase 02, Git/DNS repairs, release or submission. The owner authorized this transfer push only.

1. Run `git status --short --branch` and `git log -2 --oneline` at the project root. Read [RESUME.md](RESUME.md), AGENTS.md, CODEX.md, PROGRESS.md, DEC-0025–0026 and CHG-0044–0046. Append a receipt and note discrepancies.
2. On the provisioned Mac open `Vartha Test.command`. Check Bilingual against Full phrases after Stop, then rerun Strict on the identical take. [Lab controls](docs/live-test.md) include alternate readings and undo. Review both switch words and Malayalam endings against human text. No private reference exists in Git. If unavailable, use the next unused public group as described in [the protocol](docs/bilingual.md#review-across-adjacent-sections).
3. See [context counts](evidence/phase-01/context.json) and [gate](evidence/phase-01/gate.md). On development pairs WER was 29.3% original, 28.1% Strict and 26.6% Full phrases. One pair regressed. Browser suggestions on owner audio remain unverified. HND-0035 covers prior UI tests and private locations. Windows, Metal, licensing, repeatability and packaged offline work remain open.

Transfer checks on macOS arm64 used [these exact commands](docs/development.md). Default `cargo test --locked --offline --workspace` exited 101 because the default cache lacked hound. With the project cache and release target, Rust 8/8, tooling 11/11 and offline speech lab 20/20 passed, all exit 0. Rust formatting and both JavaScript syntax checks exited 0. Implementation staged diff and text checks passed. Physical microphone, new recognition benchmarks, Windows and packaged builds were not rerun. Local-only dependencies and private data do not transfer through Git.

## HND-0038 — 2026-12-27T03:26:38.502138+05:30 — Phase 01 — Codex

Received HND-0037 at clean main 6970778. Owner requests a local Mac application and actual Malayalam training while keeping English working. Scope this as a Mac evaluation build and supervised adaptation using public training speech. Keep private recordings out of training and benchmark on disjoint reference audio. No gate advancement, publication or push.

## HND-0039 — 2026-12-27T03:41:27.575661+05:30 — Phase 01 — Codex

[Native Vartha for Mac](docs/mac-evaluation.md) is installed at `~/Applications/Vartha.app` on the provisioned Mac. Start with Malayalam and Spelling enabled. The optional Tuned Malayalam decoder was trained on 814 public recordings. It did not consistently lower word error. English weights are unchanged. Next compare the same natural take against human references. Phase 01 remains BLOCKED, required 1/10 and optional 0/2.

At /Users/nihalt/Documents/projects/vartha, main 6970778 with local changes in tools/mac, tools/malayalam, docs/mac-evaluation.md, evidence/phase-01, README and trackers. App and trained weights are ignored. Earlier speech lab preserved. See docs/mac-evaluation.md for commands and limits. Training, final evaluations, build, app launch, four spelling tests, codesign and network-denied audio checks exited 0. Initial short evaluation lacked 60 remaining eligible clips, so switched to two disjoint longer groups. Early Swift macro and icon compiler failures resolved. The app window was verified. No physical mic activation or private training. No Git push.

Next run git status --short --branch and read RESUME.md. Preserve the Mac bundle, private caches and originals. Test natural Malayalam and English switches with independent references, then continue the open gate. No Phase 02 approval.

## HND-0040 — 2026-12-27T03:43:51.468114+05:30 — Phase 01 — Codex

Received HND-0039 on main at 6970778. Owner requests a documentation handoff. Reconcile the installed app, training evidence and local changes with the startup guides. Check links and defaults. Preserve all working files and private data.

## HND-0041 — 2026-12-27T03:44:19.592856+05:30 — Phase 01 — Codex

**Resume the native Mac experiment in the existing folder** `/Users/nihalt/Documents/projects/vartha`. Phase 01 is BLOCKED. Phase 00 passed. Required 1/10, optional 0/2. The owner requested a documentation transfer only. No new commit or push.

1. Run `git status --short --branch -uall` and `git log -2 --oneline`. At transfer, main points to `6970778`. Read [RESUME.md](RESUME.md), the entry instructions, DEC-0027 and CHG-0047 through CHG-0050. Append a receipt after verification.
2. Preserve untracked `tools/mac/`, `tools/malayalam/`, `docs/mac-evaluation.md` and `evidence/phase-01/mac-ml-v1.json`. Modified files include the root trackers, CODEX, PROMPTS, README, RESUME, docs/live-test.md, docs/phase-01-runbook.md and evidence/phase-01/gate.md. A clone at HEAD lacks the current work. Local-only files include `dist/Vartha.app`, `models/weights/indic-adapted/ml-v1/`, the environment and private caches. No clean, reset, reinstall or retraining is needed for startup.
3. Open `~/Applications/Vartha.app`. Follow the [comparison steps](RESUME.md#next-experiment). Focus on conversational Malayalam endings and spacing while preserving English. The default is original decoder plus spelling. The tuned model had 238 versus 232 word errors on the first public group. On the second, original plus spelling had 210 versus 212 for tuned plus spelling. Do not reuse either group for independent validation. No private speech was used for training. The browser lab remains separate.
4. The installed and build bundles and model directory were present at transfer. Verified app defaults against Swift source. `.cache/bilingual/bin/python tools/mac/test_orthography.py` passed 4/4 and `git diff --check` exited 0. No new recognition run, microphone activation or rebuild this session. See HND-0039 for the earlier build tests. Windows, Metal, real consented speech, repeatability, licensing and distribution gates remain open. Development downloads allowed, inference offline. Keep personal material private. No Phase 02 or release approval.

## HND-0042 — 2026-12-27 03:50 IST — Phase 01 — Codex
Received HND-0041. Verified dirty main 6970778, both bundles, ml-v1 and four spelling tests. Preserve the installed app and prior files.

## HND-0043 — 2026-12-27 03:56 IST — Phase 01 — Codex
At /Users/nihalt/Documents/projects/vartha on main 6970778 preserve HND-0041 dirty files plus tools/mac, tools/malayalam, evidence/phase-01/mac-consensus.json, docs/mac-evaluation.md and updated README, RESUME, trackers. No commit or push. Installed ~/Applications/Vartha Malayalam.app separately. Earlier bundles unchanged. Phase 00 passed, 01 BLOCKED, required 1/10 optional 0/2.

See docs/mac-evaluation.md for commands. Nested sandbox and download DNS failures resolved with approved execution. Swift typecheck scope error fixed before build. Network-denied spacing_eval.py, consensus_eval.py and --replicate exited 0. Rejected spacing. 123 distinct public validation clips exhausted. Nine Mac tests, build.py, --code-only, strict signature, public ml/en/both file checks and installed ml compare check passed. UI confirmed Malayalam, comparison and spelling enabled, tuned off, consent unchecked and Record disabled. No microphone or private speech used. Rust unchanged and not rerun.

Next read RESUME.md line 1, git status -sb -uall. Compare identical consented natural speech with independent references, comparison on/off. Preserve public splits and excluded test rows. Metal, Windows, licensing and other gate checks remain open. No Phase 02 or distribution.

## HND-0044 — 2026-12-27 04:02 IST — Phase 01
Verified HND-0043 dirty main, current consensus and worker. Owner reports missing words and estimates 60–70% coverage. Target over 90%. No reference for this take yet.

## HND-0045 — 2026-12-27 04:09 IST — Phase 01
Verified dirty main 6970778 in /Users/nihalt/Documents/projects/vartha. Preserve HND-0043 files plus tools/mac/coverage_ml.py, test_coverage.py, Swift, builder, worker, tools/malayalam/mixed_eval.py, evidence/phase-01/mac-mixed.json and updated docs and trackers. All local. Three private Mac bundles retained. No upload or private speech use.

See docs/mac-evaluation.md for commands. Both groups and revisions ran network denied, exit 0. 16 tests, Swift typecheck, build, strict signature and installed --check-audio both compare passed (5 segments, both scripts). Window showed mixed and spelling enabled, tuned off. Consent was checked at observation despite source default false. Agent did not interact with checkbox or microphone. Verify cold start before capture. Review playback untested. Rust unchanged. No 90% claim.

Next read RESUME.md line 1, git status -sb -uall. Need authorized natural mixed reference and timestamps, inspect omissions and review flow. Phase 00 passed, Phase 01 BLOCKED 1/10 required and 0/2 optional. Metal, Windows, licensing and gate remain open. No Phase 02.

## HND-0046 — 2026-12-27 04:15 IST — Phase 01
Received HND-0045 on dirty main 6970778. Verified installed and built bundles, weights and spelling tests. Owner reports mixed speech works best with switch checking off.

## HND-0047 — 2026-12-27 04:18 IST — Phase 01
Main 6970778 at /Users/nihalt/Documents/projects/vartha. Preserve HND-0045 dirty files plus tools/mac/ReviewCheck.swift and check_mixed_parity.py. Changed worker, Swift, builder, test_coverage and guides/trackers. Installed Vartha Mixed 2 separately via local build clone, build.py --code-only and clone to Applications. No commit or push. Preserve all open drafts. No microphone operation by agent.

See docs/mac-evaluation.md. Swift ReviewCheck, 18 offline tests, build, signature and offline parity exited 0. Confirmed settings in the running window. No natural references or accuracy verification, no Rust changes or retest. Next read RESUME.md line 1, git status -sb -uall. Prioritize authorized natural mixed references over constructed pairs. Phase 00 passed, Phase 01 BLOCKED 1/10 required 0/2 optional. 90% unmet, remaining gates unchanged. No Phase 02.

## HND-0048 — 2026-12-27 04:20 IST — Phase 01
Received HND-0047 on dirty main 6970778. Verified installed builds and one matching temporary take. Owner requests local comparison with existing audio. No training, upload or change to the open take.

## HND-0049 — 2026-12-27 04:25 IST — Phase 01
Main 6970778, /Users/nihalt/Documents/projects/vartha. Preserve HND-0047 changes, modified tools/live-test/bilingual.py, Mac worker, builder, Swift, tests and docs. New mixed_context.py, test_mixed_context.py, check_context_mac.py and switch_stress.py. No Git commit or push. Installed Vartha Mixed 3 separately via code-only clone. Keep existing apps and takes intact. Original and revised comparisons in ignored private/phase-01/current-mix. No private training, external inference or mic activation. Playback links depend on temporary audio still existing.

Network-denied installed worker comparisons, 23 tests, long and short public probes, build and signature exited 0. See docs/mac-evaluation.md. No public WER improvement, owner confirmed language only. No fresh human transcript. HTML playback and new UI actions untested, Rust unchanged. Next read RESUME.md line 1 and git status -sb -uall. Obtain independent natural references before scoring. Phase 00 passed, 01 BLOCKED 1/10 required 0/2 optional. Quality, licensing, repeatability, Metal and Windows remain open. No Phase 02.

## HND-0050 — 2026-12-27 04:29 IST — Phase 01
Received HND-0049. Verified dirty main 6970778, current Mixed 3 mixed selection and matching temporary take. Owner reports isolated languages work, combined mode fails. Do not modify live draft or retain raw audio.

## HND-0051 — 2026-12-27 04:35 IST — Phase 01
Dirty main 6970778 at /Users/nihalt/Documents/projects/vartha. Preserve HND-0049 files, new tools/mac/specialists.py, test_specialists.py, evidence/phase-01/mac-specialists.json and modified worker, mixed_context, Swift, ReviewCheck, test_coverage, builder and docs. No commit or push. Keep older bundles and open takes. Comparison in ignored private/phase-01/mode-check depends on temporary audio for playback. No private training, mic activation or uploads.

See docs/mac-evaluation.md. Swift review harness, 29 Python tests, both public comparisons, cloned code-only build, signature and installed three-mode comparison passed under local checks. Word errors still evident. No independent conversational WER. New UI playback and comparison links untested. Rust unchanged. Next read RESUME.md line 1 and git status -sb -uall. Preserve earlier work, check real references. Phase 00 passed, 01 BLOCKED 1/10 required 0/2 optional. 90% and other gates open. No Phase 02.

## HND-0052 — 2026-12-27 04:39 IST — Phase 01
Received HND-0051. Reconciled clean main fc973ef (includes prior local source) and origin/main, no tags, gh release list returned []. Earlier temporary take no longer present. Preserve installed builds, private data and gate status.

## HND-0053 — 2026-12-27 04:51 IST — Phase 01 — Codex → next agent

**Start with [RESUME.md](RESUME.md) line 1.** Owner requested handover. Phase 00 passed. Phase 01 BLOCKED, 1/10 required, 0/2 optional. In /Users/nihalt/Documents/projects/vartha run `git status --short --branch -uall` then `git log -2 --oneline`. Main and origin/main at fc973ef include Mixed 4. The commit title does not prove release. GitHub CLI returned no releases. No new commit or push.

- Preserve modified README.md, docs/mac-evaluation.md, tools/mac/{Vartha.swift,build.py,test_coverage.py,worker.py}, RESUME.md, PROMPTS.md, PROGRESS.md and append-only trackers. Untracked tools/mac/{recover.py,test_recover.py} and tools/malayalam/{check_installed_quiet.py,check_quiet.py,check_recovery.py,collect_coverage.py} are needed. Keep ignored files private and local.
- Mixed 5 built separately from a cloned local bundle using build.py --code-only. Installed at ~/Applications/Vartha Mixed 5.app. Build, codesign --verify --strict, Swift ReviewCheck, 38 offline Python tests, installed quiet comparison, launch and README local link checks passed. No microphone activation, private training or audio upload. No new Rust tests. No fresh-machine install validation.
- [Commands](docs/mac-evaluation.md). Network-denied installed quiet test exited 0. Artificial attenuation yielded 31 deletions in Mixed 4 versus 0 deletions, 11 substitutions and 4 insertions in Mixed 5. Development cache 60–71 replay gave 170 to 159 edits in 584 words, all improvement on one pair. Final check_recovery.py 72 12 exited 0, both 178 edits in 557 words (8 deletions, 33 insertions, 137 substitutions). Initial local spelling path error fixed. Stale provisional benchmark terminated (143) to ease memory pressure. Final tests finished. Run heavy models sequentially.
- **Open defect** · Mixed 5 showed a word split at 35.76 s in an existing 42.453 s AAC. Native reader and offline ±3/5 s probe exited 0. Private diagnostics remain ignored. No application fix implemented for this cut. See [next experiment](RESUME.md#next-experiment) for safe inspection, entry points and checks. Earlier temporary takes may no longer exist. Preserve the open draft and older bundles.
- No proof of 90% accuracy. Obtain independent natural references. Keep Windows, Metal, licensing, reproducibility, packaging and remaining acceptance checks open. No Phase 02, distribution or push approval. Append the next receipt after verification.

## HND-0054 — 2026-12-27 05:26 IST — Phase 01 — Codex
Received HND-0053. Main clean at 5999968 matching local origin/main. This now includes Mixed 5 and tests. Verified both bundles, local diagnostic and prior edge results. Owner asks for speaker labels, mixed text and audio improvements and repeated testing. Keep previous versions and open drafts intact. Stay in Phase 01.

## HND-0055 — 2026-12-27T05:43:00+05:30 — Phase 01 — Codex → next agent

Start with [RESUME.md](RESUME.md) line 1. Run `git status --short --branch -uall` and `git log -3 --oneline` in /Users/nihalt/Documents/projects/vartha. Entry main 5999968 already included Mixed 5. Main source checkpoint 9617859 includes Mixed 6 and tests. Documentation checkpoint follows with README, RESUME, PROGRESS, PROMPTS, CHANGELOG, DECISIONS, HANDOFF, docs/mac-evaluation.md and evidence/phase-01/{gate.md,mac-mixed6.json}. No push. Keep all older versions and open takes. Final Mixed 6 installed and launched in ~/Applications. First test build kept under dist/Mixed6-first-check.app. Models, caches, private material and builds are ignored.

- [Checks and sources](docs/mac-evaluation.md), [counts](evidence/phase-01/mac-mixed6.json). Mixed comparison 72 12 and corrected pair 76 1, offline check_bundle6.py --public, native --check-speakers on the public bilingual control, 51 Mac and 20 lab tests, 11 tooling tests, Swift ReviewCheck, cargo fmt, release locked offline Clippy and eight Rust tests, Node syntax and signature all exited 0. Old AVAssetReader APIs produce SDK warnings. Earlier broad gain had a regression, now removed. Rechecked all 36 prepared inputs and repeated the affected clip. Final public stress run 50.81 s wall for 144.48 s of repeated read speech. This is neither real meeting evidence nor a controlled performance study.
- Existing private control replayed locally without speaker grouping. One reversible word join at 35.76 s, both standalone modes identical. No audio uploaded, private training, new mic recording or draft changes. Inspected synthetic offscreen start, recording and draft views. No interactive live mic, save panel, playback or real participant validation. Speaker segmentation can change words. See DEC-0034/35.
- Phase 00 passed. Phase 01 BLOCKED, 1/10 required, 0/2 optional. Next obtain independently checked natural references and anonymous turn timings, then evaluate both settings offline. No proof of 90%, physical group consent, 120+ s real meeting, novice setup, clean installation, Windows, Metal or complete licensing. No Phase 02, distribution or push.

## HND-0056 — 2026-12-27 05:46 IST — Phase 01 — Codex
Received HND-0055. Clean main c737f77, installed Mixed 6 signature verified. Public GitHub default main 5999968, no detected licence. Owner requests Week 1 documentation audit, missing material and prominent Speaker 1/2 turns. Preserve previous apps and private data. No submission, permissions changes or push.

## HND-0057 — 2026-12-27T05:58:00+05:30 — Phase 01 — Codex → next agent

Start with [RESUME.md](RESUME.md) line 1. In /Users/nihalt/Documents/projects/vartha run `git status --short --branch -uall` and `git log -4 --oneline`. Main source checkpoint 844f024, documentation checkpoint follows. Public GitHub main showed 5999968 at read-only check. No push, public distribution, submission or permissions changes. Keep all app versions and drafts intact. New Vartha Mixed 7 installed and launched separately, strict signature verified. Older experimental copy and incomplete intermediate copy kept in ignored dist. Use [Week 1 audit](docs/week-1-review.md), [build instructions](docs/build-mac.md) and [results](evidence/phase-01/mac-mixed7.json).

- User confirmed independent entry and MIT. README uses maker handle and omits city. Software screenshots under media, package inventory and silent MP4 show synthetic data only. No recorded voices in video. The ignored local walkthrough helper in .cache/week1 uses an isolated app view, generated test input and actual offline worker. Automatic labels merged both synthetic voices, known count 2 returned 1/2/1. Repeated synthetic export, offline check_bundle6.py --app on installed Mixed 7 --public, Swift review and other checks in CHG-0071 exited 0. Existing SDK deprecation warnings remain.
- Next verify independent human references and anonymous speaker turn timings, natural language switches and fresh installation. Real 120+ s group proof, visible consent validation and novice setup timing remain open. No new microphone capture or private uploads. Check public links after any future authorized push. Phase 00 passed. Phase 01 BLOCKED 1/10 required 0/2 optional. Windows, Metal, full licence review and reproducibility open. No Phase 02 approval.

## HND-0058 — 2026-12-27 06:16 IST — Phase 01
Received HND-0057. Verified local main and live origin/main 6d9b4b0. Owner pushed the prior work. The new media/recorded.mov was ignored by *.mov. Owner explicitly cleared this file for publication and requested a commit and push. No permission for any other recording.

## HND-0059 — 2026-12-27 06:16 IST — Phase 01 — Codex
Read RESUME.md, git status -sb and git log -2 --oneline. Main at 6d9b4b0 on entry. Owner authorised adding media/recorded.mov and pushing this fix only. See CHG-0072. Verify the GitHub main tree against local HEAD and the video blob 656582da45b9c392787a80fdfcea63f1ab1686e1. Do not replace the tracked video with private footage. No application or model changes. Phase 00 passed, Phase 01 BLOCKED, required 1/10 optional 0/2. Real discussion, timed setup and other gates still open. No further publication authorised.

## HND-0060 — 2026-12-27 06:19 IST — Phase 01
Received HND-0059. Clean main f944990 matches origin/main, GitHub releases empty. Mixed 7 local signature verified. Owner requests Mac installation media locally only. No upload or release.

## HND-0061 — 2026-12-27 06:21 IST — Phase 01 — Codex
Start with RESUME.md then git status -sb. Main f944990 on entry. Private installation media created locally in dist only. Run `cd dist && shasum -a 256 -c Vartha-Mixed-7-macOS-arm64.dmg.sha256`. DMG 3289193230 bytes. See CHG-0073. Ejected after fresh-copy verification. Offline copy produced both scripts in 3 sections with 2 voice groups. No app code changed. Keep the installer, staging and models private. GitHub has no published installer. Phase 01 BLOCKED, required 1/10 optional 0/2. No external distribution or submission. Next obtain real group and independent setup evidence with appropriate consent.

## HND-0062 — 2026-12-27 06:28 IST — Phase 01
Received HND-0061. Clean main a308033, local Mixed 7 DMG over the GitHub release limit. Owner now explicitly requests a public GitHub Mac version. Preserve private weights, recordings and local DMG. Prepare a separate first-run download preview with verified public artifacts. No event submission or phase advance.

## HND-0063 — 2026-12-27 06:39 IST — Phase 01 — Codex
Start with RESUME.md, git status -sb and git log -3 --oneline. Owner explicitly requested the Mac app on GitHub. Main was a308033 on entry. Preview implementation d9beb29, tagged release v0.1.0-preview.1 at 95f1dc4, then this tracking update. See DEC-0039 and CHG-0074–0076. The GitHub preview uses user-approved downloads from upstream. The private 3.29 GB Mixed 7 DMG stays local. Verify the public version with `gh release view v0.1.0-preview.1 --repo MrNihalT/vartha` and `cd dist && shasum -a 256 -c Vartha-macOS-arm64.dmg.sha256`. No need to republish. Preserve local models, apps and takes. No further publication or form submission authorised. The Mac preview is ad-hoc signed and lacks notarisation. Test on another Mac with protections enabled, then seek timed novice and consented real group evidence. Phase 00 passed. Phase 01 BLOCKED, required 1/10 optional 0/2.
