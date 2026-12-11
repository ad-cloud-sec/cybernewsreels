# 2026-12-11 (2nd batch): India SIM binding rule softened (DoT notice + PIB release, Dec 10).
# Same look as Dec 10/11 (render4: B-roll Ken Burns, glitch cuts, vignette, grain).
import sys
import render4 as k
import render_pqc as P
import render_today as T
import render_dec11 as D11
import platform_cfg as PF
from render import tts, SR

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono = k.head, k.body, k.mono
pop, tag, shield, card_list = P.pop, P.tag, P.shield, P.card_list
prog, stamp_at, box, iphone = T.prog, T.stamp_at, T.box, T.iphone
day, arrow, _btag = D11.day, D11.arrow, D11._btag


def simcard(d, cx, cy, s, col=YEL):
    s = max(0.3, s); w, h = int(220 * s), int(300 * s); c = int(60 * s)
    pts = [(cx - w // 2, cy - h // 2), (cx + w // 2 - c, cy - h // 2), (cx + w // 2, cy - h // 2 + c), (cx + w // 2, cy + h // 2), (cx - w // 2, cy + h // 2)]
    d.polygon(pts, fill=SURF, outline=col, width=max(3, int(8 * s)))
    cw, ch = int(110 * s), int(130 * s)
    d.rounded_rectangle((cx - cw // 2, cy - ch // 2 + int(20 * s), cx + cw // 2, cy + ch // 2 + int(20 * s)), int(14 * s), fill=col)
    d.text((cx, cy - h // 2 + int(50 * s)), "SIM", font=head(max(10, int(44 * s))), fill=TEXT, anchor="mm")


# hook
sc_bsb_hook = _btag("NO SIM, NO WHATSAPP?", RED, TEXT, size=60)

def sc_sb_rule(d, lt, dur):
    tag(d, W // 2, 230, "DoT ORDER · NOV 28, 2025", SURF, ACC, 46)
    x0, y0, x1, y1 = iphone(d, 330, 680, pop(lt, 0.05) * 0.85)
    simcard(d, 780, 680, pop(lt, 0.3), YEL)
    if lt > dur * 0.35: arrow(d, 640, 680, 480, 680, YEL, prog(lt, dur * 0.35, 0.3))
    if lt > dur * 0.55: tag(d, W // 2, 1080, "SIM MUST STAY IN THE PHONE", YEL, DARK, 52)

def sc_sb_apps(d, lt, dur):
    tag(d, W // 2, 230, "8 APPS NAMED", SURF, ACC, 50)
    apps = ["WHATSAPP", "TELEGRAM", "SIGNAL", "SNAPCHAT", "ARATTAI", "SHARECHAT", "JIOCHAT", "JOSH"]
    for i, a in enumerate(apps):
        if lt > 0.1 + i * 0.18:
            tag(d, 290 if i % 2 == 0 else 790, 400 + (i // 2) * 150, a, SURF, TEXT, 48)

def sc_sb_deadline(d, lt, dur):
    tag(d, W // 2, 230, "THE DEADLINE", SURF, ACC, 50)
    day(d, 300, 620, "DEC", "31", YEL, pop(lt, 0.1))
    if lt > dur * 0.35:
        arrow(d, 470, 620, 610, 620, RED, prog(lt, dur * 0.35, 0.3))
        day(d, 780, 620, "JAN", "1", RED, pop(lt, dur * 0.45))
    if lt > dur * 0.6: d.text((W // 2, 900), "apps had to comply by Dec 31", font=head(50), fill=TEXT, anchor="mm")

def sc_sb_change(d, lt, dur):
    tag(d, W // 2, 230, "DEC 10 · GOVT NOTICE", SURF, ACC, 50)
    stamp_at(d, lt, 0.15, "NO SUDDEN CUT-OFF", GREEN, y=520, size=86)
    if lt > dur * 0.4: d.text((W // 2, 760), "for people already using", font=head(54), fill=TEXT, anchor="mm")
    if lt > dur * 0.5: d.text((W // 2, 840), "these apps on Dec 31", font=head(54), fill=TEXT, anchor="mm")

def sc_sb_steps(d, lt, dur):
    card_list(d, 70, 220, 940, "NOW IN STEPS", ["Automatic SIM checks", "In-app prompts & help", "Then, maybe limited features"], lt, 0.1, ACC)

def sc_sb_not_gone(d, lt, dur):
    simcard(d, W // 2, 520, pop(lt, 0.1) * 1.2, YEL)
    if lt > dur * 0.3: tag(d, W // 2, 820, "SIM BINDING: STILL THE GOAL", YEL, DARK, 54)
    if lt > dur * 0.55: tag(d, W // 2, 960, "NEW USERS: NOT CLEAR YET", RED, TEXT, 54)

def sc_bsb_fix(d, lt, dur):
    card_list(d, 70, 220, 940, "DO THIS", ["Keep your WhatsApp SIM active", "Verify only inside the app", "Ignore 'SIM verify' links by SMS"], lt, 0.1, ACC)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

BROLL = {"bsb_hook": ("4915.mp4", 2.0, 0.5)}

def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    if scene in BROLL: s["broll"], s["broll_start"], s["broll_x"] = BROLL[scene]
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "sb": {"slug": "17_india_sim_binding_softened", "segments": [
  S("bsb_hook", "Heard WhatsApp stops working on January 1st if your sim isn't in the phone? That just changed.",
    "Heard WhatsApp stops working on January 1st if your SIM isn't in the phone? That just changed.", impact="0.8"),
  S("sb_rule", "India's telecom department ordered messaging apps to work only while the registered sim is inside your phone.",
    "India's telecom department ordered messaging apps to work only while the registered SIM is inside your phone."),
  S("sb_apps", "That covers WhatsApp, Telegram, Signal, Snapchat and four more apps."),
  S("sb_deadline", "Apps had to comply by December 31st."),
  S("sb_change", "But on December 10th, the government said people already using these apps by December 31st should not face a sudden cut-off."),
  S("sb_steps", "Instead, apps move in steps. Automatic sim checks, in-app prompts and help, and only then, possibly limited features.",
    "Instead, apps move in steps. Automatic SIM checks, in-app prompts and help, and only then, possibly limited features."),
  S("sb_not_gone", "Sim binding is still the goal. And the rules for brand new users are not clear yet.",
    "SIM binding is still the goal. And the rules for brand new users are not clear yet."),
  S("bsb_fix", "So keep your WhatsApp sim active, verify only inside the official app, and ignore any sim verification link sent by text.",
    "So keep your WhatsApp SIM active, verify only inside the official app, and ignore any SIM verification link sent by text."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
