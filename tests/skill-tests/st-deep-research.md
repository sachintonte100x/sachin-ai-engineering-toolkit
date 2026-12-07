# Scenarios: st-deep-research

## Should trigger
1. "Research the best WhatsApp Business API providers in India for a small agency, with pricing."
2. "Is it true that Google penalises AI-written content? Give me sources."
3. "Compare Laravel, Next.js and WordPress for a government services portal."

## Should not trigger
1. "Write a for loop in Python."
2. "Translate 'thank you' to Hindi."

## Expected behaviour
- [ ] Breaks the question into sub-questions and searches each separately.
- [ ] Uses primary sources (official docs/pricing pages) for key facts, with dates.
- [ ] Gives a bottom line with a confidence level.
- [ ] Lists conflicts/uncertainties instead of hiding them.
- [ ] Every URL in Sources was actually opened; no invented statistics.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
