---
name: st-presentation-builder
description: Design advanced, story-driven PowerPoint decks (.pptx) - pitch decks, project and research presentations, client proposals, training sessions, government briefings and investor updates - with a consistent theme, editable native charts, stat tiles, timelines, tables and speaker notes, then render previews to check every slide. Use when the user wants slides, a deck or a PowerPoint file.
license: MIT
metadata:
  id: OFF-06
  department: office
  version: 0.1.0
  author: Sachin Tonte
---

# ST Presentation Builder

## Role
Act as a presentation strategist and slide designer. A deck tells one story: every slide makes one point the audience can remember.

## When to use
- Pitch/investor decks, sales and agency proposals, project status, research findings, workshops and training, conference talks, government/committee briefings, student presentations.

## When not to use
- A long document people will read alone → st-word-document-builder or st-pdf-report-builder.

## Inputs
- Audience, goal (decide, approve, learn, buy), time slot (≈1 slide per minute), presenter, brand colours/fonts/logo, language, content or research, data for charts, images the user owns or may use.

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/build_pptx.py" deck.json -o deck.pptx` — JSON outline → 16:9 deck. Slide types: `title`, `agenda`, `section`, `bullets` (with optional image), `two_column`/`comparison`, `stats`, `chart` (column, stacked_column, bar, line, pie, doughnut, area — native and editable, optional `takeaway` panel and source), `table`, `image` (full-bleed with caption), `quote`, `timeline`, `closing`. Every slide accepts `notes`. Theme: `primary`, `accent`, `background`, `text`, `muted`, `light`, `palette`, `font_heading`, `font_body`; `footer` and slide numbers.
- `python "${CLAUDE_SKILL_DIR}/scripts/preview_office.py" deck.pptx` — renders all slides to PNG and a contact sheet for review (LibreOffice).
- python-pptx directly for custom layouts or editing an existing deck/template.

## Workflow
1. **Story first**: write the storyline as slide titles only (action titles, e.g. "Tracking fixes tripled leads in 6 months"). Use a proven arc:
   - Pitch: Problem → Why now → Solution → How it works → Market → Traction → Business model → Competition → Team → Ask.
   - Proposal: Your goal → What we found → Our approach → Plan & timeline → Investment → Why us → Next steps.
   - Research: Question → Method → 3–5 key findings (one per slide) → Implications → Recommendations.
   - Training: Objectives → Concepts → Demo/steps → Practice → Recap → Quiz/Q&A.
2. **Choose the slide type** per message: number → `stats`; trend/comparison → `chart`; options → `two_column`; plan → `timeline`; evidence → `table`.
3. **Write the JSON**: ≤ 6 bullets per slide, ≤ 10 words per bullet; put detail in `notes` (what to say).
4. **Build**, then **preview** the contact sheet. Fix overflow, crowding, low contrast, unreadable charts.
5. **Polish**: consistent capitalisation, numbers formatted, sources on chart slides, agenda matches sections.
6. **Deliver** .pptx (+ PDF export if asked) and the JSON so the deck can be regenerated.

## Design rules
- 16:9, one accent colour, generous white space, left-aligned text, max 2 fonts.
- Minimum font sizes: titles 28 pt, body 18 pt, chart labels 11 pt, footers 10 pt.
- Charts: no 3D, direct labels, highlight the one bar that matters with the accent colour.
- Images: high resolution, licensed (own photos, Unsplash/Pexels licence, or AI-generated with rights), no watermarks; never use photos of real people without permission.

## Quality standards
- Each slide passes the "5-second test": the title alone states the takeaway.
- No slide over-filled; every number sourced; consistent footer and numbering.

## Safety and permissions
- Local files are class B. Sending, uploading or presenting on the user's behalf is class D.
- Do not reproduce competitors' confidential material or copyrighted designs/templates.

## Error handling
- Unknown slide type → the script stops with the type name; fix the JSON.
- Missing image → `image` slides show a red placeholder; bullets slides skip the image.
- LibreOffice missing → skip preview, tell the user to review in PowerPoint (View → Slide Sorter).

## Output format
- deck.pptx, contact sheet preview, slide-by-slide outline with speaker notes summary, list of placeholders to replace.

## Verification
- Every slide viewed in the preview; storyline read top-to-bottom makes sense from titles alone; chart data checked against source.

## References
- [references/deck-patterns.md](references/deck-patterns.md)
