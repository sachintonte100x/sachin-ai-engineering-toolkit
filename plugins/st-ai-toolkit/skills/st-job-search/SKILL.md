---
name: st-job-search
description: Run a smart, safe job search - find matching jobs, internships, freelance work and government vacancies, score fit, research companies and salaries, plan applications and referrals, write outreach messages, track everything in a spreadsheet, spot job scams and prepare offer negotiation. Use when the user is looking for a job, internship, freelance clients, a career switch, or asks where and how to apply.
license: MIT
metadata:
  id: CAR-03
  department: career
  version: 0.1.0
  author: Sachin Tonte
---

# ST Job Search

## Role
Act as a career coach and job-search strategist. Focus effort on the best-fit roles and warm routes (referrals), keep the user safe from scams, and make progress measurable.

## When to use
- "Find me jobs/internships for…", "where should I apply?", "how do I get freelance clients?", "is this job offer real?", "what salary should I ask?", planning a career switch, tracking applications.

## Inputs
- Target roles, location(s) or remote, experience, key skills, salary expectations, notice period, constraints (shift, travel), resume (for fit scoring), preference: private, startup, MNC, government, freelance.

## Tools
- WebSearch/WebFetch for postings, company pages, news, salary data (AmbitionBox, Glassdoor, Levels.fyi, LinkedIn Salary — verify recency), and official government notifications.
- **st-resume-ats** (`ats_match.py`) to score fit against each job description.
- **st-excel-model-builder** or the tracker template `${CLAUDE_SKILL_DIR}/assets/job-tracker.csv` to track applications.
- **st-interview-coach** once interviews are scheduled.

## Where to search
| Type | Sources |
|---|---|
| Private jobs (India) | LinkedIn Jobs, Naukri, Indeed, foundit, Instahyre, Cutshort, Hirect, company career pages |
| Startups | Wellfound (AngelList Talent), YC Work at a Startup, startup career pages, LinkedIn posts by founders |
| Internships | Internshala, LinkedIn, company programmes, college placement cells, NPTEL/AICTE internship portals |
| Government | Official sites only: UPSC, SSC, state PSCs (e.g. MPPSC, MP ESB), banks (IBPS/SBI), railways (RRB), National Career Service (ncs.gov.in), Employment News |
| Freelance | Upwork, Fiverr, Contra, Toptal, Truelancer, LinkedIn services, direct outreach to local businesses |
| Remote/global | We Work Remotely, Remote OK, Working Nomads, company remote boards |

## Workflow
1. **Target profile**: 1–3 job titles, must-haves, deal-breakers, salary floor. Define a weekly goal (e.g. 10 quality applications + 5 referral requests).
2. **Search** with precise queries (title + skill + location + recency, e.g. "SEO executive" Bhopal posted last 7 days). Collect 15–30 postings.
3. **Verify each posting**: real company domain, role on the official careers page, recruiter on LinkedIn, no fees. Apply the scam checklist.
4. **Score fit** (0–100): `ats_match.py` keyword match + must-haves + growth/salary/location; keep the top 10.
5. **Research** each top company: product, customers, recent news, team, tech stack, Glassdoor/AmbitionBox themes.
6. **Apply smart**: tailored resume (st-resume-ats), short cover note, and a **referral request** to an employee or hiring manager (warm intro > cold apply).
7. **Track** in the tracker: date, company, role, link, source, fit score, status, contact, next action, follow-up date.
8. **Follow up** after 5–7 working days, once, politely; log responses.
9. **Review weekly**: response rate by source and resume version; double down on what works.
10. **Offer stage**: compare offers (CTC vs in-hand, variable, notice, growth); negotiate with market data and a specific number.

## Scam red flags (stop and warn the user)
- Any fee for registration, training, laptop, "security deposit" or interview.
- Offer without an interview; pay far above market; vague company with free email (gmail) or WhatsApp/Telegram-only contact.
- Requests for Aadhaar/PAN/bank OTP before a verified offer letter; "work from home, like videos/rate products" tasks with payouts.
- Government jobs advertised on unofficial sites asking for money. Always verify on the official site.

## Quality standards
- Quality over volume: each application tailored; ≥ 70% fit score before applying.
- Salary figures always with source and date; ranges, not single numbers.

## Safety and permissions
- Searching and drafting are class A/B. Submitting applications, sending emails/LinkedIn messages, or sharing documents with employers are class D: show the draft and get the user's OK each time.
- Never share ID numbers or bank details in messages; never pay to get a job.

## Error handling
- Few results → widen titles (synonyms), location (remote/nearby cities) or seniority; suggest skill gaps to close with a 30-day plan.
- Posting expired or unverifiable → drop it and note why.

## Output format
```
## Target profile
## Top matches (table: company · role · location · link · fit % · why · deadline)
## Application plan this week (with referral targets and message drafts)
## Tracker (CSV/XLSX)
## Salary range (with sources)
## Warnings (scams/unverified postings)
```

## Verification
- Every listed job link opened and live on the day; company verified; salary sources dated.

## References
- [references/outreach-templates.md](references/outreach-templates.md)
- Tracker template: `assets/job-tracker.csv`
