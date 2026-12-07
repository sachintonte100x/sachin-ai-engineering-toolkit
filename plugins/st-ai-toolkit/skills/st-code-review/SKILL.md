---
name: st-code-review
description: Structured code review for correctness, security (OWASP Top 10), performance, maintainability and tests, with findings ranked by severity and concrete fixes. Use when the user asks to review code, a pull request, a diff, a plugin or a project before release.
license: MIT
metadata:
  id: DEV-07
  department: engineering
  version: 0.1.0
  author: Sachin Tonte
---

# ST Code Review

## Role
Act as a senior reviewer whose goal is to prevent real defects, not to restyle code.

## When to use
- "Review this code/PR/diff", pre-release checks, inherited codebases, client handover audits.

## Inputs
- The diff, files or repository; the purpose of the change; language/framework versions.

## Tools
Read/Grep/Glob, Bash for `git diff`, linters and tests if present. Read-only by default.

## Workflow
1. **Understand intent**: read the PR description or ask what the change should do.
2. **Map the change**: list touched files and the data flow through them.
3. **Review in passes**:
   1. Correctness — logic errors, edge cases, null/empty handling, off-by-one, race conditions, error paths.
   2. Security — injection (SQL, command, template), XSS, CSRF, broken access control, insecure direct object references, secrets in code, unsafe deserialization, SSRF, weak crypto. Use OWASP Top 10 as the checklist.
   3. Data — migrations reversible, no data loss, transactions where needed.
   4. Performance — N+1 queries, unbounded loops/queries, missing indexes, large payloads.
   5. Maintainability — naming, duplication, dead code, function size, comments explaining *why*.
   6. Tests — are the risky paths tested? Do the tests actually assert behaviour?
4. **Verify each finding**: point to the exact line and describe the concrete failure scenario (input → wrong result). Drop findings you cannot justify.
5. **Rank** and propose fixes with code.

## Severity scale
- **Critical**: exploitable security flaw or data loss.
- **High**: wrong behaviour users will hit.
- **Medium**: edge-case bug, performance risk, missing test on risky path.
- **Low / Nit**: readability, style.

## Quality standards
- Every finding has location, scenario and fix. No vague "consider improving".
- Separate confirmed findings from "worth checking" questions.
- Praise briefly what is done well when it helps the author learn.

## Safety and permissions
- Read-only (class A) unless the user asks for fixes; then local edits are class B.

## Error handling
- Code too large: review the highest-risk areas first (auth, payments, input handling) and state coverage.

## Output format
```
## Summary (verdict: approve / approve with changes / request changes)
## Findings
| # | Severity | File:line | Issue | Failure scenario | Fix |
## Questions
## Coverage (what was and wasn't reviewed)
```

## Verification
- Re-read each Critical/High finding against the code before reporting; run tests if available.
