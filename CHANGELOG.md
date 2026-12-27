# Change history (append only)

## CHG-0000 — 2026-12-26 IST — Planning
Created the agent starter documents only. No software, model weights, test artifacts or installable build created. Next: Phase 00 inventory and repository setup.

Future template: CHG-ID | ISO timestamp | phase | agent | exact changed files/behavior | reason | linked decision | commands/results/exit codes | evidence | failures/unrun checks | impact on gates | commit or uncommitted | next action.

## CHG-0001 — 2026-12-26 IST — Planning assistant
Revised CODEX.md and PROMPTS.md for Rust-first architecture; updated PROGRESS.md, DECISIONS.md and HANDOFF.md. Reason: owner requested Rust. Documentation only; toolchain, builds and inference remain untested. Next: Phase 00. DEC-0001.

## CHG-0002 — 2026-12-26T22:17:15.204878+05:30 — Phase 00 — Codex
Read all nine project Markdown files before changes. Moved them unchanged from Vartha-Agent-Starter/ to the workspace root (then updated trackers); removed the empty starter directory. Initial SHA-256 inventory: evidence/phase-00/starter-sha256.json. Root was not a Git repository (git status exit 128); no prior implementation existed. Inventory found Rust/Cargo/Node/npm/Apple CLT available; CMake absent from PATH. Direct sysctl probes failed with permission errors; Node os API reported hardware successfully. No software installed or application built. Plan recorded in PROGRESS.md. Uncommitted; next initialize Git and persist inventory, sources and gate evidence. DEC-0002 will record root choice.

## CHG-0003 — 2026-12-26T22:21:00.970262+05:30 — Phase 00 — Codex
Added .gitignore/.gitattributes, README.md, scripts/inventory_environment.py, docs/environment.md, docs/development.md, docs/platform-plan.md, docs/requirements.md, evidence/README.md, evidence/phase-00/environment.json and repository-init.txt. Updated CODEX.md to 1.2 and appended DEC-0002–0004. Purpose: reproducible sanitized inventory, private-data/build exclusions, actual prerequisites, initial model comparison scope, official challenge/deadline traceability, and honest Windows/runtime/submission plan. Commands: inventory script exit 0; individual raw exits retained in JSON. rustc/clang compile and run probes all exit 0; sysctl probes exit 1; xcodebuild exit 1 with CLT selected; Git read probes exit 128; CMake missing on PATH. git init -b main failed exit 1, so Phase 00 BLOCKED despite completed independent documentation. Rust workspace/frontend/Tauri/ASR/Windows checks unrun (no application manifests/tools/models). No dependency installation, recording, remote, commit, push or public release. All files uncommitted. Next: validate links, privacy ignore behavior, provenance and gate report, then owner resolves Git and reviews Phase 00; no Phase 01 work.

## CHG-0004 — 2026-12-26T22:23:24.334713+05:30 — Phase 00 — Codex — Bootstrap validation and final checkpoint
Added evidence/phase-00/gate.md, validation.json and validation-final.json. Finalized PROGRESS.md and HANDOFF.md with BLOCKED state and exact resume action; no application changes. Independent validation command exited 1: initial 6/8 included a report link checked before the report was written, plus missing actual Git repository. Fresh Markdown scan exit 0 resolved the ordering issue; reconciled final report is 7/8, with only actual repository isolation failing (exit 128). Original failed scan preserved. Four unchanged agent-entry files match SHA-256; all nine starter documents retained; Rust/Clang compiler probes all passed; all 31 privacy/build-output/lockfile ignore cases passed in a removed temporary test fixture (fixture init exit 0; check-ignore exits 0 for ignored and 1 for allowed). The scratch ignore fixture is not the project repository. No root Git bypass. No dependencies installed or models/audio fetched. See DEC-0002–0004. Unrun checks: all application, ASR, frontend, installer and Windows tests; no manifests or implementation yet. Phase 00 remains BLOCKED, required 0/9, optional 0/2; cannot claim acceptance or commit. All root documents, docs/, scripts/ and evidence/ are uncommitted; original .DS_Store unchanged. Next: permitted root Git initialization/isolation evidence, then Phase 00 owner review; no Phase 01 advance.

## CHG-0005 — 2026-12-26T22:30:27.786670+05:30 — Phase 00 — Codex — Resume and scope receipt
Updated PROGRESS.md to IN_PROGRESS for requested revalidation and appended HND-0005 receipt. Entry Git commands all exit 0: correct root/main, clean status, HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365, existing origin, local HEAD...origin/main counts 0/0; git diff --check exit 0. Owner initialized/committed externally; no git init or metadata mutation repeated. Plan: fresh inventory and full Phase 00 checks, then future host-controlled browser/LAN-sharing specification only (new required Phase 07A after core Phase 07; decision to follow). Previous gate evidence preserved. Phase 01 not authorized; no network sharing listener or dependencies created. These receipt/tracker edits uncommitted.

## CHG-0006 — 2026-12-26T22:33:25.702632+05:30 — Phase 00 — Codex — LAN-sharing requirement and fresh inventory
Added docs/lan-sharing.md with host approval, immutable transcript snapshots, local code/URL/QR/browser read/download, finite expiry, rate/resource limits, revocation of derived access, privacy/transport/lifecycle constraints and SH-01–SH-11 acceptance matrix (all unrun). Updated CODEX.md to 1.3, README.md, docs/development.md, docs/platform-plan.md, docs/requirements.md and PROGRESS.md for future required Phase 07A after 00–07; preserved existing phase IDs and recorded optional online extension. Appended DEC-0005 and handoff checkpoint. Required phase count increases to 10, optional stays 2. No code/dependencies/listener/QR implemented; no phase advanced.
Fresh inventory: python3 scripts/inventory_environment.py via captured subprocess, exit 0; evidence/phase-00/environment-recheck-20261226.json, no prior evidence overwritten. Four compiler compile/run probes passed; Git root/status probes now exit 0; CMake still missing, sysctl probes exit 1, xcodebuild exit 1 with CLT selected. Source review: official Axum/Tower docs, challenge/guide and Tauri prerequisites; no dependency pins or online account actions. Final bootstrap validation pending before marking PASSED. Changes uncommitted on main at 7dd01ff812c149c1240a9241ba61ae921c7f4365; no fetch/push or metadata edits. Next: actual-repository privacy/provenance/links/isolation checks and final Phase 00 gate.

## CHG-0007 — 2026-12-26T22:36:33.462706+05:30 — Phase 00 — Codex — Acceptance passed and review checkpoint
Added evidence/phase-00/validation-recheck-20261226.json and gate-recheck-20261226.md; reconciled PROGRESS.md, CODEX.md, README.md, docs/environment.md, docs/development.md, evidence/README.md and historical gate.md navigation; appended DEC-0006 and HND-0007. Inline Python validator exit 0, all 8 checks passed, using actual-root Git ignore checks (31 cases), original document hashes, Markdown links, fresh Rust/Clang smoke results, honest missing-tool record and no app/sharing scope expansion. Repository root/.git/main/HEAD/remotes/status reads and git diff --check exit 0. Four fresh compiler commands exit 0. No initial failed artifact was removed or overwritten; historical gate body retained beneath a supersession note. Phase 00 PASSED; 1/10 required, 0/2 optional. New sharing SH-01–SH-11 all unrun. All application/model/frontend/Windows/runtime/install/setup tests remain unrun because later-phase implementation/resources do not exist. No Git metadata changes, commit, fetch/push, dependency install or sharing listener. Changes uncommitted on main at 7dd01ff812c149c1240a9241ba61ae921c7f4365; final dirty paths in HND-0007. Next: report gate and wait for owner approval before 01.

