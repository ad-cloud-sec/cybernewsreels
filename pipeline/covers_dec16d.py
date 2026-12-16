# Covers for the Dec 16 batch (reels 50 to 52) (1080x1920 IG, 1280x720 YT) from clean 3D frames (engine ?clean=1, no captions or UI).
import os, sys, subprocess, types, shutil
os.environ.setdefault("PLATFORM", "ig")
from PIL import Image, ImageDraw, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
C = types.ModuleType("C"); src = open(os.path.join(HERE, "covers_dec12.py")).read(); C.__file__ = os.path.join(HERE, "covers_dec12.py")
exec(src.split('make("24_')[0].replace("\ndef make(", "\ndef _make_unused("), C.__dict__)
OUT = os.path.join(HERE, "..", "reels", "2026-12-16", "covers"); os.makedirs(OUT, exist_ok=True)
G = (62, 224, 143)

def make(slug, bgpath, lines, kicker):
    for W, H, tag in ((1080, 1920, ""), (1280, 720, "_yt")):
        bg = C.fill(Image.open(bgpath).convert("RGB"), W, H, 0.5)
        bg = ImageEnhance.Brightness(bg).enhance(0.62)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for i in range(H):
            a = int(120 * abs(i - H / 2) / (H / 2)); od.line((0, i, W, i), fill=(5, 10, 14, a))
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(ov2)
        d2.rectangle((0, int(H * .28), W, int(H * .72)), fill=(4, 7, 12, 95))
        im = Image.alpha_composite(Image.alpha_composite(bg.convert("RGBA"), ov), ov2); d = ImageDraw.Draw(im)
        maxw = W - (140 if H > W else 160)
        fonts = [C.fit(d, txt, maxw, (300 if H > W else 170) if big else (150 if H > W else 90)) for txt, col, big in lines]
        hs = [f.getbbox(txt)[3] - f.getbbox(txt)[1] for f, (txt, _, _) in zip(fonts, lines)]
        gap = 34 if H > W else 18; total = sum(hs) + gap * (len(lines) - 1)
        y = (H - total) // 2 + (40 if H > W else 30)
        kf = C.gfont(54 if H > W else 34); kw = d.textlength(kicker, font=kf); ky = y - (110 if H > W else 70)
        d.rectangle(((W - kw) / 2 - 24, ky - 8, (W + kw) / 2 + 24, ky + (70 if H > W else 46)), fill=C.TEAL)
        d.text((W / 2, ky + (31 if H > W else 19)), kicker, font=kf, fill=C.DARK, anchor="mm")
        for f, h, (txt, col, big) in zip(fonts, hs, lines):
            top = f.getbbox(txt)[1]
            d.text((W / 2 + 6, y - top + 6), txt, font=f, fill=(0, 0, 0), anchor="ma")
            d.text((W / 2, y - top), txt, font=f, fill=col, anchor="ma"); y += h + gap
        bf = C.gfont(40 if H > W else 28)
        d.text((W / 2, H - (360 if H > W else 50)), "AD | CYBER NEWS" if H > W else "@AD.CYBERSEC", font=bf, fill=C.TEAL, anchor="mm")
        im.convert("RGB").save(os.path.join(OUT, slug + tag + ".jpg"), quality=92)

def clean_frame(slug, t):
    subprocess.run(["python3", os.path.join(HERE, "premium", "shoot.py"), "stills", f"tl/{slug}_ig.json", str(t)], check=True, env=dict(os.environ, CLEAN="1"), cwd=os.path.join(HERE, "premium"))
    return f"/tmp/st_{slug}_ig.json_{t}.jpg"

W_, Y_, R_, T_ = C.WHITE, C.YEL, C.RED, C.TEAL
JOBS = [
 ("50_trend_micro_partner_portal_breach", 7.0, [("SECURITY FIRM", W_, False), ("HACKED", R_, True), ("PASSWORDS TAKEN", Y_, False)], "TREND MICRO CONFIRMS"),
 ("51_us_insurers_hit_one_after_another", 10.0, [("US INSURERS", W_, False), ("HIT ONE", R_, True), ("AFTER ANOTHER", R_, True)], "PRINCIPAL · ATHENE CONFIRM"),
 ("52_record_9_billion_crypto_stolen", 4.0, [("$9 BILLION", Y_, True), ("CRYPTO", W_, False), ("STOLEN", R_, True)], "RECORD YEAR · TRM LABS"),
]
want = sys.argv[1:]
for slug, t, lines, kick in JOBS:
    if want and not any(w in slug for w in want): continue
    make(slug, clean_frame(slug, t), lines, kick); print("cover", slug)
