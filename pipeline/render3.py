# Original "Paper Terminal" theme: warm paper, black ink, signal orange,
# hard-shadow cards, black caption band, vertical timeline, segmented progress.
import sys, os, math, subprocess, datetime
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import importlib
_sm = importlib.import_module(os.environ.get("STORIES_MODULE", "stories"))
STORIES, BRAND = _sm.STORIES, _sm.BRAND
import platform_cfg as _pf
if _pf.P == "yt": BRAND = "AD · CYBERSEC"  # YouTube channel is @ad.cybersec (AD, Dec 11, 2026)
import platform_cfg as PF
HANDLE = PF.HANDLE
OUTRO_SUB = getattr(_sm, "OUTRO_SUB", "Cyber news, explained daily")
from render import tts, music_bed, whoosh, ease_out, ease_back, SR

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, os.environ.get("OUT_DIR", "out3")); os.makedirs(OUT, exist_ok=True)

F_HEAD = os.path.join(ROOT, "fonts/SpaceGrotesk%5Bwght%5D.ttf")
F_BODY = os.path.join(ROOT, "fonts/Inter%5Bopsz,wght%5D.ttf")
F_MONO = os.path.join(ROOT, "fonts/FiraCode%5Bwght%5D.ttf")
_fc = {}
def font(p, s, wght=None):
    k = (p, s, wght)
    if k not in _fc:
        f = ImageFont.truetype(p, s)
        if wght:
            axes = f.get_variation_axes()
            f.set_variation_by_axes([min(max(wght, a['minimum']), a['maximum']) if a['name'] == b'Weight' else min(max(s, a['minimum']), a['maximum']) for a in axes])
        _fc[k] = f
    return _fc[k]
def head(s): return font(F_HEAD, s, 700)
def body(s, w=700): return font(F_BODY, s, w)
def mono(s): return font(F_MONO, s, 600)

BGC = (15, 17, 23); TEXT = (230, 237, 243); ACC = (56, 178, 172); ON_ACC = (10, 13, 19)
SURF = (22, 27, 38); DARK = (10, 13, 19); LINE = (230, 237, 243); SHADOW = ACC; DOT = (30, 36, 50)
MUTED = (139, 149, 167); DIM = (38, 45, 59); OK = (24, 140, 90)
DATE = datetime.date(2026, 12, 3).strftime("%d %b %Y").upper()

