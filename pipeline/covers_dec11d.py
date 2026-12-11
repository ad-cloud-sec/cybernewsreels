# Dedicated covers for the Dec 11 batch 4 reels (1080x1920 IG, 1280x720 YT). Stock frames are Mixkit Free clips.
import subprocess, io, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
R = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.join(R, "fonts/Anton-Regular.ttf"); GRO = os.path.join(R, "fonts/SpaceGrotesk%5Bwght%5D.ttf")
OUT = os.path.join(R, "..", "reels", "2026-12-11", "covers")  # batch 3
TEAL, YEL, RED, WHITE, DARK = (45, 212, 191), (250, 204, 21), (239, 68, 68), (255, 255, 255), (10, 16, 20)

def frame(clip, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", os.path.join(R, "stock", clip), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert("RGB")

def fill(im, W, H, x=0.5):
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = int((im.width - W) * x); t = (im.height - H) // 2
    return im.crop((l, t, l + W, t + H))

def gfont(sz):
    f = ImageFont.truetype(GRO, sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f

def fit(d, text, maxw, start):
    s = start
    while d.textlength(text, font=ImageFont.truetype(ANTON, s)) > maxw: s -= 4
    return ImageFont.truetype(ANTON, s)

def make(slug, clip, t, x, lines, kicker):
    for W, H, tag in ((1080, 1920, ""), (1280, 720, "_yt")):
        bg = fill(frame(clip, t), W, H, x)
        bg = ImageEnhance.Brightness(bg).enhance(0.42).filter(ImageFilter.GaussianBlur(2))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for i in range(H):  # bottom-to-centre darkening for contrast
            a = int(150 * abs(i - H / 2) / (H / 2)); od.line((0, i, W, i), fill=(5, 10, 14, a))
        im = Image.alpha_composite(bg.convert("RGBA"), ov); d = ImageDraw.Draw(im)
        maxw = W - (140 if H > W else 160)
        fonts = [fit(d, txt, maxw, (300 if H > W else 170) if big else (150 if H > W else 90)) for txt, col, big in lines]
        hs = [f.getbbox(txt)[3] - f.getbbox(txt)[1] for f, (txt, _, _) in zip(fonts, lines)]
        gap = 34 if H > W else 18
        total = sum(hs) + gap * (len(lines) - 1)
        y = (H - total) // 2 + (40 if H > W else 30)
        kf = gfont(54 if H > W else 34)
        kw = d.textlength(kicker, font=kf); ky = y - (110 if H > W else 70)
        d.rectangle(((W - kw) / 2 - 24, ky - 8, (W + kw) / 2 + 24, ky + (70 if H > W else 46)), fill=TEAL)
        d.text((W / 2, ky + (31 if H > W else 19)), kicker, font=kf, fill=DARK, anchor="mm")
        for f, h, (txt, col, big) in zip(fonts, hs, lines):
            top = f.getbbox(txt)[1]
            d.text((W / 2 + 6, y - top + 6), txt, font=f, fill=(0, 0, 0), anchor="ma")
            d.text((W / 2, y - top), txt, font=f, fill=col, anchor="ma"); y += h + gap
        bf = gfont(40 if H > W else 28)
        d.text((W / 2, H - (360 if H > W else 50)), "AD | CYBER NEWS" if H > W else "@AD.CYBERSEC", font=bf, fill=TEAL, anchor="mm")
        im.convert("RGB").save(os.path.join(OUT, slug + tag + ".jpg"), quality=92)

make("21_changi_passport_data_stolen", "../out4/changi_bg.png", 0, 0.5,
     [("CHANGI", YEL, True), ("PASSPORT DATA", WHITE, False), ("STOLEN", RED, True)], "1.7 MILLION PASSENGERS")
make("22_i4c_apk_fraud_bust_49_arrested", "4915.mp4", 3.0, 0.5,
     [("FAKE GOVT", WHITE, True), ("APP SCAM", RED, True), ("49 ARRESTED", YEL, False)], "DON'T INSTALL FROM LINKS")
make("23_ai_voice_clone_scam_ludhiana", "42123.mp4", 3.0, 0.45,
     [("SON'S VOICE?", WHITE, True), ("IT WAS AI", RED, True)], "₹18 LAKH LOST · LUDHIANA")
