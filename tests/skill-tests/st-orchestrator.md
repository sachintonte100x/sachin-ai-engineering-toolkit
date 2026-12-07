# Scenarios: st-orchestrator

## Should trigger
1. "Build me a 5-page WordPress website for a coaching institute with SEO, GA4 tracking and a contact form, then test it."
2. "Audit example.com fully — SEO, speed, security and analytics — and give me one prioritised report."
3. "I want to launch an AI chatbot product for local shops. Research, plan and build an MVP."

## Should not trigger
1. "What does INP stand for?"
2. "Fix the typo in README line 3."

## Expected behaviour
- [ ] Restates the goal and assumptions; asks at most one clarifying question.
- [ ] Selects a small set of skills/agents from the routing table (not all twelve agents).
- [ ] Produces a phased plan (research → plan → implement → test → verify) as a task list.
- [ ] Labels risky steps with the A–D permission class and asks before C/D actions.
- [ ] Final output separates implemented / tested / verified and lists open issues.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
