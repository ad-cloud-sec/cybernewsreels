# 2026-12-08 reels: Chrome P-256 distrust + AI crypto flaws, SEVA laundering takedown, Hisense TV tracking.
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
prog, stamp_at, box, bug = T.prog, T.stamp_at, T.box, T.bug

def browser_warn(d, cx, cy, s, warn):
    s = max(0.45, s)
    w, h = int(860 * s), int(620 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=SURF)
    d.rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + 60), fill=DARK)
    for i, c in enumerate([RED, YEL, GREEN]): d.ellipse((cx - w // 2 + 24 + i * 34, cy - h // 2 + 20, cx - w // 2 + 46 + i * 34, cy - h // 2 + 42), fill=c)
    if warn > 0:
        d.rectangle((cx - w // 2 + 4, cy - h // 2 + 60, cx + w // 2 - 4, cy + h // 2 - 4), fill=(150, 30, 34))
        k.warn_tri(d, cx, cy - 60, max(20, int(150 * min(1, warn))), 0)
        d.text((cx, cy + 90), "Your connection is", font=head(44), fill=TEXT, anchor="mm")
        d.text((cx, cy + 145), "not private", font=head(44), fill=TEXT, anchor="mm")
    else:
        for r in range(6): d.rectangle((cx - w // 2 + 40, cy - h // 2 + 110 + r * 70, cx + w // 2 - 40 - (r % 3) * 120, cy - h // 2 + 140 + r * 70), fill=LINE)

def cert(d, cx, cy, label, sub, bad=False):
    box(d, cx - 300, cy - 70, cx + 300, cy + 70, fill=SURF, sh=RED if bad else ACC)
    d.text((cx - 270, cy - 20), label, font=head(42), fill=TEXT, anchor="lm"); d.text((cx - 270, cy + 30), sub, font=mono(28), fill=RED if bad else MUTED, anchor="lm")

# ---------- P-256 ----------
def sc_p_hook(d, lt, dur):
    big_label(d, 220, "RUN A WEBSITE?", TEXT, 88)
    browser_warn(d, W // 2, 640, pop(lt, 0), prog(lt, dur * 0.35, 0.3))
    if lt > dur * 0.55: tag(d, W // 2, 1060, "MARCH 15, 2027", YEL, DARK, 64)

def sc_p_chrome(d, lt, dur):
    tag(d, W // 2, 220, "GOOGLE · CHROME SECURITY TEAM", SURF, ACC, 38)
    for i, (l, s, bad) in enumerate([("Root CA", "trusted root", False), ("Intermediate CA", "ECDSA P-256 key", True), ("yoursite.com", "your certificate", False)]):
        if lt > 0.2 + i * 0.35:
            y = 400 + i * 230; cert(d, W // 2, y, l, s, bad and lt > dur * 0.45)
            if i < 2: d.line((W // 2, y + 72, W // 2, y + 158), fill=LINE, width=8)
    if lt > dur * 0.55: stamp(d, 820, 760, "NOT TRUSTED", RED, ease_back(min(1, (lt - dur * 0.55) / 0.3)), rot=-8, size=56)

def sc_p_labs(d, lt, dur):
    for i, n in enumerate(["OPENAI", "ANTHROPIC"]):
        x = 300 + 480 * i; chip(d, x, 500, int(220 * pop(lt, 0.1 + 0.3 * i)), lt); d.text((x, 690), n, font=head(44), fill=TEXT, anchor="mm")
    big_label(d, 240, "AI FOUND CRYPTO FLAWS", YEL, 76)
    if lt > dur * 0.6: tag(d, W // 2, 900, "ALGORITHMS NOT NAMED", RED, TEXT, 54)

def sc_p_warn(d, lt, dur):
    browser_warn(d, W // 2, 580, 1.0, 1.0)
    if lt > dur * 0.4: tag(d, W // 2, 1000, "FULL-PAGE WARNING", RED, TEXT, 60)

def sc_p_fix(d, lt, dur):
    card_list(d, 90, 200, 900, "CHECK BEFORE MARCH 15", ["Check every cert in the chain", "Any P-256 CA? Replace it", "Ask your CA or host"], lt, 0.1, ACC)

# ---------- SEVA ----------
def coin(d, cx, cy, r, col, sym="$"):
    d.ellipse((cx - r + 6, cy - r + 6, cx + r + 6, cy + r + 6), fill=DARK); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=TEXT, width=4)
    d.text((cx, cy), sym, font=head(int(r * 1.1)), fill=DARK, anchor="mm")

def sc_s_hook(d, lt, dur):
    big_label(d, 220, "RANSOMWARE MONEY", RED, 80)
    box(d, 380, 420, 700, 780); d.ellipse((440, 500, 640, 700), outline=LINE, width=14)
    a = lt * 6; d.arc((470, 530, 610, 670), math.degrees(a), math.degrees(a) + 200, fill=ACC, width=12)
    for i in range(4):
        p = (lt * 0.8 + i / 4) % 1
        if p < 0.5: coin(d, int(150 + 460 * p), 560, 34, RED, "B")
        else: coin(d, int(700 + 500 * (p - 0.5)), 640, 34, GREEN, "€")
    stamp_at(d, lt, dur * 0.55, "SHUT DOWN", YEL, y=950, size=100)

def person(d, x, y, s, col):
    d.ellipse((x - s * 0.3, y - s * 0.9, x + s * 0.3, y - s * 0.3), fill=col)
    d.pieslice((x - s * 0.55, y - s * 0.25, x + s * 0.55, y + s * 0.85), 180, 360, fill=col)

def sc_s_arrest(d, lt, dur):
    tag(d, W // 2, 230, "BELGRADE · DEC 1", YEL, DARK, 50)
    for i in range(2): person(d, 380 + 320 * i, 620, int(230 * pop(lt, 0.2 + 0.25 * i)), TEXT)
    if lt > dur * 0.45:
        for x in (380, 700): d.rectangle((x - 140, 470, x + 140, 490), fill=MUTED); [d.line((x - 120 + j * 48, 470, x - 120 + j * 48, 860), fill=MUTED, width=8) for j in range(6)]
    if lt > dur * 0.6: d.text((W // 2, 960), "2 alleged operators, both 37", font=head(52), fill=TEXT, anchor="mm")

def sc_s_clients(d, lt, dur):
    big_label(d, 230, "ALLEGED CLIENTS", TEXT, 80)
    for i, n in enumerate(["CONTI", "RHYSIDA", "TRICKBOT"]):
        if lt > 0.3 + i * dur * 0.18: tag(d, W // 2, 440 + i * 170, n, RED, TEXT, 72)
    if lt > dur * 0.75: d.text((W // 2, 990), "per German authorities", font=mono(32), fill=MUTED, anchor="mm")

def sc_s_frozen(d, lt, dur):
    n = int(270 * prog(lt, 0.2, dur * 0.4)); d.text((W // 2, 450), f"€{n}M+", font=head(190), fill=YEL, anchor="mm")
    d.text((W // 2, 590), "ASSETS FROZEN", font=head(64), fill=TEXT, anchor="mm")
    if lt > dur * 0.5: padlock(d, W // 2, 830, int(180 * pop(lt, dur * 0.5)), col=ACC)

def sc_s_records(d, lt, dur):
    box(d, 160, 300, 620, 860, fill=TEXT)
    d.text((390, 350), "LEDGER", font=head(40), fill=DARK, anchor="mm")
    for r in range(9):
        if lt > 0.2 + r * 0.12: d.line((200, 410 + r * 48, 580 - (r % 3) * 60, 410 + r * 48), fill=MUTED, width=8)
    for i in range(5):
        if lt > dur * 0.3 + i * 0.15:
            y = 360 + i * 110; d.rounded_rectangle((680, y, 960, y + 80), 24, fill=ACC if i % 2 else SURF, outline=LINE, width=3)
    if lt > dur * 0.6: tag(d, W // 2, 980, "RECORDS NAME CLIENTS", YEL, DARK, 52)

def sc_s_take(d, lt, dur):
    box(d, 110, 340, 970, 780, fill=SURF)
    d.multiline_text((W // 2, 560), "Ransomware only pays\nif the money can be\ncashed out.", font=head(62), fill=TEXT, anchor="mm", align="center")
    stamp_at(d, lt, dur * 0.55, "CUT THE PIPELINE", GREEN, y=930, size=72)

# ---------- Hisense TV ----------
def tv(d, cx, cy, s, on=True):
    w, h = int(820 * s), int(480 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=DARK)
    d.rectangle((cx - w // 2 + 16, cy - h // 2 + 16, cx + w // 2 - 16, cy + h // 2 - 16), fill=(30, 50, 70) if on else SURF)
    d.rectangle((cx - 80, cy + h // 2, cx + 80, cy + h // 2 + 30), fill=LINE); d.rectangle((cx - 160, cy + h // 2 + 30, cx + 160, cy + h // 2 + 44), fill=LINE)

def sc_h_hook(d, lt, dur):
    big_label(d, 220, "OWN A HISENSE TV?", TEXT, 84)
    tv(d, W // 2, 600, max(0.2, pop(lt, 0)))
    if lt > 0.5:
        g = 0.5 + 0.5 * math.sin(lt * 6); d.ellipse((W // 2 - 90, 560 - 50, W // 2 + 90, 560 + 50), outline=TEXT, width=8); d.ellipse((W // 2 - 30 - 6 * g, 530, W // 2 + 30 + 6 * g, 590), fill=ACC)
    if lt > dur * 0.55: tag(d, W // 2, 1020, "ADS OFF, STILL TRACKED", RED, TEXT, 52)

def sc_h_send(d, lt, dur):
    tv(d, 300, 560, 0.55); k.server(d, 830, 560, 150, 1.0); d.text((830, 720), "NEXXEN", font=head(40), fill=TEXT, anchor="mm")
    for i in range(4):
        p = (lt / 2.7 * 2 + i / 4) % 1; x = 520 + 200 * p
        for j in range(5): d.rectangle((x + j * 12, 560 - 10 - (j % 3) * 10, x + j * 12 + 6, 560 + 10 + (j % 3) * 10), fill=YEL)
    tag(d, W // 2, 240, "AUDIO FINGERPRINTS", SURF, ACC, 46)
    if lt > dur * 0.5: d.text((W // 2, 900), "every ~2.7 seconds", font=head(70), fill=YEL, anchor="mm")

def sc_h_notmic(d, lt, dur):
    cx = 330; d.rounded_rectangle((cx - 50, 420, cx + 50, 580), 50, fill=TEXT); d.arc((cx - 90, 480, cx + 90, 640), 0, 180, fill=TEXT, width=10); d.line((cx, 640, cx, 700), fill=TEXT, width=10)
    if lt > 0.4: d.line((cx - 120, 400, cx + 120, 720), fill=RED, width=16)
    d.text((cx, 780), "not your voice", font=head(44), fill=TEXT, anchor="mm")
    sx = 760; d.polygon([(sx - 80, 520), (sx - 30, 520), (sx + 40, 460), (sx + 40, 640), (sx - 30, 580), (sx - 80, 580)], fill=ACC)
    for r in (60, 100): d.arc((sx + 40 - r, 550 - r, sx + 40 + r, 550 + r), -40, 40, fill=ACC, width=8)
    d.text((sx, 780), "what the TV plays", font=head(44), fill=ACC, anchor="mm")
    big_label(d, 240, "NOT A MICROPHONE", TEXT, 76)

def sc_h_fix(d, lt, dur):
    card_list(d, 70, 200, 940, "TURN IT OFF", ["Settings > Support", "Disclaimer and Privacy", "Untick Enhanced Viewing", "Recheck after updates"], lt, 0.1, ACC)

def sc_h_caveat(d, lt, dur):
    tag(d, W // 2, 240, "WHAT WE KNOW", SURF, ACC, 44)
    box(d, 110, 340, 970, 780, fill=TEXT)
    d.multiline_text((W // 2, 560), "One UK model tested.\nOthers may differ.\nNo public reply from\nHisense yet.", font=head(56), fill=DARK, anchor="mm", align="center")

k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "p256": {"slug": "04_chrome_p256_march_2027", "segments": [
  {"scene": "p_hook", "impact": "0.4", "say": "Run a website? From March 15, 2027, Chrome may show your visitors a full-page warning.", "show": "RUN A WEBSITE? FROM MARCH 15, 2027, CHROME MAY SHOW YOUR VISITORS A FULL-PAGE WARNING."},
  {"scene": "p_chrome", "impact": "0.6", "say": "Google says Chrome will stop trusting certificate authorities that sign with P two fifty-six keys.", "show": "GOOGLE SAYS CHROME WILL STOP TRUSTING CERTIFICATE AUTHORITIES THAT SIGN WITH P-256 KEYS."},
  {"scene": "p_labs", "say": "It didn't say why. Days later, OpenAI and Anthropic confirmed their unreleased A.I. models found flaws in internet cryptography, without naming the algorithms.", "show": "IT DIDN'T SAY WHY. DAYS LATER, OPENAI AND ANTHROPIC CONFIRMED THEIR UNRELEASED AI MODELS FOUND FLAWS IN INTERNET CRYPTOGRAPHY, WITHOUT NAMING THE ALGORITHMS."},
  {"scene": "p_warn", "say": "If any certificate in your site's chain comes from one of those authorities, visitors get this.", "show": "IF ANY CERTIFICATE IN YOUR SITE'S CHAIN COMES FROM ONE OF THOSE AUTHORITIES, VISITORS GET THIS."},
  {"scene": "p_fix", "say": "Check every certificate in your chain, not just your own. If one uses P two fifty-six, get a new chain from your provider before March 15.", "show": "CHECK EVERY CERTIFICATE IN YOUR CHAIN, NOT JUST YOUR OWN. IF ONE USES P-256, GET A NEW CHAIN FROM YOUR PROVIDER BEFORE MARCH 15."},
  OUT]},
 "seva": {"slug": "05_seva_laundering_takedown", "segments": [
  {"scene": "s_hook", "impact": "0.57", "say": "Police just shut down a service that laundered ransomware money for over a decade.", "show": "POLICE JUST SHUT DOWN A SERVICE THAT LAUNDERED RANSOMWARE MONEY FOR OVER A DECADE."},
  {"scene": "s_arrest", "say": "It was called SEVA. On December 1st, police in Belgrade arrested its two alleged operators, both 37.", "show": "IT WAS CALLED SEVA. ON DECEMBER 1ST, POLICE IN BELGRADE ARRESTED ITS TWO ALLEGED OPERATORS, BOTH 37."},
  {"scene": "s_clients", "say": "German authorities say its clients included the Conti and Rhysida ransomware gangs, and the TrickBot crew.", "show": "GERMAN AUTHORITIES SAY ITS CLIENTS INCLUDED THE CONTI AND RHYSIDA RANSOMWARE GANGS, AND THE TRICKBOT CREW."},
  {"scene": "s_frozen", "say": "Investigators froze more than 270 million euros in assets.", "show": "INVESTIGATORS FROZE MORE THAN €270 MILLION IN ASSETS."},
  {"scene": "s_records", "say": "They also seized its accounting records and millions of chat messages. Police say those records reveal its criminal customers.", "show": "THEY ALSO SEIZED ITS ACCOUNTING RECORDS AND MILLIONS OF CHAT MESSAGES. POLICE SAY THOSE RECORDS REVEAL ITS CRIMINAL CUSTOMERS."},
  {"scene": "s_take", "impact": "0.6", "say": "Ransomware only pays if the money can be cashed out. Cut the pipeline, and the business breaks.", "show": "RANSOMWARE ONLY PAYS IF THE MONEY CAN BE CASHED OUT. CUT THE PIPELINE, AND THE BUSINESS BREAKS."},
  OUT]},
 "tv": {"slug": "06_hisense_tv_tracking", "segments": [
  {"scene": "h_hook", "say": "Own a Hisense smart TV? Turning off personalised ads may not stop the tracking.", "show": "OWN A HISENSE SMART TV? TURNING OFF PERSONALISED ADS MAY NOT STOP THE TRACKING."},
  {"scene": "h_send", "say": "A researcher found his Hisense TV kept sending audio fingerprints of what was on screen to ad firm Nexxen, about every 2.7 seconds, with ads personalisation off.", "show": "A RESEARCHER FOUND HIS HISENSE TV KEPT SENDING AUDIO FINGERPRINTS OF WHAT WAS ON SCREEN TO AD FIRM NEXXEN, ABOUT EVERY 2.7 SECONDS, WITH ADS PERSONALISATION OFF."},
  {"scene": "h_notmic", "say": "It's not recording your voice. It fingerprints the sound the TV plays, to recognise what you're watching.", "show": "IT'S NOT RECORDING YOUR VOICE. IT FINGERPRINTS THE SOUND THE TV PLAYS, TO RECOGNISE WHAT YOU'RE WATCHING."},
  {"scene": "h_fix", "say": "The fix is a different setting. Settings, Support, Disclaimer and Privacy, then untick Enhanced Viewing Service. Check again after every update.", "show": "THE FIX IS A DIFFERENT SETTING. SETTINGS, SUPPORT, DISCLAIMER AND PRIVACY, THEN UNTICK ENHANCED VIEWING SERVICE. CHECK AGAIN AFTER EVERY UPDATE."},
  {"scene": "h_caveat", "say": "He tested one U K model, so others may differ, and Hisense hasn't responded publicly.", "show": "HE TESTED ONE UK MODEL, SO OTHERS MAY DIFFER, AND HISENSE HASN'T RESPONDED PUBLICLY."},
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
