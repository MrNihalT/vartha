# Run in a normal Windows x64 developer PowerShell after reviewing Cargo.lock.
# This builds the native CPU adapter; it does not validate speech inference or an installer.
param([string]$EvidenceRoot = "evidence/phase-01")
$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest
$ProjectRoot = Split-Path $PSScriptRoot -Parent
Set-Location $ProjectRoot
$Stamp = Get-Date -Format "yyyyMMddTHHmmss"
$Output = Join-Path $ProjectRoot "$EvidenceRoot/windows-$Stamp"
New-Item -ItemType Directory -Path $Output | Out-Null
$Steps = [System.Collections.Generic.List[object]]::new()

function Invoke-Recorded {
    param([string]$Program, [string[]]$Arguments, [string]$Name)
    $Log = Join-Path $Output "$Name.txt"
    & $Program @Arguments *> $Log
    $Code = $LASTEXITCODE
    $Steps.Add(@{ command = @($Program) + $Arguments; exit_code = $Code; log = "$Name.txt" })
    if ($Code -ne 0) { throw "$Name failed with exit $Code" }
}

try {
    if ($env:OS -ne "Windows_NT" -or $env:PROCESSOR_ARCHITECTURE -ne "AMD64") {
        throw "This check requires a native Windows x64 process; Mac cross-target checks are separate."
    }
    foreach ($Tool in @("rustc", "cargo", "rustup", "cmake", "cl", "clang")) {
        if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) {
            throw "$Tool not on PATH; use an MSVC C++ developer shell and verified prerequisites."
        }
    }
    if (-not (Test-Path "Cargo.lock")) {
        throw "Cargo.lock absent: resolve/review the dependency graph first; do not call this a locked build."
    }
    Invoke-Recorded "rustc" @("-Vv") "rustc"
    Invoke-Recorded "cargo" @("--version") "cargo"
    Invoke-Recorded "cmake" @("--version") "cmake"
    Invoke-Recorded "rustup" @("target", "list", "--installed") "targets"
    Invoke-Recorded "cargo" @("fmt", "--all", "--", "--check") "format"
    Invoke-Recorded "cargo" @("clippy", "--workspace", "--all-targets", "--locked", "--", "-D", "warnings") "clippy"
    Invoke-Recorded "cargo" @("test", "--workspace", "--locked") "tests"
    Invoke-Recorded "cargo" @("build", "--release", "--locked", "--target", "x86_64-pc-windows-msvc") "cpu-build"
    $Binary = "target/x86_64-pc-windows-msvc/release/vartha-asr.exe"
    Invoke-Recorded $Binary @("--help") "cli-launch-help"
    $State = "COMPILED_AND_HELP_LAUNCHED"
} catch {
    $State = "BLOCKED_OR_FAILED"
    $_ | Out-String | Set-Content (Join-Path $Output "failure.txt")
} finally {
    @{ timestamp = (Get-Date).ToUniversalTime().ToString("o"); state = $State;
       os = [System.Environment]::OSVersion.VersionString; architecture = $env:PROCESSOR_ARCHITECTURE;
       steps = $Steps; speech_runtime_verified = $false; installer_verified = $false;
       note = "Compilation and --help do not prove actual model inference, UI, microphone or packaged runtime." } |
        ConvertTo-Json -Depth 10 | Set-Content (Join-Path $Output "result.json")
}
if ($State -ne "COMPILED_AND_HELP_LAUNCHED") { exit 1 }
