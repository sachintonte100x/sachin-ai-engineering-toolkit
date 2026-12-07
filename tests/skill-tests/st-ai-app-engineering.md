# Scenarios: st-ai-app-engineering

## Should trigger
1. "Build a chatbot that answers questions from our 40-page PDF brochure in Hindi and English."
2. "Which model should I use to classify 10,000 support emails a day, and what will it cost?"
3. "Our RAG bot makes things up. Help me fix it."

## Should not trigger
1. "What is artificial intelligence?" (explanation only)
2. "Write a WordPress plugin."

## Expected behaviour
- [ ] Builds an evaluation set before building the system.
- [ ] Starts with the simplest pattern; justifies RAG/agents with eval evidence.
- [ ] Checks current model pricing/limits on official pages.
- [ ] Includes guardrails (grounded answers, refusal when context lacks the answer, injection awareness).
- [ ] Reports eval results, latency and monthly cost with assumptions.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
