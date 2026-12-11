# 2026-12-11 (4th batch): Changi Airport passport data stolen, I4C APK fraud bust (49 arrested), AI voice-clone scam in Ludhiana.
# Same upgraded motion as batch 3 (fx.py).
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import render_dec8 as D8
import platform_cfg as PF
import fx
from fx import A, ktext, ktag, wipe, pulse, radar, crack, countup, netfield, prog, bprog
from render import tts, SR
from render_dec11c import broll_tags, card, checklist

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono = k.head, k.body, k.mono
pop, shield, padlock = P.pop, P.shield, P.padlock
box, iphone = T.box, T.iphone


def plane(d, x, y, s, col=TEXT):
    pts = [(x + 120 * s, y), (x - 90 * s, y - 18 * s), (x - 120 * s, y), (x - 90 * s, y + 18 * s)]
    d.polygon(pts, fill=col)
    d.polygon([(x + 10 * s, y - 8 * s), (x - 40 * s, y - 95 * s), (x - 70 * s, y - 95 * s), (x - 30 * s, y - 8 * s)], fill=col)
    d.polygon([(x + 10 * s, y + 8 * s), (x - 40 * s, y + 95 * s), (x - 70 * s, y + 95 * s), (x - 30 * s, y + 8 * s)], fill=col)
    d.polygon([(x - 95 * s, y - 5 * s), (x - 125 * s, y - 45 * s), (x - 140 * s, y - 45 * s), (x - 120 * s, y)], fill=col)

def passport(d, cx, cy, s, lt, col=(40, 70, 120)):
    if s <= 0.05: return
    w, h = int(300 * s), int(420 * s)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), int(24 * s), fill=col, outline=YEL, width=max(2, int(5 * s)))
    r = int(70 * s); d.ellipse((cx - r, cy - r - int(40 * s), cx + r, cy + r - int(40 * s)), outline=YEL, width=max(2, int(6 * s)))
    d.text((cx, cy + int(110 * s)), "PASSPORT", font=head(max(10, int(40 * s))), fill=YEL, anchor="mm")

def cloud(d, cx, cy, s, col=ACC):
    for dx, dy, r in ((-90, 20, 80), (0, -20, 110), (100, 20, 80), (0, 40, 90)):
        d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=A(SURF, 255), outline=A(col, 255), width=6)
    d.rectangle((cx - 170 * s, cy + 30 * s, cx + 170 * s, cy + 110 * s), fill=SURF)

def wave(d, cx, cy, w, lt, col=ACC, n=34, amp=150):
    bw = w / n
    for i in range(n):
        a = abs(math.sin(lt * 7 + i * 0.55)) * (0.35 + 0.65 * abs(math.sin(i * 0.31 + lt * 1.3)))
        h = 12 + amp * a; x = cx - w / 2 + i * bw
        d.rounded_rectangle((x + 3, cy - h / 2, x + bw - 3, cy + h / 2), 6, fill=col)


