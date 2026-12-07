# Contributing

Thank you for helping. This toolkit values **working, tested capabilities over a large number of skills**.

## Ways to help
- Report a bug or a skill that triggers badly (open an issue with the prompt you used and what happened).
- Record a scenario test result in `tests/skill-tests/<skill>.md`.
- Build a skill from the roadmap (`registry/capabilities.csv`, status `planned`).
- Improve documentation or translations (Hindi especially welcome).

## Adding or changing a skill
1. Open an issue first for new skills so we avoid duplicates.
2. Copy `templates/skill-template/` to `plugins/st-ai-toolkit/skills/st-<name>/`. Or ask Claude Code: "use st-skill-builder to add st-<name>".
3. Rules:
   - Folder name = `name` = `st-` + lowercase words joined by hyphens.
   - Frontmatter keys only: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` (keeps skills portable to claude.ai and the API).
   - `description` on one line, under 1024 characters, saying what the skill does **and when to use it**.
   - Required sections: Role, When to use, Inputs, Tools, Workflow, Quality standards, Safety and permissions, Error handling, Output format, Verification.
   - `SKILL.md` under 500 lines; long material in `references/`.
   - Scripts use the Python standard library where possible, are referenced as `"${CLAUDE_SKILL_DIR}/scripts/<file>"`, and have unit tests.
   - No client-confidential data, no real credentials, no copied copyrighted text.
4. Add `tests/skill-tests/st-<name>.md` with trigger prompts, non-trigger prompts and expected behaviour.
5. Update the row in `registry/capabilities.csv` (skill and status) and add a CHANGELOG entry under Unreleased.
6. Run:
   ```bash
   python tools/build.py
   python tools/validate.py
   python -m unittest discover -s tests
   claude plugin validate .            # if Claude Code is installed
   ```
7. Open a pull request describing what the skill does and how you tested it.

## Status rules
- `implemented`: written and passes the validator.
- `tested`: all scenarios in its test file pass on a current Claude Code version (record the results).
- `verified`: used successfully on at least two real projects.
Never mark something tested or verified without evidence.

## Code of conduct
Be respectful and constructive. Harassment or discrimination is not accepted.
