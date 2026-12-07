# Scenarios: st-secret-detection

## Should trigger
1. "I want to make this repo public. Is it safe?"
2. "I think I pushed my OpenAI key to GitHub. What do I do?"
3. "Scan this project for passwords and API keys."

## Should not trigger
1. "Generate a strong password for me."
2. "Explain OAuth."

## Expected behaviour
- [ ] Runs `scripts/scan_secrets.py` on the working tree and on git history.
- [ ] Never prints a full secret; uses redacted previews.
- [ ] For a leaked key: rotate/revoke first, then remove, then prevent.
- [ ] Asks before rewriting git history or force-pushing.

## Offline check
`python -m unittest tests.test_toolkit.SecretScanTests` passes.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
