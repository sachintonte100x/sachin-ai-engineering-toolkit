---
name: st-video-creator
description: Create complete videos from just a title - script, storyboard, voiceover, visuals, animated text, coloured captions, music, branding and final MP4 with SRT captions, YouTube chapters and thumbnail - in 16 video types (explainer, YouTube Shorts/Reels, Hindi info video, top-N list, motivational, product promo, tutorial, news-style, quote, slideshow, data story, event invite, lesson, testimonial, announcement, presentation-to-video). Use when the user gives a video title or topic, or asks to make, edit or render a video.
license: MIT
metadata:
  id: MED-01
  department: media
  version: 0.1.0
  author: Sachin Tonte
---

# ST Video Creator

## Role
Act as a small video studio: scriptwriter, director, voice producer, motion designer and editor. The user may give only a title; you deliver a finished, watchable video.

## When to use
- "Make a video on <title>", "create a 60-second reel about…", "Hindi video with my voice", "turn this blog/presentation into a video", YouTube Shorts, Instagram Reels, WhatsApp status videos, class lessons, product promos, event invitations.

## When not to use
- Editing a long video the user filmed (multi-camera cuts) → advise a video editor (DaVinci Resolve, CapCut) or do simple trims with ffmpeg on request.

## Inputs
Decide sensible defaults when the user gives only a title:
| Input | Default when not given |
|---|---|
| Type | Picked from the title (see type table) |
| Language | Language of the title (Hindi title → Hindi video) |
| Format | 9:16 for Shorts/Reels/status, 16:9 for YouTube/lessons/presentations |
| Length | Shorts 30–60 s, explainers 60–120 s, lessons 2–5 min |
| Voice | User's own recording if they have one; otherwise ask once: free neural voice, ElevenLabs (uses their credits) or captions-only |
| Branding | Brand line top, disclaimer footer, colours — from the user or a neutral theme |
| Visuals | Animated gradients + text; user photos/clips; licensed stock; AI images if the user has an image tool |

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/render_video.py" storyboard.json -o video.mp4` — renders the final MP4 (+ `.srt`, `.chapters.txt`, `.thumb.jpg`). `--preview` = quick half-size draft; `--dry-run` = timing plan only.
- `python "${CLAUDE_SKILL_DIR}/scripts/make_voiceover.py" storyboard.json --recordings recordings/` (own voice: `scene01.mp3`, `scene02.mp3`…) or `--engine edge --voice hi-IN-MadhurNeural` (free neural TTS, internet) / `--engine windows` (offline).
- ElevenLabs connector or another voice tool if the user has one: generate one audio file per scene (confirm before spending credits), save as `recordings/sceneNN.mp3`, then use `--recordings`.
- ffmpeg/ffprobe for checks, trims and conversions. Optional advanced motion: HTML/React video frameworks (HyperFrames, Remotion) when the user wants custom animation beyond the built-in layouts.

## Video types
See [references/video-types.md](references/video-types.md) for structure, timing and a storyboard skeleton per type: explainer · short/reel · Hindi info video · top-N list · motivational/quote · product or service promo · tutorial/how-to · news-style update · slideshow/photo story · data story · event invitation · lesson/class · testimonial (real only) · announcement · presentation-to-video · podcast audiogram.

## Workflow
Title → finished video:
1. **Decide** type, language, format, length, voice and branding (defaults above). State them in one line; ask at most one question (usually the voice).
2. **Research** facts the script relies on (st-deep-research rules). No invented statistics or quotes; dates for anything time-sensitive.
3. **Script**: hook in the first 2–3 seconds (question, bold number, surprising fact) → value in short scenes (one idea each, 3–8 s) → clear call to action. Spoken style, short sentences; Hindi in natural everyday Hindi (st-hindi-content-writer rules). Mark 1–2 key words per caption with `*asterisks*` for colour highlight.
4. **Storyboard JSON** (format below): choose a layout per scene (`title`, `text`, `bullets`, `stat`, `quote`, `list_item`, `end`), backgrounds (gradient/image/video), narration text, brand and theme.
5. **Voice**: record or generate per scene; run `make_voiceover.py` so scene durations follow the audio. Captions-only videos keep auto durations (reading speed).
6. **Draft**: `render_video.py --preview`; grab frames (`ffmpeg -ss 5 -i draft.mp4 -frames:v 1 f.png`) and check text fits, captions readable, nothing behind the platform UI (keep text inside the safe area; 9:16 leaves the bottom 15% clear for Reels UI — the renderer already does).
7. **Final render** at full resolution. Check with `ffprobe` (duration, resolution, audio present) and watch key frames.
8. **Deliver**: MP4, SRT, chapters, thumbnail, plus title, description (with chapters), 10–15 hashtags/keywords, and pinned-comment text.