# ---------- background: paper + dot grid + grain ----------
def make_bg():
    img = Image.new("RGB", (W, H), BGC); d = ImageDraw.Draw(img)
    for y in range(200, H, 40):
        for x in range(20, W, 40):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=DOT)
    arr = np.asarray(img).astype(np.int16)
    rng = np.random.default_rng(7)
    arr += rng.integers(-6, 7, size=(H, W, 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
BG = make_bg()


# ---------- animated background: drifting threat-network ----------
def _base():
    arr = np.asarray(BG.convert("RGB")).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    g1 = np.clip(1 - np.hypot(xx - 980, yy - 260) / 900, 0, 1) ** 2
    g2 = np.clip(1 - np.hypot(xx - 60, yy - 1750) / 800, 0, 1) ** 2
    arr += (g1 * 0.22 + g2 * 0.16)[..., None] * np.array(ACC, np.float32)[None, None, :]
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    wm = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(wm)
    wd.text((W + 40, H - 40), "//", font=head(620), fill=ACC + (16,), anchor="rd")
    img.alpha_composite(wm)
    return img
BASE = _base()
_rng = np.random.default_rng(11)
NN = 50
_NP = _rng.uniform([0, 0], [W, H], size=(NN, 2))
_NA = _rng.uniform(20, 70, size=(NN, 2)); _NF = _rng.uniform(0.08, 0.25, size=(NN, 2)); _NPH = _rng.uniform(0, 6.28, size=(NN, 2))
SC = 2
def background(t):
    pts = _NP + _NA * np.sin(_NF * t + _NPH)
    lay = Image.new("RGBA", (W // SC, H // SC), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    p = pts / SC
    for i in range(NN):
        for j in range(i + 1, NN):
            dist = math.hypot(*(pts[i] - pts[j]))
            if dist < 330:
                a = int(115 * (1 - dist / 330))
                d.line((tuple(p[i]), tuple(p[j])), fill=ACC + (a,), width=1)
    for i in range(NN):
        pulse = 0.5 + 0.5 * math.sin(t * 1.5 + i)
        r = 2 + 1.5 * pulse
        d.ellipse((p[i][0] - r, p[i][1] - r, p[i][0] + r, p[i][1] + r), fill=ACC + (int(90 + 90 * pulse),))
    # data packet travelling along one rotating link
    k = int(t / 1.6) % NN; j = (k * 7 + 3) % NN; f = (t / 1.6) % 1
    q = p[k] + (p[j] - p[k]) * f
    d.rectangle((q[0] - 3, q[1] - 3, q[0] + 3, q[1] + 3), fill=ACC + (200,))
    # slow scan line
    sy = ((t * 120) % (H + 400) - 200) / SC
    d.rectangle((0, sy, W // SC, sy + 1), fill=ACC + (40,))
    img = BASE.copy()
    img.alpha_composite(lay.resize((W, H), Image.BILINEAR))
    return img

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

def box(d, xy, fill=SURF, border=LINE, bw=5, shadow=14):
    x0, y0, x1, y1 = xy
    if shadow: d.rectangle((x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow), fill=SHADOW)
    d.rectangle(xy, fill=fill, outline=border, width=bw)

def label(d, x, y, text, bg=TEXT, fg=BGC, size=30):
    f = mono(size); w = tw(d, text, f)
    d.rectangle((x, y, x + w + 32, y + size + 20), fill=bg)
    d.text((x + 16, y + 8), text, font=f, fill=fg)
    return w + 32

def marker_text(d, x, y, text, f, prog=1.0, ink=TEXT, hl=ACC):
    """Draw text; *words* get an orange marker band swept behind them."""
    for part, h in parse_hl(text):
        w = tw(d, part, f)
        if h:
            bb = d.textbbox((x, y), part, font=f)
            pad = 10
            d.rectangle((bb[0] - pad, bb[1] - pad + 6, bb[0] - pad + (w + 2 * pad) * prog, bb[3] + pad - 4), fill=hl)
        d.text((x, y), part, font=f, fill=ON_ACC if h else ink)
        x += w

# ---------- header ----------
def header(c, seg_i, n_seg, seg_prog, t):
    d = ImageDraw.Draw(c)
    d.rectangle((0, 0, W, 170), fill=DARK)
    # brand mark: orange square with bracket glyph
    d.rectangle((60, 62, 112, 114), fill=ACC)
    d.text((86, 88), "//", font=head(36), fill=ON_ACC, anchor="mm")
    d.text((130, 88), BRAND, font=head(48), fill=TEXT, anchor="lm")
    d.text((W - 60, 78), HANDLE, font=mono(28), fill=TEXT, anchor="rm")
    if os.environ.get("AI_TAG", "1") == "1":
        d.text((W - 60, 112), "AI VOICE", font=mono(20), fill=ACC, anchor="rm")
    # segmented progress, one block per scene
    gap = 8; x0 = 60; tot = W - 120; bw = (tot - gap * (n_seg - 1)) / n_seg
    for i in range(n_seg):
        xs = x0 + i * (bw + gap)
        d.rectangle((xs, 140, xs + bw, 148), fill=(60, 60, 60))
        fr = 1 if i < seg_i else (seg_prog if i == seg_i else 0)
        if fr > 0: d.rectangle((xs, 140, xs + bw * fr, 148), fill=ACC)

# ---------- cards (drawn on full-size transparent layer, area y 230..1180) ----------
L, R = 80, W - 94

def card_title(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, c["pill"], ACC, ON_ACC, 32)
    size = 250; f = head(size)
    while tw(d, c["big"], f) > R - L: size -= 8; f = head(size)
    y = 350
    d.text((L, y), c["big"], font=f, fill=TEXT)
    y += int(size * 1.25)
    k = ease_out((lt - 0.2) / 0.5)
    box(d, (L, y, R, y + 70 + 110 * len(c["sub"])), SURF)
    yy = y + 40
    for line in c["sub"]:
        marker_text(d, L + 40, yy, "*" + line + "*" if line == c["sub"][-1] else line, body(76, 900), prog=k)
        yy += 110
    return img

def card_cve(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, c["pill"], TEXT, BGC, 30)
    box(d, (L, 350, R, 1000), SURF)
    s = c["id"]; n = len(s) if lt > 0.5 else int(len(s) * lt / 0.5)
    d.text((L + 40, 390), s[:n], font=mono(70), fill=TEXT)
    d.text((L + 40, 490), c["label"], font=body(40, 800), fill=MUTED)
    d.line((L + 40, 570, R - 40, 570), fill=LINE, width=4)
    d.text((L + 40, 600), "SEVERITY", font=mono(30), fill=MUTED)
    score = float(c["score"]); v = score * ease_out((lt - 0.3) / 0.9)
    d.text((R - 40, 590), f"{v:.1f}", font=head(150), fill=ACC, anchor="ra")
    # 10 segment meter
    sw = (R - L - 80 - 9 * 10) / 10
    for i in range(10):
        xs = L + 40 + i * (sw + 10)
        fill = ACC if i < round(v) else DIM
        d.rectangle((xs, 820, xs + sw, 900), fill=fill, outline=LINE, width=3)
    d.text((L + 40, 920), "CRITICAL / 10", font=mono(28), fill=TEXT)
    return img

def card_terminal(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, c["tag"], ACC, ON_ACC, 30)
    box(d, (L, 350, R, 900), DARK, LINE)
    d.text((L + 36, 380), "> session.log", font=mono(28), fill=(150, 150, 150))
    d.line((L, 432, R, 432), fill=(70, 70, 70), width=2)
    total = sum(len(l) for l in c["lines"])
    shown = int(total * min(1, lt / max(0.6, p["dur"] * 0.7)))
    y = 470
    for l in c["lines"]:
        k = min(len(l), shown); shown -= k
        col = ACC if l.startswith("[+]") else ((255, 110, 110) if l.startswith("[x]") else TEXT)
        d.text((L + 36, y), l[:k], font=mono(38), fill=col)
        if 0 < k < len(l):
            cw = tw(d, l[:k], mono(38)); d.rectangle((L + 40 + cw, y + 6, L + 62 + cw, y + 46), fill=ACC)
        y += 96
        if k < len(l): break
    return img

def card_timeline(c, p, lt):  # vertical timeline
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, "TIMELINE", TEXT, BGC, 30)
    n = len(c["nodes"]); y0, step = 420, 210; x = L + 50
    prog = ease_out(lt / max(0.8, p["dur"] * 0.75)) * (n - 1)
    d.line((x, y0, x, y0 + step * (n - 1)), fill=DIM, width=10)
    d.line((x, y0, x, y0 + step * prog), fill=TEXT, width=10)
    for i, (date, lab) in enumerate(c["nodes"]):
        y = y0 + i * step; on = prog >= i - 1e-3; last = i == n - 1
        if on:
            d.rectangle((x - 26, y - 26, x + 26, y + 26), fill=ACC if last else TEXT)
            a = min(1, (prog - i + 0.6))
            xo = int((1 - ease_out(a)) * 40)
            bx0 = x + 70 + xo
            box(d, (bx0, y - 70, R, y + 70), ACC if last else SURF, shadow=10)
            d.text((bx0 + 30, y), date, font=head(64), fill=ON_ACC if last else TEXT, anchor="lm")
            d.text((R - 30, y), lab, font=body(36, 700), fill=ON_ACC if last else TEXT, anchor="rm")
        else:
            d.rectangle((x - 22, y - 22, x + 22, y + 22), fill=BGC, outline=MUTED, width=5)
    return img

def card_checklist(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, c["title"], TEXT, BGC, 30)
    for i, (kind, txt) in enumerate(c["items"]):
        a = ease_out((lt - 0.1 - i * 0.35) / 0.3)
        if a <= 0: continue
        y = 380 + i * 200; xo = int((1 - a) * 80)
        box(d, (L + xo, y, R + xo, y + 160), SURF, shadow=10)
        d.rectangle((L + xo, y, L + 150 + xo, y + 160), fill=ACC if kind == "warn" else TEXT)
        d.text((L + 75 + xo, y + 80), f"{i + 1:02d}", font=head(80), fill=ON_ACC if kind == "warn" else BGC, anchor="mm")
        d.text((L + 190 + xo, y + 80), txt, font=body(42, 800), fill=TEXT, anchor="lm")
    return img

def card_advisory(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 270, c["header"], TEXT, BGC, 30)
    n = len(c["rows"])
    box(d, (L, 350, R, 350 + 80 + 180 * n), SURF)
    cur = int(min(n - 1, lt / max(0.5, p["dur"] / n)))
    for i, (k, v) in enumerate(c["rows"]):
        a = ease_out((lt - 0.15 - i * 0.25) / 0.3)
        if a <= 0: continue
        y = 380 + i * 180
        if i == cur: d.rectangle((L + 5, y, R - 5, y + 170), fill=ACC)
        d.text((L + 40, y + 36), k, font=mono(30), fill=ON_ACC if i == cur else TEXT)
        d.text((L + 40, y + 80), v, font=head(72), fill=ON_ACC if i == cur else TEXT)
        if i < n - 1 and i != cur and i + 1 != cur:
            d.line((L + 40, y + 176, R - 40, y + 176), fill=DIM, width=3)
    return img

def card_stat(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    s = 1 + 0.2 * (1 - ease_back(lt / 0.45))
    base = 420
    while ImageDraw.Draw(img).textlength(c["big"], font=head(base)) > 880: base -= 10
    f = head(int(base * s))
    d.text((W // 2, 640), c["big"], font=f, fill=TEXT, anchor="mm")
    k = ease_out((lt - 0.15) / 0.4)
    bw = 700 * k
    d.rectangle((W // 2 - bw / 2, 880, W // 2 + bw / 2, 905), fill=ACC)
    d.text((W // 2, 970), c["label"], font=body(50, 900), fill=TEXT, anchor="mm")
    if lt > 0.4: d.text((W // 2, 1040), c["sub"], font=mono(32), fill=MUTED, anchor="mm")
    return img

def card_stamp(c, p, lt):  # "action" card
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    k = ease_back(lt / 0.35)
    y0 = 360 + int((1 - min(1, k)) * 300)
    box(d, (L, y0, R, y0 + 560), DARK, LINE, shadow=0)
    d.rectangle((L + 14, y0 + 14 + 560 - 14, R + 14, y0 + 560 + 14), fill=ACC)
    d.rectangle((R, y0 + 14, R + 14, y0 + 574), fill=ACC)
    d.text((L + 50, y0 + 50), "ACTION REQUIRED", font=mono(32), fill=ACC)
    f = head(190)
    while tw(d, c["stamp"], f) > R - L - 100: f = head(f.size - 8)
    d.text((L + 50, y0 + 110), c["stamp"], font=f, fill=TEXT)
    if lt > 0.3:
        d.rectangle((L + 50, y0 + 400, L + 50 + 18, y0 + 470), fill=ACC)
        d.text((L + 90, y0 + 435), c["sub"], font=body(46, 800), fill=TEXT, anchor="lm")
    return img

def card_outro(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    k = ease_back(lt / 0.4); s = int(220 * max(0.05, k))
    cx, cy = W // 2, 480
    d.rectangle((cx - s // 2 + 16, cy - s // 2 + 16, cx + s // 2 + 16, cy + s // 2 + 16), fill=SHADOW)
    d.rectangle((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2), fill=ACC, outline=LINE, width=6)
    if k > 0.6: d.text((cx, cy), "//", font=head(int(s * 0.6)), fill=ON_ACC, anchor="mm")
    d.text((W // 2, 700), HANDLE, font=head(96), fill=TEXT, anchor="mm")
    d.text((W // 2, 780), OUTRO_SUB, font=body(40, 600), fill=MUTED, anchor="mm")
    # follow button, pulses
    if lt > 0.35:
        pk = ease_back((lt - 0.35) / 0.35); pulse = 1 + 0.04 * math.sin(lt * 8)
        bw, bh = int(520 * pk * pulse), int(120 * pk * pulse)
        if bw > 20:
            bx, by = W // 2, 940
            d.rectangle((bx - bw // 2 + 12, by - bh // 2 + 12, bx + bw // 2 + 12, by + bh // 2 + 12), fill=DARK)
            d.rectangle((bx - bw // 2, by - bh // 2, bx + bw // 2, by + bh // 2), fill=ACC, outline=LINE, width=4)
            if pk > 0.7: d.text((bx, by), PF.CTA, font=head(60), fill=ON_ACC, anchor="mm")
    return img

# ---------- attack flow diagram ----------
NODE = 150
def icon(d, kind, cx, cy, s, col):
    h = s // 2
    if kind == "attacker":
        d.ellipse((cx - h * 0.45, cy - h * 0.85, cx + h * 0.45, cy - h * 0.05), fill=col)
        d.pieslice((cx - h * 0.85, cy - h * 0.05, cx + h * 0.85, cy + h * 1.5), 180, 360, fill=col)
        d.rectangle((cx - h * 0.3, cy - h * 0.55, cx + h * 0.3, cy - h * 0.38), fill=ACC)
    elif kind == "server":
        for i in range(3):
            y = cy - h * 0.8 + i * h * 0.56
            d.rectangle((cx - h * 0.8, y, cx + h * 0.8, y + h * 0.44), outline=col, width=5)
            d.ellipse((cx + h * 0.45, y + h * 0.15, cx + h * 0.6, y + h * 0.3), fill=ACC)
    elif kind == "db":
        d.rectangle((cx - h * 0.75, cy - h * 0.6, cx + h * 0.75, cy + h * 0.6), fill=SURF)
        d.line((cx - h * 0.75, cy - h * 0.6, cx - h * 0.75, cy + h * 0.6), fill=col, width=5)
        d.line((cx + h * 0.75, cy - h * 0.6, cx + h * 0.75, cy + h * 0.6), fill=col, width=5)
        d.chord((cx - h * 0.75, cy + h * 0.35, cx + h * 0.75, cy + h * 0.85), 0, 180, outline=col, width=5)
        d.ellipse((cx - h * 0.75, cy - h * 0.85, cx + h * 0.75, cy - h * 0.35), outline=col, width=5)
        d.arc((cx - h * 0.75, cy - h * 0.15, cx + h * 0.75, cy + h * 0.35), 0, 180, fill=col, width=4)
    elif kind == "file":
        x0, y0, x1, y1 = cx - h * 0.6, cy - h * 0.8, cx + h * 0.6, cy + h * 0.8
        d.polygon([(x0, y0), (x1 - h * 0.35, y0), (x1, y0 + h * 0.35), (x1, y1), (x0, y1)], fill=SURF, outline=col, width=5)
        d.text((cx, cy + h * 0.15), "PHP", font=mono(int(s * 0.2)), fill=ACC, anchor="mm")
    elif kind == "shell":
        d.rectangle((cx - h * 0.85, cy - h * 0.65, cx + h * 0.85, cy + h * 0.65), fill=DARK, outline=col, width=4)
        d.text((cx - h * 0.55, cy), ">_", font=mono(int(s * 0.3)), fill=ACC, anchor="lm")
    elif kind == "site":
        d.rectangle((cx - h * 0.85, cy - h * 0.7, cx + h * 0.85, cy + h * 0.7), fill=SURF, outline=col, width=5)
        d.rectangle((cx - h * 0.85, cy - h * 0.7, cx + h * 0.85, cy - h * 0.38), fill=col)
        d.text((cx, cy + h * 0.15), "WP", font=head(int(s * 0.32)), fill=col, anchor="mm")
    elif kind == "ai":
        d.rectangle((cx - h * 0.6, cy - h * 0.6, cx + h * 0.6, cy + h * 0.6), fill=DARK, outline=col, width=4)
        for i in range(3):
            o = -h * 0.35 + i * h * 0.35
            for a, b in [((cx + o, cy - h * 0.6), (cx + o, cy - h * 0.85)), ((cx + o, cy + h * 0.6), (cx + o, cy + h * 0.85)),
                         ((cx - h * 0.6, cy + o), (cx - h * 0.85, cy + o)), ((cx + h * 0.6, cy + o), (cx + h * 0.85, cy + o))]:
                d.line((a, b), fill=col, width=5)
        d.text((cx, cy), "AI", font=head(int(s * 0.3)), fill=ACC, anchor="mm")
    elif kind == "relay":
        d.line((cx - h * 0.8, cy - h * 0.25, cx + h * 0.8, cy - h * 0.25), fill=col, width=7)
        d.polygon([(cx + h * 0.8, cy - h * 0.5), (cx + h * 0.8, cy), (cx + h, cy - h * 0.25)], fill=col)
        d.line((cx - h * 0.8, cy + h * 0.3, cx + h * 0.8, cy + h * 0.3), fill=ACC, width=7)
        d.polygon([(cx - h * 0.8, cy + h * 0.05), (cx - h * 0.8, cy + h * 0.55), (cx - h, cy + h * 0.3)], fill=ACC)
    elif kind == "unknown":
        d.text((cx, cy), "?", font=head(int(s * 0.7)), fill=ACC, anchor="mm")
    elif kind == "leak":
        d.rectangle((cx - h * 0.85, cy - h * 0.7, cx + h * 0.85, cy + h * 0.7), fill=DARK, outline=col, width=4)
        d.text((cx, cy + h * 0.05), "LEAK", font=head(int(s * 0.26)), fill=ACC, anchor="mm")
    elif kind == "money":
        d.text((cx, cy), "$", font=head(int(s * 0.65)), fill=TEXT, anchor="mm")

def _edge_pts(a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    k = (NODE / 2 + 12) / max(abs(ux), abs(uy))
    end = (bx - ux * k, by - uy * k)
    if uy > 0.3:  # going down: start below the node's label, not through it
        return (ax, ay + NODE / 2 + 88), end
    return (ax + ux * k, ay + uy * k), end

def card_flow(c, p, lt):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    label(d, L, 220, c.get("title", "HOW IT HAPPENED"), TEXT, BGC, 30)
    nodes = c["nodes"]; steps = c["steps"]
    slot = max(0.6, (p["dur"] - 0.3) / len(steps))
    cur = min(len(steps) - 1, int(lt / slot)); st = (lt - cur * slot) / slot
    travel = ease_out(min(1, st / 0.55))
    lit = {steps[0][0]}
    for i in range(cur): lit.add(steps[i][1])
    if travel >= 1: lit.add(steps[cur][1])
    # edges
    for i, (a, b, _) in enumerate(steps[:cur + 1]):
        p0, p1 = _edge_pts(nodes[a]["xy"], nodes[b]["xy"])
        if i < cur:
            d.line((p0, p1), fill=TEXT, width=6)
        else:
            # dashed active edge, marching
            L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = int(L_ / 26); off = (lt * 3) % 1
            for j in range(n):
                t0 = (j + off) / n; t1 = min(1, t0 + 0.5 / n)
                if t0 > travel: break
                d.line(((p0[0] + (p1[0] - p0[0]) * t0, p0[1] + (p1[1] - p0[1]) * t0),
                        (p0[0] + (p1[0] - p0[0]) * t1, p0[1] + (p1[1] - p0[1]) * t1)), fill=TEXT, width=6)
            px, py = p0[0] + (p1[0] - p0[0]) * travel, p0[1] + (p1[1] - p0[1]) * travel
            if travel < 1:
                d.rectangle((px - 16, py - 16, px + 16, py + 16), fill=ACC, outline=TEXT, width=4)
        if i < cur or travel >= 1:
            ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            tip = p1; bl = 26
            d.polygon([tip, (tip[0] - bl * math.cos(ang - 0.45), tip[1] - bl * math.sin(ang - 0.45)),
                       (tip[0] - bl * math.cos(ang + 0.45), tip[1] - bl * math.sin(ang + 0.45))], fill=TEXT)
    # nodes
    for key, nd in nodes.items():
        x, y = nd["xy"]; on = key in lit
        hit = on and key == steps[cur][1] and travel >= 1 and st < 0.8
        h = NODE // 2
        if not on:
            d.rectangle((x - h, y - h, x + h, y + h), fill=BGC, outline=(190, 184, 172), width=4)
            d.text((x, y + h + 30), nd["label"], font=body(28, 800), fill=(170, 165, 155), anchor="mm")
            continue
        d.rectangle((x - h + 10, y - h + 10, x + h + 10, y + h + 10), fill=SHADOW)
        d.rectangle((x - h, y - h, x + h, y + h), fill=ACC if hit else SURF, outline=LINE, width=5)
        icon(d, nd["icon"], x, y, NODE - 30, TEXT)
        d.text((x, y + h + 32), nd["label"], font=body(30, 900), fill=TEXT, anchor="mm")
        if nd.get("sub"): d.text((x, y + h + 68), nd["sub"], font=mono(24), fill=MUTED, anchor="mm")
    # step caption
    sy = 1080
    d.rectangle((L, sy, R, sy + 100), fill=SURF)
    d.rectangle((L, sy, L + 130, sy + 100), fill=ACC)
    d.text((L + 65, sy + 50), f"{cur + 1:02d}", font=head(64), fill=ON_ACC, anchor="mm")
    d.text((L + 160, sy + 50), steps[cur][2], font=body(36, 800), fill=TEXT, anchor="lm")
    return img

CARDS = dict(flow=card_flow,title=card_title, cve=card_cve, terminal=card_terminal, timeline=card_timeline,
             checklist=card_checklist, advisory=card_advisory, stat=card_stat, stamp=card_stamp, outro=card_outro)

# ---------- caption band ----------
CAP_Y = 1250
def caption(c, text, k):
    d = ImageDraw.Draw(c)
    f = head(96)
    plain = text.replace("*", "")
    while tw(d, plain, f) > W - 200: f = head(f.size - 4)
    w = tw(d, plain, f) + 80
    x0 = (W - w) // 2; wipe = ease_out(k)
    d.rectangle((x0, CAP_Y, x0 + w * wipe, CAP_Y + f.size + 60), fill=SURF, outline=DIM, width=3)
    d.rectangle((x0, CAP_Y, x0 + 12, CAP_Y + f.size + 60), fill=ACC)
    if wipe > 0.6:
        x = x0 + 40
        for part, hl in parse_hl(text):
            d.text((x, CAP_Y + 22), part, font=f, fill=ACC if hl else TEXT)
            x += tw(d, part, f)

def build(story):
    slug = story["slug"]; print("==", slug, flush=True)
    segs = story["segments"]
    voice = []; GAP = int(0.12 * SR); t = 0.25; tl_ = []
    for s in segs:
        a = tts(s["say"]); dur = len(a) / SR
        tl_.append(dict(seg=s, start=t, dur=dur + GAP / SR)); voice.append((t, a)); t += dur + GAP / SR
    total = t + 0.6; n = int(total * SR)
    vt = np.zeros(n, np.float32)
    for st, a in voice: vt[int(st * SR):int(st * SR) + len(a)] += a
    mix = vt + music_bed(n) * 0.5
    for tl in tl_[1:]:
        s0 = int(tl["start"] * SR) - int(0.12 * SR); w = whoosh(); mix[s0:s0 + len(w)] += w
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
    wav = os.path.join(OUT, slug + ".wav"); sf.write(wav, mix, SR)

    caps = []
    for tl in tl_:
        cs = tl["seg"]["caps"]; Ls = [len(x.replace("*", "")) + 4 for x in cs]; tot = sum(Ls); st = tl["start"]
        for x, l in zip(cs, Ls):
            dd = (tl["dur"] - 0.1) * l / tot; caps.append((st, st + dd, x)); st += dd

    mp4 = os.path.join(OUT, slug + PF.SUFFIX + ".mp4"); frames = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for fi in range(frames):
        tt = fi / FPS; cur = 0
        for i, tl in enumerate(tl_):
            if tt >= tl["start"] - 0.05: cur = i
        tl = tl_[cur]; lt = max(0, tt - tl["start"])
        canvas = background(tt)
        header(canvas, cur, len(tl_), min(1, lt / tl["dur"]), tt)
        cimg = CARDS[tl["seg"]["card"]["type"]](tl["seg"]["card"], tl, lt)
        a = ease_out(lt / 0.32); xo = int((1 - a) * 140)   # slide in from right
        if a < 1:
            cimg.putalpha(cimg.getchannel("A").point(lambda v, a=a: int(v * min(1, a * 1.5))))
        canvas.alpha_composite(cimg, (xo, 0))
        # black wipe bar on scene change
        if cur > 0 and lt < 0.22:
            d = ImageDraw.Draw(canvas); bx = int(W * (lt / 0.22) * 1.3) - 200
            d.rectangle((bx, 170, bx + 120, 1210), fill=ACC)
        for s, e, x in caps:
            if s <= tt < e: caption(canvas, x, (tt - s) / 0.14); break
        ff.stdin.write(canvas.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    print("done", mp4, round(total, 1), "s", flush=True)

if __name__ == "__main__":
    which = sys.argv[1:] or [s["slug"] for s in STORIES]
    for s in STORIES:
        if any(w in s["slug"] for w in which): build(s)
