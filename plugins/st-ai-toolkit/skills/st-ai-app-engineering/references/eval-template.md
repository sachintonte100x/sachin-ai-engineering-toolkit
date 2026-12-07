# LLM evaluation template

## Eval set file (JSONL), one case per line
```json
{"id": "faq-001", "input": "What are your office hours?", "expected": "Mon–Sat 10:00–19:00 IST", "grader": "contains", "tags": ["faq", "english"]}
{"id": "faq-002", "input": "आपका ऑफिस कब खुलता है?", "expected": "Answer in Hindi with Mon–Sat 10:00–19:00", "grader": "rubric", "tags": ["faq", "hindi"]}
{"id": "oos-001", "input": "What is the capital of Mars?", "expected": "Politely says it cannot answer from available information", "grader": "rubric", "tags": ["out-of-scope"]}
```

## Grader types
- `exact` / `contains` / `regex`: cheap, deterministic.
- `json_schema`: output parses and matches the schema.
- `rubric`: a model grades against written criteria; spot-check 10% by hand.

## Results table (keep one row per version)
| Version | Date | Model | Prompt rev | Accuracy | Faithfulness | Refusal OK | p95 latency | Cost / 1k req |
|---|---|---|---|---|---|---|---|---|

## Minimum coverage
- Happy path, edge cases, adversarial inputs (prompt injection text inside documents), out-of-scope questions, each supported language.
