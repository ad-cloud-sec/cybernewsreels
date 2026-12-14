# Dedicated covers for Dec 15 premium batch (1080x1920 IG, 1280x720 YT). Backgrounds are scenes drawn by our own renderer.
import os, sys
os.environ.setdefault("PLATFORM", "ig")
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import render4 as k, subprocess
import types
C = types.ModuleType("C"); _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")).read()
C.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")
exec(_src.split('make("24_')[0], C.__dict__)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reels", "2026-12-15", "covers"); os.makedirs(OUT, exist_ok=True)
C.OUT = OUT
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out4")

def frame_png(slug, t, name):
    p = os.path.join(BG, name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", os.path.join(BG, slug + ".mp4"), "-frames:v", "1", "-vf", "boxblur=14:2,eq=brightness=-0.08", p], check=True)
    return "../out4/" + name

import sys
want = sys.argv[1:]
def mk(slug, t, lines, kick):
    if want and not any(w in slug for w in want): return
    C.make(slug, frame_png(slug, t, slug + "_bg.png"), 0, 0.5, lines, kick)

mk("40_amazon_scam_warning", 1.2, [("DIDN'T ORDER", C.WHITE, True), ("THIS?", C.YEL, True), ("DON'T TAP", C.RED, True)], "AMAZON SCAM WARNING")
mk("41_ana_cargo_halted_cyber", 2.6, [("JAPAN'S AIR CARGO", C.WHITE, False), ("STOPPED", C.RED, True), ("AFTER HACK TRY", C.YEL, True)], "ANA CONFIRMS")
mk("42_korea_keta_breach", 13.0, [("~12,000", C.YEL, True), ("TRAVELERS' DATA", C.WHITE, False), ("EXPOSED", C.RED, True)], "SOUTH KOREA K-ETA SITE")
print("covers ok")
