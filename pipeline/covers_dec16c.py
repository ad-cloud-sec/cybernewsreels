# Dec 16 Fact Check #2 cover (same locked pattern as reel 49). Original note: Dec 16 cover redesign for 49_internet_shutdown_hoax (AD: "I don't think people are attracted").
# A: the viral claim as a recreated post card (no X branding, no avatar art) with a big red FALSE stamp.
# B: countdown hit zero, "NOTHING HAPPENED". Both keep the text inside the centre 1080x1350 grid crop.
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, "premium")
OUT = os.path.join(HERE, "..", "reels", "2026-12-16", "covers"); os.makedirs(OUT, exist_ok=True)
ANTON = os.path.join(P, "Anton-Regular.ttf"); INTER = os.path.join(P, "Inter.ttf")
RED, YEL, TEAL, WHITE, DARK = (255, 59, 74), (255, 210, 63), (56, 214, 204), (238, 243, 245), (4, 7, 12)

def anton(s): return ImageFont.truetype(ANTON, s)
def inter(s, w="Black"):
    f = ImageFont.truetype(INTER, s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

def bg(path, W, H, bright=.55, blur=0):
    im = Image.open(path).convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r), int(im.height * r))); x = (im.width - W) // 2; y = (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(bright).convert("RGBA")

def shadow_text(d, xy, txt, f, fill, anchor="mm", off=7):
    d.text((xy[0] + off, xy[1] + off), txt, font=f, fill=(0, 0, 0), anchor=anchor); d.text(xy, txt, font=f, fill=fill, anchor=anchor)

def fitf(d, txt, maxw, start, mk=anton):
    s = start
    while s > 20 and d.textlength(txt, font=mk(s)) > maxw: s -= 4
    return mk(s)

def glow(im, draw_fn, color, radius=28):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(g), color)
    g = g.filter(ImageFilter.GaussianBlur(radius)); return Image.alpha_composite(im, g)

def post_card(scale=1.0):
    w, h = int(900 * scale), int(430 * scale); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=int(36 * scale), fill=(250, 251, 252, 255))
    s = scale; d.ellipse((40 * s, 40 * s, 140 * s, 140 * s), fill=(28, 34, 40))
    d.text((90 * s, 90 * s), "?", font=inter(int(56 * s)), fill=(140, 150, 158), anchor="mm")
    d.text((165 * s, 52 * s), "Viral claim", font=inter(int(46 * s)), fill=(15, 20, 25))
    d.text((165 * s, 106 * s), "Shared widely, Dec 10 to 12", font=inter(int(34 * s), "Medium"), fill=(110, 118, 125))
    f = inter(int(58 * s), "Bold"); d.text((40 * s, 175 * s), "WhatsApp's SIM rule has", font=f, fill=(15, 20, 25))
    d.text((40 * s, 250 * s), "been scrapped.", font=f, fill=(15, 20, 25))
    d.text((40 * s, 350 * s), "Fact Check #2  ·  AD | Cyber News", font=inter(int(32 * s), "Medium"), fill=(110, 118, 125))
    return c

def stamp(text, size, color, rot):
    f = anton(size); tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = int(tmp.textlength(text, font=f)); pad = int(size * .18)
    s = Image.new("RGBA", (tw + pad * 4, int(size * 1.35) + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((pad // 2, pad // 2, s.width - pad // 2, s.height - pad // 2), radius=int(size * .12), outline=color, width=int(size * .09))
    d.text((s.width / 2, s.height / 2), text, font=f, fill=color, anchor="mm")
    return s.rotate(rot, expand=True, resample=Image.BICUBIC)

def option_a(W, H):
    v = H > W; im = bg("/tmp/st_50_whatsapp_sim_rule_scrapped_ig.json_6.0.jpg", W, H, .45, 2)
    d = ImageDraw.Draw(im)
    if v:
        top_y, card_y, bot_y, sc = 450, 600, 1480, 1.0
    else:
        top_y, card_y, bot_y, sc = 70, 135, 660, .74
    shadow_text(d, (W / 2, top_y), "THIS WENT VIRAL", fitf(d, "THIS WENT VIRAL", W - 160, 130 if v else 96), WHITE)
    card = post_card(sc).rotate(-3, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (int((W - card.width) / 2) + 18, card_y + 24), card)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18)))
    im.alpha_composite(card, (int((W - card.width) / 2), card_y))
    st = stamp("MISLEADING", 150 if v else 100, YEL, 8)
    im.alpha_composite(st, (int((W - st.width) / 2) + (60 if v else 200), card_y + int(card.height * (1.12 if v else 1.0)) - st.height // 2))
    d = ImageDraw.Draw(im)
    shadow_text(d, (W / 2, bot_y), "HERE'S THE TRUTH", fitf(d, "HERE'S THE TRUTH", W - 220, 110 if v else 64), YEL)
    if v: d.text((W / 2, 1600), "AD | CYBER NEWS", font=inter(38, "Bold"), fill=TEAL, anchor="mm")
    return im

def option_b(W, H):
    v = H > W; im = bg("/tmp/st_49_internet_shutdown_hoax_ig.json_2.4.jpg", W, H, .5, 0); d = ImageDraw.Draw(im)
    if v: k, cy, ny = 470, 880, 1260
    else: k, cy, ny = 90, 330, 590
    shadow_text(d, (W / 2, k), "\"INTERNET SHUTS DOWN IN\"", fitf(d, "\"INTERNET SHUTS DOWN IN\"", W - 160, 96 if v else 64), WHITE)
    cf = fitf(d, "00:00:00", W - 120, 330 if v else 250)
    im = glow(im, lambda g, c: g.text((W / 2, cy), "00:00:00", font=cf, fill=c, anchor="mm"), RED + (255,), 34)
    d = ImageDraw.Draw(im); shadow_text(d, (W / 2, cy), "00:00:00", cf, RED, off=8)
    shadow_text(d, (W / 2, ny), "NOTHING HAPPENED", fitf(d, "NOTHING HAPPENED", W - 140, 150 if v else 100), YEL)
    if v: d.text((W / 2, 1560), "AD | CYBER NEWS", font=inter(38, "Bold"), fill=TEAL, anchor="mm")
    return im

for W, H, tag in ((1080, 1920, ""), (1280, 720, "_yt")):
    option_a(W, H).convert("RGB").save(os.path.join(OUT, f"50_whatsapp_sim_rule_scrapped{tag}.jpg"), quality=92)
print("ok")
