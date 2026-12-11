# Long video #2: "Is your smart TV spying on you? How to check any brand" (16:9, Kokoro am_liam).
# Reuses render_yt.py (background, header, subtitles, chapters, render/join) with its own story and scenes.
# Usage: python3 render_tv.py sheet | part i n | join n
import os, sys, math, subprocess, hashlib, pickle
import numpy as np
import render_yt as Y
import render as R
import render4 as k
from render import ease_out, ease_back, SR

W, H = Y.W, Y.H
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = Y.ACC, Y.TEXT, Y.DARK, Y.SURF, Y.LINE, Y.MUTED, Y.RED, Y.GREEN, Y.YEL
head, body, mono = Y.head, Y.body, Y.mono
pop, tag, stamp, padlock, shield = Y.pop, Y.tag, Y.stamp, Y.padlock, Y.shield
prog, ctext, fit, bigline, box, check, rows, timeline, numbered, person = Y.prog, Y.ctext, Y.fit, Y.bigline, Y.box, Y.check, Y.rows, Y.timeline, Y.numbered, Y.person
VOICE = os.environ.get("KOKORO_VOICE", "am_liam")
TVP = os.environ.get("TVPLAT", "yt")  # yt = @ad.cybersec, ig = @ad.cybernews
NAME = "smart_tv_youtube" if TVP == "yt" else "smart_tv_ig"
PFX = "tvpart" if TVP == "yt" else "tvigpart"
if TVP == "ig": Y.BRAND = "AD · CYBER NEWS"


