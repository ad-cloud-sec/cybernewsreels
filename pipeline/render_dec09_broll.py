# 2026-12-09 reels: WhatsApp Scam Alert, Chaos ransomware takedown, December Patch Tuesday zero-days.
import sys
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from render import tts, SR

W = k.W
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label
pop, tag, padlock, shield, card_list = P.pop, P.tag, P.padlock, P.shield, P.card_list
prog, stamp_at, box, bug, iphone = T.prog, T.stamp_at, T.box, T.bug, T.iphone

def bubble(d, x0, y, w, col, text, fg=DARK):
    d.rounded_rectangle((x0, y, x0 + w, y + 78), 24, fill=col)
    d.text((x0 + 22, y + 39), text, font=body(30, 700), fill=fg, anchor="lm")

def person(d, x, y, s, col):
    d.ellipse((x - s * 0.3, y - s * 0.9, x + s * 0.3, y - s * 0.3), fill=col)
    d.pieslice((x - s * 0.55, y - s * 0.25, x + s * 0.55, y + s * 0.85), 180, 360, fill=col)

def chat(d, lt):
    x0, y0, x1, y1 = iphone(d, W // 2, 660, 1.0)
    d.text((W // 2, y0 + 30), "Unknown number", font=body(30, 700), fill=MUTED, anchor="mm")
    for i, t in enumerate(["Hi! Stock tip", "Double your money", "Pay today"]):
        if lt > 0.15 + i * 0.4: bubble(d, x0 + 18, y0 + 80 + i * 100, 300, TEXT, t)

# ---------- WhatsApp Scam Alert ----------
def sc_w_hook(d, lt, dur):
    big_label(d, 210, "STRANGER ON WHATSAPP?", TEXT, 72)
    chat(d, lt)
    stamp_at(d, lt, dur * 0.6, "SCAM?", RED, y=900, size=110)

def sc_w_alert(d, lt, dur):
    tag(d, W // 2, 230, "NEW: SCAM ALERT", YEL, DARK, 64)
    shield(d, W // 2, 600, int(460 * pop(lt, 0.1)))
    if lt > dur * 0.5: tag(d, W // 2, 990, "PAUSES SUSPICIOUS CHATS", SURF, ACC, 46)

def sc_w_phone(d, lt, dur):
    iphone(d, W // 2, 640, 0.9)
    padlock(d, W // 2, 660, int(200 * pop(lt, 0.2)))
    big_label(d, 220, "CHECKS ON YOUR PHONE", ACC, 70)
    if lt > dur * 0.55: tag(d, W // 2, 1040, "CHATS STAY ENCRYPTED", SURF, TEXT, 48)

def sc_w_off(d, lt, dur):
    big_label(d, 330, "OFF BY DEFAULT", RED, 96)
    on = prog(lt, dur * 0.5, 0.4)
    d.rounded_rectangle((330, 560, 750, 760), 100, fill=GREEN if on > 0.5 else LINE)
    x = 430 + 220 * on
    d.ellipse((x - 85, 575, x + 85, 745), fill=TEXT)
    d.text((W // 2, 880), "ON" if on > 0.5 else "OFF", font=head(80), fill=GREEN if on > 0.5 else MUTED, anchor="mm")

def sc_w_fix(d, lt, dur):
    card_list(d, 90, 220, 900, "TURN IT ON", ["WhatsApp > Settings", "Account", "Scam Alert: switch on", "Do it for your parents too"], lt, 0.1, ACC)

def sc_w_caveat(d, lt, dur):
    tag(d, W // 2, 240, "GOOD TO KNOW", SURF, ACC, 48)
    box(d, 110, 340, 970, 780, fill=TEXT)
    d.multiline_text((W // 2, 560), "Rolling out in phases.\nIt may not catch\nevery scam.\nStill never pay strangers.", font=head(54), fill=DARK, anchor="mm", align="center")

# ---------- Chaos takedown ----------
def sc_c_hook(d, lt, dur):
    big_label(d, 220, "RANSOMWARE GANG", TEXT, 84)
    box(d, 190, 380, 890, 820, fill=DARK, sh=RED)
    d.text((W // 2, 480), "CHAOS", font=head(110), fill=RED, anchor="mm")
    for r in range(4): d.rectangle((260, 570 + r * 55, 820 - (r % 2) * 140, 595 + r * 55), fill=LINE)
    stamp_at(d, lt, dur * 0.45, "SHUT DOWN", YEL, y=700, size=100)

def sc_c_sites(d, lt, dur):
    tag(d, W // 2, 230, "OPERATION CHECKMATE", YEL, DARK, 54)
    for i, x in enumerate((250, 540, 830)):
        k.server(d, x, 560, 130, 0.0)
        if lt > 0.5 + i * 0.35: d.line((x - 100, 450, x + 100, 670), fill=RED, width=18); d.line((x + 100, 450, x - 100, 670), fill=RED, width=18)
    d.text((W // 2, 860), "leak and extortion sites seized", font=head(48), fill=TEXT, anchor="mm")
    if lt > dur * 0.6: d.text((W // 2, 940), "German-led, with partners", font=mono(34), fill=MUTED, anchor="mm")

def sc_c_arrest(d, lt, dur):
    tag(d, W // 2, 230, "UKRAINE", YEL, DARK, 60)
    for i in range(4): person(d, 195 + 230 * i, 600, int(180 * pop(lt, 0.2 + 0.2 * i)), TEXT)
    d.text((W // 2, 850), "4 suspects arrested", font=head(70), fill=TEXT, anchor="mm")
    if lt > dur * 0.5: d.text((W // 2, 950), "70 searches", font=head(60), fill=ACC, anchor="mm")

def sc_c_scale(d, lt, dur):
    n = int(670 * prog(lt, 0.1, dur * 0.35))
    d.text((W // 2, 400), f"{n}+", font=head(200), fill=YEL, anchor="mm")
    d.text((W // 2, 540), "VICTIMS", font=head(70), fill=TEXT, anchor="mm")
    if lt > dur * 0.45:
        d.text((W // 2, 760), "~$370M", font=head(150), fill=RED, anchor="mm")
        d.text((W // 2, 880), "ESTIMATED DAMAGE", font=head(56), fill=TEXT, anchor="mm")
    d.text((W // 2, 1010), "across all the gang's names", font=mono(32), fill=MUTED, anchor="mm")

def sc_c_names(d, lt, dur):
    big_label(d, 230, "SAME CREW, NEW NAMES", TEXT, 70)
    for i, n in enumerate(["ROYAL", "BLACKSUIT", "CHAOS"]):
        if lt > 0.2 + i * dur * 0.22:
            tag(d, W // 2, 430 + i * 200, n, RED, TEXT, 76)
            if i < 2: d.line((W // 2, 495 + i * 200, W // 2, 565 + i * 200), fill=LINE, width=10)
    d.text((W // 2, 1000), "per German investigators", font=mono(32), fill=MUTED, anchor="mm")

def sc_c_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "DO THIS TODAY", ["Keep an offline backup", "Test that it restores", "Turn on two-step login"], lt, 0.1, ACC)

# ---------- Patch Tuesday ----------
def sc_m_hook(d, lt, dur):
    big_label(d, 220, "IT TEAMS, LOOK UP", TEXT, 84)
    n = int(1300 * prog(lt, 0.1, dur * 0.5))
    d.text((W // 2, 480), f"{n:,}+", font=head(190), fill=YEL, anchor="mm")
    d.text((W // 2, 620), "MICROSOFT FLAWS FIXED", font=head(54), fill=TEXT, anchor="mm")
    for i in range(5): bug(d, 190 + 175 * i, 860, int(90 * pop(lt, 0.2 + 0.1 * i)))

def sc_m_two(d, lt, dur):
    big_label(d, 240, "2 ALREADY UNDER ATTACK", RED, 68)
    for i, (n, s) in enumerate([("EXCHANGE SERVER", "on-premises email"), ("AZURE API MANAGEMENT", "classic tiers")]):
        if lt > 0.3 + i * dur * 0.3:
            y = 480 + i * 270
            box(d, 100, y - 100, 980, y + 100, fill=SURF, sh=RED)
            d.text((W // 2, y - 20), n, font=head(54), fill=TEXT, anchor="mm")
            d.text((W // 2, y + 50), s, font=mono(34), fill=MUTED, anchor="mm")

def sc_m_exchange(d, lt, dur):
    tag(d, W // 2, 230, "EXCHANGE SERVER", SURF, ACC, 54)
    k.server(d, W // 2, 560, 220, 1.0)
    stamp_at(d, lt, dur * 0.3, "NO PATCH YET", RED, y=560, size=88)
    if lt > dur * 0.6: tag(d, W // 2, 950, "KEEP THE MITIGATION ON", YEL, DARK, 50)

def sc_m_azure(d, lt, dur):
    tag(d, W // 2, 230, "AZURE API MANAGEMENT", SURF, ACC, 48)
    padlock(d, W // 2, 580, int(300 * pop(lt, 0.1)), col=YEL)
    d.text((W // 2, 850), "Microsoft fixed its side", font=head(54), fill=GREEN, anchor="mm")
    if lt > dur * 0.5: d.multiline_text((W // 2, 990), "Stolen secrets still work\nuntil you rotate them", font=head(50), fill=TEXT, anchor="mm", align="center")

def sc_m_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "TODAY", ["Install December updates", "Check Exchange mitigation", "Rotate exposed APIM secrets", "Review APIM activity"], lt, 0.1, ACC)

def _btag(text, col, fg, y=300, size=64):
    def f(d, lt, dur):
        if lt > 0.15: tag(d, W // 2, y, text, col, fg, size)
    return f

sc_bw_hook = _btag("UNKNOWN NUMBER?", YEL, DARK)
sc_bc_hook = _btag("RANSOMWARE GANG: CHAOS", RED, TEXT, size=56)
sc_bc_arrest = _btag("4 ARRESTED IN UKRAINE", YEL, DARK)
sc_bm_hook = _btag("1,329 FLAWS FIXED", ACC, DARK)

k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bw_hook": "4915.mp4", "bc_hook": "31378.mp4", "bc_arrest": "4290.mp4", "bm_hook": "50742.mp4"}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if scene in BROLL: s["broll"] = BROLL[scene]; s["broll_start"] = {"bc_arrest": 1.0, "bc_hook": 3.5}.get(scene, 0)
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "wa": {"slug": "08_whatsapp_scam_alert", "segments": [
  S("bw_hook", "Got a message from a stranger on WhatsApp? Your phone can now warn you."),
  S("w_alert", "WhatsApp is rolling out Scam Alert. It pauses chats from unknown numbers that look like a scam."),
  S("w_phone", "The check runs on your phone, so your chats stay encrypted."),
  S("w_off", "The catch? It's off by default.", impact="0.5"),
  S("w_fix", "Open Settings, tap Account, then Scam Alert, and switch it on. Do it for your parents too."),
  S("w_caveat", "It's rolling out in phases, and it won't catch everything. So never pay a stranger."),
  OUT]},
 "chaos": {"slug": "09_chaos_ransomware_takedown", "segments": [
  S("bc_hook", "A ransomware gang called Chaos just lost its websites.", impact="0.45"),
  S("c_sites", "German police revealed they seized its dark web leak and extortion sites, with international partners."),
  S("bc_arrest", "In Ukraine, police arrested four suspects after 70 searches."),
  S("c_scale", "Investigators link the group to more than 670 victims, and about 370 million dollars in damage."),
  S("c_names", "They say it's the same crew once known as Royal, and then BlackSuit. New name, same people.",
    "They say it's the same crew once known as Royal, and then BlackSuit. New name, same people."),
  S("c_fix", "Gangs rebrand. Your defence shouldn't wait. Keep an offline backup, and test that it restores."),
  OUT]},
 "patch": {"slug": "10_patch_tuesday_two_zero_days", "segments": [
  S("bm_hook", "Microsoft just fixed more than thirteen hundred flaws. But check these two first.",
    "Microsoft just fixed more than 1,300 flaws. But check these two first."),
  S("m_two", "Attackers are already exploiting Exchange Server and Azure A.P.I. Management.",
    "Attackers are already exploiting Exchange Server and Azure API Management."),
  S("m_exchange", "For the Exchange bug, several reports say there is still no patch. Make sure Microsoft's mitigation is on.", impact="0.3"),
  S("m_azure", "On Azure, Microsoft fixed its side. But if your instance was exposed, stolen secrets still work until you rotate them."),
  S("m_fix", "So today: install the updates, check Exchange, and rotate those A.P.I. Management secrets.",
    "So today: install the updates, check Exchange, and rotate those API Management secrets."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
