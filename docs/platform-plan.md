# Platform build and runtime plan

> The [Phase 01 transfer checks](development.md) cover macOS arm64 CPU only. The [active gate](../evidence/phase-01/gate.md) still requires Windows runtime and Metal evidence.

Decision DEC-0003; recorded 2026-12-26. Current access is one local macOS arm64 host. Windows device/VM/tester access, hosted runner, CI permissions and budget are unconfirmed. An existing GitHub origin was observed during Phase 00 revalidation; visibility and hosted CI availability were not queried. This is a plan, not a configured workflow or compatibility claim.

| Target | Planned build route | Required runtime evidence | Current state |
| --- | --- | --- | --- |
| macOS arm64 | Local aarch64-apple-darwin, Apple CLT; pinned Tauri/ASR dependencies when introduced | Installed app/DMG launch as normal user, mic/consent, model import, offline flow and export | Compiler probes passed; application unbuilt |
| Windows x64 | Native Windows x64 CI runner or owner-provided Windows device, x86_64-pc-windows-msvc | Real Windows device/VM with microphone and normal-user install; installed app's recording, inference, persistence, export and offline checks | No runner/device assigned; all Windows checks unrun |
| macOS Intel / Windows ARM64 | Additional architecture only after explicit feasibility and packaging evidence | Actual matching hardware/runtime checks | Outside verified target scope |

Phase 01 must obtain a Windows ASR build smoke result or explicitly mark the cross-platform claim blocked, as CODEX.md requires. Phase 02 must obtain the Windows desktop build evidence. A CI artifact alone never passes the installed runtime gates in Phases 05–07. If no Windows machine is arranged, preserve the blocked platform status and seek an owner scope decision; do not silently remove Windows.

Before enabling CI, choose and record the available Windows runner's exact OS/image and tool versions, pin actions to reviewed commits, and use minimal read permissions. Preserve the existing owner-created origin; change/add remotes only with owner authorization; do not run paid CI or publish artifacts automatically. Build commands will be finalized with actual manifests. Required checks will include locked native builds, cargo fmt/clippy/test and frontend checks where present, plus later installer artifacts and checksums. Logs must identify runner image, commit, engine/model settings and command exits.

Windows preparation: verify Desktop development with C++, Windows SDK, MSVC Rust target, CMake/native ASR prerequisites, Node/npm and WebView2 on the actual runner. These checks have not been executed on Windows. NSIS is the initial installer route to investigate; no installer dependency/version is selected yet.

The [Tauri Windows installer documentation](https://v2.tauri.app/distribute/windows-installer/) supports NSIS executables and WiX MSI; MSI generation requires Windows. Its default WebView2 bootstrap path may need network. Evaluate the documented offlineInstaller mode for disconnected installation, then test it; embedding a bootstrapper alone does not demonstrate offline installation. Models also need verified local import or provisioning. Until tested, claim only the intended offline-after-provisioning workflow.

The [macOS bundle documentation](https://v2.tauri.app/distribute/macos-application-bundle/) describes app bundling and native configuration. In Phases 02–05 configure and test microphone purpose strings/permissions and packaged resource discovery. Signing/notarization and Windows signing are unresolved; never bypass OS security or describe unsigned builds as signed. Purchase, distribution and public release require owner authorization.

For later required Phase 07A, test embedded-server packaging and OS firewall/interface behavior on both installed host targets, with a separate browser device on the same LAN and WAN unavailable. Participant phone browsers require no Vartha install and do not expand native mobile build scope. See [the sharing specification](lan-sharing.md); all sharing runtime/security checks are unrun.

Phase01 update: owner confirms no Windows build access arranged. Native script [check-windows.ps1](../scripts/check-windows.ps1) is prepared and unrun. Mac cross-target Cargo attempt failed at missing registry dependencies before compilation; no Windows build or runtime pass. [Phase01 evidence](phase-01-feasibility.md) keeps the cross-platform claim blocked.
