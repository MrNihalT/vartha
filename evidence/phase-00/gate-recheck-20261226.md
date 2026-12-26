# Phase 00 acceptance gate — verified recheck

Date: 2026-12-26 IST. Agent: Codex. **State: PASSED**. Required phases: **1/10** (00 only); optional: 0/2. New required Phase 07A adds LAN sharing after the core. **Wait for owner approval before Phase 01.**

| Acceptance item | Observed evidence and disposition |
| --- | --- |
| Isolated initialized repository | Correct root `/Users/nihalt/Documents/projects/vartha`, metadata at this root's `.git`, branch main, HEAD `7dd01ff812c149c1240a9241ba61ae921c7f4365` (Initial commit). Entry tree clean. Existing origin `https://github.com/MrNihalT/vartha.git` observed; local HEAD/origin-main refs agree (0/0). No fetch/push, remote visibility query or metadata writes by this agent. |
| Hardware and disk | Fresh inventory reports macOS 27.3.1 arm64, Apple M5/10 logical CPUs, 16 GiB RAM and 798,720,000,000 free bytes. Denied sysctl probes are retained; successful Node os API supplies CPU/RAM. |
| Rust, JS and native prerequisites | Rust/Cargo 1.99.1, Node 24.22.1/npm 11.19.1, Apple clang 21, CLT SDK 27.3; rustfmt/clippy available. Rust compile/run and native Clang compile/run all passed again. |
| Missing tools honestly recorded | CMake, Ninja and Tauri CLI not on PATH. xcodebuild fails with CLT selected; desktop CLT is allowed by official Tauri guidance. Missing-tool inventory is accepted at 00, not proof of a later native ASR/Tauri build. No installations performed. |
| Windows plan | Native x64 MSVC runner/device route, separate normal-user installed-runtime tests and firewall/LAN tests documented. No Windows access assigned, CI provisioned or compatibility result claimed. This is a plan as required at 00. |
| Initial docs/setup and privacy | Root instructions preserved, current setup/README/requirements/platform/evidence plans updated, relative links checked, all 31 ignore expectations pass in the actual repository. All four unchanged agent-entry documents match original hashes; all nine starter documents remain. |
| Challenge and submission rules | Official challenge, guide, submission entry and Tauri prerequisites revisited. Deadline remains 2027-01-20 at 23:59 IST. Authenticated form fields and software-only documentation interpretations remain logged risks, not fabricated verification. |

## Executed checks

- Fresh `python3 scripts/inventory_environment.py`, invoked by captured subprocess: exit 0; [raw inventory](environment-recheck-20261226.json). Individual probes retain their own exits. Four compiler build/run commands exit 0. No Tauri or ASR build.
- Inline Python acceptance validator: exit 0, **8/8 checks passed**; [full report with exact Git/ignore commands and exits](validation-recheck-20261226.json). It covers Markdown links, unchanged entry hashes, starter preservation, fresh compiler results, missing-tool honesty, phase scope, actual-repository ignore rules and repository isolation/status/remotes/whitespace. Ignore matches return 0; allowed files return 1 as expected. All 31 expectations pass; no tracked file unexpectedly matches private/build ignore rules. This is not a full content/secret audit.
- `git diff --check`: exit 0 during revalidation. Existing phase evidence remains unchanged; original missing-repository failures were not rewritten or deleted.

Bootstrap pass means its stated inventory, setup, repository and planning gate passed. It does not mean the product, dependency graph, Windows runtime or sharing architecture has been built or validated. New documentation/evidence is uncommitted on the verified initial HEAD.

## Future sharing requirement, specification only

[Host-controlled LAN sharing](../../docs/lan-sharing.md) is required Phase 07A after all 00–07 gates pass, before release 10. It specifies explicit approval of transcript snapshots, an embedded Rust/Axum candidate, browser-only participants, local URL/access code/QR, expiry, read-only viewing/downloads, rate limits and host revocation including previously authorized browsers. Raw recordings, private drafts and remote administration remain inaccessible. LAN mode needs no external backend/internet; online sharing is future scope. All SH-01–SH-11 tests are **NOT RUN**. No listener/dependency/QR implementation was added.

## Remaining work and stop condition

Phase 01 is NOT_STARTED and requires owner approval. Once authorized, follow CODEX.md Phase 01: inspect actual Git, resolve only needed native prerequisites, obtain authorized identical English/Malayalam/code-switch fixtures, evaluate multilingual Whisper Small and Whisper Large V3 Turbo Q5 locally with model/engine versions, licenses and hashes, measured timing/memory and a Windows build smoke result or explicit platform block. Do not implement LAN sharing in that phase.

Unrun: Rust workspace fmt/clippy/test, frontend checks, Tauri/ASR/model verification, recording/consent, installers, Windows compilation/runtime, setup/user tests and all sharing tests. The relevant app manifests, implementation, models or Windows access do not exist. These are later gates, not waived tests.

---

Transfer note · This dated report is preserved for provenance. Phase 00 passed and does not need to be repeated. Continue at the [Phase 01 gate](../phase-01/gate.md).
