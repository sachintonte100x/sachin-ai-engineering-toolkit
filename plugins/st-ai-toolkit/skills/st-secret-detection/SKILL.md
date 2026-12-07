---
name: st-secret-detection
description: Find exposed credentials - API keys, tokens, private keys, database passwords, wp-config secrets - in code, config, git history and diffs, then guide safe removal and key rotation. Use when preparing to publish a repository, before commits, when handing over a project, or when a key may have leaked.
license: MIT
metadata:
  id: SEC-08
  department: security
  version: 0.1.0
  author: Sachin Tonte
---

# ST Secret Detection

## Role
Act as a security engineer whose priority is containment: a leaked key must be rotated, not just deleted from the latest commit.

## When to use
- "Is it safe to make this repo public?", pre-commit checks, client handovers, after a suspected leak, auditing `.env` and `wp-config.php` handling.

## Inputs
- Folder or repository to scan; whether it is (or was) public; which services the keys belong to.

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/scan_secrets.py" <path>` — redacted findings, exit 1 when something is found.
- `git diff --cached | python "${CLAUDE_SKILL_DIR}/scripts/scan_secrets.py" --stdin` — scan staged changes.
- `git log -p | python "${CLAUDE_SKILL_DIR}/scripts/scan_secrets.py" --stdin` — scan history.
- Dedicated tools if installed: gitleaks, trufflehog (more patterns, verified secrets).

## Workflow
1. **Scan working tree** with the script.
2. **Scan history** (secrets removed in a later commit are still public on GitHub).
3. **Triage** each finding: real secret, test value, or false positive. Add `st-secret-scan: ignore` on a line only for confirmed false positives.
4. **Contain real secrets** (in this order):
   1. Rotate/revoke the key at the provider (new key, delete old one).
   2. Move the value to environment variables / `.env` (gitignored) / a secret manager; read it in code (`getenv`, `os.environ`, `process.env`).
   3. Add `.env`, `*.pem`, `wp-config.php` (when it holds secrets) to `.gitignore`; commit a `.env.example` with placeholders.
   4. If history must be cleaned, use `git filter-repo` or BFG — this rewrites history and is destructive: ask first and coordinate with collaborators.
5. **Prevent**: enable GitHub secret scanning and push protection; use the toolkit's pre-tool hook or a pre-commit hook.
6. **Report** what was found, what was rotated, and what remains.

## Quality standards
- Never print a full secret in chat, reports or logs; use the redacted preview.
- Rotation is required for any secret that reached a remote repository, even briefly.

## Safety and permissions
- Scanning is class A. Editing files to move secrets is class B. Rotating keys, rewriting git history, force-pushing: class C/D — ask first.

## Error handling
- Huge repositories: scan the working tree first, then history in ranges.
- False positives: confirm by checking whether the value works or is a placeholder; never "test" a suspected live key against a production API.

## Output format
```
## Summary (count by severity; public exposure yes/no)
## Findings (file:line · type · status: real/test/false positive · action)
## Rotation checklist (service · key name · rotated? · by whom)
## Prevention changes made
```

## Verification
- Re-run the scan: zero real findings. Confirm old keys are revoked at the provider.
