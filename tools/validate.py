#!/usr/bin/env python3
"""Validate every skill, agent, registry row and manifest in the toolkit.

Run from anywhere:  python tools/validate.py
Exit code 0 = all checks pass, 1 = errors found. Warnings never fail the run.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toolkit_lib import (AGENTS_DIR, NAME_RE, ROOT, SKILLS_DIR, STATUSES,  # noqa: E402
                         parse_frontmatter, read_csv, skill_dirs)

PORTABLE_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQUIRED_SECTIONS = ["Role", "When to use", "Inputs", "Tools", "Workflow", "Quality standards",
                     "Safety and permissions", "Error handling", "Output format", "Verification"]
METADATA_KEYS = {"id", "department", "version", "author"}
MAX_LINES = 500

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def check_json_files() -> None:
    for dirpath, dirnames, files in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", "dist"}]
        for f in files:
            if f.endswith(".json"):
                p = os.path.join(dirpath, f)
                try:
                    with open(p, encoding="utf-8") as fh:
                        json.load(fh)
                except json.JSONDecodeError as e:
                    err(f"{os.path.relpath(p, ROOT)}: invalid JSON ({e})")


def check_skills(registry_ids: dict[str, dict]) -> set[str]:
    names = set()
    for d in skill_dirs():
        path = os.path.join(SKILLS_DIR, d, "SKILL.md")
        rel = os.path.relpath(path, ROOT)
        if not os.path.exists(path):
            err(f"{rel}: missing SKILL.md")
            continue
        text = open(path, encoding="utf-8").read()
        try:
            fm, body = parse_frontmatter(text)
        except ValueError as e:
            err(f"{rel}: frontmatter error: {e}")
            continue
        name = fm.get("name", "")
        names.add(name)
        if name != d:
            err(f"{rel}: name '{name}' must match folder '{d}'")
        if not NAME_RE.match(name) or len(name) > 64:
            err(f"{rel}: name must be 'st-' + lowercase words joined by hyphens, max 64 chars")
        desc = fm.get("description", "")
        if not desc:
            err(f"{rel}: description is required")
        elif len(desc) > 1024:
            err(f"{rel}: description is {len(desc)} chars (max 1024 for portability)")
        elif "use when" not in desc.lower() and "use for" not in desc.lower() and "use at" not in desc.lower():
            warn(f"{rel}: description should say when to use the skill ('Use when ...')")
        if re.search(r"[<>]", desc):
            err(f"{rel}: description must not contain '<' or '>'")
        extra = set(fm) - PORTABLE_KEYS
        if extra:
            err(f"{rel}: non-portable frontmatter keys {sorted(extra)} (allowed: {sorted(PORTABLE_KEYS)})")
        meta = fm.get("metadata") or {}
        if not isinstance(meta, dict) or not METADATA_KEYS <= set(meta):
            err(f"{rel}: metadata must include {sorted(METADATA_KEYS)}")
        else:
            row = registry_ids.get(meta["id"])
            if not row:
                err(f"{rel}: metadata.id '{meta['id']}' not found in registry/capabilities.csv")
            elif row["skill"] != name:
                err(f"{rel}: registry row {meta['id']} points to '{row['skill']}', not '{name}'")
            elif row["department"] != meta["department"]:
                err(f"{rel}: metadata.department '{meta['department']}' != registry '{row['department']}'")
        headings = set(re.findall(r"^##\s+(.+?)\s*$", body, flags=re.M))
        for section in REQUIRED_SECTIONS:
            if section not in headings:
                err(f"{rel}: missing section '## {section}'")
        if not re.search(r"^#\s+\S", body, flags=re.M):
            err(f"{rel}: missing '# Title' heading")
        lines = text.count("\n") + 1
        if lines > MAX_LINES:
            err(f"{rel}: {lines} lines (keep under {MAX_LINES}; move detail to references/)")
        for link in re.findall(r"\]\((references/[^)#]+|scripts/[^)#]+)\)", body):
            if not os.path.exists(os.path.join(SKILLS_DIR, d, link)):
                err(f"{rel}: linked file '{link}' does not exist")
        for script in re.findall(r"\$\{CLAUDE_SKILL_DIR\}/(scripts/[\w./-]+)", body):
            if not os.path.exists(os.path.join(SKILLS_DIR, d, script)):
                err(f"{rel}: referenced script '{script}' does not exist")
        test_file = os.path.join(ROOT, "tests", "skill-tests", f"{d}.md")
        if not os.path.exists(test_file):
            err(f"{rel}: missing test scenarios tests/skill-tests/{d}.md")
    return names


def check_agents() -> set[str]:
    names = set()
    for f in sorted(os.listdir(AGENTS_DIR)):
        if not f.endswith(".md"):
            continue
        rel = os.path.relpath(os.path.join(AGENTS_DIR, f), ROOT)
        try:
            fm, body = parse_frontmatter(open(os.path.join(AGENTS_DIR, f), encoding="utf-8").read())
        except ValueError as e:
            err(f"{rel}: frontmatter error: {e}")
            continue
        name = fm.get("name", "")
        names.add(name)
        if name != f[:-3]:
            err(f"{rel}: name '{name}' must match file name")
        if not NAME_RE.match(name):
            err(f"{rel}: agent names must start with 'st-'")
        if not fm.get("description"):
            err(f"{rel}: description is required")
        if not fm.get("tools"):
            warn(f"{rel}: no tools list; agent will inherit every tool")
        for section in ["Responsibility", "Restrictions", "Verification duties"]:
            if f"## {section}" not in body:
                err(f"{rel}: missing section '## {section}'")
    return names


def check_registry() -> dict[str, dict]:
    depts = {d["key"]: d for d in read_csv("departments.csv")}
    caps = read_csv("capabilities.csv")
    ids: dict[str, dict] = {}
    for row in caps:
        rid = row["id"]
        if rid in ids:
            err(f"registry: duplicate id {rid}")
        ids[rid] = row
        if row["department"] not in depts:
            err(f"registry: {rid} has unknown department '{row['department']}'")
        if row["status"] not in STATUSES:
            err(f"registry: {rid} has invalid status '{row['status']}'")
        if not NAME_RE.match(row["skill"]):
            err(f"registry: {rid} skill '{row['skill']}' must start with 'st-'")
        exists = os.path.isdir(os.path.join(SKILLS_DIR, row["skill"]))
        if row["status"] in ("implemented", "tested", "verified", "in-development") and not exists:
            err(f"registry: {rid} is '{row['status']}' but skill folder {row['skill']} does not exist")
        if row["status"] == "planned" and exists:
            warn(f"registry: {rid} is 'planned' but {row['skill']} exists (update status?)")
    for key, d in depts.items():
        lead = d["lead_agent"]
        if not os.path.exists(os.path.join(AGENTS_DIR, f"{lead}.md")):
            err(f"registry: department '{key}' lead agent '{lead}' has no agent file")
    return ids


def main() -> int:
    check_json_files()
    ids = check_registry()
    skills = check_skills(ids)
    referenced = {r["skill"] for r in ids.values()}
    for s in skills - referenced:
        err(f"skill {s} is not referenced by any registry row")
    agents = check_agents()
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\nChecked {len(skills)} skills, {len(agents)} agents, {len(ids)} registry rows: "
          f"{len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
