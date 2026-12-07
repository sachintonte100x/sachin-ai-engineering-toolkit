# Scenarios: st-technical-documentation

## Should trigger
1. "Write a README for this repository."
2. "Prepare a handover document for the client website we built."
3. "Document how our deployment works as a runbook."

## Should not trigger
1. "Write a marketing blog post."
2. "Fix this bug."

## Expected behaviour
- [ ] Reads the code/config instead of guessing.
- [ ] Uses the matching template (README / runbook / handover).
- [ ] Runs documented commands where possible and notes Windows vs bash differences.
- [ ] No passwords or tokens in the document (handover lists where logins are stored, not the logins).

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
