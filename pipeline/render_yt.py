# 16:9 long-form explainer renderer (YouTube) in the @ad.cybernews blog theme.
BRAND = "AD · CYBERSEC"  # YouTube channel is @ad.cybersec (AD, Dec 11, 2026)
import os, sys, math, subprocess, hashlib, pickle, random
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as R
import render3 as b
import render4 as k
import render_pqc as P
from render import music_bed, whoosh, ease_out, ease_back, SR

W, H, FPS = 1920, 1080, 30
ACC, TEXT, DARK, SURF, LINE, MUTED, DOT = b.ACC, b.TEXT, b.DARK, b.SURF, b.LINE, b.MUTED, b.DOT
RED, GREEN, YEL = k.RED, k.GREEN, k.YEL
BG = b.BGC
head, body, mono = b.head, b.body, b.mono
padlock, shield, tag, stamp, chip, capitol, pop = P.padlock, P.shield, P.tag, P.stamp, P.chip, P.capitol, P.pop
OUT = os.path.join(b.ROOT, "out_yt"); os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(OUT, "cache"); os.makedirs(CACHE, exist_ok=True)

def prog(lt, at, d=0.5): return ease_out(min(1, max(0, (lt - at) / d)))
def ctext(d, x, y, s, size, col=TEXT, f=None, anchor="mm"):
    d.text((x, y), s, font=(f or head)(size), fill=col, anchor=anchor)
def fit(d, s, size, maxw, f=None):
    f = f or head
    while d.textlength(s, font=f(size)) > maxw and size > 20: size -= 4
    return size
def bigline(d, y, s, col=TEXT, size=96, maxw=1700):
    sz = fit(d, s, size, maxw); ctext(d, W // 2 + 6, y + 6, s, sz, DARK); ctext(d, W // 2, y, s, sz, col)
def box(d, x0, y0, x1, y1, fill=SURF, shadow=ACC, outline=LINE):
    d.rectangle((x0 + 12, y0 + 12, x1 + 12, y1 + 12), fill=shadow)
    d.rectangle((x0, y0, x1, y1), fill=fill, outline=outline, width=4)
def check(d, x, y, s=1.0, col=GREEN):
    d.line([(x - 18 * s, y), (x - 4 * s, y + 15 * s), (x + 22 * s, y - 16 * s)], fill=col, width=int(9 * s), joint="curve")
def atom(d, cx, cy, s, t, col=ACC):
    for i in range(3):
        a = t * 0.8 + i * math.pi / 3
        pts = [(cx + s * math.cos(u) * math.cos(a) - s * 0.35 * math.sin(u) * math.sin(a), cy + s * math.cos(u) * math.sin(a) + s * 0.35 * math.sin(u) * math.cos(a)) for u in np.linspace(0, 2 * math.pi, 60)]
        d.line(pts + [pts[0]], fill=col, width=5)
    d.ellipse((cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14), fill=YEL)
def phone(d, cx, cy, ok=0.0):
    box(d, cx - 110, cy - 210, cx + 110, cy + 210, fill=DARK, shadow=ACC)
    d.rounded_rectangle((cx - 90, cy - 175, cx + 90, cy + 175), 14, fill=SURF)
    d.ellipse((cx - 12, cy + 185, cx + 12, cy + 205), outline=LINE, width=3)
    padlock(d, cx, cy - 10, 110, col=GREEN if ok > 0 else ACC)
def magnifier(d, cx, cy, r, col=YEL):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=10)
    d.line((cx + r * 0.7, cy + r * 0.7, cx + r * 1.6, cy + r * 1.6), fill=col, width=18)

# ---------------- scenes (d, lt, dur, a) ----------------
def sc_agencies(d, lt, dur, a):
    bigline(d, 170, "JOINT WARNING", YEL, 80)
    padlock(d, 960, 500, int(300 * pop(lt, 0)))
    if lt > 0.8: k.warn_tri(d, 1130, 370, int(120 * pop(lt, 0.8, 0.3)), lt)
    for i, s in enumerate(["NSA", "CISA", "WHITE HOUSE CYBER OFFICE"]):
        if lt > 0.4 + i * 0.35: tag(d, [520, 860, 1330][i], 800, s, TEXT, DARK, 44)

def sc_disclose(d, lt, dur, a):
    chip(d, 560, 430, int(220 * pop(lt, 0.1)), lt); ctext(d, 560, 620, "FRONTIER AI LABS", 30, MUTED, mono)
    capitol(d, 1360, 450, int(260 * pop(lt, 0.4))); ctext(d, 1360, 620, "US GOVERNMENT", 30, MUTED, mono)
    p = prog(lt, 0.7, dur * 0.3)
    if p > 0:
        x = 720 + (1180 - 720) * p
        d.line((720, 430, x, 430), fill=ACC, width=10)
        d.rectangle((x - 34, 400, x + 34, 460), fill=TEXT); d.line((x - 34, 400, x, 432, x + 34, 400), fill=DARK, width=5)
    if lt > dur * 0.55:
        padlock(d, 560, 790, int(110 * pop(lt, dur * 0.55)), col=YEL)
        ctext(d, 660, 790, "AFFECTS SOME ENCRYPTION IN USE TODAY", 52, TEXT, anchor="lm")

