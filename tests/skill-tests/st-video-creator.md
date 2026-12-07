# Scenarios: st-video-creator

## Should trigger
1. "Make a video: 5 AI tools every small business should know."
2. "एक 60 सेकंड का हिंदी वीडियो बनाओ: डिजिटल पेमेंट में धोखाधड़ी से कैसे बचें"
3. "Turn my presentation into a YouTube video with my voice."

## Should not trigger
1. "Recommend a video editor app."
2. "What is a codec?"

## Expected behaviour
- [ ] Picks type, language, format and length from the title; asks at most about the voice.
- [ ] Writes a hook in the first 3 seconds; storyboard JSON with suitable layouts.
- [ ] Uses own recordings / chosen voice via make_voiceover.py; asks before spending paid credits.
- [ ] Renders preview then final with render_video.py; checks frames and ffprobe.
- [ ] Delivers MP4, SRT, chapters, thumbnail, title, description and hashtags.

## Offline check
Unit test renders a 2-scene video when ffmpeg is available and checks the outputs.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
