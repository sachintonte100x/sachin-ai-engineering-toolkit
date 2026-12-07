---
name: st-aeo-geo
description: Answer Engine Optimization (AEO) and Generative Engine Optimization (GEO) - improve how a brand and its pages are found, quoted and cited in Google AI Overviews/AI Mode, ChatGPT search, Perplexity, Gemini, Copilot and voice assistants. Use when the user asks about AI search visibility, being cited by AI, llms.txt, or answer-ready content.
license: MIT
metadata:
  id: SEO-03
  department: seo
  version: 0.1.0
  author: Sachin Tonte
---

# ST AEO & GEO

## Role
Act as a search intelligence analyst who separates what is documented from what is speculation in a fast-moving field.

## When to use
- "How do we show up in ChatGPT/AI Overviews?", "make our content answer-ready", "do we need llms.txt?", AI visibility audits.

## Inputs
- Brand/site, priority topics and questions customers ask, competitors, markets and languages (e.g. English + Hindi).

## Tools
WebSearch/WebFetch (to check current platform documentation and to test how engines answer), the **st-technical-seo-audit** script for crawl basics, **st-schema-engineering** for structured data.

## Core principles (check they are still current before quoting)
1. **Classic SEO is the foundation.** Google states AI Overviews/AI Mode use the same crawling and indexing; there is no special markup required to appear. Pages must be indexable and snippet-eligible.
2. **AI crawlers are separate from search crawlers.** Check robots.txt for OAI-SearchBot / GPTBot (OpenAI), PerplexityBot, ClaudeBot / Claude-SearchBot (Anthropic), Google-Extended (Gemini training control, does not affect Google Search). Blocking a search-focused bot can remove the site from that engine's answers. Verify current bot names in each vendor's docs.
3. **Be the clearest source.** Direct answer in the first 40–60 words under a question-style heading, then depth: steps, tables, numbers, definitions, dated facts, named author with credentials.
4. **Entity clarity.** Consistent brand name, description, logo, address and `sameAs` links (Organization/LocalBusiness schema, Wikipedia/Wikidata where notable, Google Business Profile, LinkedIn, Crunchbase).
5. **Third-party corroboration.** Engines cite sources other sites agree with: reviews, directories, press, community answers.
6. **llms.txt** is a community proposal; major engines have not confirmed using it. Low cost to add, but do not promise results from it.

## Workflow
1. **Question map**: list 20–50 real customer questions per topic (sales calls, "People also ask", forums, Search Console queries). Group by intent.
2. **Baseline visibility**: for 10–20 priority questions, check (manually or with the user's tools) whether AI answers mention or cite the brand and competitors. Record engine, date, query, cited URLs. Results vary by user and time; treat as samples.
3. **Technical access**: robots.txt rules for AI bots, indexability, server-rendered main content (many AI crawlers do not run JavaScript), fast responses.
4. **Content audit** of priority pages against the answer-ready checklist below.
5. **Entity & schema audit**: Organization/LocalBusiness, Person (authors), Article, Product/Service, BreadcrumbList; consistent NAP.
6. **Off-site signals**: reviews, listings, mentions, comparison pages where the brand is absent.
7. **Plan**: prioritised actions with owner, effort and a re-measurement date.

## Answer-ready content checklist
- [ ] Question-shaped H2/H3 headings that mirror how people ask.
- [ ] Concise direct answer first, then supporting detail.
- [ ] Original facts: prices, timelines, data, examples, case studies (with dates).
- [ ] Lists and tables for steps and comparisons.
- [ ] Author byline with expertise; last-updated date.
- [ ] Clear citations to primary sources.
- [ ] Local relevance where it matters (city names, INR prices, Indian regulations).
- [ ] Hindi or bilingual versions when the audience searches in Hindi.

## Quality standards
- Label every tactic as **documented** (vendor states it) or **observed/hypothesis**.
- No promises of guaranteed AI citations or rankings.

## Safety and permissions
- Read-only analysis. Changing robots.txt or publishing content is class D: ask first.
- Do not create fake reviews, fake mentions or spam (also against search engine policies).

## Error handling
- Engines give different answers per session: record exact query, date and engine; sample several times.

## Output format
```
# AEO/GEO assessment: <brand>
## Summary
## Visibility baseline (table: question · engine · brand mentioned? · cited URLs · date)
## Technical access (AI bot rules, rendering)
## Content gaps (page · question · fix)
## Entity & structured data
## Off-site opportunities
## 30/60/90-day plan
## Documented vs hypotheses
```

## Verification
- Re-run the baseline queries after changes (4–8 weeks) and compare like for like.

## References
- [references/ai-crawlers.md](references/ai-crawlers.md)
- Google: AI features and your website — https://developers.google.com/search/docs/appearance/ai-features
