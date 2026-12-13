# 2026-12-13: Ryanair passengers exposed via payment provider APEXX, GitHub May breach update (4,300 repos, customer info),
# stealers targeting AI coding agents (fake Claude Code skills), Hyderabad Operation Octopus 4.0 (61 arrested),
# UK fusion agency UKAEA cyber incident, Vite dev server flaw exploited. All animated, no stock clips, no logos, no real people.
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import render_dec8 as D8
import platform_cfg as PF
from fx import A, ktext, ktag, wipe, pulse, crack, countup, netfield, prog, bprog
from render import tts, SR
from render_dec11c import card, checklist
from render_dec11d import plane, cloud
from render_dec11 import day
from render_dec12b import doc, building, key, arrow

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono = k.head, k.body, k.mono
pop, shield, padlock = P.pop, P.shield, P.padlock
iphone = T.iphone


def folder(d, cx, cy, s, label, col=YEL):
    if s <= 0.05: return
    w, h = 240 * s, 170 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2 - 26 * s, cx - w / 2 + 100 * s, cy - h / 2 + 10 * s), int(10 * s), fill=col)
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(16 * s), fill=col)
    if s > 0.6: d.text((cx, cy + 10 * s), label, font=mono(max(12, int(40 * s))), fill=DARK, anchor="mm")

def ticket(d, cx, cy, s, lt):
    if s <= 0.05: return
    w, h = 560 * s, 260 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(24 * s), fill=TEXT)
    d.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 64 * s), fill=ACC)
    d.text((cx - w / 2 + 30 * s, cy - h / 2 + 32 * s), "BOARDING PASS", font=head(max(10, int(36 * s))), fill=DARK, anchor="lm")
    for i, (a, b) in enumerate((("NAME", "XXXXXX"), ("BOOKING REF", "XXXXXX"), ("EMAIL", "xxx@xxx"))):
        y = cy - h / 2 + (100 + i * 50) * s
        d.text((cx - w / 2 + 30 * s, y), a, font=body(max(8, int(26 * s)), 700), fill=MUTED, anchor="lm")
        d.text((cx + w / 2 - 30 * s, y), b, font=mono(max(8, int(28 * s))), fill=DARK, anchor="rm")

def mule(d, cx, cy, s, col):
    if s <= 0.05: return
    w, h = 200 * s, 120 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(14 * s), fill=SURF, outline=col, width=4)
    d.rectangle((cx - w / 2, cy - h / 2 + 24 * s, cx + w / 2, cy - h / 2 + 44 * s), fill=col)
    if s > 0.6: d.text((cx, cy + 22 * s), "A/C", font=head(max(10, int(34 * s))), fill=TEXT, anchor="mm")

def sim(d, cx, cy, s, col=GREEN):
    if s <= 0.05: return
    w, h = 90 * s, 120 * s
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2 - 22 * s, cy - h / 2), (cx + w / 2, cy - h / 2 + 22 * s), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], fill=col)
    d.rounded_rectangle((cx - 24 * s, cy - 14 * s, cx + 24 * s, cy + 30 * s), int(6 * s), fill=YEL)

def atom(d, cx, cy, s, lt, col=ACC):
    for i in range(3):
        a = i * math.pi / 3 + lt * 0.4
        rx, ry = 220 * s, 80 * s
        pts = [(cx + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a), cy + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a)) for t in [j * 0.2 for j in range(32)]]
        d.line(pts + [pts[0]], fill=col, width=max(2, int(6 * s)))
        t = lt * 3 + i * 2
        d.ellipse((cx + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a) - 14 * s, cy + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a) - 14 * s,
                   cx + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a) + 14 * s, cy + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a) + 14 * s), fill=YEL)
    d.ellipse((cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s), fill=RED)

def terminal(d, x0, y0, x1, y1, lines, lt, at, col=GREEN):
    if card(d, x0, y0, x1, y1, lt, at, col):
        n = int(prog(lt, at + 0.3, 1.2) * len(lines) + 0.999)
        for i, l in enumerate(lines[:n]):
            d.text((x0 + 36, y0 + 50 + i * 56), l, font=mono(36), fill=col if i < len(lines) - 1 else RED, anchor="lm")


