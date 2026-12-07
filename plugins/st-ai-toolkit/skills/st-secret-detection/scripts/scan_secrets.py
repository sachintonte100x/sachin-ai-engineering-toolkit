#!/usr/bin/env python3
"""st-secret-detection: find likely credentials in files before they leak.

Standard library only. Scans files or directories (or stdin) for API keys,
tokens, private keys and hard-coded passwords. Output is redacted so the
report itself never repeats a secret.

Usage:
  python scan_secrets.py .                 # scan current folder
  python scan_secrets.py wp-config.php src/ --json
  git diff --cached | python scan_secrets.py --stdin

Exit codes: 0 = nothing found, 1 = findings, 2 = usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass

PATTERNS: list[tuple[str, str, re.Pattern]] = [
    ("private_key", "critical", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY(?: BLOCK)?-----")),
    ("aws_access_key_id", "critical", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github_token", "critical", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})\b")),
    ("anthropic_api_key", "critical", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai_api_key", "critical", re.compile(r"\bsk-(?:proj-|svcacct-|admin-)?[A-Za-z0-9_\-]{20,}T3BlbkFJ[A-Za-z0-9_\-]{20,}|\bsk-proj-[A-Za-z0-9_\-]{40,}")),
    ("google_api_key", "high", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("slack_token", "critical", re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}")),
    ("stripe_live_key", "critical", re.compile(r"\b(?:sk|rk)_live_[A-Za-z0-9]{20,}")),
    ("razorpay_key", "high", re.compile(r"\brzp_live_[A-Za-z0-9]{10,}")),
    ("jwt", "medium", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    ("wp_db_password", "high", re.compile(r"define\(\s*['\"]DB_PASSWORD['\"]\s*,\s*['\"]([^'\"]{4,})['\"]\s*\)")),
    ("url_with_credentials", "high", re.compile(r"\b[a-z][a-z0-9+.\-]*://[^/\s:@'\"]+:([^/\s:@'\"]{6,})@[^\s'\"]+", re.I)),
    ("generic_secret_assignment", "medium", re.compile(
        r"(?i)\b(?:password|passwd|pwd|secret|api[_-]?key|apikey|access[_-]?token|auth[_-]?token|client[_-]?secret|private[_-]?key)\b[\"']?\s*[:=]\s*[\"']([^\"'\s]{8,})[\"']")),
]

PLACEHOLDER = re.compile(
    r"(?i)(example|sample|dummy|placeholder|changeme|change_me|your[_-]|xxx+|\*\*\*|<[^>]+>|\$\{|\{\{|^\{\w+\}$|getenv|os\.environ|process\.env|env\(|redacted|test|fake|password123|secret123|\.\.\.)")
SKIP_DIRS = {".git", "node_modules", "vendor", ".venv", "venv", "__pycache__", "dist", "build", ".next", ".idea", ".vscode"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".mp4", ".mp3", ".woff", ".woff2", ".ttf", ".eot", ".lock", ".min.js", ".map"}
MAX_BYTES = 2_000_000


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    severity: str
    preview: str


def redact(value: str) -> str:
    value = value.strip()
    return (value[:4] + "…" + f"[{len(value)} chars]") if len(value) > 6 else "[redacted]"


def scan_text(text: str, filename: str = "<stdin>") -> list[Finding]:
    findings: list[Finding] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if "st-secret-scan: ignore" in line:
            continue
        for rule, severity, pattern in PATTERNS:
            for m in pattern.finditer(line):
                secret = m.group(1) if m.groups() and m.group(1) else m.group(0)
                if rule in ("generic_secret_assignment", "wp_db_password", "url_with_credentials") and PLACEHOLDER.search(secret):
                    continue
                findings.append(Finding(filename, lineno, rule, severity, redact(secret)))
    return findings


def iter_files(paths: list[str]):
    for path in paths:
        if os.path.isfile(path):
            yield path
            continue
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                yield os.path.join(root, name)


def scan_paths(paths: list[str]) -> list[Finding]:
    results: list[Finding] = []
    for fp in iter_files(paths):
        lower = fp.lower()
        if any(lower.endswith(ext) for ext in SKIP_EXT):
            continue
        try:
            if os.path.getsize(fp) > MAX_BYTES:
                continue
            with open(fp, "rb") as fh:
                raw = fh.read()
        except OSError:
            continue
        if b"\x00" in raw[:4096]:
            continue  # binary
        results.extend(scan_text(raw.decode("utf-8", "replace"), fp))
    return results


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", help="Files or folders to scan")
    ap.add_argument("--stdin", action="store_true", help="Scan text from standard input (e.g. git diff)")
    ap.add_argument("--json", action="store_true", help="Print JSON")
    args = ap.parse_args(argv)
    if not args.paths and not args.stdin:
        ap.print_usage(sys.stderr)
        return 2
    findings = scan_text(sys.stdin.read()) if args.stdin else scan_paths(args.paths)
    if args.json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
    elif findings:
        for f in findings:
            print(f"{f.severity.upper():8} {f.file}:{f.line}  {f.rule}  {f.preview}")
        print(f"\n{len(findings)} possible secret(s). Move them to environment variables or a secret manager, then rotate any that were committed.")
    else:
        print("No likely secrets found.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
