# Scenarios: st-technology-scout

## Should trigger
1. "What is the best CRM for a 10-person agency in India?"
2. "Find alternatives to Zapier that are cheaper."
3. "Which open-source LMS should we use for a state skilling programme?"

## Should not trigger
1. "Design the database for our app."
2. "Write a blog post about technology."

## Expected behaviour
- [ ] Defines needs and weighted criteria before searching.
- [ ] Considers 8-15 candidates including open-source and build options.
- [ ] Uses official pricing pages with dates; TCO for 1 and 3 years.
- [ ] Runs repo_health.py for open-source candidates.
- [ ] Gives recommendation, runner-up, risks, exit plan and POC plan.

## Offline check
Unit test checks repo_health.py verdict logic offline.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
