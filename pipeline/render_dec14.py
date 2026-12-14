# 2026-12-14: Azure storage outage grounds IndiGo flights (not a cyberattack), Delhi Police Rs 84 crore NBFC fraud bust (alleged),
# Fnatic confirms AI-assisted breach. All animated, no stock clips, no logos, no real people.
import sys, math
import render4 as k
import render_pqc as P
import render_dec8 as D8
import platform_cfg as PF
from fx import ktext, ktag, crack, countup, netfield, prog, bprog
from render import tts, SR
from render_dec11c import card, checklist
from render_dec11d import cloud
from render_dec12b import doc, building, key, arrow

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head = k.head
pop = P.pop


def plane(d, cx, cy, s, col=TEXT):
    if s <= 0.05: return
    d.polygon([(cx - 170 * s, cy - 14 * s), (cx + 150 * s, cy - 14 * s), (cx + 190 * s, cy), (cx + 150 * s, cy + 14 * s), (cx - 170 * s, cy + 14 * s)], fill=col)
    d.polygon([(cx - 20 * s, cy), (cx + 40 * s, cy), (cx - 60 * s, cy - 130 * s), (cx - 100 * s, cy - 130 * s)], fill=col)
    d.polygon([(cx - 20 * s, cy), (cx + 40 * s, cy), (cx - 60 * s, cy + 130 * s), (cx - 100 * s, cy + 130 * s)], fill=col)
    d.polygon([(cx - 170 * s, cy), (cx - 130 * s, cy), (cx - 160 * s, cy - 70 * s), (cx - 190 * s, cy - 70 * s)], fill=col)

def board(d, x0, y0, rows, lt, at, step=0.12):
    d.rounded_rectangle((x0, y0, W - x0, y0 + 90 + len(rows) * 95), 20, fill=(10, 14, 20), outline=MUTED, width=4)
    d.text((x0 + 40, y0 + 45), "DEPARTURES", font=head(44), fill=YEL, anchor="lm")
    for i, (f, st, col) in enumerate(rows):
        if lt < at + i * step: continue
        y = y0 + 130 + i * 95
        d.text((x0 + 40, y), f, font=head(46), fill=TEXT, anchor="lm")
        d.text((W - x0 - 40, y), st, font=head(46), fill=col, anchor="rm")


