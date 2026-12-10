# 2026-12-11 reels: Nestle confirms breach, FBI jobs-portal hack hit 100,000+ people, "quantum upgrade" crypto scams.
# Same look as Dec 10 (render4: B-roll Ken Burns, glitch cuts, vignette, grain).
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import render_dec8 as D8
import platform_cfg as PF
from render import tts, ease_out, ease_back, SR

W = k.W
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label
pop, tag, stamp, chip, padlock, shield, card_list = P.pop, P.tag, P.stamp, P.chip, P.padlock, P.shield, P.card_list
prog, stamp_at, box, iphone = T.prog, T.stamp_at, T.box, T.iphone
coin, person = D8.coin, D8.person


def _btag(text, col, fg, y=300, size=64):
    def f(d, lt, dur):
        if lt > 0.15: tag(d, W // 2, y, text, col, fg, size)
    return f


def counter(d, y, n, label, col=YEL, size=200):
    d.text((W // 2, y), n, font=head(size), fill=col, anchor="mm")
    d.text((W // 2, y + size * 0.75), label, font=head(60), fill=TEXT, anchor="mm")


def arrow(d, x0, y0, x1, y1, col, p=1.0, width=10):
    x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p
    d.line((x0, y0, x, y), fill=col, width=width)
    if p > 0.95:
        a = math.atan2(y1 - y0, x1 - x0)
        for da in (2.6, -2.6):
            d.line((x1, y1, x1 + 34 * math.cos(a + da), y1 + 34 * math.sin(a + da)), fill=col, width=width)


def day(d, cx, cy, top, num, col, s):
    s = max(0.3, s); w, h = int(300 * s), int(330 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=TEXT, sh=col)
    d.rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + int(80 * s)), fill=col)
    d.text((cx, cy - h // 2 + int(40 * s)), top, font=head(int(44 * s)), fill=DARK if col == YEL else TEXT, anchor="mm")
    d.text((cx, cy + int(40 * s)), num, font=head(int(100 * s)), fill=DARK, anchor="mm")


# ---------- Nestle ----------
sc_bne_hook = _btag("NESTLE CONFIRMS HACK", RED, TEXT)

def sc_ne_confirm(d, lt, dur):
    tag(d, W // 2, 230, "DEC 10 · OFFICIAL STATEMENT", SURF, ACC, 44)
    card_list(d, 70, 360, 940, "DATA ACCESSED", ["Employee info", "Certain consumer data", "Partner data"], lt, 0.15, RED)

def sc_ne_claim(d, lt, dur):
    tag(d, W // 2, 230, "EMPERADOR GANG CLAIMS", RED, TEXT, 50)
    n = int(80 * prog(lt, 0.15, dur * 0.35))
    counter(d, 520, f"${n}M", "RANSOM DEMAND", col=YEL)
    if lt > dur * 0.4: d.text((W // 2, 830), "51 GB · 360,000 files", font=head(56), fill=TEXT, anchor="mm")
    stamp_at(d, lt, dur * 0.6, "CLAIM ONLY", YEL, y=1020, size=90)

def sc_ne_cabal(d, lt, dur):
    tag(d, W // 2, 230, "2ND GROUP: THE CABAL", RED, TEXT, 50)
    n = int(987400 * prog(lt, 0.15, dur * 0.45))
    counter(d, 520, f"{n:,}", "STAFF RECORDS POSTED", col=RED, size=170)
    if lt > dur * 0.55: d.text((W // 2, 840), "what it says it leaked", font=mono(40), fill=MUTED, anchor="mm")

def sc_ne_ops(d, lt, dur):
    shield(d, W // 2, 520, int(170 * pop(lt, 0.1)), col=GREEN)
    if lt > dur * 0.25: d.text((W // 2, 760), "CONTAINED", font=head(90), fill=GREEN, anchor="mm")
    if lt > dur * 0.4: d.text((W // 2, 860), "business running normally", font=head(50), fill=TEXT, anchor="mm")
    if lt > dur * 0.65: tag(d, W // 2, 1000, "HOW MANY HIT? NOT SAID", YEL, DARK, 50)

sc_bne_fix = _btag("LOGIN OR PAYMENT ASK? STOP.", YEL, DARK, size=56)


# ---------- FBI ----------
sc_bfb_hook = _btag("THE FBI GOT HACKED", RED, TEXT)

def sc_fb_count(d, lt, dur):
    tag(d, W // 2, 230, "FBI REPORT TO CONGRESS", SURF, ACC, 46)
    n = int(100000 * prog(lt, 0.1, dur * 0.4))
    counter(d, 520, f"{n:,}+", "PEOPLE EXPOSED", col=YEL, size=180)
    if lt > dur * 0.55: tag(d, W // 2, 900, "LIKELY MUCH HIGHER", RED, TEXT, 56)

def sc_fb_who(d, lt, dur):
    tag(d, W // 2, 230, "CLEARANCE FILES ON", SURF, ACC, 50)
    for i, n in enumerate(["WHITE HOUSE STAFF", "FEDERAL JUDGES", "CONGRESS STAFF"]):
        if lt > 0.25 + i * 0.45: tag(d, W // 2, 450 + i * 170, n, RED, TEXT, 66)
    if lt > dur * 0.75: d.text((W // 2, 1000), "per a lawmaker's letter", font=mono(40), fill=MUTED, anchor="mm")

def sc_fb_how(d, lt, dur):
    tag(d, W // 2, 230, "SEPT · FBI JOBS PORTAL", SURF, ACC, 46)
    k.hacker(d, 250, 560, 300, lt)
    d.text((250, 830), "ShinyHunters", font=head(46), fill=RED, anchor="mm")
    k.server(d, 830, 590, 300, 1.0 if lt > dur * 0.5 else 0.0)
    d.text((830, 830), "contractor platform", font=head(42), fill=TEXT, anchor="mm")
    arrow(d, 400, 600, 700, 600, RED, prog(lt, 0.3, 0.6))
    stamp_at(d, lt, dur * 0.55, "MISSED UPDATE", YEL, y=1010, size=90)

def sc_fb_june(d, lt, dur):
    tag(d, W // 2, 230, "THE FIX WAS OUT SINCE", SURF, ACC, 46)
    day(d, 300, 620, "JUNE", "FIX", GREEN, pop(lt, 0.1))
    if lt > dur * 0.4:
        arrow(d, 470, 620, 610, 620, YEL, prog(lt, dur * 0.4, 0.3))
        day(d, 780, 620, "SEPT", "HACK", RED, pop(lt, dur * 0.5))
    if lt > dur * 0.7: d.text((W // 2, 900), "per the lawmaker's letter", font=mono(40), fill=MUTED, anchor="mm")

def sc_fb_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "ASK YOUR VENDORS", ["How fast do you patch?", "Who can reach our data?", "Will you tell us fast?"], lt, 0.1, ACC)


# ---------- Quantum upgrade scam ----------
sc_bqs_hook = _btag("'QUANTUM UPGRADE' = SCAM", RED, TEXT, size=60)

def vault(d, cx, cy, s, label, col):
    s = max(0.3, s); w, h = int(260 * s), int(260 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=SURF, sh=col)
    d.ellipse((cx - int(70 * s), cy - int(70 * s), cx + int(70 * s), cy + int(70 * s)), outline=col, width=max(3, int(10 * s)))
    d.text((cx, cy + h // 2 + 50), label, font=head(44), fill=TEXT, anchor="mm")

def sc_qs_why(d, lt, dur):
    tag(d, W // 2, 230, "DEC 2 · NSA QUANTUM WARNING", SURF, ACC, 44)
    vault(d, 260, 620, pop(lt, 0.1), "OLD WALLET", MUTED)
    vault(d, 820, 620, pop(lt, 0.25), "NEW WALLET", GREEN)
    for i in range(3):
        p = (lt * 0.9 + i / 3) % 1
        if lt > 0.4: coin(d, int(400 + 280 * p), 600 + int(30 * math.sin(p * 6)), 36, YEL, "B")
    if lt > dur * 0.55: tag(d, W // 2, 960, "BINANCE · UPBIT", YEL, DARK, 60)

def sc_qs_fake(d, lt, dur):
    x0, y0, x1, y1 = iphone(d, W // 2, 680, pop(lt, 0.05) * 1.4)
    if lt > 0.35:
        d.rounded_rectangle((x0 + 20, y0 + 40, x1 - 20, y0 + 320), 26, fill=TEXT)
        for j, line in enumerate(["URGENT: move your", "coins to a quantum-", "safe wallet in 24h"]):
            d.text((x0 + 44, y0 + 90 + j * 70), line, font=body(36, 700), fill=DARK, anchor="lm")
    stamp_at(d, lt, dur * 0.55, "FAKE", RED, y=1000, size=170)

def sc_qs_asks(d, lt, dur):
    card_list(d, 70, 220, 940, "THEY PUSH YOU TO", ["Share your recovery phrase", "Send coins 'to safety'", "Install a remote app", "Scan a QR code"], lt, 0.1, RED)

def sc_qs_truth(d, lt, dur):
    shield(d, W // 2, 500, int(170 * pop(lt, 0.1)), col=GREEN)
    if lt > dur * 0.25: d.text((W // 2, 740), "NO ACTION NEEDED", font=head(84), fill=GREEN, anchor="mm")
    if lt > dur * 0.5: d.text((W // 2, 850), "Binance never asks: funds, phrase, keys", font=head(48), fill=TEXT, anchor="mm")

def sc_qs_fact(d, lt, dur):
    padlock(d, W // 2, 560, int(320 * pop(lt, 0.1)), col=ACC)
    if lt > dur * 0.35: d.text((W // 2, 850), "NO PUBLIC PROOF", font=head(80), fill=YEL, anchor="mm")
    if lt > dur * 0.5: d.text((W // 2, 950), "quantum breaks bitcoin today", font=head(52), fill=TEXT, anchor="mm")

def sc_qs_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "DO THIS", ["Never share your seed phrase", "Ignore 'deadline' messages", "Check only the official app"], lt, 0.1, ACC)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bne_hook": ("41121.mp4", 0.5, 0.5), "bne_fix": ("1787.mp4", 1.0, 0.55),
         "bfb_hook": ("31378.mp4", 0.5, 0.5),
         "bqs_hook": ("4915.mp4", 2.0, 0.5)}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    if scene in BROLL: s["broll"], s["broll_start"], s["broll_x"] = BROLL[scene]
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "ne": {"slug": "14_nestle_confirms_cyberattack", "segments": [
  S("bne_hook", "The company behind KitKat, Maggi and Nespresso just confirmed a cyberattack.", impact="0.75"),
  S("ne_confirm", "On December 10th, Nestle said an outsider accessed some company data. Employee info, plus certain consumer and partner data.",
    "On December 10th, Nestlé said an outsider accessed some company data. Employee info, plus certain consumer and partner data."),
  S("ne_claim", "A ransomware gang called Emperador claims it took 51 gigabytes and wants 80 million dollars in crypto. Nestle hasn't mentioned any ransom.",
    "A ransomware gang called Emperador claims it took 51 GB and wants $80 million in crypto. Nestlé hasn't mentioned any ransom."),
  S("ne_cabal", "A second group, The Cabal, posted what it says are nearly a million staff records."),
  S("ne_ops", "Nestle says it's contained and business is running normally. It hasn't said how many people are affected.",
    "Nestlé says it's contained and business is running normally. It hasn't said how many people are affected."),
  S("bne_fix", "So if a Nestle or Nespresso message asks for your login or payment details, don't click. Open the official app yourself.",
    "So if a Nestlé or Nespresso message asks for your login or payment details, don't click. Open the official app yourself."),
  OUT]},
 "fbi": {"slug": "15_fbi_jobs_portal_hack_100k", "segments": [
  S("bfb_hook", "Hackers stole data on over 100,000 people. From the F.B.I.",
    "Hackers stole data on over 100,000 people. From the FBI.", impact="0.7"),
  S("fb_count", "The F.B.I. told Congress its September jobs portal hack exposed at least 100,000 people. And the real number is likely much higher.",
    "The FBI told Congress its September jobs portal hack exposed at least 100,000 people. And the real number is likely much higher."),
  S("fb_who", "A lawmaker's letter says that includes security clearance files on White House staff, federal judges and congressional staff."),
  S("fb_how", "The gang ShinyHunters claimed it. The F.B.I. says the hole was a contractor-run platform that missed a security update.",
    "The gang ShinyHunters claimed it. The FBI says the hole was a contractor-run platform that missed a security update."),
  S("fb_june", "The letter says the fix had been out since June."),
  S("fb_fix", "Lesson for every business: your data is only as safe as your vendor's patching. Ask them how fast they update."),
  OUT]},
 "qs": {"slug": "16_quantum_upgrade_crypto_scam", "segments": [
  S("bqs_hook", "Got a message saying your crypto needs a quantum upgrade? It's a scam.", impact="0.8"),
  S("qs_why", "After an N.S.A. warning on quantum computers, exchanges like Binance and Up bit moved their own bitcoin to new cold wallets.",
    "After an NSA warning on quantum computers, exchanges like Binance and Upbit moved their own bitcoin to new cold wallets."),
  S("qs_fake", "Scammers are copying it. Fake messages say move your coins to a quantum-safe wallet, before a deadline."),
  S("qs_asks", "They push links, Q.R. codes, remote-access apps, and ask for your recovery phrase.",
    "They push links, QR codes, remote-access apps, and ask for your recovery phrase."),
  S("qs_truth", "Both exchanges say customers don't need to do anything. Binance says it will never ask for your funds, recovery phrase or private keys."),
  S("qs_fact", "Binance also says there's no public evidence a quantum computer can break bitcoin today."),
  S("qs_fix", "So never share your seed phrase, ignore deadline messages, and check only in the official app."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
