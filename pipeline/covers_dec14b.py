# Dedicated covers for Dec 12 batch 2 (1080x1920 IG, 1280x720 YT). Backgrounds are scenes drawn by our own renderer.
import os, sys
os.environ.setdefault("PLATFORM", "ig")
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import render_dec14b as R, render4 as k
import types
C = types.ModuleType("C"); _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")).read()
C.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")
exec(_src.split('make("24_')[0], C.__dict__)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reels", "2026-12-14", "covers"); os.makedirs(OUT, exist_ok=True)
C.OUT = OUT
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out4")

def scene_png(scene, t, name):
    im = Image.new("RGBA", (k.W, k.H), k.DARK + (255,)); d = ImageDraw.Draw(im)
    k.SCENES[scene](d, t, 4.0); p = os.path.join(BG, name); im.convert("RGB").save(p); return "../out4/" + name

C.make("37_nasa_agencies_ai_hacking_wave", scene_png("na_hook", 3.8, "na_bg.png"), 0, 0.5,
       [("NASA HACKED?", C.WHITE, True), ("+80 US AGENCIES", C.YEL, False), ("BY AI HACKERS", C.RED, True)], "REPORTED · REUTERS")
C.make("38_mailbird_update_shipped_malware", scene_png("mb_hook", 3.8, "mb_bg.png"), 0, 0.5,
       [("OFFICIAL UPDATE", C.WHITE, False), ("HAD", C.YEL, True), ("MALWARE", C.RED, True)], "MAILBIRD CONFIRMED · WINDOWS")
C.make("39_uk_blames_russia_energy_cyberattack", scene_png("uk_hook", 3.8, "uk_bg.png"), 0, 0.5,
       [("RUSSIA HACKED", C.WHITE, True), ("UK ENERGY?", C.YEL, True), ("UK SAYS YES", C.RED, True)], "FSB UNIT SANCTIONED")
print("covers ok")
