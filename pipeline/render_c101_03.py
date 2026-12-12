# Cyber 101 #3 (2026-12-12): what is a zero-day? First Cyber 101 reel. All animated, no stock clips.
# Sources: NIST CSRC glossary (zero day attack), Google Threat Intelligence Group "2025 Zero-Days in Review" (Mar 5, 2026).
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from fx import A, ktext, ktag, wipe, pulse, netfield, prog, bprog, countup, crack
from render import tts, SR
from render_dec11c import card, checklist

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head = k.head
pop, padlock = P.pop, P.padlock


def series_tag(d, lt):
    ktag(d, W // 2, 225, "CYBER 101 · #3", lt, 0.0, YEL, DARK, 40)


def tick(d, cx, cy, s, col=GREEN, w=14):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.8)], fill=col, width=w, joint="curve")


def sc_zd_hook(d, lt, dur):
    netfield(d, lt, alpha=0.45, hot=RED)
    series_tag(d, lt)
    e = pop(lt, 0.05)
    x0, y0, x1, y1 = T.iphone(d, W // 2, 790, 0.95 * max(0.3, e))
    if e > 0.8:
        cx = W // 2
        d.text((cx, y0 + 90), "SOFTWARE", font=head(40), fill=MUTED, anchor="mm")
        d.text((cx, y0 + 140), "UPDATE", font=head(40), fill=MUTED, anchor="mm")
        d.ellipse((cx - 90, 710, cx + 90, 890), fill=A(GREEN, 60), outline=GREEN, width=6)
        tick(d, cx, 805, 50)
        d.text((cx, 950), "UP TO DATE", font=head(46), fill=GREEN, anchor="mm")
    if lt > dur * 0.5:
        T.bug(d, W // 2 + 130, 1080 + 8 * math.sin(lt * 9), 90 * prog(lt, dur * 0.5, 0.3))
        pulse(d, W // 2 + 130, 1080, lt, RED, r=110, n=2)
    ktag(d, W // 2, 330, "STILL HACKABLE?", lt, dur * 0.42, RED, TEXT, 64)


def sc_zd_what(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    series_tag(d, lt)
    ktext(d, W // 2, 400, "ZERO-DAY", lt, 0.05, 190, YEL)
    wipe(d, 200, 510, 880, lt, 0.3, YEL, 10)
    T.bug(d, 300, 800, 170 * pop(lt, dur * 0.2), RED)
    if lt > dur * 0.3:
        d.text((300, 585), "?", font=head(110), fill=TEXT, anchor="mm")
    # calendar showing 0
    e = bprog(lt, dur * 0.5, 0.4)
    if e > 0.05:
        cx, cy, w, h = 770, 820, 300 * e, 320 * e
        d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 26, fill=TEXT)
        d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 80 * e), 26, fill=RED)
        if e > 0.8:
            d.text((cx, cy + 40), "0", font=head(190), fill=DARK, anchor="mm")
            d.text((cx, cy - h / 2 + 40), "DAYS", font=head(40), fill=TEXT, anchor="mm")
    ktag(d, W // 2, 1100, "MAKER DOESN'T KNOW YET", lt, dur * 0.25, SURF, TEXT, 50)


def sc_zd_lock(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    series_tag(d, lt)
    s = int(320 * pop(lt, 0.05))
    padlock(d, 380, 680, s, ACC)
    if lt > dur * 0.25:
        crack(d, 380, 720, prog(lt, dur * 0.25, 0.6), RED, seed=5, n=5, length=150)
    if lt > dur * 0.35:
        k.hacker(d, 780, 700, int(330 * pop(lt, dur * 0.35)), lt)
    ktag(d, 780, 960, "ONLY THEY KNOW", lt, dur * 0.45, RED, TEXT, 46)
    ktag(d, W // 2, 1110, "NO PATCH EXISTS YET", lt, dur * 0.7, SURF, YEL, 52)


def sc_zd_count(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    series_tag(d, lt)
    ktag(d, W // 2, 330, "USED IN REAL ATTACKS", lt, 0.05, SURF, ACC, 46)
    countup(d, W // 2, 500, 90, lt, 0.1, dur * 0.35, size=230, col=YEL)
    ktext(d, W // 2, 650, "ZERO-DAYS IN 2025", lt, 0.3, 64, TEXT)
    data = [("2023", 100, MUTED), ("2024", 78, MUTED), ("2025", 90, YEL)]
    for i, (yr, v, col) in enumerate(data):
        at = dur * 0.35 + i * 0.25; e = prog(lt, at, 0.5)
        if e <= 0.02: continue
        y = 790 + i * 110; bw = 620 * v / 100 * e
        d.text((150, y), yr, font=head(46), fill=TEXT, anchor="lm")
        d.rounded_rectangle((290, y - 34, 290 + bw, y + 34), 14, fill=col)
        if e > 0.9: d.text((310 + bw, y), str(v), font=head(46), fill=TEXT, anchor="lm")
    ktext(d, W // 2, 1150, "source: Google Threat Intelligence Group", lt, dur * 0.6, 34, MUTED)


def sc_zd_race(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    series_tag(d, lt)
    ktag(d, W // 2, 340, "FIX RELEASED", lt, 0.05, GREEN, DARK, 60)
    rows = [("UPDATED", GREEN, True), ("NOT UPDATED", RED, False), ("UPDATED", GREEN, True), ("NOT UPDATED", RED, False)]
    for i, (lab, col, ok) in enumerate(rows):
        at = dur * 0.2 + i * 0.15
        y = 520 + i * 150
        if card(d, 90, y - 60, 990, y + 60, lt, at, col):
            d.text((150, y), lab, font=head(50), fill=TEXT, anchor="lm")
            if ok:
                tick(d, 920, y, 30, GREEN, 10)
            elif lt > dur * 0.55:
                pulse(d, 920, y, lt, RED, r=60, n=2, core=12)
    ktag(d, W // 2, 1150, "ATTACKERS GO FOR THE RED ONES", lt, dur * 0.6, RED, TEXT, 46)


def sc_zd_fix(d, lt, dur):
    checklist(d, lt, "DO THIS TODAY", ["Turn on auto-updates", "Urgent update? Same day", "Restart when asked"], col=ACC, step=0.45)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "zd": {"slug": "c101_03_what_is_a_zero_day", "segments": [
  S("zd_hook", "Your phone says it's up to date. It can still get hacked. Here's how.", impact="0.55"),
  S("zd_what", "It's called a zero-day. A security hole the maker doesn't know about yet, so they've had zero days to fix it."),
  S("zd_lock", "Picture a lock with a hidden flaw. Only the burglar knows it's there, so no update can stop it yet.", impact="0.3"),
  S("zd_count", "Google's threat team counted ninety zero-days used in real attacks in twenty twenty-five, up from seventy-eight the year before.",
    "GOOGLE'S THREAT TEAM COUNTED 90 ZERO-DAYS USED IN REAL ATTACKS IN 2025, UP FROM 78 THE YEAR BEFORE."),
  S("zd_race", "Once the maker finds out, it rushes out a fix. Then it's a race. Attackers go after everyone who hasn't updated."),
  S("zd_fix", "So turn on auto-updates, install urgent updates the same day, and restart when your phone asks."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    if len(sys.argv) > 2 and sys.argv[2] == "sheet":
        from PIL import Image, ImageDraw
        import render3 as b
        segs = [s for s in st["segments"] if s["scene"] != "outro"]
        tiles = []
        for s in segs:
            dur = 5.0
            for lt in (0, 0.05, 0.2 * dur, 0.5 * dur, dur):
                c = b.background(lt); b.header(c, 0, len(segs), 0.5, lt)
                L = Image.new("RGBA", (k.W, k.H), (0, 0, 0, 0)); k.SCENES[s["scene"]](ImageDraw.Draw(L), lt, dur)
                c.alpha_composite(L); k.caption(c, s["show"].split()[:3], 0, 1)
                tiles.append(c.convert("RGB").resize((216, 384)))
        sh = Image.new("RGB", (216 * 5, 384 * len(segs)))
        for i, t in enumerate(tiles): sh.paste(t, ((i % 5) * 216, (i // 5) * 384))
        sh.save("/tmp/c101_sheet.jpg", quality=85); print("sheet ok")
    else:
        k.build(st)
