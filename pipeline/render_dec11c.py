# 2026-12-11 (3rd batch): US Cyber Command breach (reported), Australia's cyberattack wave, FortiManager exploited.
# Upgraded motion (AD: "make sure we upgrade the animations"): fx.py network backdrop, kinetic text,
# radar/map/pulse/crack scenes, and 2 to 3 B-roll shots per reel instead of 1.
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import render_dec8 as D8
import platform_cfg as PF
import fx
import render_dec11 as D11
from fx import A, ktext, ktag, wipe, pulse, radar, crack, countup, netfield, ausmap, prog, bprog
from render import tts, SR

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono = k.head, k.body, k.mono
pop, shield, padlock = P.pop, P.shield, P.padlock
box, iphone = T.box, T.iphone


def broll_tags(*tags):
    # tags: (text, bg, fg, y, at, size)
    def f(d, lt, dur):
        for text, bg, fg, y, at, size in tags: ktag(d, W // 2, y, text, lt, at, bg, fg, size)
    return f

def card(d, x0, y0, x1, y1, lt, at, col=ACC):
    if lt < at: return False
    e = bprog(lt, at, 0.4)
    if e <= 0.02: return False
    cy = (y0 + y1) / 2; h = (y1 - y0) / 2 * e
    d.rounded_rectangle((x0, cy - h, x1, cy + h), 26, fill=A(SURF, 235), outline=A(col, 255), width=4)
    return e > 0.9

def checklist(d, lt, title, items, col=ACC, at0=0.1, step=0.35):
    netfield(d, lt, alpha=0.5)
    ktext(d, W // 2, 250, title, lt, at0, 72, col)
    wipe(d, 240, 310, 840, lt, at0 + 0.15, col, 8)
    for i, it in enumerate(items):
        at = at0 + 0.3 + i * step; y = 450 + i * 170
        if card(d, 80, y - 65, 1000, y + 65, lt, at, col):
            d.ellipse((115, y - 30, 175, y + 30), fill=col); d.text((145, y), str(i + 1), font=head(40), fill=DARK, anchor="mm")
            d.text((210, y), it, font=head(50), fill=TEXT, anchor="lm")


# ================= Cyber Command =================
sc_bcc_hook = broll_tags(("U.S. CYBER COMMAND", SURF, ACC, 300, 0.15, 56), ("REPORTEDLY HACKED", RED, TEXT, 430, 0.5, 72))

def sc_cc_what(d, lt, dur):
    netfield(d, lt, alpha=0.6, hot=RED)
    ktag(d, W // 2, 230, "NBC NEWS · SOURCES", lt, 0.05, SURF, ACC, 46)
    radar(d, W // 2, 680, 330, lt, blips=((-0.45, -0.3, dur * 0.35), (0.38, 0.35, dur * 0.5)))
    ktext(d, W // 2, 1090, "2 INTERNAL NETWORKS", lt, dur * 0.55, 76, YEL)

def sc_cc_unknown(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    for i, (q, a, col) in enumerate([("WHO DID IT?", "NOT NAMED", RED), ("ANY DAMAGE?", "UNCLEAR", YEL)]):
        y = 470 + i * 330; at = 0.1 + i * dur * 0.4
        ktext(d, W // 2, y, q, lt, at, 92, TEXT)
        ktag(d, W // 2, y + 120, a, lt, at + 0.45, col, DARK if col == YEL else TEXT, 56)

def sc_cc_pentagon(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    ktag(d, W // 2, 230, "PENTAGON STATEMENT", lt, 0.05, SURF, ACC, 46)
    s = int(150 * pop(lt, 0.15))
    if s > 5: shield(d, W // 2, 520, s, col=GREEN); fx.glow_ring(d, W // 2, 520, s + 40, GREEN, lt)
    ktext(d, W // 2, 790, "\"PLANNED UPGRADES\"", lt, dur * 0.3, 70, TEXT)
    ktext(d, W // 2, 890, "no impact on critical missions", lt, dur * 0.5, 48, MUTED, font=head(48))

sc_bcc_wave = broll_tags(("LATEST IN A STRING", SURF, ACC, 300, 0.1, 52), ("OF U.S. AGENCY BREACHES", YEL, DARK, 420, 0.45, 56))

def sc_cc_fix(d, lt, dur):
    checklist(d, lt, "IF THEY CAN GET HIT...", ["Two-step login on email", "...and on your bank app", "Use an authenticator app"], col=ACC)


# ================= Australia =================
sc_bau_hook = broll_tags(("AUSTRALIA", SURF, ACC, 300, 0.1, 60), ("WEEK OF CYBERATTACKS", RED, TEXT, 430, 0.45, 64))

def sc_au_woolies(d, lt, dur):
    netfield(d, lt, alpha=0.45, hot=RED)
    ktag(d, W // 2, 230, "WOOLWORTHS", lt, 0.05, SURF, ACC, 54)
    p = countup(d, W // 2, 520, 14, lt, 0.2, dur * 0.3, size=260, col=YEL, fmt="~{}", suffix="M")
    ktext(d, W // 2, 690, "CUSTOMER RECORDS ACCESSED", lt, dur * 0.3, 58, TEXT)
    if lt > dur * 0.55:
        e = bprog(lt, dur * 0.55, 0.4); w = int(420 * e)
        d.rounded_rectangle((W // 2 - w, 840, W // 2 + w, 980), 30, fill=A(RED, 230))
        if e > 0.8: d.text((W // 2, 910), "ONLINE SHOP: OFFLINE", font=head(64), fill=TEXT, anchor="mm")

def sc_au_map(d, lt, dur):
    ktag(d, W // 2, 210, "ALSO HIT THIS WEEK", lt, 0.05, SURF, ACC, 48)
    pins = (("Melbourne", 0.4), ("Sydney", 0.7), ("Armidale", 1.0), ("Brisbane", 1.3), ("Perth", 1.6))
    ausmap(d, W // 2, 640, lt, pins, s=1.0)
    names = ["BUNNINGS", "DAVID JONES", "A REGIONAL BANK", "A HOTEL CHAIN"]
    for i, n in enumerate(names):
        at = dur * (0.25 + i * 0.13)
        ktag(d, 290 if i % 2 == 0 else 790, 1060 + (i // 2) * 130, n, lt, at, SURF, TEXT, 44)

def sc_au_bunnings(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 230, "BUNNINGS CONFIRMED", lt, 0.05, SURF, ACC, 50)
    countup(d, W // 2, 470, 70000, lt, 0.2, dur * 0.3, size=210, col=YEL)
    ktext(d, W // 2, 620, "RECORDS ACCESSED", lt, dur * 0.25, 60, TEXT)
    for i, (t, ok) in enumerate([("Names, emails, some phones", False), ("Cards & passwords: not taken", True)]):
        y = 790 + i * 150; at = dur * (0.4 + i * 0.15)
        if card(d, 110, y - 60, 970, y + 60, lt, at, GREEN if ok else RED):
            d.text((160, y), ("✓ " if ok else "! ") + t, font=head(46), fill=GREEN if ok else TEXT, anchor="lm")

sc_bau_scam = broll_tags(("THE REAL DANGER", SURF, ACC, 300, 0.1, 54), ("SCAM TEXTS FOLLOW", RED, TEXT, 430, 0.45, 66))

def sc_au_fix(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    x0, y0, x1, y1 = iphone(d, W // 2, 640, max(0.3, pop(lt, 0.05)) * 1.3)
    if lt > 0.35:
        e = bprog(lt, 0.35, 0.4)
        d.rounded_rectangle((x0 + 24, y0 + 60, x1 - 24, y0 + 60 + int(250 * e)), 24, fill=A(TEXT, 245))
        if e > 0.9:
            for j, line in enumerate(["Your order/rewards need", "attention. Verify now:", "bit.ly/..."]):
                d.text((x0 + 50, y0 + 110 + j * 62), line, font=body(36, 700), fill=DARK if j < 2 else RED, anchor="lm")
    if lt > dur * 0.45:
        crack(d, W // 2, y0 + 190, prog(lt, dur * 0.45, 0.4), RED, n=7, length=280)
        ktag(d, W // 2, 1180, "DON'T TAP. OPEN THE APP YOURSELF.", lt, dur * 0.55, YEL, DARK, 44)


# ================= FortiManager =================
sc_bfm_hook = broll_tags(("USE FORTINET AT WORK?", SURF, ACC, 300, 0.1, 54), ("PATCH FORTIMANAGER NOW", RED, TEXT, 430, 0.45, 60))

def sc_fm_what(d, lt, dur):
    netfield(d, lt, alpha=0.5)
    ktag(d, W // 2, 220, "FORTIMANAGER = THE CONTROL CENTRE", lt, 0.05, SURF, ACC, 40)
    cx, cy = W // 2, 470
    k.server(d, cx, cy, int(220 * max(0.3, pop(lt, 0.1))), 1.0)
    for i in range(5):
        x = 140 + i * 200; y = 900
        if lt > 0.3 + i * 0.12:
            d.line((cx, cy + 120, x, y - 70), fill=A(ACC, 170), width=4)
            box(d, x - 70, y - 60, x + 70, y + 60, fill=SURF, sh=ACC); d.text((x, y), "FW", font=head(44), fill=TEXT, anchor="mm")
            p = (lt * 0.8 + i * 0.2) % 1; d.ellipse((cx + (x - cx) * p - 8, cy + 120 + (y - 190 - cy) * p - 8, cx + (x - cx) * p + 8, cy + 120 + (y - 190 - cy) * p + 8), fill=YEL)
    ktext(d, W // 2, 1080, "manages a company's firewalls", lt, dur * 0.5, 54, TEXT)

def sc_fm_flaw(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 230, "CVE-2026-147577", lt, 0.05, SURF, ACC, 50)
    p = prog(lt, 0.2, dur * 0.25); d.text((W // 2, 480), f"{9.6 * p:.1f}", font=head(260), fill=RED, anchor="mm")
    ktext(d, W // 2, 640, "CRITICAL", lt, dur * 0.25, 64, TEXT)
    padlock(d, W // 2, 870, 150, col=YEL, crack=prog(lt, dur * 0.45, 0.5))
    ktag(d, W // 2, 1110, "SKIPS THE LOGIN", lt, dur * 0.5, RED, TEXT, 56)

def sc_fm_exploited(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    radar(d, W // 2, 620, 300, lt, blips=((0.3, -0.4, 0.4), (-0.5, 0.2, 0.9), (0.1, 0.5, 1.4)), hit=RED)
    ktag(d, W // 2, 230, "FORTINET: EXPLOITED IN THE WILD", lt, 0.05, RED, TEXT, 44)
    ktext(d, W // 2, 1030, "FortiAnalyzer affected too", lt, dur * 0.5, 54, TEXT)

def sc_fm_cisa(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 230, "CISA MUST-PATCH LIST", lt, 0.05, SURF, ACC, 50)
    D11.day(d, W // 2, 600, "DEC", "13", RED, bprog(lt, 0.2, 0.4))
    ktext(d, W // 2, 900, "deadline for US agencies", lt, dur * 0.4, 56, TEXT)

def sc_fm_fix(d, lt, dur):
    checklist(d, lt, "ADMINS, DO THIS", ["Update: 7.6.9 / 8.0.3+", "Admin page off the internet", "Check Fortinet's IOCs"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bcc_hook": ("42112.mp4", 1.0, 0.5), "bcc_wave": ("50737.mp4", 1.0, 0.5),
         "bau_hook": ("993.mp4", 1.0, 0.6), "bau_scam": ("42123.mp4", 1.0, 0.45),
         "bfm_hook": ("41646.mp4", 1.0, 0.5)}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    if scene in BROLL: s["broll"], s["broll_start"], s["broll_x"] = BROLL[scene]
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "cc": {"slug": "18_us_cyber_command_breach_reported", "segments": [
  S("bcc_hook", "The unit that defends America's military networks has reportedly been hacked.", impact="0.8"),
  S("cc_what", "N.B.C. News, citing people familiar with it, says attackers got into two internal networks at U.S. Cyber Command.",
    "NBC News, citing people familiar with it, says attackers got into two internal networks at US Cyber Command."),
  S("cc_unknown", "Who did it? Not named. Was anything damaged? Still unclear."),
  S("cc_pentagon", "The Pentagon says it's doing planned network upgrades, and the downtime has no impact on critical missions."),
  S("bcc_wave", "It's the latest in a string of reported breaches at U.S. agencies, including the F.B.I.",
    "It's the latest in a string of reported breaches at US agencies, including the FBI."),
  S("cc_fix", "If cyber defenders can get hit, anyone can. Turn on two-step login for your email and bank today."),
  OUT]},
 "au": {"slug": "19_australia_cyberattack_wave", "segments": [
  S("bau_hook", "Australia's biggest supermarket chain has had its online store shut for days. And it's not alone.", impact="0.85"),
  S("au_woolies", "Woolworths says criminals accessed a customer database holding about 14 million records. Then a second attack forced it to shut online shopping."),
  S("au_map", "This week Bunnings, David Jones, a regional bank and a hotel chain also reported cyber incidents."),
  S("au_bunnings", "Bunnings says about 70,000 customer and supplier records were accessed. Names, emails, some phone numbers. Not cards or passwords."),
  S("bau_scam", "Here's the real danger. Leaked names and emails fuel scam texts that look like these brands."),
  S("au_fix", "So if a message says your order or rewards need attention, don't tap. Open the official app yourself."),
  OUT]},
 "fm": {"slug": "20_fortimanager_exploited", "segments": [
  S("bfm_hook", "If your company runs Fortinet firewalls, this one's urgent.", impact="0.6"),
  S("fm_what", "FortiManager is the control centre that manages a company's Fortinet firewalls."),
  S("fm_flaw", "A critical flaw, rated nine point six, lets attackers skip the login on its admin page.",
    "A critical flaw, rated 9.6, lets attackers skip the login on its admin page.", impact="0.4"),
  S("fm_exploited", "Fortinet says it's already being exploited in the wild. FortiAnalyzer versions are affected too."),
  S("fm_cisa", "The U.S. cyber agency Sisa added it to its must-patch list, with a December 13th deadline for federal agencies.",
    "The US cyber agency CISA added it to its must-patch list, with a December 13th deadline for federal agencies."),
  S("fm_fix", "Admins: update to seven point six point nine or eight point oh point three, keep the admin page off the internet, and check Fortinet's compromise indicators.",
    "Admins: update to 7.6.9 or 8.0.3, keep the admin page off the internet, and check Fortinet's compromise indicators."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
