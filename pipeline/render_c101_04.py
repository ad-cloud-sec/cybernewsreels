# Cyber 101 #4 (2026-12-14): what is phishing? Basic-concept series (AD Dec 14: basic concepts from now on). All animated.
# Sources: CISA Secure Our World "Recognize and Report Phishing"; FBI IC3 2025 Internet Crime Report (Apr 2026); I4C helpline 1930 (cybercrime.gov.in).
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
    ktag(d, W // 2, 225, "CYBER 101 · #4", lt, 0.0, YEL, DARK, 40)


def tick(d, cx, cy, s, col=GREEN, w=14):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.8)], fill=col, width=w, joint="curve")



def hook(d, cx, y0, y1, lt, col=TEXT):
    d.line([(cx, y0), (cx, y1)], fill=col, width=6)
    r = 46
    d.arc((cx - 2 * r, y1 - r, cx, y1 + r), 0, 180, fill=col, width=10)
    d.line([(cx - 2 * r, y1), (cx - 2 * r + 14, y1 - 30)], fill=col, width=10)


def sc_ph_hook(d, lt, dur):
    netfield(d, lt, alpha=0.45, hot=RED)
    series_tag(d, lt)
    e = pop(lt, 0.05)
    x0, y0, x1, y1 = T.iphone(d, W // 2, 740, 0.95 * max(0.3, e))
    if e > 0.8 and lt > 0.25:
        ce = bprog(lt, 0.25, 0.4)
        cy = y0 + 120
        d.rounded_rectangle((x0 + 18, cy - 90 * ce, x1 - 18, cy + 90 * ce), 22, fill=TEXT)
        if ce > 0.9:
            d.text((x0 + 44, cy - 50), "BANK ALERT", font=head(26), fill=RED, anchor="lm")
            d.text((x0 + 44, cy), "Account blocked", font=head(27), fill=DARK, anchor="lm")
            d.text((x0 + 44, cy + 42), "TODAY. Tap to fix", font=head(27), fill=DARK, anchor="lm")
    if lt > dur * 0.45:
        yy = int(300 + (y0 + 20 - 300) * prog(lt, dur * 0.45, 0.6))
        hook(d, W // 2 + 60, 260, yy, lt, YEL)
    ktag(d, W // 2, 1175, "OR A TRAP?", lt, dur * 0.6, RED, TEXT, 64)


def sc_ph_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    series_tag(d, lt)
    ktext(d, W // 2, 380, "PHISHING", lt, 0.05, 190, YEL)
    wipe(d, 200, 490, 880, lt, 0.3, YEL, 10)
    k.hacker(d, 300, 760, int(330 * pop(lt, 0.2)), lt)
    ktag(d, 300, 620, "\"YOUR BANK\"", lt, dur * 0.25, TEXT, DARK, 44)
    for i, t in enumerate(["CLICK A LINK", "OPEN A FILE", "SHARE DETAILS"]):
        ktag(d, 760, 640 + i * 140, t, lt, dur * 0.45 + i * 0.25, SURF, ACC, 44)
    ktag(d, W // 2, 1130, "PRETENDING TO BE SOMEONE YOU TRUST", lt, dur * 0.2, RED, TEXT, 40)


def sc_ph_how(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    series_tag(d, lt)
    chans = ["EMAIL", "TEXT / SMS", "PHONE CALLS", "CHAT APPS"]
    for i, t in enumerate(chans):
        ktag(d, 300 + (i % 2) * 480, 400 + (i // 2) * 150, t, lt, 0.1 + i * 0.25, SURF, TEXT, 48)
    if lt > dur * 0.45:
        yy = int(700 + 200 * prog(lt, dur * 0.45, 0.6))
        hook(d, W // 2 + 40, 640, yy, lt, YEL)
        if lt > dur * 0.6:
            d.ellipse((W // 2 - 80, yy + 20, W // 2 + 10, yy + 80), fill=RED)
    ktag(d, W // 2, 1120, "BAIT. WAIT. BITE.", lt, dur * 0.55, YEL, DARK, 50)


def sc_ph_count(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    series_tag(d, lt)
    ktag(d, W // 2, 330, "FBI COMPLAINTS IN 2025", lt, 0.05, SURF, ACC, 46)
    countup(d, W // 2, 520, 191561, lt, 0.1, dur * 0.4, size=200, col=YEL)
    ktext(d, W // 2, 680, "PHISHING / SPOOFING", lt, 0.3, 64, TEXT)
    ktag(d, W // 2, 880, "#1 MOST REPORTED CYBERCRIME", lt, dur * 0.55, RED, TEXT, 54)
    ktext(d, W // 2, 1130, "source: FBI IC3 2025 report (U.S. data)", lt, dur * 0.6, 34, MUTED)


def sc_ph_signs(d, lt, dur):
    checklist(d, lt, "3 RED FLAGS", ["Panic: \"blocked today!\"", "Asks for OTP or password", "Sender or link looks off"], col=RED, step=0.5)


def sc_ph_fix(d, lt, dur):
    checklist(d, lt, "DO THIS", ["Pause. Don't rush", "Open the app yourself", "India: report at 1930"], col=ACC, step=0.45)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "ph": {"slug": "c101_04_what_is_phishing", "segments": [
  S("ph_hook", "That message saying your bank account gets blocked today? It might be a trap.", impact="0.6"),
  S("ph_what", "It's called phishing. Criminals pretend to be someone you trust, like your bank, to make you click a link, open a file, or share your details."),
  S("ph_how", "It comes by email, text, phone calls and chat apps. The name comes from fishing: they throw bait and wait for a bite."),
  S("ph_count", "In America, the F B I got about one hundred ninety-two thousand phishing complaints in twenty twenty-five. More than any other cybercrime.",
    "IN AMERICA, THE FBI GOT ABOUT 192,000 PHISHING COMPLAINTS IN 2025. MORE THAN ANY OTHER CYBERCRIME.", impact="0.5"),
  S("ph_signs", "Watch for three red flags: panic and urgency, a request for your O T P or password, and a sender or link that looks slightly off.",
    "WATCH FOR THREE RED FLAGS: PANIC AND URGENCY, A REQUEST FOR YOUR OTP OR PASSWORD, AND A SENDER OR LINK THAT LOOKS SLIGHTLY OFF."),
  S("ph_fix", "So pause, open the app or website yourself instead of the link, and in India, report fraud on nineteen thirty.",
    "SO PAUSE, OPEN THE APP OR WEBSITE YOURSELF INSTEAD OF THE LINK, AND IN INDIA, REPORT FRAUD ON 1930."),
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
