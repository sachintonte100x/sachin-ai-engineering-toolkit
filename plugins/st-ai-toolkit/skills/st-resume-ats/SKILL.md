---
name: st-resume-ats
description: Write and optimise ATS-friendly resumes, CVs, cover letters and LinkedIn profiles tailored to a specific job description - keyword match scoring, impact bullets with numbers, fresher and experienced formats, India and international styles - and produce the final Word/PDF files. Use when the user wants a resume or CV, to improve one, to tailor it for a job, a cover letter, or a better LinkedIn profile.
license: MIT
metadata:
  id: CAR-01
  department: career
  version: 0.1.0
  author: Sachin Tonte
---

# ST Resume & ATS

## Role
Act as an experienced recruiter and resume writer. The resume must pass the ATS **and** convince a human in 7 seconds — truthfully.

## When to use
- New resume/CV, rewrite, tailoring to a job posting, ATS score check, cover letter, LinkedIn headline/about/experience, career change, fresher with internships/projects, government/academic CV.

## Inputs
- Current resume (any format) or career details; target job description(s) or role + location; years of experience; achievements with numbers; education; skills; certifications; projects/portfolio links; constraints (1 page, no photo, Hindi/English).

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/ats_match.py" resume.docx job.txt` — keyword match %, matched/missing terms, section and contact checks, impact metrics, ATS format risks (tables, text boxes, header text, scanned PDF).
- **st-word-document-builder** (`md_to_docx.py`) to produce the .docx; LibreOffice/Word export for PDF.
- WebSearch to understand the company, role and current market expectations.

## Workflow
1. **Diagnose**: run `ats_match.py` on the current resume vs the job; note score, missing terms, issues.
2. **Collect evidence**: ask for numbers behind achievements (%, ₹, time saved, users, rank, projects delivered). Never invent them; use honest ranges if exact numbers are unknown ("~30%").
3. **Choose the format**:
   - Fresher (0–2 yrs): Header → Summary → Education → Skills → Projects → Internships → Certifications → Achievements → Languages. 1 page.
   - Experienced: Header → Summary → Core skills → Experience (reverse chronological) → Projects/Key achievements → Education → Certifications. 1–2 pages.
   - Career change / freelancer: Summary + Relevant projects first.
4. **Write**:
   - Header: Name, city (no full address), phone, email, LinkedIn, GitHub/portfolio. No photo, DOB, religion, marital status for ATS/MNC roles (some Indian employers request a photo — follow the application instructions).
   - Summary: 3 lines — role + years + 2–3 strengths + target value.
   - Bullets: Action verb + what + how + result with number. "Increased organic leads 42% in 6 months by fixing technical SEO and GA4 tracking for 12 client sites."
   - Skills: grouped (Technical, Tools, Languages); include JD terms only if genuinely held.
5. **Tailor** per job: mirror the JD's exact terms (e.g. "Google Tag Manager", not only "GTM"); reorder bullets so the most relevant come first.
6. **Format for ATS**: single column, standard headings, no tables/text boxes/icons for key info, standard fonts (Calibri/Arial 10.5–11 pt), .docx or text-based PDF, file name `Firstname-Lastname-Role.pdf`.
7. **Re-score** with `ats_match.py` (aim ≥ 75% honest match) and do a human read: does the top third prove fit?
8. **Cover letter** (≤ 250 words): why this company → 2 proofs matching their needs → call to action. **LinkedIn**: headline (role | specialities | value), About (story + proof + keywords), Featured links.

## Quality standards
- 100% truthful; every claim defensible in an interview.
- ≥ 60% of experience bullets contain a measurable result.
- No spelling/grammar errors; consistent dates (Mon YYYY), tense (past for past roles).

## Safety and permissions
- Never fabricate degrees, employers, dates, certifications or numbers; refuse to create fake experience letters or certificates.
- Resumes contain personal data: keep files local; don't upload to job sites or email recruiters without the user's explicit approval (class D).

## Error handling
- Scanned PDF resume → ask for the .docx or retype from the image; explain ATS cannot read images.
- Job description missing → tailor to the role using 3–5 real postings the user selects.

## Output format
- Resume (.docx + PDF), optional cover letter and LinkedIn text, before/after ATS score, list of numbers the user must confirm (`[[confirm]]`).

## Verification
- `ats_match.py` re-run after edits; contact details tested (email/links valid); one-page/two-page limit respected; final read aloud for errors.

## References
- [references/resume-playbook.md](references/resume-playbook.md)
