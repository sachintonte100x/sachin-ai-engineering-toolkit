# Instructions for Claude Code in this repository

This repository is the **Sachin AI Engineering Toolkit**: a Claude Code plugin marketplace whose plugin lives in `plugins/st-ai-toolkit/`.

## Source of truth
- Skills: `plugins/st-ai-toolkit/skills/st-*/SKILL.md`
- Agents: `plugins/st-ai-toolkit/agents/st-*.md`
- Roadmap and status: `registry/capabilities.csv`, `registry/departments.csv`
- Generated files — never edit by hand: `.claude-plugin/marketplace.json`, `docs/STATUS.md` (run `python tools/build.py`)

## Rules when changing this repo
1. Every skill and agent name starts with `st-`.
2. Follow `CONTRIBUTING.md` and the template in `templates/skill-template/`. Use the `st-skill-builder` skill for new skills.
3. After any change run, in order:
   ```bash
   python tools/build.py
   python tools/validate.py
   python -m unittest discover -s tests
   ```
   Fix every error before finishing. Run `claude plugin validate .` when available.
4. Do not mark a capability `tested` or `verified` without recorded evidence.
5. Never add real credentials, client data or copied copyrighted text. Test secrets in unit tests must be assembled at runtime (see `tests/test_toolkit.py`).
6. Scripts: Python standard library only unless there is a strong reason; must work on Windows (UTF-8, pathlib-friendly paths).
7. Add a CHANGELOG entry under Unreleased for user-visible changes.
8. Pushing, tagging releases and publishing are class D actions: ask the maintainer first.
