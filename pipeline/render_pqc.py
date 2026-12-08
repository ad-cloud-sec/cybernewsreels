# Post-quantum migration story (Dec 2-3 2026) in the kinetic style.
import math, sys
import numpy as np
from PIL import Image, ImageDraw
import render4 as k
from render import tts, ease_out, ease_back, SR

W, H = k.W, k.H
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label

def pop(lt, at=0.0, d=0.4):
    return max(0.05, ease_back(min(1, max(0, lt - at) / d)))

def padlock(d, cx, cy, s, col=ACC, crack=0.0, shine=0.0):
    w, h = s, int(s * 0.78)
    sh = int(s * 0.32)
    d.arc((cx - sh, cy - h // 2 - sh * 1.55, cx + sh, cy - h // 2 + sh * 0.45), 180, 360, fill=LINE, width=max(6, s // 12))
    d.line((cx - sh, cy - h // 2 - sh * 0.55, cx - sh, cy - h // 2), fill=LINE, width=max(6, s // 12))
    d.line((cx + sh, cy - h // 2 - sh * 0.55, cx + sh, cy - h // 2), fill=LINE, width=max(6, s // 12))
    d.rounded_rectangle((cx - w // 2 + 14, cy - h // 2 + 14, cx + w // 2 + 14, cy + h // 2 + 14), s // 10, fill=DARK)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), s // 10, fill=col, outline=TEXT, width=max(4, s // 40))
    d.ellipse((cx - s * 0.08, cy - s * 0.12, cx + s * 0.08, cy + s * 0.04), fill=DARK)
    d.rectangle((cx - s * 0.03, cy, cx + s * 0.03, cy + s * 0.18), fill=DARK)
    if crack > 0:
        rng = np.random.default_rng(7); px, py = cx - w * 0.3, cy - h * 0.45
        for i in range(int(6 * crack)):
            nx, ny = px + rng.integers(20, 70), py + rng.integers(20, 60)
            d.line((px, py, nx, ny), fill=DARK, width=max(4, s // 50)); px, py = nx, ny

def shield(d, cx, cy, s, col=GREEN):
    pts = [(cx, cy - s * 0.55), (cx + s * 0.45, cy - s * 0.38), (cx + s * 0.4, cy + s * 0.1), (cx, cy + s * 0.55), (cx - s * 0.4, cy + s * 0.1), (cx - s * 0.45, cy - s * 0.38)]
    d.polygon([(x + 14, y + 14) for x, y in pts], fill=DARK)
    d.polygon(pts, fill=col, outline=TEXT)
    d.line([(cx - s * 0.17, cy), (cx - s * 0.04, cy + s * 0.14), (cx + s * 0.2, cy - s * 0.14)], fill=DARK, width=max(8, s // 16), joint="curve")

def tag(d, cx, cy, text, bg, fg=DARK, size=44):
    f = head(size); w = d.textlength(text, font=f)
    d.rectangle((cx - w / 2 - 26 + 8, cy - size * 0.75 + 8, cx + w / 2 + 26 + 8, cy + size * 0.75 + 8), fill=DARK)
    d.rectangle((cx - w / 2 - 26, cy - size * 0.75, cx + w / 2 + 26, cy + size * 0.75), fill=bg, outline=LINE, width=4)
    d.text((cx, cy), text, font=f, fill=fg, anchor="mm")

def stamp(d, cx, cy, text, col, kk, rot=-8, size=96):
    f = head(size); w = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(text, font=f); cw = int(max(980, w + 120))
    hh = int(max(120, size * 2.7)); bw = max(6, min(12, size // 8))
    tmp = Image.new("RGBA", (cw, hh), (0, 0, 0, 0)); sd = ImageDraw.Draw(tmp); x0 = cw / 2 - w / 2 - 30
    sd.rectangle((x0, hh / 2 - size * 0.95, cw / 2 + w / 2 + 30, hh / 2 + size * 0.95), outline=col, width=bw); sd.text((cw / 2, hh / 2), text, font=f, fill=col, anchor="mm")
    tmp = tmp.rotate(rot, expand=True, resample=Image.BICUBIC); s2 = max(0.05, 1.6 - 0.6 * kk)
    tmp = tmp.resize((int(tmp.width * s2), int(tmp.height * s2)))
    d._image.alpha_composite(tmp, (int(cx - tmp.width / 2), int(cy - tmp.height / 2)))

def chip(d, cx, cy, s, t):
    h = s // 2
    for i in range(5):
        o = -h + 20 + i * (s - 40) / 4
        for a, b2 in (((cx + o, cy - h - 30), (cx + o, cy - h)), ((cx + o, cy + h), (cx + o, cy + h + 30)), ((cx - h - 30, cy + o), (cx - h, cy + o)), ((cx + h, cy + o), (cx + h + 30, cy + o))):
            d.line((a, b2), fill=LINE, width=8)
    d.rectangle((cx - h + 12, cy - h + 12, cx + h + 12, cy + h + 12), fill=ACC)
    d.rectangle((cx - h, cy - h, cx + h, cy + h), fill=SURF, outline=TEXT, width=6)
    g = 0.6 + 0.4 * math.sin(t * 5)
    d.text((cx, cy), "AI", font=head(int(s * 0.42)), fill=(int(56 * g), int(178 * g), int(172 * g)), anchor="mm")

def capitol(d, cx, cy, s):
    w = s; h = int(s * 0.8)
    d.polygon([(cx - w // 2 - 20, cy - h * 0.2), (cx, cy - h * 0.62), (cx + w // 2 + 20, cy - h * 0.2)], fill=SURF, outline=TEXT)
    for i in range(5):
        x = cx - w // 2 + 20 + i * (w - 40) / 4
        d.rectangle((x - 16, cy - h * 0.15, x + 16, cy + h * 0.3), fill=SURF, outline=TEXT, width=3)
    d.rectangle((cx - w // 2 - 20, cy + h * 0.3, cx + w // 2 + 20, cy + h * 0.4), fill=SURF, outline=TEXT, width=3)

# ---------- scenes ----------
def sc_pq_hook(d, lt, dur):
    kk = pop(lt, 0, 0.35)
    padlock(d, W // 2, 690, int(380 * kk), col=ACC)
    if lt > 0.5: k.warn_tri(d, W // 2 + 210, 540, int(150 * pop(lt, 0.5, 0.3)), lt)
    big_label(d, 250, "SWITCH YOUR ENCRYPTION", YEL, 76)
    for i, lab in enumerate(["NSA", "CISA", "WHITE HOUSE"]):
        if lt > 0.9 + i * 0.25:
            tag(d, [250, 520, 820][i], 1000, lab, TEXT, DARK, 46)

def sc_pq_disclose(d, lt, dur):
    tag(d, W // 2, 260, "DEC 2, 2026", YEL, DARK, 44)
    chip(d, 250, 560, int(240 * pop(lt, 0.1)), lt)
    d.text((250, 760), "FRONTIER AI LABS", font=mono(30), fill=MUTED, anchor="mm")
    capitol(d, 830, 580, int(280 * pop(lt, 0.4)))
    d.text((830, 760), "US GOVERNMENT", font=mono(30), fill=MUTED, anchor="mm")
    p = ease_out(min(1, max(0, lt - 0.7) / (dur * 0.3)))
    if p > 0:
        x = 420 + (660 - 420) * p
        d.line((420, 560, x, 560), fill=ACC, width=10)
        d.rectangle((x - 30, 530, x + 30, 590), fill=TEXT); d.line((x - 30, 530, x, 565, x + 30, 530), fill=DARK, width=5)
    if lt > dur * 0.55:
        kk = pop(lt, dur * 0.55)
        padlock(d, W // 2 - 220, 960, int(130 * kk), col=YEL)
        d.text((W // 2 - 120, 960), "AFFECTS SOME\nENCRYPTION IN USE", font=head(52), fill=TEXT, anchor="lm")

NAMES = ["AMAZON", "ANTHROPIC", "APPLE", "CLOUDFLARE", "GOOGLE", "MICROSOFT", "OPENAI", "ORACLE"]
def sc_pq_eight(d, lt, dur):
    big_label(d, 260, "8 TECH GIANTS SIGNED ON", TEXT, 70)
    for i, n in enumerate(NAMES):
        at = 0.2 + i * (dur * 0.5) / 8
        if lt < at: continue
        kk = pop(lt, at, 0.3); x = 290 + (i % 2) * 500; y = 420 + (i // 2) * 135
        w, h = int(440 * kk), int(105 * kk)
        d.rectangle((x - w // 2 + 10, y - h // 2 + 10, x + w // 2 + 10, y + h // 2 + 10), fill=ACC)
        d.rectangle((x - w // 2, y - h // 2, x + w // 2, y + h // 2), fill=SURF, outline=LINE, width=4)
        if kk > 0.6: d.text((x, y), n, font=head(int(50 * min(1, kk))), fill=TEXT, anchor="mm")
    if lt > dur * 0.72:
        stamp(d, W // 2, 1000, "ASAP", YEL, ease_back(min(1, (lt - dur * 0.72) / 0.3)), rot=-6, size=110)

def sc_pq_calm(d, lt, dur):
    padlock(d, W // 2, 560, int(360 * pop(lt, 0)), col=GREEN)
    if lt > 0.5:
        stamp(d, W // 2, 860, "NOT AN IMMEDIATE THREAT", GREEN, ease_back(min(1, (lt - 0.5) / 0.3)), rot=-4, size=68)
    if lt > dur * 0.55:
        d.text((W // 2, 1040), "per NSA · CISA · ONCD", font=mono(34), fill=MUTED, anchor="mm")

def sc_pq_harvest(d, lt, dur):
    k.hacker(d, 220, 560, 300, lt)
    vx, vy = 820, 560
    d.rectangle((vx - 170 + 14, vy - 190 + 14, vx + 170 + 14, vy + 190 + 14), fill=ACC)
    d.rectangle((vx - 170, vy - 190, vx + 170, vy + 190), fill=SURF, outline=TEXT, width=6)
    d.ellipse((vx - 70, vy - 70, vx + 70, vy + 70), outline=LINE, width=12)
    for i in range(10):  # encrypted packets flying into the vault
        p = (lt * 1.4 - i * 0.35) % 1.6
        if p > 1 or lt < i * 0.25: continue
        x = 330 + (vx - 170 - 330) * p; y = 520 + 60 * math.sin(i * 1.7) - 90 * math.sin(p * math.pi)
        padlock(d, int(x), int(y), 56, col=YEL)
    flip = lt > dur * 0.5
    tag(d, vx, 300, "DECRYPT LATER" if flip else "STORE NOW", RED if flip else TEXT, TEXT if flip else DARK, 48)
    big_label(d, 960, "HARVEST NOW,", TEXT, 84)
    if flip: big_label(d, 1060, "DECRYPT LATER", RED, 84)

def sc_pq_fix(d, lt, dur):
    p = ease_out(min(1, lt / (dur * 0.4)))
    padlock(d, int(W // 2 - 260 * p), 560, 260, col=(90, 96, 110))
    d.text((W // 2 - 260 * p, 760), "TODAY'S RSA / ECC", font=mono(32), fill=MUTED, anchor="mm")
    if p > 0.8: d.text((W // 2 - 260 * p, 805), "QUANTUM-VULNERABLE", font=mono(28), fill=YEL, anchor="mm")
    if lt > dur * 0.3:
        kk = pop(lt, dur * 0.3)
        shield(d, W // 2 + 250, 560, int(330 * kk), ACC)
        d.text((W // 2 + 250, 790), "ML-KEM · ML-DSA", font=mono(32), fill=ACC, anchor="mm")
    if lt > dur * 0.55:
        big_label(d, 960, "NIST POST-QUANTUM", YEL, 78)
        big_label(d, 1050, "STANDARDS", YEL, 78)

def card_list(d, x, y, w, title, items, lt, at, col):
    if lt < at: return
    kk = pop(lt, at, 0.35); hh = 130 + 110 * len(items)
    xs, ys = x + 40 * (1 - kk), y
    d.rectangle((xs + 12, ys + 12, xs + w + 12, ys + hh + 12), fill=col)
    d.rectangle((xs, ys, xs + w, ys + hh), fill=SURF, outline=LINE, width=5)
    d.text((xs + 36, ys + 66), title, font=head(64), fill=col, anchor="lm")
    for i, it in enumerate(items):
        if lt < at + 0.35 + i * 0.4: continue
        yy = ys + 170 + i * 110
        d.line([(xs + 40, yy), (xs + 55, yy + 16), (xs + 82, yy - 14)], fill=GREEN, width=9, joint="curve")
        d.text((xs + 110, yy), it, font=body(50, 700), fill=TEXT, anchor="lm")

def sc_pq_you(d, lt, dur):
    card_list(d, 90, 230, 900, "YOU", ["Update phone, apps, browser"], lt, 0.1, ACC)
    card_list(d, 90, 600, 900, "COMPANIES", ["Find where you use encryption", "Start the switch now"], lt, dur * 0.4, YEL)

k.SCENES.update(pq_hook=sc_pq_hook, pq_disclose=sc_pq_disclose, pq_eight=sc_pq_eight, pq_calm=sc_pq_calm,
                pq_harvest=sc_pq_harvest, pq_fix=sc_pq_fix, pq_you=sc_pq_you)

OUTRO = k.STORY_CHEATS["segments"][-1]
STORY = {
    "slug": "v2_post_quantum_switch",
    "segments": [
        {"scene": "pq_hook", "impact": 0.5, "say": "The US government just told the world to switch its encryption. Fast.",
         "show": "THE US GOVERNMENT JUST TOLD THE WORLD TO SWITCH ITS ENCRYPTION. FAST."},
        {"scene": "pq_disclose", "say": "The N S A, Sisa, and the White House cyber office say frontier A I labs disclosed discoveries that affect some encryption in use today.",
         "show": "THE NSA, CISA, AND THE WHITE HOUSE CYBER OFFICE SAY FRONTIER AI LABS DISCLOSED DISCOVERIES THAT AFFECT SOME ENCRYPTION IN USE TODAY."},
        {"scene": "pq_eight", "impact": "0.74", "say": "Then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, Open A I and Oracle backed it. Move to post-quantum encryption, as soon as possible.",
         "show": "THEN AMAZON, ANTHROPIC, APPLE, CLOUDFLARE, GOOGLE, MICROSOFT, OPENAI AND ORACLE BACKED IT. MOVE TO POST-QUANTUM ENCRYPTION, AS SOON AS POSSIBLE."},
        {"scene": "pq_calm", "impact": 0.55, "say": "Before you panic. The agencies say this is not an immediate, widespread threat.",
         "show": "BEFORE YOU PANIC. THE AGENCIES SAY THIS IS NOT AN IMMEDIATE, WIDESPREAD THREAT."},
        {"scene": "pq_harvest", "impact": "0.5", "say": "The real danger is harvest now, decrypt later. Attackers are already stockpiling encrypted data, to crack it once the tools catch up.",
         "show": "THE REAL DANGER IS HARVEST NOW, DECRYPT LATER. ATTACKERS ARE ALREADY STOCKPILING ENCRYPTED DATA, TO CRACK IT ONCE THE TOOLS CATCH UP."},
        {"scene": "pq_fix", "say": "The fix is post-quantum cryptography. NIST's new standards, built to survive quantum computers.",
         "show": "THE FIX IS POST-QUANTUM CRYPTOGRAPHY. NIST'S NEW STANDARDS, BUILT TO SURVIVE QUANTUM COMPUTERS."},
        {"scene": "pq_you", "say": "For you, keep your phone, apps and browser updated. Running a company? Find where you use encryption, and start the switch now.",
         "show": "FOR YOU, KEEP YOUR PHONE, APPS AND BROWSER UPDATED. RUNNING A COMPANY? FIND WHERE YOU USE ENCRYPTION, AND START THE SWITCH NOW."},
        OUTRO,
    ],
}

if __name__ == "__main__":
    # string impacts are fractions of the spoken segment length
    for s in STORY["segments"]:
        if isinstance(s.get("impact"), str):
            s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(STORY)
