# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [Unreleased]

## [0.2.1] - 2026-12-08
### Added
- README: slash command cheat sheet for all 32 skills, single-skill install commands and Claude Code plugin commands.
- Community files: CODE_OF_CONDUCT.md, SUPPORT.md, issue templates (bug report, skill idea, skill test result), pull-request template.
- Demo video and GIF made with st-video-creator, showcase screenshots of generated Word/PDF/Excel/PowerPoint files, social preview image, plugin icon.
- Release workflow: pushing a v* tag publishes a GitHub Release with notes from this changelog, one zip per skill and the full plugin zip.
- Sample Excel model now shows real growth (10 → 18 clients).
### Fixed
- build_xlsx.py: table header text stays visible in LibreOffice and Google Sheets (explicit header fill).
- pdf_tools.py rotate/watermark/number work with pypdf 7 (pages are edited after cloning into the writer).
- render_video.py: multi-word caption highlights (`*32 skills*`) now render without asterisks.

## [0.2.0] - 2026-12-07
### Added
- 11 advanced skills: st-research-deliverables, st-word-document-builder, st-pdf-report-builder, st-excel-model-builder, st-presentation-builder, st-video-creator, st-3d-website, st-technology-scout, st-resume-ats, st-job-search, st-interview-coach.
- 12 new helper scripts: md_to_docx.py, preview_office.py, build_pdf_report.py, pdf_tools.py, build_xlsx.py, xlsx_audit.py, build_pptx.py, render_video.py, make_voiceover.py, glb_inspect.py, ats_match.py, repo_health.py; 3D starter page; job tracker template.
- 3 agents: st-document-designer, st-media-producer, st-career-coach; 3 departments (office, career, media); registry now 154 capabilities.
- requirements.txt; CI installs document libraries and ffmpeg; 16 new unit tests (40 total).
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
