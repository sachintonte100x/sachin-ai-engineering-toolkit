# AI crawler reference

Bot names change. Confirm against each vendor's official page before editing robots.txt.

| Vendor | User-agent token | Purpose (as documented by vendor) | Docs |
|---|---|---|---|
| OpenAI | `OAI-SearchBot` | Surfacing sites in ChatGPT search results | https://platform.openai.com/docs/bots |
| OpenAI | `GPTBot` | Collecting content for model training | https://platform.openai.com/docs/bots |
| OpenAI | `ChatGPT-User` | Fetches made on behalf of a user action | https://platform.openai.com/docs/bots |
| Anthropic | `ClaudeBot`, `Claude-SearchBot`, `Claude-User` | Training, search indexing, user-initiated fetches | https://support.claude.com (search "crawler") |
| Perplexity | `PerplexityBot`, `Perplexity-User` | Search indexing, user-initiated fetches | https://docs.perplexity.ai/guides/bots |
| Google | `Google-Extended` | Controls use for Gemini training/grounding; does **not** affect Google Search or AI Overviews | https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers |
| Google | `Googlebot` | Google Search, including AI Overviews/AI Mode | same |
| Microsoft | `Bingbot` | Bing search and Copilot answers | https://www.bing.com/webmasters |

## Common policy: visible in AI search, not used for training
```
User-agent: GPTBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: *
Allow: /
Sitemap: https://www.example.com/sitemap.xml
```
This is a business decision for the site owner. Explain the trade-off; do not choose for them.

## Optional: llms.txt
A Markdown file at `/llms.txt` that lists key pages with one-line descriptions (proposal at https://llmstxt.org). Cheap to maintain; no major engine has confirmed it as a ranking or citation input.
