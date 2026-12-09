import sys, os, math, subprocess, json, random
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from stories import STORIES, BRAND

W, H, FPS = 1080, 1920, 30
SR = 24000
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out"); os.makedirs(OUT, exist_ok=True)

FD = os.path.join(ROOT, "fonts") + "/"
F_BLACK = FD + "FiraSans-Black.ttf"
F_BOLD = FD + "FiraSans-Bold.ttf"
F_SEMI = FD + "FiraSans-SemiBold.ttf"
F_MONO = FD + "DejaVuSansMono-Bold.ttf"
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

YEL = (255, 214, 10); WHITE = (245, 247, 250); RED = (232, 44, 54)
GREEN = (46, 230, 140); CYAN = (64, 214, 255); MUTED = (150, 160, 175)
PANEL = (16, 22, 30, 235); PANEL_LINE = (60, 72, 88)

def ease_out(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def ease_back(t):
    t = max(0, min(1, t)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------------- voice ----------------
_kok = None
def tts(text):
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        _kok = Kokoro(os.path.join(ROOT, "tts/kokoro-v1.0.onnx"), os.path.join(ROOT, "tts/voices-v1.0.bin"))
    if text.startswith("EDGE:"):
        import subprocess, tempfile, os as _os
        fd, mp3 = tempfile.mkstemp(suffix=".mp3"); _os.close(fd)
        for _ in range(3):
            subprocess.run(["edge-tts","--voice","hi-IN-MadhurNeural","--rate=+12%","--pitch=+6Hz","--text",text[5:],"--write-media",mp3],capture_output=True)
            if _os.path.getsize(mp3) > 1000: break
        raw = subprocess.run(["ffmpeg","-v","error","-i",mp3,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
        s = np.frombuffer(raw, np.float32).copy(); sr = SR
        a = np.abs(s); idx = np.where(a > 0.01)[0]
        if len(idx): s = s[max(0, idx[0] - 200): idx[-1] + 800]
        return s.astype(np.float32)
    if text.startswith("PH:"):
        s, sr = _kok.create(text[3:], voice=_os.environ.get("KOKORO_VOICE","am_michael"), speed=1.08, lang="en-us", is_phonemes=True)
    else:
        s, sr = _kok.create(text, voice=_os.environ.get("KOKORO_VOICE","am_michael"), speed=1.2, lang="en-us")
    assert sr == SR
    # trim silence
    a = np.abs(s); idx = np.where(a > 0.01)[0]
    if len(idx): s = s[max(0, idx[0] - 200): idx[-1] + 800]
    return s.astype(np.float32)

# ---------------- background ----------------
def make_base():
    img = Image.new("RGB", (W, H), (8, 11, 16))
    d = ImageDraw.Draw(img)
    # perspective floor grid in lower half
    hy = 1100; vx = W // 2
    for i in range(-14, 15):
        x = vx + i * 160
        d.line([(vx + i * 18, hy), (x, H)], fill=(24, 32, 42), width=2)
    y = hy; step = 14
    while y < H:
        d.line([(0, y), (W, y)], fill=(24, 32, 42), width=2); step *= 1.28; y += int(step)
    # faint top grid
    for x in range(0, W, 120): d.line([(x, 0), (x, hy)], fill=(14, 19, 26), width=1)
    for y in range(0, hy, 120): d.line([(0, y), (W, y)], fill=(14, 19, 26), width=1)
    arr = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.55 * (((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
    arr *= np.clip(v, 0.35, 1)[..., None]
    return arr

def glow_sprite(color, r):
    yy, xx = np.mgrid[-r:r, -r:r]
    a = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 2.2
    return a[..., None] * np.array(color, np.float32)[None, None, :]

BASE = make_base()
GLOWS = [glow_sprite((150, 30, 40), 520), glow_sprite((20, 110, 90), 560), glow_sprite((120, 100, 10), 420)]

def add_sprite(arr, spr, cx, cy, k):
    r = spr.shape[0] // 2
    x0, y0 = int(cx - r), int(cy - r)
    xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + 2 * r), min(H, y0 + 2 * r)
    if xs >= xe or ys >= ye: return
    arr[ys:ye, xs:xe] += spr[ys - y0:ye - y0, xs - x0:xe - x0] * k

def background(t, accent_idx):
    arr = BASE.copy()
    add_sprite(arr, GLOWS[0], 300 + 120 * math.sin(t * 0.5), 650 + 80 * math.cos(t * 0.4), 0.75 if accent_idx == 0 else 0.35)
    add_sprite(arr, GLOWS[1], 780 + 100 * math.cos(t * 0.45), 900 + 120 * math.sin(t * 0.35), 0.7 if accent_idx == 1 else 0.35)
    add_sprite(arr, GLOWS[2], 540 + 160 * math.sin(t * 0.3), 1300, 0.5 if accent_idx == 2 else 0.15)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

# ---------------- text helpers ----------------
def tw(d, s, f): b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]

def parse_hl(s):
    parts, hl, buf = [], False, ""
    for ch in s:
        if ch == "*":
            if buf: parts.append((buf, hl)); buf = ""
            hl = not hl
        else: buf += ch
    if buf: parts.append((buf, hl))
    return parts

def caption_img(text, size=92):
    f = font(F_BLACK, size)
    parts = parse_hl(text)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    total = sum(tw(tmp, p, f) for p, _ in parts)
    while total > 900:
        size -= 4; f = font(F_BLACK, size); total = sum(tw(tmp, p, f) for p, _ in parts)
    img = Image.new("RGBA", (total + 40, size + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(img); x = 20
    for p, hl in parts:
        d.text((x, 10), p, font=f, fill=YEL if hl else WHITE, stroke_width=6, stroke_fill=(0, 0, 0, 255))
        x += tw(d, p, f)
    return img

def paste_center(canvas, img, cx, cy, scale=1.0, alpha=1.0, rot=0):
    if scale != 1.0:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BICUBIC)
    if rot: img = img.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = img.getchannel("A").point(lambda v: int(v * alpha)); img = img.copy(); img.putalpha(a)
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))

def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def pill(d, x, y, text, color=RED, size=34, center=False):
    f = font(F_BLACK, size); w = tw(d, text, f) + 44
    if center: x = x - w // 2
    rrect(d, (x, y, x + w, y + size + 22), 10, fill=color)
    d.text((x + 22, y + 6), text, font=f, fill=WHITE)
    return w

def draw_check(d, x, y, s, color):
    d.line([(x, y + s * 0.55), (x + s * 0.38, y + s * 0.9), (x + s, y + s * 0.1)], fill=color, width=max(4, s // 6), joint="curve")

def draw_warn(d, x, y, s, color):
    d.polygon([(x + s / 2, y), (x + s, y + s), (x, y + s)], outline=color, width=max(3, s // 9))
    f = font(F_BLACK, int(s * 0.62)); d.text((x + s / 2, y + s * 0.62), "!", font=f, fill=color, anchor="mm")

# ---------------- cards ----------------
CW = 900; CX0 = (W - CW) // 2

def card_title(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    pill(d, CX0, 40, "● " + c["pill"] if False else c["pill"], RED, 36)
    size = 190; f = font(F_BLACK, size)
    while tw(d, c["big"], f) > CW: size -= 6; f = font(F_BLACK, size)
    d.text((CX0 - 4, 110), c["big"], font=f, fill=YEL, stroke_width=4, stroke_fill=(0, 0, 0))
    y = 110 + size + 20
    for line in c["sub"]:
        d.text((CX0, y), line, font=font(F_BLACK, 84), fill=WHITE); y += 92
    ul = int(CW * ease_out((lt - 0.25) / 0.6))
    if ul > 0: d.rectangle((CX0, y + 14, CX0 + ul, y + 24), fill=YEL)
    return img

def card_cve(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    pill(d, W // 2, 60, c["pill"], RED, 34, center=True)
    f = font(F_MONO, 92)
    s = c["id"]; n = int(len(s) * ease_out(lt / 0.5)) if lt < 0.5 else len(s)
    d.text((W // 2, 210), s[:n], font=f, fill=WHITE, anchor="mm")
    d.text((W // 2, 300), c["label"], font=font(F_BLACK, 50), fill=MUTED, anchor="mm")
    # score gauge
    cx, cy, r = W // 2, 520, 140
    d.arc((cx - r, cy - r, cx + r, cy + r), 135, 405, fill=(40, 48, 60), width=26)
    frac = 9.8 / 10 * ease_out((lt - 0.3) / 0.8)
    if frac > 0: d.arc((cx - r, cy - r, cx + r, cy + r), 135, 135 + 270 * frac, fill=RED, width=26)
    val = 9.8 * ease_out((lt - 0.3) / 0.8)
    d.text((cx, cy - 10), f"{val:.1f}", font=font(F_BLACK, 110), fill=WHITE, anchor="mm")
    d.text((cx, cy + 80), "CRITICAL", font=font(F_BLACK, 36), fill=RED, anchor="mm")
    return img

def card_terminal(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = CX0, 60, CX0 + CW, 520
    rrect(d, (x0, y0, x1, y1), 22, fill=(10, 14, 20, 245), outline=PANEL_LINE, width=2)
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((x0 + 30 + i * 40, y0 + 26, x0 + 54 + i * 40, y0 + 50), fill=col)
    d.text((x1 - 30, y0 + 38), "bash", font=font(F_MONO, 26), fill=MUTED, anchor="rm")
    d.line([(x0, y0 + 76), (x1, y0 + 76)], fill=PANEL_LINE, width=2)
    f = font(F_MONO, 38); total = sum(len(l) for l in c["lines"])
    shown = int(total * min(1, lt / max(0.6, p["dur"] * 0.7)))
    y = y0 + 110
    for l in c["lines"]:
        k = min(len(l), shown); shown -= k
        col = GREEN if l.startswith("[+]") else (RED if l.startswith("[x]") else (YEL if l.startswith("[~]") else WHITE))
        d.text((x0 + 36, y), l[:k], font=f, fill=col)
        if 0 < k < len(l) or (k == len(l) and shown == 0 and int(lt * 3) % 2 == 0 and k > 0):
            cw = tw(d, l[:k], f); d.rectangle((x0 + 40 + cw, y + 4, x0 + 60 + cw, y + 44), fill=WHITE)
        y += 82
        if k < len(l): break
    # tag under terminal
    d.rectangle((x0, y1 + 40, x0 + 8, y1 + 110), fill=YEL)
    d.text((x0 + 26, y1 + 38), c["tag"], font=font(F_BLACK, 40), fill=WHITE)
    d.text((x0 + 26, y1 + 86), "ATTACK CHAIN · PUBLIC ADVISORY", font=font(F_SEMI, 24), fill=MUTED)
    return img

def card_timeline(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = CX0, 120, CX0 + CW, 560
    rrect(d, (x0, y0, x1, y1), 24, fill=PANEL, outline=PANEL_LINE, width=2)
    d.text((x0 + 44, y0 + 40), "TIMELINE", font=font(F_BLACK, 40), fill=MUTED)
    n = len(c["nodes"]); ly = y0 + 200; lx0, lx1 = x0 + 120, x1 - 120
    prog = ease_out(lt / max(0.8, p["dur"] * 0.75))
    d.line([(lx0, ly), (lx1, ly)], fill=(50, 60, 75), width=8)
    d.line([(lx0, ly), (lx0 + (lx1 - lx0) * prog, ly)], fill=CYAN, width=8)
    for i, (date, lab) in enumerate(c["nodes"]):
        nx = lx0 + (lx1 - lx0) * i / (n - 1); on = prog >= i / (n - 1) - 1e-3
        last = i == n - 1
        col = (RED if last else CYAN) if on else (70, 80, 95)
        d.ellipse((nx - 22, ly - 22, nx + 22, ly + 22), fill=(10, 14, 20), outline=col, width=8)
        if on:
            d.text((nx, ly + 70), date, font=font(F_BLACK, 46), fill=YEL if last else WHITE, anchor="mm")
            for j, w in enumerate(wrap(lab, 12)):
                d.text((nx, ly + 125 + j * 38), w, font=font(F_SEMI, 32), fill=MUTED, anchor="mm")
    return img

def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out

def card_checklist(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x0, y0, x1 = CX0, 100, CX0 + CW; y1 = y0 + 150 + 120 * len(c["items"])
    rrect(d, (x0, y0, x1, y1), 24, fill=PANEL, outline=PANEL_LINE, width=2)
    d.text((x0 + 44, y0 + 40), c["title"], font=font(F_BLACK, 40), fill=YEL)
    for i, (kind, txt) in enumerate(c["items"]):
        a = ease_out((lt - 0.15 - i * 0.35) / 0.3)
        if a <= 0: continue
        y = y0 + 130 + i * 120; xo = int((1 - a) * 60)
        col = GREEN if kind == "ok" else RED
        rrect(d, (x0 + 40 + xo, y, x1 - 40 + xo, y + 96), 16, fill=(24, 32, 42, 255))
        d.rectangle((x0 + 40 + xo, y, x0 + 48 + xo, y + 96), fill=col)
        (draw_check if kind == "ok" else draw_warn)(d, x0 + 80 + xo, y + 26, 44, col)
        d.text((x0 + 150 + xo, y + 48), txt, font=font(F_BOLD, 42), fill=WHITE, anchor="lm")
    return img

def card_advisory(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x0, y0, x1 = CX0, 110, CX0 + CW; y1 = y0 + 150 + 110 * len(c["rows"])
    rrect(d, (x0, y0, x1, y1), 24, fill=PANEL, outline=PANEL_LINE, width=2)
    # shield
    sx, sy = x0 + 48, y0 + 38
    d.polygon([(sx, sy + 4), (sx + 22, sy - 4), (sx + 44, sy + 4), (sx + 40, sy + 34), (sx + 22, sy + 50), (sx + 4, sy + 34)], outline=YEL, width=5)
    d.text((sx + 70, sy + 22), c["header"], font=font(F_BLACK, 40), fill=YEL, anchor="lm")
    for i, (k, v) in enumerate(c["rows"]):
        a = ease_out((lt - 0.2 - i * 0.3) / 0.3)
        if a <= 0: continue
        y = y0 + 130 + i * 110
        d.line([(x0 + 44, y - 14), (x1 - 44, y - 14)], fill=(40, 50, 62), width=2)
        hl = i == int(min(len(c["rows"]) - 1, lt / max(0.5, p["dur"] / len(c["rows"]))))
        if hl: d.rectangle((x0 + 30, y + 6, x0 + 38, y + 70), fill=YEL)
        d.text((x0 + 56, y + 38), k, font=font(F_BOLD, 34), fill=MUTED, anchor="lm")
        d.text((x1 - 50, y + 38), v, font=font(F_BLACK, 50), fill=YEL if hl else WHITE, anchor="rm")
    return img

def card_stat(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    s = 1 + 0.25 * (1 - ease_back(lt / 0.45))
    f = font(F_BLACK, int(300 * s))
    d.text((W // 2, 300), c["big"], font=f, fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((W // 2, 500), c["label"], font=font(F_BLACK, 56), fill=WHITE, anchor="mm")
    if lt > 0.4:
        d.text((W // 2, 580), c["sub"], font=font(F_SEMI, 40), fill=MUTED, anchor="mm")
    return img

def card_stamp(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0))
    st = Image.new("RGBA", (860, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    rrect(d, (10, 10, 850, 250), 26, outline=GREEN, width=12)
    f = font(F_BLACK, 150)
    while tw(d, c["stamp"], f) > 760: f = font(F_BLACK, f.size - 6)
    d.text((430, 132), c["stamp"], font=f, fill=GREEN, anchor="mm")
    t = ease_out(lt / 0.28); scale = 1.8 - 0.8 * t
    paste_center(img, st, W // 2, 330, scale=scale, alpha=min(1, lt / 0.15), rot=4 * t)
    d2 = ImageDraw.Draw(img)
    if lt > 0.25:
        d2.text((W // 2, 520), c["sub"], font=font(F_BLACK, 52), fill=WHITE, anchor="mm")
    # check above
    if lt > 0.2:
        k = ease_out((lt - 0.2) / 0.3)
        draw_check(d2, W // 2 - 50, 90 - 30 * (1 - k), 100, GREEN + (int(255 * k),))
    return img

def card_outro(c, p, lt):
    img = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    s = ease_back(lt / 0.4)
    logo = Image.new("RGBA", (240, 240), (0, 0, 0, 0)); ld = ImageDraw.Draw(logo)
    rrect(ld, (0, 0, 240, 240), 48, fill=RED)
    ld.text((120, 124), BRAND[0], font=font(F_BLACK, 170), fill=WHITE, anchor="mm")
    paste_center(img, logo, W // 2, 260, scale=max(0.05, s))
    d.text((W // 2, 470), BRAND, font=font(F_BLACK, 80), fill=WHITE, anchor="mm")
    d.text((W // 2, 550), "Daily threat news in 30 seconds", font=font(F_SEMI, 40), fill=MUTED, anchor="mm")
    return img

CARDS = dict(title=card_title, cve=card_cve, terminal=card_terminal, timeline=card_timeline,
             checklist=card_checklist, advisory=card_advisory, stat=card_stat, stamp=card_stamp, outro=card_outro)

# ---------------- header ----------------
def header(canvas, prog):
    d = ImageDraw.Draw(canvas)
    rrect(d, (60, 70, 104, 114), 9, fill=RED)
    d.text((82, 93), BRAND[0], font=font(F_BLACK, 30), fill=WHITE, anchor="mm")
    d.text((120, 92), BRAND, font=font(F_BLACK, 32), fill=WHITE, anchor="lm")
    d.text((W - 60, 92), "THREAT UPDATE", font=font(F_BOLD, 26), fill=MUTED, anchor="rm")
    d.rectangle((60, 136, W - 60, 140), fill=(40, 46, 56))
    d.rectangle((60, 136, 60 + int((W - 120) * prog), 140), fill=RED)

# ---------------- audio ----------------
def music_bed(n, bpm=112):
    t = np.arange(n) / SR
    chords = [[55, 65.4, 82.4], [49, 61.7, 73.4], [43.65, 55, 65.4], [49, 58.3, 73.4]]
    bar = 4 * 60 / bpm; out = np.zeros(n, np.float32)
    for i, ch in enumerate(chords * 50):
        s = int(i * bar * SR); e = min(n, int((i + 1) * bar * SR))
        if s >= n: break
        tt = t[s:e] - t[s]; env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.4)
        for fq in ch:
            out[s:e] += 0.05 * env * (np.sin(2 * np.pi * fq * 2 * tt) + 0.4 * np.sin(2 * np.pi * fq * 4.01 * tt))
    beat = 60 / bpm; k = 0
    while k * beat * SR < n:
        s = int(k * beat * SR); L = min(int(0.25 * SR), n - s); tt = np.arange(L) / SR
        out[s:s + L] += 0.35 * np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
        if k % 2 == 1:
            hl = min(int(0.05 * SR), n - s - int(beat / 2 * SR))
            if hl > 0:
                hs = s + int(beat / 2 * SR); out[hs:hs + hl] += 0.04 * np.random.randn(hl) * np.exp(-np.arange(hl) / SR * 80)
        k += 1
    return out * 0.55

def whoosh():
    L = int(0.35 * SR); nz = np.random.randn(L).astype(np.float32)
    # simple moving-average lowpass sweep
    env = np.sin(np.linspace(0, np.pi, L)) ** 2
    sm = np.convolve(nz, np.ones(12) / 12, mode="same")
    return (nz - sm) * env * 0.12

# ---------------- build ----------------
def build(story, preview=False):
    slug = story["slug"]; print("==", slug, flush=True)
    segs = story["segments"]
    voice = []; GAP = int(0.12 * SR); t = 0.25
    timeline = []
    for s in segs:
        a = tts(s["say"]); dur = len(a) / SR
        timeline.append(dict(seg=s, start=t, dur=dur + GAP / SR))
        voice.append((t, a)); t += dur + GAP / SR
    total = t + 0.6
    n = int(total * SR); vtrack = np.zeros(n, np.float32)
    for st, a in voice: vtrack[int(st * SR):int(st * SR) + len(a)] += a
    mix = vtrack * 1.0 + music_bed(n) * 0.5
    for tl in timeline[1:]:
        s0 = int(tl["start"] * SR) - int(0.12 * SR); w = whoosh(); mix[s0:s0 + len(w)] += w
    # stamp hit
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
    wav = os.path.join(OUT, slug + ".wav"); sf.write(wav, mix, SR)

    # caption timing: split each segment by chars
    caps = []
    for tl in timeline:
        cs = tl["seg"]["caps"]; L = [len(c.replace("*", "")) + 4 for c in cs]; tot = sum(L)
        st = tl["start"]
        for c, l in zip(cs, L):
            d = (tl["dur"] - 0.1) * l / tot; caps.append((st, st + d, c)); st += d
    capimgs = {c: caption_img(c) for _, _, c in caps}

    mp4 = os.path.join(OUT, slug + ".mp4")
    frames = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    rng = range(frames)
    for fi in rng:
        tt = fi / FPS
        cur = 0
        for i, tl in enumerate(timeline):
            if tt >= tl["start"] - 0.05: cur = i
        tl = timeline[cur]; lt = max(0, tt - tl["start"])
        canvas = background(tt, cur % 3)
        header(canvas, tt / total)
        card = tl["seg"]["card"]
        cimg = CARDS[card["type"]](card, tl, lt)
        a = ease_out(lt / 0.3); yoff = int((1 - a) * 80)
        shake = 0
        if card["type"] == "stamp" and 0.22 < lt < 0.45: shake = int(10 * math.sin(lt * 120))
        if a < 1:
            al = cimg.getchannel("A").point(lambda v, a=a: int(v * a)); cimg.putalpha(al)
        canvas.alpha_composite(cimg, (shake, 230 + yoff))
        # caption
        for s, e, c in caps:
            if s <= tt < e:
                k = (tt - s) / 0.14; sc = 0.86 + 0.14 * ease_back(k) if k < 1 else 1.0
                paste_center(canvas, capimgs[c], W // 2, 1180, scale=sc)
                break
        ff.stdin.write(canvas.convert("RGB").tobytes())
        if preview and fi % 15 == 0:
            canvas.convert("RGB").save(os.path.join(OUT, f"prev_{slug}_{fi:04d}.jpg"), quality=70)
    ff.stdin.close(); ff.wait()
    print("done", mp4, round(total, 1), "s", flush=True)
    return mp4

if __name__ == "__main__":
    which = sys.argv[1:] or [s["slug"] for s in STORIES]
    for s in STORIES:
        if any(w in s["slug"] for w in which): build(s)
