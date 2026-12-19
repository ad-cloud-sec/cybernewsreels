# Covers for Dec 20: 3 news reels + Cyber 101 #7 from clean 3D frames (covers_dec15b pattern).
import os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, cut):
    m = types.ModuleType(name); src = open(os.path.join(HERE, name + ".py")).read(); m.__file__ = os.path.join(HERE, name + ".py")
    exec(src.split(cut)[0], m.__dict__); return m
A = load("covers_dec15b", "W_, Y_, R_, T_ = C.WHITE")
OUT = os.path.join(HERE, "..", "reels", "2026-12-20", "covers"); os.makedirs(OUT, exist_ok=True)
A.OUT = OUT
C = A.C; W_, Y_, R_ = C.WHITE, C.YEL, C.RED
JOBS = [
 ("58_orlen_cyberattack_fuel_cards", 2.6, [("YOUR CARD", W_, False), ("DECLINED", R_, True), ("AFTER A HACK", Y_, False)], "ORLEN · POLAND"),
 ("59_yotpo_breach_real_order_scams", 2.8, [("THE SCAM", W_, False), ("KNOWS", R_, True), ("YOUR ORDER", R_, True)], "YOTPO BREACH · SHOPS"),
 ("60_eu_fines_tiktok_addictive_design", 1.2, [("TIKTOK FINED", W_, False), ("€1.91 BILLION", Y_, True), ("ADDICTIVE DESIGN", W_, False)], "EUROPEAN COMMISSION"),
 ("c101_07_why_password_reuse_is_dangerous", 10.6, [("ONE PASSWORD", W_, False), ("EVERY DOOR", R_, True), ("OPEN", R_, True)], "CYBER 101 · #7"),
]
want = sys.argv[1:]
for slug, t, lines, kick in JOBS:
    if want and not any(w in slug for w in want): continue
    A.make(slug, A.clean_frame(slug, t), lines, kick); print("cover", slug)
