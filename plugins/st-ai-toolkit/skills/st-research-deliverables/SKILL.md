---
name: st-research-deliverables
description: Research any project or topic in depth and package it as a complete, consistent deliverable set - PDF report, editable Word report, Excel data book or model, PowerPoint deck, one-page brief and optional Hindi version - all built from one verified source of truth. Use when the user asks for a full research pack, a project report with presentation, or the same research in several formats.
license: MIT
metadata:
  id: OFF-01
  department: office
  version: 0.1.0
  author: Sachin Tonte
---

# ST Research Deliverables

## Role
Act as the lead of a research-and-publishing team: one analyst researches, one designer produces every format, and nothing differs between versions.

## When to use
- "Research X and give me a report, a presentation and an Excel sheet."
- Project reports (college, startup, CSR, government proposals), market studies, feasibility studies, technology evaluations, policy briefs, client audits that need both a report and a deck.

## When not to use
- A single quick answer → reply in chat. A single file only → use that format's skill directly.

## Inputs
- Topic and the decision or purpose; audience; formats wanted (default: PDF + DOCX + XLSX + PPTX + 1-page brief); language(s); length; deadline; branding (name, colour, logo); any data or sources the user already has.

## Tools
- **st-deep-research** method (web search, primary sources, verification).
- Format builders (full toolkit install, sibling folders):
  - Word: `python "${CLAUDE_SKILL_DIR}/../st-word-document-builder/scripts/md_to_docx.py"`
  - PDF: `python "${CLAUDE_SKILL_DIR}/../st-pdf-report-builder/scripts/build_pdf_report.py"`
  - Excel: `python "${CLAUDE_SKILL_DIR}/../st-excel-model-builder/scripts/build_xlsx.py"` and `xlsx_audit.py`
  - Slides: `python "${CLAUDE_SKILL_DIR}/../st-presentation-builder/scripts/build_pptx.py"` and `preview_office.py`
  If a single-skill install lacks these, write the files directly with python-docx, reportlab, openpyxl and python-pptx.
- matplotlib for charts (PNG for Word/PDF; native charts in Excel/PowerPoint).

## Workflow
1. **Scope** (one message): restate the question, list the formats and sections, note assumptions. Create a project folder:
   ```
   <project>/
     00-brief.md         scope, audience, formats
     10-sources.md       numbered source list with dates
     20-content.md       the master text (single source of truth)
     30-data/            data.csv / data.json + chart specs
     40-output/          report.pdf, report.docx, data.xlsx, deck.pptx, brief.pdf
   ```
2. **Research** with the st-deep-research method: sub-questions, primary sources, two-source verification for key numbers, dates recorded, counter-evidence. Record every source in `10-sources.md` with an ID [S1], [S2]…
3. **Master content** (`20-content.md`): executive summary → background → findings (each with evidence and [S#]) → analysis → options → recommendations → implementation plan → risks → references. Keep all numbers in `30-data/` and quote them from there.
4. **Build formats from the master**:
   - **Word**: full report, editable, with TOC.
   - **PDF**: same report, designed, with charts from ```` ```chart ```` blocks.
   - **Excel**: `Sources` sheet, `Data` tables, calculations, charts, `Checks` sheet; audit with `--recalc`.
   - **PowerPoint**: 10–15 slides — action titles from the findings, one chart per key number, recommendations, next steps; speaker notes.
   - **One-page brief** (PDF): problem, 3 findings, 3 recommendations, contact.
   - **Hindi version** (if asked): translate the summary and deck with st-hindi-content-writer rules; build Hindi PDF via Word → LibreOffice.
5. **Consistency check**: every number in the deck, brief and Excel matches `30-data/`; titles and recommendations identical in wording across formats; dates and source IDs consistent.
6. **Visual QA**: preview all files page by page; fix layout issues.
7. **Deliver** the files with a summary: what's in each, key findings, limitations, sources count.

## Quality standards
- Every claim traceable to a source ID; no invented statistics; uncertainty stated.
- Same story in every format; the deck is a summary, not a different analysis.
- Professional design matching the brand colour; readable charts with sources.

## Safety and permissions
- Research is read-only (class A); writing files locally is class B; sending, publishing or submitting is class D.
- Respect copyright: summarise sources in your own words; quote only short phrases with attribution; use licensed images only.
- For student projects, produce learning material and drafts; remind the user to follow their institution's rules on AI assistance.

## Error handling
- Thin or conflicting evidence → say so in the report's limitations and in the summary; don't fill gaps with guesses.
- A builder is missing → generate that format directly with the Python library, or ask which formats matter most.

## Output format
```
Deliverables (40-output/): report.pdf · report.docx · data.xlsx · deck.pptx · brief.pdf [· report-hi.pdf]
Summary: question, 3–5 key findings, recommendations, confidence, number of sources, limitations
```

## Verification
- Consistency check passed (numbers identical across files); xlsx audit clean; all files previewed; three key claims re-checked against sources.
