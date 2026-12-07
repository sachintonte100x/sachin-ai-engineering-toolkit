# Deck patterns and example JSON

## 10-slide pitch deck (JSON skeleton)
```json
{
  "title": "Digital City Platform",
  "footer": "Your Name | yoursite.com",
  "theme": {"primary": "0B2545", "accent": "FF9933"},
  "slides": [
    {"type": "title", "title": "Digital City", "subtitle": "Every local business online in 90 days", "presenter": "Founder", "date": "2027"},
    {"type": "bullets", "kicker": "Problem", "title": "Small-city businesses are invisible online", "bullets": ["Few have websites", "Customers search on mobile first", "Jobs and services are hard to find"], "notes": "Tell the story of one shop."},
    {"type": "stats", "kicker": "Why now", "title": "Mobile internet has reached small cities", "stats": [{"value": "X%", "label": "metric", "source": "official source, year"}]},
    {"type": "two_column", "kicker": "Solution", "title": "One platform for shops, services and jobs", "left": {"heading": "For businesses", "bullets": ["Ready website", "Listings"]}, "right": {"heading": "For citizens", "bullets": ["Find services", "Find jobs"]}},
    {"type": "timeline", "kicker": "How it works", "title": "Onboard a city in four steps", "steps": [{"when": "Week 1", "title": "Survey"}, {"when": "Week 4", "title": "Launch"}]},
    {"type": "chart", "kicker": "Traction", "title": "Pilot listings grew every month", "chart": {"kind": "column", "categories": ["M1", "M2", "M3"], "series": [{"name": "Listings", "values": [50, 140, 310]}], "source": "Pilot data"}, "takeaway": "6x growth in the pilot city."},
    {"type": "table", "kicker": "Business model", "title": "Three simple plans", "rows": [["Plan", "Price", "Includes"], ["Basic", "₹499/mo", "Listing"]]},
    {"type": "bullets", "kicker": "Team", "title": "Builders from the region, for the region", "bullets": ["Founder – background", "Tech lead – background"]},
    {"type": "stats", "kicker": "The ask", "title": "Raising ₹X to reach 10 cities", "stats": [{"value": "₹X", "label": "seed round"}, {"value": "10", "label": "cities in 18 months"}]},
    {"type": "closing", "title": "Let's build Digital India from every city", "contact": "email · phone · website"}
  ]
}
```

## Action-title examples
| Weak | Strong |
|---|---|
| Results | Leads tripled within six months |
| Market | 27,000 businesses in our first three cities |
| Timeline | Live in 8 weeks, profitable in 9 months |
| Team | A team that has shipped 40 websites |

## Speaker notes formula
Hook (1 line) → point (1–2 lines) → evidence (number/story) → transition to next slide.

## Review checklist
- [ ] Titles alone tell the story
- [ ] ≤ 6 bullets, ≤ 10 words each
- [ ] Every number has a source
- [ ] Contrast and font sizes readable from the back of the room
- [ ] Agenda and section slides match
- [ ] Final slide has a clear ask / next step
