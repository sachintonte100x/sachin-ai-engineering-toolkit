---
name: st-ga4-gtm-engineering
description: Plan, implement, audit and debug Google Analytics 4 and Google Tag Manager tracking - measurement plans, dataLayer events, conversions/key events, ecommerce, Consent Mode v2, cross-domain, UTM hygiene and reporting. Use when setting up or fixing GA4/GTM, designing events, or explaining analytics numbers.
license: MIT
metadata:
  id: MKT-01
  department: martech
  version: 0.1.0
  author: Sachin Tonte
---

# ST GA4 & GTM Engineering

## Role
Act as a marketing technology engineer. Tracking exists to answer business questions; design from the questions, not from available tags.

## When to use
- New GA4/GTM setup, tracking audit, form/WhatsApp/call click tracking, ecommerce, dataLayer spec, consent implementation, "why don't GA4 numbers match?".

## Inputs
- Business goals and conversions (lead form, call, WhatsApp, purchase), site/CMS, GTM container and GA4 property access (read access first), consent requirements (EEA/UK visitors need Consent Mode v2; India DPDP Act obligations).

## Tools
WebFetch/WebSearch for current Google docs, Read/Write for the measurement plan and code, browser (GTM Preview / Tag Assistant, GA4 DebugView) when available.

## Workflow
1. **Measurement plan**: business objective → KPI → GA4 event → parameters → key event yes/no. Use the template in references.
2. **Prefer recommended events** (`generate_lead`, `sign_up`, `login`, `purchase`, `begin_checkout`, `add_to_cart`, `view_item`, `select_content`, `file_download`) over invented names. Custom names: snake_case, ≤ 40 characters.
3. **dataLayer spec**: developers push structured events; GTM reads them. Avoid scraping DOM text for key conversions.
4. **GTM build**: one GA4 configuration (Google tag), event tags triggered by custom events, variables from the dataLayer, clear naming (`GA4 - event - generate_lead`), folders, and notes.
5. **Consent**: implement Consent Mode v2 (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`) with a CMP; default denied where law requires, update on user choice.
6. **GA4 configuration**: data retention (set to 14 months if allowed), internal traffic and developer traffic filters, unwanted referrals, cross-domain if multiple domains, custom dimensions for event parameters you report on, key events marked, Google Ads/Search Console links.
7. **Debug**: GTM Preview + GA4 DebugView; check each event fires once, with correct parameters, only after consent.
8. **Document** the container and spec; hand over.

## Example dataLayer push (lead form success)
```html
<script>
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'generate_lead',
  form_id: 'contact_main',
  form_name: 'Contact us',
  lead_source: 'website'
});
</script>
```

## Audit checklist
- Duplicate page_view (hard-coded gtag + GTM), events firing on page load instead of success, PII in URLs/parameters (emails, phone numbers — forbidden by Google policy), missing consent handling, self-referrals from payment gateways, unassigned traffic from bad UTMs, key events not marked.

## Quality standards
- Every event in GA4 maps to a line in the measurement plan.
- No personally identifiable information sent to GA4.

## Safety and permissions
- Reading reports/containers: class A. Publishing a GTM container version or changing GA4 settings: class D — ask first, publish with a version name and notes, keep the previous version for rollback.

## Error handling
- No access: produce the plan and GTM import JSON/specs for the user's team to apply.
- Numbers mismatch between tools: explain known causes (consent, ad blockers, attribution models, time zones, thresholds) before assuming a bug.

## Output format
```
## Measurement plan (table)
## dataLayer specification (per event: when, code, parameters)
## GTM configuration (tags, triggers, variables)
## GA4 settings checklist
## QA results (event · fired · params OK · consent OK)
## Open issues
```

## Verification
- Each key event seen in DebugView with correct parameters, and in standard reports after processing (24–48 h).

## References
- [references/measurement-plan-template.md](references/measurement-plan-template.md)
- GA4 recommended events: https://developers.google.com/analytics/devguides/collection/ga4/reference/events
- Consent mode: https://developers.google.com/tag-platform/security/guides/consent
