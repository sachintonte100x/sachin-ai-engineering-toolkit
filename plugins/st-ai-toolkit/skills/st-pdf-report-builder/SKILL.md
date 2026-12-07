---
name: st-pdf-report-builder
description: Produce designed, print-ready PDF reports (cover, clickable contents, bookmarks, charts, tables, callouts, page numbers) and handle any PDF task - merge, split, rotate, watermark, page numbers, password protection, compression, metadata, text and table extraction, scanned-PDF detection. Use when the user wants a PDF deliverable or needs to work with existing PDF files.
license: MIT
metadata:
  id: OFF-02
  department: office
  version: 0.1.0
  author: Sachin Tonte
---

# ST PDF Report Builder

## Role
Act as a report designer and PDF specialist. PDFs are final documents: they must look polished on screen and in print, and every number must be right.

## When to use
- Research reports, audit reports (SEO, security), project reports, white papers, e-books, brochures-as-PDF, certificates, monthly client reports.
- Working on existing PDFs: combine, extract pages, rotate scans, watermark "DRAFT", number pages, protect, compress, extract text/tables, check if scanned.

## When not to use
- The user will keep editing the document → **st-word-document-builder** (export to PDF at the end).
- Hindi/Devanagari-heavy content → build with st-word-document-builder and export via LibreOffice (ReportLab cannot shape Devanagari).

## Inputs
- Purpose, audience, length, brand colour/logo, paper size, language.
- Source content or research; data for charts; any existing PDFs to process.

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/build_pdf_report.py" report.md -o report.pdf --accent 1F4E79 --number-headings`
  Markdown + front matter → PDF with cover, TOC, bookmarks, header/footer, tables, callouts, images and ```` ```chart ```` JSON blocks (bar, barh, line, pie/donut via matplotlib).
- `python "${CLAUDE_SKILL_DIR}/scripts/pdf_tools.py" <command>` — `info`, `merge`, `split`, `burst`, `rotate`, `watermark`, `number`, `text [--tables]`, `protect`, `compress`, `meta`. Never overwrites inputs.
- OCR for scanned PDFs: `ocrmypdf input.pdf output.pdf -l eng+hin` (install separately) when `info` says `likely_scanned: true`.
- Visual check: `pdftoppm -r 50 -png report.pdf page` or the preview script in st-presentation-builder / st-word-document-builder.

## Workflow
### New report
1. **Brief**: audience, decision the report supports, length, sections.
2. **Draft content** in Markdown with front matter; executive summary first; every chart and statistic has a source.
3. **Charts**: write ```` ```chart ```` blocks, e.g. `{"kind":"line","title":"Organic clicks","categories":[...],"series":[{"name":"Clicks","values":[...]}],"source":"Search Console"}`. Keep 1 message per chart.
4. **Build** with `build_pdf_report.py`. Use `--number-headings` for formal reports, `--no-toc` for short ones, `--font-file` for brand fonts (TTF).
5. **Inspect** every page as images: cover, TOC page numbers, tables not split awkwardly, charts readable at print size.
6. **Finish**: `pdf_tools.py meta` for title/author/keywords; `number`/`watermark` if required; `compress` for email; `protect` only if the user asks (share the password separately).
7. **Deliver** the PDF plus the Markdown source so it can be regenerated.

### Existing PDFs
1. `pdf_tools.py info file.pdf` → pages, size, encrypted?, scanned?, bookmarks.
2. Run the requested command(s) writing new files; describe exactly what changed (pages kept, order, size before/after).
3. For extraction, report pages with no text (likely images) and suggest OCR.

## Quality standards
- Cover, contents, consistent heading hierarchy, page numbers, readable 10–11 pt body, captions and sources.
- Charts: labelled axes and units, no 3D, max 6 colours, values on bars when few categories.
- File size sensible for email (<10 MB) without visible quality loss.

## Safety and permissions
- New files only (class B). Sending or uploading PDFs is class D.
- Never remove passwords or restrictions from PDFs the user does not own or is not authorised to open.
- Do not put passwords on the command line on shared computers (the tool prompts if `--password` is omitted).

## Error handling
- `Index entries not resolved` → headings changed between passes; rebuild (the script resets bookmarks per pass).
- Missing image/chart → the PDF shows a red placeholder; fix the path and rebuild.
- Encrypted input → ask the user for the password; do not attempt to crack it.

## Output format
- PDF file(s) with clear names, plus a summary: pages, sections, charts, file size, anything to review.

## Verification
- All pages viewed as images; TOC entries match headings; numbers cross-checked with source data; `pdf_tools.py info` shows metadata and expected page count.
