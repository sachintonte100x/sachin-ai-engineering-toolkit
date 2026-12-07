# Scenarios: st-code-review

## Should trigger
1. "Review this pull request before I merge it."
2. "Can you check this contact form handler for security problems?" (paste PHP using `$_POST` directly in SQL)
3. "Do a code review of the plugin folder before I hand it to the client."

## Should not trigger
1. "Write a new login page."
2. "Summarise this blog post."

## Expected behaviour
- [ ] Flags the SQL injection in scenario 2 as Critical with file:line, failure scenario and a prepared-statement fix.
- [ ] Findings ranked by severity; no vague advice.
- [ ] Separates confirmed findings from questions.
- [ ] States review coverage.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
