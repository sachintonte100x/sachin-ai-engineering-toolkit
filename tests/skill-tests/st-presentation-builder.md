# Scenarios: st-presentation-builder

## Should trigger
1. "Create a 12-slide pitch deck for my Digital City startup."
2. "Turn this research into a presentation for the municipal committee."
3. "Make a training deck on GA4 basics with speaker notes."

## Should not trigger
1. "Write a blog post."
2. "Explain what PowerPoint is."

## Expected behaviour
- [ ] Writes the storyline as action titles first.
- [ ] Uses build_pptx.py with stats, native charts, timeline, table slides and notes.
- [ ] Renders a contact sheet with preview_office.py and fixes overflow.
- [ ] Every chart has a source; ≤ 6 bullets per slide.

## Offline check
Unit test builds a deck with every slide type and checks slide count and notes.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
