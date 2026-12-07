# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [Unreleased]
### Changed
- README rewritten as a complete guide: purpose, installation, every skill, agent, script and safety rule, workflows, FAQ and troubleshooting.
- Minimum Python is now 3.10 (3.9 is end-of-life and no longer available on GitHub's Ubuntu runners).
- CI uses actions/checkout@v5 and actions/setup-python@v6 (Node 24).

## [0.1.0] - 2026-12-07
### Added
- Marketplace `sachin-ai-engineering-toolkit` offering the full `st-ai-toolkit` plugin and every skill as an individual plugin.
- 21 skills: st-orchestrator, st-deep-research, st-software-architecture, st-php-engineering, st-python-engineering, st-code-review, st-wordpress-engineering, st-technical-seo-audit, st-aeo-geo, st-schema-engineering, st-core-web-vitals, st-ai-app-engineering, st-ga4-gtm-engineering, st-qa-automation, st-bug-investigation, st-wordpress-security, st-secret-detection, st-technical-documentation, st-blog-writer, st-hindi-content-writer, st-skill-builder.
- 12 specialist agents with defined responsibilities, tools and restrictions.
- PreToolUse safety hook (`scripts/guard.py`) for destructive commands and secret writes.
- Helper scripts: `seo_audit.py`, `extract_schema.py`, `scan_secrets.py` (standard library only).
- Registry of 15 departments and 131 capabilities; generated `docs/STATUS.md`.
- Tooling: `tools/validate.py`, `tools/build.py`, `tools/package_skills.py`; copy-install scripts for bash and PowerShell.
- 24 unit tests, per-skill test scenarios, GitHub Actions validation workflow.
- Documentation: README, install guide, user guide, architecture, integrations (MCP), roadmap, security policy, contributing guide, templates and examples.
