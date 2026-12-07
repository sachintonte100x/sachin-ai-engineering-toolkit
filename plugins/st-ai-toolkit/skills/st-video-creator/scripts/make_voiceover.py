#!/usr/bin/env python3
"""st-video-creator: attach a voiceover to every scene of a storyboard.

Sources (best quality first):
  --recordings DIR   Your own recordings named scene01.*, scene02.* ... (mp3/wav/m4a). Best and most authentic.
  --engine edge      Free Microsoft neural voices via the edge-tts package (internet needed, pip install edge-tts).
                     Hindi: hi-IN-SwaraNeural (female), hi-IN-MadhurNeural (male); English India: en-IN-NeerjaNeural, en-IN-PrabhatNeural
  --engine windows   Offline Windows voices (System.Speech). Hindi needs a Hindi voice installed in Windows settings.
  --engine say       macOS 'say'.     --engine espeak   espeak-ng (Linux, robotic).
ElevenLabs or other studio voices: generate one file per scene, put them in a folder and use --recordings.

The script writes a new storyboard (default: <name>.voiced.json) whose scenes point to the audio files;
render_video.py then times each scene to its audio automatically.

Usage:
  python make_voiceover.py storyboard.json --recordings recordings/
  python make_voiceover.py storyboard.json --engine edge --voice hi-IN-MadhurNeural --rate +8%
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys


def scene_text(s: dict) -> str:
    return (s.get("narration") or " ".join(filter(None, [s.get("heading"), s.get("text")])) or "").replace("*", "").strip()


def from_recordings(scenes, folder, outdir):
    files = {}
    for path in glob.glob(os.path.join(folder, "*")):
        stem = os.path.splitext(os.path.basename(path))[0].lower().replace("_", "").replace("-", "").replace(" ", "")
        digits = "".join(ch for ch in stem if ch.isdigit())
        if stem.startswith("scene") and digits:
            files[int(digits)] = path
    used = 0
    for i, s in enumerate(scenes, 1):
        if i in files:
            s["voiceover"] = os.path.relpath(files[i], outdir); s.pop("duration", None); used += 1
    return used


def tts_edge(text, voice, rate, out):
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        raise SystemExit("edge-tts not installed: pip install edge-tts   (needs internet access)")
    cmd = [sys.executable, "-m", "edge_tts", "--voice", voice, "--text", text, "--write-media", out]
    if rate:
        cmd += [f"--rate={rate}"]
    subprocess.run(cmd, check=True, capture_output=True)


def tts_windows(text, voice, rate, out):
    ps = shutil.which("powershell") or shutil.which("pwsh")
    if not ps:
        raise SystemExit("PowerShell not found (the 'windows' engine works on Windows only).")
    safe = text.replace("'", "''")
    sel = f"$s.SelectVoice('{voice}');" if voice else ""
    r = int(rate.strip('%+')) // 10 if rate else 0
    script = ("Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
              f"{sel} $s.Rate = {r}; $s.SetOutputToWaveFile('{out}'); $s.Speak('{safe}'); $s.Dispose()")
    subprocess.run([ps, "-NoProfile", "-Command", script], check=True, capture_output=True)


def tts_say(text, voice, rate, out):
    aiff = out.replace(".wav", ".aiff")
    cmd = ["say", "-o", aiff] + (["-v", voice] if voice else []) + [text]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", aiff, out], check=True); os.remove(aiff)


def tts_espeak(text, voice, rate, out):
    exe = shutil.which("espeak-ng") or shutil.which("espeak")
    if not exe:
        raise SystemExit("espeak-ng not installed.")
    subprocess.run([exe, "-v", voice or "en", "-w", out, text], check=True)


ENGINES = {"edge": (tts_edge, ".mp3"), "windows": (tts_windows, ".wav"), "say": (tts_say, ".wav"), "espeak": (tts_espeak, ".wav")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("storyboard")
    ap.add_argument("--recordings", help="Folder with scene01.mp3, scene02.wav ...")
    ap.add_argument("--engine", choices=sorted(ENGINES))
    ap.add_argument("--voice", help="Voice name for the engine")
    ap.add_argument("--rate", help="Speaking rate, e.g. +8%% (edge) or +20 (windows)")
    ap.add_argument("--outdir", help="Where to save generated audio (default: voiceover/ next to the storyboard)")
    ap.add_argument("-o", "--output", help="Output storyboard path (default: <name>.voiced.json)")
    a = ap.parse_args(argv)
    if not a.recordings and not a.engine:
        ap.error("choose --recordings DIR or --engine")
    with open(a.storyboard, encoding="utf-8") as fh:
        sb = json.load(fh)
    base = os.path.dirname(os.path.abspath(a.storyboard))
    scenes = sb["scenes"]
    if a.recordings:
        folder = a.recordings if os.path.isabs(a.recordings) else os.path.join(base, a.recordings)
        n = from_recordings(scenes, folder, base)
        print(f"Matched {n} of {len(scenes)} scenes to recordings in {folder}")
    else:
        fn, ext = ENGINES[a.engine]
        outdir = a.outdir or os.path.join(base, "voiceover")
        os.makedirs(outdir, exist_ok=True)
        if a.engine == "edge" and not a.voice:
            a.voice = "hi-IN-MadhurNeural" if any("ऀ" <= ch <= "ॿ" for s in scenes for ch in scene_text(s)) else "en-IN-PrabhatNeural"
        for i, s in enumerate(scenes, 1):
            text = scene_text(s)
            if not text:
                continue
            out = os.path.join(outdir, f"scene{i:02d}{ext}")
            fn(text, a.voice, a.rate, out)
            s["voiceover"] = os.path.relpath(out, base); s.pop("duration", None)
            print(f"scene {i:02d}: {os.path.basename(out)}")
    out_path = a.output or os.path.splitext(a.storyboard)[0] + ".voiced.json"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(sb, fh, ensure_ascii=False, indent=2)
    print(f"Wrote {out_path}. Next: python render_video.py {os.path.basename(out_path)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
