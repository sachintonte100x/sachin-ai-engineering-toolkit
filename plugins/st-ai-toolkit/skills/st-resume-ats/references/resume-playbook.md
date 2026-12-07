# Resume playbook

## Bullet formula
**Action verb + task + method/tool + measurable result (+ context)**
- Weak: "Responsible for website maintenance."
- Strong: "Maintained 18 WordPress client sites with 99.9% uptime, cutting average page load from 4.1 s to 1.8 s through caching and image optimisation."

## Action verbs by area
- Build: built, developed, engineered, launched, shipped, automated
- Improve: increased, reduced, optimised, accelerated, streamlined
- Lead: led, mentored, coordinated, managed, trained
- Analyse: analysed, audited, forecasted, measured, identified
- Sell/serve: won, negotiated, retained, onboarded, resolved

## Where to find numbers
Traffic, leads, conversion %, revenue/₹ saved, time saved (hours/week), number of users/clients/projects, ranking positions, uptime, bug count, test coverage, NPS/ratings, team size, budget managed.

## Markdown template (convert with md_to_docx.py)
No front matter, so no cover page: the name is the first heading.
```markdown
# FIRSTNAME LASTNAME
Role Title · City, India · +91 00000 00000 · email@example.com · linkedin.com/in/you · portfolio.com

## Summary
Role with N years in X and Y. Known for Z. Looking to deliver W for <company>.

## Skills
**Technical:** … · **Tools:** … · **Languages:** English, Hindi

## Experience
### Job Title — Company, City (Mon YYYY – Present)
- Achievement with number
- Achievement with number

## Projects
### Project name — link
- What, how, result

## Education
**Degree**, Institution, Year — CGPA/percentage (if strong)

## Certifications
- Name — Issuer (Year)
```
Build: `python md_to_docx.py resume.md -o Firstname-Lastname-Role.docx --size 10.5 --accent 1F2937`, then export PDF from Word or `soffice --headless --convert-to pdf`.

## LinkedIn
- Headline: "Digital Marketing Executive | SEO · GA4 · Google Ads | Helping local businesses get more leads"
- About: 3 short paragraphs — who you help and how, proof (2–3 numbers), what you're looking for + keywords.
- Experience: same impact bullets; add media (project screenshots, case studies).
- Skills: top 3 pinned = the JD's most important skills.

## India-specific notes
- Freshers: include internships, final-year project, certifications (NPTEL, Google, Microsoft), hackathons, NSS/NCC leadership.
- Government jobs: follow the exact prescribed format/form; don't send a creative resume.
- Mention notice period and current location/relocation willingness when relevant.
