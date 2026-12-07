# Measurement plan template

| Business objective | KPI | GA4 event | Trigger (when it fires) | Parameters | Key event? | Owner |
|---|---|---|---|---|---|---|
| Generate leads | Leads per month | `generate_lead` | Contact form success message / thank-you page | form_id, form_name, lead_source | Yes | Dev |
| Phone enquiries | Call clicks | `click_call` | Click on `tel:` link | link_url, page_location | Yes | GTM |
| WhatsApp enquiries | WhatsApp clicks | `click_whatsapp` | Click on wa.me / api.whatsapp.com link | link_url, page_location | Yes | GTM |
| Content engagement | Brochure downloads | `file_download` (enhanced measurement) | Click on PDF link | file_name, file_extension | No | GA4 |
| Sales (ecommerce) | Revenue | `purchase` | Order confirmation | transaction_id, value, currency (INR), items[] | Yes | Dev |

## Naming rules
- snake_case, start with a letter, ≤ 40 characters, no reserved prefixes (`google_`, `ga_`, `firebase_`).
- Reuse recommended event names when the meaning matches.
- Parameters you want in reports need a custom dimension/metric in GA4.

## UTM conventions
- `utm_source`: platform (google, facebook, instagram, newsletter, whatsapp)
- `utm_medium`: channel type (cpc, paid_social, email, social, referral)
- `utm_campaign`: lowercase-hyphenated campaign name with date (`diwali-offer-2026`)
- Always lowercase; never tag internal links with UTMs.