# ================= Changi =================
def sc_cg_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5)
    x = -200 + (W + 400) * prog(lt, 0.0, dur * 0.9)
    for i in range(8):
        d.ellipse((x - 140 - i * 40 - 6, 520 - 6, x - 140 - i * 40 + 6, 520 + 6), fill=A(TEXT, 200 - i * 24))
    plane(d, x, 520, 1.2)
    passport(d, W // 2, 900, bprog(lt, 0.5, 0.45), lt)
    ktag(d, W // 2, 260, "CHANGI AIRPORT · SINGAPORE", lt, 0.1, SURF, ACC, 46)
    ktag(d, W // 2, 1230, "PASSPORT DATA STOLEN", lt, dur * 0.55, RED, TEXT, 58)

def sc_cg_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 230, "CHANGI AIRPORT GROUP CONFIRMED", lt, 0.05, SURF, ACC, 44)
    s = max(0.3, pop(lt, 0.1)); cloud(d, W // 2, 560, s * 1.4)
    if lt > dur * 0.35: crack(d, W // 2, 560, prog(lt, dur * 0.35, 0.4), RED, n=7, length=220)
    D11day = __import__("render_dec11").day
    if lt > dur * 0.5: D11day(d, W // 2, 960, "DETECTED", "DEC 6", RED, bprog(lt, dur * 0.5, 0.4) * 0.9)

def sc_cg_data(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    p = prog(lt, 0.15, dur * 0.3); d.text((W // 2, 420), f"{1.7 * p:.1f}M", font=head(250), fill=YEL, anchor="mm")
    ktext(d, W // 2, 580, "PASSENGERS", lt, dur * 0.2, 64, TEXT)
    passport(d, 330, 880, bprog(lt, dur * 0.4, 0.4) * 0.8, lt)
    for i, t in enumerate(["Flight booking data", "Passport information"]):
        at = dur * (0.45 + i * 0.12); y = 820 + i * 140
        if card(d, 520, y - 55, 1010, y + 55, lt, at, RED): d.text((550, y), t, font=head(42), fill=TEXT, anchor="lm")

def sc_cg_safe(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    for i, t in enumerate(["No card or bank details taken", "Flights running normally", "Reported to authorities"]):
        at = 0.1 + i * dur * 0.22; y = 480 + i * 190
        if card(d, 80, y - 70, 1000, y + 70, lt, at, GREEN):
            d.line((125, y, 145, y + 22, 180, y - 22), fill=GREEN, width=10); d.text((210, y), t, font=head(48), fill=TEXT, anchor="lm")

sc_bcg_fix = broll_tags(("\"FROM YOUR AIRLINE\"?", SURF, ACC, 300, 0.1, 56), ("DON'T CLICK. CALL THEM.", RED, TEXT, 430, 0.45, 60))


# ================= I4C APK bust =================
sc_bap_hook = broll_tags(("A \"GOVT APP\" LINK?", SURF, ACC, 300, 0.1, 58), ("IT COULD EMPTY YOUR BANK", RED, TEXT, 430, 0.45, 56))

def sc_ap_bust(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 220, "I4C + STATE POLICE · DEC 1-3", lt, 0.05, SURF, ACC, 44)
    countup(d, W // 2, 440, 49, lt, 0.15, dur * 0.25, size=260, col=YEL, fmt="{}")
    ktext(d, W // 2, 600, "ARRESTED (ALLEGED)", lt, dur * 0.2, 60, TEXT)
    states = ["JHARKHAND", "RAJASTHAN", "BIHAR", "UP", "DELHI", "KARNATAKA", "W. BENGAL", "GUJARAT"]
    for i, s in enumerate(states):
        ktag(d, 200 + (i % 3) * 340, 760 + (i // 3) * 120, s, lt, dur * 0.35 + i * 0.08, SURF, TEXT, 38)

def app_icon(d, x, y, label, col, lt, at):
    e = bprog(lt, at, 0.35)
    if e <= 0.02: return
    s = 120 * e; d.rounded_rectangle((x - s / 2, y - s / 2, x + s / 2, y + s / 2), int(28 * e), fill=col)
    if e > 0.8: d.text((x, y + 95), label, font=head(32), fill=TEXT, anchor="mm")

def sc_ap_how(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "FAKE .APK APPS POSING AS", lt, 0.05, SURF, ACC, 46)
    labels = [("GOVT SERVICE", ACC), ("WELFARE SCHEME", GREEN), ("BILL PAYMENT", YEL), ("\"UPDATE\"", RED)]
    for i, (lab, col) in enumerate(labels):
        app_icon(d, 290 + (i % 2) * 500, 480 + (i // 2) * 330, lab, col, lt, 0.2 + i * 0.25)
    if lt > dur * 0.6:
        e = bprog(lt, dur * 0.6, 0.4)
        d.rounded_rectangle((W // 2 - 360 * e, 1080, W // 2 + 360 * e, 1190), 30, fill=A(RED, 235))
        if e > 0.8: d.text((W // 2, 1135), "SENT VIA LINKS & CHATS", font=head(52), fill=TEXT, anchor="mm")

def sc_ap_otp(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    x0, y0, x1, y1 = iphone(d, 300, 680, max(0.3, pop(lt, 0.05)) * 0.95)
    if lt > 0.3:
        e = bprog(lt, 0.3, 0.35)
        d.rounded_rectangle((x0 + 16, y0 + 60, x1 - 16, y0 + 60 + int(150 * e)), 20, fill=A(TEXT, 245))
        if e > 0.9:
            d.text((x0 + 36, y0 + 100), "OTP: 482913", font=head(40), fill=DARK, anchor="lm")
            d.text((x0 + 36, y0 + 160), "Do not share", font=body(28, 600), fill=MUTED, anchor="lm")
    if lt > dur * 0.3:
        for i in range(4):
            p = (lt * 0.9 + i / 4) % 1
            D8.coin(d, int(480 + 430 * p), int(640 - 140 * math.sin(p * 3.1)), 40, YEL, "₹")
        k.hacker(d, 900, 700, 260, lt)
    ktag(d, W // 2, 1130, "READS SMS & OTPs", lt, dur * 0.25, RED, TEXT, 56)

def sc_ap_numbers(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "2026 SO FAR (NATIONAL PORTAL)", lt, 0.05, SURF, ACC, 44)
    countup(d, W // 2, 470, 26268, lt, 0.15, dur * 0.3, size=200, col=YEL)
    ktext(d, W // 2, 610, "COMPLAINTS", lt, dur * 0.2, 60, TEXT)
    p = prog(lt, dur * 0.45, dur * 0.3); d.text((W // 2, 840), f"₹{int(133 * p)} CR", font=head(190), fill=RED, anchor="mm") if lt > dur * 0.45 else None
    ktext(d, W // 2, 980, "LOST", lt, dur * 0.55, 60, TEXT)

def sc_ap_fix(d, lt, dur):
    checklist(d, lt, "STAY SAFE", ["Apps only from Play Store", "Never install from a link", "Lost money? Call 1930"], col=ACC, step=0.4)


# ================= AI voice clone =================
sc_bvc_hook = broll_tags(("YOUR SON, CRYING ON THE PHONE?", SURF, ACC, 300, 0.1, 46), ("IT WAS A.I.", RED, TEXT, 430, 0.45, 72))

def sc_vc_call(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "LUDHIANA POLICE CASE · DEC 11", lt, 0.05, SURF, ACC, 44)
    x0, y0, x1, y1 = iphone(d, W // 2, 720, max(0.3, pop(lt, 0.05)) * 0.9)
    shake = int(10 * math.sin(lt * 40)) if lt < dur * 0.4 else 0
    pulse(d, W // 2 + shake, y0 + 230, lt, GREEN, r=110, n=3, core=40)
    d.text((W // 2, y0 + 400), "\"INTERPOL\"", font=head(56), fill=TEXT, anchor="mm")
    d.text((W // 2, y0 + 470), "unknown number", font=body(32, 600), fill=MUTED, anchor="mm")
    ktag(d, W // 2, 1200, "\"YOUR SON IS IN CUSTODY\"", lt, dur * 0.45, RED, TEXT, 50)

def sc_vc_voice(d, lt, dur):
    netfield(d, lt, alpha=0.3, hot=RED)
    ktag(d, W // 2, 240, "A.I. CLONE OF HER SON'S VOICE", lt, 0.05, RED, TEXT, 46)
    wave(d, W // 2, 640, 900, lt, ACC if lt < dur * 0.5 else RED, amp=260)
    ktext(d, W // 2, 900, "crying and pleading", lt, dur * 0.3, 64, TEXT)
    ktag(d, W // 2, 1080, "SOUNDED EXACTLY LIKE HIM", lt, dur * 0.55, YEL, DARK, 50)

def sc_vc_money(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 230, "OVER TWO DAYS", lt, 0.05, SURF, ACC, 50)
    p = prog(lt, 0.15, dur * 0.35); d.text((W // 2, 500), f"₹{18 * p:.0f} LAKH", font=head(200), fill=RED, anchor="mm")
    ktext(d, W // 2, 650, "about, in several transfers", lt, dur * 0.3, 52, TEXT, font=head(52))
    ktag(d, W // 2, 880, "THEN SHE REACHED HER REAL SON", lt, dur * 0.6, GREEN, DARK, 46)

def sc_vc_fix(d, lt, dur):
    checklist(d, lt, "WHAT TO DO", ["Hang up, don't panic", "Call their known number", "Agree a family code word", "Report it on 1930"], col=ACC, step=0.35)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bcg_fix": ("1787.mp4", 1.0, 0.55), "bap_hook": ("4915.mp4", 2.0, 0.5), "bvc_hook": ("42123.mp4", 1.0, 0.45)}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    if scene in BROLL: s["broll"], s["broll_start"], s["broll_x"] = BROLL[scene]
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "cg": {"slug": "21_changi_passport_data_stolen", "segments": [
  S("cg_hook", "Flown through Singapore's Changi Airport? Passport details of 1.7 million passengers were stolen.", impact="0.85"),
  S("cg_what", "Changi Airport Group says hackers got into one of its cloud systems. It was detected on December 6th."),
  S("cg_data", "Data linked to flight bookings was stolen, including passport information, for about 1.7 million passengers."),
  S("cg_safe", "It says no card or banking details were taken, flights are running normally, and the authorities have been told."),
  S("bcg_fix", "Now watch for fake emails or calls claiming to be your airline or the airport. Don't click. Contact the airline yourself."),
  OUT]},
 "ap": {"slug": "22_i4c_apk_fraud_bust_49_arrested", "segments": [
  S("bap_hook", "Got a link to a government app on WhatsApp? It could empty your bank account.", impact="0.75"),
  S("ap_bust", "India's I4C and state police arrested 49 people allegedly behind a fake app network, in raids across eight states.",
    "India's I4C and state police arrested 49 people allegedly behind a fake app network, in raids across 8 states."),
  S("ap_how", "Police say the gang spread fake A.P.K. apps posing as government services, welfare schemes, bill payments and updates.",
    "Police say the gang spread fake APK apps posing as government services, welfare schemes, bill payments and updates."),
  S("ap_otp", "Once installed, the apps read your S.M.S. and O.T.P.s, and drain bank accounts.",
    "Once installed, the apps read your SMS and OTPs, and drain bank accounts.", impact="0.6"),
  S("ap_numbers", "This year, 26,268 complaints about these apps were filed, with losses of about 133 crore rupees.",
    "This year, 26,268 complaints about these apps were filed, with losses of about ₹133 crore."),
  S("ap_fix", "So install apps only from the Play Store, never from a link. And if you lose money, call 1930 fast.",
    "So install apps only from the Play Store, never from a link. And if you lose money, call 1930 fast."),
  OUT]},
 "vc": {"slug": "23_ai_voice_clone_scam_ludhiana", "segments": [
  S("bvc_hook", "Your son's voice, crying on the phone, begging for help. Except it wasn't him.", impact="0.8"),
  S("vc_call", "Ludhiana police say a 70-year-old woman got a call from a fake Interpol officer. Her son in the U.S. had been in an accident and was in custody.",
    "Ludhiana police say a 70-year-old woman got a call from a fake Interpol officer. Her son in the US had been in an accident and was in custody."),
  S("vc_voice", "Then they played an A.I. clone of her son's voice, crying and pleading.",
    "Then they played an AI clone of her son's voice, crying and pleading.", impact="0.5"),
  S("vc_money", "Over two days she sent about 18 lakh rupees. Only then did she reach her real son.",
    "Over two days she sent about ₹18 lakh. Only then did she reach her real son."),
  S("vc_fix", "Police say: hang up, call your family member on their known number, and report fraud on 1930. A family code word helps too."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
