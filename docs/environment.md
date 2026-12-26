# Phase 00 environment inventory

> This inventory records Phase 00. For the later Mac environment and actual offline test commands, see [developer setup](development.md).

Re-measured 2026-12-26T22:30:29+05:30 by `python3 scripts/inventory_environment.py` (exit 0). Current per-probe results: [environment-recheck-20261226.json](../evidence/phase-00/environment-recheck-20261226.json). The [first inventory](../evidence/phase-00/environment.json) is preserved as historical evidence. Values below are reported by this host, not minimum supported product specifications.

| Item | Observed result |
| --- | --- |
| OS | macOS 27.3.1, build 26C91 (`sw_vers`) |
| Architecture | arm64; Rust target aarch64-apple-darwin |
| CPU | Apple M5, 10 logical CPUs reported by Node os API |
| RAM | 17,179,869,184 bytes (16 GiB), Node os.totalmem() |
| Free disk | 798,720,000,000 bytes (~743.87 GiB), Python disk_usage at inventory time |
| Git | 2.54.0 (Apple Git-157); initialized by owner at correct root on main, HEAD 7dd01ff812c149c1240a9241ba61ae921c7f4365; existing origin observed |
| Rust / Cargo | rustc 1.99.1 (58cf8f9c3); cargo 1.99.1 (5f94df478) |
| Active toolchain | stable-aarch64-apple-darwin (default); only aarch64-apple-darwin installed |
| Rust checks available | rustfmt 1.10.0-stable; clippy 0.1.99 |
| Node / npm | v24.22.1 / 11.19.1; npm selected for future frontend |
| Native compiler | Apple clang 21.0.0 (clang-2100.5.3.3), arm64 target |
| Apple development tools | /Library/Developer/CommandLineTools; macOS SDK 27.3 |
| Make | GNU Make 3.81 |
| CMake / Ninja | Neither found on PATH |
| Full Xcode | xcodebuild -version fails (exit 1): selected developer directory is CLT |
| Tauri CLI | cargo-tauri not found on PATH; no project-local CLI exists |
| Windows tools | cl, msbuild, makensis, wix not found on this Mac's PATH; no Windows target installed |
| Developer reporting | Python 3.15.1; not a runtime requirement |

Direct `sysctl` memory/CPU probes failed (exit 1, operation not permitted). Node's os API succeeded; hardware fields use that source. `df` reports available blocks whereas Python disk_usage uses filesystem statistics; retain both raw values rather than assuming their totals reconcile with Finder or APFS purgeable space. Memory availability for inference was not measured.

Rust and Clang each compiled, linked and ran a minimal console probe (four exit-0 commands, temporary sources/binaries removed). These are toolchain smoke checks only. No Tauri/WebKit application, Rust workspace, frontend, ASR engine, model, microphone recording or Windows binary was built or tested.

No dependencies, developer tools, weights or runtimes were installed. Observed versions are inventory, not project pins: select compatible maintained releases and commit toolchain configuration and lockfiles when introducing dependencies in the appropriate phase. Missing means absent from PATH, not a whole-disk installation audit.

Revalidation resolved the historical missing-repository blocker. The entry tree was clean; inventory was generated after receipt/tracker updates, so its Git status correctly contains those edits. No Git write permission, remote visibility, CI availability or application compatibility is inferred from successful read probes. All four compiler probes were run again and passed; known missing tools and denied probes are unchanged.
