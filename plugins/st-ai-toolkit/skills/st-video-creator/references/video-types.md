# Video types: structure, timing and storyboard skeletons

Scene layouts available in render_video.py: `title`, `text`, `bullets`, `stat`, `quote`, `list_item`, `end`.
Durations are guides; voiceover length wins.

| # | Type | Format | Length | Structure (scenes) | Tips |
|---|---|---|---|---|---|
| 1 | **Explainer** ("What is X?") | 16:9 or 9:16 | 60–120 s | title hook → text (problem) → text/bullets (how it works) → stat (proof) → bullets (benefits) → end (CTA) | One analogy beats three definitions |
| 2 | **Short / Reel** | 9:16 | 20–60 s | title (hook 2 s) → 3–5 fast text scenes (3–5 s) → end | First frame must make sense muted |
| 3 | **Hindi info video** | 9:16 or 16:9 | 45–120 s | title (सवाल/hook) → text scenes in simple Hindi → stat → end with disclaimer | Brand line top, disclaimer footer, Devanagari font |
| 4 | **Top-N list** | 9:16 | 30–90 s | title ("5 … in 60 seconds") → list_item ×N (number + name + one line) → end | Count down for retention (5 → 1) |
| 5 | **Motivational / quote** | 9:16 or 1:1 | 15–40 s | quote (with author) → text (meaning in 1 line) → end | Calm music, slow zoom on photo background |
| 6 | **Product / service promo** | 9:16 + 16:9 | 15–45 s | title (pain point) → text (solution) → bullets (3 benefits) → stat (proof) → end (offer + contact) | Real numbers and real customer only |
| 7 | **Tutorial / how-to** | 16:9 | 1–5 min | title (outcome) → bullets (what you need) → text/list_item per step (+ screen recording clip as video background) → end (recap) | One step per scene; show, then say |
| 8 | **News-style update** | 9:16 | 30–60 s | title (headline) → text (what happened) → text (why it matters) → stat → end ("source: …") | Cite source on screen; date it |
| 9 | **Slideshow / photo story** | 16:9 or 1:1 | 30–120 s | title → image scenes with Ken Burns (`zoom_in`, `pan_left` alternating) + short text → end | 3–5 s per photo; music-led |
| 10 | **Data story** | 16:9 | 45–90 s | title (question) → stat scenes (one number each) → text (meaning) → end | Charts: render PNG with matplotlib, use as image background |
| 11 | **Event invitation** | 9:16 / 1:1 | 15–30 s | title (event name) → text (date, time, venue) → bullets (highlights) → end (RSVP) | Date format: 15 Jan 2027, 6 PM |
| 12 | **Lesson / class** | 16:9 | 2–8 min | title (learning objective) → text concept scenes → bullets (summary) → quote/question (quiz) → end | Chapters on; slower pace |
| 13 | **Testimonial** | 9:16 / 16:9 | 20–60 s | quote (real client words, approved) → text (result) → end | Written permission from the client |
| 14 | **Announcement** | 9:16 / 1:1 | 10–30 s | title → text (what's new) → end (where to learn more) | Bold accent colour |
| 15 | **Presentation-to-video** | 16:9 | slides × 5–15 s | Export slides to PNG (`soffice --convert-to pdf`, then `pdftoppm -png`) → image scenes with `motion: none`, narration per slide | Use speaker notes as narration |
| 16 | **Podcast audiogram** | 1:1 / 9:16 | 30–90 s | title (episode/guest) → quote scenes with key lines → end | Voiceover = the audio clip; captions on |

## Hook formulas
- Question: "Did you know 6 out of 10 customers find shops on Google Maps?"
- Promise: "In 60 seconds you'll know exactly how to…"
- Contrast: "Most small businesses do X. The smart ones do Y."
- Hindi: "क्या आप जानते हैं…?", "सिर्फ 60 सेकंड में समझिए…", "ये गलती 90% लोग करते हैं…"

## Caption rules
- 4 words per caption for 9:16, 7 for 16:9 (`caption_words` to change).
- Highlight one key word per sentence: `*AI*`, `*free*`, `*63%*`.

## Platform specs
| Platform | Aspect | Max length | Notes |
|---|---|---|---|
| YouTube | 16:9 | long | Chapters from `.chapters.txt` (first must be 0:00) |
| YouTube Shorts | 9:16 | check current limit | Title + #shorts |
| Instagram Reels | 9:16 | check current limit | Keep text out of bottom 15% and right edge |
| WhatsApp Status | 9:16 | ~60 s per segment | Under 16 MB is safest |
| LinkedIn | 1:1 or 16:9 | ~10 min | Captions essential |
Platform limits change: check before promising a length.
