# Sachin AI Engineering Toolkit

**Turn Claude Code into a small senior team** for websites, 3D sites, software, SEO, analytics, AI apps, security, testing, Word/PDF/Excel/PowerPoint deliverables, videos, careers, content and documentation.

32 expert **skills**, 15 specialist **agents**, a **safety guard** and 15 tested **helper scripts**, all named with the `st-` prefix, free and open source.

Built by **[Sachin Tonte](https://www.sachintonte.in/about)** · Technology & AI Innovation Enthusiast · Ganj Basoda, Madhya Pradesh, India · MIT licence

[![Validate](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/actions/workflows/validate.yml)
![Skills](https://img.shields.io/badge/skills-32-blue) ![Agents](https://img.shields.io/badge/agents-15-purple) ![License](https://img.shields.io/badge/license-MIT-green) [![Release](https://img.shields.io/github/v/release/sachintonte100x/sachin-ai-engineering-toolkit)](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/releases) [![Stars](https://img.shields.io/github/stars/sachintonte100x/sachin-ai-engineering-toolkit?style=social)](https://github.com/sachintonte100x/sachin-ai-engineering-toolkit/stargazers)

### See it in action

![Demo: Sachin AI Engineering Toolkit](docs/assets/demo.gif)

*This 24-second demo was made by the toolkit's own `st-video-creator` from a [storyboard](docs/assets/demo-storyboard.json). [Watch the full-quality MP4](docs/assets/demo.mp4).*

| PowerPoint deck (`st-presentation-builder`) | PDF report (`st-pdf-report-builder`) |
|---|---|
| ![12-slide deck generated from a JSON outline](docs/assets/showcase-deck.jpg) | ![PDF report with cover, contents and chart](docs/assets/showcase-pdf-report.jpg) |
| **Word document (`st-word-document-builder`)** | **Excel model (`st-excel-model-builder`)** |
| ![Word report with cover, contents, table, chart and Hindi section](docs/assets/showcase-word.jpg) | ![Excel revenue model with formulas, data bars and chart; audit: 0 issues](docs/assets/showcase-excel.jpg) |

All four were generated from the files in [examples/inputs](examples/inputs) — try them yourself.


---

## Contents

1. [What is this?](#1-what-is-this)
2. [Who is it for and what problems does it solve?](#2-who-is-it-for-and-what-problems-does-it-solve)
3. [Key ideas in 2 minutes: skills, agents, hooks, scripts](#3-key-ideas-in-2-minutes)
4. [Requirements and costs](#4-requirements-and-costs)
5. [Installation (4 ways)](#5-installation)
6. [Quick start: your first 5 minutes](#6-quick-start)
7. [How to use it: 3 ways to call a skill + full slash-command cheat sheet](#7-how-to-use-it)
8. [All 32 skills: purpose, when to use, example, output](#8-all-32-skills)
9. [All 15 agents: purpose and when to use](#9-all-15-agents)
10. [Helper scripts](#10-helper-scripts)
11. [Safety guard and permission rules](#11-safety-guard-and-permission-rules)
12. [Complete workflows (step by step)](#12-complete-workflows)
13. [Connecting your real data (MCP integrations)](#13-connecting-your-real-data)
14. [Which skill should I use? (quick finder)](#14-which-skill-should-i-use)
15. [Tips for best results](#15-tips-for-best-results)
16. [FAQ](#16-faq)
17. [Troubleshooting](#17-troubleshooting)
18. [Repository structure](#18-repository-structure)
19. [Roadmap and status](#19-roadmap-and-status)
20. [Contributing, licence and credits](#20-contributing-licence-and-credits)

---

## 1. What is this?

[Claude Code](https://docs.claude.com/en/docs/claude-code) is Anthropic's AI assistant that works inside your computer: it reads your files, writes code, runs commands, browses documentation and builds things with you.

Out of the box, Claude Code is a smart generalist. **This toolkit gives it professional procedures**, the step-by-step methods that senior engineers, SEO specialists, security analysts, testers and writers actually follow, so the results are:

- **Consistent**: every audit, plan or review follows the same proven checklist.
- **Evidence-based**: findings come with proof (URL, file and line, measured value), not guesses.
- **Safe**: risky actions (deleting, deploying, publishing) always need your approval.
- **Complete**: each task ends with a clear deliverable: a report, code with tests, a plan, a document.

Think of it as hiring a team: a researcher, an architect, a WordPress developer, a Python/AI engineer, an SEO analyst, a marketing-technology engineer, a data analyst, a QA engineer, a security analyst, a DevOps engineer, a content writer, a documentation writer, a document designer, a video producer and a career coach. All of them work inside Claude Code, and you lead them in plain English or Hindi.

## 2. Who is it for and what problems does it solve?

| You are... | The toolkit helps you... |
|---|---|
| A **web agency or freelancer** | Build and maintain WordPress sites, run SEO and security audits, set up GA4/GTM, and write client handover docs faster and to a consistent standard |
| A **developer** | Design architecture, write PHP/Python with tests, review code, debug with root-cause analysis |
| A **business owner** | Understand why your site isn't ranking, track leads properly, check your site is secure |
| A **marketer** | Get answer-ready content, AI-search (ChatGPT, Gemini, AI Overviews) visibility, a correct measurement plan |
| A **student or learner** | See how professionals approach each kind of task; every skill is a readable, step-by-step method |
| A **content creator (English/Hindi)** | Researched, fact-checked articles, Hindi scripts and complete videos made from just a title |
| A **job seeker or student** | ATS-friendly resumes, verified job leads, interview practice, and complete project reports with presentations |
| A **consultant or founder** | Research packs as PDF + Word + Excel + PowerPoint, financial models, pitch decks, technology choices |

Common problems it solves:
- "My website is not showing on Google." → `st-technical-seo-audit`
- "How do I appear in ChatGPT answers?" → `st-aeo-geo`
- "I don't know if my form leads are tracked." → `st-ga4-gtm-engineering`
- "My site is slow." → `st-core-web-vitals`
- "Is my WordPress site hacked or secure?" → `st-wordpress-security`
- "I'm about to make my code public. Are any passwords inside?" → `st-secret-detection`
- "I need a full website built properly, end to end." → `st-orchestrator`
- "Research this project and give me a report, Excel and presentation." → `st-research-deliverables`
- "Make a video on this title." → `st-video-creator`
- "Which tool should we use?" → `st-technology-scout`
- "Improve my resume for this job." → `st-resume-ats`
- "I want a 3D website." → `st-3d-website`

## 3. Key ideas in 2 minutes

| Building block | What it is | Analogy | In this toolkit |
|---|---|---|---|
| **Skill** | A folder with a `SKILL.md` file: an expert procedure Claude loads when your request matches it | An expert's playbook | 32 skills, e.g. `st-technical-seo-audit` |
| **Agent** (subagent) | A separate Claude worker with its own role, tool limits and context window | A specialist team member | 15 agents, e.g. `st-seo-analyst` |
| **Hook** | A script Claude Code runs automatically before certain actions | A safety officer | `guard.py` blocks or questions dangerous commands |
| **Helper script** | A small Python program a skill runs for exact measurements | A measuring instrument | SEO checker, schema checker, secret scanner |
| **Plugin / marketplace** | The package format Claude Code installs from GitHub | An app store listing | Install everything, or one skill at a time |

**How they work together:** you ask for something → Claude picks the matching **skill** → the skill's procedure may run a **helper script** for evidence or hand parts to an **agent** → the **hook** watches every command for danger → you get the deliverable and approve anything risky.

## 4. Requirements and costs

> **Important:** this repository is free, but it is a set of instructions and scripts. It does **not** include Claude access, API credits, or accounts for other services.

| You need | Required? | Why | Cost |
|---|---|---|---|
| **Claude Code** with your own Claude plan (Pro, Max, Team, Enterprise) **or** an Anthropic API key | Yes | Runs the skills and agents | Paid by you to Anthropic: see [claude.com/pricing](https://claude.com/pricing) |
| **Git** | Yes, for installing from GitHub | Downloads the toolkit | Free |
| **Python 3.10+** | Recommended | Helper scripts and safety guard. Without it, skills still work and the guard is skipped | Free |
| Python packages: `pip install -r requirements.txt` | For Word/PDF/Excel/PowerPoint scripts | python-docx, python-pptx, openpyxl, reportlab, pypdf, matplotlib | Free |
| **ffmpeg** | For videos | Renders MP4 (Windows: `winget install Gyan.FFmpeg`) | Free |
| **LibreOffice** | Optional | Page previews and Excel recalculation checks | Free |
| **Node.js** | Optional | 3D sites (React Three Fiber) and 3D model optimisation | Free |
| Voice/image services (e.g. ElevenLabs) | Optional | Studio-quality AI voices for videos | Paid by you; free alternatives included |
| **Git for Windows** (Git Bash) | Windows only, recommended | Lets Claude Code run hook commands | Free |
| Accounts for GitHub, Google Analytics, Search Console, WordPress, hosting… | Optional | Let skills read your real data | Your own accounts; some services are paid |

Your passwords and keys stay on your computer. The toolkit never sends your data anywhere by itself.

## 5. Installation

Choose **one** way.

### Way 1: Whole toolkit (recommended)
Everything: 32 skills, 15 agents and the safety guard. Inside Claude Code type:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-ai-toolkit@sachin-ai-engineering-toolkit
```
Restart Claude Code if it asks. Check with `/plugin`: **st-ai-toolkit** should show as enabled. All commands: see the [slash command cheat sheet](#slash-command-cheat-sheet-all-32-skills).

### Way 2: Only the skills you want
Every skill is also published as its own small plugin with the same name:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-technical-seo-audit@sachin-ai-engineering-toolkit
/plugin install st-hindi-content-writer@sachin-ai-engineering-toolkit
```
Single-skill installs do **not** include agents or the safety guard.

### Way 3: Copy skill folders by hand
```bash
git clone https://github.com/sachintonte100x/sachin-ai-engineering-toolkit.git
cd sachin-ai-engineering-toolkit
```
Then:
| System | Command |
|---|---|
| Windows PowerShell | `.\install\install-skill.ps1 st-technical-seo-audit st-aeo-geo` · all: `.\install\install-skill.ps1 -All` |
| macOS / Linux / Git Bash | `./install/install-skill.sh st-technical-seo-audit st-aeo-geo` · all: `./install/install-skill.sh --all` |
| Only for one project | add `--project` (bash) or `-Project` (PowerShell) to install into that project's `.claude/skills/` |

Agents can be copied the same way: put `plugins/st-ai-toolkit/agents/st-*.md` into `~/.claude/agents/`.

### Way 4: claude.ai or the Claude API
```bash
python tools/package_skills.py st-hindi-content-writer     # creates dist/st-hindi-content-writer.zip
python tools/package_skills.py                              # all skills
```
Upload the zip in claude.ai under **Settings → Capabilities → Skills**, if your plan and organisation allow custom skills, or through the Skills API. Skills that run scripts need code execution.

### Team setup
Commit this to your project's `.claude/settings.json` so every teammate is offered the toolkit:
```json
{
  "extraKnownMarketplaces": {
    "sachin-ai-engineering-toolkit": {
      "source": { "source": "github", "repo": "sachintonte100x/sachin-ai-engineering-toolkit" }
    }
  },
  "enabledPlugins": { "st-ai-toolkit@sachin-ai-engineering-toolkit": true }
}
```

### Update or remove
```
/plugin marketplace update sachin-ai-engineering-toolkit
/plugin uninstall st-ai-toolkit@sachin-ai-engineering-toolkit
```
More detail: [docs/INSTALL.md](docs/INSTALL.md).

## 6. Quick start

1. Open a terminal in any project folder (or an empty folder) and run `claude`.
2. Install the toolkit (Way 1 above).
3. Try these one at a time:
   ```
   What st- skills do you have, and what is each one for?
   Run a technical SEO audit of https://example.com and tell me the top 3 fixes.
   छात्रों के लिए "AI से करियर" पर 300 शब्दों का आसान हिंदी लेख लिखो।
   Scan this folder for passwords or API keys before I publish it.
   ```
4. Watch how each answer follows a structure: summary → findings with evidence → actions → how to verify.

## 7. How to use it

You can use a skill in three ways:

| Way | How | Best for |
|---|---|---|
| **Just ask** (automatic) | Describe what you want in normal words. Claude loads the matching skill by itself | Everyday use |
| **Call it by name** | Type `/st-ai-toolkit:st-technical-seo-audit` (whole toolkit) or `/st-technical-seo-audit:st-technical-seo-audit` (single-skill install), then your request | When you want a specific method for sure |
| **Ask for an agent** | "Use the **st-security-analyst** agent to review wp-content/plugins/my-plugin" | Focused jobs; several agents can work in parallel |

For big, multi-part jobs, start with the orchestrator: *"Plan and build … use st-orchestrator."*


### Slash command cheat sheet (all 32 skills)

Type the command, then your request on the same line. Example: `/st-ai-toolkit:st-video-creator Make a 60-second Reel on UPI safety`.

- **Whole toolkit installed** (Way 1): use the command in the first column.
- **Single skill installed** (Way 2): the command is `/<skill>:<skill>`, e.g. `/st-video-creator:st-video-creator`.
- **Copied into `~/.claude/skills`** (Way 3): just `/<skill>`, e.g. `/st-video-creator`.
- Type `/st-` in Claude Code to see the list with autocomplete. You never *have* to type a command: describing the task in plain words loads the right skill automatically.

**🧭 Orchestration**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-orchestrator` | Plan and run a big multi-part job | Build a WordPress site for a coaching institute with SEO, GA4 and tests |

**🔎 Research & technology**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-deep-research` | Sourced, verified research | Compare WhatsApp Business API providers in India with pricing |
| `/st-ai-toolkit:st-technology-scout` | Choose the right tool/technology | Best CRM for a 10-person agency, budget ₹5,000/month |

**🛠️ Software engineering**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-software-architecture` | Architecture and technical plan | Design a Digital City platform for 20,000 users |
| `/st-ai-toolkit:st-php-engineering` | Modern, secure PHP | Upgrade this mysql_query script to PHP 8 with PDO |
| `/st-ai-toolkit:st-python-engineering` | Python scripts and services | Script to check which client sites are down |
| `/st-ai-toolkit:st-code-review` | Find real bugs before release | Review wp-content/plugins/my-plugin |

**🌐 Websites**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-wordpress-engineering` | WordPress themes, plugins, maintenance | Plugin for a Courses post type with fees |
| `/st-ai-toolkit:st-3d-website` | 3D / WebGL websites | 3D portfolio site that loads fast on Android |

**📈 SEO, AEO & GEO**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-technical-seo-audit` | Technical and on-page SEO audit | Audit https://example.com and give top 3 fixes |
| `/st-ai-toolkit:st-aeo-geo` | Visibility in ChatGPT / AI Overviews | How visible are we in ChatGPT for 'web designer Bhopal'? |
| `/st-ai-toolkit:st-schema-engineering` | Structured data (JSON-LD) | Add LocalBusiness schema without duplicating Yoast |
| `/st-ai-toolkit:st-core-web-vitals` | Speed: LCP, INP, CLS | Mobile PageSpeed is 35, find the causes |

**🤖 AI & marketing technology**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-ai-app-engineering` | Chatbots, RAG, AI features with evals | Chatbot answering from our PDFs in Hindi and English |
| `/st-ai-toolkit:st-ga4-gtm-engineering` | GA4 + GTM tracking | Track form, WhatsApp and phone-click leads |

**✅ Quality & 🔐 security**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-qa-automation` | Automated tests (Playwright etc.) | Tests for the contact form on staging |
| `/st-ai-toolkit:st-bug-investigation` | Root-cause debugging | Site shows 'critical error' after plugin update |
| `/st-ai-toolkit:st-wordpress-security` | WordPress/PHP security audit | Security audit before client handover |
| `/st-ai-toolkit:st-secret-detection` | Find leaked passwords/API keys | Scan this repo before I make it public |

**📄 Documents (Word, PDF, Excel, PowerPoint)**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-research-deliverables` | Research pack in every format | Research EV charging in MP: PDF, Word, Excel and 12 slides |
| `/st-ai-toolkit:st-word-document-builder` | Professional Word documents | Representation letter to the Collector as a Word file |
| `/st-ai-toolkit:st-pdf-report-builder` | PDF reports + merge/split/protect | Designed PDF of our audit; merge with brief.pdf |
| `/st-ai-toolkit:st-excel-model-builder` | Excel models, trackers, dashboards | 12-month revenue model with GST and break-even |
| `/st-ai-toolkit:st-presentation-builder` | PowerPoint decks | 10-slide pitch deck with speaker notes |

**🎬 Video & ✍️ content**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-video-creator` | Video from just a title | Make a video: 5 AI tools every small business should know |
| `/st-ai-toolkit:st-blog-writer` | Researched English articles | 1,500-word post: website cost in India |
| `/st-ai-toolkit:st-hindi-content-writer` | Natural Hindi content and scripts | छात्रों के लिए 'AI से करियर' पर हिंदी लेख |

**💼 Career**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-resume-ats` | ATS resume, cover letter, LinkedIn | Improve my resume for this job description |
| `/st-ai-toolkit:st-job-search` | Verified job search + tracker | Web developer jobs in Bhopal posted this week |
| `/st-ai-toolkit:st-interview-coach` | Interview prep and mock interviews | Mock HR interview for Monday |

**📚 Documentation & toolkit**

| Command | What it does | Example request |
|---|---|---|
| `/st-ai-toolkit:st-technical-documentation` | READMEs, guides, handovers | README and client handover for this project |
| `/st-ai-toolkit:st-skill-builder` | Create new st- skills | Add st-n8n-automation from the roadmap |

### Install a single skill (one command each)

```
/plugin install st-3d-website@sachin-ai-engineering-toolkit
/plugin install st-aeo-geo@sachin-ai-engineering-toolkit
/plugin install st-ai-app-engineering@sachin-ai-engineering-toolkit
/plugin install st-blog-writer@sachin-ai-engineering-toolkit
/plugin install st-bug-investigation@sachin-ai-engineering-toolkit
/plugin install st-code-review@sachin-ai-engineering-toolkit
/plugin install st-core-web-vitals@sachin-ai-engineering-toolkit
/plugin install st-deep-research@sachin-ai-engineering-toolkit
/plugin install st-excel-model-builder@sachin-ai-engineering-toolkit
/plugin install st-ga4-gtm-engineering@sachin-ai-engineering-toolkit
/plugin install st-hindi-content-writer@sachin-ai-engineering-toolkit
/plugin install st-interview-coach@sachin-ai-engineering-toolkit
/plugin install st-job-search@sachin-ai-engineering-toolkit
/plugin install st-orchestrator@sachin-ai-engineering-toolkit
/plugin install st-pdf-report-builder@sachin-ai-engineering-toolkit
/plugin install st-php-engineering@sachin-ai-engineering-toolkit
/plugin install st-presentation-builder@sachin-ai-engineering-toolkit
/plugin install st-python-engineering@sachin-ai-engineering-toolkit
/plugin install st-qa-automation@sachin-ai-engineering-toolkit
/plugin install st-research-deliverables@sachin-ai-engineering-toolkit
/plugin install st-resume-ats@sachin-ai-engineering-toolkit
/plugin install st-schema-engineering@sachin-ai-engineering-toolkit
/plugin install st-secret-detection@sachin-ai-engineering-toolkit
/plugin install st-skill-builder@sachin-ai-engineering-toolkit
/plugin install st-software-architecture@sachin-ai-engineering-toolkit
/plugin install st-technical-documentation@sachin-ai-engineering-toolkit
/plugin install st-technical-seo-audit@sachin-ai-engineering-toolkit
/plugin install st-technology-scout@sachin-ai-engineering-toolkit
/plugin install st-video-creator@sachin-ai-engineering-toolkit
/plugin install st-word-document-builder@sachin-ai-engineering-toolkit
/plugin install st-wordpress-engineering@sachin-ai-engineering-toolkit
/plugin install st-wordpress-security@sachin-ai-engineering-toolkit
```

### Agents

Agents are not slash commands; ask for them by name in your message, e.g. `Use the st-media-producer agent to make a Reel from this script`. With the whole toolkit installed their full names are `st-ai-toolkit:<agent>`; `/agents` shows the agents Claude Code has loaded.

### Useful Claude Code commands

| Command | Use |
|---|---|
| `/plugin` | Open the plugin manager: installed plugins, marketplaces, errors |
| `/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit` | Add this toolkit's marketplace (once) |
| `/plugin install st-ai-toolkit@sachin-ai-engineering-toolkit` | Install everything |
| `/plugin marketplace update sachin-ai-engineering-toolkit` | Get the latest version of the toolkit |
| `/plugin uninstall st-ai-toolkit@sachin-ai-engineering-toolkit` | Remove the toolkit |
| `/agents` | See and manage subagents |
| `/help` | All Claude Code commands |

---

## 8. All 32 skills

Each skill below shows its **purpose**, **when to use it**, an **example prompt** and **what you get**. Every skill also contains quality standards, safety rules, error handling and a verification step. Open any `SKILL.md` to read the full method.

### 🧭 Orchestration

#### `st-orchestrator`: team lead for big jobs
- **Purpose:** turns a large or multi-discipline request into a phased plan (research → plan → build → test → verify), picks the fewest skills and agents needed, runs them, resolves conflicting advice and delivers one combined result.
- **Use when:** the job spans several areas, e.g. "build a website with SEO, tracking and tests", "audit everything about my site", "research, plan and build an MVP".
- **Example:** `Plan and build a 5-page WordPress site for a coaching institute in Bhopal with local SEO, GA4 lead tracking and tests. Work locally; ask before anything goes live.`
- **You get:** goal and assumptions, phased plan with owners, results per phase with evidence, conflicts resolved, status (implemented/tested/verified), open issues, next step.

### 🔎 Research

#### `st-deep-research`: sourced, verified research
- **Purpose:** researches any topic across multiple sources, prefers official and primary sources, verifies important claims twice, looks for counter-evidence, and separates facts from assumptions.
- **Use when:** comparing tools or vendors, checking "what's current", fact-checking a draft, preparing a decision or proposal.
- **Example:** `Compare the top 5 WhatsApp Business API providers for Indian small businesses: pricing, setup time, limits. Cite sources.`
- **You get:** bottom line with confidence level, key findings with dated sources, comparison table, conflicts and uncertainties, source list (only pages actually opened).

### 🛠️ Software engineering

#### `st-software-architecture`: from idea to technical plan
- **Purpose:** converts business requirements into an architecture: options compared, chosen design, diagram, data model, API, security, hosting, milestones, risks and decision records (ADRs).
- **Use when:** starting a new app, portal, SaaS or API; choosing a tech stack; planning a big refactor; turning business needs into technical requirements.
- **Example:** `Design the architecture for a "Digital City" platform listing local shops, services and jobs for a small city. 20,000 users in year one, low budget.`
- **You get:** requirements, 2–3 options in a table, Mermaid diagram, data model, API outline, security and operations plan, milestone plan, risks, ADRs.

#### `st-php-engineering`: modern, secure PHP
- **Purpose:** writes and refactors PHP with strict types, prepared SQL, output escaping, Composer and PHPUnit; safely upgrades old PHP code.
- **Use when:** plain PHP apps, APIs, scripts, XAMPP/LAMP projects, upgrading PHP 5/7 code to PHP 8.
- **Example:** `This old script uses mysql_query. Upgrade it to work on PHP 8 with PDO and add tests.`
- **You get:** summary, changed files, code, tests run with results (or an honest "not tested"), follow-ups.

#### `st-python-engineering`: reliable Python scripts and services
- **Purpose:** builds Python CLIs, automations, data processing and backends that work on Windows, Mac and Linux, with tests and safe defaults (dry-run for anything destructive).
- **Use when:** automating a manual task, processing CSV/Excel/files, API clients, small services.
- **Example:** `Write a Python script that checks which client websites in sites.csv are down or have SSL expiring within 30 days.`
- **You get:** code, run commands, pytest tests with results, limitations.

#### `st-code-review`: catch real bugs before they ship
- **Purpose:** reviews code for correctness, security (OWASP Top 10), data safety, performance, maintainability and tests; every finding has a location, failure scenario and fix.
- **Use when:** before merging a PR, before handing a project to a client, inheriting someone else's code.
- **Example:** `Review the plugin in wp-content/plugins/my-plugin before release.`
- **You get:** verdict, findings table (severity, file:line, issue, failure scenario, fix), questions, review coverage.

### 🌐 WordPress

#### `st-wordpress-engineering`: WordPress done the WordPress way
- **Purpose:** builds themes, child themes, block themes, plugins, custom post types, blocks, REST endpoints and WooCommerce customisations using WordPress APIs, nonces, capability checks, sanitising and escaping. Also covers a monthly maintenance checklist.
- **Use when:** any WordPress development, maintenance, migration or troubleshooting.
- **Example:** `Create a plugin that adds a "Courses" post type with fee, duration and batch timing fields, plus a shortcode to list them.`
- **You get:** summary, file paths, code, activation and test steps, rollback plan. Live-site changes wait for your approval and a backup.

### 📈 SEO, AEO and GEO

#### `st-technical-seo-audit`: why your site isn't ranking or indexed
- **Purpose:** audits crawlability, indexability, robots.txt, sitemaps, redirects, canonicals, titles, meta descriptions, headings, images, internal links, mobile and HTTPS, using the bundled `seo_audit.py` script for measured evidence.
- **Use when:** a page isn't on Google, before or after a launch or migration, on-page review, client SEO audit.
- **Example:** `Technical SEO audit of https://www.example.com. Priority pages: /, /services/, /contact/. Market: India.`
- **You get:** executive summary, issues by priority with evidence, verified findings vs hypotheses, fix examples, validation steps.

#### `st-aeo-geo`: visibility in AI answers
- **Purpose:** improves how your brand is found, quoted and cited by Google AI Overviews/AI Mode, ChatGPT search, Perplexity, Gemini, Copilot and voice assistants. Covers AI crawler rules, answer-ready content, entity clarity and third-party signals, and labels each tactic as documented or unproven.
- **Use when:** "How do I show up in ChatGPT?", "Do I need llms.txt?", AI-search visibility audits.
- **Example:** `How visible is my agency in ChatGPT and Google AI Overviews for "website development company in Bhopal"? Compare with two competitors.`
- **You get:** visibility baseline table, AI-crawler access review, content gaps, entity and schema fixes, off-site opportunities, 30/60/90-day plan.

#### `st-schema-engineering`: structured data that validates
- **Purpose:** designs, writes and fixes schema.org JSON-LD (Organization, LocalBusiness, Person, Article, Product, Service, Breadcrumb, Event, Course, Video, JobPosting) as one connected graph, using the bundled `extract_schema.py` checker.
- **Use when:** adding schema, fixing Search Console structured-data errors, supporting AEO/GEO.
- **Example:** `Add LocalBusiness and Service schema to my agency site without duplicating what Yoast already outputs.`
- **You get:** current-state table, proposed JSON-LD per template, CMS implementation notes, validation steps.

#### `st-core-web-vitals`: make the site fast
- **Purpose:** diagnoses and fixes LCP, INP and CLS using real-user (field) and lab data, with WordPress-specific fixes.
- **Use when:** low PageSpeed score, "Poor" Core Web Vitals in Search Console, slow site complaints.
- **Example:** `My WordPress site scores 35 on mobile PageSpeed. Find the causes and give fixes I can test on staging.`
- **You get:** field and lab numbers separately, LCP element / long tasks / layout-shift sources, prioritised fixes per metric, re-measurement plan.

### 🤖 AI applications

#### `st-ai-app-engineering`: LLM apps that are measured, not guessed
- **Purpose:** designs and builds chatbots, document Q&A (RAG), extraction/classification pipelines and tool-using agents. Builds an evaluation set first, picks the simplest design that passes, then measures accuracy, latency and monthly cost.
- **Use when:** any app that calls Claude, Gemini, OpenAI or open models; fixing a chatbot that makes things up.
- **Example:** `Build a chatbot that answers from our 3 service brochures (PDF) in Hindi and English, never invents prices, under ₹5,000/month.`
- **You get:** architecture, model comparison, prompts and retrieval design, evaluation results by version, cost estimate with assumptions, risks and guardrails.

### 📊 Marketing technology

#### `st-ga4-gtm-engineering`: tracking you can trust
- **Purpose:** plans, implements, audits and debugs GA4 and Google Tag Manager: measurement plan, dataLayer events, key events (conversions), ecommerce, Consent Mode v2, cross-domain, UTM rules. Keeps personal data out of analytics.
- **Use when:** new tracking setup, form/WhatsApp/call tracking, "numbers don't match", GTM container audit, consent questions.
- **Example:** `Set up GA4 and GTM to track contact form success, WhatsApp clicks, phone clicks and brochure downloads.`
- **You get:** measurement plan, dataLayer code, GTM tag/trigger/variable list, GA4 settings checklist, QA table, open issues.

### ✅ Quality assurance

#### `st-qa-automation`: tests that protect what matters
- **Purpose:** plans and writes unit, API and end-to-end (Playwright) tests for the journeys that matter most (forms, checkout, booking, login), plus a CI workflow.
- **Use when:** "write tests", pre-launch QA, regression protection after a bug fix.
- **Example:** `Write Playwright tests for the contact form and booking flow on https://staging.example.com.`
- **You get:** test plan, test files, run results, coverage gaps.

#### `st-bug-investigation`: find the real cause
- **Purpose:** systematic debugging: reproduce → check recent changes → test hypotheses one at a time → explain the root cause → minimal fix → regression test.
- **Use when:** errors, white screens, failing builds, "it stopped working after the update", pasted stack traces.
- **Example:** `After updating plugins, my site shows "There has been a critical error". Investigate.`
- **You get:** reproduction steps, root cause with evidence, fix, regression test, prevention advice.

### 🔐 Security

#### `st-wordpress-security`: audit, harden, recover
- **Purpose:** defensive security for WordPress and PHP sites you own: component inventory against vulnerability databases, configuration and access review, custom-code checks (SQL injection, XSS, CSRF), malware indicators, hardening and incident response.
- **Use when:** before launch or handover, suspected hack, hardening wp-config and .htaccess.
- **Example:** `Security audit of my WordPress site before handover. I own it; use WP-CLI on staging.`
- **You get:** risk summary, findings with evidence and fixes, component inventory, hardening plan, verification steps.

#### `st-secret-detection`: no leaked passwords or API keys
- **Purpose:** finds credentials in files, diffs and git history with the bundled `scan_secrets.py` (redacted output), then guides removal **and key rotation**.
- **Use when:** before making a repo public, before commits, client handovers, "I think I pushed my API key".
- **Example:** `I'm about to make this repo public. Scan files and git history for secrets.`
- **You get:** findings by severity, real vs false positives, rotation checklist, prevention changes.

### ✍️ Content

#### `st-blog-writer`: researched, human-sounding articles
- **Purpose:** English blogs, guides and case studies: search-intent research, outline, draft without filler, fact-check, on-page SEO (title, meta, slug, links, alt text).
- **Use when:** blog posts, SEO articles, case studies, thought-leadership pieces.
- **Example:** `Write a 1,500-word post: "How much does a website cost in India in 2027?" for small business owners, with sources.`
- **You get:** title, meta description, slug, article, link and image suggestions, sources, fact-check notes.

#### `st-hindi-content-writer`: natural Hindi, not machine translation
- **Purpose:** writes everyday Hindi (Devanagari) and Hinglish content: articles, explainers, website copy, social posts, student-motivation pieces and **video voiceover scripts** with scene timing. Facts are checked against official sources.
- **Use when:** content for Hindi-speaking audiences, Hindi versions of English pages, YouTube/Reels scripts.
- **Example:** `छात्रों के लिए "डिजिटल करियर के 7 रास्ते" पर 90 सेकंड की हिंदी वॉइसओवर स्क्रिप्ट लिखो। अंत में "Created by Sachin Tonte" जोड़ें।`
- **You get:** Hindi title and content (or scene-by-scene script), meta description and slug for web, sources, credit line.

### 📚 Documentation and growth

#### `st-technical-documentation`: docs that are true
- **Purpose:** READMEs, install/user guides, architecture docs, API docs, runbooks, ADRs, changelogs and **client handover packs**, written from the actual code, with commands tested.
- **Use when:** documenting a project, handing a website to a client, writing a runbook.
- **Example:** `Write the README and a client handover document for this website project.`
- **You get:** the document in Markdown, plus a list of anything that could not be verified.

#### `st-skill-builder`: grow the toolkit
- **Purpose:** creates new `st-` skills (or improves existing ones) using the toolkit's template, registry, test scenarios and validator, so the toolkit can keep growing without placeholder skills.
- **Use when:** adding a skill from the roadmap, turning your own repeated process into a skill, fixing a skill that doesn't trigger.
- **Example:** `Use st-skill-builder to add st-n8n-automation from the roadmap.`
- **You get:** new skill files, test scenarios, registry and changelog updates, validator results.

### 🔭 Technology scouting

#### `st-technology-scout`: find the right technology
- **Purpose:** finds and compares tools, SaaS, frameworks, libraries, APIs, AI models and platforms for your need, with a weighted scorecard, 1- and 3-year cost (INR/USD), open-source health checks (`repo_health.py`), risks, exit plan, proof-of-concept plan and an optional tech radar (adopt/trial/assess/hold).
- **Use when:** "Which tool should we use?", "alternatives to X", "latest technology for Y", build-or-buy decisions, choosing a CRM/CMS/LMS/AI model/hosting.
- **Example:** `What is the best CRM for a 10-person agency in India? Budget ₹5,000/month. Must integrate with WhatsApp and GA4.`
- **You get:** bottom line, candidates table, scorecard with arithmetic, TCO table, recommendation and runner-up, risks, POC plan, dated sources.

### 📄 Documents and office deliverables (Word, PDF, Excel, PowerPoint)

#### `st-research-deliverables`: one research project, every format
- **Purpose:** researches a project or topic in depth and delivers a consistent pack: **PDF report, editable Word report, Excel data book/model, PowerPoint deck, one-page brief** and optional Hindi version, all built from one verified source of truth, with a consistency check so numbers match everywhere.
- **Use when:** project reports (college, startup, CSR, government proposals), market or feasibility studies, technology evaluations, client audits needing a report and a deck.
- **Example:** `Research rooftop solar adoption in Madhya Pradesh and give me a PDF report, Word file, Excel data sheet and a 12-slide presentation.`
- **You get:** a project folder (brief, sources, master content, data, outputs) and all files, plus key findings, confidence and limitations.

#### `st-word-document-builder`: professional Word documents
- **Purpose:** reports, proposals, quotations, business plans, government representations, SOPs, manuals, research papers and resumes as polished .docx: cover page, table of contents, styled headings, tables with shaded headers, charts, callouts, headers/footers, "Page X of Y", company templates and correct **Hindi fonts**. Built with `md_to_docx.py`, checked page by page with `preview_office.py`.
- **Use when:** anything the user will edit, print, sign or submit as Word.
- **Example:** `Write a formal representation letter to the District Collector about a Digital City pilot, as a Word file, in English and Hindi.`
- **You get:** the .docx (and PDF if asked), page count, and a list of `[[TO FILL]]` placeholders.

#### `st-pdf-report-builder`: designed PDF reports + every PDF task
- **Purpose:** print-ready PDF reports (branded cover, clickable contents, bookmarks, numbered headings, charts from data, tables, callouts) with `build_pdf_report.py`, and a complete PDF toolkit with `pdf_tools.py`: **info, merge, split, burst, rotate, watermark, page numbers, password protection (AES-256), compression, metadata, text and table extraction, scanned-PDF detection.**
- **Use when:** final reports, audit reports, e-books, monthly client reports; combining, splitting, protecting or extracting from PDFs.
- **Example:** `Create a designed PDF of our SEO audit with charts, then merge it with the client brief and add page numbers.`
- **You get:** PDF files with clear names, page count and size, and the Markdown source to regenerate.

#### `st-excel-model-builder`: formula-driven Excel that can be trusted
- **Purpose:** financial models (revenue, P&L, cash flow, GST, EMI, break-even), budgets, pricing calculators, project trackers, research data books and KPI dashboards: Inputs/Calc/Outputs/Checks sheets, blue-input convention, Excel Tables, named ranges, validation dropdowns, conditional formatting and native charts (`build_xlsx.py`). Then `xlsx_audit.py --recalc` finds **#REF!/#DIV/0! errors, hard-coded numbers in formulas, broken copy-downs, volatile functions and external links**.
- **Use when:** any spreadsheet model, tracker or dashboard; checking someone's workbook.
- **Example:** `Build a 12-month revenue model for my agency: retainers, client growth, GST, team costs, break-even, with a dashboard.`
- **You get:** the .xlsx, an audit with 0 critical issues, and a "how to use" note listing input cells.

#### `st-presentation-builder`: story-driven PowerPoint decks
- **Purpose:** pitch decks, proposals, research and training presentations, committee briefings: storyline of action titles, consistent theme, 13 slide types (title, agenda, section, bullets, two-column, stats, editable native charts, table, image, quote, timeline, closing…), speaker notes, slide numbers (`build_pptx.py`), then a rendered contact sheet to check every slide (`preview_office.py`).
- **Use when:** any presentation or slide deck.
- **Example:** `Create a 12-slide investor pitch deck for my Digital City startup with traction chart and the ask.`
- **You get:** the .pptx, a preview contact sheet, the outline with speaker notes, and placeholders to replace.

### 🧊 3D websites

#### `st-3d-website`: impressive and still fast
- **Purpose:** 3D and immersive websites with Three.js, React Three Fiber + drei, GSAP scroll animation, Spline and `<model-viewer>` (AR product viewers): HTML-first content for SEO, a ready **starter page** (`assets/starter/index.html`), 3D model inspection and optimisation (`glb_inspect.py` + gltf-transform: Draco/Meshopt, WebP/KTX2), mobile performance budgets, reduced-motion and WebGL fallbacks, WordPress embedding.
- **Use when:** 3D portfolios and personal brand sites, product viewers, scroll storytelling, slow 3D sites.
- **Example:** `Build a premium 3D personal-brand website with a scroll-animated hero, about, work and contact sections. Must load fast on Android phones.`
- **You get:** the project, optimised models, README with run/deploy steps, and a performance report (payload, LCP, FPS).

### 💼 Career and jobs

#### `st-resume-ats`: resumes that pass ATS and impress humans
- **Purpose:** ATS-friendly resumes/CVs, cover letters and LinkedIn profiles tailored to a job description, with `ats_match.py` scoring (matched and missing keywords, sections, contact details, numbers in bullets, risky formatting) before and after. Fresher and experienced formats; India and international styles.
- **Use when:** new resume, rewrite, tailoring for a job, cover letter, LinkedIn profile.
- **Example:** `Improve my resume for this Digital Marketing Executive job (JD attached). I'm a BBA fresher with one internship.`
- **You get:** .docx + PDF resume, before/after ATS score, cover letter and LinkedIn text if asked, numbers marked `[[confirm]]`. Never invents experience.

#### `st-job-search`: smart and safe job hunting
- **Purpose:** finds and verifies jobs, internships, freelance work and **government vacancies (official sites only)**, scores fit, researches companies and salaries, plans referrals, drafts outreach for you to send, tracks applications (`assets/job-tracker.csv`) and **warns about job scams**.
- **Use when:** looking for a job/internship/clients, checking if an offer is real, salary negotiation.
- **Example:** `Find SEO and digital marketing jobs in Bhopal and Indore posted this week and rank them by fit to my resume.`
- **You get:** a verified, ranked job table, application plan with referral messages, tracker file, salary range with sources, scam warnings.

#### `st-interview-coach`: walk in prepared
- **Purpose:** company/role research brief, likely questions (HR, behavioural, technical, case, government/PSU panel), STAR story bank from your real experience, mock interviews with scored feedback (English or Hindi), questions to ask, day-of checklist and thank-you note.
- **Use when:** an interview is coming, you want mock practice, or need help with a specific question.
- **Example:** `I have an interview for a WordPress developer role on Monday. Prepare me and run a mock interview.`
- **You get:** brief, question map, STAR stories, answer drafts in your words, mock scorecard, checklist.

### 🎬 Video and media

#### `st-video-creator`: just write a title, get a video
- **Purpose:** a complete video studio: from a **title** it chooses the type, language and format, writes the script with a 3-second hook, builds a storyboard, prepares the voiceover (your own recordings, an AI voice, or captions-only), and renders the MP4 with animated text, **coloured captions**, brand line, disclaimer footer, background music auto-ducked under the voice, photo/video backgrounds with motion, progress bar, plus **SRT captions, YouTube chapters and a thumbnail** (`render_video.py`, `make_voiceover.py`). Hindi captions render correctly.
- **16 video types:** explainer · YouTube Shorts / Instagram Reels · Hindi info video · top-N list · motivational/quote · product/service promo · tutorial/how-to · news-style update · slideshow/photo story · data story · event invitation · lesson/class · testimonial (real only) · announcement · presentation-to-video · podcast audiogram. Formats 16:9, 9:16, 1:1, 4:5.
- **Use when:** any video request: "make a video on…", Reels/Shorts, WhatsApp status, class lessons, promos.
- **Example:** `Make a 60-second Hindi Reel: "डिजिटल पेमेंट में धोखाधड़ी से कैसे बचें" with my own voice recordings.`
- **You get:** MP4 + SRT + chapters + thumbnail, plus title, description, hashtags and the asset licence list.

---

## 9. All 15 agents

Agents are specialist workers. Each has its own role, a limited set of tools, restrictions on risky actions and a duty to verify its work. Ask for one by name, or let `st-orchestrator` delegate.

| Agent | Purpose | Use it for | Main skills | Not allowed without your approval |
|---|---|---|---|---|
| `st-research-analyst` | Find what is true now, with sources | Research, comparisons, fact-checks, market scans | st-deep-research | Logging in, submitting forms (never) |
| `st-software-architect` | Simple, robust designs and code reviews | Architecture, stack choice, requirements, big reviews | st-software-architecture, st-code-review | Provisioning, deploying, migrations |
| `st-wordpress-engineer` | PHP and WordPress implementation | Themes, plugins, WooCommerce, WP-CLI, PHP upgrades | st-wordpress-engineering, st-php-engineering | Live-site changes, plugin updates, DB imports |
| `st-ai-engineer` | Python and AI systems | Scripts, automations, chatbots, RAG, evaluations | st-python-engineering, st-ai-app-engineering | Paid API batch runs, sending personal data to models |
| `st-seo-analyst` | Search and AI-search visibility | SEO audits, schema, speed, AEO/GEO | st-technical-seo-audit, st-schema-engineering, st-core-web-vitals, st-aeo-geo | Changing robots.txt, redirects, live templates |
| `st-martech-engineer` | Measurement you can trust | GA4, GTM, dataLayer, consent, UTMs, CRM hand-offs | st-ga4-gtm-engineering | Publishing GTM versions, changing GA4 settings |
| `st-data-analyst` | Numbers computed with code | CSV/Excel/SQL analysis, KPIs, dashboard design | (method built into the agent) | Database writes |
| `st-qa-engineer` | Protect critical journeys | Test plans, Playwright tests, regression, debugging | st-qa-automation, st-bug-investigation | Tests that submit real forms or orders on production |
| `st-security-analyst` | Defensive security | Audits, hardening, secure code review, leaked keys | st-wordpress-security, st-secret-detection, st-code-review | Live changes, key rotation, history rewrites |
| `st-devops-engineer` | Build, deploy, observe, recover | Hosting plans, Docker, CI/CD, DNS/SSL, backups, monitoring | (method built into the agent) | Deploying, DNS changes, deleting resources |
| `st-content-researcher` | Accurate, original content | Blogs, website copy, Hindi content, scripts, fact-checks | st-blog-writer, st-hindi-content-writer | Publishing to any CMS or social account |
| `st-docs-engineer` | Documentation and toolkit upkeep | READMEs, guides, handovers, new st- skills | st-technical-documentation, st-skill-builder | Publishing docs or pushing to remote repos |
| `st-document-designer` | Polished office deliverables | Word, PDF, Excel, PowerPoint, research packs | st-word-document-builder, st-pdf-report-builder, st-excel-model-builder, st-presentation-builder, st-research-deliverables | Emailing/uploading documents, overwriting originals |
| `st-media-producer` | Videos from a title | Shorts, Reels, explainers, Hindi videos, captions, thumbnails | st-video-creator | Spending paid credits, uploading/publishing |
| `st-career-coach` | Honest, effective job search | Resumes, LinkedIn, job search, interviews, salary | st-resume-ats, st-job-search, st-interview-coach | Submitting applications or sending messages |

**Example of parallel agents:**
```
Use st-research-analyst and st-seo-analyst in parallel: research our 3 competitors' services pages and audit our homepage. Then combine the results.
```

## 10. Helper scripts

Python programs that give the skills exact measurements or build the actual files. The SEO, schema, secret, 3D, ATS and repo-health scripts need nothing extra; the document scripts need `pip install -r requirements.txt`; the video scripts need ffmpeg. Run any of them yourself with `--help`.

| Script | Purpose | Example |
|---|---|---|
| `st-technical-seo-audit/scripts/seo_audit.py` | Checks one page: status, redirects, HTTPS, noindex, canonical, title, description, H1, viewport, lang, images without alt, links, Open Graph, JSON-LD, word count, plus robots.txt and sitemaps | `python plugins/st-ai-toolkit/skills/st-technical-seo-audit/scripts/seo_audit.py https://example.com --format md` |
| `st-schema-engineering/scripts/extract_schema.py` | Extracts JSON-LD (including `@graph`) and checks required and recommended properties for common types | `python plugins/st-ai-toolkit/skills/st-schema-engineering/scripts/extract_schema.py https://example.com --format md` |
| `st-secret-detection/scripts/scan_secrets.py` | Finds API keys, tokens, private keys and hard-coded passwords; output is redacted | `python plugins/st-ai-toolkit/skills/st-secret-detection/scripts/scan_secrets.py .` |
| `st-word-document-builder/scripts/md_to_docx.py` | Markdown → designed Word document (cover, TOC, tables, images, callouts, Hindi fonts, page X of Y) | `python …/md_to_docx.py report.md -o report.docx --toc` |
| `st-pdf-report-builder/scripts/build_pdf_report.py` | Markdown → designed PDF report with TOC, bookmarks and charts | `python …/build_pdf_report.py report.md -o report.pdf --number-headings` |
| `st-pdf-report-builder/scripts/pdf_tools.py` | info, merge, split, burst, rotate, watermark, number, text/tables, protect, compress, meta | `python …/pdf_tools.py merge a.pdf b.pdf -o all.pdf` |
| `st-excel-model-builder/scripts/build_xlsx.py` | JSON spec → Excel model (tables, formulas, named ranges, validation, charts) | `python …/build_xlsx.py model.json -o model.xlsx` |
| `st-excel-model-builder/scripts/xlsx_audit.py` | Recalculates and audits a workbook for errors and hard-coded numbers | `python …/xlsx_audit.py model.xlsx --recalc` |
| `st-presentation-builder/scripts/build_pptx.py` | JSON outline → designed PowerPoint with native charts and notes | `python …/build_pptx.py deck.json -o deck.pptx` |
| `st-presentation-builder/scripts/preview_office.py` | Renders pptx/docx/xlsx/pdf pages to PNG + contact sheet | `python …/preview_office.py deck.pptx` |
| `st-video-creator/scripts/render_video.py` | Storyboard JSON → MP4 + SRT + chapters + thumbnail | `python …/render_video.py storyboard.json --preview` |
| `st-video-creator/scripts/make_voiceover.py` | Attach your recordings or a TTS voice to every scene | `python …/make_voiceover.py storyboard.json --recordings recordings/` |
| `st-3d-website/scripts/glb_inspect.py` | 3D model size, triangles, textures, compression verdict + fix commands | `python …/glb_inspect.py model.glb` |
| `st-resume-ats/scripts/ats_match.py` | Resume vs job description: keyword match, sections, impact, format risks | `python …/ats_match.py resume.docx job.txt` |
| `st-technology-scout/scripts/repo_health.py` | GitHub project health: activity, releases, licence, verdict | `python …/repo_health.py mrdoob/three.js` |

Useful options: `--html saved-page.html` (offline, for sites that block bots), `--format json`, `--stdin` (e.g. `git diff --cached | python …/scan_secrets.py --stdin`). See real sample outputs in [examples/](examples/).

## 11. Safety guard and permission rules

### Permission classes (followed by every skill and agent)
| Class | Meaning | Examples | Rule |
|---|---|---|---|
| **A** | Read-only | research, analysis, audits | Goes ahead |
| **B** | Reversible local changes | editing local files, writing tests | Goes ahead and reports what changed |
| **C** | Sensitive | configuration, databases, integrations, credentials | **Asks you first** |
| **D** | Destructive or production | deleting data, deploying, publishing, changing access | **Asks you first, every time** |

### The automatic guard (`guard.py`, whole-toolkit install)
Runs before every command and file write:

| Action | Examples |
|---|---|
| 🛑 **Blocked** | `rm -rf /` or home folder, fork bombs, formatting disks, writing API keys/tokens/private keys/DB passwords into code files |
| ✋ **Asks you** | `git push --force`, `git reset --hard`, `git clean -f`, history rewrites, `DROP`/`TRUNCATE`, `DELETE` without `WHERE`, `wp db reset/drop/import`, `wp search-replace` without `--dry-run`, deleting WP plugins/themes, `curl … \| sh`, `chmod 777`, `terraform destroy`, `kubectl delete`, `docker system prune`, publishing packages, any recursive force delete |
| ✅ **Allowed** | Normal work: reading, editing, tests, `git status`, `git push`, `php -l`, `npm test`… |

Secrets belong in a `.env` file (gitignored), so the guard allows writing them there. The guard is a safety net, not a sandbox. Keep using Claude Code's own permission prompts. Turn it off for one session with the environment variable `ST_GUARD_DISABLE=1`. Full policy: [SECURITY.md](SECURITY.md).

## 12. Complete workflows

### A. Build a business website (WordPress)
```
Build a 5-page WordPress website for <business> in <city>: Home, About, Services, Blog, Contact.
Needs: fast, mobile-friendly, contact form, WhatsApp button, GA4 tracking, local SEO.
Hosting: Hostinger shared. Work locally in C:\xampp\htdocs\<site> first.
```
Steps the toolkit follows: **st-orchestrator** plans → **st-software-architecture** (structure, plugins, hosting) → **st-wordpress-engineering** (theme/plugin) → **st-ga4-gtm-engineering** (tracking) → **st-technical-seo-audit** + **st-schema-engineering** (SEO) → **st-core-web-vitals** (speed) → **st-qa-automation** (tests) → **st-wordpress-security** (hardening) → **st-technical-documentation** (client handover). Going live waits for your approval.

### B. Full website audit for a client
```
Audit https://www.client.com: technical SEO, AI-search visibility, speed, security (passive, I have permission) and tracking. One prioritised report.
```
You get one combined report, ranked by business impact, with evidence for every finding. Use [templates/audit-report-template.md](templates/audit-report-template.md) for the layout.

### C. AI chatbot or AI product
```
Plan and build an MVP chatbot that answers customer questions from our PDFs in Hindi and English. Budget ₹5,000/month.
```
**st-ai-app-engineering** creates test questions first, chooses the simplest working design, measures accuracy and cost, then builds.

### D. Lead tracking setup
```
Create a measurement plan and GTM setup for form, WhatsApp and phone-click leads. We get some visitors from Europe.
```

### E. Safe release of code to GitHub
```
I want to make this project public. Scan for secrets, write a README, review the code for security issues.
```
Uses **st-secret-detection**, **st-technical-documentation** and **st-code-review**.

### F. Content engine (English + Hindi)
```
Research and write a blog post "Website maintenance cost in India", then a 60-second Hindi voiceover version for Reels.
```

### G. Research project pack (PDF + Word + Excel + PowerPoint)
```
Research "EV charging opportunities in Madhya Pradesh". I need a PDF report, an editable Word version, an Excel sheet with all data and a 12-slide presentation for the committee.
```
**st-research-deliverables** researches with sources, writes one master content file and data folder, builds every format with the document skills, checks numbers are identical in all files, and previews every page.

### H. Video from just a title
```
Make a video: "5 AI tools every small business should know". Vertical for Reels, English, captions-only for now.
```
**st-video-creator** picks the format, writes the hook and script, builds the storyboard, renders a preview, then the final MP4 with captions, chapters, thumbnail, description and hashtags. Add your voice later with `make_voiceover.py --recordings`.

### I. Job hunt, start to offer
```
I'm a BCA graduate in Bhopal looking for web developer jobs. Improve my resume, find 10 good openings, and prepare me for interviews.
```
**st-resume-ats** (ATS score before/after) → **st-job-search** (verified, ranked jobs, tracker, referral messages, scam checks) → **st-interview-coach** (brief, STAR stories, mock interview).

More: [docs/USER-GUIDE.md](docs/USER-GUIDE.md) · ready-to-paste prompts: [examples/prompts.md](examples/prompts.md).

## 13. Connecting your real data

Skills work without integrations, but are stronger with your real data through MCP servers (connectors for Claude Code). Connect **read-only** first.

| Service | Option (checked December 2026) | Official? |
|---|---|---|
| GitHub | github/github-mcp-server | Yes |
| Google Analytics 4 | googleanalytics/google-analytics-mcp (read-only) | Yes |
| WordPress | WordPress MCP Adapter plugin | Yes |
| Browser testing | microsoft/playwright-mcp | Yes |
| n8n | built-in MCP nodes | Yes |
| Jira/Confluence | Atlassian remote MCP server | Yes |
| Google Search Console | community servers only, or CSV export | No |
| Google Tag Manager | no official server; export container JSON | — |

Setup commands, security checklist and test steps: [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md).

## 14. Which skill should I use?

| I want to… | Use |
|---|---|
| Do a big job with many parts | `st-orchestrator` |
| Research or compare something | `st-deep-research` |
| Plan an app/portal/SaaS | `st-software-architecture` |
| Write or fix PHP | `st-php-engineering` |
| Write or fix Python | `st-python-engineering` |
| Review code | `st-code-review` |
| Build or maintain WordPress | `st-wordpress-engineering` |
| Fix Google ranking/indexing | `st-technical-seo-audit` |
| Appear in ChatGPT/AI answers | `st-aeo-geo` |
| Add or fix schema markup | `st-schema-engineering` |
| Make the site faster | `st-core-web-vitals` |
| Build a chatbot or AI feature | `st-ai-app-engineering` |
| Set up or fix GA4/GTM | `st-ga4-gtm-engineering` |
| Write automated tests | `st-qa-automation` |
| Find out why something broke | `st-bug-investigation` |
| Secure or clean a WordPress site | `st-wordpress-security` |
| Check for leaked passwords/keys | `st-secret-detection` |
| Write a README/guide/handover | `st-technical-documentation` |
| Write an English blog post | `st-blog-writer` |
| Write Hindi content or scripts | `st-hindi-content-writer` |
| Add a new skill to the toolkit | `st-skill-builder` |
| Choose a tool or technology | `st-technology-scout` |
| Get a research project as PDF + Word + Excel + PPT | `st-research-deliverables` |
| Make a Word document | `st-word-document-builder` |
| Make a PDF report / merge, split, protect PDFs | `st-pdf-report-builder` |
| Build an Excel model, tracker or dashboard | `st-excel-model-builder` |
| Make a PowerPoint presentation | `st-presentation-builder` |
| Build a 3D website | `st-3d-website` |
| Improve my resume or LinkedIn | `st-resume-ats` |
| Find jobs safely | `st-job-search` |
| Prepare for an interview | `st-interview-coach` |
| Make a video from a title | `st-video-creator` |

## 15. Tips for best results

1. **Say the outcome and constraints**: budget, deadline, hosting, audience, language.
2. **Give the real inputs**: URLs, file paths, error messages, exports. Skills prefer evidence to guesses.
3. **Name the environment**: "work on staging", "local only", "this is production".
4. **Ask for the format** you need: "one-page summary for my client", "table", "in Hindi".
5. **Approve risky steps consciously**: read what Claude asks before saying yes.
6. **Let it verify**: allow it to run tests and scripts; ask "what did you verify?".
7. **Record what worked** in `tests/skill-tests/` so the toolkit keeps improving.

## 16. FAQ

**Is it free?** Yes, the toolkit is MIT-licensed. You pay only for your own Claude plan or API usage and any paid services you connect.

**Does it work without coding knowledge?** Yes. You talk in plain language. Some tasks (running a local site, installing Python) need basic computer skills, and the skills explain the steps.

**Does it work in Hindi?** Yes. You can ask in Hindi, and `st-hindi-content-writer` produces natural Hindi content.

**Will it change my live website by itself?** No. Live-site, deployment, publishing and deletion actions are class D: Claude must ask you every time, and the guard blocks or questions the most dangerous commands.

**Does it send my data anywhere?** The toolkit itself doesn't. Claude processes your requests under Anthropic's terms, and any MCP service you connect handles data under its own terms.

**Can I use only one skill?** Yes. Use Way 2 or Way 3 of the installation.

**Can it really make a video from just a title?** Yes: it writes the script, builds the storyboard and renders the MP4 with captions using ffmpeg. For a natural voice, record each scene yourself or use an AI voice service; otherwise it makes a captions-only video.

**Do I need Microsoft Office?** No. The scripts create real .docx, .xlsx, .pptx and PDF files; open them in Microsoft Office, LibreOffice, Google Docs/Sheets/Slides or WPS.

**Can I use it on claude.ai instead of Claude Code?** Yes, for skills: package them (Way 4) and upload where your plan allows. Agents and hooks are Claude Code features.

**Are all 154 roadmap capabilities ready?** No. 32 skills are implemented and cover 49 capabilities fully and 26 partly. The rest are on the roadmap, honestly marked as planned. See [docs/STATUS.md](docs/STATUS.md).

**Can I change the skills for my company?** Yes. Fork the repo and edit the `SKILL.md` files, or use `st-skill-builder`. Keep client-confidential details out of public forks.

## 17. Troubleshooting

| Problem | Solution |
|---|---|
| A skill doesn't load automatically | Call it by name (`/st-ai-toolkit:<skill>`), use words from its description, check `/plugin` → Errors |
| `/plugin` can't find the marketplace | Check spelling: `sachintonte100x/sachin-ai-engineering-toolkit`; check your internet connection; update Claude Code |
| "Python 3 not found; safety hook skipped" | Install Python 3.10+ and tick "Add python.exe to PATH" on Windows, then restart Claude Code |
| Hook errors on Windows | Install Git for Windows, restart Claude Code |
| SEO script gets 403/429 | The site blocks bots. Save the page (Ctrl+S) and run with `--html page.html` |
| The guard blocks something you really need | Read its message. For secrets, use a `.env` file. For a confirmed false positive, add `st-secret-scan: ignore` on that line. Or run that session with `ST_GUARD_DISABLE=1` |
| PowerShell won't run the install script | Run `Set-ExecutionPolicy -Scope Process Bypass` in that window first |
| "python-docx / openpyxl / python-pptx / reportlab is required" | `pip install -r requirements.txt` |
| Video: "ffmpeg not found" | Install ffmpeg (Windows: `winget install Gyan.FFmpeg`) and restart the terminal |
| Video shows boxes instead of Hindi | Set `"font": "Nirmala UI"` in the storyboard theme, or put a Devanagari font in `fonts/` and set `"fonts_dir": "fonts"` |
| Word contents page is empty | In Word press Ctrl+A then F9 to update fields |

## 18. Repository structure

```
sachin-ai-engineering-toolkit/
├── README.md                     ← this guide
├── .claude-plugin/marketplace.json   install catalogue: whole toolkit + every single skill (generated)
├── plugins/st-ai-toolkit/        the plugin
│   ├── skills/st-*/              32 skills: SKILL.md + references/ + scripts/ + assets/
│   ├── agents/st-*.md            15 agents
│   ├── hooks/hooks.json          safety guard configuration
│   └── scripts/guard.py          safety guard logic
├── registry/                     18 departments + 154-capability roadmap (CSV)
├── docs/                         INSTALL, USER-GUIDE, ARCHITECTURE, INTEGRATIONS, ROADMAP, STATUS
├── templates/                    skill, agent, project CLAUDE.md, audit report, optional lint hooks
├── examples/                     ready prompts + real sample outputs
├── tests/                        unit tests + per-skill test scenarios
├── tools/                        validate.py, build.py, package_skills.py
├── requirements.txt              optional Python packages for the document/video scripts
├── install/                      copy-install scripts (PowerShell and bash)
├── SECURITY.md · CONTRIBUTING.md · CHANGELOG.md · LICENSE · CLAUDE.md
```

## 19. Roadmap and status

- **Now (v0.2):** 32 skills implemented and validated; 15 helper scripts and the guard unit-tested (40 tests); CI on Windows and Linux.
- **Next:** run every skill's test scenarios and record results (→ "tested"), then use the skills on real projects (→ "verified").
- **Coming skills:** social creatives & thumbnails, career roadmap, JavaScript, databases, accessibility, internal linking, keyword research, n8n automation, release validation, dependency audit, SQL analytics, Looker Studio, Docker, CI/CD, MVP builder.

Status meanings: planned → in-development → implemented → tested → verified. Nothing is marked tested or verified without evidence. Live dashboard: [docs/STATUS.md](docs/STATUS.md) · plan: [docs/ROADMAP.md](docs/ROADMAP.md).

## 20. Contributing, licence and credits

**Contribute:** bug reports, test results, Hindi improvements and new `st-` skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then before a pull request run:
```bash
python tools/build.py && python tools/validate.py && python -m unittest discover -s tests
```

**Security issues:** please report privately; see [SECURITY.md](SECURITY.md).

**Licence:** [MIT](LICENSE) © 2026 Sachin Tonte. Free to use, modify and share, including commercially, with the copyright notice kept.

**Disclaimer:** independent community project, not affiliated with or endorsed by Anthropic. Claude and Claude Code are Anthropic products. Google, WordPress, GitHub and other names belong to their owners. Always review AI-generated work before using it in production.

---

**Created by [Sachin Tonte](https://www.sachintonte.in/about)**: building technology and AI capability from Ganj Basoda, Madhya Pradesh, for India and the world. If this toolkit helps you, ⭐ star the repo and share it.
