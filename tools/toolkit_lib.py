"""Shared helpers for the toolkit maintenance scripts (standard library only)."""
from __future__ import annotations

import csv
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN_DIR = os.path.join(ROOT, "plugins", "st-ai-toolkit")
SKILLS_DIR = os.path.join(PLUGIN_DIR, "skills")
AGENTS_DIR = os.path.join(PLUGIN_DIR, "agents")
REGISTRY_DIR = os.path.join(ROOT, "registry")
STATUSES = ["planned", "in-development", "implemented", "tested", "verified", "deprecated"]
NAME_RE = re.compile(r"^st-[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse the simple YAML subset used by this repo.

    Supports `key: value` lines and one level of nested `key:` maps
    (indented two spaces). Returns (frontmatter, body).
    """
    if not text.startswith("---"):
        raise ValueError("file must start with '---'")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("closing '---' not found")
    block = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    data: dict = {}
    current: str | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  ") and current is not None:
            key, _, value = raw.strip().partition(":")
            data[current][key.strip()] = value.strip().strip('"').strip("'")
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            raise ValueError(f"cannot parse line: {raw!r}")
        key, value = key.strip(), value.strip()
        if value == "":
            data[key] = {}
            current = key
        else:
            data[key] = value.strip('"').strip("'")
            current = None
    return data, body


def read_csv(name: str) -> list[dict]:
    with open(os.path.join(REGISTRY_DIR, name), encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def skill_dirs() -> list[str]:
    return sorted(d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)))


def load_skill(name: str) -> tuple[dict, str]:
    with open(os.path.join(SKILLS_DIR, name, "SKILL.md"), encoding="utf-8") as fh:
        return parse_frontmatter(fh.read())
