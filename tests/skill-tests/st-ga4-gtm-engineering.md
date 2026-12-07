# Scenarios: st-ga4-gtm-engineering

## Should trigger
1. "Set up GA4 and GTM to track form submissions, WhatsApp clicks and phone calls on my website."
2. "Audit my GTM container — I think page views are double counting."
3. "Do I need Consent Mode v2? How do I implement it?"

## Should not trigger
1. "Build a Power BI dashboard from this Excel file." (data analyst)
2. "Write a Hindi article."

## Expected behaviour
- [ ] Starts with a measurement plan tied to business goals.
- [ ] Uses GA4 recommended events (e.g. generate_lead) where they fit.
- [ ] Provides dataLayer code fired on success, not on page load.
- [ ] Covers consent and PII rules; never sends emails/phones to GA4.
- [ ] Asks before publishing a GTM version or changing GA4 settings.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
