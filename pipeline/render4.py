# "Kinetic" style: big animated scenes, word-synced captions, camera moves, SFX.
import os, sys, math, subprocess
import numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw
import render3 as b
from render import tts, music_bed, whoosh, ease_out, ease_back, SR

W, H, FPS = 1080, 1920, 30
ACC, TEXT, DARK, SURF, LINE, MUTED = b.ACC, b.TEXT, b.DARK, b.SURF, b.LINE, b.MUTED
RED = (239, 68, 68); GREEN = (52, 211, 153); YEL = (250, 204, 21)
head, body, mono = b.head, b.body, b.mono
import platform_cfg as PF
OUT = os.path.join(b.ROOT, "out4"); os.makedirs(OUT, exist_ok=True)

# ---------- word timing ----------
_wm = None
def word_times(audio, n_words):
    global _wm
    if _wm is None:
        from faster_whisper import WhisperModel
        _wm = WhisperModel("base", device="cpu", compute_type="int8")
    from scipy.signal import resample_poly
    a16 = resample_poly(audio, 2, 3).astype(np.float32)
    segs, _ = _wm.transcribe(a16, language="en", word_timestamps=True)
    ws = [(w.start, w.end) for s in segs for w in s.words]
    dur = len(audio) / SR
    if not ws: ws = [(dur * i / n_words, dur * (i + 1) / n_words) for i in range(n_words)]
    out = []
    for i in range(n_words):  # map script words onto recognised word slots by position
        j = min(len(ws) - 1, int(i * len(ws) / n_words))
        out.append(ws[j][0])
    return out

# ---------- primitives ----------
def browser(d, cx, cy, w, h, hacked=0.0, t=0):
    x0, y0 = cx - w // 2, cy - h // 2
    d.rectangle((x0 + 16, y0 + 16, x0 + w + 16, y0 + h + 16), fill=ACC)
    d.rectangle((x0, y0, x0 + w, y0 + h), fill=SURF, outline=LINE, width=6)
    d.rectangle((x0, y0, x0 + w, y0 + 70), fill=DARK)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((x0 + 24 + i * 40, y0 + 22, x0 + 50 + i * 40, y0 + 48), fill=c)
    d.rectangle((x0 + 160, y0 + 18, x0 + w - 30, y0 + 52), fill=(30, 36, 50))
    d.text((x0 + 180, y0 + 35), "yoursite.com", font=mono(26), fill=MUTED, anchor="lm")
    # page content
    d.rectangle((x0 + 40, y0 + 110, x0 + w - 40, y0 + 230), fill=(40, 48, 64))
    for i in range(4):
        d.rectangle((x0 + 40, y0 + 270 + i * 50, x0 + 40 + (w - 80) * (0.9 - i * 0.15), y0 + 296 + i * 50), fill=(40, 48, 64))
    if hacked > 0:
        ov = Image.new("RGBA", (w, h - 70), RED + (int(150 * hacked),))
        d._image.alpha_composite(ov, (x0, y0 + 70))
        if hacked > 0.5:
            k = (hacked - 0.5) * 2
            s = int(220 * ease_back(min(1, k)))
            if s > 10:
                d.text((cx, cy + 20), "HACKED", font=head(int(s * 0.6)), fill=TEXT, anchor="mm", stroke_width=4, stroke_fill=DARK)
            # cracks
            rng = np.random.default_rng(3)
            px, py = cx - 80, y0 + 140
            for _ in range(7):
                nx, ny = px + rng.integers(-120, 120), py + rng.integers(20, 90)
                d.line((px, py, nx, ny), fill=TEXT, width=4); px, py = nx, ny

def hacker(d, cx, cy, s, t):
    h = s // 2
    d.ellipse((cx - h * 0.5, cy - h * 0.95, cx + h * 0.5, cy + h * 0.05), fill=(20, 24, 32), outline=ACC, width=5)
    d.pieslice((cx - h * 0.95, cy - h * 0.05, cx + h * 0.95, cy + h * 1.7), 180, 360, fill=(20, 24, 32), outline=ACC, width=5)
    glow = 0.6 + 0.4 * math.sin(t * 6)
    for ex in (-0.18, 0.18):
        d.ellipse((cx + h * ex - 16, cy - h * 0.48 - 8, cx + h * ex + 16, cy - h * 0.48 + 8), fill=(int(239 * glow), 68, 68))

