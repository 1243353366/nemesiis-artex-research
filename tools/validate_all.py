#!/usr/bin/env python3
"""Fail loudly: unavailable validators are not passed."""

import glob
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
tool_files = glob.glob(str(root / "tools" / "*.py"))
checks = [
    ("python3", ["python3", "-m", "py_compile", *tool_files]),
    ("node", ["node", "--version"]),
    ("gcc", ["gcc", "--version"]),
    ("perl", ["perl", "--version"]),
    ("pytest", ["python3", "-m", "pytest", "-q", str(root / "tests")]),
]
missing = [
    "go",
    "rustc",
    "java",
    "ruby",
    "php",
    "lua",
    "Rscript",
    "julia",
    "dotnet",
    "swift",
    "kotlin",
    "scala",
]
failed = []
for name, command in checks:
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        print(name, "FAIL")
        if result.stderr:
            print(result.stderr[:500])
        failed.append(name)
    else:
        print(name, "PASS")

unavailable = []
for name in missing:
    if not shutil.which(name):
        print(name, "UNAVAILABLE_NOT_PASSED")
        unavailable.append(name)

print("UNAVAILABLE_COUNT", len(unavailable))
sys.exit(1 if failed or unavailable else 0)
