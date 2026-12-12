# 2026-12-12 (second batch): Samsung internal files leak via cloud partner (reported), Deloitte confirms US payroll breach,
# 17 US state unemployment systems hit by cyberattacks. All animated, no stock clips, no logos, no real people.
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import render_dec8 as D8
import platform_cfg as PF
from fx import A, ktext, ktag, wipe, pulse, crack, countup, netfield, prog, bprog
from render import tts, SR
from render_dec11c import card, checklist
from render_dec11d import cloud
from render_dec11 import day

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body = k.head, k.body
pop, shield, padlock = P.pop, P.shield, P.padlock
iphone = T.iphone


def doc(d, cx, cy, s, col=TEXT, edge=ACC):
    if s <= 0.05: return
    w, h = 170 * s, 220 * s
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2 - 40 * s, cy - h / 2), (cx + w / 2, cy - h / 2 + 40 * s), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], fill=col, outline=edge)
    for i in range(4):
        y = cy - h / 2 + (70 + i * 34) * s
        d.rectangle((cx - w / 2 + 22 * s, y, cx + w / 2 - 22 * s - (30 * s if i == 3 else 0), y + 12 * s), fill=MUTED)

def building(d, cx, by, w, h, col=SURF, edge=ACC, lit=None):
    d.rectangle((cx - w / 2, by - h, cx + w / 2, by), fill=col, outline=edge, width=5)
    for r in range(int(h // 70)):
        for c in range(int(w // 60)):
            x = cx - w / 2 + 22 + c * 60; y = by - h + 24 + r * 70
            if x + 30 > cx + w / 2: continue
            on = lit is not None and (r * 7 + c * 3) % 5 == 0
            d.rectangle((x, y, x + 30, y + 36), fill=lit if on else (40, 48, 64))

def key(d, cx, cy, s, col=YEL):
    r = 48 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=max(3, int(14 * s)))
    d.rectangle((cx + r - 4, cy - 9 * s, cx + r + 140 * s, cy + 9 * s), fill=col)
    for dx in (90, 125): d.rectangle((cx + r + dx * s, cy, cx + r + dx * s + 16 * s, cy + 40 * s), fill=col)

def arrow(d, x0, x1, y, p, col=RED):
    if p <= 0: return
    x = x0 + (x1 - x0) * p
    d.line((x0, y, x, y), fill=col, width=10)
    d.polygon([(x, y - 22), (x + 34, y), (x, y + 22)], fill=col)

def payslip(d, cx, cy, s, lt):
    if s <= 0.05: return
    w, h = 520 * s, 640 * s
    d.rounded_rectangle((cx - w / 2 + 14, cy - h / 2 + 14, cx + w / 2 + 14, cy + h / 2 + 14), 24, fill=ACC)
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 24, fill=TEXT)
    d.text((cx, cy - h / 2 + 60 * s), "PAYROLL", font=head(max(10, int(64 * s))), fill=DARK, anchor="mm")
    for i, lab in enumerate(["NAME", "ID", "SALARY", "BANK"]):
        y = cy - h / 2 + (150 + i * 105) * s
        d.text((cx - w / 2 + 40 * s, y), lab, font=head(max(10, int(36 * s))), fill=MUTED, anchor="lm")
        d.rectangle((cx - w / 2 + 220 * s, y - 14 * s, cx + w / 2 - 40 * s, y + 14 * s), fill=(60, 70, 84))


# ================= Samsung =================
def sc_sm_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "SAMSUNG ELECTRONICS · REPORTED", lt, 0.05, SURF, ACC, 44)
    for i in range(9):
        p = prog(lt, 0.15 + i * 0.12, 1.4)
        if p <= 0: continue
        a = i * 0.7
        doc(d, W // 2 + math.cos(a) * 380 * p, 760 + math.sin(a) * 230 * p, 0.55 + 0.35 * p, TEXT, RED if p > 0.5 else ACC)
    ktag(d, W // 2, 1180, "INTERNAL FILES LEAKED", lt, dur * 0.45, RED, TEXT, 60)

def sc_sm_how(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "VIA A CLOUD PARTNER", lt, 0.05, SURF, ACC, 50)
    building(d, 230, 760, 260, 360, lit=YEL)
    d.text((230, 820), "PARTNER", font=head(44), fill=TEXT, anchor="mm")
    s = max(0.3, pop(lt, 0.1)); cloud(d, 800, 560, s * 0.9)
    d.text((800, 700), "SAMSUNG'S CLOUD", font=head(40), fill=TEXT, anchor="mm")
    d.text((800, 750), "WORK SYSTEM", font=head(40), fill=TEXT, anchor="mm")
    if lt > dur * 0.2:
        k.hacker(d, 230, 1080, 200, lt)
        e = bprog(lt, dur * 0.25, 0.4); key(d, 330, 960, 0.8 * e)
    arrow(d, 400, 640, 900, prog(lt, dur * 0.5, dur * 0.25))
    ktag(d, W // 2, 1230, "STOLEN LOGIN ACCESS", lt, dur * 0.6, RED, TEXT, 54)

def sc_sm_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    p = prog(lt, 0.1, dur * 0.35); d.text((W // 2, 420), f"{10 * p:.0f}+ GB", font=head(240), fill=YEL, anchor="mm")
    ktext(d, W // 2, 580, "OF OFFICE DOCUMENTS", lt, dur * 0.2, 62, TEXT)
    for i in range(5):
        doc(d, 200 + i * 170, 860, bprog(lt, dur * 0.3 + i * 0.1, 0.4) * 0.75)
    if lt > dur * 0.6:
        e = bprog(lt, dur * 0.6, 0.4)
        d.text((W // 2, 1090), "?", font=head(int(10 + 150 * e)), fill=RED, anchor="mm")
    ktext(d, W // 2, 1220, "contents still unclear", lt, dur * 0.65, 50, MUTED)

def sc_sm_lg(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "SAMSUNG: INVESTIGATING", lt, 0.05, SURF, ACC, 52)
    D8sp = P.shield
    D8sp(d, W // 2, 470, int(240 * pop(lt, 0.1)), ACC)
    ktag(d, W // 2, 720, "DAYS EARLIER", lt, dur * 0.3, SURF, TEXT, 46)
    for i, n in enumerate(["LG ELECTRONICS", "LG ENERGY SOLUTION", "LG CNS"]):
        ktag(d, W // 2, 840 + i * 110, n, lt, dur * 0.38 + i * 0.12, RED, TEXT, 44)
    ktext(d, W // 2, 1230, "Korea's government is investigating", lt, dur * 0.65, 44, TEXT)

def sc_sm_fix(d, lt, dur):
    checklist(d, lt, "THE LESSON", ["Weakest partner = way in", "Review every vendor's access", "Expect Samsung-themed scams"], col=ACC, step=0.4)


# ================= Deloitte =================
def sc_dl_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "WORK AT A BIG COMPANY?", lt, 0.05, SURF, ACC, 54)
    payslip(d, W // 2, 700, max(0.3, pop(lt, 0.15)) * 0.95, lt)
    if lt > dur * 0.45: crack(d, W // 2, 700, prog(lt, dur * 0.45, 0.4), RED, n=7, length=300)
    ktag(d, W // 2, 1180, "PAYROLL DATA = TARGET", lt, dur * 0.5, RED, TEXT, 58)

def sc_dl_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "DELOITTE CONFIRMED · DEC 11", lt, 0.05, SURF, ACC, 48)
    building(d, W // 2, 820, 420, 460, lit=YEL)
    if lt > dur * 0.35:
        k.hacker(d, 860, 760, 220, lt)
        arrow(d, 760, 640, 640, prog(lt, dur * 0.4, 0.3))
    ktag(d, W // 2, 990, "U.S. EMPLOYEE PAYROLL RECORDS", lt, dur * 0.5, RED, TEXT, 46)
    ktext(d, W // 2, 1110, "personal info of some staff", lt, dur * 0.62, 48, TEXT)

def sc_dl_time(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "PER AN EMAIL BLOOMBERG SAW", lt, 0.05, SURF, ACC, 46)
    day(d, 280, 560, "ATTACK", "SEP 21", RED, bprog(lt, 0.15, 0.4) * 0.9)
    arrow(d, 440, 640, 560, prog(lt, dur * 0.3, dur * 0.3), YEL)
    day(d, 800, 560, "STAFF TOLD", "DEC 10", YEL, bprog(lt, dur * 0.55, 0.4) * 0.9)
    ktag(d, W // 2, 900, "NEARLY 3 MONTHS LATER", lt, dur * 0.65, RED, TEXT, 56)

def sc_dl_safe(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    rows = [("No clients affected, it says", GREEN), ("Police & regulators told", GREEN), ("How many people? Not said", YEL)]
    for i, (t, col) in enumerate(rows):
        at = 0.1 + i * dur * 0.22; y = 480 + i * 190
        if card(d, 80, y - 70, 1000, y + 70, lt, at, col):
            if col == GREEN: d.line((125, y, 145, y + 22, 180, y - 22), fill=GREEN, width=10)
            else: d.text((152, y), "?", font=head(70), fill=YEL, anchor="mm")
            d.text((210, y), t, font=head(48), fill=TEXT, anchor="lm")

def sc_dl_fix(d, lt, dur):
    checklist(d, lt, "IF YOU GOT A LETTER", ["Fake HR / payroll emails?", "Never change bank via email", "Turn on bank alerts"], col=ACC, step=0.4)


# ================= US unemployment systems =================
STATES = ["KANSAS", "MARYLAND", "MISSOURI", "NEW JERSEY", "PENNSYLVANIA", "S. CAROLINA", "S. DAKOTA"]

def sc_ui_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "U.S. UNEMPLOYMENT SYSTEMS", lt, 0.05, SURF, ACC, 50)
    countup(d, W // 2, 520, 17, lt, 0.15, dur * 0.3, size=360, col=YEL, fmt="{}")
    ktext(d, W // 2, 740, "STATES HIT", lt, dur * 0.25, 80, TEXT)
    ktag(d, W // 2, 1000, "IN UNDER A WEEK", lt, dur * 0.5, RED, TEXT, 64)

def sc_ui_off(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 210, "PORTALS TAKEN OFFLINE", lt, 0.05, RED, TEXT, 54)
    for i, s in enumerate(STATES):
        at = 0.15 + i * dur * 0.08; y = 340 + i * 105
        if card(d, 140, y - 42, 940, y + 42, lt, at, RED):
            d.text((190, y), s, font=head(44), fill=TEXT, anchor="lm")
            d.rounded_rectangle((720, y - 24, 900, y + 24), 12, fill=RED); d.text((810, y), "OFFLINE", font=head(32), fill=TEXT, anchor="mm")
    ktag(d, W // 2, 1150, "PEOPLE TOLD TO CALL IN", lt, dur * 0.7, SURF, ACC, 48)

def sc_ui_signs(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "AN OFFICIAL TOLD THE AP", lt, 0.05, SURF, ACC, 48)
    if card(d, 80, 360, 1000, 620, lt, 0.2, RED):
        d.text((W // 2, 440), "CLAIMS SPIKE", font=head(64), fill=YEL, anchor="mm")
        d.text((W // 2, 540), "in the names of dead people", font=head(46), fill=TEXT, anchor="mm")
    if card(d, 80, 700, 1000, 960, lt, dur * 0.45, RED):
        d.text((W // 2, 780), "EMAIL & BANK DETAILS", font=head(60), fill=YEL, anchor="mm")
        d.text((W // 2, 880), "changed on claimants' accounts", font=head(46), fill=TEXT, anchor="mm")
    if lt > dur * 0.6: D8.coin(d, int(W // 2 + 380 * math.sin(lt * 2)), 1100, 44, YEL, "$")

def sc_ui_ai(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "REPORTS: A.I. TOOLS USED", lt, 0.05, RED, TEXT, 50)
    for i in range(3):
        x = 260 + i * 280; e = bprog(lt, 0.2 + i * 0.15, 0.4)
        if e > 0.05:
            d.rounded_rectangle((x - 100 * e, 500 - 100 * e, x + 100 * e, 500 + 100 * e), 24, fill=SURF, outline=ACC, width=5)
            if e > 0.8:
                d.text((x, 470), "A.I.", font=head(60), fill=ACC, anchor="mm"); d.text((x, 540), "AGENT", font=head(36), fill=TEXT, anchor="mm")
    ktag(d, W // 2, 760, "CISA WARNED NOV 30", lt, dur * 0.35, SURF, ACC, 50)
    ktext(d, W // 2, 880, "A.I. is speeding up attacks", lt, dur * 0.45, 50, TEXT)
    ktag(d, W // 2, 1060, "WHO'S BEHIND IT? NOT SAID", lt, dur * 0.65, YEL, DARK, 48)

def sc_ui_fix(d, lt, dur):
    checklist(d, lt, "ON ANY GOVT PORTAL", ["Log in on the official site", "Check your bank details", "Turn on two-step login"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "sm": {"slug": "25_samsung_files_leaked_via_partner", "segments": [
  S("sm_hook", "Samsung has reportedly lost thousands of internal files. And the hackers didn't even break into Samsung.", impact="0.75"),
  S("sm_how", "South Korean media report the hackers first broke into a cloud partner, stole its login access, and used it to enter Samsung's cloud work system."),
  S("sm_what", "More than ten gigabytes of office documents and work files reportedly leaked. What's in them is still unclear.",
    "More than 10 GB of office documents and work files reportedly leaked. What's in them is still unclear.", impact="0.3"),
  S("sm_lg", "Samsung says it is investigating. Days earlier, a similar cloud intrusion hit L.G. companies, and Korea's government is investigating that one.",
    "Samsung says it is investigating. Days earlier, a similar cloud intrusion hit LG companies, and Korea's government is investigating that one."),
  S("sm_fix", "The lesson: you're only as safe as your weakest partner. Companies, review every vendor's access. And everyone, expect Samsung themed scam messages.",
    "The lesson: you're only as safe as your weakest partner. Companies, review every vendor's access. And everyone, expect Samsung-themed scam messages."),
  OUT]},
 "dl": {"slug": "26_deloitte_payroll_breach", "segments": [
  S("dl_hook", "Work at a big company? Your payroll data is a hacker's target. Deloitte just found out.", impact="0.8"),
  S("dl_what", "Deloitte confirmed that hackers got into internal data linked to its U.S. employees' payroll records, exposing personal information of some staff.",
    "Deloitte confirmed that hackers got into internal data linked to its US employees' payroll records, exposing personal information of some staff."),
  S("dl_time", "Bloomberg reports the attack happened on September 21st. Staff were told on December 10th, nearly three months later.",
    "Bloomberg reports the attack happened on September 21. Staff were told on December 10, nearly 3 months later.", impact="0.75"),
  S("dl_safe", "Deloitte says no clients were affected, and police and regulators have been told. It hasn't said how many people were hit."),
  S("dl_fix", "If you get a breach letter like this, watch for fake H.R. or payroll emails, never change bank details from an email, and turn on bank alerts.",
    "If you get a breach letter like this, watch for fake HR or payroll emails, never change bank details from an email, and turn on bank alerts."),
  OUT]},
 "ui": {"slug": "27_us_unemployment_systems_attacked", "segments": [
  S("ui_hook", "Cyberattacks hit unemployment systems in at least seventeen U.S. states, in under a week.",
    "Cyberattacks hit unemployment systems in at least 17 US states, in under a week.", impact="0.7"),
  S("ui_off", "Seven states took their portals offline, including Maryland, New Jersey and Pennsylvania. People were told to call in instead."),
  S("ui_signs", "An official told the A.P. there was a spike in claims filed in the names of dead people, and unusual changes to claimants' email and bank details.",
    "An official told the AP there was a spike in claims filed in the names of dead people, and unusual changes to claimants' email and bank details."),
  S("ui_ai", "Reports say A.I. tools were used, and Sisa warned on November 30th that hackers are using A.I. to speed up attacks. Who's behind it hasn't been said.",
    "Reports say AI tools were used, and CISA warned on November 30 that hackers are using AI to speed up attacks. Who's behind it hasn't been said."),
  S("ui_fix", "Use any government benefits portal? Log in only on the official site, check your bank details haven't changed, and turn on two step login.",
    "Use any government benefits portal? Log in only on the official site, check your bank details haven't changed, and turn on two-step login."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
