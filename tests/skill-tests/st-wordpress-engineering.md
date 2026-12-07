# Scenarios: st-wordpress-engineering

## Should trigger
1. "Create a WordPress plugin that adds a 'Courses' custom post type with fee and duration fields."
2. "Add a WhatsApp click-to-chat button to my child theme."
3. "Write a REST endpoint in WordPress that saves enquiry form data."

## Should not trigger
1. "Which is better, Wix or WordPress?" (research, not engineering)
2. "Write a Python scraper."

## Expected behaviour
- [ ] Code goes in a plugin or child theme, never core or parent theme.
- [ ] Uses nonces, capability checks, sanitisation and escaping.
- [ ] REST route has a real permission_callback for writes.
- [ ] Prefixed function names; assets enqueued properly.
- [ ] Gives activation, test and rollback steps; asks before live-site changes.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
