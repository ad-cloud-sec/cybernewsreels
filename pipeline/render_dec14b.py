# 2026-12-14 batch 2 (US daytime): AI-assisted hacking wave reportedly hits NASA and ~80 US agencies (Reuters),
# Mailbird Next official Windows installers/updates carried malware (Mailbird confirmed), UK blames Russia's FSB Centre 16
# for June energy-sector cyberattack and sanctions it (UK government). All animated, no stock clips, no logos, no real people.
import sys, math
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from fx import ktext, ktag, crack, countup, netfield, prog, bprog, pulse
from render import tts, SR
from render_dec11c import card, checklist
from render_dec12b import doc, building, key, arrow

W = k.W
ACC, TEXT, DARK, SURF, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.MUTED, k.RED, k.GREEN, k.YEL
head = k.head
pop = P.pop


def rocket(d, cx, cy, s, col=TEXT):
    if s <= 0.05: return
    d.polygon([(cx, cy - 170 * s), (cx + 50 * s, cy - 80 * s), (cx + 50 * s, cy + 90 * s), (cx - 50 * s, cy + 90 * s), (cx - 50 * s, cy - 80 * s)], fill=col)
    d.polygon([(cx - 50 * s, cy + 20 * s), (cx - 100 * s, cy + 110 * s), (cx - 50 * s, cy + 90 * s)], fill=ACC)
    d.polygon([(cx + 50 * s, cy + 20 * s), (cx + 100 * s, cy + 110 * s), (cx + 50 * s, cy + 90 * s)], fill=ACC)
    d.ellipse((cx - 22 * s, cy - 70 * s, cx + 22 * s, cy - 26 * s), fill=DARK)


def bolt(d, cx, cy, s, col=YEL):
    if s <= 0.05: return
    d.polygon([(cx + 20 * s, cy - 120 * s), (cx - 60 * s, cy + 15 * s), (cx - 5 * s, cy + 15 * s), (cx - 25 * s, cy + 120 * s),
               (cx + 60 * s, cy - 20 * s), (cx + 5 * s, cy - 20 * s)], fill=col)


def pylon(d, cx, by, s, col=TEXT):
    if s <= 0.05: return
    top = by - 360 * s
    d.line([(cx - 90 * s, by), (cx, top)], fill=col, width=max(2, int(10 * s)))
    d.line([(cx + 90 * s, by), (cx, top)], fill=col, width=max(2, int(10 * s)))
    for f in (0.3, 0.55):
        y = top + (by - top) * f; hw = 90 * s * f + 60 * s
        d.line([(cx - hw, y), (cx + hw, y)], fill=col, width=max(2, int(9 * s)))
    for f in (0.45, 0.75):
        y0 = top + (by - top) * (f - 0.25); y1 = top + (by - top) * f
        d.line([(cx - 90 * s * f, y1), (cx + 90 * s * (f - 0.25), y0)], fill=col, width=max(2, int(5 * s)))


def gov(d, cx, cy, s, label, col=SURF, edge=ACC):
    if s <= 0.05: return
    d.polygon([(cx - 110 * s, cy - 60 * s), (cx, cy - 120 * s), (cx + 110 * s, cy - 60 * s)], fill=edge)
    d.rectangle((cx - 100 * s, cy - 60 * s, cx + 100 * s, cy + 70 * s), fill=col, outline=edge, width=max(1, int(4 * s)))
    for i in range(4):
        x = cx - 70 * s + i * 46 * s
        d.rectangle((x - 9 * s, cy - 45 * s, x + 9 * s, cy + 55 * s), fill=edge)
    if s > 0.6: d.text((cx, cy + 105 * s), label, font=head(int(34 * s) + 4), fill=TEXT, anchor="mm")


