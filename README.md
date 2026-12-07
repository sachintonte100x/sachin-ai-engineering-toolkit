# Sachin AI Engineering Toolkit

**Turn Claude Code into a small senior engineering team.** 21 ready-to-use `st-` skills, 12 specialist agents and safety hooks for research, software engineering, WordPress/PHP, Python, SEO/AEO/GEO, GA4/GTM, QA, security, AI applications, content (English and Hindi) and documentation.

Built by [Sachin Tonte](https://www.sachintonte.in/about) · Ganj Basoda, Madhya Pradesh, India · MIT licensed · Free to use.

[![Validate](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/actions/workflows/validate.yml)

---

## What you get

| Area | Skills | Agent |
|---|---|---|
| Orchestration | `st-orchestrator` — routes big requests to the right skills and agents | — |
| Research | `st-deep-research` | `st-research-analyst` |
| Software engineering | `st-software-architecture`, `st-php-engineering`, `st-python-engineering`, `st-code-review` | `st-software-architect` |
| WordPress | `st-wordpress-engineering` | `st-wordpress-engineer` |
| SEO, AEO & GEO | `st-technical-seo-audit`, `st-aeo-geo`, `st-schema-engineering`, `st-core-web-vitals` | `st-seo-analyst` |
| AI applications | `st-ai-app-engineering` | `st-ai-engineer` |
| Marketing technology | `st-ga4-gtm-engineering` | `st-martech-engineer` |
| QA | `st-qa-automation`, `st-bug-investigation` | `st-qa-engineer` |
| Security | `st-wordpress-security`, `st-secret-detection` | `st-security-analyst` |
| Content | `st-blog-writer`, `st-hindi-content-writer` | `st-content-researcher` |
| Documentation | `st-technical-documentation`, `st-skill-builder` | `st-docs-engineer` |
| Data & DevOps | (planned skills) | `st-data-analyst`, `st-devops-engineer` |

Plus:
- **Safety hooks** that block catastrophic shell commands, ask before risky ones (force push, `DROP TABLE`, `wp db reset`, `curl | sh`…) and stop secrets being written into source files.
- **Helper scripts** (Python standard library, no installs): SEO page audit, structured-data checker, secret scanner.
- **A roadmap of 131 capabilities** across 15 departments with honest status tracking — see [docs/STATUS.md](docs/STATUS.md).

Every skill follows one standard: role, when to use, inputs, tools, step-by-step workflow, quality standards, safety rules, error handling, output format and verification. No placeholder skills.

---

## Requirements and costs (please read)

This repository is free, but it is a set of instructions and scripts. **It does not give you Claude access, API keys or paid tools.** You need:

| You need | Why | Cost |
|---|---|---|
| **Claude Code** with your own Claude account (Pro, Max, Team or Enterprise plan) or an Anthropic API key | Runs the skills and agents | Paid by you to Anthropic — see https://claude.com/pricing |
| **Git** | To install from GitHub | Free |
| **Python 3.10+** (recommended) | Helper scripts and safety hooks. Without it, skills still work; the hook simply skips its checks | Free |
| On Windows: **Git for Windows** (Git Bash) | Claude Code uses it to run hook commands | Free |
| Optional integrations: GitHub, Google Analytics, Search Console, WordPress, Playwright, n8n… | Let skills read real data | Your own accounts and credentials; some services are paid |

Your credentials always stay on your computer. Nothing in this toolkit sends data anywhere by itself.

---

## Install

### Option 1 — the whole toolkit (recommended)
Inside Claude Code:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-ai-toolkit@sachin-ai-engineering-toolkit
```
Restart Claude Code if asked. Skills appear as `/st-ai-toolkit:st-technical-seo-audit` etc. and also load automatically when your request matches them.

### Option 2 — just the skills you want
Every skill is also published as its own small plugin in the same marketplace:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-technical-seo-audit@sachin-ai-engineering-toolkit
/plugin install st-hindi-content-writer@sachin-ai-engineering-toolkit
```
Single-skill installs do not include the agents or safety hooks.

### Option 3 — copy skill folders yourself
```bash
git clone https://github.com/sachintonte100x/sachin-ai-engineering-toolkit.git
cd sachin-ai-engineering-toolkit
./install/install-skill.sh st-technical-seo-audit st-aeo-geo     # macOS / Linux / Git Bash
.\install\install-skill.ps1 st-technical-seo-audit st-aeo-geo    # Windows PowerShell
./install/install-skill.sh --all                                 # every skill
```
Skills are copied to `~/.claude/skills/` (or `.claude/skills/` in a project with `--project`).

### Option 4 — claude.ai or the Claude API
Skill frontmatter uses only portable fields, so each skill can be zipped and uploaded:
```bash
python tools/package_skills.py st-hindi-content-writer   # creates dist/st-hindi-content-writer.zip
```
Upload the zip in claude.ai under Settings → Capabilities → Skills (if your plan and organisation allow custom skills). Scripts that need a shell work only where code execution is available.

Full details and troubleshooting: [docs/INSTALL.md](docs/INSTALL.md).

---

## Use it

Just ask in plain language — matching skills load automatically:

```
Audit https://www.example.com for technical SEO and tell me what to fix first.
Create a WordPress plugin for a "Courses" post type with fee and duration fields.
Set up GA4 + GTM tracking for form submissions and WhatsApp clicks.
छात्रों के लिए "AI से करियर" पर एक आसान हिंदी लेख लिखो।
I want to make this repo public. Scan it for secrets first.
Build a WordPress site for a coaching institute with SEO and tracking, then test it.   ← st-orchestrator plans and delegates
```

Or call a skill directly: `/st-ai-toolkit:st-aeo-geo` (whole toolkit) or `/st-aeo-geo:st-aeo-geo` (single-skill install).

Run the helper scripts on their own too:
```bash
python plugins/st-ai-toolkit/skills/st-technical-seo-audit/scripts/seo_audit.py https://example.com --format md
python plugins/st-ai-toolkit/skills/st-schema-engineering/scripts/extract_schema.py https://example.com --format md
python plugins/st-ai-toolkit/skills/st-secret-detection/scripts/scan_secrets.py .
```

More workflows and examples: [docs/USER-GUIDE.md](docs/USER-GUIDE.md) and [examples/](examples/).

---

## Safety model

Every skill and agent classifies actions:

| Class | Examples | Rule |
|---|---|---|
| A. Read-only | research, analysis, audits | Proceeds |
| B. Reversible local changes | editing local files, writing tests | Proceeds and reports |
| C. Sensitive | configuration, databases, integrations, credentials | Asks you first |
| D. Destructive / production | deleting data, deploying, publishing, changing permissions | Asks you first, every time |

The bundled hook enforces the most dangerous cases mechanically. Details: [SECURITY.md](SECURITY.md).

---

## Repository layout

```
.claude-plugin/marketplace.json   Marketplace: whole toolkit + every single skill (generated)
plugins/st-ai-toolkit/            The plugin
  skills/st-*/SKILL.md            21 skills (+ references/ and scripts/)
  agents/st-*.md                  12 specialist agents
  hooks/hooks.json                Safety hook configuration
  scripts/guard.py                Safety hook logic
registry/                         Departments and the 131-capability roadmap (source of truth)
docs/                             Install, user guide, architecture, integrations, roadmap, status
templates/                        Skill, agent, project CLAUDE.md, audit report and optional hooks templates
examples/                         Example prompts and sample outputs
tests/                            Unit tests + per-skill test scenarios
tools/                            validate.py, build.py, package_skills.py
install/                          Copy-install scripts for bash and PowerShell
```

## Status

Version 0.1.0. Skills are **implemented and validated**; helper scripts and hooks are **unit tested**. Skills move to **tested** and **verified** only after their scenarios pass and they are used on real projects — see [docs/STATUS.md](docs/STATUS.md) and [docs/ROADMAP.md](docs/ROADMAP.md).

## Contributing

Ideas, bug reports and new `st-` skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then run:
```bash
python tools/validate.py && python tools/build.py --check && python -m unittest discover -s tests
```

## License

[MIT](LICENSE) © 2026 Sachin Tonte. Claude and Claude Code are products of Anthropic; this is an independent community project and is not affiliated with or endorsed by Anthropic. Third-party names (Google, WordPress, etc.) belong to their owners.
