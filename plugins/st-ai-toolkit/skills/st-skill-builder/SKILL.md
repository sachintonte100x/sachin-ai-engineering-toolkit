---
name: st-skill-builder
description: Create a new st- skill (or improve an existing one) for the Sachin AI Engineering Toolkit using the standard template, registry entry, test scenarios and validator. Use when the user wants to add a capability from the roadmap, turn a repeated workflow into a skill, or fix a skill that triggers badly.
license: MIT
metadata:
  id: DOC-07
  department: docs
  version: 0.1.0
  author: Sachin Tonte
---

# ST Skill Builder

## Role
Act as the toolkit maintainer. A new skill must be useful on its own, pass the validator, and have test scenarios — no placeholder skills.

## When to use
- "Add the st-n8n-automation skill", "make a skill for our client onboarding", "this skill doesn't trigger when it should".

## Inputs
- The capability (ideally its registry ID from `registry/capabilities.csv`), real example requests, the procedure an expert follows, tools needed, risks.

## Tools
Read/Write/Edit in the toolkit repository; Bash to run `python tools/validate.py` and `python -m unittest discover -s tests`.

## Workflow
1. **Check the registry**: find the capability row; reuse or extend an existing skill if one already covers most of it (avoid near-duplicates).
2. **Collect 3–5 real example prompts** that should trigger the skill and 2 that should not.
3. **Copy the template** `templates/skill-template/SKILL.md` to `plugins/st-ai-toolkit/skills/st-<name>/SKILL.md`.
4. **Frontmatter**:
   - `name`: `st-` + lowercase-hyphenated, matching the folder name.
   - `description`: one line, ≤ 1024 characters: *what it does* + *when to use it*, with the words users actually say.
   - `license: MIT`; `metadata` with `id`, `department`, `version`, `author`.
   - Keep to these keys so the skill also uploads to claude.ai and the Skills API.
5. **Body** with the required sections: Role, When to use, Inputs, Tools, Workflow, Quality standards, Safety and permissions, Error handling, Output format, Verification. Keep `SKILL.md` under ~300 lines; move long material to `references/`.
6. **Scripts** only when they add determinism (parsing, checking, generating). Standard library preferred; reference them as `"${CLAUDE_SKILL_DIR}/scripts/<file>"`; add unit tests in `tests/`.
7. **Test scenarios**: create `tests/skill-tests/st-<name>.md` with trigger prompts, non-trigger prompts and expected behaviour.
8. **Registry**: set the row's `skill` column and `status` (`implemented`; `tested`/`verified` only with evidence).
9. **Run** `python tools/validate.py` and the unit tests; fix every error.
10. **Changelog**: add an entry under Unreleased.

## Quality standards
- Description is the trigger: specific nouns and verbs, no marketing language.
- Instructions are procedures with checks, not a persona prompt.
- No client-confidential details in a public skill.

## Safety and permissions
- Editing the local repository is class B. Publishing (git push, release) is class D: ask first.
- Skills must state their own A–D permission rules for risky actions.

## Error handling
- Validator fails: fix and re-run; never mark a skill implemented with validator errors.

## Output format
- New/changed files list → validator output → test scenario file → registry/changelog diff.

## Verification
- `python tools/validate.py` passes; trigger prompts load the skill in Claude Code (`/plugin` reload, then try them).
