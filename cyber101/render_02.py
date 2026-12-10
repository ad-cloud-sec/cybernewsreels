# Cyber 101 #2: passkeys. "Chat" theme: the lesson as a text conversation. 6 slides, 1080x1350, drawn at 2x.
# Photos: Mixkit Free clips in $CLIPS.
import os, subprocess, io
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); CLIPS = os.environ.get("CLIPS", "/tmp/stock")
OUT = os.path.join(HERE, "2026-12-10-passkeys"); S = 2
BG, BLUE, INK, GREY, WHITE = (236, 238, 242), (0, 112, 240), (17, 17, 17), (110, 110, 122), (255, 255, 255)
RED, GREEN = (214, 40, 45), (20, 135, 72)
FP = os.path.join(HERE, "..", "pipeline", "fonts", "Montserrat[wght].ttf")
def F(size, w=600):
    f = ImageFont.truetype(FP, size * S); f.set_variation_by_axes([w]); return f

class Chat:
    def __init__(s, n):
        s.n = n; s.y = 190; s.im = Image.new("RGB", (1080 * S, 1350 * S), BG); s.d = ImageDraw.Draw(s.im)
        s.rect(0, 0, 1080, 150, WHITE); s.dot(93, 75, 43, BLUE); s.text(93, 75, "AD", 32, WHITE, 900, "mm")
        s.text(165, 36, "Cyber 101", 40, INK, 800); s.text(165, 92, "Lesson 2: passkeys", 28, GREY, 500)
    def rect(s, x, y, w, h, fill, r=0): s.d.rounded_rectangle([x*S, y*S, (x+w)*S, (y+h)*S], r*S, fill=fill)
    def dot(s, x, y, r, fill): s.d.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=fill)
    def text(s, x, y, t, size, fill=INK, w=600, anchor="la"): s.d.text((x*S, y*S), t, font=F(size, w), fill=fill, anchor=anchor)
    def lines(s, t, size, w, width):
        out = [""]
        for word in t.split():
            n = (out[-1] + " " + word).strip()
            if out[-1] and s.d.textlength(n, font=F(size, w)) > width * S: out.append(word)
            else: out[-1] = n
        return out
    def say(s, t, me=False, size=42, w=600, title=None, tcol=BLUE, gap=24):
        ls = s.lines(t, size, w, 760); lh = int(size * 1.38); top = 56 if title else 0
        bw = max(s.d.textlength(l, font=F(size, w)) / S for l in ls) + 70
        if title: bw = max(bw, s.d.textlength(title, font=F(34, 900)) / S + 70)
        bh = len(ls) * lh + 40 + top; x = 1030 - bw if me else 50
        fill = BLUE if me else WHITE; s.rect(x, s.y, bw, bh, fill, 38)
        if title: s.text(x + 35, s.y + 22, title, 34, tcol, 900)
        for i, l in enumerate(ls): s.text(x + 35, s.y + 20 + top + i * lh, l, size, WHITE if me else INK, w)
        s.y += bh + gap
    def photo(s, clip, t, w, h, fy=0.5, gap=24):
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"{CLIPS}/{clip}.mp4", "-frames:v", "1",
            "-vf", f"scale={w*S}:{h*S}:force_original_aspect_ratio=increase,crop={w*S}:{h*S}:(iw-ow)/2:(ih-oh)*{fy}", "-f", "image2pipe", "-vcodec", "png", "-"])
        p = Image.open(io.BytesIO(raw)).convert("RGB"); m = Image.new("L", p.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w*S, h*S], 38*S, fill=255); s.im.paste(p, (50*S, int(s.y)*S), m); s.y += h + gap
    def save(s):
        assert s.y <= 1220, (s.n, s.y)
        s.rect(0, 1230, 1080, 120, WHITE); s.rect(40, 1253, 760, 74, BG, 37)
        s.text(75, 1290, "@ad.cybernews", 30, GREY, 600, "lm")
        s.rect(825, 1253, 215, 74, BLUE, 37)
        s.text(932, 1290, "Swipe  →" if s.n < 6 else "Save", 32, WHITE, 800, "mm")
        s.text(770, 1290, f"{s.n}/6", 28, GREY, 700, "rm")
        s.im.resize((1080, 1350), Image.LANCZOS).save(f"{OUT}/{s.n:02d}.jpg", quality=93)

s = Chat(1)
s.say("Forgot my password. Again.", size=48)
s.photo(41174, 3, 640, 500, 0.1)
s.say("Still typing passwords?", True, 82, 900)
s.save()

s = Chat(2)
s.say("My password is strong. Isn't that enough?")
s.photo(39774, 2, 660, 330)
s.say("It helps. But type it on a fake site and the attacker has it.", True)
s.say("And if I use it everywhere?")
s.say("Then your other accounts are at risk too.", True)
s.save()

s = Chat(3); s.y = 200
s.say("So what is a passkey?", size=48, gap=36)
s.say("A pair of keys, made for one website.", True, 48, gap=36)
s.say("Stays with you, on your device or in your password manager.", False, 40, title="PRIVATE KEY", gap=36)
s.say("Goes to the website. On its own, it can't sign in as you.", False, 40, title="PUBLIC KEY", gap=36)
s.say("Every site gets its own pair.", True, 48)
s.save()

s = Chat(4)
s.say("How do I sign in?")
s.say("The site sends your device a one-time challenge.", True)
s.say("You unlock with fingerprint, face or PIN.", True)
s.say("Your device answers using the private key. The key is never sent.", True)
s.say("Does the site get my fingerprint?")
s.say("No. It stays on your device.", True, 48, 900)
s.save()

s = Chat(5)
s.say("Urgent! Verify your account: mybank-login.example", False, 40, title="UNKNOWN SENDER", tcol=RED)
s.say("Would my passkey work on that link?")
s.say("No. A passkey only works on the site that created it.", True, 46)
s.y += 20
s.say("mybank.example: passkey offered", False, 36, title="REAL SITE", tcol=GREEN)
s.say("mybank-login.example: no passkey, nothing to steal", False, 36, title="FAKE SITE", tcol=RED)
s.save()

s = Chat(6); s.y = 200
s.say("OK, how do I start?", size=48, gap=36)
s.say("1. Open the security settings of your main email.", True, 44, gap=28)
s.say("2. Tap Passkeys and create one on your own device, not a shared one.", True, 44, gap=28)
s.say("3. Check recovery options. Any password left on the account should be strong and unique.", True, 44, gap=40)
s.say("Doing it today!", size=48)
s.save()
