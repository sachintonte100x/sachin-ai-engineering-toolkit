# Scenarios: st-resume-ats

## Should trigger
1. "Improve my resume for this SEO executive job (JD attached)."
2. "Write an ATS-friendly resume for a fresher BCA graduate."
3. "Write my LinkedIn headline and About section."

## Should not trigger
1. "Find jobs for me."
2. "What is ATS?"

## Expected behaviour
- [ ] Runs ats_match.py before and after; reports score and missing terms.
- [ ] Asks for real numbers; never invents experience.
- [ ] Single-column ATS-safe format; exports .docx and PDF.
- [ ] Marks numbers to confirm with [[confirm]].

## Offline check
Unit test checks keyword matching and section detection on a sample resume and JD.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
