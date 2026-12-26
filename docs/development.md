> See the [current comparison](phase-01-pair.md) and [resume guide](../RESUME.md). Earlier checkpoints below are historical. No Git/DNS repairs or downloads.

# Developer setup — current Phase 01 checkpoint

The project root is `/Users/nihalt/Documents/projects/vartha`. The nine original starter documents were moved here intact before tracking updates; [their original hashes](../evidence/phase-00/starter-sha256.json) preserve provenance. Phase01 is now owner-authorized: Cargo workspace/library/CLI sources exist, but no generated Cargo.lock, verified native executable, model weights or frontend. Read [the feasibility report](phase-01-feasibility.md) and [resume commands](phase-01-runbook.md). Phase02 is not authorized.

Read the root agent and tracking documents before edits. Keep the active phase and append-only change, decision and handoff records synchronized. See [the actual inventory](environment.md), [platform plan](platform-plan.md) and [passed gate report](../evidence/phase-00/gate-recheck-20261226.md).

## Verify the initialized repository

The owner resolved the initial Git blocker in a normal terminal. Revalidation found this exact root on main, HEAD `7dd01ff812c149c1240a9241ba61ae921c7f4365` (Initial commit), with existing origin `https://github.com/MrNihalT/vartha.git`. Entry status was clean. The agent did not initialize again, create the remote, fetch, push or inspect GitHub visibility. The previous initialization failure remains historical evidence.

```sh
cd /Users/nihalt/Documents/projects/vartha
git rev-parse --show-toplevel
git status --short --branch
git log -1 --format='%H %s'
git remote -v
git diff --check
```

Verify this project root, inspect all changed/untracked files and staged content, and preserve owner work. The current Phase00/01 source/documentation/evidence updates are uncommitted; Git staging still fails on index.lock. The runbook has a frozen-Phase00 patch recipe for a logical commit once permitted. Local tracking refs are not proof of current remote state without a fetch. Do not reinitialize, configure CI, fetch/push, publish or begin another phase just to validate bootstrap. Git metadata may still be read-only to the agent; reading the existing repository suffices for Phase 00.

## Repeat the inventory

```sh
python3 scripts/inventory_environment.py > /private/tmp/vartha-environment-review.json
```

Inspect every probe's status; the script intentionally exits 0 even if tools are missing or individual probes fail. Keep original evidence immutable and choose a new dated evidence filename for a durable rerun. It invokes only local commands and compiles temporary compiler probes. On Windows use `py -3` or an available Python executable and a writable temporary output path. Python is only a developer convenience.

## Prerequisites before later implementation

The [official Tauri prerequisites](https://v2.tauri.app/start/prerequisites/) were checked on 2026-12-26: desktop macOS development can use Command Line Tools instead of full Xcode; Windows needs C++ Build Tools, WebView2 and the MSVC Rust toolchain. JavaScript frontends need Node. Existing CLT, Rust and Node are inventoried; this is not proof of an app build.

On a fresh Mac, the official CLT setup command is `xcode-select --install`; do not rerun on this host without an identified need. CMake is missing here. Before the native ASR build, verify the chosen engine's exact prerequisites and obtain a maintained CMake distribution from [CMake's official download page](https://cmake.org/download/) if required. This link is a setup reference; no CMake version or installer was evaluated in Phase 00. No installation commands were executed.

In Phase 01, verify releases, licenses, redistribution and native build requirements for whisper-rs/whisper.cpp and the initial multilingual Whisper Small / Whisper Large V3 Turbo Q5 candidates. Pin actual engine commit/release, quantization, model hash and decode settings before comparing. Acquire only authorized fixtures; record consent/licensing and keep private data out of Git. No performance or accuracy result exists yet.

Use npm with package-lock.json when the frontend is introduced; use npm ci for reproducible installs after that lockfile exists. Use a Rust workspace with Cargo.lock, and explicit toolchain/target settings when Rust dependencies are introduced. Rust direct dependencies are declared, but native registry resolution/build/Clippy/workspace tests are blocked before compilation. Formatting/metadata and isolated engineering tests passed. There is no frontend/Tauri manifest, so those checks remain unrun. No developer dependency should be needed by end users.

## Later LAN sharing

Required Phase 07A follows passed core Phases 00–07. See [the design and SH-01–SH-11 tests](lan-sharing.md). Do not add Axum, a QR crate, a listener or browser routes in Phase 00/01. Offline recording/transcription must remain independent of sharing.
