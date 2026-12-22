# Cover for reel 64 (OpenAI agents wedding) from a clean 3D frame (covers_dec15b pattern).
import os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, cut):
    m = types.ModuleType(name); src = open(os.path.join(HERE, name + ".py")).read(); m.__file__ = os.path.join(HERE, name + ".py")
    exec(src.split(cut)[0], m.__dict__); return m
A = load("covers_dec15b", "W_, Y_, R_, T_ = C.WHITE")
OUT = os.path.join(HERE, "..", "reels", "2026-12-22", "covers"); os.makedirs(OUT, exist_ok=True)
A.OUT = OUT
C = A.C; W_, Y_, R_ = C.WHITE, C.YEL, C.RED
slug = "64_openai_agents_virtual_wedding"
A.make(slug, A.clean_frame(slug, 14.0), [("AI AGENTS", W_, False), ("PLANNED A", W_, False), ("WEDDING", Y_, True)], "REAL · OPENAI REPORT"); print("cover", slug)