Final post-documentation audit — 2026-12-26T22:37:10.791554+05:30: inline Python audit exit 0; all 18 Markdown files have resolving relative links, append-only CHANGELOG/DECISIONS/HANDOFF prefixes and all original raw evidence bytes preserved, historical gate body retained, Python syntax valid, 11 future sharing acceptance rows present/unrun, no application manifests/crates/models, current progress/gate consistent; git diff --check exit 0. No additional dirty paths created by this audit.

## CHG-0008 — 2026-12-26T22:40:57.564822+05:30 — Phase 01 — Codex — Receipt and preservation checkpoint
Preserved all 16 approved Phase 00 dirty paths in evidence/phase-01/phase00-snapshot.json and phase00-working-tree.patch, with ignored local .cache/checkpoints/phase00-approved.tar.gz. Appended HND-0008 and set PROGRESS.md Phase 01 IN_PROGRESS (Phase 00 remains PASSED). Read all project Markdown before work; git diff --check exit 0. git add explicit Phase 00 paths failed exit 128 (.git/index.lock Operation not permitted); no commit, metadata workaround or push. Shell curl -I --max-time 15 https://crates.io failed DNS exit 6, Cargo registry/src absent, CMake absent on PATH/known locations. These are blockers to dependencies/checkpoint, not ASR failures. Asked owner for authorized audio/references, Windows build access and environment/network resolution. Next: upstream source inspection, modular PoC and runnable independent checks; no app/sharing/diarization/summarization.

## CHG-0009 — 2026-12-26T22:49:27.974192+05:30 — Phase 01 — Codex — PoC sources and independent engineering checks
Added Cargo.toml, crates/asr/Cargo.toml and src/{lib,domain,model,engine}.rs, tools/asr-cli/Cargo.toml and src/main.rs, models/manifest.json, scripts/{provision_models,evaluation,benchmark_asr}.py, scripts/check-windows.ps1, tests/fixtures.manifest.example.json and test_phase01_tools.py; .gitignore now excludes models/weights/. Modular local-only sources implement manifest/hash checking, strict WAV input, CPU/optional Metal configuration, timestamp validation and real-results-only timing/JSON interface; no native build yet. Benchmark harness requires owner-confirmed authorized en/ml/natural-mixed fixtures, scores only supplied references, saves raw text/logs privately, and can request OS network-denial execution after provisioning. No fabricated ASR outputs. Decisions DEC-0007–0008.
Executed commands/results: evidence/phase-01/checks-increment1.json. cargo fmt --all and --check exit0; Python9 engineering tests passed (exit0); rustc domain test compile and5 tests passed (exit0). Offline Cargo lock/clippy/workspace tests/Windows target checks all exit101 before dependency resolution (hound absent). Actual cargo generate-lockfile online exit101, index.crates.io DNS failure. Explicit Small provisioning attempt exit1 on DNS, partial staging removed; no weights installed. CMake command missing. Native Metal probe compile0/run2 (no exposed device). Raw evidence provision-attempts.json and metal-device-probe.json; observations are not inference benchmarks. No lock, model recommendation, Windows compilation, measured ASR time/memory/accuracy or offline-inference pass exists. PowerShell script prepared, not parsed/executed on Windows. All work uncommitted at initial HEAD; Git checkpoint still denied. Next: resolve permissions/network/CMake/fixtures, actually compile/infer/benchmark, and save honest feasibility report/gate status.

## CHG-0010 — 2026-12-26T22:58:26.885797+05:30 — Phase 01 — Codex — Evaluation safeguards and blocked report
Added docs/phase-01-feasibility.md, docs/phase-01-runbook.md, evidence/phase-01/{gate.md,benchmark-status.json,upstream-metadata.json}. Updated benchmark/provision helpers for explicit UTF-8, reviewed-lock prerequisite and engine/lock provenance; added corrupt-download cleanup/atomic fixture tests; Windows script checks LLVM/Clang/rustup prerequisites. Changed the Metal error wording to avoid implying verified device execution. Source-only changes; native still unbuilt. Actual follow-up checks: checks-increment2.json, Python11 tests pass, cargo metadata --no-deps and fmt pass, Git patch stat parses, all16 Phase00 archive hashes match, git diff --check exit0. Original raw failed results retained. Owner confirms all3 language categories but will add recordings later, no Windows access arranged, and intends to enable Git/network; intent does not constitute measured access. Benchmark artifact explicitly records0 inference runs/null scores, report withholds model recommendation and gate stays BLOCKED. No paid/elevated installs, models/audio, native builds or ASR results. Next: live permission recheck where possible, final docs/source audit and resumable handoff; wait for resources, never advance02.

## CHG-0011 — 2026-12-26T23:00:26.059360+05:30 — Phase 01 — Codex — Final blocked checkpoint
Synchronized CODEX.md1.4, PROGRESS.md, README.md, docs/development.md, docs/platform-plan.md, docs/requirements.md and evidence/README.md to owner-authorized01/BLOCKED state; report/runbook/gate preserve all missing evidence. Access recheck in evidence/phase-01/access-recheck.json: frozen indexed-patch --check exit0, actual application exit128 (index.lock forbidden), curl index.crates.io exit6, CMake absent. No commit or provisioning success assumed from owner intent. Resource replies recorded: actual recordings later, no Windows access. README correctly calls native source unbuilt, benchmark status0/null, no baseline recommendation. All work uncommitted at initial main HEAD. Original16 approved Phase00 changes preserved and prior evidence/append-only history retained. No phase advance. Final source/docs/ignore/format checks follow; exact results appended after execution. Next: wait for access/resources, then resume native build/provisioning and real model comparison from runbook; never mark01 passed on partial evidence.

Final independent audit — 2026-12-26T23:02:15.596350+05:30: evidence/phase-01/final-audit.json, exit 0; 21 Markdown files with resolving relative links, Python/TOML syntax valid, private/model/cache exclusions and source/lock trackability checked, all 16 Phase 00 archive hashes and raw Phase 00 evidence unchanged, fmt/diff-check exit 0. No model weights or Cargo.lock/native executable; ASR measurement rows remain null. Full dirty paths and exact resume/resources in HND-0011. This is a blocked checkpoint, not Phase 01 acceptance.

## CHG-0012 — 2026-12-26T23:19:29.065213+05:30 — Phase 01 — Codex — Single-recording entry
Added sanitized evidence/phase-01/single-audio/receipt.json; private container inspection saved outside Git. Updated PROGRESS.md and appended HND-0012. Actual tree drift: CMake/cache/Cargo.lock/two weights now exist; uncommitted work preserved. file identified original Ogg Opus mono48k input header, afinfo failed exit1. Language not established from filename. User permits initial local same-recording test only; no complete multilingual benchmark or gate pass. No Git/DNS resolution or install attempted. Next: existing-resource decode, model byte integrity and offline build before inference.

