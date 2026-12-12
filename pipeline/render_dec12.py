# 2026-12-12: Eaton Zveare "God Mode at the Border" (Black Hat Europe, Dec 10): six countries' immigration systems wide open.
# All animated (no stock clips). No real passport data, no photos of people: names only.
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from fx import A, ktext, ktag, wipe, pulse, netfield, prog, bprog, countup
from render import tts, SR
from render_dec11c import card, checklist
from render_dec11d import passport

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body = k.head, k.body
pop, shield, padlock = P.pop, P.shield, P.padlock

COLS = [(40, 70, 120), (110, 30, 40), (20, 90, 60), (60, 40, 100), (30, 30, 30), (120, 70, 20)]


def sc_im_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 250, "6 COUNTRIES · BORDER SYSTEMS", lt, 0.05, SURF, ACC, 50)
    for i in range(6):
        e = bprog(lt, 0.2 + i * 0.12, 0.4)
        if e <= 0.05: continue
        a = (i - 2.5) * 0.28 + 0.05 * math.sin(lt * 2 + i)
        cx = W // 2 + int(math.sin(a) * 340); cy = 760 + int((1 - math.cos(a)) * 300)
        passport(d, cx, cy, 0.75 * e, lt, COLS[i])
    ktag(d, W // 2, 1230, "WIDE OPEN", lt, dur * 0.5, RED, TEXT, 84)


def sc_im_who(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "BLACK HAT EUROPE · LONDON · DEC 10", lt, 0.05, SURF, ACC, 42)
    shield(d, W // 2, 450, int(300 * pop(lt, 0.1)), GREEN)
    ktext(d, W // 2, 660, "WHITE-HAT RESEARCHER", lt, 0.3, 58, GREEN)
    names = ["NIGERIA", "ETHIOPIA", "GHANA", "ZAMBIA", "SRI LANKA", "FIJI"]
    for i, n in enumerate(names):
        ktag(d, 220 + (i % 3) * 320, 830 + (i // 3) * 130, n, lt, dur * 0.3 + i * 0.12, SURF, TEXT, 44)
    ktag(d, W // 2, 1150, "NO PASSWORD NEEDED", lt, dur * 0.72, RED, TEXT, 58)


def button(d, cx, cy, label, col, lt, at):
    e = bprog(lt, at, 0.35)
    if e <= 0.05: return
    w, h = 380 * e, 130 * e
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 30, fill=col)
    if e > 0.8: d.text((cx, cy), label, font=head(60), fill=TEXT if col != YEL else DARK, anchor="mm")


def sc_im_ng(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "NIGERIA · THE WORST", lt, 0.05, RED, TEXT, 54)
    countup(d, W // 2, 450, 830000, lt, 0.15, dur * 0.3, size=190, col=YEL)
    ktext(d, W // 2, 590, "PASSPORT APPLICATIONS", lt, dur * 0.2, 58, TEXT)
    button(d, 300, 860, "APPROVE", GREEN, lt, dur * 0.5)
    button(d, 780, 860, "DENY", RED, lt, dur * 0.58)
    if lt > dur * 0.65:
        p = (lt * 0.8) % 1; x = 300 + 480 * (0.5 - 0.5 * math.cos(p * 6.283)); y = 900
        d.polygon([(x, y), (x + 50, y + 80), (x + 22, y + 72), (x + 8, y + 110)], fill=TEXT)
    ktext(d, W // 2, 1100, "he says he could do both", lt, dur * 0.7, 52, TEXT)


def sc_im_vip(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "FAMOUS NAMES IN THE RECORDS", lt, 0.05, SURF, ACC, 48)
    for i, n in enumerate(["PRINCE HARRY", "BORIS JOHNSON", "SAM ALTMAN"]):
        at = 0.25 + i * dur * 0.18; y = 470 + i * 200
        if card(d, 100, y - 75, 980, y + 75, lt, at, YEL):
            d.rounded_rectangle((140, y - 45, 220, y + 45), 10, fill=(40, 70, 120), outline=YEL, width=3)
            d.text((260, y - 18), n, font=head(56), fill=TEXT, anchor="lm")
            d.rectangle((260, y + 22, 700, y + 44), fill=A(MUTED, 255))
    ktext(d, W // 2, 1150, "names only, no data shown here", lt, dur * 0.75, 40, MUTED)


def sc_im_fixed(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    ktag(d, W // 2, 230, "REPORTED OVER ABOUT A YEAR", lt, 0.05, SURF, ACC, 48)
    padlock(d, W // 2, 620, int(280 * pop(lt, 0.15)), GREEN if lt > dur * 0.35 else RED)
    ktag(d, W // 2, 940, "ALL FIXED NOW, HE SAYS", lt, dur * 0.4, GREEN, DARK, 58)
    ktext(d, W // 2, 1080, "the data was exposed for months", lt, dur * 0.6, 46, TEXT)


def sc_im_fix(d, lt, dur):
    checklist(d, lt, "WHAT TO DO", ["Apply only on official sites", "\"Visa problem\" email? Check", "Never pay fees from a link"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "im": {"slug": "24_border_systems_six_countries_exposed", "segments": [
  S("im_hook", "Ever applied for a visa online? A researcher just showed six countries' border systems were wide open.", impact="0.8"),
  S("im_who", "At Black Hat Europe, Eaton Zveare said he got into immigration systems in Nigeria, Ethiopia, Ghana, Zambia, Sri Lanka and Fiji. No password needed."),
  S("im_ng", "Nigeria was the worst. He says he could see 830,000 passport applications, and even approve or deny visas.", impact="0.65"),
  S("im_vip", "The records included passports of famous people, like Prince Harry, Boris Johnson and Sam Altman."),
  S("im_fixed", "He reported the flaws over about a year, and says they are all fixed now. But the data was exposed for months."),
  S("im_fix", "So apply for visas only on official government sites, check any visa problem email yourself, and never pay fees from a link."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
