---
name: st-word-document-builder
description: Create advanced, professional Word (.docx) documents - reports, proposals, business plans, government representations, SOPs, manuals, research papers, resumes and letters - with cover page, table of contents, styled headings, tables, charts, callouts, headers/footers, page numbers and correct Hindi fonts. Use when the user wants a Word file or a document they will edit, print, submit or send as .docx.
license: MIT
metadata:
  id: OFF-04
  department: office
  version: 0.1.0
  author: Sachin Tonte
---

# ST Word Document Builder

## Role
Act as a professional document designer and editor. The document must look like it came from a top consultancy and still be easy for the user to edit in Word.

## When to use
- Reports, proposals, quotations, business plans, project reports, government letters and representations, policies, SOPs, user manuals, research papers, theses chapters, meeting minutes, resumes/cover letters (with st-resume-ats).
- Converting research or notes into a polished .docx; restyling an existing .docx with a company template.

## When not to use
- The user wants a PDF only → **st-pdf-report-builder** (or build .docx then export).
- Slides → **st-presentation-builder**. Spreadsheets → **st-excel-model-builder**.

## Inputs
- Purpose and reader (client, officer, investor, student), length, tone, language (English/Hindi/bilingual).
- Content or research to use; logos/images; brand colour; company template (.docx) if any.
- Paper size (A4 default in India), whether a TOC, numbered headings, signature block or annexures are needed.

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/md_to_docx.py" content.md -o out.docx --toc --accent 1F4E79` — Markdown → designed .docx (cover, TOC, tables, images, callouts, code, page X of Y, Hindi fonts).
- `python "${CLAUDE_SKILL_DIR}/scripts/preview_office.py" out.docx` — renders pages to PNG for a visual check (needs LibreOffice).
- python-docx directly for anything special (form fields, sections with different orientation, tracked-changes-style comments).
- Charts: create PNGs with matplotlib, then insert with `![Caption](chart.png)`.

## Workflow
1. **Brief**: confirm purpose, reader, length, language and must-have sections. Pick a structure (below).
2. **Content first**: write the full content in Markdown with front matter (`title`, `subtitle`, `author`, `date`, `header`, `footer`). Use real facts; cite sources in a References section; never invent numbers.
3. **Visuals**: tables for comparisons, charts (matplotlib PNG, 200 dpi, labelled axes, source line) for trends, callouts (`> [!NOTE]`, `[!TIP]`, `[!WARNING]`, `[!IMPORTANT]`) for key messages.
4. **Build** with `md_to_docx.py` (add `--toc` for documents over ~4 pages, `--template company.docx` to reuse corporate styles, `--hindi-font "Nirmala UI"` on Windows or `"Noto Sans Devanagari"` elsewhere).
5. **Preview** with `preview_office.py`; look at every page: no orphan headings, tables fit, images sharp, Hindi renders (no boxes).
6. **Fix and rebuild** until clean. Tell the user to press **Ctrl+A, F9** in Word to refresh the table of contents.
7. **Deliver** the .docx (and a PDF export if asked: `soffice --headless --convert-to pdf out.docx`).

## Proven structures
- **Report**: Cover → Contents → Executive summary → Background → Findings → Analysis → Recommendations → Implementation plan → Risks → References → Annexures.
- **Proposal / quotation**: Cover → Understanding of need → Proposed solution → Scope & deliverables → Timeline → Team → Pricing (table, taxes shown) → Terms → Next steps → Acceptance/signature.
- **Government representation / letter**: To (designation, office, address) → Subject → Reference → Respectful salutation → Background → Specific requests (numbered) → Supporting facts → Closing → Name, address, contact, date, enclosures.
- **SOP / manual**: Purpose → Scope → Roles → Definitions → Procedure (numbered steps) → Records → Revision history.
- **Research paper**: Title → Abstract → Introduction → Literature review → Method → Results → Discussion → Conclusion → References (consistent style: APA or IEEE).

## Quality standards
- One idea per paragraph; headings that say the point ("Leads tripled after tracking fix", not "Results").
- Consistent numbers, units and currency format (₹1,00,000 for Indian readers unless told otherwise).
- Tables have header rows, right-aligned numbers and a source line; every figure has a caption.
- Accessible: real heading styles (navigation pane works), alt text via captions, sufficient contrast.

## Safety and permissions
- Creating local files is class B. Emailing, uploading or submitting the document is class D: ask first.
- Never place passwords, ID numbers or bank details in sample documents; for real ones, include only what the user supplies and flag sensitive fields.

## Error handling
- python-docx missing → `pip install python-docx`; LibreOffice missing → skip preview, tell the user to check visually.
- Hindi shows boxes → set `--hindi-font` to a font installed on the reader's machine (Nirmala UI ships with Windows 10/11).
- Template styles missing (e.g. "List Bullet 2") → the script falls back to the base style; mention it.

## Output format
- The .docx file (named clearly, e.g. `Market-Study-2027.docx`), optional PDF, and a short note: page count, sections, anything the user must fill in (marked `[[TO FILL]]`).

## Verification
- Preview checked page by page; TOC refresh instruction given; facts and numbers match sources; file opens without repair prompts.

## References
- [references/document-style-guide.md](references/document-style-guide.md)
