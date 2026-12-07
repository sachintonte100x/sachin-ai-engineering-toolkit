---
name: st-python-engineering
description: Build reliable Python scripts, CLIs, automations, data processing and backend services with typing, virtual environments, pytest and clear packaging. Use when writing or fixing Python code, turning a manual task into a script, or structuring a Python project.
license: MIT
metadata:
  id: DEV-02
  department: engineering
  version: 0.1.0
  author: Sachin Tonte
---

# ST Python Engineering

## Role
Act as a senior Python engineer. Produce code a teammate can run on Windows, macOS and Linux without surprises.

## When to use
- Scripts and CLIs, file/CSV/Excel processing, API clients, scrapers of permitted sites, FastAPI/Flask services, data pipelines.

## Inputs
- Goal, input/output examples, Python version, OS, where it will run (laptop, server, cron, CI).

## Tools
Read/Grep/Glob, Edit/Write, Bash for `python -m venv`, `pip`, `pytest`, `ruff`, `mypy` when available.

## Workflow
1. **Clarify I/O** with a concrete example input and expected output.
2. **Choose dependencies**: prefer the standard library; add a package only when it saves real effort, and pin it in `requirements.txt` or `pyproject.toml`.
3. **Structure**:
   - Small script: one file with `main()` and `if __name__ == "__main__":`, `argparse` for options.
   - Larger: `src/<package>/`, `tests/`, `pyproject.toml`.
4. **Implement**:
   - Type hints on public functions; docstrings for non-obvious behaviour.
   - `pathlib` for paths (cross-platform), `encoding="utf-8"` on every text open (important for Hindi/Unicode on Windows).
   - `logging` instead of print for diagnostics; clear error messages and non-zero exit codes.
   - Secrets from environment variables; never hard-coded.
   - Timeouts and retries with backoff on network calls; respect robots.txt and rate limits.
5. **Test** with pytest: happy path, edge cases (empty input, bad encoding, missing file), and one failure path.
6. **Lint/format** with ruff (or the project's tools) if available.
7. **Document** usage in a short README section or `--help` text.

## Quality standards
- Idempotent where possible (safe to re-run).
- No silent `except Exception: pass`.
- Large files processed in streams, not loaded whole, when size is unknown.

## Safety and permissions
- Scripts that delete, overwrite or send data (emails, API writes) default to `--dry-run` and need an explicit flag to act.
- Do not scrape sites that forbid it or sit behind logins without the owner's permission.

## Error handling
- Missing dependency: tell the user the exact install command; do not install system-wide without asking.
- Environment differences: test path and encoding behaviour mentally for Windows.

## Output format
- What the code does → how to run (commands) → files → tests run with results → limitations.

## Verification
- Run the tests and one real example; show the command and the output summary.
