# 2026-12-10 reels: HashiCorp breach, NemesIIS exploited a day after patch, India I4C warning on AI-agent bank fraud.
# Upgraded look: Mixkit B-roll with Ken Burns push-in, glitch cuts, vignette and grain (render4).
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from render import tts, ease_out, ease_back, SR

W = k.W
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label
pop, tag, stamp, chip, padlock, shield, card_list = P.pop, P.tag, P.stamp, P.chip, P.padlock, P.shield, P.card_list
prog, stamp_at, box = T.prog, T.stamp_at, T.box


def _btag(text, col, fg, y=300, size=64):
    def f(d, lt, dur):
        if lt > 0.15: tag(d, W // 2, y, text, col, fg, size)
    return f


def bot(d, cx, cy, s, col=ACC, eye=RED):
    s = max(0.3, s)
    w, h = int(150 * s), int(120 * s)
    d.line((cx, cy - h // 2 - int(40 * s), cx, cy - h // 2), fill=col, width=max(3, int(6 * s)))
    d.ellipse((cx - int(12 * s), cy - h // 2 - int(56 * s), cx + int(12 * s), cy - h // 2 - int(32 * s)), fill=eye)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), int(24 * s), fill=SURF, outline=col, width=max(3, int(6 * s)))
    for ex in (-1, 1):
        d.ellipse((cx + ex * int(36 * s) - int(14 * s), cy - int(14 * s), cx + ex * int(36 * s) + int(14 * s), cy + int(14 * s)), fill=eye)


def arrow(d, x0, y0, x1, y1, col, p=1.0, width=10):
    x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p
    d.line((x0, y0, x, y), fill=col, width=width)
    if p > 0.95:
        a = math.atan2(y1 - y0, x1 - x0)
        for da in (2.6, -2.6):
            d.line((x1, y1, x1 + 34 * math.cos(a + da), y1 + 34 * math.sin(a + da)), fill=col, width=width)


def cloud(d, cx, cy, s, col=SURF, out=ACC):
    for dx, dy, r in ((-110, 20, 90), (0, -30, 120), (110, 20, 90)):
        d.ellipse((cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s), fill=col, outline=out, width=6)
    d.rectangle((cx - 200 * s, cy + 20 * s, cx + 200 * s, cy + 110 * s), fill=col)
    d.line((cx - 200 * s, cy + 110 * s, cx + 200 * s, cy + 110 * s), fill=out, width=6)


def counter(d, y, n, label, col=YEL, size=200):
    d.text((W // 2, y), n, font=head(size), fill=col, anchor="mm")
    d.text((W // 2, y + size * 0.75), label, font=head(60), fill=TEXT, anchor="mm")


# ---------- HashiCorp ----------
sc_bh_hook = _btag("TERRAFORM + VAULT USERS", YEL, DARK, size=56)

def sc_h_bots(d, lt, dur):
    tag(d, W // 2, 230, "DEC 5 · GITHUB", SURF, ACC, 46)
    for i in range(2): bot(d, 300 + 480 * i, 480, pop(lt, 0.1 + 0.2 * i), col=RED)
    for i in range(6):
        if lt > 0.9 + i * 0.18:
            x = 170 + (i % 3) * 370; y = 800 + (i // 3) * 200
            box(d, x - 150, y - 60, x + 150, y + 60, fill=SURF, sh=RED)
            d.text((x, y), "repo", font=mono(40), fill=TEXT, anchor="mm")
    if lt > dur * 0.6: d.text((W // 2, 1150), "12 repos hit", font=head(64), fill=RED, anchor="mm")

def sc_h_keys(d, lt, dur):
    tag(d, W // 2, 230, "BUILD SYSTEM", SURF, ACC, 46)
    box(d, 240, 380, 840, 640, fill=SURF)
    d.text((W // 2, 510), "CI / CD", font=head(90), fill=TEXT, anchor="mm")
    p = prog(lt, 0.4, 1.0)
    k.key(d, int(W // 2 + 300 * p), int(760 + 60 * math.sin(p * 3)), "KEY", True)
    if lt > dur * 0.55:
        shield(d, W // 2, 1010, int(150 * pop(lt, dur * 0.55)), col=GREEN)
        d.text((W // 2, 1170), "No tampered releases found", font=head(50), fill=GREEN, anchor="mm")

def sc_h_cloud(d, lt, dur):
    tag(d, W // 2, 230, "DEC 9 · HCP TERRAFORM", SURF, ACC, 46)
    cloud(d, W // 2, 620, max(0.3, pop(lt, 0.05)))
    if lt > 0.5: bot(d, W // 2, 620, 0.7, col=RED)
    stamp_at(d, lt, dur * 0.55, "SUSPENDED", RED, y=950, size=100)

def sc_h_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "DO THIS NOW", ["Pin your versions", "Keep your lock files", "Pause auto-upgrades", "Check your logs"], lt, 0.1, ACC)


# ---------- NemesIIS ----------
sc_bn_hook = _btag("PATCHED TUESDAY. HACKED WEDNESDAY.", RED, TEXT, size=46)

def day(d, cx, cy, top, num, col, s):
    s = max(0.3, s); w, h = int(300 * s), int(330 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=TEXT, sh=col)
    d.rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + int(80 * s)), fill=col)
    d.text((cx, cy - h // 2 + int(40 * s)), top, font=head(int(44 * s)), fill=DARK if col == YEL else TEXT, anchor="mm")
    d.text((cx, cy + int(40 * s)), num, font=head(int(150 * s)), fill=DARK, anchor="mm")

def sc_n_cal(d, lt, dur):
    tag(d, W // 2, 230, ".NET FRAMEWORK", SURF, ACC, 50)
    day(d, 300, 620, "DEC", "8", GREEN, pop(lt, 0.1))
    if lt > 0.3: d.text((300, 840), "FIX OUT", font=head(48), fill=GREEN, anchor="mm")
    if lt > dur * 0.45:
        arrow(d, 470, 620, 610, 620, YEL, prog(lt, dur * 0.45, 0.3))
        day(d, 780, 620, "DEC", "9", RED, pop(lt, dur * 0.55))
        if lt > dur * 0.6: d.text((780, 840), "ATTACKS", font=head(48), fill=RED, anchor="mm")

def sc_n_req(d, lt, dur):
    tag(d, W // 2, 230, "ONE REQUEST · NO PASSWORD", RED, TEXT, 46)
    k.hacker(d, 250, 640, 1.0, lt)
    k.server(d, 830, 640, 170, 1.0 if lt > dur * 0.5 else 0.0)
    arrow(d, 400, 640, 700, 640, RED, prog(lt, 0.3, 0.6))
    if lt > dur * 0.55: d.text((W // 2, 960), "runs code on the server", font=head(58), fill=TEXT, anchor="mm")
    if lt > dur * 0.7: d.text((W // 2, 1050), "IIS + classic ASP.NET", font=mono(40), fill=MUTED, anchor="mm")

def sc_n_count(d, lt, dur):
    n = int(1579 * prog(lt, 0.15, dur * 0.5))
    counter(d, 560, f"{n:,}+", "SERVERS HIT IN A DAY")
    if lt > dur * 0.6: d.text((W // 2, 900), "seen by Huntress", font=mono(38), fill=MUTED, anchor="mm")

def sc_n_ai(d, lt, dur):
    tag(d, W // 2, 230, "WHO FOUND IT", SURF, ACC, 46)
    chip(d, W // 2, 560, int(230 * pop(lt, 0.1)), lt)
    d.text((W // 2, 800), "Searchlight Cyber + OpenAI", font=head(54), fill=TEXT, anchor="mm")
    if lt > dur * 0.5: tag(d, W // 2, 960, "CISA: EXPLOITED", RED, TEXT, 54)

sc_bn_fix = _btag("PATCH + RESTART TONIGHT", YEL, DARK, size=58)


# ---------- India I4C ----------
sc_bi_hook = _btag("INDIA · BANK ALERT", YEL, DARK)

def sc_i_alert(d, lt, dur):
    tag(d, W // 2, 230, "I4C · HOME MINISTRY", SURF, ACC, 50)
    for i, n in enumerate(["BANKS", "NBFCs", "FINTECH APPS"]):
        if lt > 0.3 + i * 0.35: tag(d, W // 2, 470 + i * 170, n, RED, TEXT, 70)
    if lt > dur * 0.7: d.text((W // 2, 1030), "warned about A.I. agent attacks", font=head(50), fill=TEXT, anchor="mm")

def sc_i_speed(d, lt, dur):
    bot(d, 300, 560, pop(lt, 0.05) * 1.6, col=ACC, eye=RED)
    for i in range(10):
        p = (lt * 1.6 + i / 10) % 1
        x = int(470 + 520 * p); y = int(420 + (i % 5) * 70)
        d.rounded_rectangle((x - 70, y - 26, x + 70, y + 26), 12, fill=RED)
        d.text((x, y), "Rs", font=head(34), fill=TEXT, anchor="mm")
    if lt > dur * 0.45: d.text((W // 2, 900), "HUGE VOLUMES OF", font=head(70), fill=TEXT, anchor="mm")
    if lt > dur * 0.55: d.text((W // 2, 990), "PAYMENTS IN SECONDS", font=head(70), fill=YEL, anchor="mm")

def sc_i_haryana(d, lt, dur):
    tag(d, W // 2, 230, "HARYANA · PANCHAYATS DEPT", SURF, ACC, 44)
    n = 100.86 * prog(lt, 0.15, dur * 0.4)
    counter(d, 520, f"Rs {int(n)}+ cr" if n >= 100 else f"Rs {int(n)} cr", "LOST TO CYBER FRAUD", col=RED, size=150)
    if lt > dur * 0.55: d.text((W // 2, 880), "1,827 transactions · 523 bank accounts", font=head(44), fill=TEXT, anchor="mm")

sc_bi_report = _btag("REPORT WITHIN 6 HOURS", YEL, DARK)

def sc_i_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "PROTECT YOURSELF", ["Turn on transaction alerts", "Set a UPI daily limit", "Never share an OTP", "Not even with 'the bank'"], lt, 0.1, ACC)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bh_hook": ("1728.mp4", 0.0, 0.5), "bn_hook": ("50812.mp4", 0.5, 0.5), "bn_fix": ("39854.mp4", 1.0, 0.5),
         "bi_hook": ("18264.mp4", 0.5, 0.45), "bi_report": ("40701.mp4", 0.0, 0.5)}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    if scene in BROLL: s["broll"], s["broll_start"], s["broll_x"] = BROLL[scene]
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "hc": {"slug": "11_hashicorp_terraform_breach", "segments": [
  S("bh_hook", "Use Terraform or Vault? Pause your auto-updates today."),
  S("h_bots", "On December 5th, attackers used two HashiCorp bot accounts to push secret-stealing code to twelve of its GitHub repos.",
    "On December 5th, attackers used two HashiCorp bot accounts to push secret-stealing code to 12 of its GitHub repos."),
  S("h_keys", "Researchers say credentials left its build system. HashiCorp says it found no tampered releases."),
  S("h_cloud", "Then on December 9th, it found unauthorised access inside H.C.P. Terraform, its cloud service, and suspended it.",
    "Then on December 9th, it found unauthorised access inside HCP Terraform, its cloud service, and suspended it.", impact="0.75"),
  S("h_fix", "So pin your versions, keep your lock files, pause auto-upgrades, and check your logs."),
  OUT]},
 "nem": {"slug": "12_nemesiis_patched_tuesday_hacked_wednesday", "segments": [
  S("bn_hook", "Patched on Tuesday. Hacked on Wednesday.", impact="0.6"),
  S("n_cal", "Microsoft fixed a critical dot NET Framework flaw on December 8th. Attacks started the very next day.",
    "Microsoft fixed a critical .NET Framework flaw on December 8th. Attacks started the very next day."),
  S("n_req", "With one request and no password, attackers can run code on Windows web servers running classic A.S.P. dot NET.",
    "With one request and no password, attackers can run code on Windows web servers running classic ASP.NET."),
  S("n_count", "Huntress says more than fifteen hundred servers were hit in a day.",
    "Huntress says more than 1,500 servers were hit in a day."),
  S("n_ai", "It was reported by Searchlight Cyber and OpenAI. And Sisa lists it as exploited.",
    "It was reported by Searchlight Cyber and OpenAI. And CISA lists it as exploited."),
  S("bn_fix", "Install the December dot NET update, and restart. Tonight, not next week.",
    "Install the December .NET update, and restart. Tonight, not next week."),
  OUT]},
 "in": {"slug": "13_india_ai_agent_bank_fraud_warning", "segments": [
  S("bi_hook", "India just warned its banks. Hackers are using A.I. agents.",
    "India just warned its banks. Hackers are using AI agents."),
  S("i_alert", "The Home Ministry's cybercrime centre, I four C, alerted banks, N.B.F.Cs and fintech apps.",
    "The Home Ministry's cybercrime centre, I4C, alerted banks, NBFCs and fintech apps."),
  S("i_speed", "It says A.I. agents can push huge numbers of unauthorised payments within seconds.",
    "It says AI agents can push huge numbers of unauthorised payments within seconds."),
  S("i_haryana", "And losses are real. Haryana's Panchayats Department lost over 100 crore rupees to cyber fraud.",
    "And losses are real. Haryana's Panchayats Department lost over ₹100 crore to cyber fraud.", impact="0.55"),
  S("bi_report", "Banks are now told to report incidents within six hours.",
    "Banks are now told to report incidents within 6 hours."),
  S("i_fix", "For you: turn on transaction alerts, set a U.P.I. limit, and never share an O.T.P. Not even with the bank.",
    "For you: turn on transaction alerts, set a UPI limit, and never share an OTP. Not even with the bank."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
