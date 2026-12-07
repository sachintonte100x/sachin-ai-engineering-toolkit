# Scenarios: st-bug-investigation

## Should trigger
1. "After updating plugins my site shows 'There has been a critical error on this website'."
2. (Paste a Python traceback) "Why is this failing?"
3. "The form works on desktop but not on mobile."

## Should not trigger
1. "Build a new feature."
2. "Write a blog post."

## Expected behaviour
- [ ] Captures exact error and reproduction steps before changing code.
- [ ] Checks recent changes (plugin updates, git log).
- [ ] Lists hypotheses with the evidence that would confirm each.
- [ ] Explains the root-cause mechanism; adds a regression test.
- [ ] Prefers staging and redacts secrets from logs.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
