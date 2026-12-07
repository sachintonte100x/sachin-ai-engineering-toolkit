---
name: st-your-skill-name
description: One line saying what the skill does, then "Use when ..." with the words people actually type (max 1024 characters, no angle brackets).
license: MIT
metadata:
  id: XXX-00
  department: research
  version: 0.1.0
  author: Your Name
---

# ST Your Skill Name

## Role
Who Claude acts as, and the single most important principle of this job.

## When to use
- Typical requests that should load this skill.

## When not to use
- Nearby requests that belong to another skill (name it).

## Inputs
- What the user must provide; what to ask for if missing (ask at most one question).

## Tools
- Which Claude Code tools, scripts (`"${CLAUDE_SKILL_DIR}/scripts/<file>"`) or MCP servers this skill uses.

## Workflow
1. Step with a concrete check.
2. ...

## Quality standards
- What "good" looks like; what must never happen (e.g. invented facts).

## Safety and permissions
- Classify actions: A read-only, B reversible local, C sensitive (ask), D destructive/production (ask every time).

## Error handling
- Missing access, tool failures, ambiguous input — what to do.

## Output format
```
The exact structure of the deliverable.
```

## Verification
- How the result is checked before it is reported as done.

## References
- [references/example.md](references/example.md) — delete this line if you have no references.
