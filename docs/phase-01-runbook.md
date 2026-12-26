# Phase 01 runbook

Start with [RESUME.md](../RESUME.md) and the [current gate](../evidence/phase-01/gate.md). The active experiment uses the [native Mac app and Malayalam evaluation](mac-evaluation.md). The [browser lab](live-test.md) remains available separately. Verify the working tree first, then use the [offline checks](development.md) and [Mac comparison steps](../RESUME.md#next-experiment). Keep recordings, typed references and local launch URLs private.

## Historical setup record

The following sections retain the original blocked setup and measurement procedures. The Git recovery and initial installation steps have been superseded. Do not apply the frozen Phase 00 patch or rerun earlier recording tasks. Development downloads are authorized. Runtime stays offline.

## Frozen Phase 00 checkpoint

Git staging failed because `.git/index.lock` is forbidden. All 16 approved dirty paths are preserved in [a manifest](../evidence/phase-01/phase00-snapshot.json), [complete patch](../evidence/phase-01/phase00-working-tree.patch) and ignored `.cache/checkpoints/phase00-approved.tar.gz`; archive hashes match. These backups are not a commit.

After Git writes are permitted, create the requested logical checkpoint without overwriting Phase 01 working files. **Prepared, unexecuted recipe:** HEAD must still be `7dd01ff812c149c1240a9241ba61ae921c7f4365` and the index empty; otherwise inspect/reconcile instead of resetting.

```sh
cd /Users/nihalt/Documents/projects/vartha
git rev-parse HEAD
git diff --cached --exit-code
git apply --cached --check evidence/phase-01/phase00-working-tree.patch
git apply --cached evidence/phase-01/phase00-working-tree.patch
git diff --cached --stat
git diff --cached --check
git commit -m "Complete Phase 00 bootstrap and LAN-sharing specification"
git status --short --branch
```

Review staged content before committing and record the actual result. No push or alternate Git metadata directory. User said they will enable permissions/network; that intent is not proof the changes have taken effect.

## CMake and native dependencies

Shell DNS for registry/model hosts is blocked; no Cargo cache existed. No elevated installation was attempted. Homebrew exists and CMake does not. From a permitted terminal, one developer setup route is:

```sh
brew install cmake
cmake --version
rustc -Vv
export CARGO_HOME="$PWD/.cache/cargo"
export LIBCLANG_PATH="/Library/Developer/CommandLineTools/usr/lib"
cargo generate-lockfile
cargo fetch --locked
cargo tree --locked -e features
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked
cargo build --release --locked -p vartha-asr-cli --target-dir target/cpu
```

Commands are not successful build evidence yet. If an installer actually requires administrator permission, stop for owner approval rather than applying sudo. [Official CMake distributions](https://cmake.org/download/) are another route; check their published checksums. Record actual installed version/source. Apple CLT/Clang/libclang are present; full Xcode is not required merely to remove xcodebuild's CLT error.

Review generated Cargo.lock, package checksums/licenses, resolved whisper-rs-sys and vendored whisper.cpp version/source hashes. Do not invent a lock, suppress native errors or assume linking flags. The declared Rust minimum is 1.88 from upstream native utilities; only host 1.99.1 was observed. Keep the reviewed lock and actual compiler/native build logs in the next checkpoint. Python helpers are developer-only; no Python/FFmpeg/Ollama runtime requirement.

## Exact models and authorized fixtures

```sh
python3 scripts/provision_models.py --model small --download
python3 scripts/provision_models.py --model large-v3-turbo-q5_0 --download
```

The [manifest](../models/manifest.json) pins URLs and expected metadata. Both exact local files must pass full byte-count/SHA-256 checks; an upstream pointer is not local verification. Files are staged atomically and kept ignored. Small is multilingual, not small.en; Turbo is specifically Q5_0. No-download checks omit `--download`. Existing corrupt files fail rather than being silently overwritten. Small provisioning was attempted and failed DNS; neither file exists locally. Complete notice/transitive source review after fetching.

The owner confirmed English/Malayalam/natural-mixed coverage but said recordings will be added later. Wait for exact paths, consent/license basis and human reference text where available. Do not ask again until needed or create synthetic replacement speech. Keep recordings/references/private consent details out of Git. Prepare separate normalized **16 kHz mono PCM16 WAV** copies; preserve originals and document any conversion. The PoC accepts nonempty clips up to 10 minutes; it has no resampler.

Copy [the pending template](../tests/fixtures.manifest.example.json) to ignored `private/fixtures.json`, replace paths/status with actual owner-confirmed information, and retain anonymous fixture IDs. A natural mixed sample cannot be replaced by a synthesized combination. Missing references mean unmeasured WER/CER. A Malayalam speaker must review readability; final challenge evidence still requires a separate real discussion.

## Real CPU/Metal and offline measurements

```sh
python3 scripts/benchmark_asr.py --fixtures private/fixtures.json --binary target/cpu/release/vartha-asr --backend cpu
cargo build --release --locked -p vartha-asr-cli --features metal --target-dir target/metal
python3 scripts/benchmark_asr.py --fixtures private/fixtures.json --binary target/metal/release/vartha-asr --backend metal
```

Harness defaults: both models, identical fixtures, automatic language, original-script output/no translation, greedy best_of=1, temperature=0/no fallback, no prompt/context carry, 4 threads, one labeled warm-up plus three measured fresh-process trials. Outputs/logs/hashes and measurements stay under ignored `private/phase-01/`. Review/redact before publishing aggregates. A generated/reviewed Cargo.lock is required first.

Record load/decode/wall times and RTF (processing seconds/audio seconds), binary/lock/model/audio/reference hashes, actual host/versions/settings, sample counts and human review. macOS `time -l` supplies process high-water RSS only if available; it is not total GPU/unified memory. WER is word edits/reference words; CER uses code points excluding spaces, not Malayalam grapheme clusters. Freeze NFC/casefold/punctuation/combining-mark/joiner policy before comparing. Scores without references remain null.

Default macOS measurements request OS-denied networking through sandbox-exec. That wrapper has not yet been validated for inference here; failure cannot pass offline acceptance. Add a genuinely disconnected test after provisioning, documenting the network state. `--offline-mode not-verified` explicitly cannot pass that gate. Do not change system connectivity covertly.

The native Metal-device probe compiled but returned no device exposed to this process (exit 2). This does not establish physical M5 capability. Test an appropriately permitted Mac process, inspect native device execution logs, and retain `acceleration_verified=false` until evidence confirms it. Requested GPU flags are not proof against CPU fallback. The library is synchronous; future Tauri callers need a bounded background worker.

## Windows and completion

The owner confirmed no Windows access is arranged. [check-windows.ps1](../scripts/check-windows.ps1) is prepared for a native Windows x64 MSVC developer shell with CMake/LLVM/Clang and reviewed Cargo.lock:

```powershell
powershell -File scripts/check-windows.ps1
```

The script has not run or been syntax-checked on Windows. It records prerequisites/build/test exits and --help launch, not actual speech/installer verification. The Mac cross-target Cargo check failed at registry resolution before compiling anything. Obtain real Windows build evidence or keep cross-platform status explicitly BLOCKED as CODEX permits. No remote push/paid CI is authorized by this recipe.

Finish unresolved [gate rows](../evidence/phase-01/gate.md) with actual inference evidence, recommend only a measured baseline, update tracking files/checkpoint and stop for approval before 02.