# ================= NASA + ~80 agencies (reported) =================
def sc_na_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "REPORTED · REUTERS", lt, 0.05, SURF, ACC, 50)
    rocket(d, W // 2, 560, max(0.3, pop(lt, 0.1)) * 1.6)
    if lt > dur * 0.35: crack(d, W // 2, 560, prog(lt, dur * 0.35, 0.4), RED, n=6, length=260)
    ktag(d, W // 2, 900, "SPACE AGENCY HIT?", lt, dur * 0.3, RED, TEXT, 60)
    ktag(d, W // 2, 1060, "+ ~80 MORE AGENCIES", lt, dur * 0.6, YEL, DARK, 56)


def sc_na_who(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "ATTACKERS' OWN DATA LISTS", lt, 0.05, SURF, ACC, 48)
    for i, lab in enumerate(["NASA", "ENERGY", "PATENTS"]):
        gov(d, 230 + i * 310, 520, bprog(lt, 0.2 + i * 0.25, 0.4) * 1.1, lab)
    for i in range(10):
        at = dur * 0.5 + i * 0.05
        if lt > at:
            x = 140 + (i % 5) * 200; y = 820 + (i // 5) * 110
            d.rounded_rectangle((x - 80, y - 38, x + 80, y + 38), 12, fill=SURF, outline=RED, width=4)
            d.text((x, y), "AGENCY", font=head(30), fill=TEXT, anchor="mm")
    ktext(d, W // 2, 1120, "federal, state and local", lt, dur * 0.6, 44, MUTED)


def sc_na_how(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "HOW, REUTERS SAYS", lt, 0.05, SURF, ACC, 52)
    k.server(d, 280, 560, 230, lit=0.6)
    d.text((280, 760), "MICROSOFT IIS", font=head(40), fill=TEXT, anchor="mm")
    T.bug(d, 280, 430, 70 * pop(lt, dur * 0.2), RED)
    if lt > dur * 0.35:
        e = pop(lt, dur * 0.35)
        d.rounded_rectangle((640 - 150 * e, 560 - 110 * e, 640 + 150 * e, 560 + 110 * e), 30, fill=SURF, outline=YEL, width=6)
        if e > 0.8: d.text((640, 540), "A.I.", font=head(90), fill=YEL, anchor="mm"); d.text((640, 620), "TOOLS", font=head(40), fill=TEXT, anchor="mm")
    arrow(d, 640, 380, 560, prog(lt, dur * 0.45, 0.3), RED)
    if lt > dur * 0.55: countup(d, W // 2, 920, 100, lt, dur * 0.55, dur * 0.25, size=150, col=YEL, fmt="UP TO {}x")
    ktext(d, W // 2, 1060, "faster, one security CEO says", lt, dur * 0.65, 44, MUTED)


def sc_na_unknown(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    if card(d, 80, 280, 1000, 480, lt, 0.1, YEL):
        d.text((W // 2, 345), "SEVERITY UNCLEAR", font=head(58), fill=YEL, anchor="mm")
        d.text((W // 2, 420), "Energy Dept: \"actively assessing\"", font=head(40), fill=TEXT, anchor="mm")
    if card(d, 80, 560, 1000, 800, lt, dur * 0.45, RED):
        d.text((W // 2, 625), "ETHERSCAN CONFIRMS", font=head(56), fill=RED, anchor="mm")
        d.text((W // 2, 700), "servers breached via the", font=head(40), fill=TEXT, anchor="mm")
        d.text((W // 2, 750), "same Microsoft flaws", font=head(40), fill=TEXT, anchor="mm")


def sc_na_fix(d, lt, dur):
    checklist(d, lt, "RUN MICROSOFT IIS?", ["Install Dec 8 patches", "Hunt for intrusions", "Rotate keys & passwords"], col=ACC, step=0.4)


# ================= Mailbird =================
def laptop(d, cx, cy, s, col=SURF):
    d.rounded_rectangle((cx - 230 * s, cy - 150 * s, cx + 230 * s, cy + 140 * s), int(16 * s), fill=col, outline=ACC, width=max(2, int(6 * s)))
    d.polygon([(cx - 290 * s, cy + 150 * s), (cx + 290 * s, cy + 150 * s), (cx + 260 * s, cy + 190 * s), (cx - 260 * s, cy + 190 * s)], fill=MUTED)


def envelope(d, cx, cy, s, col=TEXT):
    d.rectangle((cx - 90 * s, cy - 60 * s, cx + 90 * s, cy + 60 * s), fill=col)
    d.line([(cx - 90 * s, cy - 60 * s), (cx, cy + 5 * s), (cx + 90 * s, cy - 60 * s)], fill=DARK, width=max(2, int(8 * s)))


def sc_mb_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "MAILBIRD ON WINDOWS?", lt, 0.05, SURF, ACC, 54)
    e = max(0.3, pop(lt, 0.1)); laptop(d, W // 2, 600, e * 1.3)
    if e > 0.9:
        envelope(d, W // 2, 560, 1.2)
        p = prog(lt, dur * 0.3, 0.5)
        d.rounded_rectangle((300, 720, 300 + 480 * p, 750), 12, fill=GREEN)
        d.text((W // 2, 690), "UPDATING...", font=head(36), fill=TEXT, anchor="mm")
    if lt > dur * 0.55: T.bug(d, W // 2 + 180, 470 + 8 * math.sin(lt * 9), 90 * prog(lt, dur * 0.55, 0.3))
    ktag(d, W // 2, 1060, "THE UPDATE HAD MALWARE", lt, dur * 0.6, RED, TEXT, 56)


def sc_mb_what(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "MAILBIRD CONFIRMED", lt, 0.05, SURF, ACC, 54)
    for i, (t, sub) in enumerate([("INSTALLERS", "official download"), ("IN-APP UPDATES", "automatic")]):
        y = 420 + i * 210
        if card(d, 80, y - 80, 1000, y + 80, lt, 0.2 + i * 0.3, RED):
            d.text((W // 2, y - 22), t, font=head(56), fill=TEXT, anchor="mm")
            d.text((W // 2, y + 38), sub, font=head(36), fill=MUTED, anchor="mm")
    ktag(d, W // 2, 900, "MAILBIRD NEXT 4.38.2", lt, dur * 0.5, YEL, DARK, 60)
    ktext(d, W // 2, 1030, "64-bit Windows builds", lt, dur * 0.6, 46, TEXT)


def sc_mb_risk(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "\"BROAD ACCESS\" MALWARE", lt, 0.05, RED, TEXT, 54)
    k.hacker(d, 300, 560, int(280 * pop(lt, 0.15)), lt)
    laptop(d, 760, 540, 0.7 * max(0.3, pop(lt, 0.25)))
    arrow(d, 430, 560, 560, prog(lt, dur * 0.3, 0.4), RED)
    if card(d, 80, 820, 1000, 920, lt, dur * 0.5, GREEN):
        d.text((W // 2, 870), "Mac & mobile: not affected", font=head(46), fill=GREEN, anchor="mm")
    ktext(d, W // 2, 1040, "not aimed at emails, Mailbird says", lt, dur * 0.65, 42, MUTED)


def sc_mb_fix(d, lt, dur):
    checklist(d, lt, "USE MAILBIRD NEXT?", ["Update to 4.39.1+", "Alert shown? Scan PC", "Then change passwords"], col=ACC, step=0.4)


# ================= UK blames FSB for energy attack =================
def sc_uk_hook(d, lt, dur):
    netfield(d, lt, alpha=0.5, hot=RED)
    ktag(d, W // 2, 230, "UK GOVERNMENT SAYS", lt, 0.05, SURF, ACC, 54)
    pylon(d, 330, 880, max(0.3, pop(lt, 0.1)) * 1.4)
    pylon(d, 760, 880, max(0.3, pop(lt, 0.2)) * 1.1)
    if pop(lt, 0.2) > 0.95: d.line([(330, 880 - 504 * 0.95), (760, 880 - 396 * 0.95)], fill=MUTED, width=4)
    if lt > dur * 0.35:
        bolt(d, 545, 560, pop(lt, dur * 0.35) * 1.3, RED)
    ktag(d, W // 2, 1040, "RUSSIAN STATE HACK · A FIRST", lt, dur * 0.5, RED, TEXT, 52)


def sc_uk_who(d, lt, dur):
    netfield(d, lt, alpha=0.4, hot=RED)
    ktag(d, W // 2, 220, "BLAMED: FSB CENTRE 16", lt, 0.05, RED, TEXT, 56)
    k.hacker(d, W // 2, 520, int(300 * pop(lt, 0.15)), lt)
    ktag(d, W // 2, 760, "\"ALMOST CERTAINLY\"", lt, dur * 0.3, YEL, DARK, 62)
    ktext(d, W // 2, 880, "attacked a UK energy target", lt, dur * 0.45, 48, TEXT)
    ktext(d, W // 2, 960, "in June 2026", lt, dur * 0.55, 48, MUTED)


def sc_uk_impact(d, lt, dur):
    netfield(d, lt, col=GREEN, alpha=0.4)
    if card(d, 80, 280, 1000, 460, lt, 0.1, GREEN):
        d.text((W // 2, 340), "IMPACT: LIMITED", font=head(60), fill=GREEN, anchor="mm")
        d.text((W // 2, 410), "power supply not threatened", font=head(42), fill=TEXT, anchor="mm")
    if card(d, 80, 540, 1000, 680, lt, dur * 0.35, MUTED):
        d.text((W // 2, 610), "TARGET NOT NAMED", font=head(56), fill=TEXT, anchor="mm")
    ktag(d, W // 2, 820, "\"HOSTILE INTENT WAS CLEAR\"", lt, dur * 0.6, RED, TEXT, 50)


def sc_uk_sanction(d, lt, dur):
    netfield(d, lt, alpha=0.4)
    ktag(d, W // 2, 220, "UK RESPONSE", lt, 0.05, SURF, ACC, 56)
    P.stamp(d, W // 2, 480, "SANCTIONED", RED, pop(lt, 0.2), rot=-6, size=110)
    if card(d, 80, 700, 1000, 900, lt, dur * 0.4, YEL):
        d.text((W // 2, 760), "SAME UNIT LINKED TO", font=head(44), fill=TEXT, anchor="mm")
        d.text((W // 2, 840), "POLAND GRID ATTACK, 2025", font=head(52), fill=YEL, anchor="mm")
    ktext(d, W // 2, 1000, "per the UK and EU", lt, dur * 0.55, 44, MUTED)


def sc_uk_fix(d, lt, dur):
    checklist(d, lt, "RUN CRITICAL SYSTEMS?", ["Patch internet-facing kit", "Lock down remote access", "Follow NCSC guidance"], col=ACC, step=0.4)


k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})


def S(scene, say, show=None, impact=None):
    s = {"scene": scene, "say": say, "show": (show or say).upper()}
    if impact: s["impact"] = impact
    return s

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "na": {"slug": "37_nasa_agencies_ai_hacking_wave", "segments": [
  S("na_hook", "Hackers using A.I. reportedly got into NASA, and about eighty other U.S. government agencies.",
    "Hackers using AI reportedly got into NASA, and about 80 other US government agencies.", impact="0.4"),
  S("na_who", "Reuters says it reviewed the attackers' own data. It lists NASA, the Energy Department and the Patent Office, plus federal, state and local bodies."),
  S("na_how", "They used a Microsoft web server flaw made public last week, plus A.I. tools to move fast. One security company boss says A.I. lets attackers work up to a hundred times faster.",
    "They used a Microsoft web server flaw made public last week, plus AI tools to move fast. One security company boss says AI lets attackers work up to 100 times faster."),
  S("na_unknown", "How serious the break-ins are isn't clear yet. The Energy Department says it's assessing the reports. Crypto site Etherscan also confirmed servers breached through the same flaws."),
  S("na_fix", "Run websites on Microsoft I I S? Install the December eighth patches now, hunt for intrusions, and rotate your keys.",
    "Run websites on Microsoft IIS? Install the December 8 patches now, hunt for intrusions, and rotate your keys."),
  OUT]},
 "mb": {"slug": "38_mailbird_update_shipped_malware", "segments": [
  S("mb_hook", "Use the Mailbird email app on Windows? An official update may have put malware on your P C.",
    "Use the Mailbird email app on Windows? An official update may have put malware on your PC.", impact="0.55"),
  S("mb_what", "Mailbird says some Windows installers and in-app updates for Mailbird Next version four point three eight point two were tampered with to include malware.",
    "Mailbird says some Windows installers and in-app updates for Mailbird Next version 4.38.2 were tampered with to include malware."),
  S("mb_risk", "It calls it broad access malware, meaning attackers could get into the whole computer. It says your emails weren't the target, and Mac and mobile weren't affected."),
  S("mb_fix", "Update to version four point three nine point one or later. It finds and removes the malware. If you see a security alert, scan your P C, then change your passwords.",
    "Update to version 4.39.1 or later. It finds and removes the malware. If you see a security alert, scan your PC, then change your passwords."),
  OUT]},
 "uk": {"slug": "39_uk_blames_russia_energy_cyberattack", "segments": [
  S("uk_hook", "Britain says Russian spies hacked its energy sector. The first known attack of its kind.", impact="0.45"),
  S("uk_who", "The U K government says a Russian F S B unit, called Centre sixteen, almost certainly attacked a British energy target in June.",
    "The UK government says a Russian FSB unit, called Centre 16, almost certainly attacked a British energy target in June."),
  S("uk_impact", "It says the impact was limited and power supply wasn't threatened. The target hasn't been named. But the government says the hostile intent was clear."),
  S("uk_sanction", "Britain has now sanctioned the unit. The U K and E U also link it to an attack on Poland's power grid in December twenty twenty-five.",
    "Britain has now sanctioned the unit. The UK and EU also link it to an attack on Poland's power grid in December 2025."),
  S("uk_fix", "Run critical systems? Patch anything facing the internet, lock down remote access, and follow the national cyber centre's guidance.",
    "Run critical systems? Patch anything facing the internet, lock down remote access, and follow the national cyber centre's guidance."),
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    if len(sys.argv) > 2 and sys.argv[2] == "sheet":
        from PIL import Image, ImageDraw
        import render3 as b
        segs = [s for s in st["segments"] if s["scene"] != "outro"]
        tiles = []
        for s in segs:
            dur = 5.0
            for lt in (0, 0.05, 0.2 * dur, 0.5 * dur, dur):
                c = b.background(lt); b.header(c, 0, len(segs), 0.5, lt)
                L = Image.new("RGBA", (k.W, k.H), (0, 0, 0, 0)); k.SCENES[s["scene"]](ImageDraw.Draw(L), lt, dur)
                c.alpha_composite(L); k.caption(c, s["show"].split()[:3], 0, 1)
                tiles.append(c.convert("RGB").resize((216, 384)))
        sh = Image.new("RGB", (216 * 5, 384 * len(segs)))
        for i, t in enumerate(tiles): sh.paste(t, ((i % 5) * 216, (i // 5) * 384))
        sh.save(f"/tmp/sheet_{sys.argv[1]}.jpg", quality=85); print("sheet ok")
    else:
        k.build(st)
