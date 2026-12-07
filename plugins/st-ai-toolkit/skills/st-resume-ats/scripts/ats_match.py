#!/usr/bin/env python3
"""st-resume-ats: compare a resume with a job description the way an ATS (and a recruiter) would.

Reports
  * keyword match score: skills/tools/terms from the job description found / missing in the resume
  * section check: contact, summary, experience, education, skills, projects, certifications
  * evidence: bullets with numbers (impact), action verbs, first-person pronouns, very long bullets
  * format risks for .docx: tables, text boxes, images, headers/footers holding contact details
  * length (words, estimated pages) and contact details found (email, phone, LinkedIn, GitHub, portfolio)

Reads .txt, .md, .docx (python-docx) and .pdf (pypdf). Standard library otherwise.
Usage:  python ats_match.py resume.docx job.txt [--json]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter

STOP = set("""a about above after again all also am an and any are as at be been being below between both but by can could
did do does doing down during each etc few for from further had has have having he her here hers him his how i if in into is it
its just me more most must my no nor not now of off on once only or other our ours out over own per plus same shall she should so
some such than that the their them then there these they this those through to too under until up us very was we well were what
when where which while who whom why will with within without would you your yours role job candidate candidates position team
teams work working ability able strong excellent good great experience experienced years year required requirements preferred
responsibilities responsible including include includes using use used new across ensure etc looking join company knowledge
skills skill understanding level plus based related relevant must-have nice-to-have day days week weeks month months""".split())

KNOWN = set("""python java javascript typescript php c# c++ go golang rust kotlin swift sql mysql postgresql mongodb redis
html css sass tailwind react next.js vue angular node.js express django flask fastapi laravel wordpress woocommerce drupal
shopify magento aws azure gcp docker kubernetes terraform linux git github gitlab ci/cd jenkins rest graphql api apis
microservices agile scrum jira figma photoshop illustrator canva excel tableau ga4 gtm seo sem aeo geo ppc hubspot
salesforce zoho crm erp sap tally gst accounting nlp llm rag langchain tensorflow pytorch pandas numpy statistics etl
selenium playwright cypress jest pytest owasp networking communication leadership sales negotiation operations logistics
recruitment payroll powerpoint autocad solidworks android ios flutter firebase ui/ux wireframing prototyping copywriting
hindi english marathi""".split())
MULTI = ["machine learning", "deep learning", "generative ai", "prompt engineering", "data analysis", "data analytics",
         "data visualization", "google analytics", "google tag manager", "google ads", "meta ads", "content marketing",
         "email marketing", "power bi", "looker studio", "project management", "product management", "stakeholder management",
         "customer service", "supply chain", "penetration testing", "manual testing", "automation testing", "react native",
         "video editing", "premiere pro", "after effects", "davinci resolve", "ms office", "keyword research", "social media",
         "seo audits", "technical seo", "local seo", "lead generation", "google search console", "microsoft excel"]
ACTION = set("""achieved built created delivered designed developed drove enabled engineered established expanded generated grew
implemented improved increased launched led managed migrated optimised optimized automated reduced resolved saved scaled
shipped streamlined trained mentored negotiated won analysed analyzed coordinated organised organized planned published""".split())
SECTIONS = {"contact": r"(@|\+?\d[\d\s-]{8,})", "summary": r"\b(summary|profile|objective|about me)\b",
            "experience": r"\b(experience|employment|work history|internship)\b", "education": r"\b(education|qualification|degree)\b",
            "skills": r"\b(skills|technical skills|core competencies|tools)\b", "projects": r"\b(projects?)\b",
            "certifications": r"\b(certifications?|certificates?|courses?)\b"}


def read_text(path: str) -> tuple[str, dict]:
    ext = os.path.splitext(path)[1].lower()
    risks: dict = {}
    if ext == ".docx":
        try:
            import docx
        except ImportError:
            raise SystemExit("python-docx needed for .docx: pip install python-docx")
        d = docx.Document(path)
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text for c in row.cells))
        xml = d.element.xml
        risks = {"tables": len(d.tables), "text_boxes": xml.count("<w:txbxContent"), "images": xml.count("<pic:pic"),
                 "header_footer_text": any(p.text.strip() for s in d.sections for p in list(s.header.paragraphs) + list(s.footer.paragraphs))}
        return "\n".join(parts), risks
    if ext == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            raise SystemExit("pypdf needed for .pdf: pip install pypdf")
        r = PdfReader(path)
        text = "\n".join(p.extract_text() or "" for p in r.pages)
        risks = {"pages": len(r.pages), "no_text_layer": not text.strip()}
        return text, risks
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read(), risks


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower().replace("’", "'"))


def extract_terms(jd: str) -> list[str]:
    t = norm(jd)
    terms = set()
    for m in MULTI:
        if m in t:
            terms.add(m)
    tokens = re.findall(r"[a-z][a-z0-9+#./-]*[a-z0-9+#]|[a-z]", t)
    for tok in tokens:
        if tok in KNOWN:
            terms.add(tok)
    # repeated meaningful words and bigrams from the JD
    words = [w for w in tokens if w not in STOP and len(w) > 2]
    counts = Counter(words)
    for w, c in counts.items():
        if c >= 3 and not w.isdigit():
            terms.add(w)
    bigrams = Counter(zip(words, words[1:]))
    for (a, b), c in bigrams.items():
        if c >= 2:
            terms.add(f"{a} {b}")
    # capitalised tool names in the original text (e.g. HubSpot, Figma)
    for m in re.findall(r"\b([A-Z][a-zA-Z0-9]+(?:\.[a-z]+)?)\b", jd):
        low = m.lower()
        if low not in STOP and len(low) > 2 and (low in KNOWN or re.search(r"[A-Z].*[A-Z]", m[1:] or "")):
            terms.add(low)
    # drop single words that only appear as part of a selected multi-word term ("google" inside "google ads")
    multi = [m for m in terms if " " in m]
    final = set()
    for term in terms:
        if " " not in term and term not in KNOWN and any(term in m.split() for m in multi):
            continue
        final.add(term)
    return sorted(final, key=lambda x: (-len(x.split()), x))


def contains(resume: str, term: str) -> bool:
    variants = {term, term.replace(".", ""), term.replace(" ", ""), term.replace("-", " ")}
    if term.endswith("s"):
        variants.add(term[:-1])
    else:
        variants.add(term + "s")
    return any(re.search(r"(?<![a-z0-9])" + re.escape(v) + r"(?![a-z0-9])", resume) for v in variants if v)


def analyse(resume_path: str, jd_path: str) -> dict:
    resume_raw, risks = read_text(resume_path)
    jd_raw, _ = read_text(jd_path)
    resume = norm(resume_raw)
    terms = extract_terms(jd_raw)
    matched = [t for t in terms if contains(resume, t)]
    missing = [t for t in terms if t not in matched]
    score = round(100 * len(matched) / len(terms)) if terms else 0
    lines = [ln.strip() for ln in resume_raw.splitlines() if ln.strip()]
    bullets = [ln for ln in lines if re.match(r"^([•\-*–●▪]|\d+\.)\s*", ln) or (len(ln.split()) > 6 and ln[0].isupper())]
    with_numbers = [b for b in bullets if re.search(r"\d", b)]
    first_words = [re.sub(r"^([•\-*–●▪]|\d+\.)\s*", "", b).split(" ")[0].lower().strip(",.") for b in bullets]
    words = len(resume.split())
    contact = {
        "email": bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", resume_raw)),
        "phone": bool(re.search(r"(\+?\d[\d\s-]{8,}\d)", resume_raw)),
        "linkedin": "linkedin.com" in resume,
        "github": "github.com" in resume,
        "portfolio": bool(re.search(r"https?://(?!.*(linkedin|github))", resume)),
    }
    sections = {k: bool(re.search(v, resume)) for k, v in SECTIONS.items()}
    issues = []
    if score < 60:
        issues.append(f"Keyword match {score}%: add the missing terms you genuinely have (skills section + evidence in bullets).")
    for k in ("experience", "education", "skills"):
        if not sections[k]:
            issues.append(f"No clear '{k.title()}' heading: use standard section names ATS systems recognise.")
    if not contact["email"] or not contact["phone"]:
        issues.append("Email and phone must be in the main body text, not only in a header/footer or image.")
    if bullets and len(with_numbers) / len(bullets) < 0.35:
        issues.append(f"Only {len(with_numbers)} of {len(bullets)} bullets show numbers: add measurable impact (%, ₹, time saved, users).")
    pron = len(re.findall(r"\b(i|me|my)\b", resume))
    if pron > 3:
        issues.append(f"{pron} first-person pronouns: start bullets with action verbs instead of 'I'.")
    long_b = [b for b in bullets if len(b.split()) > 35]
    if long_b:
        issues.append(f"{len(long_b)} bullets over 35 words: keep bullets to 1-2 lines.")
    if words > 900:
        issues.append(f"{words} words (~{words // 450 + 1} pages): trim to 1 page (fresher) or 2 pages (experienced).")
    if risks.get("tables") or risks.get("text_boxes"):
        issues.append("Tables/text boxes found: some ATS read them out of order; prefer a single-column layout.")
    if risks.get("header_footer_text"):
        issues.append("Text in the header/footer: some ATS ignore it; repeat contact details in the body.")
    if risks.get("no_text_layer"):
        issues.append("PDF has no selectable text (scanned/image): ATS cannot read it. Export from Word/Docs instead.")
    return {
        "score": score, "terms_checked": len(terms), "matched": matched, "missing": missing,
        "sections": sections, "contact": contact, "words": words, "bullets": len(bullets),
        "bullets_with_numbers": len(with_numbers),
        "action_verb_starts": sum(1 for w in first_words if w in ACTION),
        "format_risks": risks, "issues": issues,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resume"); ap.add_argument("job_description"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = analyse(a.resume, a.job_description)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False)); return 0
    print(f"ATS keyword match: {r['score']}%  ({len(r['matched'])}/{r['terms_checked']} terms)")
    print("Matched:", ", ".join(r["matched"]) or "-")
    print("Missing:", ", ".join(r["missing"]) or "-")
    print("Sections:", ", ".join(f"{k}{'✓' if v else '✗'}" for k, v in r["sections"].items()))
    print("Contact:", ", ".join(f"{k}{'✓' if v else '✗'}" for k, v in r["contact"].items()))
    print(f"Words: {r['words']} · bullets: {r['bullets']} (with numbers: {r['bullets_with_numbers']}, action-verb starts: {r['action_verb_starts']})")
    if r["issues"]:
        print("Fix:"); [print(" -", i) for i in r["issues"]]
    print("Only add keywords for skills you really have.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
