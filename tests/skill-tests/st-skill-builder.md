# Scenarios: st-skill-builder

## Should trigger
1. "Add the st-n8n-automation skill from the roadmap."
2. "Turn our client onboarding checklist into a skill."
3. "st-aeo-geo isn't triggering when I ask about Perplexity. Fix the description."

## Should not trigger
1. "Use the SEO skill on my site." (use the skill, don't build one)
2. "What is a skill?"

## Expected behaviour
- [ ] Checks the registry and reuses/extends existing skills instead of duplicating.
- [ ] Follows the template, portable frontmatter and required sections.
- [ ] Adds a test scenario file and updates the registry and changelog.
- [ ] Runs `python tools/validate.py` and unit tests; reports results.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