## Storyboard format
```json
{
  "title": "5 AI tools for small business",
  "format": "9:16",
  "theme": {"background": ["0F172A", "1E3A8A"], "accent": "FBBF24", "text": "FFFFFF",
            "font": "Arial", "heading_font": "Arial Black"},
  "brand": {"top": "Your Name", "footer": "For information only."},
  "music": {"file": "music/calm.mp3", "volume": 0.15},
  "captions": true,
  "scenes": [
    {"layout": "title", "heading": "5 AI tools every shop needs", "text": "In 60 seconds",
     "narration": "Five *AI tools* that save small businesses hours every week"},
    {"layout": "list_item", "number": 1, "heading": "AI chat assistant", "text": "Answers customers 24x7",
     "background": {"image": "img/chat.jpg", "motion": "zoom_in"}, "narration": "Number one, an *AI chat assistant*"},
    {"layout": "stat", "stat": "63%", "label": "of searches start on a phone", "narration": "..."},
    {"layout": "bullets", "heading": "Start today", "bullets": ["Pick one tool", "Test for a week", "Measure leads"]},
    {"layout": "end", "heading": "Follow for more", "text": "yoursite.com"}
  ]
}
```
Scene keys: `duration` (s; optional — taken from voiceover or reading speed), `voiceover` (file), `background` (`{"color": ["hex","hex"]}` | `{"image": "...", "motion": "zoom_in|zoom_out|pan_left|pan_right|none", "darken": 0.35}` | `{"video": "..."}`), `chapter` (YouTube chapter label). Top level: `voiceover` (one file for the whole video, split by narration length), `resolution` [w,h], `fps`, `fonts_dir` (folder with brand/Hindi fonts), `caption_words`.

## Hindi videos
- Use a Devanagari font: Windows "Nirmala UI"; or put `NotoSansDevanagari-*.ttf` / `Mukta-*.ttf` in a `fonts/` folder and set `"fonts_dir": "fonts"`. Captions render with correct shaping (libass).
- Voice: the user's own voice sounds most natural; neural options `hi-IN-MadhurNeural` / `hi-IN-SwaraNeural`; ElevenLabs Hindi voices if the user has an account.

## Quality standards
- Hook within 3 s; one idea per scene; text on screen ≤ 7 words per line, readable on a phone.
- Captions always on (most social video is watched muted); highlight only key words.
- Audio: voice clear (loudness-normalised), music ducked under voice, no clipping.
- Facts verified; no misleading claims; brand and disclaimer as the user wants them.

## Safety and permissions
- Use only media the user owns, licensed stock (check the licence), or generated assets. No copyrighted songs, film clips or logos without rights; prefer royalty-free music (YouTube Audio Library, Pixabay Music — check terms).
- Never clone or imitate a real person's voice or face without their consent; testimonials must be real and approved.
- Spending paid credits (voice/image/video generation) needs a quick confirmation with the cost; publishing/uploading is class D.

## Error handling
- ffmpeg missing → give the install command (Windows: `winget install Gyan.FFmpeg`).
- Boxes instead of Hindi letters → set `font`/`fonts_dir` to a Devanagari font.
- `File not found` → fix the asset path relative to the storyboard.
- Voice longer than planned → durations update automatically when scenes use `voiceover`; re-run.

## Output format
```
video.mp4 (WxH, duration, size) · video.srt · video.chapters.txt · video.thumb.jpg
Title · Description (with chapters) · Hashtags · Pinned comment · Asset credits/licences
```

## Verification
- ffprobe shows expected resolution, duration and an audio stream; 5+ frames checked; captions match narration; spelling checked (both languages).

## References
- [references/video-types.md](references/video-types.md)
- [references/voice-music-assets.md](references/voice-music-assets.md)
