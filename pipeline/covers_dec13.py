# Dedicated covers for the Dec 13 reels (1080x1920 IG, 1280x720 YT). Backgrounds are frames of our own scenes.
import subprocess, io, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
R = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.join(R, "fonts/Anton-Regular.ttf"); GRO = os.path.join(R, "fonts/SpaceGrotesk%5Bwght%5D.ttf")
OUT = os.path.join(R, "..", "reels", "2026-12-13", "covers")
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
        bg = ImageEnhance.Brightness(bg).enhance(0.32).filter(ImageFilter.GaussianBlur(7))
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

make("28_ryanair_apexx_500k_passengers", "../out4/bg13_ry_hook.png", 0, 0.5,
     [("RYANAIR", YEL, True), ("PASSENGER DATA", WHITE, False), ("EXPOSED", RED, True)], "500,000 PASSENGERS")
make("29_github_may_breach_4300_repos", "../out4/bg13_gh_hook.png", 0, 0.5,
     [("GITHUB BREACH", WHITE, True), ("WAS BIGGER", RED, True), ("4,300 REPOS", YEL, False)], "CUSTOMER INFO TAKEN")
make("30_stealers_target_ai_coding_agents", "../out4/bg13_ag_hook.png", 0, 0.5,
     [("MALWARE WANTS", WHITE, True), ("YOUR AI KEYS", RED, True)], "CLAUDE · CODEX · CURSOR USERS")
make("31_hyderabad_operation_octopus_61_arrested", "../out4/bg13_oc_who.png", 0, 0.5,
     [("61 ARRESTED", YEL, True), ("4 BANK STAFF", RED, True), ("CYBER FRAUD BUST", WHITE, False)], "OPERATION OCTOPUS 4.0")
make("32_uk_fusion_agency_cyber_incident", "../out4/bg13_uk_hook.png", 0, 0.5,
     [("UK FUSION LAB", WHITE, True), ("CYBER", RED, True), ("INCIDENT", RED, True)], "UK ATOMIC ENERGY AUTHORITY")
make("33_vite_dev_server_flaw_exploited", "../out4/bg13_vi_what.png", 0, 0.5,
     [("VITE FLAW", RED, True), ("UNDER ATTACK", WHITE, True), ("UPDATE NOW", YEL, False)], "WEB DEVELOPERS")
