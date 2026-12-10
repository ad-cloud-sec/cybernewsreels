# Cyber 101 comic style: AD generates the art (Gemini app, no text), this adds lettering and branding.
# Bangers font, SIL Open Font License.
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "2026-12-10-passkeys")
def F(s): return ImageFont.truetype(os.path.join(HERE, "..", "pipeline", "fonts", "Bangers-Regular.ttf"), s)
INK, YEL, RED, WHITE = (10, 10, 14), (255, 210, 40), (222, 36, 40), (255, 255, 255)
im = Image.open(f"{D}/art/01.png").convert("RGB").resize((1080, 1350), Image.LANCZOS)

def box(text, size, bg, fg, cx, cy, angle):
    f = F(size); d = ImageDraw.Draw(im); l, t, r, b = d.textbbox((0, 0), text, font=f)
    w, h = r - l + 70, b - t + 56
    c = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rectangle([18, 18, w + 18, h + 18], fill=INK)
    cd.rectangle([0, 0, w, h], fill=bg, outline=INK, width=8)
    cd.text((35 - l, 28 - t), text, font=f, fill=fg)
    c = c.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.paste(c, (cx - c.width // 2, cy - c.height // 2), c)

box("CYBER 101  #2", 48, WHITE, INK, 200, 84, 2)
box("CAN YOUR PASSWORD", 108, YEL, INK, 540, 235, 2)
box("BE PHISHED?", 176, RED, WHITE, 560, 420, -3)
d = ImageDraw.Draw(im)
def stroke(x, y, t, s, fill, anchor): d.text((x, y), t, font=F(s), fill=fill, anchor=anchor, stroke_width=5, stroke_fill=INK)
stroke(50, 1310, "@ad.cybernews", 44, WHITE, "ls")
stroke(1030, 1310, "SWIPE  >>", 52, YEL, "rs")
im.save(f"{D}/01.jpg", quality=94)
