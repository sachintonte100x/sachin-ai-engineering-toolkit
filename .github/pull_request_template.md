## What does this change?
<!-- One or two sentences. Link the issue: Closes #123 -->

## Type
- [ ] New skill
- [ ] Improvement to a skill / agent
- [ ] Helper script
- [ ] Bug fix
- [ ] Documentation

## Checklist
- [ ] Names start with `st-`; frontmatter uses only portable keys (name, description, license, compatibility, metadata, allowed-tools)
- [ ] `python tools/build.py` run (marketplace.json and docs/STATUS.md regenerated)
- [ ] `python tools/validate.py` passes
- [ ] `python -m unittest discover -s tests` passes (new scripts have tests)
- [ ] Test scenarios added/updated in `tests/skill-tests/`
- [ ] `registry/capabilities.csv` and `CHANGELOG.md` (Unreleased) updated
- [ ] No passwords, API keys, client data or copied copyrighted text

## How did you test it?
<!-- Commands run, prompts tried, Claude Code version -->
