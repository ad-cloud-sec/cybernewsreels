# Cyber 101 comic style: AD generates the art (Gemini app, no text), this adds lettering and branding.
# Bangers font, SIL Open Font License.
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "2026-12-10-passkeys")
def F(s): return ImageFont.truetype(os.path.join(HERE, "..", "pipeline", "fonts", "Bangers-Regular.ttf"), s)
INK, YEL, RED, WHITE = (10, 10, 14), (255, 210, 40), (222, 36, 40), (255, 255, 255)
BLUE = (24, 112, 220)
def box(im, text, size, bg, fg, cx, cy, angle):
    f = F(size); d = ImageDraw.Draw(im); l, t, r, b = d.textbbox((0, 0), text, font=f)
    w, h = r - l + 70, b - t + 56
    assert w + 24 <= 1070, text
    c = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rectangle([18, 18, w + 18, h + 18], fill=INK)
    cd.rectangle([0, 0, w, h], fill=bg, outline=INK, width=8)
    cd.text((35 - l, 28 - t), text, font=f, fill=fg)
    c = c.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.paste(c, (cx - c.width // 2, cy - c.height // 2), c)

# per slide: boxes of (text, size, bg, fg, cx, cy, angle)
SLIDES = {
    1: [("CAN YOUR PASSWORD", 108, YEL, INK, 540, 235, 2), ("BE PHISHED?", 176, RED, WHITE, 560, 420, -3)],
    2: [("TYPE IT ON A FAKE SITE...", 90, YEL, INK, 540, 195, 2), ("THEY KEEP IT!", 140, RED, WHITE, 560, 335, -3),
        ("Phishing pages copy real login screens.", 50, WHITE, INK, 540, 468, 1),
        ("Reuse that password? More accounts at risk.", 50, WHITE, INK, 540, 548, -1)],
    3: [("A PASSKEY = TWO KEYS", 110, WHITE, INK, 540, 195, 2),
        ("GOLD: PRIVATE. STAYS WITH YOU.", 70, YEL, INK, 540, 330, -2),
        ("BLUE: PUBLIC. THE WEBSITE GETS IT.", 66, BLUE, WHITE, 540, 440, 1),
        ("The blue key alone can't sign in as you.", 50, RED, WHITE, 540, 545, -1)],
}

for n, boxes in SLIDES.items():
    art = f"{D}/art/{n:02d}.png"
    if not os.path.exists(art): continue
    im = Image.open(art).convert("RGB").resize((1080, 1350), Image.LANCZOS)
    box(im, "CYBER 101  #2", 48, WHITE, INK, 200, 84, 2)
    for b in boxes: box(im, *b)
    d = ImageDraw.Draw(im)
    def stroke(x, t, s, fill, anchor): d.text((x, 1310), t, font=F(s), fill=fill, anchor=anchor, stroke_width=5, stroke_fill=INK)
    stroke(50, "@ad.cybernews", 44, WHITE, "ls")
    stroke(1030, "SWIPE  >>" if n < 6 else "SAVE THIS!", 52, YEL, "rs")
    im.save(f"{D}/{n:02d}.jpg", quality=94)
