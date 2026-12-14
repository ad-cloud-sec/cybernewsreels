# Dedicated covers for Dec 12 batch 2 (1080x1920 IG, 1280x720 YT). Backgrounds are scenes drawn by our own renderer.
import os, sys
os.environ.setdefault("PLATFORM", "ig")
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import render_dec14 as R, render4 as k
import types
C = types.ModuleType("C"); _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")).read()
C.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_dec12.py")
exec(_src.split('make("24_')[0], C.__dict__)
C.OUT = OUT
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reels", "2026-12-14", "covers"); os.makedirs(OUT, exist_ok=True)
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out4")

def scene_png(scene, t, name):
    im = Image.new("RGBA", (k.W, k.H), k.DARK + (255,)); d = ImageDraw.Draw(im)
    k.SCENES[scene](d, t, 4.0); p = os.path.join(BG, name); im.convert("RGB").save(p); return "../out4/" + name

C.make("34_azure_outage_grounds_indigo", scene_png("az_hook", 3.8, "az_bg.png"), 0, 0.5,
       [("INDIGO GROUNDED", C.WHITE, True), ("BY A CLOUD GLITCH", C.YEL, False), ("NOT A HACK", C.RED, True)], "MICROSOFT AZURE OUTAGE")
C.make("35_delhi_police_84_crore_nbfc_fraud", scene_png("dp_how", 3.8, "dp_bg.png"), 0, 0.5,
       [("₹84 CRORE", C.YEL, True), ("CYBER FRAUD", C.WHITE, False), ("41 ARRESTED", C.RED, True)], "DELHI POLICE · ALLEGED")
C.make("36_fnatic_ai_assisted_breach", scene_png("fn_hook", 3.8, "fn_bg.png"), 0, 0.5,
       [("FNATIC HACKED", C.WHITE, True), ("\"AI-ASSISTED\"", C.YEL, False), ("ATTACK", C.RED, True)], "CONFIRMED · 265K+ EMAILS")
print("covers ok")
