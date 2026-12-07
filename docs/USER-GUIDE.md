# User guide

## How the pieces work together
- **Skills** are expert procedures. Claude loads one when your request matches its description, or when you call it with `/st-ai-toolkit:<skill>`.
- **Agents** are specialist workers with their own context and tool limits. Claude (or `st-orchestrator`) delegates to them for focused jobs.
- **st-orchestrator** plans big, multi-discipline requests and decides which skills and agents to use — using as few as possible.
- **The hook** watches risky commands and secret writes.

Tip: describe the *outcome* you want and your constraints. Skills ask for missing essentials; they don't need special syntax.

## Workflow 1 — Website development
```
Build a 5-page WordPress website for <business> in <city>. Pages: Home, About, Services, Blog, Contact.
Hosting: Hostinger shared. Needs: fast, mobile-friendly, contact form, WhatsApp button, GA4 tracking, local SEO.
Work locally in C:\xampp\htdocs\<site> first.
```
What happens: st-orchestrator → st-software-architecture (plan) → st-wordpress-engineering (theme/plugin) → st-ga4-gtm-engineering (tracking) → st-technical-seo-audit + st-schema-engineering (SEO) → st-qa-automation (tests) → st-technical-documentation (handover). Anything touching the live site waits for your approval.

## Workflow 2 — Website SEO intelligence
```
Audit https://www.example.com. Priority pages: /, /services/, /contact/, /blog/sample-post/.
Market: India, English + Hindi. Goal: more enquiry form leads.
```
You get a prioritised report with evidence, verified findings vs hypotheses, fixes and validation steps. Add `and check our AI search visibility` to include st-aeo-geo.

## Workflow 3 — AI application development
```
I want a WhatsApp/website chatbot that answers questions from our 3 service brochures (PDF) in Hindi and English.
Budget: under ₹5,000/month. Must not invent prices.
```
st-ai-app-engineering builds an evaluation set first, picks the simplest design that passes, and reports accuracy, latency and monthly cost.

## Workflow 4 — Marketing technology
```
Set up GA4 and GTM for example.com. Track: contact form success, WhatsApp clicks, phone clicks, brochure downloads.
We get some visitors from Europe.
```
You get a measurement plan, dataLayer code, GTM configuration, Consent Mode v2 guidance and a QA checklist. Publishing a GTM version needs your approval.

## Workflow 5 — Quality assurance
```
Create a test plan and Playwright tests for the booking flow on https://staging.example.com.
```

## Workflow 6 — Security before handover or going public
```
Before I hand this WordPress site to the client, run a security audit and scan the theme and plugin code for secrets.
```

## Workflow 7 — Content
```
Write a 1,200-word blog post: "Website maintenance cost in India (2027)". Audience: small business owners. Include a CTA for our monthly plans.
छात्रों के लिए "डिजिटल करियर के 7 रास्ते" पर 90 सेकंड की हिंदी वॉइसओवर स्क्रिप्ट लिखो। अंत में "Created by Sachin Tonte" जोड़ें।
```

## Using agents directly
```
Use the st-security-analyst agent to review the plugin in wp-content/plugins/my-plugin.
Use st-research-analyst and st-seo-analyst in parallel: research competitors and audit our homepage.
```

## Helper scripts
| Script | What it does | Example |
|---|---|---|
| `seo_audit.py` | Page-level technical/on-page SEO check + robots.txt + sitemaps | `python …/st-technical-seo-audit/scripts/seo_audit.py https://example.com --format md` |
| `extract_schema.py` | Extract and pre-check JSON-LD | `python …/st-schema-engineering/scripts/extract_schema.py --html page.html --format md` |
| `scan_secrets.py` | Find likely credentials (redacted output) | `git diff --cached \| python …/st-secret-detection/scripts/scan_secrets.py --stdin` |

## Recording results
When a skill works (or fails) on a real task, add a row to its file in `tests/skill-tests/`. That evidence is what moves a capability to `tested`/`verified` in the registry.
