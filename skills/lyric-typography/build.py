#!/usr/bin/env python3
"""Build a word-timed kinetic lyric typography animation (silent video)."""
import json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "kit"))
import anim

DEFAULTS = {
    "audio": "", "duration": None, "fps": 120, "width": 1080, "height": 1920,
    "lines": [], "background": "#09090d", "foreground": "#f5f2ee",
    "accent": "#c9a7ff", "font": "Inter Tight", "font_size": 112,
    "align": "center", "kicker": "", "credit": "", "hold": 0, "out": None
}

def check(spec):
    if not isinstance(spec.get("lines"), list) or not spec["lines"]:
        sys.exit('spec: "lines" must be a non-empty array')
    fps = spec.get("fps", 120)
    if not isinstance(fps, int) or not 24 <= fps <= 120:
        sys.exit('spec: "fps" must be an integer from 24 to 120')
    duration = spec.get("duration")
    if not isinstance(duration, (int, float)) or not math.isfinite(duration) or duration <= 0:
        sys.exit('spec: "duration" must be a positive number in seconds')
    for i, line in enumerate(spec["lines"]):
        if not isinstance(line, dict) or not isinstance(line.get("words"), list) or not line["words"]:
            sys.exit(f"spec: line {i} needs a non-empty words array")
        ls, le = line.get("start"), line.get("end")
        if not isinstance(ls, (int, float)) or not isinstance(le, (int, float)) or not ls < le <= duration:
            sys.exit(f"spec: line {i} needs valid start/end within duration")
        joined = " ".join(str(w.get("text", "")) for w in line["words"])
        if line.get("text") and " ".join(line["text"].split()) != " ".join(joined.split()):
            sys.exit(f"spec: line {i} text must match its word tokens in order")
        previous = ls
        for j, word in enumerate(line["words"]):
            a, b = word.get("start"), word.get("end")
            if not isinstance(word.get("text"), str) or not word["text"].strip():
                sys.exit(f"spec: line {i}, word {j} needs text")
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or not (ls <= a < b <= le):
                sys.exit(f"spec: line {i}, word {j} has invalid timestamps")
            if a < previous - 0.001:
                sys.exit(f"spec: line {i}, word {j} starts before the previous word ends")
            previous = b

if __name__ == "__main__":
    anim.build(HERE / "template.html", DEFAULTS,
               duration=lambda s: float(s["duration"]), check=check)