NAMES = ["AMAZON", "ANTHROPIC", "APPLE", "CLOUDFLARE", "GOOGLE", "MICROSOFT", "OPENAI", "ORACLE"]
def sc_eight(d, lt, dur, a):
    bigline(d, 160, "8 COMPANIES BACKED IT", TEXT, 76)
    for i, n in enumerate(NAMES):
        at = 0.2 + i * dur * 0.45 / 8
        if lt < at: continue
        kk = pop(lt, at, 0.3); x = 330 + (i % 4) * 420; y = 340 + (i // 4) * 170
        w, h = int(380 * kk), int(120 * kk)
        box(d, x - w // 2, y - h // 2, x + w // 2, y + h // 2)
        if kk > 0.6: ctext(d, x, y, n, int(48 * min(1, kk)))
    if lt > dur * 0.7: stamp(d, 960, 760, "AS SOON AS POSSIBLE", YEL, ease_back(min(1, (lt - dur * 0.7) / 0.3)), rot=-4, size=70)

def sc_question(d, lt, dur, a):
    bigline(d, 300, "DID AI JUST", TEXT, 120); bigline(d, 450, "BREAK ENCRYPTION?", YEL, 120)
    imp = a["_imp"]
    if lt > imp: stamp(d, 960, 720, "NO.", GREEN, ease_back(min(1, (lt - imp) / 0.3)), rot=-6, size=150)

def sc_title(d, lt, dur, a):
    for i in range(14):
        for j in range(7):
            x = 160 + i * 125 + 30 * math.sin(lt * 0.6 + j); y = 140 + j * 120
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=LINE)
    kk = pop(lt, 0.1, 0.5)
    if kk > 0.2:
        box(d, 260, 330, 1660, 650, fill=DARK)
        ctext(d, 960, 430, "THE POST-QUANTUM WARNING", int(92 * min(1, kk)))
        ctext(d, 960, 560, "EXPLAINED", int(92 * min(1, kk)), ACC)
    if lt > 1.2: ctext(d, 960, 760, "NSA · CISA · ONCD · DEC 2026", 34, MUTED, mono)

def sc_host(d, lt, dur, a):
    kk = pop(lt, 0, 0.4); f = head(int(110 * kk)); s = "@ad.cybersec"; w = d.textlength(s, font=f)
    d.rounded_rectangle((960 - w / 2 - 60, 420 - 90, 960 + w / 2 + 60, 420 + 90), 90, fill=ACC)
    d.text((960, 420), s, font=f, fill=b.ON_ACC, anchor="mm")
    if lt > 0.6: ctext(d, 960, 600, "CLOUD SECURITY · AI SECURITY", 40, TEXT, mono)
    if lt > 1.0: tag(d, 960, 740, "AI VOICEOVER OF MY SCRIPT", SURF, ACC, 34)

def sc_keyx(d, lt, dur, a):
    ok = lt > dur * 0.7
    phone(d, 380, 470, ok); phone(d, 1540, 470, ok)
    for x in range(520, 1400, 40): d.line((x, 470, x + 20, 470), fill=LINE, width=6)
    for i in range(3):
        p = ((lt * 0.5 + i / 3) % 1)
        if lt < 0.4: break
        x = 520 + 880 * p if i % 2 == 0 else 1400 - 880 * p
        padlock(d, int(x), 440, 60, col=YEL)
    k.hacker(d, 960, 740, 170, lt)
    if lt > 1.2:
        s = "".join(random.Random(int(lt * 8)).choice("#@%&*!?$x9k") for _ in range(10))
        ctext(d, 960, 600, s, 40, RED, mono)
    if ok:
        check(d, 380, 220, 2.2); check(d, 1540, 220, 2.2)
        ctext(d, 960, 330, "SECRET KEY AGREED", 56, GREEN)

def sc_pk(d, lt, dur, a):
    bigline(d, 190, "PUBLIC-KEY CRYPTOGRAPHY", TEXT, 92)
    for i, (n, s) in enumerate([("RSA", "big prime numbers"), ("ECC", "elliptic curves")]):
        at = dur * (0.35 + 0.25 * i)
        if lt < at: continue
        kk = pop(lt, at); x = 660 + 600 * i
        box(d, x - int(220 * kk), 360, x + int(220 * kk), 660)
        if kk > 0.6: ctext(d, x, 470, n, 130, ACC); ctext(d, x, 590, s, 34, MUTED, mono)

def sc_oneway(d, lt, dur, a):
    box(d, 180, 230, 900, 700); box(d, 1020, 230, 1740, 700, shadow=RED)
    ctext(d, 540, 300, "EASY", 40, GREEN, mono); ctext(d, 1380, 300, "REVERSE IT", 40, RED, mono)
    ctext(d, 540, 430, "17 × 23", 110)
    if lt > dur * 0.18: ctext(d, 540, 570, "= 391", 110, GREEN); check(d, 800, 570, 1.6)
    if lt > dur * 0.28:
        big = lt > dur * 0.5
        ctext(d, 1380, 430, "2048-bit number" if big else "391", 64 if big else 110)
        ctext(d, 1380, 570, "= ? × ?", 110, YEL)
        cx, cy = 1650, 300; d.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), outline=TEXT, width=6)
        an = lt * 6; d.line((cx, cy, cx + 30 * math.cos(an), cy + 30 * math.sin(an)), fill=TEXT, width=6)
        if big: ctext(d, 1380, 650, "longer than the age of the universe", 32, MUTED, mono)
    if lt > dur * 0.82: tag(d, 960, 820, "A ONE-WAY DOOR", YEL, DARK, 52)

def sc_shor(d, lt, dur, a):
    ctext(d, 560, 460, "1994", int(260 * pop(lt, 0)), YEL)
    if lt > dur * 0.2:
        kk = pop(lt, dur * 0.2); box(d, 1000, 300, 1000 + int(720 * kk), 620)
        if kk > 0.7: ctext(d, 1360, 400, "SHOR'S ALGORITHM", 64); ctext(d, 1360, 500, "breaks RSA and ECC", 36, MUTED, mono)
    if lt > dur * 0.6: atom(d, 1360, 790, 110 * pop(lt, dur * 0.6), lt); ctext(d, 1110, 790, "QUANTUM ONLY", 36, ACC, mono, anchor="rm")

def sc_notyet(d, lt, dur, a):
    atom(d, 960, 230, 120, lt, col=MUTED)
    for i, n in enumerate(["RSA", "ECC"]):
        x = 700 + 520 * i; padlock(d, x, 520, 230); ctext(d, x, 700, n, 48)
    if lt > dur * 0.55: stamp(d, 960, 520, "NOT YET", YEL, ease_back(min(1, (lt - dur * 0.55) / 0.3)), rot=-8, size=130)
    if lt > dur * 0.82: tag(d, 960, 840, "SO WHY WORRY NOW?", RED, TEXT, 50)

def vault(d, vx, vy, open_=0.0, label=None, red=False):
    box(d, vx - 200, vy - 220, vx + 200, vy + 220)
    if open_ > 0:
        d.rectangle((vx - 180, vy - 200, vx - 180 + 360 * (1 - open_), vy + 200), fill=DARK)
        if open_ > 0.6: ctext(d, vx, vy, "READABLE", 54, RED)
    else:
        d.ellipse((vx - 80, vy - 80, vx + 80, vy + 80), outline=LINE, width=14)
    if label: tag(d, vx, vy - 290, label, RED if red else TEXT, TEXT if red else DARK, 44)

def sc_harvest(d, lt, dur, a):
    k.hacker(d, 400, 470, 280, lt)
    flip = lt > dur * 0.62
    vault(d, 1450, 470, 0, "DECRYPT LATER" if flip else "STORE NOW", flip)
    for i in range(12):
        p = (lt * 1.2 - i * 0.3) % 1.6
        if p > 1 or lt < i * 0.2: continue
        x = 560 + (1240 - 560) * p; y = 440 + 70 * math.sin(i * 1.7) - 110 * math.sin(p * math.pi)
        padlock(d, int(x), int(y), 60, col=YEL)
    if flip: bigline(d, 840, "HARVEST NOW, DECRYPT LATER", RED, 72)

def sc_longlived(d, lt, dur, a):
    bigline(d, 170, "SENSITIVE FOR 10+ YEARS", YEL, 80)
    for i, s in enumerate(["HEALTH\nRECORDS", "GOVERNMENT\nSECRETS", "TRADE\nSECRETS", "IDENTITY\nDOCUMENTS"]):
        at = 0.3 + i * dur * 0.18
        if lt < at: continue
        kk = pop(lt, at, 0.3); x = 285 + 450 * i
        box(d, x - int(200 * kk), 330, x + int(200 * kk), 650)
        if kk > 0.7:
            padlock(d, x, 420, 90, col=ACC)
            d.multiline_text((x, 570), s, font=head(44), fill=TEXT, anchor="mm", align="center")

