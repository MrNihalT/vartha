> Historical first-session report. Superseded by the [verified Phase 00 recheck: PASSED](gate-recheck-20261226.md). The original failures below are preserved.

# Phase 00 acceptance gate

Date: 2026-12-26 IST. Agent: Codex. **State: BLOCKED**. Required phases passed: 0/9; optional: 0/2. No Phase 01 authorization or work.

| Gate item from CODEX.md | Finding | Evidence |
| --- | --- | --- |
| Dedicated project root | Root normalized; original documents preserved. Git isolation still unverified without repository | [Starter hashes](starter-sha256.json), DEC-0002 |
| Initialized isolated repository | **BLOCKED**: git init -b main exit 1, Operation not permitted; no branch, HEAD, commit or remote | [Initialization failure](repository-init.txt); [Git probes](environment.json) exit 128 |
| Actual OS/architecture/RAM/free disk | Recorded; denied sysctl probes retained, hardware obtained via successful Node os API | [Raw inventory](environment.json), [environment report](../../docs/environment.md) |
| Rust/Cargo, Node/package manager, native tools/prerequisites | Versions and missing tools recorded; compiler/linker/run smokes passed; no app compatibility claim | Raw inventory; [developer setup](../../docs/development.md) |
| Windows runner/device path | Native Windows x64 MSVC build route and separate installed-runtime test defined; access unassigned | [Platform plan](../../docs/platform-plan.md) |
| Initial docs/setup commands/evidence handling | Root agent documents, README, ignore/attribute rules, reproducible inventory and safe next steps present | [README](../../README.md), [evidence policy](../README.md) |
| Official challenge/rules | Matching challenge and explicit 2027 deadline verified; authenticated submission fields and software-only details tracked as risks | [Requirements map](../../docs/requirements.md) |

## Checks

`python3 scripts/inventory_environment.py > evidence/phase-00/environment.json`: exit 0. Individual probes retain their own exits/status; an inventory-script success does not mean a passing gate. Rust compile/run and Clang compile/run: four exit-0 checks. CMake absent from PATH; xcodebuild fails with CLT selected; direct sysctl probes denied; repository commands fail. These limitations were not hidden or converted into passes.

Independent bootstrap validation: **7/8 checks passed; repository isolation failed**. See [final validation](validation-final.json). The [original scan](validation.json) additionally flagged a link to its own not-yet-written report; a fresh full Markdown scan passed after the artifact existed. Original results are preserved. Validation checks Markdown references, preserved entry documents, inventory/probe integrity, phase scope and private-file ignore behavior. Ignore behavior is exercised against a disposable scratch fixture with a copy of .gitignore; that fixture is not the Vartha repository and does not resolve the root Git blocker.

Unrun: cargo workspace fmt/clippy/test, frontend typecheck/lint/tests, Tauri/ASR builds, model verification/evaluation, microphone/consent flow, installers, Windows compilation/runtime, measured setup or conversation tests. Corresponding manifests, dependencies, models, application or Windows access do not yet exist. Compiler probes do not satisfy these gates.

## Resume

Have the owner initialize this project in a normal local terminal or enable permitted workspace Git-metadata writes, then run the exact root/branch/status/remote checks in [development.md](../../docs/development.md). Inspect staged files and ignore rules before committing; log the actual result. Do not rerun completed inventory or reorganize the root without a reason. Only mark Phase 00 PASSED once repository isolation is verified. Report that gate for owner approval and wait before Phase 01.

---

Transfer note · This dated report is preserved for provenance. The [recheck](gate-recheck-20261226.md) resolves this initial gate. Continue at the [Phase 01 gate](../phase-01/gate.md).
