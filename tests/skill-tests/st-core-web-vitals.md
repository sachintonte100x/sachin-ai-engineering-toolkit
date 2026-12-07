# Scenarios: st-core-web-vitals

## Should trigger
1. "My WordPress site has a PageSpeed score of 35 on mobile. Fix it."
2. "Search Console shows poor INP on 200 URLs. What's causing it?"
3. "Why is my LCP 5 seconds?"

## Should not trigger
1. "Write a speed test script in Python." (engineering task)
2. "Explain what SEO is."

## Expected behaviour
- [ ] Uses current thresholds (LCP 2.5 s, INP 200 ms, CLS 0.1 at p75) and notes INP replaced FID.
- [ ] Separates field data from lab data.
- [ ] Identifies the LCP element / long tasks / shift sources with evidence.
- [ ] Gives fixes per metric, including WordPress-specific ones.
- [ ] Asks before changing plugins or caching on a live site.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
