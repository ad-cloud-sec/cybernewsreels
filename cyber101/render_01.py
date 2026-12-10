# Cyber 101 #1: supply chain attacks. 6 slides, 1080x1350. Backgrounds: Mixkit Free clips in $CLIPS.
import os, subprocess, io
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "..", "pipeline", "fonts")
CLIPS = os.environ.get("CLIPS", "/tmp/stock"); OUT = os.path.join(HERE, "2026-12-10-supply-chain")
W, H, Y = 1080, 1350, (255, 214, 10)
def F(n, s): return ImageFont.truetype(os.path.join(FD, n), s)
def A(s): return F("Anton-Regular.ttf", s)
def B(s): return F("FiraSans-Bold.ttf", s)

def bg(clip, t, dark):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"{CLIPS}/{clip}.mp4", "-frames:v", "1",
        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "image2pipe", "-vcodec", "png", "-"])
    return ImageEnhance.Brightness(Image.open(io.BytesIO(raw)).convert("RGB")).enhance(dark)

def frame(im, n):
    d = ImageDraw.Draw(im)
    d.text((70, 60), "CYBER 101  #1", font=A(40), fill=Y)
    d.text((W - 70, 64), f"{n}/6", font=B(36), fill="white", anchor="ra")
    d.text((70, H - 90), "@ad.cybernews", font=B(34), fill="white")
    if n < 6: d.text((W - 70, H - 90), "SWIPE >", font=A(36), fill=Y, anchor="ra")
    return d

def wrap(d, text, font, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=font) > width: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

def para(d, y, text, size=48, fill="white", x=70, width=940):
    for ln in wrap(d, text, B(size), width): d.text((x, y), ln, font=B(size), fill=fill); y += int(size * 1.35)
    return y

def head(d, y, lines, size=130, hi=()):
    for i, ln in enumerate(lines):
        if i in hi:
            w = d.textlength(ln, font=A(size)); d.rectangle([60, y + size * .12, 84 + w, y + size * 1.28], fill=Y)
            d.text((72, y), ln, font=A(size), fill="black")
        else: d.text((70, y), ln, font=A(size), fill="white")
        y += int(size * 1.28)
    return y

def save(im, n): im.save(f"{OUT}/{n:02d}.jpg", quality=92)

# 1 cover
im = bg(1728, 4, .45); d = frame(im, 1)
y = head(d, 480, ["THE UPDATE", "YOU TRUSTED", "CAN HACK YOU"], 140, hi=(2,))
para(d, y + 50, "Supply chain attacks, explained in simple words.", 46); save(im, 1)

# 2 definition
im = bg(50742, 1, .25); d = frame(im, 2)
y = head(d, 250, ["WHAT IS IT?"], 130)
y = para(d, y + 40, "Attackers don't break into you first.", 60)
y = para(d, y + 30, "They break into a company you trust, and hide bad code in the software it sends you.", 60, Y)
para(d, y + 60, "Think of a poisoned ingredient at the factory. Every packet that leaves carries it.", 44); save(im, 2)

# 3 illustration
im = bg(50742, 4, .14); d = frame(im, 3)
head(d, 170, ["HOW IT WORKS"], 110)
def box(y, num, title, sub, col):
    d.rounded_rectangle([70, y, 1010, y + 210], 28, fill=(245, 245, 245))
    d.ellipse([105, y + 50, 215, y + 160], fill=col); d.text((160, y + 103), num, font=A(60), fill="white", anchor="mm")
    d.text((250, y + 34), title, font=A(58), fill=(15, 15, 15))
    para(d, y + 122, sub, 36, (50, 50, 50), 250, 730)
def arrow(y):
    d.rectangle([522, y + 8, 558, y + 45], fill=Y); d.polygon([(495, y + 45), (585, y + 45), (540, y + 85)], fill=Y)
box(360, "1", "BREAK IN", "Attacker gets into a software maker.", (200, 40, 40)); arrow(572)
box(660, "2", "TAMPER", "Bad code hides in a normal update.", (225, 110, 20)); arrow(872)
box(960, "3", "SPREAD", "Customers install it themselves.", (30, 110, 200)); save(im, 3)

# 4 SolarWinds
im = bg(31378, 1, .30); d = frame(im, 4)
y = head(d, 220, ["IT HAPPENED:", "SOLARWINDS, 2020"], 100, hi=(1,))
y = para(d, y + 50, "Malicious code was slipped into Orion, a tool used to monitor company networks.", 50)
d.text((70, y + 40), "UNDER 18,000", font=A(165), fill=Y)
y = para(d, y + 260, "customers may have installed the tainted version, the company told US regulators.", 50)
save(im, 4)

# 5 what to do
im = bg(4915, 1, .22); d = frame(im, 5)
y = head(d, 190, ["WHAT YOU", "CAN DO"], 110) + 20
def item(y, t, s):
    d.rectangle([70, y + 14, 100, y + 44], fill=Y)
    y = para(d, y, t, 48, Y, 130, 880); return para(d, y, s, 40, "white", 130, 880) + 34
y = item(y, "Keep updating", "Most updates fix security holes. Don't stop.")
y = item(y, "Install only from official sources", "No cracked software or random APK files.")
y = item(y, "Remove what you don't use", "Old apps and browser extensions are extra doors.")
item(y, "Developers: pin versions", "Keep lock files and review upgrades before merging."); save(im, 5)

# 6 this week + CTA
im = bg(1728, 1, .20); d = frame(im, 6)
y = head(d, 220, ["THIS WEEK"], 120)
y = para(d, y + 30, "HashiCorp, whose tools help run many cloud setups, confirmed attackers got into its software build systems.", 48)
y = para(d, y + 30, "It later suspended HCP Terraform, its cloud service, over unauthorised access. It says published releases checked out as authentic. Investigation continues.", 48, Y)
head(d, y + 60, ["SAVE THIS.", "SEND IT TO A FRIEND."], 82, hi=(0,)); save(im, 6)