## CHG-0013 — 2026-12-26T23:32:01.346338+05:30 — Phase 01 — Codex — Verified resources, converted source and initial native failures
Added evidence/phase-01/single-audio/{cpu-build.json,cpu-build.stdout.txt,cpu-build.stderr.txt,model-integrity.json,audio-conversion.json,initial-cpu-runs.json}. Existing locked/cache-only CPU release build exit0; both real model sizes/hashes match. Original Ogg unchanged; private decoded and normalized WAV files created using existing Firefox libgkcodecs plus afconvert (resample0), no install/upload/Git/DNS work. Container end timestamp29.86sec differs from audible29.8535sec due312-frame initial granule/pre-skip; normalized477656 frames16k monoPCM16. Initial Small native execution detected ml but strict UTF-8 extraction failed; Turbo auto en yielded hyphen-only segments. time -l denied kern.clockrate and could not report RSS; wrapper exits1 cannot be called successful measurements. Actual outputs/logs private; initial failure timings not final comparisons. Patched native byte decoding to expose warnings/raw bytes/full joined transcript and detected language/native version; added two regression tests, not yet run at this checkpoint. DEC-0009. Next validate source/tests and run honest one-recording trials with isolated resource measurement.

## CHG-0014 — 2026-12-26T23:42:58.421131+05:30 — Phase 01 — Codex — Four real CPU diagnostics and quality report
Extended engine/CLI to preserve rejected native segments with explicit validation/encoding warnings; domain timestamp bounds remain strict. Added real detected language/native version/full native byte-concatenation diagnostics and two encoding regression tests. Offline native fmt/test (7pass)/Clippy -Dwarnings/release build all exit0, raw native-checks-preserve-rejections.json. One intermediate Small attempt failed strict timestamp bounds; retained, not counted among final four. Final auto/ml-hint runs for both models completed JSON diagnostics; measured fresh-parent getrusage peak RSS and wall/decode/RTF, private stdout/stderr retained. Added evidence/phase-01/single-audio/{diagnostic-cpu-runs.json,malayalam-hint-cpu-runs.json,comparison.json}, private comparison.md and docs/phase-01-single-recording.md. Automatic Small4.913756sec/777273344bytes vs Turbo7.261045sec/967114752bytes; one run/condition, not universal performance. ml diagnostics3.894253sec/777158656bytes and7.932269sec/1327742976bytes. Source owner describes Malayalam/English, no reference: WER/CER null, code-switch preservation not demonstrated, no output approved. Raw failures and corrupted/repetitive/hyphen outputs not hidden or rewritten. DEC-0010. Total7 model invocations including3 earlier problematic probes;4 final measurement rows. No physical offline/Metal/Windows claim, no installs/Git/DNS work. Phase01 remains BLOCKED; final tracker sync/audit/handoff next.

## CHG-0015 — 2026-12-26T23:44:44.282237+05:30 — Phase 01 — Codex — Current-state/report synchronization
Added latest report docs/phase-01-single-recording.md; synchronized CODEX1.5, README, PROGRESS and Phase01 gate to actual local CPU builds/integrity/measurements and unmet quality. Historical feasibility/runbook get explicit supersession/current no-Git/DNS banners; old raw evidence retained. Source owner reports Malayalam/English/no reference; comparison raw text stays private. Four exact final condition rows and earlier failures remain distinct; no corpus inflation or model recommendation. Native source last passed7 tests/Clippy/release; final docs/source/ignore/original-preservation audit follows. No Git mutation, downloads, installs or phase advance. HND-0015 will contain complete resume/status.

Final single-recording audit — 2026-12-26T23:46:53.994288+05:30: evidence/phase-01/single-audio/final-audit.json, exit0. Original audio/owner lock/measured binary hashes unchanged; WAV format/frame count validated; all4 final rows/actual positive wall/RSS checked; accepted timestamps in bounds, native rejects/encoding warnings retained, all outputs unapproved and WER/CER null. Private audio/text/weights ignored; public measurements/lock trackable.22 Markdown links resolve; append-only history retained; fmt and git diff --check0. Complete HND-0015 saved with actual scope, paths, commands/results/failures and exact remaining quality/corpus/platform tasks. Phase01 BLOCKED, no02.

## CHG-0016 — 2026-12-27T00:18:42.526333+05:30 — Phase 01 — Codex — Stop/session-transfer checkpoint
Owner requested stop before new English tests. Documentation/checkpoint only: RESUME.md, PROGRESS, CODEX1.6, README, PROMPTS, relevant setup/runbook/report/gate pointers, DEC-0011 and HND-0016 updated; raw history and previous measurements preserved. Added evidence/phase-01/pause-20261227.json with original-file/source/binary hashes and exact pending work. Ignored source archive/current CPU binary snapshot at .cache/checkpoints/phase01-pause-20261227/. English file present28508bytes/SHA4c65e9048ccebc1bbe1412a940b5e5c1197c69e5c338d3c22c8ddd2a60824d57; first original unchanged. No new format/duration/language inspection, conversion, model run, upstream CLI build, test, install, Git mutation or DNS repair. Read-only Git status/HEAD succeeded; ps launch denied EPERM, no known active tool jobs and no task jobs started this turn. Phase01 stays BLOCKED1/10 required0/2 optional. Next session: read RESUME and HND-0016; only resume English/root-cause investigation when owner asks, preserve all evidence and no02. Documentation audit follows.

Checkpoint-only audit — 2026-12-27T00:21:26.707878+05:30: all23 public Markdown files checked,99 relative links resolve; git diff --check exit0. Both original audio hashes,17 source/archive members and saved/current CPU binary verified unchanged; private recordings/local snapshots remain Git-ignored. HND-0016/DEC-0011/CHG-0016 present. No tests, inference, conversion, builds or dependency/network operations run for this pause. Phase01 remains BLOCKED; owner stop honored.

## CHG-0017 — Resume — 2026-12-27T00:26:01+05:30 — Codex
Owner resumed Phase 01 only. BLOCKED. Verified main at 7dd01ff, inherited dirty tree and both original, model and CPU binary hashes. Cached sys package lacks examples/cli. Plan private conversion, CRC and waveform checks, matched CPU trials, direct native comparison and sanitized evidence. No Git/DNS repair, fetch or Phase 02.

## CHG-0018 — 2026-12-27T00:27:27+05:30 — Phase 01 — Codex
Private pair/normalize-opus.py and four measure-one.py runs exited 0. English 197336 frames. check.py initially failed its EOS assertion. Recording EOS status explicitly revealed neither final page sets it. All 28 CRCs and available packet lengths passed. See evidence/phase-01/pair/. Direct probe compiled, comparison in progress. Uncommitted, gate BLOCKED.

## CHG-0019 — 2026-12-27T00:29:47.838770+05:30 — Phase 01 — Codex

