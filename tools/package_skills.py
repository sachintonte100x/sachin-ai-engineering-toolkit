#!/usr/bin/env python3
"""Package each st- skill as a .zip for upload to claude.ai (Settings > Capabilities > Skills)
or the Claude Skills API, and the whole toolkit as one archive.

Usage:
  python tools/package_skills.py              # all skills -> dist/
  python tools/package_skills.py st-aeo-geo   # one skill
"""
from __future__ import annotations

import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toolkit_lib import ROOT, SKILLS_DIR, skill_dirs  # noqa: E402

DIST = os.path.join(ROOT, "dist")
SKIP = {"__pycache__", ".DS_Store"}


def zip_skill(name: str) -> str:
    src = os.path.join(SKILLS_DIR, name)
    if not os.path.isfile(os.path.join(src, "SKILL.md")):
        raise SystemExit(f"Unknown skill: {name}")
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, f"{name}.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, dirnames, files in os.walk(src):
            dirnames[:] = [d for d in dirnames if d not in SKIP]
            for f in sorted(files):
                if f in SKIP or f.endswith(".pyc"):
                    continue
                full = os.path.join(dirpath, f)
                zf.write(full, os.path.join(name, os.path.relpath(full, src)))
    return out


def main(argv: list[str]) -> int:
    names = argv or skill_dirs()
    for n in names:
        print("packaged", os.path.relpath(zip_skill(n), ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