# ---------------- primitives ----------------
def tv(d, cx, cy, s, on=True, glow=0.0):
    w, h = int(720 * s), int(420 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=DARK)
    scr = (40 + int(20 * glow), 70 + int(30 * glow), 95 + int(30 * glow)) if on else SURF
    d.rectangle((cx - w // 2 + 14, cy - h // 2 + 14, cx + w // 2 - 14, cy + h // 2 - 14), fill=scr)
    d.rectangle((cx - int(60 * s), cy + h // 2, cx + int(60 * s), cy + h // 2 + int(26 * s)), fill=LINE)
    d.rectangle((cx - int(140 * s), cy + h // 2 + int(26 * s), cx + int(140 * s), cy + h // 2 + int(38 * s)), fill=LINE)

def server(d, cx, cy, s, label=None, lit=1.0):
    k.server(d, cx, cy, int(s), lit)
    if label: ctext(d, cx, cy + int(s * 0.62), label, 36, TEXT)

def fp_packets(d, x0, x1, y, lt, speed=1.0, n=4, col=YEL):
    for i in range(n):
        p = (lt * speed * 0.5 + i / n) % 1; x = x0 + (x1 - x0) * p
        for j in range(5): d.rectangle((x + j * 13, y - 10 - (j % 3) * 10, x + j * 13 + 7, y + 10 + (j % 3) * 10), fill=col)

def toggle(d, x, y, on, label, size=44, w=1000):
    box(d, x, y - 55, x + w, y + 55, fill=SURF)
    ctext(d, x + 40, y, label, fit(d, label, size, w - 240), TEXT, anchor="lm")
    tx = x + w - 170
    d.rounded_rectangle((tx, y - 30, tx + 120, y + 30), 30, fill=GREEN if on else LINE)
    kx = tx + (90 if on else 30); d.ellipse((kx - 24, y - 24, kx + 24, y + 24), fill=TEXT)

def remote(d, cx, cy, s=1.0):
    w, h = int(110 * s), int(330 * s)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), int(40 * s), fill=SURF, outline=ACC, width=5)
    d.ellipse((cx - 22 * s, cy - h // 2 + 30 * s, cx + 22 * s, cy - h // 2 + 74 * s), fill=RED)
    for i in range(3):
        for j in range(2): d.ellipse((cx - 30 * s + j * 40 * s, cy - 20 * s + i * 50 * s, cx - 6 * s + j * 40 * s, cy + 4 * s + i * 50 * s), fill=LINE)

def breadcrumb(d, lt, dur, steps, y=330, at0=0.05):
    x = 200; f = head(40)
    for i, s in enumerate(steps):
        at = dur * (at0 + i * 0.1)
        if lt < at: break
        w = d.textlength(s, font=f) + 60
        if x + w > W - 160: x = 200; y += 110
        box(d, x, y - 42, x + int(w), y + 42, fill=SURF, shadow=ACC)
        ctext(d, x + w / 2, y, s, 40, TEXT); x += w + 30
        if i < len(steps) - 1: ctext(d, x - 8, y, ">", 44, ACC); x += 34
    return y


# ---------------- scenes ----------------
def sc_hook(d, lt, dur, a):
    bigline(d, 170, "DID YOU AGREE TO THIS?", YEL, 84)
    tv(d, 960, 520, max(0.2, pop(lt, 0)), glow=0.5 + 0.5 * math.sin(lt * 3))
    if lt > dur * 0.4:
        kk = pop(lt, dur * 0.4, 0.3); box(d, 760, 450, 760 + int(400 * kk), 590, fill=TEXT, shadow=GREEN)
        if kk > 0.7: ctext(d, 960, 520, "AGREE", 64, DARK)

def sc_intro(d, lt, dur, a):
    bigline(d, 200, "HOW TO CHECK ANY BRAND", TEXT, 88)
    for i, s in enumerate(["NO TOOLS", "NO TECH SKILLS", "JUST YOUR REMOTE"]):
        if lt > dur * (0.2 + i * 0.2): tag(d, [460, 960, 1460][i], 520, s, [SURF, SURF, ACC][i], [TEXT, TEXT, DARK][i], 50)
    if lt > dur * 0.6: remote(d, 960, 780, 0.8)

def sc_acr(d, lt, dur, a):
    kk = pop(lt, 0.05)
    ctext(d, 960, 380, "ACR", int(260 * kk), ACC)
    if lt > dur * 0.3: bigline(d, 620, "AUTOMATIC CONTENT RECOGNITION", TEXT, 72)
    if lt > dur * 0.6: ctext(d, 960, 760, "software inside the TV that works out what's playing", 40, MUTED, mono)

def sc_song(d, lt, dur, a):
    x0, y0, x1, y1 = 330, 280, 630, 820
    box(d, x0, y0, x1, y1, fill=DARK); d.rounded_rectangle((x0 + 20, y0 + 40, x1 - 20, y1 - 40), 20, fill=SURF)
    for r in (60, 100, 140):
        if lt > 0.3: d.arc((480 - r, 520 - r, 480 + r, 520 + r), 200, 340, fill=ACC, width=6)
    ctext(d, 480, 520, "♪", 120, YEL)
    if lt > dur * 0.4: tag(d, 480, 740, "SONG NAMED", GREEN, DARK, 38)
    if lt > dur * 0.5:
        ctext(d, 820, 540, "=", 120, MUTED)
        tv(d, 1360, 520, 0.8, glow=0.6)
        if lt > dur * 0.65: tag(d, 1360, 820, "SHOW NAMED", GREEN, DARK, 44)

def sc_fingerprint(d, lt, dur, a):
    tv(d, 380, 520, 0.6, glow=0.5)
    fp_packets(d, 620, 1240, 520, lt)
    server(d, 1460, 520, 260, "MATCHING LIBRARY")
    if lt > dur * 0.2: tag(d, 960, 230, "SAMPLE → FINGERPRINT → MATCH", SURF, ACC, 46)
    if lt > dur * 0.7: bigline(d, 850, "THEY KNOW WHAT WAS ON SCREEN", YEL, 64)

def sc_collected(d, lt, dur, a):
    tag(d, 960, 170, "SAMSUNG'S OWN EXAMPLE", SURF, ACC, 42)
    rows(d, lt, dur, [("What programmes you watched", 0.1), ("How long you watched", 0.25), ("Identifiers for your TV", 0.4), ("Your IP address", 0.55)], y0=330, gap=140)

def sc_samsung_says(d, lt, dur, a):
    box(d, 260, 260, 1660, 520, fill=TEXT, shadow=ACC)
    ctext(d, 960, 390, "Does not record or watch your screen", fit(d, "Does not record or watch your screen", 64, 1300), DARK)
    if lt > dur * 0.45:
        tag(d, 960, 700, "VIEWING HISTORY CAN STILL BE COLLECTED", YEL, DARK, 50)

def sc_partners(d, lt, dur, a):
    tv(d, 300, 520, 0.45, glow=0.5)
    server(d, 960, 520, 230, "TV MAKER", 1.0 if lt > dur * 0.2 else 0)
    if lt > dur * 0.15: Y.box(d, 520, 512, 520 + int(240 * prog(lt, dur * 0.15, 0.4)), 528, fill=ACC, shadow=ACC)
    if lt > dur * 0.45:
        server(d, 1580, 520, 230, "AD / MEASUREMENT PARTNER", 1.0)
        Y.box(d, 1110, 512, 1110 + int(320 * prog(lt, dur * 0.45, 0.4)), 528, fill=YEL, shadow=YEL)
    if lt > dur * 0.7: tag(d, 1580, 850, "MANY SONY TVs: SAMBA TV", SURF, YEL, 40)

def sc_nomic(d, lt, dur, a):
    cx = 560; d.rounded_rectangle((cx - 60, 340, cx + 60, 540), 60, fill=TEXT); d.arc((cx - 110, 420, cx + 110, 620), 0, 180, fill=TEXT, width=12); d.line((cx, 620, cx, 700), fill=TEXT, width=12)
    if lt > 0.4: d.line((cx - 150, 320, cx + 150, 720), fill=RED, width=18)
    ctext(d, cx, 790, "not the room", 46, TEXT)
    tv(d, 1360, 500, 0.6, glow=0.6)
    for r in (40, 80, 120): d.arc((1360 - r, 500 - r, 1360 + r, 500 + r), -40, 40, fill=ACC, width=6)
    ctext(d, 1360, 790, "what the TV plays", 46, ACC)
    bigline(d, 180, "NOT A MICROPHONE ON YOU", TEXT, 76)
    if lt > dur * 0.65: tag(d, 960, 870, "VOICE FEATURES: SEPARATE SWITCH", YEL, DARK, 42)

def sc_hdmi(d, lt, dur, a):
    box(d, 200, 520, 560, 700, fill=SURF); ctext(d, 380, 610, "LAPTOP / CONSOLE", 34, TEXT)
    d.line((560, 610, 820, 560), fill=TEXT, width=10); ctext(d, 690, 530, "HDMI", 34, MUTED, mono)
    tv(d, 1080, 520, 0.6, glow=0.6)
    if lt > dur * 0.35: fp_packets(d, 1330, 1650, 520, lt, col=RED)
    if lt > dur * 0.35: server(d, 1740, 520, 150)
    bigline(d, 180, "EVEN AS A MONITOR", YEL, 80)
    if lt > dur * 0.6: ctext(d, 960, 880, "Samsung and LG TVs, UK and US study (2024)", 38, MUTED, mono)

def sc_study(d, lt, dur, a):
    tag(d, 960, 170, "NORTHEASTERN UNIVERSITY STUDY", SURF, ACC, 42)
    for i in range(12):
        if lt < 0.1 + i * 0.08: continue
        x = 330 + (i % 6) * 252; y = 370 + (i // 6) * 210
        tv(d, x, y, 0.27, glow=0.4)
    if lt > dur * 0.35: ctext(d, 960, 230 + 590, "12 TVs · 10 MAKERS", 50, TEXT)
    if lt > dur * 0.55:
        ctext(d, 960, 900, "Opt-out fully respected on only", 44, TEXT)
        tag(d, 960, 980, "4 OF 8 TV SYSTEMS", YEL, DARK, 52)

def sc_samsung60(d, lt, dur, a):
    n = int(60 * prog(lt, 0.1, dur * 0.4))
    ctext(d, 960, 420, f"{n}%", 260, RED)
    ctext(d, 960, 620, "OF HDMI TESTS", 64, TEXT)
    if lt > dur * 0.4: ctext(d, 960, 740, "Samsung TVs still sent ACR-like traffic after opt-out", 42, MUTED, mono)

def sc_worth(d, lt, dur, a):
    toggle(d, 460, 420, lt < dur * 0.3, "Content recognition", w=1000)
    if lt > dur * 0.35: tag(d, 960, 640, "CUTS A LOT OF TRACKING", GREEN, DARK, 56)
    if lt > dur * 0.6: tag(d, 960, 780, "MAY NOT STOP ALL OF IT", YEL, DARK, 48)

def sc_hisense_who(d, lt, dur, a):
    tv(d, 620, 520, 0.8, glow=0.5)
    ctext(d, 620, 530, "VIDAA", 80, TEXT)
    for i, s in enumerate(["RESEARCHER: GABRIEL WERNECK", "HISENSE TV, SOLD IN THE UK", "ONE MODEL TESTED"]):
        if lt > dur * (0.2 + i * 0.2): tag(d, 1380, 360 + i * 150, s, SURF, ACC if i < 2 else YEL, 38)

def sc_adsoff(d, lt, dur, a):
    toggle(d, 460, 380, False, "Personalised ads", w=1000)
    if lt > dur * 0.35: check(d, 1540, 380, 2.0)
    if lt > dur * 0.5: bigline(d, 640, "TRACKING OFF... RIGHT?", YEL, 80)

def sc_nexxen(d, lt, dur, a):
    tv(d, 420, 520, 0.55, glow=0.6); server(d, 1500, 520, 240, "NEXXEN (AD COMPANY)")
    fp_packets(d, 660, 1300, 520, lt, speed=0.74)
    tag(d, 960, 200, "AUDIO FINGERPRINTS", SURF, ACC, 46)
    if lt > dur * 0.4: ctext(d, 960, 820, "about every 2.7 seconds", 72, YEL)
    if lt > dur * 0.65: ctext(d, 960, 910, "of the TV's sound, not the room", 40, MUTED, mono)

def sc_evs(d, lt, dur, a):
    toggle(d, 460, 380, False, "Personalised ads", w=1000)
    toggle(d, 460, 540, lt < dur * 0.4, "Enhanced Viewing Service", w=1000)
    if lt > dur * 0.45: tag(d, 960, 760, "THIS ONE STOPPED IT", GREEN, DARK, 56)

def sc_limits(d, lt, dur, a):
    tag(d, 960, 180, "THE LIMITS", SURF, ACC, 46)
    rows(d, lt, dur, [("One researcher, one TV model", 0.1), ("Other models and countries may differ", 0.3), ("No public reply from Hisense (early Dec)", 0.5)], y0=340, gap=150)

def sc_lesson(d, lt, dur, a):
    bigline(d, 430, "THE OBVIOUS SWITCH", TEXT, 96)
    if lt > dur * 0.35: bigline(d, 600, "MAY NOT BE THE ONE THAT MATTERS", YEL, 80)

def sc_cricket(d, lt, dur, a):
    tv(d, 960, 480, 0.7, glow=0.5)
    ctext(d, 960, 480, "CRICKET", 70, TEXT)
    bigline(d, 160, "WHO CARES?", TEXT, 90)
    if lt > dur * 0.5: tag(d, 960, 860, "ONE MATCH ISN'T MUCH", SURF, ACC, 48)

def sc_months(d, lt, dur, a):
    bigline(d, 160, "MONTHS OF VIEWING CAN SHOW", YEL, 72)
    for i, s in enumerate(["WHEN YOU'RE HOME", "WHEN YOU SLEEP", "YOUR LANGUAGE", "WHAT YOUR KIDS WATCH", "WHAT YOU'RE CURIOUS ABOUT"]):
        if lt > dur * (0.1 + i * 0.12): tag(d, [560, 1360, 560, 1360, 960][i], 360 + (i // 2) * 170, s, SURF, TEXT, 46)
    if lt > dur * 0.8: ctext(d, 960, 950, "useful to advertisers", 44, MUTED, mono)

def sc_vizio(d, lt, dur, a):
    tag(d, 960, 170, "2017 · US FTC · VIZIO", SURF, ACC, 44)
    n = 11 * prog(lt, 0.1, dur * 0.35)
    ctext(d, 560, 470, f"{n:.0f}M", 220, YEL); ctext(d, 560, 640, "TVs, second by second", 44, TEXT)
    if lt > dur * 0.5: ctext(d, 1380, 470, "$2.2M", 220, RED); ctext(d, 1380, 640, "paid to settle", 44, TEXT)

def sc_texas(d, lt, dur, a):
    tag(d, 960, 170, "DEC 2025 · TEXAS SUES 5 TV MAKERS", SURF, ACC, 44)
    names = ["SONY", "SAMSUNG", "LG", "HISENSE", "TCL"]
    for i, n in enumerate(names):
        if lt > dur * (0.1 + i * 0.08): tag(d, 260 + i * 350, 420, n, TEXT, DARK, 56)
    if lt > dur * 0.6: tag(d, 960, 680, "ALLEGATIONS, NOT A COURT FINDING", YEL, DARK, 48)

def sc_texas2(d, lt, dur, a):
    for i, (n, st, col) in enumerate([("SAMSUNG", "AGREEMENT", GREEN), ("LG", "AGREEMENT", GREEN), ("SONY", "PENDING", YEL), ("HISENSE", "PENDING", YEL), ("TCL", "PENDING", YEL)]):
        if lt < dur * (0.05 + i * 0.1): continue
        y = 190 + i * 130; box(d, 420, y - 50, 1500, y + 50, fill=SURF)
        ctext(d, 470, y, n, 52, TEXT, anchor="lm"); tag(d, 1300, y, st, col, DARK, 40)
    if lt > dur * 0.7: ctext(d, 960, 870, "Agreements cover people in Texas. Check your own TV.", 40, MUTED, mono)

def sc_menunote(d, lt, dur, a):
    bigline(d, 300, "MENU NAMES CHANGE", TEXT, 92)
    ctext(d, 960, 440, "by model, year and software update", 46, MUTED, mono)
    if lt > dur * 0.4:
        box(d, 560, 580, 1360, 700, fill=SURF); Y.magnifier(d, 650, 640, 34); ctext(d, 730, 640, "search Settings for the name", 40, TEXT, anchor="lm")

def menu_scene(brand, steps, switches):
    def f(d, lt, dur, a):
        tag(d, 960, 170, brand, ACC, DARK, 56)
        y = breadcrumb(d, lt, dur, steps, y=330)
        for i, (lab, on_after) in enumerate(switches):
            at = dur * (0.15 + 0.1 * len(steps) + i * 0.12)
            if lt < at: continue
            yy = y + 160 + i * 140
            want_on = on_after
            toggle(d, 460, yy, want_on if lt > at + 0.5 else not want_on, lab, w=1000)
    return f

def sc_xiaomi(d, lt, dur, a):
    tag(d, 960, 170, "XIAOMI · ONEPLUS", ACC, DARK, 56)
    box(d, 360, 340, 1560, 620, fill=TEXT, shadow=YEL)
    ctext(d, 960, 430, "No official page found showing", 52, DARK); ctext(d, 960, 520, "a content recognition switch", 52, DARK)
    if lt > dur * 0.5: tag(d, 960, 780, "READ EVERY ITEM IN YOUR PRIVACY MENU", YEL, DARK, 44)

def sc_firestick(d, lt, dur, a):
    tv(d, 1060, 500, 0.75, glow=0.5)
    box(d, 560, 640, 760, 700, fill=ACC, shadow=DARK); ctext(d, 660, 670, "STICK", 32, DARK)
    d.line((760, 670, 820, 620), fill=TEXT, width=8)
    bigline(d, 170, "TWO THINGS TO CHECK", YEL, 84)
    if lt > dur * 0.4: tag(d, 660, 820, "THE STICK", SURF, TEXT, 44)
    if lt > dur * 0.55: tag(d, 1060, 820, "THE TV", SURF, TEXT, 44)

def sc_habit1(d, lt, dur, a):
    numbered(d, lt, 1, "SLOW DOWN ON SETUP SCREENS")
    for i, s in enumerate(["Viewing information", "Interest-based ads", "Voice recognition"]):
        if lt > dur * (0.2 + i * 0.12): toggle(d, 460, 380 + i * 150, False if lt > dur * (0.45 + i * 0.12) else True, s, w=1000)

def sc_habit2(d, lt, dur, a):
    numbered(d, lt, 2, "RESET THE ADVERTISING ID")
    box(d, 560, 420, 1360, 560, fill=SURF)
    idt = "AD-ID: 7f3c-91ab-44e2" if lt < dur * 0.5 else "AD-ID: deleted"
    ctext(d, 960, 490, idt, 52, TEXT if lt < dur * 0.5 else GREEN, mono)

def sc_habit3(d, lt, dur, a):
    numbered(d, lt, 3, "RECHECK AFTER UPDATES")
    box(d, 660, 360, 1260, 640, fill=SURF)
    ctext(d, 960, 450, "SOFTWARE UPDATE", 52, TEXT)
    d.rectangle((720, 540, 720 + int(480 * prog(lt, 0.2, dur * 0.5)), 570), fill=ACC)
    if lt > dur * 0.65: tag(d, 960, 780, "OR A FACTORY RESET", YEL, DARK, 46)

def sc_offline(d, lt, dur, a):
    tag(d, 960, 170, "OPTIONAL", SURF, ACC, 46)
    tv(d, 960, 520, 0.7, on=lt < dur * 0.4)
    for r in (50, 90, 130): d.arc((960 - r, 270 - r + 140, 960 + r, 270 + r + 140), 220, 320, fill=MUTED, width=8)
    if lt > dur * 0.4: d.line((840, 290, 1080, 470), fill=RED, width=14)
    if lt > dur * 0.5: ctext(d, 960, 860, "smart features stop · check the stick or console too", 40, MUTED, mono)

def sc_apps(d, lt, dur, a):
    bigline(d, 300, "YOUR STREAMING APPS", TEXT, 88)
    if lt > dur * 0.35: bigline(d, 470, "STILL KNOW WHAT YOU WATCH IN THEM", YEL, 64)
    if lt > dur * 0.6: ctext(d, 960, 640, "they have their own privacy settings", 44, MUTED, mono)

CHECK = [("Find the privacy menu", "1"), ("Turn off content recognition", "2"), ("Turn off interest-based ads", "3"),
         ("Delete or reset the advertising ID", "4"), ("Turn off unused voice features", "5"), ("Check again after the next big update", "6")]
def sc_checklist(d, lt, dur, a):
    tag(d, 960, 130, "THE 60 SECOND CHECKLIST", YEL, DARK, 48)
    for i, (s, n) in enumerate(CHECK):
        if lt < dur * (0.05 + i * 0.13): continue
        y = 260 + i * 110; box(d, 360, y - 42, 1560, y + 42, fill=SURF)
        d.ellipse((380, y - 30, 440, y + 30), fill=ACC); ctext(d, 410, y, n, 40, DARK)
        ctext(d, 470, y, s, 42, TEXT, anchor="lm")

def sc_names(d, lt, dur, a):
    tag(d, 960, 150, "STEP 2: WHAT IT'S CALLED", SURF, ACC, 46)
    for i, (b_, n) in enumerate([("SAMSUNG", "Viewing Information Services"), ("LG", "Live Plus"), ("SONY", "Samba Interactive TV"),
                                 ("HISENSE VIDAA", "Enhanced Viewing Service"), ("FIRE TV SMART TVs", "Automatic Content Recognition")]):
        if lt < dur * (0.05 + i * 0.15): continue
        y = 300 + i * 125; box(d, 300, y - 45, 1620, y + 45, fill=SURF)
        ctext(d, 340, y, b_, 40, YEL, anchor="lm"); ctext(d, 1580, y, n, 42, TEXT, anchor="rm")

def sc_parents(d, lt, dur, a):
    x = 960; d.polygon([(x - 300, 480), (x, 280), (x + 300, 480)], fill=SURF, outline=ACC)
    d.rectangle((x - 250, 480, x + 250, 740), fill=SURF, outline=ACC, width=5)
    tv(d, x, 600, 0.3, glow=0.5)
    bigline(d, 160, "YOUR PARENTS' TV", TEXT, 84)
    if lt > dur * 0.5: tag(d, 960, 850, "PRESSED AGREE TO EVERYTHING", YEL, DARK, 46)

def sc_remote(d, lt, dur, a):
    remote(d, 960, 520, 1.4 * max(0.3, pop(lt, 0)))
    bigline(d, 170, "BORROW THE REMOTE", YEL, 88)
    if lt > dur * 0.4: tag(d, 960, 880, "FIVE MINUTES", SURF, TEXT, 56)

def sc_comment(d, lt, dur, a):
    box(d, 360, 380, 1560, 640, fill=SURF)
    ctext(d, 420, 460, "Which brand do you have?", 56, TEXT, anchor="lm")
    ctext(d, 420, 560, "What did you find switched on?", 56, ACC, anchor="lm")
    bigline(d, 200, "TELL US IN THE COMMENTS", YEL, 76)

def sc_end(d, lt, dur, a):
    if TVP == "yt": return Y.sc_end(d, lt, dur, a)
    kk = pop(lt, 0); f = head(int(110 * kk)); s = "@ad.cybernews"; w = d.textlength(s, font=f)
    d.rounded_rectangle((960 - w / 2 - 60, 330, 960 + w / 2 + 60, 510), 90, fill=ACC); d.text((960, 420), s, font=f, fill=Y.b.ON_ACC, anchor="mm")
    if lt > 0.8:
        kk2 = pop(lt, 0.8); d.rounded_rectangle((960 - 220 * kk2, 600, 960 + 220 * kk2, 700), 50, fill=RED)
        if kk2 > 0.7: ctext(d, 960, 650, "FOLLOW", 52, TEXT)

SC = {k_[3:]: v for k_, v in globals().items() if k_.startswith("sc_")}
SC.update({
    "m_samsung": menu_scene("SAMSUNG", ["Settings", "Terms and Privacy", "Privacy Choices"], [("Viewing Information Services", False), ("Interest Based Advertising", False)]),
    "m_samsung_voice": menu_scene("SAMSUNG", ["Settings", "Terms and Privacy", "Privacy Choices"], [("Voice Recognition Services", False)]),
    "m_lg": menu_scene("LG", ["Settings", "All Settings", "General", "System", "Additional Settings"], [("Live Plus", False), ("Limit Ad Tracking", True)]),
    "m_sony": menu_scene("SONY", ["Settings", "System Preferences / Privacy", "Samba Interactive TV"], [("Samba Interactive TV", False)]),
    "m_google": menu_scene("GOOGLE TV / ANDROID TV", ["Settings", "Privacy", "Ads"], [("Advertising ID: Delete", True)]),
    "m_tcl": menu_scene("TCL · OTHER ANDROID TVs", ["Settings", "Privacy", "search: Viewing Information"], [("Samba / Viewing Information", False), ("Limit Ad Tracking (TCL)", True)]),
    "m_hisense": menu_scene("HISENSE · VIDAA", ["Settings", "Support", "Disclaimer and Privacy"], [("Agree to Enhanced Viewing Service", False), ("Automatic Content Recognition", False)]),
    "m_fire": menu_scene("AMAZON FIRE TV", ["Settings", "Preferences", "Privacy Settings"], [("Automatic Content Recognition", False), ("Interest-based Ads", False), ("Device and App Usage Data", False)]),
})
Y.SC = SC
Y.sc_chapter = Y.sc_chapter


# ---------------- story ----------------
CH = ["Did you agree to this?", "What ACR is", "The Hisense case", "Why it matters", "Samsung", "LG", "Sony",
      "Google TV: Xiaomi, TCL, OnePlus", "Hisense VIDAA", "Amazon Fire TV", "Habits for any TV", "The 60 second checklist", "One last thought"]
S = []
def seg(ch, scene, say, show=None, imp=None): S.append(dict(ch=ch, scene=scene, say=say, show=show, imp=imp))

seg(0, "hook", "Did you ever agree to let your TV report what you watch? Many of us did. We just pressed Agree to get past the setup screen.", imp=0.15)
seg(0, "intro", "In this video, you'll see what your TV may be collecting, and how to check it, brand by brand. No tools. No technical skill. Just your remote.")
seg(1, "acr", "The feature is called A.C.R. That stands for automatic content recognition. In plain words, it's software inside the TV that tries to work out what's playing.", "The feature is called ACR. That stands for automatic content recognition. In plain words, it's software inside the TV that tries to work out what's playing.")
seg(1, "song", "Think of a song recognition app. You hold up your phone, it listens for a few seconds, and it names the song. A.C.R. does something similar, all by itself, for your TV.", "Think of a song recognition app. You hold up your phone, it listens for a few seconds, and it names the song. ACR does something similar, all by itself, for your TV.")
seg(1, "fingerprint", "It takes small samples of the picture or the sound, and turns each one into a fingerprint. A short code that stands for that moment. The code is sent to a server and matched against a huge library. When it matches, the company knows what was on your screen.")
seg(1, "collected", "So what can be collected? Samsung's own support page gives a clear example. If you switched this feature on, the information may include what programmes you watched, how long you watched them, identifiers for your TV, and your I.P. address. That's the number that shows where your internet connection is.", "So what can be collected? Samsung's own support page gives a clear example. If you switched this feature on, the information may include what programmes you watched, how long you watched them, identifiers for your TV, and your IP address. That's the number that shows where your internet connection is.")
seg(1, "samsung_says", "Samsung also says it does not record or watch the content on your screen. That can be true, and your viewing history can still be collected.")
seg(1, "partners", "Who receives it? Usually the TV maker, and sometimes a partner company that works in advertising or viewer measurement. On many Sony TVs, that partner is a company called Samba TV.")
seg(1, "nomic", "Now, an important difference. A.C.R. is not a microphone listening to your family talk. It works on what the TV itself is playing. Voice features are a separate thing, with their own switch. Check both.", "Now, an important difference. ACR is not a microphone listening to your family talk. It works on what the TV itself is playing. Voice features are a separate thing, with their own switch. Check both.")
seg(1, "hdmi", "Here's the part that surprises people. Researchers studied Samsung and L.G. TVs in the U K and the U S. They found A.C.R. traffic even when the TV was only a screen for a laptop or a games console, connected by an H.D.M.I. cable. So I only use it as a monitor does not automatically protect you.", "Here's the part that surprises people. Researchers studied Samsung and LG TVs in the UK and the US. They found ACR traffic even when the TV was only a screen for a laptop or a games console, connected by an HDMI cable. So \"I only use it as a monitor\" does not automatically protect you.", imp=0.55)
seg(1, "study", "That study also found that opting out stopped the A.C.R. traffic on those TVs. But a newer Northeastern University study tested twelve TVs from ten makers. Only four of eight TV operating systems fully respected the opt-out.", "That study also found that opting out stopped the ACR traffic on those TVs. But a newer Northeastern University study tested 12 TVs from 10 makers. Only 4 of 8 TV operating systems fully respected the opt-out.")
seg(1, "samsung60", "Samsung TVs still sent A.C.R.-like traffic, including in sixty percent of H.D.M.I. tests.", "Samsung TVs still sent ACR-like traffic, including in 60% of HDMI tests.")
seg(1, "worth", "So turning it off is still worth doing. On many TVs it cuts tracking a lot, but on some it may not stop all of it.")
seg(2, "hisense_who", "Here's a recent example. A researcher named Gabriel Werneck tested a Hisense TV sold in the U K, running Hisense's Vee-da system.", "Here's a recent example. A researcher named Gabriel Werneck tested a Hisense TV sold in the UK, running Hisense's VIDAA system.")
seg(2, "adsoff", "He had turned off personalised ads. Most of us would think, done, tracking is off.")
seg(2, "nexxen", "But the TV kept sending audio fingerprints to an advertising company called Nexxen, about every two point seven seconds. Fingerprints of the sound the TV was playing, not recordings of people in the room.", "But the TV kept sending audio fingerprints to an advertising company called Nexxen, about every 2.7 seconds. Fingerprints of the sound the TV was playing, not recordings of people in the room.", imp=0.45)
seg(2, "evs", "What stopped it was a different setting, called Enhanced Viewing Service.")
seg(2, "limits", "Now the limits, because they matter. This was one researcher, testing one TV model. Other models and other countries may behave differently. And as of early December, Hisense had not replied publicly.")
seg(2, "lesson", "So this doesn't mean every Hisense TV does this. The lesson is simpler. The switch with the obvious name may not be the switch that matters.")
seg(3, "cricket", "You might ask, who cares if a company knows I watch cricket? One match is not much.")
seg(3, "months", "Months of viewing is different. It can show when you're home, when you sleep, what language you watch, what your children watch, and what you're curious about. That's useful to advertisers.")
seg(3, "vizio", "In twenty seventeen, the U S Federal Trade Commission said the TV maker Vizio had collected second by second viewing data from eleven million TVs without proper consent, and sold it. Vizio paid two point two million dollars to settle.", "In 2017, the US Federal Trade Commission said the TV maker Vizio had collected second by second viewing data from 11 million TVs without proper consent, and sold it. Vizio paid $2.2 million to settle.")
seg(3, "texas", "In December twenty twenty-five, the state of Texas sued five TV makers. Sony, Samsung, L.G., Hisense and T.C.L. Texas alleged they collected viewing data without people properly understanding it. Those are allegations, not a court's finding.", "In December 2025, the state of Texas sued five TV makers. Sony, Samsung, LG, Hisense and TCL. Texas alleged they collected viewing data without people properly understanding it. Those are allegations, not a court's finding.")
seg(3, "texas2", "Samsung and L.G. have since reached agreements with Texas, promising clearer consent. Those agreements are about people in Texas, so don't assume your TV changed. The cases against Sony, Hisense and T.C.L. were still pending in early December.", "Samsung and LG have since reached agreements with Texas, promising clearer consent. Those agreements are about people in Texas, so don't assume your TV changed. The cases against Sony, Hisense and TCL were still pending in early December.")
seg(3, "menunote", "Now, brand by brand. Menu names change between models, years and software updates. If your menu looks different, search inside Settings for the feature name you hear.")
seg(4, "m_samsung", "On Samsung, open Settings, and look for Terms and Privacy. On some models it's under Support, on newer ones under General and Privacy. Open Privacy Choices. Turn off Viewing Information Services. That's Samsung's name for the A.C.R. switch. Then turn off Interest Based Advertising.", "On Samsung, open Settings, and look for Terms and Privacy. On some models it's under Support, on newer ones under General and Privacy. Open Privacy Choices. Turn off Viewing Information Services. That's Samsung's name for the ACR switch. Then turn off Interest Based Advertising.")
seg(4, "m_samsung_voice", "If you never talk to your TV, turn off Voice Recognition Services too.")
seg(5, "m_lg", "On L.G., open Settings, then All Settings. Go to General, then System, then Additional Settings. Find Live Plus and turn it off. In the same area, find the advertising options and turn on Limit Ad Tracking. Notice that this one you switch on, not off.", "On LG, open Settings, then All Settings. Go to General, then System, then Additional Settings. Find Live Plus and turn it off. In the same area, find the advertising options and turn on Limit Ad Tracking. Notice that this one you switch on, not off.")
seg(6, "m_sony", "Many Sony TVs have a feature called Samba Interactive TV. Search your settings for that name. You may find it under System Preferences, Privacy, or Initial Setup. Disable it. Some newer Sony models don't include it at all. If you can't find it, use the Google TV steps, because Sony TVs run Google's TV software.")
seg(7, "m_google", "If your TV runs Google TV, open Settings, then Privacy, then Ads, and choose Delete advertising I.D. That's a number apps use to recognise your TV for ads. Deleting it limits that. It does not remove ads. On older Android TV menus, look under Device Preferences.", "If your TV runs Google TV, open Settings, then Privacy, then Ads, and choose Delete advertising ID. That's a number apps use to recognise your TV for ads. Deleting it limits that. It does not remove ads. On older Android TV menus, look under Device Preferences.")
seg(7, "m_tcl", "Next, search your settings for Samba Interactive TV, Viewing Information, or anything similar, and turn it off. On T.C.L. TVs, also look for Limit Ad Tracking, and switch it on.", "Next, search your settings for Samba Interactive TV, Viewing Information, or anything similar, and turn it off. On TCL TVs, also look for Limit Ad Tracking, and switch it on.")
seg(7, "xiaomi", "To be clear, we could not find an official page from Xiaomi or OnePlus showing a content recognition switch. That doesn't prove there is none, and it doesn't prove there is one. So read each item in your privacy menu.")
seg(8, "m_hisense", "On Hisense with Vee-da, open Settings, then Support, then the disclaimer and privacy section. Untick Enhanced Viewing Service and save. Then look for Automatic Content Recognition and make sure it's off. Turn off personalised ads as well, but remember, that switch alone was not enough. If your Hisense runs Google TV, use the Google TV steps too.", "On Hisense with VIDAA, open Settings, then Support, then the disclaimer and privacy section. Untick Enhanced Viewing Service and save. Then look for Automatic Content Recognition and make sure it's off. Turn off personalised ads as well, but remember, that switch alone was not enough. If your Hisense runs Google TV, use the Google TV steps too.")
seg(9, "m_fire", "On Amazon Fire TV, open Settings, then Preferences, then Privacy Settings. On a Fire TV smart TV, you should see Automatic Content Recognition. Turn it off. On the same screen, turn off Interest-based Ads, Device Usage Data, and Collect App Usage Data.")
seg(9, "firestick", "If you use a Fire TV Stick plugged into another brand of TV, you have two things to check. The stick, and the TV it's plugged into. Turning off one does not change the other.")
seg(10, "habit1", "Three habits for any TV. First, slow down on setup screens. When a TV asks you to agree to many things, read each box. You can often say no to viewing data and still use your apps.")
seg(10, "habit2", "Second, reset or delete the advertising I.D. wherever your TV offers it.", "Second, reset or delete the advertising ID wherever your TV offers it.")
seg(10, "habit3", "Third, check again after a big software update, or after a factory reset. Setup screens and options can change.")
seg(10, "offline", "One optional step. If you only use a streaming stick or a console, you can keep the TV itself off your Wi-Fi. Its smart features will stop working. Check the stick or console settings too.")
seg(10, "apps", "And remember, your streaming apps have their own privacy settings, and they still know what you watch inside them.")
seg(11, "checklist", "Here's the whole video in one minute. Pause it and do it now. One, find the privacy menu. Two, turn off content recognition. Three, turn off interest based ads, or turn on Limit Ad Tracking. Four, delete or reset the advertising I.D. Five, turn off voice features you don't use. Six, check again after the next big update.", "Here's the whole video in one minute. Pause it and do it now. One, find the privacy menu. Two, turn off content recognition. Three, turn off interest based ads, or turn on Limit Ad Tracking. Four, delete or reset the advertising ID. Five, turn off voice features you don't use. Six, check again after the next big update.")
seg(11, "names", "For step two, here's what it's called. Samsung, Viewing Information Services. L.G., Live Plus. Many Sony TVs, Samba Interactive TV. Hisense Vee-da, Enhanced Viewing Service. Fire TV smart TVs, Automatic Content Recognition.", "For step two, here's what it's called. Samsung, Viewing Information Services. LG, Live Plus. Many Sony TVs, Samba Interactive TV. Hisense VIDAA, Enhanced Viewing Service. Fire TV smart TVs, Automatic Content Recognition.")
seg(12, "parents", "One last thought. You watched this video, so you'll probably fix your TV. But think about the TV in your parents' house. Someone set it up in a hurry and pressed Agree to everything.")
seg(12, "remote", "They're not going to search for this menu. You are. The next time you visit, borrow the remote for five minutes.", imp=0.6)
seg(12, "comment", "Tell us in the comments which brand you have, and what you found switched on.")
if TVP == "yt": seg(12, "end", "This is ad dot cybersec. Subscribe for more.", "This is ad.cybersec. Subscribe for more.")
else: seg(12, "end", "This is A.D. Cyber News. Follow for more.", "This is AD Cyber News. Follow for more.")

Y.CH, Y.S, Y.SPOKEN = CH, S, []

def tts(text):
    key = hashlib.md5(("tv1" + VOICE + text).encode()).hexdigest(); fp = os.path.join(Y.CACHE, key + ".pkl")
    if os.path.exists(fp): return pickle.load(open(fp, "rb"))
    R.tts("warm up"); s_, sr = R._kok.create(text, voice=VOICE, speed=1.05, lang="en-us")
    aa = np.abs(s_); idx = np.where(aa > 0.01)[0]; a = s_[max(0, idx[0] - 200): idx[-1] + 800].astype(np.float32)
    wt = k.word_times(a, len(Y.shown_cache[text].split()))
    pickle.dump((a, wt), open(fp, "wb")); return a, wt
Y.tts = tts

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    tl, voice, total = Y.plan()
    print("total", round(total, 1), "s, segments", len(tl), flush=True)
    OUT = Y.OUT
    if mode == "sheet":
        from PIL import Image
        ims = [Y.frame(tl, total, x["start"] + x["dur"] * 0.75).convert("RGB").resize((480, 270)) for x in tl]
        cols = 6; rows_ = (len(ims) + cols - 1) // cols
        for part in range(0, rows_, 4):
            sheet = Image.new("RGB", (480 * cols, 270 * 4), (0, 0, 0))
            for i, im in enumerate(ims[part * cols:(part + 4) * cols]): sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
            sheet.save(os.path.join(OUT, f"tv_sheet{part // 4}.jpg"))
        print("\n".join(["0:00 " + CH[0]] + [f"{int(x['start'] // 60)}:{int(x['start'] % 60):02d} {CH[x['ch']]}" for x in tl if x["kind"] == "chapter"]))
    elif mode == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); out = os.path.join(OUT, f"{PFX}{i}")
        Y.render(tl, voice, total, out, t0=int(total * i / n * Y.FPS) / Y.FPS, t1=int(total * (i + 1) / n * Y.FPS) / Y.FPS, audio=False); print("done part", i, flush=True)
    elif mode == "join":
        n = int(sys.argv[2]); out = os.path.join(OUT, NAME)
        Y.render(tl, voice, total, out, t0=0, t1=0, audio=True)
        open(os.path.join(OUT, PFX + "s.txt"), "w").write("".join(f"file '{PFX}{i}.video.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, PFX + "s.txt"), "-i", out + ".wav", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".mp4"])
        print("done", out + ".mp4", flush=True)
