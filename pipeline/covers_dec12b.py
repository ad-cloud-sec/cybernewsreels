# Dedicated covers for Dec 12 batch 2 (1080x1920 IG, 1280x720 YT). Backgrounds are scenes drawn by our own renderer.
import os, sys
os.environ.setdefault("PLATFORM", "ig")
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import render_dec12b as R, render4 as k
import types
C = types.ModuleType("C"); _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")).read()
C.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")
exec(_src.split('make("24_')[0], C.__dict__)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reels", "2026-12-12", "covers"); os.makedirs(OUT, exist_ok=True)
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out4")

def scene_png(scene, t, name):
    im = Image.new("RGBA", (k.W, k.H), k.DARK + (255,)); d = ImageDraw.Draw(im)
    k.SCENES[scene](d, t, 4.0); p = os.path.join(BG, name); im.convert("RGB").save(p); return "../out4/" + name

C.make("25_samsung_files_leaked_via_partner", scene_png("sm_hook", 3.5, "sm_bg.png"), 0, 0.5,
       [("SAMSUNG FILES", C.WHITE, True), ("LEAKED VIA", C.YEL, False), ("A PARTNER?", C.RED, True)], "REPORTED · 10GB+ OF DOCUMENTS")
C.make("26_deloitte_payroll_breach", scene_png("dl_hook", 3.5, "dl_bg.png"), 0, 0.5,
       [("DELOITTE", C.WHITE, True), ("PAYROLL DATA", C.YEL, False), ("BREACHED", C.RED, True)], "CONFIRMED · US STAFF RECORDS")
C.make("27_us_unemployment_systems_attacked", scene_png("ui_off", 3.8, "ui_bg.png"), 0, 0.5,
       [("17 STATES", C.YEL, True), ("UNEMPLOYMENT SYSTEMS", C.WHITE, False), ("HIT", C.RED, True)], "U.S. · PORTALS TAKEN OFFLINE")
print("covers ok")
