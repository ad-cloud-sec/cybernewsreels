# Cover for reel 89 (Fact Check #7): the locked claim-card layout (covers_dec16b.py option A) over a clean frame from the reel.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f"{HERE}/../../reels/2027-01-02/covers"; os.makedirs(OUT, exist_ok=True)
SL = "89_whatsapp_old_phones_fact_check"; AB = f"{HERE}/fonts/ArchivoBlack.ttf"; YEL = (255, 201, 74)
F = lambda s: ImageFont.truetype(AB, s)
def I(s, w="Bold"):
    f = ImageFont.truetype(f"{HERE}/Inter.ttf", s); f.set_variation_by_name(w); return f
def sh(im, xy, t, f, c):
    g = Image.new("RGBA", im.size); ImageDraw.Draw(g).text(xy, t, font=f, fill=(0, 0, 0, 255), anchor="mm"); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(im).text(xy, t, font=f, fill=c, anchor="mm")
def card(s):
    w, h = int(930 * s), int(400 * s); c = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(c); d.rounded_rectangle((0, 0, w - 1, h - 1), int(40 * s), fill=(250, 251, 252, 255))
    d.ellipse([int(v * s) for v in (38, 34, 128, 124)], fill=(28, 34, 60)); d.text((83 * s, 79 * s), "?", font=I(int(54 * s), "Black"), fill=(150, 160, 190), anchor="mm")
    d.text((150 * s, 79 * s), "Viral claim", font=I(int(38 * s), "Medium"), fill=(110, 118, 130), anchor="lm")
    for i, t in enumerate(("WhatsApp stops working", "on these phones", "on January 1")): d.text((38 * s, (182 + i * 76) * s), t, font=I(int(66 * s), "Black"), fill=(15, 20, 30), anchor="lm")
    return c
def stamp(px):
    f = F(px); t = "MISLEADING"; w = int(f.getlength(t)); s = Image.new("RGBA", (w + int(px * .8), int(px * 1.55))); d = ImageDraw.Draw(s); d.rounded_rectangle((6, 6, s.width - 7, s.height - 7), 18, fill=(22, 13, 30, 245), outline=YEL, width=int(px * .1)); d.text((s.width / 2, s.height / 2), t, font=f, fill=YEL, anchor="mm"); return s.rotate(6, expand=True, resample=Image.BICUBIC)
def put(im, x, cx, cy): im.alpha_composite(x, (int(cx - x.width / 2), int(cy - x.height / 2)))
base = Image.open("/tmp/cover89.jpg").convert("RGB")
sf = 190; im = Image.new("RGB", base.size); im.paste(base.crop((0, 0, 1080, sf)).transpose(1), (0, 0)); im.paste(base, (0, sf)); im = ImageEnhance.Brightness(im).enhance(.95).convert("RGBA")
sh(im, (540, 352), "THIS WENT VIRAL", F(72), (255, 255, 255)); put(im, card(1), 540, 600); put(im, stamp(100), 560, 858)
sh(im, (540, 1545), "HERE'S THE TRUTH", F(72), YEL); sh(im, (540, 1618), "AD | CYBER NEWS", F(34), (255, 255, 255)); im.convert("RGB").save(f"{OUT}/{SL}.jpg", quality=93)
b = base.crop((0, 800, 1080, 1408)).resize((1280, 720), Image.LANCZOS); yt = ImageEnhance.Brightness(b.filter(ImageFilter.GaussianBlur(7))).enhance(.5).convert("RGBA")
ch = base.crop((210, 780, 1000, 1400)); ch = ch.resize((560, int(560 * ch.height / ch.width))); m = Image.new("L", ch.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ch.width - 1, ch.height - 1), 30, fill=255); yt.paste(ch, (690, 140), m)
sh(yt, (350, 90), "THIS WENT VIRAL", F(50), (255, 255, 255)); put(yt, card(.68), 350, 290); put(yt, stamp(92), 385, 520); sh(yt, (350, 655), "HERE'S THE TRUTH", F(44), YEL); sh(yt, (970, 655), "AD | CYBER NEWS", F(26), (255, 255, 255)); yt.convert("RGB").save(f"{OUT}/{SL}_yt.jpg", quality=93)
