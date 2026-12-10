# Cyber 101 #2: passkeys. "Poster" theme: bright photos, cobalt blocks, lime highlights, flat illustrations.
# 6 slides, 1080x1350, drawn at 2x and downsampled. Photos: Mixkit Free clips in $CLIPS.
import os, subprocess, io
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); CLIPS = os.environ.get("CLIPS", "/tmp/stock")
OUT = os.path.join(HERE, "2026-12-10-passkeys"); S = 2
BLUE, LIME, INK, WHITE, RED, PALE = (36, 64, 224), (204, 244, 60), (14, 18, 46), (255, 255, 255), (232, 62, 62), (226, 231, 255)
FP = os.path.join(HERE, "..", "pipeline", "fonts", "Montserrat[wght].ttf")
def F(size, w=900):
    f = ImageFont.truetype(FP, size * S); f.set_variation_by_axes([w]); return f

class Slide:
    def __init__(s, n, bg=BLUE):
        s.n = n; s.im = Image.new("RGB", (1080 * S, 1350 * S), bg); s.d = ImageDraw.Draw(s.im)
    def photo(s, clip, t, h, fx=0.5, fy=0.5):
        W, H = 1080 * S, h * S
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"{CLIPS}/{clip}.mp4", "-frames:v", "1",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-ow)*{fx}:(ih-oh)*{fy}", "-f", "image2pipe", "-vcodec", "png", "-"])
        s.im.paste(Image.open(io.BytesIO(raw)).convert("RGB"), (0, 0))
    def rect(s, x, y, w, h, fill, r=0, outline=None, width=0):
        s.d.rounded_rectangle([x*S, y*S, (x+w)*S, (y+h)*S], r*S, fill=fill, outline=outline, width=width*S)
    def circle(s, x, y, r, fill): s.d.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=fill)
    def text(s, x, y, t, size, fill=WHITE, w=900, anchor="la"): s.d.text((x*S, y*S), t, font=F(size, w), fill=fill, anchor=anchor)
    def para(s, x, y, t, size, fill=WHITE, w=600, width=940):
        cur = ""
        for word in t.split():
            nxt = (cur + " " + word).strip()
            if cur and s.d.textlength(nxt, font=F(size, w)) > width * S: s.text(x, y, cur, size, fill, w); y += int(size * 1.38); cur = word
            else: cur = nxt
        s.text(x, y, cur, size, fill, w); return y + int(size * 1.38)
    def pill(s, x, y, t, size=34, bg=LIME, fg=INK):
        w = s.d.textlength(t, font=F(size)) / S + 48; s.rect(x, y, w, size + 34, bg, (size + 34) // 2)
        s.text(x + w / 2, y + (size + 34) / 2, t, size, fg, 900, "mm")
    def key(s, x, y, col):  # x,y = centre of the bow
        s.circle(x, y, 62, col); s.circle(x - 14, y, 20, WHITE)
        s.rect(x + 40, y - 18, 170, 36, col, 8); s.rect(x + 140, y, 28, 58, col, 6); s.rect(x + 182, y, 28, 42, col, 6)
    def save(s, foot=WHITE):
        s.pill(60, 50, "CYBER 101  #2", 30)
        s.text(60, 1268, "@ad.cybernews", 30, foot, 700)
        s.text(1020, 1268, f"{s.n}/6" + ("  SWIPE →" if s.n < 6 else ""), 30, foot, 900, "ra")
        s.im.resize((1080, 1350), Image.LANCZOS).save(f"{OUT}/{s.n:02d}.jpg", quality=93)

# 1 cover
s = Slide(1); s.photo(41174, 3, 820, 0.5, 0.07)
s.text(60, 870, "STILL TYPING", 96); s.text(60, 985, "PASSWORDS?", 96, LIME)
s.para(60, 1135, "Meet passkeys: sign in the way you unlock your phone.", 36)
s.save()

# 2 problem
s = Slide(2); s.photo(39774, 2, 640)
s.text(60, 695, "THE PROBLEM", 40, LIME)
y = s.para(60, 765, "A password can be given away.", 74, WHITE, 900)
s.para(60, y + 30, "Type it on a convincing fake website and the attacker now has it. Reuse it, and other accounts are at risk too.", 38)
s.save()

# 3 two keys
s = Slide(3, WHITE)
y = s.para(60, 170, "One passkey, two keys", 68, INK, 900)
s.rect(60, 390, 960, 330, BLUE, 36); s.key(220, 555, LIME)
s.text(520, 450, "PRIVATE KEY", 44, LIME)
s.para(520, 530, "Stays with you: on your device or in your password manager.", 32, WHITE, 600, 460)
s.rect(60, 750, 960, 330, PALE, 36); s.key(220, 915, BLUE)
s.text(520, 810, "PUBLIC KEY", 44, BLUE)
s.para(520, 890, "Goes to the website. On its own, it can't sign in as you.", 32, INK, 600, 460)
s.para(60, 1120, "Each website gets its own pair.", 38, INK, 800)
s.save(INK)

# 4 sign in
s = Slide(4)
s.para(60, 170, "Signing in takes seconds", 68, WHITE, 900)
for i, (t, sub) in enumerate([("THE SITE ASKS", "It sends your device a one-time challenge."),
                              ("YOU UNLOCK", "Fingerprint, face or PIN, like unlocking your phone."),
                              ("DEVICE PROVES IT", "It answers using the private key. The key is never sent.")]):
    y = 390 + i * 240
    s.rect(60, y, 960, 210, WHITE, 32); s.circle(165, y + 105, 62, LIME); s.text(165, y + 105, str(i + 1), 58, INK, 900, "mm")
    s.text(260, y + 40, t, 42, INK); s.para(260, y + 105, sub, 30, INK, 600, 720)
s.para(60, 1135, "Your fingerprint or face data stays on your device.", 34, LIME, 800)
s.save()

# 5 fake sites
s = Slide(5, WHITE)
s.para(60, 170, "Why fake sites fail", 68, INK, 900)
s.para(60, 290, "A passkey is tied to the website that created it.", 38, INK, 600)
def browser(y, url, col, verdict, line, mark):
    s.rect(60, y, 960, 330, WHITE, 32, col, 8); s.rect(100, y + 40, 880, 90, PALE, 45); s.text(140, y + 85, url, 36, INK, 700, "lm")
    s.circle(170, y + 230, 58, col)
    pts = [(-28, 2), (-8, 24), (30, -22)] if mark else None
    if mark: s.d.line([((170 + a) * S, (y + 230 + b) * S) for a, b in pts], fill=WHITE, width=16 * S, joint="curve")
    else:
        for a in (-1, 1): s.d.line([(146*S, (y + 230 - 24*a)*S), (194*S, (y + 230 + 24*a)*S)], fill=WHITE, width=16*S)
    s.text(260, y + 180, verdict, 42, col); s.para(260, y + 240, line, 30, INK, 600, 720)
browser(420, "mybank.example", (22, 150, 80), "REAL SITE", "Your passkey is offered.", True)
browser(790, "mybank-login.example", RED, "FAKE SITE", "No matching passkey. Nothing to steal.", False)
s.save(INK)

# 6 start
s = Slide(6); s.photo(43270, 3, 540, 0.5, 0.18)
s.text(60, 590, "TRY IT TODAY", 74, LIME)
y = 710
for i, t in enumerate(["Open the security settings of your main email account.",
                       "Look for Passkeys and create one on your own device, never a shared one.",
                       "Check your recovery options. If a password stays on the account, keep it strong and unique."]):
    s.circle(88, y + 26, 28, LIME); s.text(88, y + 26, str(i + 1), 28, INK, 900, "mm")
    y = s.para(140, y, t, 32, WHITE, 600, 880) + 24
s.pill(60, 1150, "SAVE THIS FOR LATER", 34)
s.save()
