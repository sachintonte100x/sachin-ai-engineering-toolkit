# st-ai-toolkit (Claude Code plugin)

The complete Sachin AI Engineering Toolkit as one Claude Code plugin: 32 `st-` skills, 15 specialist agents and a safety hook.

## What it does
- **Skills** load automatically when your request matches them (SEO audit, WordPress plugin, GA4 tracking, Hindi article, security audit, tests, documentation and more), or run them directly as `/st-ai-toolkit:<skill-name>`.
- **Agents** (`st-research-analyst`, `st-software-architect`, `st-wordpress-engineer`, `st-ai-engineer`, `st-seo-analyst`, `st-martech-engineer`, `st-data-analyst`, `st-qa-engineer`, `st-security-analyst`, `st-devops-engineer`, `st-content-researcher`, `st-docs-engineer`, `st-document-designer`, `st-media-producer`, `st-career-coach`) take delegated work in their own context.
- **Safety hook** (PreToolUse on Bash/Write/Edit): blocks commands such as `rm -rf /`, asks before force pushes, destructive SQL, `wp db reset`, `curl | sh` and similar, and refuses to write likely secrets into source files.

## Setup
Requires Claude Code with your own Claude plan or API key. Python 3.10+ is recommended for the helper scripts and hook (the hook is skipped silently without Python). Document scripts need `pip install -r requirements.txt` (from the repository); video scripts need ffmpeg. On Windows, install Git for Windows so hook commands can run.

Install:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-ai-toolkit@sachin-ai-engineering-toolkit
```
Disable the hook for one session by starting Claude Code with `ST_GUARD_DISABLE=1` set.

Full documentation: https://github.com/sachintonte100x/sachin-ai-engineering-toolkit
