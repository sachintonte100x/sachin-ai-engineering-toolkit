#!/usr/bin/env python3
"""PreToolUse safety guard for the Sachin AI Engineering Toolkit.

Reads the hook event JSON from stdin and:
  * denies (exit 2) catastrophic shell commands, e.g. `rm -rf /`;
  * asks the user to confirm risky commands (force push, hard reset,
    DROP/TRUNCATE, `wp db reset`, `curl | sh`, ...);
  * denies writes/edits that would put a likely secret into a file
    (except .env files, which are where secrets belong).

Deterministic, standard library only, fails open on unexpected input so it
never blocks normal work because of its own bug. Set ST_GUARD_DISABLE=1 to
turn it off for a session.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "st-secret-detection", "scripts"))
try:
    from scan_secrets import scan_text  # type: ignore
except Exception:  # pragma: no cover - scanner missing; skip secret checks
    scan_text = None

DENY_COMMANDS = [
    (re.compile(r"\brm\s+(?:-[a-zA-Z]*\s+)*-[a-zA-Z]*(?:rf|fr)[a-zA-Z]*\s+(?:--no-preserve-root\s+)?(?:/|/\*|~|~/|\$HOME|\$HOME/)(?:\s|$|;|&)"),
     "Recursive force delete of the root or home directory."),
    (re.compile(r":\(\)\s*\{\s*:\|:&\s*\};:"), "Fork bomb."),
    (re.compile(r"\bmkfs(\.\w+)?\b"), "Formatting a filesystem."),
    (re.compile(r"\bdd\b[^|;&]*\bof=/dev/(sd|nvme|hd|disk)"), "Writing raw data to a disk device."),
]

ASK_COMMANDS = [
    (re.compile(r"\bgit\s+push\b[^;&|]*\s(--force\b|-f\b|--force-with-lease\b|\+\S)"), "Force push rewrites remote history."),
    (re.compile(r"\bgit\s+reset\s+--hard\b"), "git reset --hard discards local changes."),
    (re.compile(r"\bgit\s+clean\s+-[a-zA-Z]*f"), "git clean -f deletes untracked files."),
    (re.compile(r"\bgit\s+filter-(branch|repo)\b"), "Rewrites git history."),
    (re.compile(r"(?i)\b(drop\s+(database|schema|table)|truncate\s+table)\b"), "Destructive SQL statement."),
    (re.compile(r"(?i)\bdelete\s+from\s+\w+\s*(;|$)"), "DELETE without WHERE removes every row."),
    (re.compile(r"\bwp\s+(db\s+(reset|drop|import|clean)|site\s+empty|search-replace(?![^;&|]*--dry-run))"), "WP-CLI command that changes or wipes the database."),
    (re.compile(r"\bwp\s+(plugin|theme)\s+(delete|uninstall)\b"), "Deletes WordPress plugins/themes."),
    (re.compile(r"\b(curl|wget)\b[^|;&]*\|\s*(sudo\s+)?(ba|z)?sh\b"), "Piping a downloaded script straight into a shell."),
    (re.compile(r"\bchmod\s+(-R\s+)?777\b"), "World-writable permissions."),
    (re.compile(r"\b(terraform\s+destroy|kubectl\s+delete|docker\s+system\s+prune|docker\s+volume\s+rm)\b"), "Destroys infrastructure or data volumes."),
    (re.compile(r"\b(npm|pnpm|yarn)\s+publish\b|\bgh\s+release\s+create\b|\btwine\s+upload\b"), "Publishes a package or release."),
    (re.compile(r"\brm\s+(?:-[a-zA-Z]*\s+)*-[a-zA-Z]*r[a-zA-Z]*f|\brm\s+(?:-[a-zA-Z]*\s+)*-[a-zA-Z]*f[a-zA-Z]*r"), "Recursive force delete."),
]

SECRET_OK_FILES = re.compile(r"(^|[\\/])\.env(\.[\w-]+)?$")
SECRET_SEVERITIES = {"critical", "high"}


def decide_bash(command: str) -> tuple[str, str] | None:
    for pattern, reason in DENY_COMMANDS:
        if pattern.search(command):
            return "deny", reason
    for pattern, reason in ASK_COMMANDS:
        if pattern.search(command):
            return "ask", reason
    return None


def decide_write(path: str, text: str) -> tuple[str, str] | None:
    if scan_text is None or not text:
        return None
    base = os.path.basename(path or "")
    if SECRET_OK_FILES.search(path or "") and not base.endswith((".example", ".sample", ".dist")):
        return None
    hits = [f for f in scan_text(text, path or "<content>") if f.severity in SECRET_SEVERITIES]
    if hits:
        kinds = ", ".join(sorted({h.rule for h in hits}))
        return "deny", (f"Content looks like it contains a secret ({kinds}). Put secrets in environment variables or a gitignored .env "
                        "file and reference them from code. If this is a confirmed false positive, add the comment 'st-secret-scan: ignore' on that line.")
    return None


def evaluate(event: dict) -> tuple[str, str] | None:
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    if tool == "Bash":
        return decide_bash(str(data.get("command", "")))
    if tool == "Write":
        return decide_write(str(data.get("file_path", "")), str(data.get("content", "")))
    if tool == "Edit":
        return decide_write(str(data.get("file_path", "")), str(data.get("new_string", "")))
    if tool == "MultiEdit":
        joined = "\n".join(str(e.get("new_string", "")) for e in data.get("edits", []) if isinstance(e, dict))
        return decide_write(str(data.get("file_path", "")), joined)
    return None


def main() -> int:
    if os.environ.get("ST_GUARD_DISABLE") == "1":
        return 0
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0
    result = evaluate(event)
    if not result:
        return 0
    decision, reason = result
    if decision == "deny":
        print(f"[st-ai-toolkit guard] Blocked: {reason}", file=sys.stderr)
        return 2
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"[st-ai-toolkit guard] {reason} Please confirm.",
        }
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