# ================= Ryanair / APEXX =================
def sc_ry_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    x = -200 + (W + 400) * prog(lt, 0.0, dur * 0.9)
    plane(d, x, 420, 1.1)
    ticket(d, W // 2, 820, bprog(lt, 0.4, 0.45), lt)
    ktag(d, W // 2, 230, "RYANAIR · 500,000 PASSENGERS", lt, 0.1, SURF, ACC, 48)
    ktag(d, W // 2, 1150, "DETAILS EXPOSED", lt, dur * 0.55, RED, TEXT, 64)

def sc_ry_how(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "NOT RYANAIR'S OWN SYSTEMS", lt, 0.05, SURF, ACC, 46)
    building(d, 280, 820, 300, 420, lit=ACC)
    ktext(d, 280, 880, "AIRLINE", lt, 0.2, 44, TEXT)
    arrow(d, 450, 640, 620, prog(lt, 0.4, 0.6), ACC)
    s = max(0.3, pop(lt, 0.5)); server_x = 800
    k.server(d, server_x, 620, int(300 * s), lit=1.0 if lt > dur * 0.5 else 0)
    ktext(d, server_x, 880, "PAYMENT PROVIDER", lt, 0.6, 40, TEXT)
    if lt > dur * 0.5: crack(d, server_x, 620, prog(lt, dur * 0.5, 0.4), RED, n=6, length=180)
    ktag(d, W // 2, 1080, "APEXX · ACCESSED AROUND DEC 3", lt, dur * 0.6, RED, TEXT, 46)

def sc_ry_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    for i, t in enumerate(["Names", "Contact details", "Booking references"]):
        at = 0.1 + i * dur * 0.15; y = 360 + i * 160
        if card(d, 120, y - 60, 960, y + 60, lt, at, RED): d.text((170, y), t, font=head(52), fill=TEXT, anchor="lm")
    if card(d, 120, 880 - 60, 960, 880 + 60, lt, dur * 0.55, GREEN):
        d.text((170, 880), "No payment details, it says", font=head(48), fill=TEXT, anchor="lm")

sc_ry_fix = lambda d, lt, dur: checklist(d, lt, "IF YOU FLY RYANAIR", ["Email quotes your booking ref?", "Don't pay from that link", "Open the app or site yourself"], col=ACC, step=0.4)


# ================= GitHub =================
def sc_gh_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "GITHUB · THE MAY BREACH", lt, 0.05, SURF, ACC, 50)
    for i in range(12):
        e = bprog(lt, 0.2 + i * 0.06, 0.35)
        folder(d, 190 + (i % 4) * 233, 470 + (i // 4) * 200, 0.7 * e, "</>", ACC if i % 3 else YEL)
    ktag(d, W // 2, 1150, "BIGGER THAN FIRST SAID", lt, dur * 0.55, RED, TEXT, 60)

def sc_gh_count(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktext(d, W // 2, 300, "MAY: ABOUT 3,800", lt, 0.05, 64, MUTED)
    countup(d, W // 2, 560, 4300, lt, dur * 0.25, dur * 0.3, size=230, col=YEL)
    ktext(d, W // 2, 720, "INTERNAL REPOS COPIED", lt, dur * 0.3, 56, TEXT)
    ktag(d, W // 2, 900, "NOW, AFTER A FULL REVIEW", lt, dur * 0.55, SURF, ACC, 44)

def sc_gh_what(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "INSIDE SOME OF THEM", lt, 0.05, SURF, ACC, 46)
    for i, t in enumerate(["Account setup & support info", "Some names & business contacts"]):
        at = 0.2 + i * dur * 0.15; y = 420 + i * 160
        if card(d, 90, y - 60, 990, y + 60, lt, at, RED): d.text((130, y), t, font=head(46), fill=TEXT, anchor="lm")
    if card(d, 90, 800 - 60, 990, 800 + 60, lt, dur * 0.55, GREEN):
        d.text((130, 800), "Customers' own repos: not touched", font=head(44), fill=TEXT, anchor="lm")

sc_gh_fix = lambda d, lt, dur: checklist(d, lt, "IF YOU RUN GITHUB", ["Check your security inbox", "Watch for targeted phishing", "Review admin contacts"], col=ACC, step=0.4)


# ================= AI agent stealers =================
def sc_ag_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "CLAUDE · CODEX · GEMINI · CURSOR", lt, 0.05, SURF, ACC, 44)
    for i, n in enumerate([".claude", ".codex", ".gemini"]):
        folder(d, 220 + i * 320, 560, bprog(lt, 0.25 + i * 0.15, 0.4) * 1.0, n)
    if lt > dur * 0.45:
        k.hacker(d, W // 2, 960, 280, lt)
    ktag(d, W // 2, 1230, "MALWARE WANTS THESE", lt, dur * 0.55, RED, TEXT, 62)

def sc_ag_how(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "HOW IT GETS IN", lt, 0.05, SURF, ACC, 50)
    for i, t in enumerate(["Fake Claude Code skills", "Booby-trapped GitHub repos", "Cracked software"]):
        at = 0.2 + i * dur * 0.18; y = 420 + i * 170
        if card(d, 90, y - 65, 990, y + 65, lt, at, RED): d.text((130, y), t, font=head(50), fill=TEXT, anchor="lm")

def sc_ag_take(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "WHAT IT TAKES", lt, 0.05, RED, TEXT, 54)
    key(d, 300, 520, bprog(lt, 0.2, 0.4) * 1.2)
    ktext(d, 330, 660, "API KEYS & TOKENS", lt, 0.4, 44, TEXT)
    doc(d, 820, 520, bprog(lt, dur * 0.35, 0.4) * 1.1)
    ktext(d, 800, 700, "CHAT HISTORY", lt, dur * 0.4, 44, TEXT)
    ktag(d, W // 2, 920, "= ACCESS TO YOUR CODE & CLOUD", lt, dur * 0.6, YEL, DARK, 44)

sc_ag_fix = lambda d, lt, dur: checklist(d, lt, "IF YOU CODE WITH A.I.", ["Install skills from trusted places", "Never run cracked tools", "Infected? Rotate every API key"], col=ACC, step=0.4)


# ================= Operation Octopus 4.0 =================
def sc_oc_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "HYDERABAD · OPERATION OCTOPUS 4.0", lt, 0.05, SURF, ACC, 42)
    countup(d, W // 2, 520, 61, lt, 0.2, dur * 0.3, size=300, col=YEL, fmt="{}")
    ktext(d, W // 2, 700, "ARRESTED (ALLEGED)", lt, dur * 0.25, 60, TEXT)
    ktag(d, W // 2, 900, "INCLUDING 4 BANK EMPLOYEES", lt, dur * 0.55, RED, TEXT, 52)

def sc_oc_who(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "THE SUPPLY CHAIN OF FRAUD", lt, 0.05, SURF, ACC, 46)
    for i in range(6):
        mule(d, 200 + (i % 3) * 340, 430 + (i // 3) * 170, bprog(lt, 0.2 + i * 0.08, 0.35) * 1.0, RED)
    ktext(d, W // 2, 780, "41 MULE BANK ACCOUNTS", lt, dur * 0.35, 56, TEXT)
    for i in range(7):
        sim(d, 200 + i * 115, 940, bprog(lt, dur * 0.5 + i * 0.05, 0.3) * 0.8)
    ktext(d, W // 2, 1060, "~675 SIMS IN JUST 3 PHONES", lt, dur * 0.6, 50, YEL)

def sc_oc_money(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "LINKED ACROSS INDIA", lt, 0.05, SURF, ACC, 50)
    countup(d, W // 2, 440, 350, lt, 0.15, dur * 0.25, size=220, col=YEL, fmt="~{}")
    ktext(d, W // 2, 590, "CYBERCRIME CASES", lt, dur * 0.2, 56, TEXT)
    if lt > dur * 0.45:
        p = prog(lt, dur * 0.45, dur * 0.3); d.text((W // 2, 820), f"₹{int(80 * p)} CRORE", font=head(180), fill=RED, anchor="mm")
    ktext(d, W // 2, 960, "allegations, not a court finding", lt, dur * 0.7, 40, MUTED)

sc_oc_fix = lambda d, lt, dur: checklist(d, lt, "STAY SAFE", ["Never rent your bank account", "Never sell your SIM or KYC", "Lost money? Call 1930"], col=ACC, step=0.4)


# ================= UKAEA =================
def sc_uk_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "UK ATOMIC ENERGY AUTHORITY", lt, 0.05, SURF, ACC, 48)
    atom(d, W // 2, 640, max(0.3, pop(lt, 0.1)) * 1.2, lt)
    ktag(d, W // 2, 1000, "FUSION RESEARCH", lt, 0.5, SURF, TEXT, 46)
    ktag(d, W // 2, 1150, "CYBER INCIDENT", lt, dur * 0.55, RED, TEXT, 72)

def sc_uk_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    day(d, W // 2, 470, "DETECTED", "DEC 9", RED, bprog(lt, 0.1, 0.4) * 0.9)
    for i, t in enumerate(["Some Microsoft services shut", "Some work paused"]):
        at = dur * 0.3 + i * dur * 0.15; y = 800 + i * 150
        if card(d, 120, y - 58, 960, y + 58, lt, at, RED): d.text((160, y), t, font=head(48), fill=TEXT, anchor="lm")

def sc_uk_now(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    for i, t in enumerate(["Incident contained, it says", "Sites safe and secure", "Working with the NCSC"]):
        at = 0.1 + i * dur * 0.2; y = 420 + i * 170
        if card(d, 90, y - 65, 990, y + 65, lt, at, GREEN):
            d.line((130, y, 150, y + 22, 185, y - 22), fill=GREEN, width=10); d.text((215, y), t, font=head(48), fill=TEXT, anchor="lm")
    ktag(d, W // 2, 1000, "WHO DID IT: NOT KNOWN", lt, dur * 0.7, SURF, YEL, 46)

sc_uk_fix = lambda d, lt, dur: checklist(d, lt, "THE LESSON", ["Email & chat are a target too", "Have an offline backup plan", "Practise your shutdown"], col=ACC, step=0.4)


# ================= Vite =================
def sc_vi_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "WEB DEVELOPERS", lt, 0.05, SURF, ACC, 54)
    terminal(d, 90, 380, 990, 760, ["$ npm run dev -- --host", "  Local:   localhost:5173", "  Network: 0.0.0.0:5173", "  ⚠ OPEN TO THE INTERNET"], lt, 0.2)
    ktag(d, W // 2, 1000, "HACKERS ARE SCANNING FOR THIS", lt, dur * 0.6, RED, TEXT, 48)

def sc_vi_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "VITE DEV SERVER FLAW", lt, 0.05, RED, TEXT, 56)
    ktext(d, W // 2, 380, "CVE-2026-140097 · 9.1", lt, 0.2, 58, YEL)
    k.server(d, W // 2, 660, int(320 * max(0.3, pop(lt, 0.3))), lit=1.0 if lt > dur * 0.45 else 0)
    if lt > dur * 0.45: crack(d, W // 2, 660, prog(lt, dur * 0.45, 0.4), RED, n=7, length=200)
    ktag(d, W // 2, 960, "READ FILES · RUN COMMANDS", lt, dur * 0.55, SURF, TEXT, 48)

def sc_vi_exploited(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    for i, t in enumerate(["Attacks seen in the wild", "On CISA's exploited list (Dec 11)", "Only exposed dev servers hit"]):
        at = 0.1 + i * dur * 0.2; y = 420 + i * 170
        if card(d, 90, y - 65, 990, y + 65, lt, at, RED if i < 2 else YEL): d.text((130, y), t, font=head(46), fill=TEXT, anchor="lm")

sc_vi_fix = lambda d, lt, dur: checklist(d, lt, "FIX IT", ["Update Vite now", "Never expose the dev server", "Exposed? Rotate your secrets"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "ry": {"slug": "28_ryanair_apexx_500k_passengers", "segments": [
  S("ry_hook", "Flown Ryanair recently? Details of half a million passengers were exposed.", impact="0.8"),
  S("ry_how", "Ryanair says the breach was at its payment provider, APEXX, not its own systems. Someone got into APEXX's database around December 3rd.",
    "Ryanair says the breach was at its payment provider, APEXX, not its own systems. Someone got into APEXX's database around December 3."),
  S("ry_what", "Names, contact details and booking references were taken. Ryanair says no payment details were."),
  S("ry_fix", "So if an email quotes your booking reference and asks you to pay, don't click. Open the Ryanair app or site yourself."),
  OUT]},
 "gh": {"slug": "29_github_may_breach_4300_repos", "segments": [
  S("gh_hook", "Use GitHub at work? Its May breach was bigger than first reported.", impact="0.75"),
  S("gh_count", "GitHub now says hackers copied about 4,300 of its internal repos, up from about 3,800 it reported in May."),
  S("gh_what", "Some held customer details, like account setup info, names and business contacts. GitHub says customers' own repos were not touched."),
  S("gh_fix", "If you run a GitHub enterprise account, check your security inbox, and watch for phishing that uses those details."),
  OUT]},
 "ag": {"slug": "30_stealers_target_ai_coding_agents", "segments": [
  S("ag_hook", "Use Claude Code, Codex or Cursor? Malware is now hunting for their folders on your computer.", impact="0.8"),
  S("ag_how", "Researchers say one stealer, Mops, spreads through fake Claude Code skills and booby-trapped GitHub repos. Others hide in cracked software."),
  S("ag_take", "They copy your A.I. agent's tokens, A.P.I. keys and chat history. That can mean access to your code and cloud.",
    "They copy your AI agent's tokens, API keys and chat history. That can mean access to your code and cloud.", impact="0.5"),
  S("ag_fix", "So only install skills from sources you trust, never run cracked tools, and if you're infected, rotate every A.P.I. key.",
    "So only install skills from sources you trust, never run cracked tools, and if you're infected, rotate every API key."),
  OUT]},
 "oc": {"slug": "31_hyderabad_operation_octopus_61_arrested", "segments": [
  S("oc_hook", "Sixty-one people arrested across nine states, including four bank employees.", "61 people arrested across 9 states, including 4 bank employees.", impact="0.7"),
  S("oc_who", "Hyderabad police say Operation Octopus targeted the people supplying mule bank accounts and S.I.M. cards to cyber fraudsters. About 675 SIMs were used in just three phones.",
    "Hyderabad police say Operation Octopus targeted the people supplying mule bank accounts and SIM cards to cyber fraudsters. About 675 SIMs were used in just 3 phones."),
  S("oc_money", "Police link the network to about 350 cases across India, worth about 80 crore rupees. These are allegations, not a court finding.",
    "Police link the network to about 350 cases across India, worth about ₹80 crore. These are allegations, not a court finding."),
  S("oc_fix", "Never rent out your bank account or sell your SIM. And if you lose money, call 1930 fast."),
  OUT]},
 "uk": {"slug": "32_uk_fusion_agency_cyber_incident", "segments": [
  S("uk_hook", "Britain's fusion energy lab just got hit by a cyber incident.", impact="0.6"),
  S("uk_what", "The U K Atomic Energy Authority found it on December 9th. It shut some Microsoft services as a precaution and paused some work.",
    "The UK Atomic Energy Authority found it on December 9. It shut some Microsoft services as a precaution and paused some work."),
  S("uk_now", "It now says the incident is contained, its sites are safe, and it's working with the National Cyber Security Centre. Who did it is not known."),
  S("uk_fix", "The lesson for every organisation: plan how you'd keep working if email and chat went down tomorrow."),
  OUT]},
 "vi": {"slug": "33_vite_dev_server_flaw_exploited", "segments": [
  S("vi_hook", "Web developer? If your Vite dev server is open to the internet, hackers are scanning for it.", impact="0.8"),
  S("vi_what", "A critical Vite flaw, rated 9.1, lets attackers read files and run commands on an exposed dev server."),
  S("vi_exploited", "Researchers have seen it attacked in the wild, and Sisa added it to its exploited list on December 11th.",
    "Researchers have seen it attacked in the wild, and CISA added it to its exploited list on December 11."),
  S("vi_fix", "Update Vite now, never expose the dev server, and if it was exposed, treat it as hacked and change its secrets."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
