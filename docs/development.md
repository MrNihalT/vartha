# Developer setup — bootstrap only

The project root is `/Users/nihalt/Documents/projects/vartha`. The nine original starter documents were moved here intact before tracking updates; [their original hashes](../evidence/phase-00/starter-sha256.json) preserve provenance. There is currently no Cargo.toml, package.json, lockfile or runnable application. Do not run a scaffolder or download models before Phase 01 approval.

Read the root agent and tracking documents before edits. Keep the active phase and append-only change, decision and handoff records synchronized. See [the actual inventory](environment.md), [platform plan](platform-plan.md) and [gate report](../evidence/phase-00/gate.md).

## Resolve the Git blocker

`git init -b main` failed with exit 1 because the managed agent workspace forbids writing `.git`. No alternate Git metadata directory was created and no commit or remote exists. Run the following in a normal local terminal with permission to initialize this project, or grant the workspace Git-metadata write access:

```sh
cd /Users/nihalt/Documents/projects/vartha
git init -b main
git rev-parse --show-toplevel
git status --short --branch
git remote -v
```

The reported top-level must be this project, branch must be main, and no unexpected remote should exist. Inspect all files and ignore behavior before a checkpoint commit. Record actual output and commit/status in the trackers; no automatic push or public release is authorized. These commands are the outstanding Phase 00 step, not permission to start Phase 01. Git creation in this session was attempted once and failed; do not repeatedly retry under unchanged permissions.

## Repeat the inventory

```sh
python3 scripts/inventory_environment.py > /private/tmp/vartha-environment-review.json
```

Inspect every probe's status; the script intentionally exits 0 even if tools are missing or individual probes fail. Keep original evidence immutable and choose a new dated evidence filename for a durable rerun. It invokes only local commands and compiles temporary compiler probes. On Windows use `py -3` or an available Python executable and a writable temporary output path. Python is only a developer convenience.

## Prerequisites before later implementation

The [official Tauri prerequisites](https://v2.tauri.app/start/prerequisites/) were checked on 2026-12-26: desktop macOS development can use Command Line Tools instead of full Xcode; Windows needs C++ Build Tools, WebView2 and the MSVC Rust toolchain. JavaScript frontends need Node. Existing CLT, Rust and Node are inventoried; this is not proof of an app build.

On a fresh Mac, the official CLT setup command is `xcode-select --install`; do not rerun on this host without an identified need. CMake is missing here. Before the native ASR build, verify the chosen engine's exact prerequisites and obtain a maintained CMake distribution from [CMake's official download page](https://cmake.org/download/) if required. This link is a setup reference; no CMake version or installer was evaluated in Phase 00. No installation commands were executed.

In Phase 01, verify releases, licenses, redistribution and native build requirements for whisper-rs/whisper.cpp and the initial multilingual Whisper Small / Whisper Large V3 Turbo Q5 candidates. Pin actual engine commit/release, quantization, model hash and decode settings before comparing. Acquire only authorized fixtures; record consent/licensing and keep private data out of Git. No performance or accuracy result exists yet.

Use npm with package-lock.json when the frontend is introduced; use npm ci for reproducible installs after that lockfile exists. Use a Rust workspace with Cargo.lock, and explicit toolchain/target settings when Rust dependencies are introduced. There are no dependencies to install or lock yet. Full fmt/clippy/test/frontend/Tauri commands are unrun because their project manifests do not exist. No developer dependency should be needed by end users.
