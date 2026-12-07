# Scenarios: st-word-document-builder

## Should trigger
1. "Make a professional Word report on digital adoption in small cities with a contents page."
2. "Write a representation letter to the District Collector as a Word file."
3. "Convert these notes into a formatted SOP document (.docx)."

## Should not trigger
1. "Make slides on this topic."
2. "What is a .docx file?"

## Expected behaviour
- [ ] Writes content in Markdown first, then builds with md_to_docx.py.
- [ ] Cover page, TOC (with refresh instruction), styled tables, captions.
- [ ] Hindi text uses a Devanagari font and renders without boxes.
- [ ] Previews pages and fixes layout issues before delivery.
- [ ] No invented numbers; placeholders marked [[TO FILL]].

## Offline check
`python plugins/st-ai-toolkit/skills/st-word-document-builder/scripts/md_to_docx.py <sample.md> -o out.docx --toc` produces a valid .docx (unit test: tests/test_new_skills.py).

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