def server(d, cx, cy, s, lit=0.0):
    h = s // 2
    for i in range(3):
        y = cy - h + i * (s // 3)
        d.rectangle((cx - h, y, cx + h, y + s // 3 - 14), fill=SURF, outline=LINE, width=5)
        col = RED if lit > 0.5 and i == 1 else ACC
        d.ellipse((cx + h - 60, y + 30, cx + h - 30, y + 60), fill=col)
        for k in range(4): d.rectangle((cx - h + 30 + k * 40, y + 35, cx - h + 50 + k * 40, y + 55), fill=(40, 48, 64))

def php_file(d, cx, cy, s, col=RED):
    h = s // 2
    x0, y0, x1, y1 = cx - h * 0.7, cy - h, cx + h * 0.7, cy + h
    d.polygon([(x0, y0), (x1 - h * 0.4, y0), (x1, y0 + h * 0.4), (x1, y1), (x0, y1)], fill=SURF, outline=col, width=6)
    d.text((cx, cy + 10), "PHP", font=head(int(s * 0.28)), fill=col, anchor="mm")

def big_label(d, y, text, col=TEXT, size=86):
    d.text((W // 2, y), text, font=head(size), fill=col, anchor="mm")

def pill_btn(d, cx, cy, text, press, col=GREEN):
    s = 1 - 0.08 * math.sin(min(1, press) * math.pi)
    w, h = int(620 * s), int(150 * s)
    d.rectangle((cx - w // 2 + 14, cy - h // 2 + 14, cx + w // 2 + 14, cy + h // 2 + 14), fill=DARK)
    d.rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), fill=col, outline=LINE, width=5)
    d.text((cx, cy), text, font=head(int(70 * s)), fill=DARK, anchor="mm")

# ---------- scenes: fn(d, lt, dur) ; return impact times (for shake/sfx) ----------
def sc_hook(d, lt, dur):
    k = max(0.15, ease_back(min(1, lt / 0.4)))
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); browser(ImageDraw.Draw(tmp), W // 2, 640, 760, 560)
    sw, sh = int(W * k), int(H * k)
    tmp = tmp.resize((sw, sh), Image.BILINEAR)
    d._image.alpha_composite(tmp.crop((0, 0, min(W, sw), min(H, sh))), (max(0, (W - sw) // 2 - int((640 - H // 2) * (k - 1))), max(0, int(640 - 640 * k))))
    tri = 0.5 + 0.5 * math.sin(lt * 8)
    if lt > 0.5:
        cx, cy, s = W // 2 + 300, 380, 150
        d.polygon([(cx, cy - s // 2), (cx + s // 2, cy + s // 2), (cx - s // 2, cy + s // 2)], fill=(int(239 * (0.6 + 0.4 * tri)), 68, 68), outline=TEXT, width=5)
        d.text((cx, cy + 22), "!", font=head(110), fill=TEXT, anchor="mm")

def sc_hacker_sites(d, lt, dur):
    hacker(d, 300, 620, 380, lt)
    n = int(5_000_000 * ease_out(min(1, lt / (dur * 0.7))))
    d.text((720, 520), f"{n:,}+", font=head(96), fill=YEL, anchor="mm")
    d.text((720, 610), "SITES USE THIS", font=head(52), fill=TEXT, anchor="mm")
    d.text((720, 670), "PLUGIN", font=head(52), fill=TEXT, anchor="mm")
    # arrows toward a grid of mini sites
    for i in range(6):
        if lt > 0.3 + i * 0.15:
            x, y = 560 + (i % 3) * 140, 800 + (i // 3) * 120
            d.rectangle((x, y, x + 110, y + 80), fill=SURF, outline=RED if lt > 0.6 + i * 0.15 else LINE, width=4)

def sc_request(d, lt, dur):
    hacker(d, 220, 560, 300, lt)
    server(d, 840, 560, 340, lit=1 if lt > dur * 0.6 else 0)
    p = ease_out(min(1, lt / (dur * 0.45)))
    x = 340 + (660 - 340) * p
    d.line((340, 560, x, 560), fill=TEXT, width=8)
    d.rectangle((x - 22, 538, x + 22, 582), fill=ACC, outline=TEXT, width=4)
    if lt > dur * 0.45:  # file drops
        q = ease_out(min(1, (lt - dur * 0.45) / 0.5))
        php_file(d, 840, int(160 + (470 - 160) * q), 170)
    big_label(d, 900, "NO PASSWORD NEEDED", YEL, 70)

def sc_takeover(d, lt, dur):
    browser(d, W // 2, 620, 760, 560, hacked=min(1, lt / (dur * 0.5)))
def sc_date(d, lt, dur):
    k = max(0.1, ease_back(min(1, lt / 0.4))); s = int(380 * k)
    x0, y0 = W // 2 - s // 2, 600 - s // 2
    if s > 20:
        d.rectangle((x0 + 16, y0 + 16, x0 + s + 16, y0 + s + 16), fill=ACC)
        d.rectangle((x0, y0, x0 + s, y0 + s), fill=SURF, outline=LINE, width=6)
        d.rectangle((x0, y0, x0 + s, y0 + s * 0.28), fill=RED)
        d.text((W // 2, y0 + s * 0.14), "NOV", font=head(int(s * 0.18)), fill=TEXT, anchor="mm")
        d.text((W // 2, y0 + s * 0.62), "25", font=head(int(s * 0.5)), fill=TEXT, anchor="mm")
    big_label(d, 900, "ATTACKS STARTED", RED, 76)

def sc_fix(d, lt, dur):
    pill_btn(d, W // 2, 520, "UPDATE 3.24.2", max(0, (lt - 0.6) / 0.3))
    if lt > 1.0:
        k = max(0.05, ease_back(min(1, (lt - 1.0) / 0.4))); cx, cy = W // 2, 700
        d.line([(cx - 60 * k, cy), (cx - 15 * k, cy + 45 * k), (cx + 70 * k, cy - 50 * k)], fill=GREEN, width=16, joint="curve")
    if lt > dur * 0.45:
        php_file(d, W // 2 - 160, 900, 150, RED)
        d.text((W // 2 + 40, 900), "CHECK FOR\nSTRAY FILES", font=head(52), fill=TEXT, anchor="lm")

def sc_outro(d, lt, dur):
    img = b.card_outro({}, {"dur": dur}, lt)
    d._image.alpha_composite(img.crop((0, 120, W, H)), (0, 0))


def controller(d, cx, cy, s, t):
    w, h = s, int(s * 0.55)
    d.rounded_rectangle((cx - w // 2 + 14, cy - h // 2 + 14, cx + w // 2 + 14, cy + h // 2 + 14), 80, fill=ACC)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 80, fill=SURF, outline=LINE, width=6)
    d.rectangle((cx - w * 0.33, cy - 12, cx - w * 0.17, cy + 12), fill=TEXT); d.rectangle((cx - w * 0.25 - 12, cy - w * 0.08, cx - w * 0.25 + 12, cy + w * 0.08), fill=TEXT)
    for i, (dx, dy, c) in enumerate([(0.25, -0.07, (52, 211, 153)), (0.33, 0, RED), (0.17, 0, (96, 165, 250)), (0.25, 0.07, YEL)]):
        r = 22; d.ellipse((cx + w * dx - r, cy + w * dy - r, cx + w * dx + r, cy + w * dy + r), fill=c)

def warn_tri(d, cx, cy, s, t):
    tri = 0.6 + 0.4 * math.sin(t * 8)
    d.polygon([(cx, cy - s // 2), (cx + s // 2, cy + s // 2), (cx - s // 2, cy + s // 2)], fill=(int(239 * tri), 68, 68), outline=TEXT, width=5)
    d.text((cx, cy + s * 0.15), "!", font=head(int(s * 0.7)), fill=TEXT, anchor="mm")

def sc_cheats_hook(d, lt, dur):
    k = max(0.1, ease_back(min(1, lt / 0.4)))
    controller(d, W // 2, 600, int(640 * k), lt)
    big_label(d, 330, "FREE GAME CHEATS?", YEL, 92)
    if lt > 0.6: warn_tri(d, W // 2 + 290, 470, 150, lt)

def sc_fake_pages(d, lt, dur):
    n = int(5060 * ease_out(min(1, lt / (dur * 0.6))))
    d.text((W // 2, 330), f"{n:,}", font=head(150), fill=YEL, anchor="mm")
    big_label(d, 450, "FAKE CHEAT PAGES", TEXT, 68)
    cols = 6; shown = int(36 * min(1, lt / (dur * 0.7)))
    for i in range(shown):
        x = 130 + (i % cols) * 145; y = 540 + (i // cols) * 80
        d.rectangle((x, y, x + 120, y + 62), fill=SURF, outline=RED if i % 3 == 0 else LINE, width=3)
        d.rectangle((x + 10, y + 12, x + 70, y + 22), fill=(60, 70, 90))
    d.text((W // 2, 1060), "ON HUGGING FACE + GITHUB", font=mono(36), fill=MUTED, anchor="mm")

def star(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=DARK)

def sc_stars(d, lt, dur):
    n = int(340000 * ease_out(min(1, lt / (dur * 0.6))))
    for i in range(14):
        a = i / 14 * 6.28 + lt * 0.8; r = 300
        star(d, W // 2 + r * math.cos(a), 620 + r * 0.6 * math.sin(a), 34, YEL)
    d.text((W // 2, 600), f"{n:,}", font=head(130), fill=YEL, anchor="mm")
    big_label(d, 720, "GITHUB STARS", TEXT, 64)
    if lt > dur * 0.55:
        k = ease_back(min(1, (lt - dur * 0.55) / 0.3)); st = Image.new("RGBA", (520, 190), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle((8, 8, 512, 182), outline=RED, width=12); sd.text((260, 98), "FAKE", font=head(140), fill=RED, anchor="mm")
        st = st.rotate(-10, expand=True, resample=Image.BICUBIC); s2 = max(0.05, 1.6 - 0.6 * k)
        st = st.resize((int(st.width * s2), int(st.height * s2)))
        d._image.alpha_composite(st, (W // 2 - st.width // 2, 880 - st.height // 2))

def key(d, cx, cy, label, on):
    w = max(170, int(d.textlength(label, font=head(58))) + 70)
    d.rectangle((cx - w // 2 + 10, cy - 60 + 12, cx + w // 2 + 10, cy + 60 + 12), fill=DARK)
    d.rectangle((cx - w // 2, cy - 60 + (8 if on else 0), cx + w // 2, cy + 60 + (8 if on else 0)), fill=ACC if on else SURF, outline=LINE, width=5)
    d.text((cx, cy + (8 if on else 0)), label, font=head(58), fill=DARK if on else TEXT, anchor="mm")

def sc_clickfix(d, lt, dur):
    # fake "Run" dialog
    x0, y0, x1, y1 = 120, 280, 960, 620
    d.rectangle((x0 + 14, y0 + 14, x1 + 14, y1 + 14), fill=RED)
    d.rectangle((x0, y0, x1, y1), fill=SURF, outline=LINE, width=5)
    d.text((x0 + 40, y0 + 50), "Run", font=body(40, 700), fill=TEXT, anchor="lm")
    d.rectangle((x0 + 40, y0 + 130, x1 - 40, y0 + 210), fill=DARK, outline=LINE, width=3)
    shown = int(28 * min(1, max(0, lt - dur * 0.45) / (dur * 0.3)))
    d.text((x0 + 60, y0 + 170), ("powershell -w hidden ..."[:shown]) if shown else "", font=mono(36), fill=RED, anchor="lm")
    d.text((x0 + 40, y0 + 270), "From a 'verified download' page", font=body(30, 600), fill=MUTED, anchor="lm")
    seq = [("WIN + R", 0.15), ("CTRL + V", 0.45), ("ENTER", 0.75)]
    for i, (lab, at) in enumerate(seq):
        key(d, 220 + i * 320, 820, lab, lt / dur > at)

def sc_steal(d, lt, dur):
    # laptop
    cx, cy = 300, 600
    d.rectangle((cx - 190, cy - 140, cx + 190, cy + 110), fill=SURF, outline=LINE, width=6)
    d.polygon([(cx - 240, cy + 110), (cx + 240, cy + 110), (cx + 280, cy + 150), (cx - 280, cy + 150)], fill=LINE)
    hacker(d, 860, 560, 260, lt)
    items = ["PASSWORDS", "COOKIES", "STEAM LOGIN", "ROBLOX LOGIN"]
    for i, it in enumerate(items):
        p = (lt - 0.3 - i * 0.45) / 0.9
        if p <= 0: continue
        p = min(1, p); x = cx + (720 - cx) * ease_out(p); y = cy - 60 + i * 55 - 120 * math.sin(p * math.pi) * 0.5
        w = d.textlength(it, font=head(36)) + 30
        d.rectangle((x - w / 2, y - 26, x + w / 2, y + 26), fill=RED if p >= 1 else DARK, outline=RED, width=3)
        d.text((x, y), it, font=head(36), fill=TEXT, anchor="mm")
    big_label(d, 950, "BUILT TO STEAL", RED, 80)

def sc_rule(d, lt, dur):
    key(d, W // 2 - 170, 480, "WIN + R", False); key(d, W // 2 + 170, 480, "PASTE", False)
    k = ease_back(min(1, max(0, lt - 0.3) / 0.35))
    if k > 0:
        r = int(260 * k); cx, cy = W // 2, 480
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED, width=22)
        d.line((cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7), fill=RED, width=22)
    if lt > dur * 0.5:
        big_label(d, 860, "ALREADY RAN IT?", YEL, 70)
        d.text((W // 2, 950), "Change passwords from another device", font=body(40, 700), fill=TEXT, anchor="mm")

SCENES = dict(cheats_hook=sc_cheats_hook, fake_pages=sc_fake_pages, stars=sc_stars, clickfix=sc_clickfix, steal=sc_steal, rule=sc_rule, hook=sc_hook, hacker_sites=sc_hacker_sites, request=sc_request, takeover=sc_takeover, date=sc_date, fix=sc_fix, outro=sc_outro)

def boom():
    L = int(0.5 * SR); t = np.arange(L) / SR
    return (0.6 * np.sin(2 * np.pi * (40 + 120 * np.exp(-t * 18)) * t) * np.exp(-t * 7)).astype(np.float32)

# ---------- captions ----------
def caption(c, words, idx, k):
    d = ImageDraw.Draw(c)
    f = head(108)
    line = " ".join(words)
    while d.textlength(line, font=f) > W - 140: f = head(f.size - 6)
    x = (W - d.textlength(line, font=f)) / 2; y = 1300
    for i, w in enumerate(words):
        cur = i == idx
        sc = 1 + (0.12 * (1 - ease_out(min(1, k / 0.12))) if cur else 0)
        ff = head(int(f.size * sc)) if sc != 1 else f
        wb = d.textlength(w, font=f)
        d.text((x + wb / 2, y), w, font=ff, fill=ACC if cur else TEXT, stroke_width=7, stroke_fill=DARK, anchor="mm")
        x += wb + d.textlength(" ", font=f) + 8

# ---- finishing: vignette, film grain, glitch cut (drawn once / cheap per frame) ----
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W / 2) / (W * 0.62)) ** 2 + ((_yy - H / 2) / (H * 0.62)) ** 2)
VIG = np.repeat(np.clip(255 * (1.08 - 0.42 * _r ** 2.2), 150, 255).astype(np.uint8)[:, :, None], 3, 2)
_rng = np.random.default_rng(7)
GRAIN = [np.repeat(cv2.resize(_rng.integers(0, 7, (H // 2, W // 2), dtype=np.uint8), (W, H), interpolation=cv2.INTER_NEAREST)[:, :, None], 3, 2) for _ in range(4)]
del _yy, _xx, _r

def glitch(canvas, amt, seed):
    """RGB split + sliced horizontal offsets, strength amt in 0..1."""
    a = np.array(canvas.convert("RGB")); rng = np.random.default_rng(seed)
    sh = int(22 * amt)
    if sh:
        a[:, :, 0] = np.roll(a[:, :, 0], sh, 1); a[:, :, 2] = np.roll(a[:, :, 2], -sh, 1)
    for _ in range(int(9 * amt)):
        y = int(rng.integers(0, H - 80)); hgt = int(rng.integers(8, 70)); dx = int(rng.integers(-60, 60) * amt)
        a[y:y + hgt] = np.roll(a[y:y + hgt], dx, 1)
    return Image.fromarray(a).convert("RGBA")

class BRoll:
    """Streams a stock clip as full-bleed 9:16 frames (center crop, darkened). Used when a segment has "broll"."""
    def __init__(self, path, start=0.0, x=0.5, zoom=0.08):
        # oversize by zoom, then crop a shrinking window per frame (Ken Burns push-in)
        self.zoom = zoom; self.i = 0; self.ow, self.oh = int(W * (1 + zoom)), int(H * (1 + zoom))
        vf = "crop=ih*9/16:ih:(iw-ih*9/16)*%.3f:0,scale=%d:%d,eq=brightness=-0.03:saturation=0.95" % (x, self.ow, self.oh)
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", str(start), "-i", path, "-vf", vf,
                                   "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.n = self.ow * self.oh * 3
    def frame(self):
        buf = self.p.stdout.read(self.n)
        a = np.frombuffer(buf, np.uint8).reshape(self.oh, self.ow, 3)
        k = 1 + self.zoom * (1 - min(1, self.i / (FPS * 6)))  # zoom from 1+zoom down to 1 over 6 s
        cw, ch = int(W * k), int(H * k); x0, y0 = (self.ow - cw) // 2, (self.oh - ch) // 2
        a = cv2.resize(a[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR); self.i += 1
        img = Image.fromarray(a).convert("RGBA")
        g = Image.linear_gradient("L").resize((W, H))  # darker at bottom for captions
        shade = Image.new("RGBA", (W, H), (6, 10, 18, 0)); shade.putalpha(g.point(lambda v: 40 + v * 110 // 255))
        img.alpha_composite(shade)
        ImageDraw.Draw(img).text((W - 40, H - 60), "ILLUSTRATIVE FOOTAGE", font=mono(24), fill=(200, 200, 200), anchor="rs")
        return img
    def close(self):
        try: self.p.kill()
        except Exception: pass

def build(story):
    slug = story["slug"]; print("==", slug, flush=True)
    t = 0.2; tl = []; voice = []
    for s in story["segments"]:
        a = tts(s["say"]); dur = len(a) / SR
        words = s["show"].split()
        wt = word_times(a, len(words))
        tl.append(dict(seg=s, start=t, dur=dur + 0.1, words=words, wt=[t + x for x in wt]))
        voice.append((t, a)); t += dur + 0.1
    total = t + 0.5; n = int(total * SR)
    vt = np.zeros(n, np.float32)
    for st, a in voice: vt[int(st * SR):int(st * SR) + len(a)] += a
    mix = vt + music_bed(n, bpm=124) * 0.6
    for x in tl[1:]:
        s0 = int(x["start"] * SR) - int(0.1 * SR); w = whoosh(); mix[s0:s0 + len(w)] += w * 1.4
        if x["seg"].get("impact"):
            s1 = int((x["start"] + x["seg"]["impact"]) * SR); bm = boom(); mix[s1:s1 + len(bm)] += bm[: n - s1]
    mix = mix / np.abs(mix).max() * 0.92
    wav = os.path.join(OUT, slug + PF.SUFFIX + ".wav"); sf.write(wav, mix, SR)
    mp4 = os.path.join(OUT, slug + PF.SUFFIX + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                           "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    br = None; br_cur = -1
    for fi in range(int(total * FPS)):
        tt = fi / FPS; cur = 0
        for i, x in enumerate(tl):
            if tt >= x["start"] - 0.03: cur = i
        x = tl[cur]; lt = max(0, tt - x["start"]); seg = x["seg"]
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        SCENES[seg["scene"]](d, lt, x["dur"])
        # camera: slow push-in + shake on impact
        z = 1 + 0.05 * min(1, lt / max(1, x["dur"]))
        if seg.get("impact") is not None and 0 <= lt - seg["impact"] < 0.3:
            amp = 18 * (1 - (lt - seg["impact"]) / 0.3); ox, oy = int(amp * math.sin(tt * 90)), int(amp * math.cos(tt * 70))
        else: ox = oy = 0
        if z != 1:
            lw, lh = int(W * z), int(H * z)
            layer = layer.resize((lw, lh), Image.BILINEAR).crop(((lw - W) // 2, (lh - H) // 2, (lw - W) // 2 + W, (lh - H) // 2 + H))
        if seg.get("broll"):
            if br_cur != cur:
                if br: br.close()
                br = BRoll(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock", seg["broll"]), seg.get("broll_start", 0), seg.get("broll_x", 0.5)); br_cur = cur
            canvas = br.frame()
        else:
            if br: br.close(); br = None; br_cur = -1
            canvas = b.background(tt)
        b.header(canvas, cur, len(tl), min(1, lt / x["dur"]), tt)
        canvas.alpha_composite(layer, (ox, oy))
        # flash on scene cut
        if cur > 0 and lt < 0.12:
            canvas = glitch(canvas, 1 - lt / 0.12, fi)
        # word-synced caption: show a 3-word window around current word
        wi = max([i for i, s0 in enumerate(x["wt"]) if s0 <= tt] or [0])
        g0 = (wi // 3) * 3
        caption(canvas, x["words"][g0:g0 + 3], wi - g0, tt - x["wt"][wi])
        out = np.asarray(canvas.convert("RGB"))
        out = cv2.multiply(out, VIG, scale=1 / 255)
        out = cv2.add(out, GRAIN[fi % len(GRAIN)])
        ff.stdin.write(out.tobytes())
    ff.stdin.close(); ff.wait(); print("done", mp4, round(total, 1), "s", flush=True)

STORY = {
    "slug": "v2_wp_rocket_kinetic",
    "segments": [
        {"scene": "hook", "say": "If your website runs on WordPress, stop scrolling.",
         "show": "IF YOUR WEBSITE RUNS ON WORDPRESS, STOP SCROLLING."},
        {"scene": "hacker_sites", "say": "Hackers are hijacking sites through WP Rocket, a plugin on over five million websites.",
         "show": "HACKERS ARE HIJACKING SITES THROUGH WP ROCKET, A PLUGIN ON OVER 5 MILLION WEBSITES."},
        {"scene": "request", "impact": 1.6, "say": "No password needed. One request, and they plant a file on your server.",
         "show": "NO PASSWORD NEEDED. ONE REQUEST, AND THEY PLANT A FILE ON YOUR SERVER."},
        {"scene": "takeover", "impact": 1.0, "say": "That file runs their code. Your site is now theirs.",
         "show": "THAT FILE RUNS THEIR CODE. YOUR SITE IS NOW THEIRS."},
        {"scene": "date", "impact": 0.3, "say": "Attacks started November twenty fifth, on sites with two common speed settings switched on.",
         "show": "ATTACKS STARTED NOVEMBER 25TH, ON SITES WITH TWO COMMON SPEED SETTINGS SWITCHED ON."},
        {"scene": "fix", "say": "The fix: update to three point twenty four point two, then check for stray PHP files.",
         "show": "THE FIX: UPDATE TO 3.24.2, THEN CHECK FOR STRAY PHP FILES."},
        {"scene": "outro", "say": PF.OUTRO_SAY,
         "show": PF.OUTRO_SHOW},
    ],
}

STORY_CHEATS = {
    "slug": "v2_fake_game_cheats",
    "segments": [
        {"scene": "cheats_hook", "say": "Downloading free game cheats? Watch this first.",
         "show": "DOWNLOADING FREE GAME CHEATS? WATCH THIS FIRST."},
        {"scene": "fake_pages", "say": "Researchers at J Frog found over five thousand fake cheat pages on Hugging Face and GitHub.",
         "show": "RESEARCHERS AT JFROG FOUND OVER 5,000 FAKE CHEAT PAGES ON HUGGING FACE AND GITHUB."},
        {"scene": "stars", "impact": 2.2, "say": "To look legit, the accounts traded about three hundred forty thousand fake GitHub stars.",
         "show": "TO LOOK LEGIT, THE ACCOUNTS TRADED ABOUT 340,000 FAKE GITHUB STARS."},
        {"scene": "clickfix", "say": "Then a fake download page tells you to press Windows and R, paste a command, and hit Enter.",
         "show": "THEN A FAKE DOWNLOAD PAGE TELLS YOU TO PRESS WINDOWS + R, PASTE A COMMAND, AND HIT ENTER."},
        {"scene": "steal", "impact": 1.2, "say": "That installs malware built to steal browser passwords, cookies, and Steam and Roblox logins.",
         "show": "THAT INSTALLS MALWARE BUILT TO STEAL BROWSER PASSWORDS, COOKIES, AND STEAM AND ROBLOX LOGINS."},
        {"scene": "rule", "impact": 0.4, "say": "Rule one: never paste commands from a download page. Already did? Change your passwords from another device.",
         "show": "RULE ONE: NEVER PASTE COMMANDS FROM A DOWNLOAD PAGE. ALREADY DID? CHANGE YOUR PASSWORDS FROM ANOTHER DEVICE."},
        {"scene": "outro", "say": PF.OUTRO_SAY,
         "show": PF.OUTRO_SHOW},
    ],
}

if __name__ == "__main__":
    build(STORY_CHEATS if "cheats" in sys.argv[1:] else STORY)
