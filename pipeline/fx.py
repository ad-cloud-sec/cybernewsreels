# Motion upgrade kit (Dec 11, 2026, AD: "make sure we upgrade the animations").
# Drawn on render4's transparent RGBA scene layer, so alpha fades work.
# netfield: drifting network backdrop with travelling packets
# ktext: kinetic text (slide up with overshoot, fade in, RGB split on entry)
# pulse/radar/ausmap/crack/wipe/countup: animated building blocks
import math, random
import numpy as np
from PIL import Image, ImageDraw
import render4 as k
from render import ease_out, ease_back

W, H = k.W, k.H
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono = k.head, k.body, k.mono


def A(col, a): return (col[0], col[1], col[2], max(0, min(255, int(a))))
def clamp01(x): return max(0.0, min(1.0, x))
def prog(lt, at, d=0.5): return ease_out(clamp01((lt - at) / d))
def bprog(lt, at, d=0.45): return ease_back(clamp01((lt - at) / d))


# ---------- network backdrop ----------
_rng = random.Random(7)
NODES = [(_rng.uniform(0, W), _rng.uniform(150, H - 250), _rng.uniform(-14, 14), _rng.uniform(-10, 10), _rng.uniform(0, 6.28)) for _ in range(26)]

def netfield(d, lt, col=ACC, alpha=1.0, hot=None):
    pts = []
    for x, y, vx, vy, ph in NODES:
        px = (x + vx * lt + 18 * math.sin(lt * 0.7 + ph)) % W
        py = y + vy * lt * 0.6 + 14 * math.cos(lt * 0.5 + ph)
        pts.append((px, py))
    for i, (x1, y1) in enumerate(pts):
        for j in range(i + 1, len(pts)):
            x2, y2 = pts[j]; dd = math.hypot(x1 - x2, y1 - y2)
            if dd < 300:
                a = (1 - dd / 300) * 70 * alpha
                d.line((x1, y1, x2, y2), fill=A(col, a), width=2)
                if (i + j) % 5 == 0:  # packet
                    p = (lt * 0.45 + (i * 0.13)) % 1
                    pc = hot if hot and (i + j) % 3 == 0 else col
                    d.ellipse((x1 + (x2 - x1) * p - 5, y1 + (y2 - y1) * p - 5, x1 + (x2 - x1) * p + 5, y1 + (y2 - y1) * p + 5), fill=A(pc, 200 * alpha))
    for (x, y) in pts:
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=A(col, 150 * alpha))


# ---------- kinetic text ----------
def ktext(d, x, y, text, lt, at, size=80, col=TEXT, font=None, anchor="mm", rise=60):
    if lt < at: return
    p = clamp01((lt - at) / 0.4); e = ease_back(p)
    f = font or head(size); yy = y + rise * (1 - e); a = 255 * ease_out(p)
    if lt - at < 0.12:  # chromatic split on entry
        o = int(10 * (1 - (lt - at) / 0.12))
        d.text((x - o, yy), text, font=f, fill=A(RED, a * 0.7), anchor=anchor)
        d.text((x + o, yy), text, font=f, fill=A(ACC, a * 0.7), anchor=anchor)
    d.text((x, yy), text, font=f, fill=A(col, a), anchor=anchor)

def ktag(d, cx, cy, text, lt, at, bg, fg=DARK, size=48):
    if lt < at: return
    e = bprog(lt, at, 0.35)
    if e <= 0.02: return
    f = head(size); w = d.textlength(text, font=f) * e
    h = size * 0.75 + 18
    d.rounded_rectangle((cx - w / 2 - 26, cy - h, cx + w / 2 + 26, cy + h), 18, fill=A(bg, 255 * min(1, e * 1.4)))
    if e > 0.8: d.text((cx, cy), text, font=f, fill=fg, anchor="mm")

