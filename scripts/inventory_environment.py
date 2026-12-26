#!/usr/bin/env python3
"""Print a sanitized developer inventory; install nothing and contact no services.

Python is an agent/developer convenience, never an end-user prerequisite.
Each probe has its own exit code. Missing tools do not fail the inventory script.
"""

import datetime
import json
import platform
import shutil
import subprocess
import tempfile
from pathlib import Path


def probe(argv, cwd=None):
    result = {"command": argv}
    if not shutil.which(argv[0]):
        return {**result, "status": "missing", "exit_code": None}
    try:
        process = subprocess.run(
            argv, cwd=cwd, capture_output=True, text=True, timeout=30, check=False
        )
        return {
            **result,
            "status": "passed" if process.returncode == 0 else "failed",
            "exit_code": process.returncode,
            "stdout": process.stdout.strip(),
            "stderr": process.stderr.strip(),
        }
    except subprocess.TimeoutExpired:
        return {**result, "status": "timeout", "exit_code": None}


def main():
    root = Path(__file__).resolve().parent.parent
    commands = [
        ["git", "--version"],
        ["git", "rev-parse", "--show-toplevel"],
        ["git", "status", "--short", "--branch"],
        ["rustc", "--version"],
        ["cargo", "--version"],
        ["rustup", "show", "active-toolchain"],
        ["rustup", "target", "list", "--installed"],
        ["cargo", "fmt", "--version"],
        ["cargo", "clippy", "--version"],
        ["node", "--version"],
        ["npm", "--version"],
        ["node", "-e", "const o=require('node:os'); console.log(JSON.stringify({architecture:o.arch(),total_memory_bytes:o.totalmem(),cpu_count:o.cpus().length,cpu_model:o.cpus()[0]?.model}));"],
        ["cmake", "--version"],
        ["clang", "--version"],
        ["make", "--version"],
        ["python3", "--version"],
    ]
    if platform.system() == "Darwin":
        commands += [
            ["sw_vers"], ["uname", "-m"],
            ["sysctl", "-n", "hw.memsize"],
            ["sysctl", "-n", "machdep.cpu.brand_string"],
            ["sysctl", "-n", "hw.ncpu"],
            ["df", "-k", str(root)],
            ["xcode-select", "-p"],
            ["xcrun", "--show-sdk-path"],
            ["xcrun", "--show-sdk-version"],
            ["xcodebuild", "-version"],
        ]
    results = [probe(command, root) for command in commands]
    # These programs only exercise the installed compiler/linker/runtime.
    # They are not an application, ASR worker, or Tauri build.
    smokes = []
    with tempfile.TemporaryDirectory(prefix="vartha-toolchain-") as directory:
        scratch = Path(directory)
        for compiler, name, source in [
            ("rustc", "rust_probe.rs", 'fn main() { println!("vartha rust toolchain ok"); }\n'),
            ("clang", "native_probe.c", '#include <stdio.h>\nint main(void) { puts("vartha native toolchain ok"); return 0; }\n'),
        ]:
            (scratch / name).write_text(source)
            binary = scratch / (compiler + "-probe")
            build = probe([compiler, name, "-o", binary.name], scratch)
            smokes.append(build)
            if build.get("exit_code") == 0:
                run = subprocess.run([str(binary)], capture_output=True, text=True, timeout=30, check=False)
                smokes.append({"command": [binary.name], "exit_code": run.returncode,
                               "stdout": run.stdout.strip(), "stderr": run.stderr.strip(),
                               "status": "passed" if run.returncode == 0 else "failed"})
    disk = shutil.disk_usage(root)
    output = {
        "timestamp": datetime.datetime.now().astimezone().isoformat(),
        "root": str(root), "os": platform.system(), "architecture": platform.machine(),
        "disk_bytes": dict(zip(("total", "used", "free"), disk)),
        "probes": results, "compiler_smokes": smokes,
        "optional_tool_paths": {name: shutil.which(name) for name in
                                ("pnpm", "yarn", "corepack", "cargo-tauri", "ninja", "cl", "msbuild", "makensis", "wix")},
        "limitations": ["No Tauri/ASR/application build or Windows runtime test.",
                        "Missing commands mean not found on PATH, not proof of absence elsewhere.",
                        "No environment variables, serial numbers, credentials or participant data collected."],
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