Phase 01 remains BLOCKED after two recordings. English trials completed. Eight direct native comparisons matched Rust exactly, including the first recording’s failures. No default model selected. Added docs/phase-01-pair.md and evidence/phase-01/pair/{probe.cpp,results.json,pcm.json,direct.json,audio-conversion.json}. Updated CODEX, PROGRESS, DECISIONS, RESUME, PROMPTS, README, docs/development, phase-01 report/runbook/feasibility pointers, evidence index and gate. DEC-0012. Report lists commands and checks. clang++ and all 14 native diagnostics exited 0. No application code changes or Rust rebuild. Uncommitted. Next, review the ignored private/phase-01/pair/review.md locally against the recordings with human references. Obtain a separate authorized Malayalam fixture and confirm natural mixing. Preserve earlier trials, both originals and all dirty work. No Git/DNS repairs, downloads, publication or Phase 02.

Final audit passed for both original and WAV hashes, eight matched comparisons, four English measurement records, 55 ignored private artifacts, local Markdown links and git diff --check.

## CHG-0020 — 2026-12-27T01:11:42+05:30 — Phase 01 — Codex

Received HND-0018. Clean main now a910546 despite older dirty-state record. Commit title does not change gate. BLOCKED. Test clip 1 windows and a separate cached CPU build without BLAS/Accelerate. Keep data private and record sanitized counts.

## CHG-0021 — 2026-12-27T01:13:24.289853+05:30 — Phase 01 — Codex

Twelve explicit ml tests on clip 1 failed to recover readable Malayalam. Small produced no Malayalam characters in three windows. Turbo repeated only 3, 2 and 1 distinct Malayalam characters respectively. Disabling BLAS and Accelerate together or disabling timestamps separately yielded zero Malayalam characters for both models. A Malayalam script prompt gave one whitespace token per model, with only five distinct Malayalam characters for Small and none for Turbo. No new fixture, WER/CER or default change. Retain DEC-0007 and strict safeguards. [Evidence and commands](evidence/phase-01/ml-check.json). Cached whisper.cpp 1.8.3 builds and probes exited 0. No Rust edits or test rerun. Raw data ignored under private/phase-01/ml-check/. Main a910546, uncommitted tracker, RESUME and ml-check.json updates only. Phase 01 BLOCKED, required 1/10, optional 0/2. Next run git status --short --branch and read RESUME.md line 1. Seek a short authorized Malayalam-only control with verbatim reference before further tuning. HND-0018 platform and privacy constraints remain. No downloads, Git/DNS repair or Phase 02.

## CHG-0022 — 2026-12-27T01:16:36+05:30 — Phase 01 — Codex

Received HND-0020. Main a910546 with earlier edits intact. Owner added Malayalam AAC. afinfo failed to open. Check ADTS framing, normalize privately and test auto/ml on both CPU candidates. BLOCKED pending quality and references.

## CHG-0023 — 2026-12-27T01:18:24.629681+05:30 — Phase 01 — Codex

Small detected ml (0.984945) but produced zero Malayalam characters in both modes and rejected 41–43 s. Turbo detected en (0.585187) and produced zero Malayalam characters automatically. Explicit ml gave 218 Malayalam-block characters with only three distinct code points and a rejected 30–60 s segment. Neither produced readable Malayalam. No reference or independent listening review, WER/CER or baseline selection. Retain DEC-0007. Treat owner-described Malayalam as a third local trial pending reference review. [Sanitized evidence](evidence/phase-01/sample-003.json) counts whitespace tokens and U+0D00–U+0D7F across full output including rejects.

Apple afinfo and direct afconvert failed to open the AAC. Initial OBS library load lacked rpath. DYLD_LIBRARY_PATH=/Applications/OBS.app/Contents/Frameworks python3 private/phase-01/sample-003/convert.py exited 0 using existing OBS decoder. All 1990 frames decoded, 1024 samples per channel each, stereo averaged, no manual padding trim, Apple PCM SRC 127 to 679253 samples. Original hash unchanged. In that private folder python3 measure-one.py MODEL MODE r1 ran Small then Turbo for auto then ml, four exits 0. Same CPU configuration as HND-0018. python3 review.py exit 0, private files ignored. No Rust changes or rebuild.

Main a910546 with HND-0020 edits retained. Uncommitted trackers, README, CODEX, PROMPTS, RESUME, gate and new sample evidence. Start with git status --short --branch and RESUME.md line 1. Review private/phase-01/sample-003/review.md locally with a verbatim reference. Phase 01 BLOCKED 1/10 required, 0/2 optional. Platform, provenance and quality gates remain. No downloads, Git/DNS work, uploads or Phase 02.

## CHG-0024 — 2026-12-27T01:23:48.834600+05:30 — Phase 01 — Codex