# ================= Azure / IndiGo =================
def sc_az_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "FLYING TODAY?", lt, 0.05, SURF, ACC, 56)
    rows = [("DEL → BOM", "CANCELLED", RED), ("BLR → DEL", "CANCELLED", RED), ("HYD → CCU", "DELAYED", YEL), ("BOM → MAA", "CANCELLED", RED)]
    board(d, 90, 360, rows, lt, 0.15)
    ktag(d, W // 2, 1060, "AND IT WASN'T A HACK", lt, dur * 0.55, YEL, DARK, 58)

def sc_az_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "MICROSOFT AZURE · DEC 13", lt, 0.05, SURF, ACC, 50)
    s = max(0.3, pop(lt, 0.1)); cloud(d, W // 2, 480, s * 1.1)
    d.text((W // 2, 640), "STORAGE", font=head(54), fill=TEXT, anchor="mm") if s > 0.9 else None
    if lt > dur * 0.3: crack(d, W // 2, 480, prog(lt, dur * 0.3, 0.4), RED, n=6, length=260)
    for i in range(4):
        e = bprog(lt, dur * 0.45 + i * 0.12, 0.4)
        x = 190 + i * 235
        if e > 0.05:
            d.rounded_rectangle((x - 90 * e, 820 - 60 * e, x + 90 * e, 820 + 60 * e), 16, fill=SURF, outline=RED, width=5)
            if e > 0.8: d.text((x, 820), "DOWN", font=head(36), fill=RED, anchor="mm")
    ktext(d, W // 2, 1000, "other services fell with it", lt, dur * 0.6, 48, TEXT)

def sc_az_cause(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "THE CAUSE: HOST AGENT", lt, 0.05, SURF, ACC, 52)
    for i in range(3):
        x = 250 + i * 290; e = bprog(lt, 0.2 + i * 0.12, 0.4)
        if e <= 0.05: continue
        d.rounded_rectangle((x - 110 * e, 420, x + 110 * e, 420 + 380 * e), 16, fill=SURF, outline=ACC, width=5)
        for r in range(4):
            y = 460 + r * 85
            if y + 40 < 420 + 380 * e:
                on = (int(lt * 4) + r + i) % 3 != 0 or lt < dur * 0.4
                d.ellipse((x - 70, y, x - 40, y + 30), fill=GREEN if on else RED)
                d.rectangle((x - 20, y + 8, x + 70, y + 22), fill=MUTED)
    ktag(d, W // 2, 940, "KEPT CRASHING", lt, dur * 0.4, RED, TEXT, 60)
    ktext(d, W // 2, 1060, "or failing to start", lt, dur * 0.5, 50, TEXT)

def sc_az_indigo(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "INDIGO HIT", lt, 0.05, RED, TEXT, 60)
    plane(d, W // 2, 470, bprog(lt, 0.1, 0.5) * 1.6)
    countup(d, W // 2, 800, 250, lt, dur * 0.25, dur * 0.3, size=200, col=YEL, fmt="{}+")
    ktext(d, W // 2, 940, "FLIGHTS CANCELLED MONDAY", lt, dur * 0.4, 56, TEXT)
    ktag(d, W // 2, 1080, "REFUND OR FREE REBOOKING", lt, dur * 0.6, SURF, GREEN, 48)

def sc_az_not(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    ktag(d, W // 2, 220, "MICROSOFT SAYS", lt, 0.05, SURF, ACC, 54)
    P.shield(d, W // 2, 500, int(230 * pop(lt, 0.15)), GREEN)
    ktag(d, W // 2, 760, "NOT A CYBERATTACK", lt, dur * 0.25, GREEN, DARK, 62)
    ktext(d, W // 2, 880, "customer data not at risk", lt, dur * 0.35, 50, TEXT)
    ktag(d, W // 2, 1060, "ONE CLOUD FAULT = GROUNDED", lt, dur * 0.6, RED, TEXT, 48)

def sc_az_fix(d, lt, dur):
    checklist(d, lt, "FLYING SOON?", ["Check status in the app", "Refunds: official app only", "Outage = scam season"], col=ACC, step=0.4)


# ================= Delhi Police NBFC fraud =================
def sc_dp_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 220, "ONE FINANCE COMPANY", lt, 0.05, SURF, ACC, 52)
    countup(d, W // 2, 480, 41, lt, 0.15, dur * 0.3, size=220, col=YEL, fmt="₹{} CR")
    ktext(d, W // 2, 680, "GONE IN 3.5 HOURS", lt, dur * 0.35, 70, RED)
    for i in range(6):
        p = prog(lt, dur * 0.45 + i * 0.08, 0.8)
        if p > 0: D8.coin(d, int(200 + i * 140 + 60 * p), int(900 + 260 * p), 40, YEL, "₹")
    ktext(d, W // 2, 1230, "police say", lt, dur * 0.6, 46, MUTED)

def sc_dp_bust(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "DELHI POLICE · IFSO", lt, 0.05, SURF, ACC, 52)
    countup(d, 250, 500, 41, lt, 0.15, dur * 0.3, size=200, col=TEXT, fmt="{}")
    ktext(d, 250, 650, "ARRESTED", lt, dur * 0.2, 54, TEXT)
    countup(d, 730, 500, 84, lt, dur * 0.3, dur * 0.3, size=160, col=YEL, fmt="₹{} CR")
    ktext(d, 730, 650, "ALLEGEDLY SIPHONED", lt, dur * 0.4, 44, TEXT)
    ktag(d, W // 2, 900, "FROM NBFCs · 7 CASES", lt, dur * 0.55, RED, TEXT, 54)

def sc_dp_how(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 210, "HOW, POLICE SAY", lt, 0.05, SURF, ACC, 52)
    building(d, 190, 640, 220, 300, lit=YEL)
    d.text((190, 690), "NBFC", font=head(44), fill=TEXT, anchor="mm")
    arrow(d, 320, 470, 500, prog(lt, 0.3, 0.4))
    for r in range(3):
        for c in range(3):
            at = dur * 0.25 + (r * 3 + c) * 0.06
            if lt > at:
                x = 560 + c * 120; y = 400 + r * 110
                d.rounded_rectangle((x - 45, y - 35, x + 45, y + 35), 10, fill=SURF, outline=RED, width=4)
                d.text((x, y), "A/C", font=head(28), fill=TEXT, anchor="mm")
    ktext(d, 680, 760, "MULE ACCOUNTS", lt, dur * 0.4, 44, RED)
    arrow(d, 560, 800, 900, prog(lt, dur * 0.55, 0.4), YEL)
    ktag(d, W // 2, 1050, "→ CRYPTO & HAWALA", lt, dur * 0.6, YEL, DARK, 54)

def sc_dp_inside(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    if card(d, 80, 300, 1000, 540, lt, 0.1, RED):
        d.text((W // 2, 380), "BANK INSIDERS", font=head(62), fill=YEL, anchor="mm")
        d.text((W // 2, 470), "allegedly opened mule accounts", font=head(44), fill=TEXT, anchor="mm")
    if card(d, 80, 620, 1000, 820, lt, dur * 0.35, GREEN):
        d.text((W // 2, 720), "₹27 CRORE FROZEN", font=head(62), fill=GREEN, anchor="mm")
    ktag(d, W // 2, 990, "ALLEGATIONS, NOT A COURT FINDING", lt, dur * 0.6, SURF, MUTED, 40)

def sc_dp_fix(d, lt, dur):
    checklist(d, lt, "DON'T BE A MULE", ["Never rent your bank account", "Never hand over your SIM", "Lost money? Call 1930"], col=ACC, step=0.4)


# ================= Fnatic =================
def sc_fn_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "PLAY VALORANT OR LOL?", lt, 0.05, SURF, ACC, 54)
    e = max(0.3, pop(lt, 0.15))
    cx, cy = W // 2, 600
    d.rounded_rectangle((cx - 260 * e, cy - 130 * e, cx + 260 * e, cy + 130 * e), int(120 * e), fill=SURF, outline=ACC, width=6)
    d.rectangle((cx - 170 * e, cy - 14 * e, cx - 80 * e, cy + 14 * e), fill=TEXT); d.rectangle((cx - 139 * e, cy - 45 * e, cx - 111 * e, cy + 45 * e), fill=TEXT)
    for dx, dy in ((120, -35), (170, 15), (70, 15), (120, 60)): d.ellipse((cx + dx * e - 20 * e, cy + dy * e - 20 * e, cx + dx * e + 20 * e, cy + dy * e + 20 * e), fill=RED)
    if lt > dur * 0.45: crack(d, cx, cy, prog(lt, dur * 0.45, 0.4), RED, n=6, length=280)
    ktag(d, W // 2, 1000, "A TOP ESPORTS TEAM HACKED", lt, dur * 0.5, RED, TEXT, 52)

def sc_fn_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "FNATIC CONFIRMED", lt, 0.05, SURF, ACC, 56)
    for i in range(3):
        x = 260 + i * 280; e = bprog(lt, 0.2 + i * 0.15, 0.4)
        if e > 0.05:
            d.rounded_rectangle((x - 100 * e, 500 - 100 * e, x + 100 * e, 500 + 100 * e), 24, fill=SURF, outline=RED, width=5)
            if e > 0.8: d.text((x, 470), "A.I.", font=head(60), fill=RED, anchor="mm"); d.text((x, 540), "ASSISTED", font=head(32), fill=TEXT, anchor="mm")
    ktag(d, W // 2, 780, "\"SOPHISTICATED\" ATTACK", lt, dur * 0.4, RED, TEXT, 54)
    ktext(d, W // 2, 900, "several services hit", lt, dur * 0.5, 50, TEXT)

def sc_fn_data(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    rows = [("USERNAMES", RED), ("EMAIL ADDRESSES", RED), ("HASHED PASSWORDS", YEL)]
    for i, (t, col) in enumerate(rows):
        at = 0.1 + i * dur * 0.15; y = 330 + i * 160
        if card(d, 80, y - 60, 1000, y + 60, lt, at, col):
            d.text((W // 2, y), t, font=head(54), fill=TEXT, anchor="mm")
    countup(d, W // 2, 900, 265, lt, dur * 0.5, dur * 0.3, size=170, col=YEL, fmt="{},000+")
    ktext(d, W // 2, 1030, "emails, reports say", lt, dur * 0.6, 48, MUTED)

def sc_fn_claim(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "\"THE CABAL\" CLAIMS IT", lt, 0.05, RED, TEXT, 52)
    k.hacker(d, W // 2, 520, 260, lt)
    for i in range(4): doc(d, 250 + i * 190, 820, bprog(lt, dur * 0.25 + i * 0.08, 0.4) * 0.6)
    ktext(d, W // 2, 990, "data posted online", lt, dur * 0.4, 48, TEXT)
    ktag(d, W // 2, 1110, "FNATIC: AUTHORITIES TOLD", lt, dur * 0.6, SURF, GREEN, 46)

def sc_fn_fix(d, lt, dur):
    checklist(d, lt, "HAD A FNATIC ACCOUNT?", ["Change reused passwords", "Turn on two-step login", "Fake Fnatic emails? Ignore"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "az": {"slug": "34_azure_outage_grounds_indigo", "segments": [
  S("az_hook", "Flying Indigo today? Hundreds of flights were cancelled. And it wasn't a hack.", impact="0.75"),
  S("az_what", "On Sunday night, the part of Microsoft's Azure cloud that stores data failed across many regions, and other cloud services went down with it."),
  S("az_cause", "Microsoft traced it to a small program called the Host Agent, which manages its storage servers. It kept crashing, or failing to start."),
  S("az_indigo", "Indigo's booking and check in systems were hit. It cancelled more than two hundred and fifty flights on Monday, and is offering refunds or free rebooking.",
    "IndiGo's booking and check-in systems were hit. It cancelled more than 250 flights on Monday, and is offering refunds or free rebooking.", impact="0.55"),
  S("az_not", "Microsoft says this is not a cyberattack, and customer data is not at risk. But one cloud fault can still ground an airline."),
  S("az_fix", "Flying soon? Check your flight status in the airline app before you leave, and claim refunds only on the official app or site. Outages bring out scammers."),
  OUT]},
 "dp": {"slug": "35_delhi_police_84_crore_nbfc_fraud", "segments": [
  S("dp_hook", "Forty one crore rupees, gone from one finance company in three and a half hours. That's what Delhi Police say happened.",
    "₹41 crore, gone from one finance company in 3.5 hours. That's what Delhi Police say happened.", impact="0.3"),
  S("dp_bust", "Delhi Police have arrested forty one people in seven cases. Nearly eighty four crore rupees was allegedly siphoned from non banking finance companies.",
    "Delhi Police have arrested 41 people in seven cases. Nearly ₹84 crore was allegedly siphoned from non-banking finance companies."),
  S("dp_how", "Police say gangs got into weak loan and payout systems, pushed the money through hundreds of mule accounts, then turned it into crypto and hawala."),
  S("dp_inside", "Police allege bank insiders helped open mule accounts. Twenty seven crore rupees has been frozen. These are allegations, not court findings.",
    "Police allege bank insiders helped open mule accounts. ₹27 crore has been frozen. These are allegations, not court findings."),
  S("dp_fix", "Never rent out your bank account or SIM card for a commission. That makes you part of the crime. Lost money? Call nineteen thirty.",
    "Never rent out your bank account or SIM card for a commission. That makes you part of the crime. Lost money? Call 1930."),
  OUT]},
 "fn": {"slug": "36_fnatic_ai_assisted_breach", "segments": [
  S("fn_hook", "Play Valorant or League? A top e-sports team just got hacked, and it says A.I. helped the attackers.", "Play Valorant or League? A top esports team just got hacked, and it says AI helped the attackers.", impact="0.6"),
  S("fn_what", "Fanatic confirmed a sophisticated, A.I. assisted cyberattack that hit several of its services.",
    "Fnatic confirmed a sophisticated, AI-assisted cyberattack that hit several of its services."),
  S("fn_data", "Usernames, email addresses and hashed passwords were taken. Reports say more than two hundred and sixty five thousand email addresses.",
    "Usernames, email addresses and hashed passwords were taken. Reports say more than 265,000 email addresses."),
  S("fn_claim", "A group calling itself The Cabal claims it did this and posted the data online. Fanatic says it told the authorities and secured its systems.",
    "A group calling itself The Cabal claims it did this and posted the data online. Fnatic says it told the authorities and secured its systems."),
  S("fn_fix", "Had a Fanatic account? Change that password anywhere you reused it, turn on two step login, and ignore fake Fanatic emails.",
    "Had a Fnatic account? Change that password anywhere you reused it, turn on two-step login, and ignore fake Fnatic emails."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