def wipe(d, x0, y, x1, lt, at, col=ACC, h=10, dur=0.5):
    p = prog(lt, at, dur)
    if p > 0: d.rectangle((x0, y - h // 2, x0 + (x1 - x0) * p, y + h // 2), fill=col)


# ---------- building blocks ----------
def pulse(d, x, y, lt, col=RED, r=90, n=3, speed=1.0, core=16):
    for i in range(n):
        p = (lt * speed + i / n) % 1
        rr = core + r * p
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=A(col, 255 * (1 - p)), width=5)
    d.ellipse((x - core, y - core, x + core, y + core), fill=col)

def radar(d, cx, cy, r, lt, blips=(), col=ACC, hit=RED, speed=0.55):
    for f in (1, 0.66, 0.33):
        rr = r * f; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=A(col, 110), width=3)
    d.line((cx - r, cy, cx + r, cy), fill=A(col, 60), width=2); d.line((cx, cy - r, cx, cy + r), fill=A(col, 60), width=2)
    ang = (lt * speed * 360) % 360
    for i in range(14):
        a0 = ang - i * 4
        d.pieslice((cx - r, cy - r, cx + r, cy + r), a0 - 4, a0, fill=A(col, 120 * (1 - i / 14)))
    for (bx, by, at) in blips:
        if lt < at: continue
        x, y = cx + bx * r, cy + by * r
        pulse(d, x, y, lt - at, hit, r=60, n=2, core=14)

def crack(d, cx, cy, p, col=TEXT, seed=3, n=6, length=260):
    rng = random.Random(seed)
    for i in range(n):
        a = i / n * 6.28 + rng.uniform(-0.3, 0.3); x, y = cx, cy; L = length * p
        steps = 6
        for s in range(steps):
            seg = L / steps; a += rng.uniform(-0.5, 0.5)
            nx, ny = x + math.cos(a) * seg, y + math.sin(a) * seg
            d.line((x, y, nx, ny), fill=col, width=max(2, 7 - s)); x, y = nx, ny

def countup(d, x, y, target, lt, at, dur, size=200, col=YEL, fmt="{:,}", suffix=""):
    p = prog(lt, at, dur); n = int(target * p)
    s = fmt.format(n) + suffix
    jitter = 0 if p >= 1 else int(6 * math.sin(lt * 60))
    d.text((x, y + jitter), s, font=head(size), fill=col, anchor="mm")
    return p

def glow_ring(d, cx, cy, r, col, lt):
    for i in range(6):
        rr = r + i * 8; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=A(col, 90 - i * 14), width=6)


# ---------- dot-matrix map of Australia (stylised, drawn from rough lon/lat) ----------
_AU = [(113.5, -22), (114, -26.5), (115, -34), (118, -35), (123, -34), (129, -31.6), (132, -32), (135, -34.8), (138, -35.5), (140, -38), (144, -38.3), (146.5, -39),
       (150, -37.5), (151.3, -34), (153.5, -28.5), (153, -25), (150, -22), (146, -19), (145.5, -15), (143.5, -11), (142, -11), (141.5, -15), (140.5, -17.5), (137, -16),
       (136.5, -12), (132.5, -11.5), (130, -13), (129, -15), (126, -14), (123, -17), (122, -18.5), (119, -20), (116, -21)]
_TAS = [(144.8, -40.8), (148.3, -41), (147.5, -43.4), (146, -43.5)]
def _proj(lon, lat, w=900): return (lon - 113) / 41 * w, (-lat - 10) / 34 * w * 34 / 41
_mask = Image.new("L", (900, 760), 0); _md = ImageDraw.Draw(_mask)
_md.polygon([_proj(*p) for p in _AU], fill=255); _md.polygon([_proj(*p) for p in _TAS], fill=255)
_m = np.array(_mask); AUDOTS = [(x, y) for y in range(0, 760, 22) for x in range(0, 900, 22) if _m[y, x]]
CITIES = {"Sydney": (151.2, -33.9), "Melbourne": (145.0, -37.8), "Brisbane": (153.0, -27.5), "Perth": (115.9, -32.0), "Adelaide": (138.6, -34.9), "Armidale": (151.65, -30.5)}

def ausmap(d, cx, cy, lt, pins=(), s=1.0, col=ACC):
    ox, oy = cx - 450 * s, cy - 380 * s
    rev = prog(lt, 0.0, 0.8)
    for i, (x, y) in enumerate(AUDOTS):
        if (i % 97) / 97 > rev: continue
        r = 6 * s; d.ellipse((ox + x * s - r, oy + y * s - r, ox + x * s + r, oy + y * s + r), fill=A(col, 150))
    for city, at in pins:
        if lt < at: continue
        px, py = _proj(*CITIES[city]); pulse(d, ox + px * s, oy + py * s, lt - at, RED, r=70, n=2, core=13)
