# Project instructions for Claude Code

Copy this file to the root of a client or personal project as `CLAUDE.md` and fill in the blanks.

## Project
- Name / client:
- What it is:
- Live URL:            Staging URL:
- Stack: (e.g. WordPress 6.x + child theme of ___ , PHP 8.x, MySQL; or Next.js + Postgres)
- Hosting: (e.g. Hostinger shared / VPS / Vercel)
- Local environment: (e.g. C:\xampp\htdocs\project, LocalWP)

## Conventions
- Prefix for functions/classes/options: `xyz_`
- Coding standard: WordPress Coding Standards / PSR-12 / ruff
- Branches: `main` is production; work on feature branches.
- Languages: English and Hindi (`hi`) content.

## Commands
- Lint: 
- Tests: 
- Build: 

## Toolkit usage
Use the Sachin AI Engineering Toolkit (`st-ai-toolkit`) skills and agents. Start large tasks with `st-orchestrator`.

## Permissions for this project
- Allowed without asking: read code, run tests and linters, edit files in this repo.
- Ask first: database changes, plugin installs/updates, changes on staging.
- Never without explicit approval in chat: anything on the live site, deployments, DNS, emails to customers, deleting data.

## Secrets
Credentials live in `.env` / `wp-config.php` (not committed) or the hosting panel. Never print them.

## Contacts and approvals
- Approver for production changes:
