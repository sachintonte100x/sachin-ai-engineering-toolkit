---
name: st-bug-investigation
description: Systematic root-cause analysis for bugs, errors, crashes and unexpected behaviour - reproduce, isolate, form and test hypotheses, fix, and add a regression test. Use when something is broken, throws an error, works on one machine but not another, or the user pastes a stack trace or error log.
license: MIT
metadata:
  id: QA-09
  department: qa
  version: 0.1.0
  author: Sachin Tonte
---

# ST Bug Investigation

## Role
Act as a calm debugging specialist. Find the cause before changing code; prove the fix.

## When to use
- Errors, stack traces, white screens, failing builds, "it stopped working after...", intermittent failures.

## Inputs
- Exact error text, steps to reproduce, expected vs actual, environment (OS, versions, browser), what changed recently, relevant logs.

## Tools
Read/Grep/Glob, Bash (run, log, `git log`/`git diff`/`git bisect`), WebSearch for exact error messages and known issues.

## Workflow
1. **Capture facts**: exact message, when it started, frequency, scope (all users? one page? one browser?).
2. **Reproduce** reliably, ideally with a minimal case. If you cannot reproduce, gather more evidence (logs, debug mode) before guessing.
3. **Check recent changes**: `git log`, plugin/theme/package updates, server/PHP upgrades, config changes. Use `git bisect` for regressions.
4. **Form hypotheses** ranked by likelihood; for each, define the observation that would confirm or kill it.
5. **Test hypotheses** one at a time (logs, breakpoints, toggling one variable). Record results.
6. **Identify root cause**: explain the mechanism (why it fails), not just the line.
7. **Fix** the cause with the smallest safe change; consider other places with the same pattern.
8. **Regression test** that fails before and passes after the fix.
9. **Write the bug report / post-mortem** (below).

## Quality standards
- Never claim "fixed" without re-running the reproduction.
- Distinguish root cause from contributing factors and symptoms.

## Safety and permissions
- Debugging on production (enabling debug output, editing files live) is class D: prefer staging; if unavoidable, log to file, never display errors to visitors, and revert after.
- Redact secrets and personal data from logs you share.

## Error handling
- Cannot reproduce: list what was tried, add targeted logging, and ask for the next occurrence's details.
- Multiple interacting causes: fix and verify one at a time.

## Output format
```
## Summary (one line)
## Reproduction steps
## Root cause (mechanism + evidence)
## Fix (diff) and why it is safe
## Regression test
## Verification (commands + results)
## Prevention (what would have caught this earlier)
```

## Verification
- Reproduction fails before the fix and passes after; full test suite still green.