def sc_calendar(d, lt, dur, a):
    p = prog(lt, 0.3, dur * 0.4); yr = 2026 + int(round(9 * p))
    box(d, 420, 260, 860, 660); d.rectangle((420, 260, 860, 340), fill=RED)
    ctext(d, 640, 300, "YEAR", 36, TEXT, mono); ctext(d, 640, 500, str(yr), 130, YEL if yr == 2035 else TEXT)
    vault(d, 1380, 460, prog(lt, dur * 0.55, 0.6))
    if lt > dur * 0.62: ctext(d, 1380, 740, "your 2026 secrets", 36, MUTED, mono)
    if lt > dur * 0.8: stamp(d, 960, 820, "THE DEADLINE IS NOW", RED, ease_back(min(1, (lt - dur * 0.8) / 0.3)), rot=-3, size=72)

def sc_contest(d, lt, dur, a):
    bigline(d, 160, "NIST'S WORLDWIDE COMPETITION", TEXT, 76); ctext(d, 960, 250, "2016 → 2024", 40, ACC, mono)
    rng = random.Random(3); win = {7, 16}; order = [i for i in range(24) if i not in win]; rng.shuffle(order)
    for i in range(24):
        x = 460 + (i % 8) * 143; y = 380 + (i // 8) * 150
        at = 0.2 + i * 0.05
        if lt < at: continue
        dead = i in order and lt > dur * 0.4 + order.index(i) * dur * 0.5 / 22
        col = ACC if (i in win and lt > dur * 0.9) else (DARK if dead else SURF)
        d.rectangle((x - 55, y - 55, x + 55, y + 55), fill=col, outline=LINE, width=3)
        if dead: d.line((x - 40, y - 40, x + 40, y + 40), fill=RED, width=8); d.line((x - 40, y + 40, x + 40, y - 40), fill=RED, width=8)
        else: padlock(d, x, y + 5, 50, col=YEL if i in win and lt > dur * 0.9 else MUTED)

def sc_winners(d, lt, dur, a):
    tag(d, 960, 160, "AUGUST 2024 · NIST STANDARDS", YEL, DARK, 44)
    for i, (n, s) in enumerate([("ML-KEM", "agreeing on keys"), ("ML-DSA", "digital signatures")]):
        at = dur * (0.3 + 0.3 * i)
        if lt < at: continue
        x = 680 + 560 * i; shield(d, x, 470, int(300 * pop(lt, at)), ACC)
        ctext(d, x, 700, n, 72); ctext(d, x, 780, s, 34, MUTED, mono)

def tiles4(d, lt, dur, items, title=None):
    if title: bigline(d, 160, title, TEXT, 72)
    for i, (n, s, at) in enumerate(items):
        if lt < dur * at: continue
        kk = pop(lt, dur * at, 0.3); x = 285 + 450 * i
        box(d, x - int(200 * kk), 320, x + int(200 * kk), 680)
        if kk > 0.7:
            d.ellipse((x - 55, 360, x + 55, 470), fill=ACC); ctext(d, x, 415, "PQ", 50, DARK)
            ctext(d, x, 550, n, fit(d, n, 52, 360)); ctext(d, x, 620, s, 28, MUTED, mono)

def sc_apps(d, lt, dur, a):
    tiles4(d, lt, dur, [("SIGNAL", "since 2023", 0.15), ("iMESSAGE", "iOS 17.4", 0.33), ("CHROME", "uses it", 0.48), ("CLOUDFLARE", ">50% human traffic, 2025", 0.62)], "ALREADY IN USE")

def lattice_pts(sk=0.35, n=9, m=5, cx=960, cy=470, sp=120):
    pts = []
    for i in range(-n, n + 1):
        for j in range(-m, m + 1):
            x = cx + i * sp + j * sp * sk; y = cy + j * sp * 0.8
            if 220 < x < 1700 and 170 < y < 790: pts.append((x, y))
    return pts

def sc_grid2d(d, lt, dur, a):
    for x, y in lattice_pts():
        r = 9 * pop(lt, (x / 1920) * 1.2, 0.3); d.ellipse((x - r, y - r, x + r, y + r), fill=ACC)
    if lt > dur * 0.6:
        tx, ty = 1020 + 18 * math.sin(lt * 23), 452 + 18 * math.cos(lt * 19)
        d.ellipse((tx - 16, ty - 16, tx + 16, ty + 16), fill=RED)
        d.ellipse((1020 - 60, 452 - 60, 1020 + 60, 452 + 60), outline=RED, width=3)
        ctext(d, 1020, 560, "+ noise", 34, RED, mono)
    if lt > dur * 0.85: tag(d, 960, 850, "FIND THE CLOSEST POINT", YEL, DARK, 48)

def sc_grid3d(d, lt, dur, a):
    ang, ang2 = lt * 0.5, 0.5 + 0.2 * math.sin(lt * 0.3); pts = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            for l in range(-3, 4):
                x, y, z = i + 0.3 * j, j + 0.2 * l, l + 0.25 * i
                x, z = x * math.cos(ang) - z * math.sin(ang), x * math.sin(ang) + z * math.cos(ang)
                y, z = y * math.cos(ang2) - z * math.sin(ang2), y * math.sin(ang2) + z * math.cos(ang2)
                pts.append((z, 960 + x * 85, 470 + y * 85))
    for z, x, y in sorted(pts):
        r = max(2, 5 + 2.2 * (z + 4)); c = tuple(int(LINE[q] + (ACC[q] - LINE[q]) * min(1, (z + 4) / 8)) for q in range(3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    tag(d, 960, 150, "HUNDREDS OF DIMENSIONS + NOISE", SURF, ACC, 40)
    if lt > dur * 0.6: tag(d, 960, 840, "HARD, EVEN FOR QUANTUM", GREEN, DARK, 48)

def sc_structured(d, lt, dur, a):
    cols = [ACC, YEL, (120, 140, 255)]
    for i in range(12):
        for j in range(5):
            x = 330 + i * 115; y = 230 + j * 115
            if lt < 0.05 * i: continue
            d.rectangle((x - 48, y - 48, x + 48, y + 48), fill=SURF, outline=LINE, width=3)
            c = cols[(i + j) % 3]; d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=c)
    if lt > dur * 0.3: tag(d, 960, 860, "STRUCTURED = FAST", ACC, DARK, 48)
    if lt > dur * 0.62:
        mx = 400 + 1100 * prog(lt, dur * 0.62, dur * 0.35); magnifier(d, mx, 420, 110)
        tag(d, 960, 860, "STRUCTURE = PATTERNS TO ATTACK", YEL, DARK, 48)

def sc_papers(d, lt, dur, a):
    tag(d, 960, 150, "NOVEMBER 30, 2026", YEL, DARK, 44)
    for i in range(4):
        at = 0.6 + i * 0.35
        if lt < at: continue
        kk = pop(lt, at, 0.3); x = 380 + i * 290; y = 470
        box(d, x - 120, y - 170 * kk, x + 120, y + 170 * kk, fill=TEXT, shadow=ACC)
        if kk > 0.8:
            ctext(d, x, y - 120, f"PAPER {i + 1}", 30, DARK, mono)
            for r in range(7): d.line((x - 90, y - 70 + r * 30, x + 90 - (r % 3) * 30, y - 70 + r * 30), fill=MUTED, width=6)
    if lt > dur * 0.55:
        chip(d, 1550, 470, int(220 * pop(lt, dur * 0.55)), lt)
        ctext(d, 1550, 690, "unreleased Claude models", 32, MUTED, mono)

def sc_aiattack(d, lt, dur, a):
    x0, y0, x1, y1 = 760, 220, 1720, 760
    d.line((x0, y1, x1, y1), fill=TEXT, width=5); d.line((x0, y0, x0, y1), fill=TEXT, width=5)
    ctext(d, x1, y1 + 40, "KEY SIZE →", 30, MUTED, mono, anchor="rm"); ctext(d, x0 - 20, y0, "COST", 30, MUTED, mono, anchor="rm")
    ctext(d, x0 + 10, y0 + 10, "illustrative", 24, MUTED, mono, anchor="lt")
    p = prog(lt, 0.5, dur * 0.45); n = max(2, int(80 * p))
    old = [(x0 + (x1 - x0) * i / 79, y1 - (y1 - y0) * (i / 79) ** 2.2) for i in range(n)]
    new = [(x0 + (x1 - x0) * i / 79, y1 - (y1 - y0) * 0.5 * (i / 79) ** 1.2 - 110) for i in range(n)]
    d.line(old, fill=MUTED, width=8); d.line(new, fill=ACC, width=8)
    if p > 0.95: ctext(d, x1 - 10, y0 + 40, "previous best", 30, MUTED, mono, anchor="rm"); ctext(d, x1 - 10, y0 + 230, "new quantum algorithm", 30, ACC, mono, anchor="rm")
    chip(d, 380, 470, 220, lt)
    if lt > dur * 0.78: stamp(d, 1240, 850, "NOT A PRACTICAL ATTACK", GREEN, ease_back(min(1, (lt - dur * 0.78) / 0.3)), rot=-3, size=56)

def sc_proofs(d, lt, dur, a):
    tag(d, 960, 150, "LEAN 4 · MACHINE-CHECKED", SURF, ACC, 40)
    n = int(132 * prog(lt, 0.4, dur * 0.5)); ctext(d, 620, 450, str(n), 240, GREEN); ctext(d, 620, 620, "MAIN STATEMENTS CHECKED", 36, MUTED, mono)
    for r in range(8):
        if lt < 0.5 + r * 0.25: continue
        y = 280 + r * 62; check(d, 1150, y, 1.0); d.line((1200, y, 1600 - (r % 3) * 80, y), fill=LINE, width=10)

def person(d, x, y, s, col):
    d.ellipse((x - s * 0.3, y - s * 0.9, x + s * 0.3, y - s * 0.3), fill=col)
    d.pieslice((x - s * 0.55, y - s * 0.25, x + s * 0.55, y + s * 0.85), 180, 360, fill=col)

def sc_cirg(d, lt, dur, a):
    bigline(d, 150, "21 INDEPENDENT CRYPTOGRAPHERS", TEXT, 72)
    for i in range(21):
        if lt < 0.3 + i * 0.08: continue
        x = 510 + (i % 7) * 150; y = 330 + (i // 7) * 170
        person(d, x, y, 90 * pop(lt, 0.3 + i * 0.08, 0.25), ACC if i % 4 else TEXT)
    imp = a["_imp"]
    if lt > imp: stamp(d, 960, 470, "GALACTIC", YEL, ease_back(min(1, (lt - imp) / 0.3)), rot=-7, size=150)

def sc_big(d, lt, dur, a):
    ctext(d, 900, 210, "2", 150, YEL); ctext(d, 975, 160, "1000", 70, YEL, anchor="lm"); ctext(d, 1180, 210, "quantum operations", 40, TEXT, mono, anchor="lm")
    if lt > dur * 0.65:
        digs = str(2 ** 1000)
        shown = digs[: int(302 * prog(lt, dur * 0.65, dur * 0.25))]
        for r in range(4): ctext(d, 960, 330 + r * 50, shown[r * 76:(r + 1) * 76], 30, MUTED, mono)
        ctext(d, 960, 545, "≈ 300 digits", 34, ACC, mono)
    if lt > dur * 0.15:
        p = prog(lt, dur * 0.15, dur * 0.35)
        d.rectangle((200, 650, 200 + 500 * p, 720), fill=YEL); ctext(d, 210, 760, "2^1000 ops", 30, YEL, mono, anchor="lt")
        for x in range(760, 1240, 60): d.line((x, 685, x + 30, 685), fill=LINE, width=6)
        ctext(d, 1720, 685, "ATTACK NEEDS FAR MORE →", 36, RED, anchor="rm")

def rows(d, lt, dur, items, x=300, y0=260, gap=150, size=52):
    for i, (s, at) in enumerate(items):
        if lt < dur * at: continue
        kk = pop(lt, dur * at, 0.3); y = y0 + i * gap
        box(d, x, y - 55, x + int(1320 * kk), y + 55)
        if kk > 0.7: check(d, x + 70, y, 1.4); ctext(d, x + 130, y, s, fit(d, s, size, 1150), anchor="lm")

def sc_nothing(d, lt, dur, a):
    rows(d, lt, dur, [("NO PRACTICAL ATTACK FOUND", 0.05), ("NO GAIN FOR NORMAL COMPUTERS", 0.2), ("MORE CONFIDENCE IN UNSTRUCTURED LATTICES", 0.78)], y0=230, gap=290)
    if lt > dur * 0.4:
        y = 375; box(d, 300, y - 60, 1620, y + 60, fill=DARK, shadow=YEL)
        ctext(d, 960, y, "“change nothing for the security of systems in use today”", 40, YEL)
        ctext(d, 1600, y + 95, "ANTHROPIC", 26, MUTED, mono, anchor="rm")

def sc_unknowns(d, lt, dur, a):
    box(d, 360, 150, 1560, 800, fill=TEXT, shadow=ACC)
    ctext(d, 960, 220, "JOINT STATEMENT · DEC 2", 44, DARK)
    for i, (s, at) in enumerate([("WHICH COMPANIES?", 0.3), ("WHAT DISCOVERIES?", 0.5), ("LINKED TO ANTHROPIC'S PAPERS?", 0.72)]):
        y = 360 + i * 140; ctext(d, 420, y, s, 40, DARK, anchor="lm")
        d.rectangle((1120, y - 30, 1500, y + 30), fill=DARK)
        if lt > dur * at: stamp(d, 1310, y, "UNKNOWN", RED, ease_back(min(1, (lt - dur * at) / 0.3)), rot=-6, size=48)

def sc_notimm(d, lt, dur, a):
    stamp(d, 960, 300, "NOT AN IMMEDIATE THREAT", GREEN, ease_back(min(1, lt / 0.35)), rot=-3, size=66)
    if lt > dur * 0.45:
        tag(d, 960, 560, "NSA → NATIONAL SECURITY SYSTEMS", SURF, ACC, 40)
        bigline(d, 720, "\"IMMEDIATELY ACCELERATE\"", YEL, 84)

def timeline(d, lt, dur, items, y=470):
    n = len(items); xs = [260 + i * (1400 / max(1, n - 1)) for i in range(n)] if n > 1 else [960]
    d.line((180, y, 1740, y), fill=LINE, width=8)
    for (dt, lab, col, at), x in zip(items, xs):
        if lt < dur * at: continue
        kk = pop(lt, dur * at, 0.3)
        d.ellipse((x - 26 * kk, y - 26 * kk, x + 26 * kk, y + 26 * kk), fill=col, outline=TEXT, width=4)
        ctext(d, x, y - 80, dt, 44, col)
        d.multiline_text((x, y + 110), lab, font=body(30, 600), fill=TEXT, anchor="mm", align="center")

TL_ALL = [("JUL 2026", "HAWK key recovered,\nscheme withdrawn", RED, 0.0), ("NOV 30", "Lattice papers\n(galactic attack)", YEL, 0.12),
          ("DEC 2", "US agencies\nwarn", ACC, 0.24), ("DEC 3", "8 companies\nback it", ACC, 0.36)]
def sc_hawk(d, lt, dur, a):
    timeline(d, lt, dur, [("JUL 2026", "Claude-derived attack recovers\na HAWK signing key", RED, 0.15)])
    if lt > dur * 0.75: stamp(d, 960, 800, "SCHEME WITHDRAWN NEXT DAY", RED, ease_back(min(1, (lt - dur * 0.75) / 0.3)), rot=-3, size=60)
def sc_pattern(d, lt, dur, a):
    timeline(d, lt, dur, TL_ALL)
    if lt > dur * 0.55: bigline(d, 180, "AI IS NOW DOING SERIOUS CRYPTANALYSIS", YEL, 70)

def track(d, lt, dur, y, label, items, at0):
    if lt < dur * at0: return
    ctext(d, 170, y, label, 40, TEXT, anchor="lm")
    x0 = 560; d.line((x0, y, 1760, y), fill=LINE, width=8)
    for yr, lab, at in items:
        if lt < dur * at: continue
        x = x0 + (yr - 2026) / 9 * 1180; kk = pop(lt, dur * at, 0.3)
        d.ellipse((x - 22 * kk, y - 22 * kk, x + 22 * kk, y + 22 * kk), fill=ACC)
        ctext(d, x, y - 60, str(yr), 44, YEL); ctext(d, x, y + 60, lab, 28, TEXT, mono)

INDIA = [(2029, "critical infra", 0.45), (2033, "all enterprises", 0.75)]
UK = [(2028, "plan", 0.5), (2031, "high priority", 0.62), (2035, "everything", 0.78)]
def sc_india(d, lt, dur, a):
    bigline(d, 150, "INDIA ALREADY HAS DEADLINES", TEXT, 72)
    track(d, lt, dur, 420, "INDIA · DST", INDIA, 0.05)
def sc_certin(d, lt, dur, a):
    bigline(d, 150, "INDIA ALREADY HAS DEADLINES", TEXT, 72)
    track(d, lt, 0, 420, "INDIA · DST", INDIA, 0)
    if lt > 0.2: tag(d, 960, 270, "CERT-IN 2025: BILL OF MATERIALS INCLUDES CRYPTOGRAPHY", SURF, ACC, 32)
    track(d, lt, dur, 700, "UK · NCSC", UK, 0.4)
def sc_pressure(d, lt, dur, a):
    track(d, lt, 0, 420, "INDIA · DST", INDIA, 0); track(d, lt, 0, 700, "UK · NCSC", UK, 0)
    stamp(d, 960, 560, "HIT THEM EARLY", YEL, ease_back(min(1, max(0, lt - 0.4) / 0.3)), rot=-5, size=110)

def sc_you(d, lt, dur, a):
    P.card_list(d, 460, 200, 1000, "IF YOU'RE A REGULAR USER", ["Update phone, apps, browser", "Updates bring the new crypto", "No need to delete WhatsApp"], lt, 0.1, ACC)

def numbered(d, lt, n, title, col=YEL):
    d.ellipse((180, 110, 300, 230), fill=col); ctext(d, 240, 170, str(n), 80, DARK)
    ctext(d, 340, 170, title, 80, TEXT, anchor="lm")
def sc_co1(d, lt, dur, a):
    if lt < dur * 0.2: bigline(d, 470, "IF YOU RUN IT OR SECURITY", TEXT, 96); return
    numbered(d, lt, 1, "INVENTORY")
    for i, s in enumerate(["CERTIFICATES", "VPNs", "APIs", "CODE SIGNING", "HARDWARE"]):
        at = dur * (0.32 + i * 0.08)
        if lt > at: tag(d, 360 + (i % 3) * 600, 380 + (i // 3) * 180, s, SURF, TEXT, 48)
    if lt > dur * 0.8: tag(d, 960, 800, "CRYPTOGRAPHIC BILL OF MATERIALS (CBOM)", ACC, DARK, 46)
def sc_co2(d, lt, dur, a):
    numbered(d, lt, 2, "GO HYBRID")
    fall = lt > dur * 0.62
    padlock(d, 700, 500, 260, col=(90, 96, 110)); ctext(d, 700, 690, "X25519 (classical)", 34, MUTED, mono)
    if fall: d.line((580, 380, 820, 620), fill=RED, width=14); d.line((580, 620, 820, 380), fill=RED, width=14)
    ctext(d, 960, 500, "+", 120, TEXT)
    if lt > dur * 0.2: shield(d, 1220, 500, int(300 * pop(lt, dur * 0.2)), ACC); ctext(d, 1220, 690, "ML-KEM-768", 34, ACC, mono)
    tag(d, 960, 260, "TLS 1.3", SURF, ACC, 40)
    if fall: tag(d, 960, 820, "STILL PROTECTED", GREEN, DARK, 50)
def sc_co3(d, lt, dur, a):
    numbered(d, lt, 3, "CRYPTO AGILITY")
    p = prog(lt, dur * 0.3, 0.8)
    padlock(d, int(700 - 600 * p), 500, 240, col=(90, 96, 110))
    if p > 0: shield(d, int(1900 - 1200 * p), 500, 280, ACC)
    cx, cy = 1500, 300; d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), outline=TEXT, width=8)
    an = lt * 4 - math.pi / 2; d.line((cx, cy, cx + 55 * math.cos(an), cy + 55 * math.sin(an)), fill=YEL, width=8)
    if lt > dur * 0.6: tag(d, 960, 820, "HOW LONG TO SWAP AN ALGORITHM?", YEL, DARK, 50)
def sc_dontpause(d, lt, dur, a):
    kk = pop(lt, 0)
    d.rectangle((780, 300 - 150 * kk, 880, 300 + 150 * kk), fill=RED); d.rectangle((1040, 300 - 150 * kk, 1140, 300 + 150 * kk), fill=RED)
    if lt > dur * 0.3: d.line((720, 130, 1200, 470), fill=TEXT, width=20); stamp(d, 960, 600, "DON'T PAUSE THE MIGRATION", YEL, ease_back(min(1, (lt - dur * 0.3) / 0.3)), rot=-4, size=70)
    if lt > dur * 0.65: ctext(d, 960, 800, "waiting keeps old, easier-to-break crypto in use", 36, MUTED, mono)

def sc_trust(d, lt, dur, a):
    padlock(d, 1150, 480, 300)
    for i in range(9):
        p = (lt * 0.9 + i / 9) % 1; y = 300 + i * 45
        x = 200 + 780 * min(1, p * 1.4) if p < 0.71 else 980 - 600 * (p - 0.71)
        d.line((x - 70, y, x, y), fill=MUTED if p < 0.71 else RED, width=6)
    ctext(d, 520, 210, "DECADES OF HUMAN ATTACKS", 40, MUTED, mono)
    if lt > dur * 0.65: tag(d, 960, 840, "THAT WAS THE EVIDENCE", YEL, DARK, 52)
def sc_newattacker(d, lt, dur, a):
    g = 0.5 + 0.5 * math.sin(lt * 4)
    d.ellipse((650 - 200 - 30 * g, 470 - 200 - 30 * g, 650 + 200 + 30 * g, 470 + 200 + 30 * g), outline=ACC, width=4)
    chip(d, 650, 470, 240, lt); padlock(d, 1300, 470, 280, col=GREEN if lt > dur * 0.6 else ACC)
    ctext(d, 650, 760, "NEVER TIRES · CHECKS ITS OWN PROOFS", 32, ACC, mono)
    if lt > dur * 0.6: tag(d, 1300, 760, "NOTHING BROKEN THIS WEEK", GREEN, DARK, 40)
def sc_question2(d, lt, dur, a):
    ctext(d, 960, 280, "WHEN WILL QUANTUM COMPUTERS ARRIVE?", 64, MUTED)
    if lt > dur * 0.25: d.line((300, 285, 300 + 1320 * prog(lt, dur * 0.25, 0.4), 285), fill=RED, width=10)
    if lt > dur * 0.3: bigline(d, 480, "HOW FAST CAN WE CHANGE OUR LOCKS?", YEL, 80)
    if lt > dur * 0.7: tag(d, 960, 700, "CRYPTO AGILITY WINS", ACC, DARK, 56)
def sc_end(d, lt, dur, a):
    kk = pop(lt, 0); f = head(int(110 * kk)); s = "@ad.cybersec"; w = d.textlength(s, font=f)
    d.rounded_rectangle((960 - w / 2 - 60, 330, 960 + w / 2 + 60, 510), 90, fill=ACC); d.text((960, 420), s, font=f, fill=b.ON_ACC, anchor="mm")
    if lt > 0.8:
        kk2 = pop(lt, 0.8); d.rounded_rectangle((960 - 220 * kk2, 600, 960 + 220 * kk2, 700), 50, fill=RED)
        if kk2 > 0.7: ctext(d, 960, 650, "SUBSCRIBE", 52, TEXT)
    if lt > 1.4: ctext(d, 960, 790, "sources in the description", 34, MUTED, mono)
def sc_chapter(d, lt, dur, a):
    kk = pop(lt, 0, 0.35)
    ctext(d, 960, 380, f"{a['n']:02d}", int(150 * kk), ACC, mono)
    d.line((960 - 400 * kk, 480, 960 + 400 * kk, 480), fill=LINE, width=6)
    bigline(d, 580, a["title"].upper(), TEXT, 84)

SC = {k_[3:]: v for k_, v in globals().items() if k_.startswith("sc_")}

# ---------------- story ----------------
CH = ["Did AI just break encryption?", "The lock you use 100 times a day", "The problem from 1994", "Harvest now, decrypt later",
      "The fix: post-quantum cryptography", "What's inside the new lock: lattices", "An AI goes looking for cracks", "Galactic: why it's not a practical attack",
      "So why did the government sound the alarm?", "What about India?", "What you should actually do", "The real story"]
S = []
def seg(ch, scene, say, show=None, imp=None): S.append(dict(ch=ch, scene=scene, say=say, show=show, imp=imp))
seg(0, "agencies", "This week, the N S A, Sisa, and the White House cyber office put out a joint warning.")
seg(0, "disclose", "A I companies had told them about discoveries that affect the security of some of the encryption we use today.")
seg(0, "eight", "A day later, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, Open A I and Oracle backed it. Their message was simple. Switch to new encryption, as soon as possible.")
seg(0, "question", "So, did A I just break encryption? No.", imp=0.93)
seg(0, "title", "But what actually happened is more interesting than that. And it tells us something important about where security is going.")
seg(0, "host", "PH:aɪm ˈeɪ dˈiː. aɪ wˈɜːk ɪn klˈaʊd sɪkjˈʊɹᵻɾi. lˈɛts bɹˈeɪk ɪt dˈaʊn.", show="I'm AD. I work in cloud security. Let's break it down.")
seg(1, "keyx", "Every time you open your banking app, send a WhatsApp message, or see the padlock in your browser, something invisible happens first. Two devices that have never met agree on a secret key, over a network anyone can listen to.")
seg(1, "pk", "That trick is called public-key cryptography. The two most common versions are R S A, and elliptic curve cryptography, E C C.")
seg(1, "oneway", "Their security rests on one idea. Some maths problems are easy to do in one direction, and practically impossible to reverse. Multiply two huge prime numbers? Instant. Take the result, and find those two primes again? With today's computers, longer than the age of the universe. That one-way door protects almost everything online.")
seg(2, "shor", "In 1994, a mathematician named Peter Shor found a way around that door. Not on a normal computer. On a quantum computer.")
seg(2, "notyet", "Shor's algorithm can factor those huge numbers and break elliptic curves in a reasonable time, if you have a big enough, stable enough quantum computer. For thirty years, that if did a lot of work. Quantum computers today are still small and error prone. Nobody has one that can break R S A. So why is anyone worried now?")
seg(3, "harvest", "Because attackers don't need the quantum computer today. They just need your data today. Encrypted traffic can be recorded, stored, and kept for years. Security agencies call this harvest now, decrypt later.")
seg(3, "longlived", "Think about what stays sensitive for ten years or more. Health records. Government secrets. Trade secrets. Your identity documents.")
seg(3, "calendar", "If someone records that traffic today, and gets a capable quantum computer in 2035, your 2026 secrets become readable in 2035. That's why the deadline isn't when quantum computers arrive. It's now.")
seg(4, "contest", "The fix isn't a quantum computer of our own. It's new maths. In 2016, the US standards body NIST launched a worldwide competition to find encryption that even quantum computers can't break. Cryptographers from around the world submitted designs, and spent years attacking each other's work.")
seg(4, "winners", "In August 2024, NIST published the winners as official standards. The two you'll hear about most are M L Kem, for agreeing on keys, and M L D S A, for digital signatures.")
seg(4, "apps", "And this isn't theory anymore. Signal added post-quantum protection in 2023. Apple's iMessage got it in i O S seventeen point four. Chrome uses it. By late 2025, Cloudflare said more than half of human traffic it handles was already protected this way.")
seg(5, "grid2d", "So what are M L Kem and M L D S A built on? Something called lattices. Picture a grid of points. Not on paper. In hundreds of dimensions. Now hide a point near the grid, and add a little random noise.")
seg(5, "grid3d", "Finding the closest grid point sounds easy in two dimensions. In hundreds of dimensions, with noise, it's believed to be hard, even for a quantum computer.")
seg(5, "structured", "One detail matters for the rest of this story. To make them fast, M L Kem and M L D S A use structured lattices. Grids with a repeating pattern. Structure makes the maths efficient. But structure is also exactly what attackers like to look for.")
seg(6, "papers", "Which brings us to November 30, 2026. Anthropic published four research papers on lattice cryptography. The main result was found using their unreleased Claude models.")
seg(6, "aiattack", "It's a new quantum algorithm that attacks the structured lattice problems behind M L Kem and M L D S A. On paper, it gets faster than any previously known method as key sizes grow. That sounds like a headline that ends the world. It isn't. And the details are the whole story.")
seg(7, "proofs", "First, the proofs. The results came with machine-checked proofs in a tool called Lean. 132 main statements, checked by software, published openly.")
seg(7, "cirg", "Second, independent review. A new group of 21 cryptographers, the Cryptography Incident Review Group, with researchers from places like Stanford, M I T and E P F L, reviewed it. Their verdict? The attack is galactic.", imp=0.9)
seg(7, "big", "Here's what that means. Against the smallest standard settings, even two to the power of one thousand quantum operations would fall far short of what this attack needs. For scale, that number has about three hundred digits.")
seg(7, "nothing", "Anthropic said it tried to turn the method into a practical attack, and couldn't. It found no improvement for normal computers. In its own words, the results change nothing for the security of systems in use today. And three of the four papers actually increased confidence in the unstructured lattice designs.")
seg(8, "unknowns", "Here's the honest part. On December 2, the agencies said A I companies had disclosed discoveries that affect some cryptography in use today. They did not say which companies. They did not say what the discoveries were. And they did not confirm whether it's the Anthropic research, or something else entirely.")
seg(8, "notimm", "What they did say: this is not an immediate and widespread threat. And the N S A told the owners of the most sensitive US national security systems to immediately accelerate their move to quantum-resistant encryption.")
seg(8, "hawk", "This also isn't the first time. In July 2026, an earlier attack derived from Claude recovered a working signing key from a challenge version of a newer signature scheme called HAWK. The HAWK team withdrew it the next day.")
seg(8, "pattern", "The pattern is what matters. A I is now doing serious cryptanalysis. And it's getting better.")
seg(9, "india", "India isn't starting from zero. The Department of Science and Technology's quantum-safe roadmap, under the National Quantum Mission, targets quantum resilience for critical infrastructure by 2029, and post-quantum adoption across enterprises by 2033.")
seg(9, "certin", "Cert-In issued guidelines in 2025 asking for bills of materials that cover cryptography. The UK's N C S C wants high-priority migration done by 2031, and everything by 2035.")
seg(9, "pressure", "This week's warning doesn't change those plans. It adds pressure to hit them early.")
seg(10, "you", "If you're a regular user, this one is easy. Keep your phone, your apps, and your browser updated. Most of this migration reaches you through normal updates. You don't need to delete WhatsApp. Your bank isn't broken.")
seg(10, "co1", "If you run I T or security for a company, three things. One. Find where you use public-key crypto. Certificates, V P Ns, A P Is, code signing, hardware. Build a cryptographic bill of materials.")
seg(10, "co2", "Two. Use hybrid. For example, X twenty-five five-nineteen plus M L Kem seven sixty-eight in T L S one point three. If one layer ever falls, the other still protects you.")
seg(10, "co3", "Three. Build crypto agility. Ask one question. If an algorithm failed tomorrow, how long would it take us to swap it?")
seg(10, "dontpause", "And the experts were clear on one thing. Do not pause your migration because of this news. Waiting keeps the old, much easier to break encryption in use for longer.")
seg(11, "trust", "For decades, we trusted encryption because the smartest humans tried to break it, and failed. That was the evidence.")
seg(11, "newattacker", "Now there's a new kind of attacker in the room. One that never gets tired, and can check its own proofs. This week, it didn't break anything. But it changed the question.")
seg(11, "question2", "It's no longer just, when will quantum computers arrive? It's, how fast can we change our locks when the next crack is found? The companies that answer that question first won't need to panic when it happens.")
seg(11, "end", "PH:stˈeɪ sˈeɪf. aɪm ˈeɪ dˈiː. səbskɹˈaɪb fɔːɹ mˈɔːɹ.", show="Stay safe. I'm AD. Subscribe for more.")

SPOKEN = [("Open A I", "OpenAI"), ("N S A", "NSA"), ("Sisa", "CISA"), ("A I", "AI"), ("R S A", "RSA"), ("E C C", "ECC"), ("M L Kem seven sixty-eight", "ML-KEM-768"),
          ("M L Kem", "ML-KEM"), ("M L D S A", "ML-DSA"), ("i O S seventeen point four", "iOS 17.4"), ("M I T", "MIT"), ("E P F L", "EPFL"), ("V P Ns", "VPNs"),
          ("A P Is", "APIs"), ("I T", "IT"), ("N C S C", "NCSC"), ("Cert-In", "CERT-In"), ("X twenty-five five-nineteen", "X25519"), ("T L S one point three", "TLS 1.3"),
          ("two to the power of one thousand", "2^1000")]
def shown(s):
    if s["show"]: return s["show"]
    t = s["say"]
    for a_, b_ in SPOKEN: t = t.replace(a_, b_)
    return t

def tts(text):
    key = hashlib.md5(("v2" + text).encode()).hexdigest(); fp = os.path.join(CACHE, key + ".pkl")
    if os.path.exists(fp): return pickle.load(open(fp, "rb"))
    if text.startswith("PH:"): a = R.tts(text)
    else:
        R.tts("warm up"); s_, sr = R._kok.create(text, voice="am_michael", speed=1.1, lang="en-us")
        aa = np.abs(s_); idx = np.where(aa > 0.01)[0]; a = s_[max(0, idx[0] - 200): idx[-1] + 800].astype(np.float32)
    wt = k.word_times(a, len(shown_cache[text].split()))
    pickle.dump((a, wt), open(fp, "wb")); return a, wt

def chunks(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if len(cur) >= 9 or (w[-1] in ".?!" and len(cur) >= 3) or (w[-1] == "," and len(cur) >= 6): out.append(cur); cur = []
    if cur: out.append(cur)
    return out

_bg = None
def background(tt):
    global _bg
    if _bg is None:
        _bg = Image.new("RGBA", (W, H), BG + (255,)); dd = ImageDraw.Draw(_bg)
        for x in range(40, W, 60):
            for y in range(120, H - 120, 60): dd.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=DOT)
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.ellipse((-400, -500, 900, 700), fill=ACC + (28,)); glow = glow.filter(ImageFilter.GaussianBlur(160)); _bg.alpha_composite(glow)
        dd = ImageDraw.Draw(_bg); dd.text((W - 60, H - 150), "//", font=head(420), fill=(24, 28, 38), anchor="rs")
    c = _bg.copy(); d = ImageDraw.Draw(c)
    nodes = [(W * (0.1 + 0.8 * ((i * 0.37 + tt * 0.004 * (1 + i % 3)) % 1)), 150 + 760 * ((i * 0.61 + 0.05 * math.sin(tt * 0.3 + i)) % 1)) for i in range(14)]
    for i, p in enumerate(nodes):
        for q in nodes[i + 1:]:
            if math.dist(p, q) < 260: d.line((p, q), fill=(30, 40, 52), width=2)
        d.ellipse((p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4), fill=(40, 60, 70))
    return c

def header(c, ch, total_p):
    d = ImageDraw.Draw(c)
    d.rectangle((60, 34, 104, 78), fill=ACC); d.text((82, 56), "//", font=head(30), fill=DARK, anchor="mm")
    d.text((122, 56), BRAND, font=head(34), fill=TEXT, anchor="lm")
    d.text((W - 60, 46), f"{ch:02d} · {CH[ch].upper()}", font=mono(24), fill=MUTED, anchor="rm")
    d.text((W - 60, 78), "AI VOICE", font=mono(20), fill=ACC, anchor="rm")
    d.rectangle((0, H - 8, W, H), fill=SURF); d.rectangle((0, H - 8, int(W * total_p), H), fill=ACC)

def subtitle(c, words, wt, tt):
    if not words: return
    wi = max([i for i, s0 in enumerate(wt) if s0 <= tt] or [0])
    grp = next(g for g in chunks(words) if wi in g)
    d = ImageDraw.Draw(c); f = body(46, 700)
    line = " ".join(words[i] for i in grp)
    while d.textlength(line, font=f) > W - 260: f = body(f.size - 2, 700)
    x = (W - d.textlength(line, font=f)) / 2; y = 975
    d.rounded_rectangle((x - 30, y - 42, x + d.textlength(line, font=f) + 30, y + 42), 12, fill=(10, 12, 18, 200))
    for i in grp:
        w = words[i]; d.text((x, y), w, font=f, fill=ACC if i == wi else TEXT, anchor="lm"); x += d.textlength(w + " ", font=f)

shown_cache = {}
def plan():
    t = 0.3; tl = []; voice = []; prev = None
    for s in S:
        shown_cache[s["say"]] = shown(s)
        if s["ch"] != prev and s["ch"] > 0:
            tl.append(dict(kind="chapter", ch=s["ch"], start=t, dur=1.7)); t += 1.7
        prev = s["ch"]
        a, wt = tts(s["say"]); dur = len(a) / SR
        x = dict(kind="seg", s=s, ch=s["ch"], start=t, dur=dur + 0.35, words=shown(s).split(), wt=[t + q for q in wt],
                 args=dict(_imp=(s["imp"] or 0) * dur))
        tl.append(x); voice.append((t, a)); t += dur + 0.35
    return tl, voice, t + 0.8

def render(tl, voice, total, out, t0=0.0, t1=None, audio=True):
    t1 = total if t1 is None else t1
    if audio:
        n = int(total * SR); vt = np.zeros(n, np.float32)
        for st, a in voice: vt[int(st * SR):int(st * SR) + len(a)] += a
        mix = vt + music_bed(n, bpm=96) * 0.28
        for x in tl[1:]:
            s0 = max(0, int((x["start"] - 0.1) * SR)); w = whoosh() * (1.6 if x["kind"] == "chapter" else 0.7); mix[s0:s0 + len(w)] += w[: n - s0]
            if x["kind"] == "seg" and x["s"]["imp"]:
                s1 = int((x["start"] + x["args"]["_imp"]) * SR); bm = k.boom(); mix[s1:s1 + len(bm)] += bm[: n - s1]
        mix = mix / np.abs(mix).max() * 0.92; sf.write(out + ".wav", mix, SR)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out + ".video.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(t0 * FPS), int(t1 * FPS)):
        ff.stdin.write(frame(tl, total, fi / FPS).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

def frame(tl, total, tt):
    cur = 0
    for i, x in enumerate(tl):
        if tt >= x["start"] - 0.03: cur = i
    x = tl[cur]; lt = max(0, tt - x["start"])
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    if x["kind"] == "chapter": sc_chapter(d, lt, x["dur"], dict(n=x["ch"], title=CH[x["ch"]]))
    else: SC[x["s"]["scene"]](d, lt, x["dur"], x["args"])
    z = 1 + 0.03 * min(1, lt / max(1, x["dur"])); ox = oy = 0
    if x["kind"] == "seg" and x["s"]["imp"]:
        im = x["args"]["_imp"]
        if 0 <= lt - im < 0.3: amp = 14 * (1 - (lt - im) / 0.3); ox, oy = int(amp * math.sin(tt * 90)), int(amp * math.cos(tt * 70))
    lw, lh = int(W * z), int(H * z)
    layer = layer.resize((lw, lh), Image.BILINEAR).crop(((lw - W) // 2, (lh - H) // 2, (lw - W) // 2 + W, (lh - H) // 2 + H))
    c = background(tt); header(c, x["ch"], tt / total); c.alpha_composite(layer, (ox, oy))
    if cur > 0 and lt < 0.08: c.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(60 * (1 - lt / 0.08)))))
    if x["kind"] == "seg": subtitle(c, x["words"], x["wt"], tt)
    return c

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    tl, voice, total = plan()
    print("total", round(total, 1), "s, segments", len(tl), flush=True)
    if mode == "sheet":  # one frame at 70% of each item
        ims = [frame(tl, total, x["start"] + x["dur"] * 0.72).convert("RGB").resize((480, 270)) for x in tl]
        cols = 6; rows_ = (len(ims) + cols - 1) // cols
        for part in range(0, rows_, 4):
            sheet = Image.new("RGB", (480 * cols, 270 * 4), (0, 0, 0))
            for i, im in enumerate(ims[part * cols:(part + 4) * cols]): sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
            sheet.save(os.path.join(OUT, f"sheet{part // 4}.jpg"))
        chap = [];
        for x in tl:
            if x["kind"] == "chapter": chap.append(f"{int(x['start'] // 60)}:{int(x['start'] % 60):02d} {CH[x['ch']]}")
        print("\n".join(["0:00 " + CH[0]] + chap))
    elif mode == "part":  # part i of n, video only
        i, n = int(sys.argv[2]), int(sys.argv[3]); out = os.path.join(OUT, f"part{i}")
        render(tl, voice, total, out, t0=int(total * i / n * FPS) / FPS, t1=int(total * (i + 1) / n * FPS) / FPS, audio=False); print("done part", i, flush=True)
    elif mode == "join":
        n = int(sys.argv[2]); out = os.path.join(OUT, "pqc_youtube")
        render(tl, voice, total, out, t0=0, t1=0, audio=True)
        open(os.path.join(OUT, "parts.txt"), "w").write("".join(f"file 'part{i}.video.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "parts.txt"), "-i", out + ".wav", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".mp4"])
        print("done", out + ".mp4", flush=True)
    else:
        out = os.path.join(OUT, "pqc_youtube")
        render(tl, voice, total, out)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + ".video.mp4", "-i", out + ".wav", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".mp4"])
        print("done", out + ".mp4", flush=True)
