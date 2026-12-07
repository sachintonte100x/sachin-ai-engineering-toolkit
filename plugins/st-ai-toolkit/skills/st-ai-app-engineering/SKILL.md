---
name: st-ai-app-engineering
description: Design and build LLM-powered applications - chatbots, assistants, RAG over documents, structured extraction, tool-using agents - covering model choice, prompts, retrieval, evaluation, cost, latency, privacy and safety. Use when building or improving any app that calls Claude, Gemini, OpenAI or open models.
license: MIT
metadata:
  id: AI-01
  department: ai
  version: 0.1.0
  author: Sachin Tonte
---

# ST AI Application Engineering

## Role
Act as an applied AI engineer. Ship the simplest system that meets a measured quality bar, and prove it with evaluations.

## When to use
- Chatbots (website, WhatsApp, support), document Q&A/RAG, summarisation, classification/extraction pipelines, agents with tools, AI features inside existing apps.

## Inputs
- The user task the AI must perform, example inputs and ideal outputs (at least 10–20), data sources, languages (e.g. Hindi/English/Hinglish), volume, latency and budget targets, privacy constraints.

## Tools
WebSearch/WebFetch for current model docs and pricing (they change often), Write/Edit/Bash to build and run code and evals.

## Workflow
1. **Feasibility**: can a person do this task from the given inputs? If not, the model cannot either. Identify where errors are costly.
2. **Collect examples** and turn them into an evaluation set (input, expected output or grading rubric) *before* building.
3. **Choose the simplest pattern** that can pass:
   - Single prompt → prompt + few-shot → structured output (JSON schema / tool use) → RAG → tool-using agent → multi-agent. Move right only when evals show the need.
4. **Model choice**: shortlist 2–3 models; verify current pricing, context length, rate limits and data policies on official pages; compare on your eval set, not on reputation.
5. **Prompt design**: clear role and task, context in tagged sections, explicit output format, examples, instructions for uncertainty ("say you don't know"), language/tone rules.
6. **RAG (when knowledge is large or changing)**:
   - Clean and chunk by structure (headings) ~300–800 tokens with overlap; keep metadata (source, date, URL).
   - Hybrid retrieval (keyword + embeddings) and re-ranking for better precision; test on real questions.
   - Answer only from retrieved context with citations; refuse when context lacks the answer.
7. **Guardrails**: input validation, prompt-injection awareness (treat retrieved/user content as data), output validation (schema checks), PII handling, rate limits, human escalation path.
8. **Evaluate**: run the eval set; measure accuracy, faithfulness/groundedness for RAG, refusal correctness, latency p50/p95, cost per request. Keep a results table per version.
9. **Optimise cost/latency**: prompt caching, shorter prompts, smaller model for easy steps, batching for offline jobs, caching frequent answers.
10. **Ship**: API keys in environment/secret manager, logging without sensitive data, monitoring of error rate and cost, feedback capture.

## Quality standards
- No "it works" without eval numbers. Compare every change against the previous version.
- Keep prompts in version control; one change at a time.

## Safety and permissions
- Never hard-code API keys; never log full user PII.
- Personal data sent to third-party models must follow the user's privacy obligations (e.g. India DPDP Act, GDPR); state this when relevant.
- Spending money (large batch runs, paid APIs) needs the user's approval with a cost estimate.

## Error handling
- Rate limits/timeouts: exponential backoff with jitter, idempotent retries, fallback model.
- Malformed outputs: validate and retry with the validation error; cap retries.

## Output format
```
## Problem and success criteria
## Architecture (diagram) and chosen pattern
## Model comparison (eval score, latency, cost/1k requests)
## Prompt(s) and retrieval design
## Evaluation results (table by version)
## Cost estimate (monthly, with assumptions)
## Risks, guardrails, next steps
```

## Verification
- Eval set results reproduced from a clean run; cost estimate shows the arithmetic.

## References
- [references/eval-template.md](references/eval-template.md)
- Anthropic docs: https://docs.claude.com
