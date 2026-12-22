# Covers for the film look: clean painted frame, big title in the grid-safe area. 1080x1920 and 1280x720.
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "../../reels/2026-12-22/covers"); os.makedirs(OUT, exist_ok=True)
Y, W, R, INK = (255, 207, 90), (255, 244, 220), (255, 74, 58), (22, 13, 30)
F = lambda s: ImageFont.truetype(os.path.join(HERE, "Anton-Regular.ttf"), s)
def fit(t, w, m):
    s = m
    while F(s).getlength(t) > w: s -= 4
    return F(s)
def text(d, x, y, t, f, c, sh=8):
    d.text((x, y + sh), t, font=f, fill=INK, anchor="ma"); d.text((x, y), t, font=f, fill=c, anchor="ma"); return y + int(f.size * 1.22)
def stamp(im, t, cx, cy, s):
    f = F(s); w = int(f.getlength(t)) + s // 2; h = int(s * 1.5); st = Image.new("RGBA", (w, h), INK + (235,)); d = ImageDraw.Draw(st)
    d.rectangle((0, 0, w - 1, h - 1), outline=R, width=s // 14); d.text((w / 2, h / 2), t, font=f, fill=R, anchor="mm"); st = st.rotate(7, expand=True, resample=3); im.paste(st, (cx - st.width // 2, cy - st.height // 2), st)
JOBS = [("61_bank_of_maharashtra_92_crore", 1.6, "PUNE POLICE SAY", [("₹92 CRORE", Y), ("GONE IN 4 DAYS", W)], None),
        ("62_eurostar_trip_details", 18.6, "EUROSTAR DATA BREACH", [("THEY KNOW", W), ("YOUR SEAT", Y)], None),
        ("63_free_recharge_fact_check", 13.0, "THIS WENT VIRAL", [("FREE RECHARGE", W), ("FOR 3 MONTHS?", Y)], "FALSE"),
        ("c101_08_what_is_a_trojan", 1.6, "CYBER 101 · #8", [("THE GIFT THAT", W), ("HACKS YOU", R)], None)]
for slug, t, kick, lines, stp in JOBS:
    if len(sys.argv) > 1 and not any(a in slug for a in sys.argv[1:]): continue
    subprocess.run([sys.executable, "build.py", "--clean", f"tl/{slug}_ig.json", str(t)], check=True, cwd=HERE)
    base = Image.open(f"/tmp/fs_{slug}_ig_{t:06.2f}.jpg").convert("RGB")
    im = Image.new("RGB", (1080, 1920)); off = {"62": 330, "63": 190, "c1": 330}.get(slug[:2], 0); im.paste(base.crop((0, 0, 1080, 6)).resize((1080, off + 2)) if off else base); im.paste(base, (0, off))
    sh = Image.new("L", (1080, 1920), 0); ImageDraw.Draw(sh).rectangle((0, 0, 1080, 800), fill=135); im.paste(INK, mask=sh.filter(ImageFilter.GaussianBlur(150))); d = ImageDraw.Draw(im)
    y = text(d, 540, 315, kick, F(58), W, 4) + 6
    for l, c in lines: y = text(d, 540, y, l, fit(l, 940, 250), c)
    if stp: stamp(im, stp, 540, 1400, 210); text(ImageDraw.Draw(im), 540, 1590, "HERE'S THE TRUTH", F(64), W, 4)
    else: text(d, 540, 1555, "AD | CYBER NEWS", F(48), W, 4)
    im.save(f"{OUT}/{slug}.jpg", quality=92)
    yt = base.resize((1280, 2276)).crop((0, 900, 1280, 1620)).filter(ImageFilter.GaussianBlur(26)); yt = Image.blend(yt, Image.new("RGB", yt.size, INK), .45)
    p = base.crop((0, 330, 1080, 1545)).resize((640, 720)); yt.paste(p, (640, 0)); d = ImageDraw.Draw(yt); y = text(d, 325, 130, kick, fit(kick, 540, 48), W, 3) + 6
    for l, c in lines: y = text(d, 325, y, l, fit(l, 570, 170), c, 5)
    if stp: stamp(yt, stp, 960, 520, 110)
    text(d, 325, 625, "@AD.CYBERSEC", F(38), Y, 3); yt.save(f"{OUT}/{slug}_yt.jpg", quality=92); print("cover", slug, flush=True)
