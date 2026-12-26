# Developer setup · Phase 01

Start at [RESUME.md](../RESUME.md). The checked-in Cargo.lock pins Rust dependencies. Provisioning instructions for the [local lab](live-test.md) and [Rust window decoder](phase-01-manglish.md) are separate. A clone excludes the Python environment, Cargo cache, built CLI, model weights and all participant material. Do not copy private fixtures into tracked directories.

## Offline regression checks on the provisioned Mac

Run from the repository root. The default Cargo home lacked hound in the transfer session. Use the local cache and target below. The sandbox profile denies network access to the lab tests.

```sh
export CARGO_HOME="$PWD/.cache/cargo"
export CARGO_TARGET_DIR="$PWD/target/manglish"
export LIBCLANG_PATH=/Library/Developer/CommandLineTools/usr/lib
export CARGO_BUILD_JOBS=4
cargo test --release --workspace --locked --offline
cargo fmt --all -- --check
python3 -m unittest discover -s tests
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python -m unittest discover -s tools/live-test
node --check tools/live-test/app.js
node --check tools/live-test/capture.js
```

Transfer checks on macOS arm64 passed with 8 Rust tests, 11 tooling tests and 20 speech lab tests. Syntax and formatting checks passed. These do not test the physical microphone, Windows or packaged installation.

## Verify the checkout

```sh
cd /Users/nihalt/Documents/projects/vartha
git rev-parse --show-toplevel
git status --short --branch
git log -1 --format='%H %s'
git remote -v
git diff --check
```

The repository already exists. Confirm local changes and preserve them. Do not reinitialize or apply old Phase 00 patches. The remote is `origin` and the working branch is `main`.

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
