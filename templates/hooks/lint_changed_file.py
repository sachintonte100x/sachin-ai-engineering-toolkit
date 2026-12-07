#!/usr/bin/env python3
"""Optional PostToolUse hook: syntax-check the file Claude just edited.

Copy to <project>/.claude/hooks/lint_changed_file.py and register it with
templates/hooks/optional-quality-hooks.json. Checks only what is installed:
  .php  -> php -l
  .py   -> python -m py_compile
  .json -> json parse
Exit 2 with the error on stderr makes Claude see and fix the problem.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0
    path = (event.get("tool_input") or {}).get("file_path", "")
    if not path:
        return 0
    cmd = None
    if path.endswith(".php") and shutil.which("php"):
        cmd = ["php", "-l", path]
    elif path.endswith(".py"):
        cmd = [sys.executable, "-m", "py_compile", path]
    elif path.endswith(".json"):
        try:
            with open(path, encoding="utf-8") as fh:
                json.load(fh)
        except (OSError, json.JSONDecodeError) as e:
            print(f"JSON error in {path}: {e}", file=sys.stderr)
            return 2
        return 0
    if not cmd:
        return 0
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print((result.stdout + result.stderr).strip(), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
