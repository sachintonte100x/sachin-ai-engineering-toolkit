# Voice, music and visual assets

## Voice options (best first)
1. **Your own voice** — most trusted and natural. Record each scene separately on a phone in a quiet room (Voice Recorder app), 30 cm from the mouth, name files `scene01.m4a`, `scene02.m4a` … then:
   `python make_voiceover.py storyboard.json --recordings recordings/`
   Clean-up (optional): `ffmpeg -i in.m4a -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5" out.mp3`
2. **Studio AI voice (ElevenLabs etc.)** — very natural, uses paid credits. Confirm the cost, generate one file per scene with the same voice, save as `recordings/sceneNN.mp3`.
3. **Free neural TTS (edge-tts)** — good quality, needs internet: `pip install edge-tts`, then `--engine edge --voice hi-IN-MadhurNeural` (Hindi male), `hi-IN-SwaraNeural` (Hindi female), `en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`. Speed with `--rate +8%`.
4. **System voices** — offline but robotic (`--engine windows`, `say`, `espeak`). Fine for drafts.

Never imitate a real person's voice without their written consent.

## Music
- Royalty-free sources: YouTube Audio Library, Pixabay Music, Free Music Archive (check each track's licence and attribution rules).
- Volume 0.10–0.20 under speech (ducking is automatic); 0.5+ for music-only videos.
- Avoid copyrighted film songs — platforms mute or block them.

## Visuals
- Your photos and screen recordings (best for trust).
- Licensed stock: Pexels, Pixabay, Unsplash (check licences; no trademarks/logos in commercial use without rights).
- AI-generated images: only if the user has a tool and rights; avoid real people's likeness.
- Charts: matplotlib PNG at the video resolution; use as image background with `motion: none`.
- Screen recordings: Windows `Win+Alt+R` (Xbox Game Bar) or OBS Studio; use as `{"video": "clip.mp4"}`.

## Fonts
| Language | Windows | Free download |
|---|---|---|
| English | Segoe UI, Arial, Bahnschrift | Inter, Poppins, Montserrat |
| Hindi | Nirmala UI | Noto Sans Devanagari, Mukta, Hind, Baloo 2 |
Put TTF files in `fonts/` and set `"fonts_dir": "fonts"`; use the font's family name in `theme.font`.

## Useful ffmpeg one-liners
- Trim: `ffmpeg -ss 00:00:05 -to 00:00:20 -i in.mp4 -c copy out.mp4`
- Compress for WhatsApp: `ffmpeg -i in.mp4 -vf scale=-2:1280 -c:v libx264 -crf 28 -preset veryfast -c:a aac -b:a 96k out.mp4`
- Extract audio: `ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 audio.mp3`
- Burn existing SRT: `ffmpeg -i in.mp4 -vf subtitles=captions.srt out.mp4`
- GIF preview: `ffmpeg -i in.mp4 -t 4 -vf "fps=12,scale=480:-1" preview.gif`
