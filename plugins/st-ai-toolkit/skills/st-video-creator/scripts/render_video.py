#!/usr/bin/env python3
"""st-video-creator: render a finished MP4 from a storyboard JSON with ffmpeg.

What it does
  * Backgrounds per scene: animated gradient, photo with Ken Burns zoom/pan, or video clip (looped/cropped, darkened)
  * Animated text via ASS subtitles (correct Hindi/Devanagari shaping through libass):
      layouts: title, text, bullets (staggered), stat (big number), quote, list_item, end
  * Coloured, boxed, word-chunk captions from each scene's narration (*word* = highlighted in accent colour)
  * Brand line at the top, disclaimer/footer at the bottom, optional progress bar
  * Audio: per-scene voiceover files, or one voiceover file split across scenes, plus background music
    looped, faded and automatically ducked under the voice
  * Formats: 16:9 (YouTube), 9:16 (Shorts/Reels), 1:1, 4:5 — or any custom size
  * Extra outputs: .srt captions, chapters.txt (YouTube chapters), thumbnail .jpg

Requires: ffmpeg + ffprobe on PATH (with libass, standard in most builds).

Usage
  python render_video.py storyboard.json -o video.mp4
  python render_video.py storyboard.json --preview        # fast half-resolution draft
  python render_video.py storyboard.json --dry-run        # write subtitles and plan only

See SKILL.md for the storyboard format.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

FORMATS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350)}
DEFAULT_THEME = {"background": ["0F172A", "1E3A8A"], "text": "FFFFFF", "accent": "FBBF24", "muted": "CBD5E1",
                 "caption_text": "FFFFFF", "caption_box": "000000", "caption_box_alpha": 0.55,
                 "font": "Arial", "heading_font": None, "progress_bar": True}


# ----------------------------------------------------------------- helpers
def run(cmd: list[str], cwd: str | None = None) -> None:
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if res.returncode != 0:
        tail = "\n".join(res.stderr.strip().splitlines()[-15:])
        raise SystemExit(f"ffmpeg failed: {' '.join(cmd[:6])} ...\n{tail}")


def probe_duration(path: str) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        raise SystemExit(f"Cannot read duration of {path}")


def ass_color(hex_rgb: str, alpha: float = 0.0) -> str:
    """'FBBF24' -> '&H00 24 BF FB' (ASS is AABBGGRR, alpha 00=opaque)."""
    h = hex_rgb.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    a = f"{int(round(alpha * 255)):02X}"
    return f"&H{a}{b}{g}{r}".upper()


def ass_text(s: str) -> str:
    s = str(s).replace("\\", "\\\\").replace("{", "(").replace("}", ")")
    return s.replace("\n", "\\N")


def ts(t: float) -> str:
    t = max(t, 0)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def srt_ts(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms % 3600000 // 60000:02d}:{ms % 60000 // 1000:02d},{ms % 1000:03d}"


def wrap(text: str, width: int) -> str:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return "\n".join(lines)


def resolve(path: str | None, base: str) -> str | None:
    if not path:
        return None
    p = path if os.path.isabs(path) else os.path.join(base, path)
    if not os.path.exists(p):
        raise SystemExit(f"File not found: {path}")
    return os.path.abspath(p)


def parse_highlights(text: str) -> list[tuple[str, bool]]:
    """Split narration into (word, highlighted) pairs. *one* or *several words* are highlighted;
    the asterisks are removed and punctuation next to them is kept."""
    out: list[tuple[str, bool]] = []
    on = False
    for raw in text.split():
        word = raw
        starts = word.startswith("*")
        core = word.rstrip(".,!?;:।\"'")
        ends = core.endswith("*") and (len(core) > 1 or not starts)
        hi = on or starts
        word = word.replace("*", "")
        if word:
            out.append((word, hi))
        if starts and not ends:
            on = True
        if ends:
            on = False
    return out


# ----------------------------------------------------------------- planning
def plan_timeline(sb: dict, base: str) -> list[dict]:
    scenes = sb["scenes"]
    vo_global = resolve(sb.get("voiceover"), base)
    for s in scenes:
        s["_vo"] = resolve(s.get("voiceover"), base)
        if s.get("duration") is None and s["_vo"]:
            s["duration"] = round(probe_duration(s["_vo"]) + s.get("pad", 0.5), 2)
    missing = [s for s in scenes if s.get("duration") is None]
    if missing:
        if vo_global:
            total = probe_duration(vo_global) + 0.5
            known = sum(s["duration"] for s in scenes if s.get("duration") is not None)
            weights = [max(len(s.get("narration") or s.get("text") or s.get("heading") or "x"), 10) for s in missing]
            for s, w in zip(missing, weights):
                s["duration"] = round(max((total - known) * w / sum(weights), 1.5), 2)
        else:
            for s in missing:  # reading speed ~ 15 characters per second, min 3 s
                words = " ".join(str(s.get(k, "")) for k in ("heading", "text", "narration")) + " ".join(s.get("bullets", []))
                s["duration"] = round(max(3.0, len(words) / 15 + 1.5), 2)
    t = 0.0
    for s in scenes:
        s["_start"], s["_end"] = t, t + float(s["duration"])
        t = s["_end"]
    return scenes


# ----------------------------------------------------------------- subtitles (all on-screen text)
def build_ass(sb: dict, scenes: list[dict], W: int, H: int, theme: dict) -> tuple[str, list[tuple[float, float, str]]]:
    vertical = H > W
    font = theme["font"]; hfont = theme.get("heading_font") or font
    base = min(W, H)
    sz = {"brand": int(base * 0.032), "footer": int(base * 0.022), "heading": int(base * (0.085 if vertical else 0.075)),
          "body": int(base * 0.045), "stat": int(base * 0.20), "caption": int(base * (0.055 if vertical else 0.045)),
          "bullet": int(base * 0.047)}
    T, A, M = ass_color(theme["text"]), ass_color(theme["accent"]), ass_color(theme["muted"])
    CB = ass_color(theme["caption_box"], 1 - theme["caption_box_alpha"])
    CT = ass_color(theme["caption_text"])
    outline = ass_color("000000", 0.35)
    styles = [
        # Name, Font, Size, Primary, Secondary, Outline, Back, Bold, Italic, U, S, ScX, ScY, Sp, Angle, BorderStyle, Outline, Shadow, Align, ML, MR, MV
        f"Style: Brand,{hfont},{sz['brand']},{A},{A},{outline},{outline},-1,0,0,0,100,100,1,0,1,1.5,0,8,40,40,{int(H*0.035)},1",
        f"Style: Footer,{font},{sz['footer']},{M},{M},{outline},{outline},0,0,0,0,100,100,0,0,1,1,0,2,60,60,{int(H*0.02)},1",
        f"Style: Heading,{hfont},{sz['heading']},{T},{T},{outline},{outline},-1,0,0,0,100,100,0,0,1,2.5,1,5,80,80,0,1",
        f"Style: Body,{font},{sz['body']},{T},{T},{outline},{outline},0,0,0,0,100,100,0,0,1,1.8,0,5,100,100,0,1",
        f"Style: Bullet,{font},{sz['bullet']},{T},{T},{outline},{outline},0,0,0,0,100,100,0,0,1,1.8,0,4,100,80,0,1",
        f"Style: Stat,{hfont},{sz['stat']},{A},{A},{outline},{outline},-1,0,0,0,100,100,0,0,1,3,1,5,40,40,0,1",
        f"Style: Caption,{hfont},{sz['caption']},{CT},{A},{CB},{CB},-1,0,0,0,100,100,0,0,3,14,0,2,80,80,{int(H*(0.16 if vertical else 0.11))},1",
    ]
    ev: list[str] = []
    captions: list[tuple[float, float, str]] = []
    cx, cy = W // 2, H // 2

    def add(start, end, style, text, extra=""):
        ev.append(f"Dialogue: 0,{ts(start)},{ts(end)},{style},,0,0,0,,{extra}{text}")

    total_end = scenes[-1]["_end"] if scenes else 0
    brand = sb.get("brand", {})
    if brand.get("top"):
        add(0, total_end, "Brand", ass_text(brand["top"]))
    if brand.get("footer"):
        add(0, total_end, "Footer", ass_text(wrap(brand["footer"], 70 if not vertical else 40)))

    for s in scenes:
        st, en = s["_start"], s["_end"]
        lay = s.get("layout", "text")
        fade = r"{\fad(350,250)}"
        head = s.get("heading")
        head_w = 22 if vertical else 32
        if lay in ("title", "end"):
            if head:
                add(st, en, "Heading", ass_text(wrap(head, head_w)),
                    rf"{{\fad(400,300)\move({cx},{cy + 60},{cx},{cy - int(H*0.04)},0,500)}}")
            if s.get("text"):
                add(st + 0.4, en, "Body", ass_text(wrap(s["text"], 40 if not vertical else 26)),
                    rf"{{\fad(400,300)\pos({cx},{cy + int(H*0.12)})\c{A}}}")
        elif lay == "stat":
            add(st, en, "Stat", ass_text(s.get("stat", "")), rf"{{\fad(300,250)\pos({cx},{cy - int(H*0.06)})\fscx60\fscy60\t(0,450,\fscx100\fscy100)}}")
            if s.get("label"):
                add(st + 0.3, en, "Body", ass_text(wrap(s["label"], 36 if not vertical else 24)), rf"{{\fad(300,250)\pos({cx},{cy + int(H*0.13)})}}")
            if head:
                add(st, en, "Heading", ass_text(wrap(head, head_w)), rf"{{\fad(300,250)\pos({cx},{int(H*0.2)})\fs{int(sz['heading']*0.7)}}}")
        elif lay == "quote":
            add(st, en, "Heading", ass_text("“" + wrap(s.get("text", ""), 30 if not vertical else 20) + "”"),
                rf"{{\fad(500,300)\pos({cx},{cy - int(H*0.03)})\i1\fs{int(sz['heading']*0.75)}}}")
            if s.get("author"):
                add(st + 0.5, en, "Body", ass_text("— " + s["author"]), rf"{{\fad(300,250)\pos({cx},{cy + int(H*0.18)})\c{A}}}")
        elif lay == "bullets":
            if head:
                add(st, en, "Heading", ass_text(wrap(head, head_w)), rf"{{\fad(300,250)\pos({cx},{int(H*(0.22 if vertical else 0.2))})\fs{int(sz['heading']*0.8)}}}")
            items = s.get("bullets", [])
            gap = (en - st - 0.6) / max(len(items), 1)
            y0 = int(H * (0.36 if vertical else 0.36))
            step = int(H * (0.085 if vertical else 0.1))
            for k, b in enumerate(items):
                t0 = st + 0.5 + k * min(gap, 1.2)
                add(t0, en, "Bullet", ass_text(wrap(b, 28 if vertical else 48)),
                    rf"{{\fad(250,200)\move({int(W*0.08)-40},{y0 + k*step},{int(W*0.08)},{y0 + k*step},0,300)\c{T}}}{{\c{A}}}● {{\c{T}}}")
        elif lay == "list_item":
            if s.get("number") is not None:
                add(st, en, "Stat", ass_text(str(s["number"])), rf"{{\fad(250,200)\pos({cx},{int(H*0.3)})\fs{int(sz['stat']*0.7)}}}")
            if head:
                add(st + 0.2, en, "Heading", ass_text(wrap(head, head_w)), rf"{{\fad(300,250)\pos({cx},{int(H*0.5)})}}")
            if s.get("text"):
                add(st + 0.5, en, "Body", ass_text(wrap(s["text"], 40 if not vertical else 26)), rf"{{\fad(300,250)\pos({cx},{int(H*0.65)})}}")
        else:  # text / image layouts
            if head:
                add(st, en, "Heading", ass_text(wrap(head, head_w)), rf"{{\fad(350,250)\pos({cx},{int(H*(0.3 if s.get('text') else 0.45))})}}")
            if s.get("text"):
                add(st + 0.3, en, "Body", ass_text(wrap(s["text"], 42 if not vertical else 26)), rf"{{\fad(350,250)\pos({cx},{int(H*0.55)})}}")

        # captions from narration
        narration = s.get("narration")
        if narration and sb.get("captions", True):
            tokens = parse_highlights(narration)
            per = sb.get("caption_words", 4 if vertical else 7)
            chunks = [tokens[i:i + per] for i in range(0, len(tokens), per)]
            if len(chunks) > 1 and len(chunks[-1]) == 1:  # no lonely one-word caption at the end
                last = chunks.pop()
                chunks[-1] += last
            lengths = [sum(len(w) for w, _ in c) + len(c) for c in chunks]
            span = max(en - st - 0.2, 0.5)
            t = st + 0.1
            for c, ln in zip(chunks, lengths):
                d = span * ln / sum(lengths)
                plain = " ".join(w for w, _ in c)
                styled = " ".join((rf"{{\c{A}}}{ass_text(w)}{{\c{CT}}}" if hi else ass_text(w)) for w, hi in c)
                add(t, t + d, "Caption", styled, r"{\fad(80,60)}")
                captions.append((t, t + d, plain))
                t += d

    header = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2",
        "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        *styles, "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    return "\n".join(header + ev) + "\n", captions


# ----------------------------------------------------------------- video & audio
def render_background(s: dict, i: int, W: int, H: int, fps: int, theme: dict, base: str, work: str, quick: bool) -> str:
    out = os.path.join(work, f"bg_{i:03d}.mp4")
    d = float(s["duration"])
    bg = s.get("background") or {"color": theme["background"]}
    enc = ["-c:v", "libx264", "-preset", "ultrafast" if quick else "veryfast", "-crf", "23" if quick else "18",
           "-pix_fmt", "yuv420p", "-r", str(fps), "-an"]
    fade = f"fade=t=in:st=0:d=0.25,fade=t=out:st={max(d - 0.25, 0):.2f}:d=0.25"
    shade = f"drawbox=x=0:y=0:w=iw:h=ih:color=black@{bg.get('darken', 0.35)}:t=fill"
    if bg.get("image"):
        img = resolve(bg["image"], base)
        frames = int(math.ceil(d * fps))
        motion = bg.get("motion", "zoom_in")
        z = {"zoom_in": "min(zoom+0.0009,1.18)", "zoom_out": "if(eq(on,0),1.18,max(zoom-0.0009,1.0))",
             "pan_left": "1.12", "pan_right": "1.12", "none": "1"}.get(motion, "min(zoom+0.0009,1.18)")
        x = {"pan_left": f"(iw-iw/zoom)*(1-on/{frames})", "pan_right": f"(iw-iw/zoom)*on/{frames}"}.get(motion, "iw/2-(iw/zoom/2)")
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={fps},{shade},{fade}")
        cmd = ["ffmpeg", "-y", "-loop", "1", "-i", img, "-t", f"{d:.3f}", "-vf", vf] + enc + [out]
    elif bg.get("video"):
        vid = resolve(bg["video"], base)
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},{shade},{fade}"
        cmd = ["ffmpeg", "-y", "-stream_loop", "-1", "-i", vid, "-t", f"{d:.3f}", "-vf", vf] + enc + [out]
    else:
        cols = bg.get("color", theme["background"])
        cols = cols if isinstance(cols, list) else [cols]
        if len(cols) >= 2:
            src = (f"gradients=s={W}x{H}:c0=0x{cols[0].lstrip('#')}:c1=0x{cols[1].lstrip('#')}:"
                   f"x0=0:y0=0:x1={W}:y1={H}:speed=0.008:rate={fps}:duration={d:.3f}")
        else:
            src = f"color=c=0x{cols[0].lstrip('#')}:s={W}x{H}:r={fps}:d={d:.3f}"
        cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i", src, "-t", f"{d:.3f}", "-vf", fade] + enc + [out]
        try:
            run(cmd); return out
        except SystemExit:  # very old ffmpeg without 'gradients'
            src = f"color=c=0x{cols[0].lstrip('#')}:s={W}x{H}:r={fps}:d={d:.3f}"
            cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i", src, "-vf", fade] + enc + [out]
    run(cmd)
    return out


def render_audio(sb: dict, scenes: list[dict], base: str, work: str, total: float) -> str:
    out = os.path.join(work, "audio.m4a")
    vo_global = resolve(sb.get("voiceover"), base)
    music = sb.get("music") or {}
    music_file = resolve(music.get("file"), base) if music else None
    voice = None
    if vo_global:
        voice = vo_global
    elif any(s.get("_vo") for s in scenes):
        parts = []
        for i, s in enumerate(scenes):
            p = os.path.join(work, f"vo_{i:03d}.wav")
            d = float(s["duration"])
            if s.get("_vo"):
                run(["ffmpeg", "-y", "-i", s["_vo"], "-af", f"apad,atrim=0:{d:.3f}", "-ar", "48000", "-ac", "2", p])
            else:
                run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{d:.3f}", p])
            parts.append(p)
        lst = os.path.join(work, "vo_list.txt")
        with open(lst, "w", encoding="utf-8") as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
        voice = os.path.join(work, "voice.wav")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "vo_list.txt", "-c", "copy", "voice.wav"], cwd=work)
    vol = music.get("volume", 0.15)
    fade_out = f"afade=t=out:st={max(total - 2.5, 0):.2f}:d=2.5"
    if voice and music_file:
        fc = (f"[1:a]volume={vol},aloop=loop=-1:size=2e9,atrim=0:{total:.3f},{fade_out}[m];"
              f"[0:a]apad,atrim=0:{total:.3f},asplit=2[v1][v2];"
              f"[m][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
              f"[v2][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]")
        cmd = ["ffmpeg", "-y", "-i", voice, "-i", music_file, "-filter_complex", fc, "-map", "[a]"]
    elif voice:
        cmd = ["ffmpeg", "-y", "-i", voice, "-af", f"apad,atrim=0:{total:.3f},loudnorm=I=-16:TP=-1.5:LRA=11"]
    elif music_file:
        cmd = ["ffmpeg", "-y", "-stream_loop", "-1", "-i", music_file, "-af", f"volume={max(vol, 0.5)},atrim=0:{total:.3f},{fade_out}"]
    else:
        cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}"]
    run(cmd + ["-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", out])
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("storyboard")
    ap.add_argument("-o", "--output")
    ap.add_argument("--preview", action="store_true", help="Half resolution, fast encode")
    ap.add_argument("--dry-run", action="store_true", help="Only write subtitles, SRT, chapters and the timing plan")
    ap.add_argument("--keep-temp", action="store_true")
    a = ap.parse_args(argv)
    if not a.dry_run and not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        raise SystemExit("ffmpeg/ffprobe not found. Install from https://ffmpeg.org (Windows: winget install Gyan.FFmpeg).")
    with open(a.storyboard, encoding="utf-8") as fh:
        sb = json.load(fh)
    base = os.path.dirname(os.path.abspath(a.storyboard))
    theme = {**DEFAULT_THEME, **sb.get("theme", {})}
    W, H = sb.get("resolution") or FORMATS.get(sb.get("format", "16:9"), FORMATS["16:9"])
    if a.preview:
        W, H = W // 2 // 2 * 2, H // 2 // 2 * 2
    fps = int(sb.get("fps", 30 if not a.preview else 24))
    scenes = plan_timeline(sb, base)
    total = scenes[-1]["_end"]
    out = a.output or os.path.splitext(a.storyboard)[0] + (".preview.mp4" if a.preview else ".mp4")
    stem = os.path.splitext(out)[0]
    ass, captions = build_ass(sb, scenes, W, H, theme)
    # progress bar as an ASS drawing that grows over time
    if theme.get("progress_bar", True):
        bar_h = max(int(H * 0.006), 4)
        ass += (f"Dialogue: 1,{ts(0)},{ts(total)},Footer,,0,0,0,,{{\\an7\\pos(0,{H - bar_h})\\bord0\\shad0\\c{ass_color(theme['accent'])}"
                f"\\p1\\clip(0,0,0,{H})\\t(0,{int(total*1000)},\\clip(0,0,{W},{H}))}}m 0 0 l {W} 0 {W} {bar_h} 0 {bar_h}{{\\p0}}\n")
    with open(stem + ".srt", "w", encoding="utf-8") as fh:
        for k, (s0, s1, text) in enumerate(captions, 1):
            fh.write(f"{k}\n{srt_ts(s0)} --> {srt_ts(s1)}\n{text}\n\n")
    with open(stem + ".chapters.txt", "w", encoding="utf-8") as fh:
        for s in scenes:
            label = s.get("chapter") or s.get("heading")
            if label:
                m, sec = divmod(int(s["_start"]), 60)
                fh.write(f"{m}:{sec:02d} {label}\n")
    plan = [{"scene": i + 1, "layout": s.get("layout", "text"), "start": round(s["_start"], 2), "end": round(s["_end"], 2),
             "heading": s.get("heading")} for i, s in enumerate(scenes)]
    if a.dry_run:
        with open(stem + ".ass", "w", encoding="utf-8") as fh:
            fh.write(ass)
        print(json.dumps({"size": [W, H], "fps": fps, "duration": round(total, 2), "scenes": plan}, indent=2, ensure_ascii=False))
        return 0
    work = tempfile.mkdtemp(prefix="st_video_")
    try:
        segs = [render_background(s, i, W, H, fps, theme, base, work, a.preview) for i, s in enumerate(scenes)]
        with open(os.path.join(work, "bg_list.txt"), "w", encoding="utf-8") as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in segs)
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "bg_list.txt", "-c", "copy", "bg.mp4"], cwd=work)
        render_audio(sb, scenes, base, work, total)
        with open(os.path.join(work, "subs.ass"), "w", encoding="utf-8") as fh:
            fh.write(ass)
        vf = "ass=subs.ass"
        fonts_dir = sb.get("fonts_dir") or theme.get("fonts_dir")
        if fonts_dir:
            fd = resolve(fonts_dir, base)
            shutil.copytree(fd, os.path.join(work, "fonts"), dirs_exist_ok=True)
            vf = "ass=subs.ass:fontsdir=fonts"
        tmp_out = os.path.join(work, "final.mp4")
        run(["ffmpeg", "-y", "-i", "bg.mp4", "-i", "audio.m4a", "-vf", vf, "-c:v", "libx264",
             "-preset", "ultrafast" if a.preview else "veryfast", "-crf", "23" if a.preview else "19", "-pix_fmt", "yuv420p",
             "-c:a", "copy", "-shortest", "-movflags", "+faststart", "final.mp4"], cwd=work)
        shutil.move(tmp_out, out)
        thumb_t = min(scenes[0]["_start"] + 1.2, total / 2)
        run(["ffmpeg", "-y", "-ss", f"{thumb_t:.2f}", "-i", out, "-frames:v", "1", "-q:v", "2", stem + ".thumb.jpg"])
    finally:
        if not a.keep_temp:
            shutil.rmtree(work, ignore_errors=True)
        else:
            print("Temp files kept in", work)
    size_mb = os.path.getsize(out) / 1e6
    print(json.dumps({"video": out, "size": [W, H], "fps": fps, "duration_s": round(total, 2), "size_mb": round(size_mb, 1),
                      "captions": stem + ".srt", "chapters": stem + ".chapters.txt", "thumbnail": stem + ".thumb.jpg",
                      "scenes": len(scenes)}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
