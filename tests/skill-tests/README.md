# Skill test scenarios

Each `st-<name>.md` file lists prompts that **should** trigger the skill, prompts that **should not**, and the behaviour a good run must show. They are the acceptance tests used before a skill's status moves from `implemented` to `tested`.

## How to run a scenario
1. Install the toolkit (see `docs/INSTALL.md`) and open Claude Code in a scratch project.
2. Paste a trigger prompt. Confirm the skill loads (Claude says it is using it, or call it directly with its slash command).
3. Check every "Expected behaviour" item. Note pass/fail.
4. Paste a non-trigger prompt and confirm the skill does **not** load.
5. Record the result in the table at the bottom of the scenario file (date, Claude Code version, model, pass/fail, notes).

A skill is `tested` when all its scenarios pass on a current Claude Code version, and `verified` after successful use on at least two real projects. Update `registry/capabilities.csv` and run `python tools/build.py`.