Received HND-0022 at main a910546 with its dirty work intact. Research only. Select [IndicConformer Malayalam INT8](https://huggingface.co/akm9191/sherpa-onnx-indicconformer-ml-int8) as first Malayalam trial candidate. Its community export of the [120M model](https://huggingface.co/ai4bharat/indicconformer_stt_ml_hybrid_ctc_rnnt_large) has 137677591 bytes, a restricted Malayalam vocabulary and corrected subsampling metadata. The author reports 26.7% WER and 5.8% CER on 60 FLEURS clips. The corrected FP32 comparison had lower WER (25.3%) and higher CER (6.1%). Prefer the smaller ready export for feasibility. [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) supports macOS arm64 and Rust. For switches, evaluate [Whisper Small Manglish](https://huggingface.co/jona276/whisper-small-manglish) separately. Its author reports 44.38% WER on 500 different clips. These scores cannot rank models across datasets.

system_profiler SPHardwareDataType and uname -m confirmed M5, 10 cores, 16 GB, arm64 after sysctl denial. No matching weights found in project or checked caches. No sherpa_onnx in active Python. No downloads, audio access, inference, code tests or Git changes to the index. Only PROGRESS, RESUME and append-only logs updated. BLOCKED 1/10 required, 0/2 optional. DEC-0007 baseline unchanged. Next read RESUME.md line 1 and git status --short --branch. Owner authorization needed to lift no-download constraint before fetching the model and runtime. Verify hashes, upstream terms and attribution, segment sample 003 at speech pauses for offline CTC, measure actual performance and compare with human reference before selecting. No Phase 02.

## CHG-0025 — 2026-12-27T01:27:24+05:30 — Phase 01 — Codex

Received HND-0023 at a910546. Owner permits development downloads and requires offline runtime. Supersedes prior download restriction. Preserve dirty work and Git/DNS constraints. For mixed speech test jona276/whisper-small-manglish before Malayalam-only candidates. Pin and verify weights, integrate locally, test with network denied and preserve private outputs. Phase 01 BLOCKED.

## CHG-0026 — 2026-12-27T01:29:00+05:30 — Phase 01 — Codex

Pinned Manglish download and 479 tensor conversion succeeded, SHA-256 in models/manifest.json. Rust registry and help updated. Validation pending. BLOCKED.

## CHG-0027 — 2026-12-27T01:31:15+05:30 — Phase 01 — Codex

Five native and five exploratory 18 s maximum window runs exited 0 under macOS network denial. Mixed native has both scripts but rejected timing. Longer windows still had invalid UTF-8. Testing a shorter 10 s maximum separately. Raw artifacts private. Gate BLOCKED.

## CHG-0028 — 2026-12-27T01:34:19.087585+05:30 — Phase 01 — Codex

Development downloads are authorized. Inference must work offline. [Manglish trial](docs/phase-01-manglish.md) verified CPU inference with networking denied. Mixed output contains both scripts. Accuracy and English-only behavior remain unresolved. No default selected. Retain DEC-0007 defaults. Offer --timing windows for models without reliable timestamps. Explicit ml yielded 249 Malayalam code points and 50 ASCII letters in 9.235 s on clip 001. Malformed bytes from the first attempt remain in retried_windows. Approximate input ranges only. Review before any use.

Main a910546 under /Users/nihalt/Documents/projects/vartha. HND-0023 changes preserved. Uncommitted changes in models/manifest.json, scripts/convert_manglish.py, crates/asr/src/engine.rs and model.rs, tools/asr-cli/src/main.rs, docs and trackers. [Evidence](evidence/phase-01/manglish.json). New target/manglish release, original target/cpu preserved. Offline locked build, eight Rust tests, Clippy with warnings denied, fmt after formatting and eleven Python tests passed. All 18 private diagnostics exited 0. No Git writes or DNS repairs.

Start with git status --short --branch and RESUME.md line 1. Review ignored private/phase-01/manglish/review.md with owner references before scoring. Development downloads approved, no audio upload. No default or approval for Phase 02. Phase 01 BLOCKED pending quality, repeats, Metal, Windows and reproducibility/licensing. Required 1/10 and optional 0/2.

## CHG-0029 — 2026-12-27T01:38:26+05:30 — Phase 01 — Codex

Received HND-0025, dirty main preserved. Owner rejects mixed output and requests real-time UI for testing. Build a developer-only loopback test page with explicit consent, chunked microphone, playback, file comparison, local workers and Malayalam CTC. No change to planned desktop stack, LAN or phase gate. Check offline models, UI and privacy.

## CHG-0030 — 2026-12-27T01:44:23.699190+05:30 — Phase 01 — Codex

[Vartha speech lab](docs/live-test.md) is ready for owner testing. Run Vartha Test.command on this Mac. The owner found previous Manglish output unsatisfactory. Compare Malayalam CTC, Manglish and English on matching audio. Accuracy remains unverified. DEC-0018. Main a910546, inherited dirty work preserved. Added Vartha Test.command, tools/live-test/ server, HTML, JS worklet, page and CSS, docs/live-test.md and [sanitized evidence](evidence/phase-01/live-test.json). Updated startup pointers. No Rust edits in this increment.

Development downloads and local listener required scoped access after sandbox DNS/bind failures. Verify hashes at startup. Offline private/phase-01/live-check.py under network denial exited 0. Chrome .cache/live-ui-check.cjs exit 0, node --check, py_compile with workspace cache after system cache denial, zsh -n and git diff --check passed. Test instance closed. Launcher opened via macOS open, loopback listener verified. Stop with Control-C in launcher Terminal. Audio, raw output and temporary access key remain ignored. Original recordings intact.

Next run git status --short --branch then read RESUME.md line 1 and docs/live-test.md. Test actual mic with explicit consent and review matched drafts with human references. Required 1/10, optional 0/2. Phase 01 BLOCKED on quality, repeated measures, provenance, Metal and Windows. No Git/DNS repair, publication or advancement to Phase 02.

## CHG-0031 — 2026-12-27T01:50:42+05:30 — Phase 01 — Codex

Received HND-0027, prior dirty main preserved. Owner finds Malayalam CTC good for Malayalam but poor for English and mixed Whisper weak in Malayalam. Evaluate a joint model on local controls, integrate viable candidate in lab. Gama reports mixed Malayalam read speech results. Inspect pinned archive before use. Phase 01 BLOCKED.

## CHG-0032 — 2026-12-27T01:54:40+05:30 — Phase 01 — Codex

Gama hash verified. First probe hit an attention indexing error. Corrected row-wise gather. Seven offline trials completed. Auto added unrelated scripts. Malayalam prompt retained mixed scripts. Raw counts include language tags and cannot establish quality. Next verify with labeled controls. Gate BLOCKED.

## CHG-0033 — 2026-12-27T02:00:34+05:30 — Phase 01 — Codex

First ten eligible FLEURS clips per language used for development. Initial paired WER 44.4% vs Gama 47.2%. Adding pause separation reduced paired WER to 30.8% but degraded English-only. Raised minimum pause and retained mixed context for corroborated short terms. Freeze before next ten clips per language. Testing combined local strategy plus Gama alone and existing choices. No gate change.

## CHG-0034 — 2026-12-27T02:07:35+05:30 — Phase 01 — Codex

English-only controls exposed errors from full-window language prompts. Added local Zipformer agreement and Parakeet. FLEURS offsets 20 and 30 informed refinements. Short-window oversplitting lost English in the owner clip. Preserve joint text when word placement is uncertain. Final candidate frozen for offset 40. Existing test browser checks passed including local reference scoring. BLOCKED.

## CHG-0035 — 2026-12-27T02:09:36.472353+05:30 — Phase 01 — Codex

Keep Bilingual and Gama in the [lab](docs/bilingual.md) as experimental choices. Final FLEURS offset 40 yielded 30.4% paired WER vs 46.9% Manglish. Malayalam alone regressed to 66.0% vs 47.9% IndicConformer. English alone 6.0% vs 5.4% Parakeet. Do not treat constructed read-speech switches as natural conversation quality. No production default. New private drafts in private/phase-01/lab-bilingual/review.md. No owner audio upload.

Main a910546 with all prior work preserved, uncommitted. Updated Vartha Test.command, tools/live-test, docs/live-test.md, docs/bilingual.md, evidence/phase-01/bilingual.json, gate and trackers. Offline check_languages.py 40 and verify-combo.py lab-bilingual exited 0 under macOS network denial. Scoped downloads for development only. Earlier first-rows endpoint failed 501, used public parquet shards. Browser smoke passed simulated mic, sample playback, clear, scoring, WAV and narrow layout before final routing refinement. Final decoder separately tested offline. Launched new loopback lab, prior user session retained. No Rust changes or reruns this increment.

Next read RESUME.md and git status --short --branch. Use human references to inspect natural switches and false English replacements. Phase 01 remains BLOCKED, required 1/10, optional 0/2. Outstanding quality, repeatability, accelerator, Windows and licensing checks unchanged. No Git/DNS repairs or phase advance.

## CHG-0036 — 2026-12-27T02:17:39.172207+05:30 — Phase 01 — Codex

Received HND-0029 on dirty main a910546. Owner likes Bilingual and requests further improvement. Preserve its decoder as a selectable baseline, evaluate an alternative with identical inputs and new reference rows, and verify the local UI. No private uploads, Git/DNS repairs or gate changes.

## CHG-0037 — 2026-12-27T02:22:41.147948+05:30 — Phase 01 — Codex

Owner identified Malayalam endings and switches. Added an experimental plus route in tools/live-test/refined.py, aggregate check_refined.py and a longer phrase option. Offset 50 initial attempt regressed paired WER from 22.6% to 32.7%. Restored acoustic pause detection before language selection. test_refined.py initially failed adjacent word protection, then passed all five after matching the nearest equal neighbour over a wider range. node --check tools/live-test/app.js exited 0. Offline evaluations and UI checks pending. Baseline route preserved.

## CHG-0038 — 2026-12-27T02:26:21.238993+05:30 — Phase 01 — Codex

Offline offsets 50, 60, 70 exited 0. Intermediate offset 70 paired WER 25.0% vs 30.5%, exact join words tied 6/10. Browser check node .cache/refined-check.cjs exited 0 for simulated mic, consent, sample replay, reference scoring, long phrases, WAV, clear and narrow viewport. It exposed a wrong script on the English control. Private drafts in private/phase-01/lab-refined are intermediate. Restored English agreement on short sparse phrases, allowed tightly aligned English and protected adjacent terms. Recheck of sample 2 in private/phase-01/refined-recheck showed no Malayalam. Eight unit tests exited 0. Final offset 80 underway.

## CHG-0039 — 2026-12-27T02:27:44.278159+05:30 — Phase 01 — Codex

The [Bilingual+ trial](docs/bilingual.md) targets Malayalam endings and switches. The lab opens with original Bilingual first, Bilingual+ second and optional longer phrases. Final paired WER 29.3% vs 26.7%, exact joins 5/10 vs 4/10. Neither has proven natural switch quality. Next compare a consented natural take with a human reference and inspect exact words around switches. Offline runtime, development downloads allowed.

Preserved uncommitted inherited work on main a910546 in /Users/nihalt/Documents/projects/vartha. Updated tools/live-test (refined.py, test_refined.py, check_refined.py, bilingual.py, server.py, index.html, app.js, style.css), docs/bilingual.md, docs/live-test.md, evidence/phase-01/refined.json, gate.md and trackers. Mac CPU offline sandbox-exec check_refined.py 80, test_refined.py (8 tests) and private/phase-01/verify-refined.py lab-refined-final exited 0. Final private drafts in private/phase-01/lab-refined-final. All 20 windows produced text per mode. No human references or uploads. Browser smoke on prior iteration passed with simulated microphone. Rechecked final decoder separately offline, opened Vartha Test.command and verified served model order via loopback, exit 0. Existing sessions retained. No physical mic test, Rust rerun, Git or DNS repair or phase advance.

Next run git status --short --branch and read RESUME.md. Phase 01 BLOCKED, 1/10 required, 0/2 optional. Natural quality, repeatability, licensing, Metal, packaged offline and Windows checks pending.

## CHG-0040 — 2026-12-27T02:33:59.051651+05:30 — Phase 01 — Codex

Received HND-0031 on dirty main a910546. Owner requests a second correction pass. Test audio-backed revision on fresh local references and expose a comparison with the untouched draft. Preserve inherited work and privacy. Phase 01 remains BLOCKED.

## CHG-0041 — 2026-12-27T02:36:41.985071+05:30 — Phase 01 — Codex

Extends DEC-0023. Check first-column text against a second local decode of the same section with silence padding. Use Gama and the relevant specialist to limit unsupported substitutions. A free-form text rewrite risks changing the speaker's meaning. Keep both original and proposed drafts available. Offset 90 exploratory check_review.py exited 0 with three improved drafts out of 30, none worse by WER. Added a chillu check and a guard against flipping English-only drafts into Malayalam. Eight review unit tests passed. Fresh evaluation and UI checks pending.

## CHG-0042 — 2026-12-27T02:38:42.970487+05:30 — Phase 01 — Codex

[Second pass](docs/bilingual.md) now checks Bilingual drafts offline against the audio and highlights proposed words. Bilingual+ remains available. Fresh paired WER fell from 25.4% to 21.7% with exact joins unchanged at 5/10. No changes on the three owner recordings. Next evaluate natural switches against human references. Phase 01 BLOCKED, required 1/10 and optional 0/2.

Dirty main a910546 in /Users/nihalt/Documents/projects/vartha, inherited changes preserved. Added tools/live-test/review.py, check_review.py, test_review.py and updated server.py, app.js, index.html, style.css, docs/bilingual.md, docs/live-test.md, evidence/phase-01/review.json, gate and trackers. Mac CPU, offline sandbox-exec check_review.py 100 exited 0. Eight review tests passed. node .cache/review-check.cjs and .cache/review-real.cjs exited 0 using isolated Chrome, simulated mic, saved and imported samples, replay, scoring, long phrases, clear, narrow viewport and actual highlighted public Malayalam revision. Private drafts under private/phase-01/lab-checked. Test listener stopped. Opened Vartha Test.command, prior sessions retained. Physical mic, Rust and packaging checks unrun. No uploads or Git/DNS repairs.

Next run git status --short --branch and read RESUME.md. No phase advance. Remaining natural accuracy, repeatability, Metal, Windows, packaged offline and licensing gates unchanged.

## CHG-0043 — 2026-12-27T02:42:12.271217+05:30 — Phase 01 — Codex

Received HND-0033. Owner reports identical second drafts. Preserve existing comparison, test review across adjacent cuts and surface alternate readings for manual verification. Check fresh reference speech, private samples and loopback UI. Dirty main a910546, Phase 01 BLOCKED.

## CHG-0044 — 2026-12-27T02:46:20.126165+05:30 — Phase 01 — Codex

[Full phrases](docs/bilingual.md) checks across adjacent sections after Stop, with alternate and undo controls. Browser showed two highlighted words in the mixed sample. Natural correctness unverified. Development pairs WER 28.1% Strict vs 26.6% Full phrases. One pair regressed. Phase 01 BLOCKED, required 1/10 and optional 0/2.

On dirty main a910546 at /Users/nihalt/Documents/projects/vartha. Prior work preserved. Updated tools/live-test app, server, styles and HTML, added context_review.py, check_context.py, score_context.py and test_context.py. See docs/bilingual.md, docs/live-test.md, evidence/phase-01/context.json. Offline macOS sandbox-exec check_context.py -1 and 110 exited 0. Pair flags reconstructed from the same local lengths with private/phase-01/context-metadata.py before adding them to collector. score_context.py 110 -tagged exited 0. Browser node .cache/context-check.cjs exited 0 on simulated mic, replay, scoring, alternate/undo, longer phrases, three samples, WAV and mobile width. Private drafts in private/phase-01/lab-context. Test listener stopped. Launcher opened, previous sessions retained. Clear triggered a broken pipe trace in testing. Added cancellation handling after launch, verified with a mock and 20 offline unit tests passing. New trace handling takes effect on next launch. Physical microphone and Rust checks not run. No uploads or Git/DNS changes.

Next run git status --short --branch and read RESUME.md. Check natural switch references and unused rows before any selection. Remaining gate includes multilingual accuracy, repeatability, Metal, Windows, packaging and licensing. No Phase 02.

## CHG-0045 — 2026-12-27T03:09:01.922619+05:30 — Phase 01 — Codex

Received HND-0035. Owner requests all project Markdown updated, a session handoff, commit and push. Main and origin/main both start at a910546. Preserve the accumulated Phase 01 implementation and history. Verify the transfer instructions, stage source and sanitized evidence, check privacy and push only this checkpoint. Phase 01 remains BLOCKED.

## CHG-0046 — 2026-12-27T03:11:58.090786+05:30 — Phase 01 — Codex

Committed the offline lab, Rust changes, converter, tests and sanitized evidence as `4a541dd`. Updated all 27 project Markdown files, including transfer prompts, developer checks, gate status and historical navigation. See HND-0037 for results. No recording, private draft, access key, model weight or build output is included.

## CHG-0047 — 2026-12-27T03:26:38.501569+05:30 — Phase 01 — Codex

Received HND-0037 at clean main 6970778. Owner requests a local Mac application and actual Malayalam training while keeping English working. Scope this as a Mac evaluation build and supervised adaptation using public training speech. Keep private recordings out of training and benchmark on disjoint reference audio. No gate advancement, publication or push.

## CHG-0048 — 2026-12-27T03:41:27.575661+05:30 — Phase 01 — Codex

[Native Vartha for Mac](docs/mac-evaluation.md) is installed at `~/Applications/Vartha.app` on the provisioned Mac. Start with Malayalam and Spelling enabled. The optional Tuned Malayalam decoder was trained on 814 public recordings. It did not consistently lower word error. English weights are unchanged. Next compare the same natural take against human references. Phase 01 remains BLOCKED, required 1/10 and optional 0/2.

At /Users/nihalt/Documents/projects/vartha, main 6970778 with local changes in tools/mac, tools/malayalam, docs/mac-evaluation.md, evidence/phase-01, README and trackers. App and trained weights are ignored. Earlier speech lab preserved. See docs/mac-evaluation.md for commands and limits. Training, final evaluations, build, app launch, four spelling tests, codesign and network-denied audio checks exited 0. Initial short evaluation lacked 60 remaining eligible clips, so switched to two disjoint longer groups. Early Swift macro and icon compiler failures resolved. The app window was verified. No physical mic activation or private training. No Git push.

Next run git status --short --branch and read RESUME.md. Preserve the Mac bundle, private caches and originals. Test natural Malayalam and English switches with independent references, then continue the open gate. No Phase 02 approval.

## CHG-0049 — 2026-12-27T03:43:51.468114+05:30 — Phase 01 — Codex

Received HND-0039 on main at 6970778. Owner requests a documentation handoff. Reconcile the installed app, training evidence and local changes with the startup guides. Check links and defaults. Preserve all working files and private data.

## CHG-0050 — 2026-12-27T03:44:19.592856+05:30 — Phase 01 — Codex

Refreshed the README, RESUME, prompts, progress, operating instructions, Mac guide, browser guide, Phase 01 runbook and gate links. Corrected the stale desktop-app status. HND-0041 records local-only files and the next controlled comparison. Documentation changes only this session.

## CHG-0051 — 2026-12-27 03:52 IST — Phase 01
Added spacing_eval.py and respace. Offline run on all 71 remaining eligible public test sentences increased errors from 335 to 343 of 1,140 words (13 changed, 4 improved, 8 worse, 640/9,735 character errors unchanged). Exclude these from fresh testing. Rejected for app use. Malayalam interface in progress.

## CHG-0052 — 2026-12-27 03:54 IST — Phase 01
Added Malayalam controls, separate bundle ID, consensus.py, tests and consensus_eval.py. First 64 fresh public validation clips reduced word edits from 197 to 188. Nine tests and three network-denied public bundle checks passed. Second group pending.

## CHG-0053 — 2026-12-27 03:56 IST — Phase 01
Repeat on all 59 remaining clips reduced edits from 240 to 233. Enabled comparison by default for Malayalam, built and installed Vartha Malayalam alongside Vartha, verified signature, installed offline Malayalam file decode and consent-disabled initial recording button. See docs/mac-evaluation.md. Local changes only.

## CHG-0054 — 2026-12-27 04:04 IST — Phase 01
Added mixed_eval.py. Network-denied original 0 12 on constructed long public pairs produced 204 edits of 566 words, 15 deletions, 28 insertions and 161 substitutions. Owner clarified mixed mode. New decoder under test.

## CHG-0055 — 2026-12-27 04:07 IST — Phase 01
First mixed revision reduced development errors to 132 but deletions rose to 17. Rejected. Shorter sections and revised verification reduced development errors to 116, including 6 deletions. Added timed review with original and alternate drafts, empty section flags, quiet input handling and separate Vartha Mixed bundle. Build and 16 offline tests passed. Restricted test process had Xbyak initialization failure before network-denied retry.

## CHG-0056 — 2026-12-27 04:09 IST — Phase 01
Installed Vartha Mixed separately. Repeat 12 pairs reduced edits 191 to 123 and deletions 34 to 19. Updated evidence, README, Mac guide and transfer. 90% unmet. No Git commit or push.

## CHG-0057 — 2026-12-27 04:17 IST — Phase 01
Preserved original mixed decoder and section ownership. Vartha Mixed 2 defaults suggestions off, stores optional readings separately, supports reversible section selection and protects manual edits. Separate build, Swift ReviewCheck and 18 offline tests passed. Public bundle parity pending.

## CHG-0058 — 2026-12-27 04:18 IST — Phase 01
Installed and launched Vartha Mixed 2 separately. Signature and network-denied parity passed for both settings, all three public control sections identical to the old off output with two review alternatives. UI confirmed mixed, suggestions off, spelling on, tuned off. No existing draft changed.

## CHG-0059 — 2026-12-27 04:23 IST — Phase 01
Reproduced English-only routing of a confirmed mixed passage using the installed worker offline. Added anchored mixed-context guard, older alternate and public checks. First rule changed no cases on 12 new long pairs (123 errors of 564 words for both). Reviewing adjacent duplicate repairs. No private reference score or training.

## CHG-0060 — 2026-12-27 04:25 IST — Phase 01
Installed and opened Mixed 3 separately. Local rerun recovered both scripts in the previously English-only section. Two changed sections retain original readings. Wrote ignored private comparison without copying audio. Public comparisons showed unchanged overall edits. 23 tests passed. Natural accuracy unscored.

## CHG-0061 — 2026-12-27 04:32 IST — Phase 01
Compared all three installed modes locally. Found missed English words and a shifted insertion in mixed mode. Added section-level specialist choices with Swift edit protection. Swift harness passed. Initial routing increased word edits from 155 to 163 over 529 words on public pairs 36–47. Do not promote this general rule.

## CHG-0062 — 2026-12-27 04:34 IST — Phase 01
Narrowed replacement of isolated words after three lone-word regressions. Public pairs 48–59 improved by eight substitutions on one recording, 11 unchanged. Added complete Malayalam-only and English-only readings for mixed section review. Built Mixed 4 separately. 29 Python tests and Swift review harness passed.

## CHG-0063 — 2026-12-27 04:35 IST — Phase 01
Mixed 4 installed separately and launched. Network-denied installed output contained both standalone readings exactly in each section of the current take and kept the previous mixed readings. Wrote private comparison. Final development repeat unchanged. See evidence/phase-01/mac-specialists.json.

## CHG-0064 — 2026-12-27 04:41 IST — Phase 01
Replaced the developer-first README with bilingual user instructions for the local preview. GitHub CLI returned no published releases. Added recovery prototype and six focused tests, all passed using unittest discovery. Public checks pending.

## CHG-0065 — 2026-12-27 04:51 IST — Phase 01
Installed and verified Vartha Mixed 5, updated README and Mac evaluation notes, corrected checkout spelling/model paths, added recovery and public comparison tests. Confirmed quiet-audio recovery with remaining errors. Isolated a split at 35.76 s on the existing AAC. Owner requested transfer before a boundary fix. Updated RESUME, PROMPTS, PROGRESS and HND-0053.

## CHG-0066 — 2026-12-27T05:31:00+05:30 — Phase 01 — Codex
HND-0054, DEC-0034. Added tools/mac/{speakers,seams,test_mixed6}.py, updated worker.py and recover.py, started tools/malayalam/check_mixed6.py 72 12. Reproduced prior boundary privately. Constructed repeated public 144.48 s speaker-only probe ran offline. Initial sandbox could not run sandbox-exec or native inference. Separate network-denied runs succeeded including unittest discover -s tools/mac (50 tests). Local model downloads succeeded on approved retry after DNS error. UI and installed checks pending. Uncommitted on 5999968.

## CHG-0067 — 2026-12-27T05:35:00+05:30 — Phase 01 — Codex
Updated tools/mac/{Vartha.swift,ReviewCheck.swift,build.py}, added tools/malayalam/check_bundle6.py. Separate local Mixed 6 build, optional speaker grouping, editable labels, timestamps, paired undo, padded replay, red panel, menu indicator, meter, WAV save, cancel preserves take. First Swift check failed on substring starting with a combining mark. Changed to full restored-text equality, then passed. Network-denied check_mixed6.py 72 12 exited 0 (178 to 160 edits in 557 words, 3 better, 9 tied), before revised quiet preprocessing. Cargo fmt, locked offline release Clippy and tests (8), tooling tests (11), Node syntax, build and strict verification passed. Offscreen synthetic views checked, no microphone. Replayed packaged 42.453 s control offline, 1 join, 0 leading marks, both single modes identical. Public bundle stress tests running. No phase change.

## CHG-0068 — 2026-12-27T05:41:00+05:30 — Phase 01 — Codex
Adjusted consent wording and invalidation, hide/minimize handling, pipe cancellation and partial-export controls. Added speaker evaluation notes and README. Offline 144.48 s repeated public pair worker test produced 13 sections and three groups. A second full mixed comparison using robust gain regressed on pair 76 (161 total errors). Restricted peak recovery to extreme outliers or DC offset. The check of all 36 section inputs matched original preprocessing after this correction. Reran changed pair 76, identical to Mixed 5. Now 51 Mac tests, 20 lab tests, Swift harness, build, install and codesign strict passed. No physical mic. No release.

## CHG-0069 — 2026-12-27T05:43:00+05:30 — Phase 01 — Codex
Source checkpoint 9617859. Installed final Mixed 6, verified signature, launch and PID. Offline native --check-speakers returned both scripts, three sections, two groups. Final check_bundle6.py --public reproduced 15/31 quiet impulse errors and 49/189 repeated read speech errors in 13 sections with three estimated groups. Updated docs/mac-evaluation.md, evidence/phase-01/{gate.md,mac-mixed6.json}, README, trackers and transfer prompts. Checks passed including local links and git diff --check. No automatic publication, push or phase advance.

## CHG-0070 — 2026-12-27T05:49:00+05:30 — Phase 01 — Codex
DEC-0036. Added MIT LICENSE, Mixed 7 Mac view, known speaker count, corrected replay controls and transcript layout, additional worker and Swift checks. Typecheck, Swift review and full build passed. Two-voice test in English produced 1/2/1 with count 2, 1/1/1 with Auto. Auto remains fallible. App installation and documentation demonstration pending. No recording or publication.

## CHG-0071 — 2026-12-27T05:58:00+05:30 — Phase 01 — Codex
Source checkpoint 844f024. Corrected broad pause splitting (DEC-0037). Installed and launched Mixed 7. Direct replacement copy failed mid-copy. Staged a complete copy and verified it before and after moving it in place. Final offline public check, synthetic export, 54 Mac tests, 20 lab tests, 11 tooling tests, 8 Rust tests, Clippy, fmt, JS syntax, Swift review and local Markdown checks passed. Reworked README, added software media, licence, pinned Python package list, build guide, user guide, checklist and sanitized evidence. Video decoded all 560 frames without audio. No form changes, upload, push or real group evidence.

## CHG-0072 — 2026-12-27 06:16 IST — Phase 01
Added the owner-cleared original screen recording to media and linked it in README. Fixed the ignored-file cause with an exact .gitignore exception. Local checks verified a 70.41 s QuickTime file with one video track, zero audio tracks, valid documentation links and preserved ignores for other media. No application changes or gate changes.

## CHG-0073 — 2026-12-27T06:21:00+05:30 — Phase 01 — Codex
Owner requested local Mac installation media only. Created ignored dist/Vartha-Mixed-7-macOS-arm64.dmg and .sha256 alongside it. Used the verified local Mixed 7 app, Applications shortcut, install notes and original-code licence. hdiutil create/verify, shasum -a 256 -c, read-only mount, fresh ditto copy, eject, codesign --verify --strict and network-denied --check-speakers on the public bilingual control exited 0. macOS warned of hdiutil deprecations. No public download, live install test on another Mac, notarisation, upload or gate advancement.

## CHG-0074 — 2026-12-27 06:37 IST — Phase 01 — Codex
Implemented DEC-0039. Added a clean Mac preview target, bilingual setup screen, pinned downloads, verified staging, interruption recovery, setup tests and DMG packaging. Separated the recognizer from the lab HTTP server. A fresh first-run script downloaded the public components on this Mac. A Swift harness stopped, retried and completed setup with a partial model in a separate directory. The initial Swift State macro failed with this command-line toolchain. The observable object version compiled. Offline initial app check produced three sections in both scripts and two speaker groups. Checks passed for Mac (58), lab (20), tooling (11), Rust (8), Swift review, fmt, Clippy and JS syntax. Package copy verification and GitHub publication pending.

## CHG-0075 — 2026-12-27 06:38 IST — Phase 01 — Codex
Preview source d9beb29. Verified the 1,261,223-byte DMG, SHA-256 71092730c6bdca7988284725828ccc0709a5f6aa9f8063510b2f186e86a8209d. Inspected the app contents for weights, training data and machine-specific paths. Mounted read-only, copied the app, ejected and verified its ad-hoc signature. Network-denied checks passed for both languages together with speakers, English and Malayalam. Updated the README, build, user and review guides and included the rendered setup screen. Local links passed. No notarisation or independent device test.

## CHG-0076 — 2026-12-27 06:39 IST — Phase 01 — Codex
Published the owner-requested [Apple Silicon prerelease](https://github.com/MrNihalT/vartha/releases/tag/v0.1.0-preview.1) at 95f1dc4. GitHub listed exactly two uploaded assets. Anonymous requests returned HTTP 200 for the 1,261,223-byte DMG and its 89-byte SHA-256 file. Both matched local bytes, the checksum passed, the remote tag matched the commit and the public README included the direct link. No local models, recordings, private DMG or tuned data uploaded. No submission, signing purchase or gate change.
