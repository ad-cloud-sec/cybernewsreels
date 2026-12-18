# Covers for Dec 18: news + Cyber 101 from clean 3D frames (covers_dec15b pattern),
# Fact Check #3 in the locked fact-check style (covers_dec16b option A: recreated post card + verdict stamp).
import os, sys, types
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, cut):
    m = types.ModuleType(name); src = open(os.path.join(HERE, name + ".py")).read(); m.__file__ = os.path.join(HERE, name + ".py")
    exec(src.split(cut)[0], m.__dict__); return m
A = load("covers_dec15b", "W_, Y_, R_, T_ = C.WHITE")       # make(), clean_frame()
B = load("covers_dec16b", "def option_a(")                  # bg, stamp, inter, anton, fitf, shadow_text
OUT = os.path.join(HERE, "..", "reels", "2026-12-18", "covers"); os.makedirs(OUT, exist_ok=True)
A.OUT = OUT
C = A.C; W_, Y_, R_, G_ = C.WHITE, C.YEL, C.RED, (62, 224, 143)

def post_card(s=1.0):
    w, h = int(900 * s), int(430 * s); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=int(36 * s), fill=(250, 251, 252, 255))
    d.ellipse((40 * s, 40 * s, 140 * s, 140 * s), fill=(28, 34, 40))
    d.text((90 * s, 90 * s), "?", font=B.inter(int(56 * s)), fill=(140, 150, 158), anchor="mm")
    d.text((165 * s, 52 * s), "Viral claim", font=B.inter(int(46 * s)), fill=(15, 20, 25))
    d.text((165 * s, 106 * s), "shared on social media", font=B.inter(int(34 * s), "Medium"), fill=(110, 118, 125))
    f = B.inter(int(58 * s), "Bold"); d.text((40 * s, 175 * s), "Amazon hacked! 102 million", font=f, fill=(15, 20, 25))
    d.text((40 * s, 250 * s), "records stolen.", font=f, fill=(15, 20, 25))
    d.text((40 * s, 350 * s), "Dec 17, 2026  ·  a gang's claim", font=B.inter(int(32 * s), "Medium"), fill=(110, 118, 125))
    return c

def factcheck(slug, bgpath):
    for W, H, tag in ((1080, 1920, ""), (1280, 720, "_yt")):
        v = H > W; im = B.bg(bgpath, W, H, .45, 2); d = ImageDraw.Draw(im)
        top_y, card_y, bot_y, sc = (450, 600, 1480, 1.0) if v else (70, 135, 660, .74)
        B.shadow_text(d, (W / 2, top_y), "THIS WENT VIRAL", B.fitf(d, "THIS WENT VIRAL", W - 160, 130 if v else 96), W_)
        card = post_card(sc).rotate(-3, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (int((W - card.width) / 2) + 18, card_y + 24), card)
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18))); im.alpha_composite(card, (int((W - card.width) / 2), card_y))
        st = B.stamp("NO EVIDENCE", 150 if v else 100, R_, 8)
        im.alpha_composite(st, (int((W - st.width) / 2) + (60 if v else 230), card_y + int(card.height * (1.12 if v else 1.0)) - st.height // 2))
        d = ImageDraw.Draw(im)
        B.shadow_text(d, (W / 2, bot_y), "HERE'S THE TRUTH", B.fitf(d, "HERE'S THE TRUTH", W - 220, 110 if v else 64), Y_)
        if v: d.text((W / 2, 1600), "AD | CYBER NEWS", font=B.inter(38, "Bold"), fill=C.TEAL, anchor="mm")
        im.convert("RGB").save(os.path.join(OUT, slug + tag + ".jpg"), quality=92)

JOBS = [
 ("55_booking_id_checker_breach", 9.0, [("YOUR PASSPORT", W_, False), ("MAY BE", R_, True), ("EXPOSED", R_, True)], "BOOKING.COM ID CHECKER"),
 ("56_ai_selfie_loan_fraud_delhi", 9.5, [("AI SELFIES", W_, False), ("FAKE LOANS", R_, True), ("IN YOUR NAME", Y_, False)], "DELHI POLICE · ₹22 LAKH"),
 ("c101_06_what_is_ransomware", 4.0, [("EVERY FILE", W_, False), ("LOCKED", R_, True), ("RANSOMWARE", Y_, True)], "CYBER 101 · #6"),
]
want = sys.argv[1:]
for slug, t, lines, kick in JOBS:
    if want and not any(w in slug for w in want): continue
    A.make(slug, A.clean_frame(slug, t), lines, kick); print("cover", slug)
if not want or any("57" in w for w in want):
    factcheck("57_amazon_102m_leak_claim", A.clean_frame("57_amazon_102m_leak_claim", 2.4)); print("cover 57")
