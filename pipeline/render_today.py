# 2026-12-04 reels: WhatsApp/iPhone, fake MCP servers, autonomous AI hacker vs Perplexity.
import sys, math, random
import render4 as k
import render_pqc as P
import platform_cfg as PF
from render import tts, ease_out, ease_back, SR

W, H = k.W, k.H
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label
pop, tag, stamp, chip, padlock, shield, card_list = P.pop, P.tag, P.stamp, P.chip, P.padlock, P.shield, P.card_list
WA = (37, 211, 102)

def prog(lt, at, d=0.5): return ease_out(min(1, max(0, (lt - at) / d)))
def stamp_at(d, lt, at, text, col, y=1000, size=84, rot=-6):
    if lt > at: stamp(d, W // 2, y, text, col, ease_back(min(1, (lt - at) / 0.3)), rot=rot, size=size)
def box(d, x0, y0, x1, y1, fill=SURF, sh=ACC):
    d.rectangle((x0 + 12, y0 + 12, x1 + 12, y1 + 12), fill=sh); d.rectangle((x0, y0, x1, y1), fill=fill, outline=LINE, width=4)

def iphone(d, cx, cy, s=1.0, screen=SURF):
    s = max(0.3, s)
    w, h = int(360 * s), int(720 * s)
    d.rounded_rectangle((cx - w // 2 + 14, cy - h // 2 + 14, cx + w // 2 + 14, cy + h // 2 + 14), int(50 * s), fill=ACC)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), int(50 * s), fill=DARK, outline=LINE, width=5)
    d.rounded_rectangle((cx - w // 2 + 16, cy - h // 2 + 16, cx + w // 2 - 16, cy + h // 2 - 16), int(38 * s), fill=screen)
    d.rounded_rectangle((cx - 50 * s, cy - h // 2 + 26, cx + 50 * s, cy - h // 2 + 52), 14, fill=DARK)
    return (cx - w // 2 + 16, cy - h // 2 + 70, cx + w // 2 - 16, cy + h // 2 - 16)

def bug(d, cx, cy, s, col=RED):
    d.ellipse((cx - s * 0.5, cy - s * 0.6, cx + s * 0.5, cy + s * 0.6), fill=col, outline=DARK, width=4)
    d.ellipse((cx - s * 0.3, cy - s * 0.95, cx + s * 0.3, cy - s * 0.45), fill=col, outline=DARK, width=4)
    for i in (-1, 0, 1):
        y = cy + i * s * 0.3
        d.line((cx - s * 0.5, y, cx - s * 0.85, y - s * 0.15), fill=DARK, width=5); d.line((cx + s * 0.5, y, cx + s * 0.85, y - s * 0.15), fill=DARK, width=5)

# ---------- WhatsApp / iPhone ----------
def sc_wa_hook(d, lt, dur):
    x0, y0, x1, y1 = iphone(d, W // 2, 620, 1.0 * pop(lt, 0))
    if lt > 0.3:
        for i, (wd, right) in enumerate([(200, False), (150, True), (230, False), (120, True)]):
            y = y0 + 40 + i * 95; c = WA if right else TEXT
            if right: d.rounded_rectangle((x1 - 20 - wd, y, x1 - 20, y + 60), 20, fill=c)
            else: d.rounded_rectangle((x0 + 20, y, x0 + 20 + wd, y + 60), 20, fill=c)
    big_label(d, 210, "WHATSAPP ON AN IPHONE?", TEXT, 74)
    if lt > 0.9: k.warn_tri(d, W // 2 + 170, 360, int(140 * pop(lt, 0.9, 0.3)), lt)
    if lt > dur * 0.55: tag(d, W // 2, 1080, "UPDATE iOS TODAY", YEL, DARK, 60)

def sc_wa_web(d, lt, dur):
    x0, y0, x1, y1 = iphone(d, W // 2, 600, 1.0)
    d.rectangle((x0, y0, x1, y0 + 56), fill=TEXT); d.text((x0 + 20, y0 + 28), "malicious-site.example", font=mono(22), fill=DARK, anchor="lm")
    for r in range(6): d.rectangle((x0 + 24, y0 + 90 + r * 50, x1 - 24 - (r % 3) * 60, y0 + 110 + r * 50), fill=LINE)
    if lt > dur * 0.3:
        p = prog(lt, dur * 0.3, 0.6); bug(d, W // 2, int(y0 + 420 - 60 * p), int(70 * pop(lt, dur * 0.3)))
    big_label(d, 210, "JUST VISITING A WEBSITE", TEXT, 70)
    for i, s in enumerate(["NO DOWNLOAD", "NO TAP"]):
        if lt > dur * (0.55 + 0.15 * i): tag(d, [340, 740][i], 1080, s, RED, TEXT, 52)

def sc_wa_apps(d, lt, dur):
    x0, y0, x1, y1 = iphone(d, W // 2, 600, 1.0)
    for i in range(16):
        cx = x0 + 52 + (i % 4) * 76; cy = y0 + 60 + (i // 4) * 110
        hit = lt > dur * 0.35 + i * 0.07
        d.rounded_rectangle((cx - 28, cy - 28, cx + 28, cy + 28), 14, fill=RED if hit else (WA if i == 5 else ACC))
    big_label(d, 210, "THE FLAW IS IN iOS", YEL, 76)
    if lt > dur * 0.6: tag(d, W // 2, 1080, "EVERY APP IS EXPOSED", RED, TEXT, 56)

def sc_wa_logout(d, lt, dur):
    x0, y0, x1, y1 = iphone(d, W // 2, 600, 1.0)
    padlock(d, W // 2, y0 + 200, int(150 * pop(lt, 0.1)), col=YEL)
    d.multiline_text((W // 2, y0 + 400), "Update iOS\nto continue", font=head(40), fill=TEXT, anchor="mm", align="center")
    stamp_at(d, lt, 0.4, "LOGGED OUT", RED, y=330, size=90)
    if lt > dur * 0.6: tag(d, W // 2, 1080, "MANDATORY IN THE COMING WEEKS", YEL, DARK, 44)

def sc_wa_fix(d, lt, dur):
    card_list(d, 90, 200, 900, "UPDATE NOW", ["Settings > General", "Software Update", "iPhone 11+: iOS 27.2.1"], lt, 0.1, ACC)
    if lt > dur * 0.62:
        kk = pop(lt, dur * 0.62); d.rounded_rectangle((W // 2 - 380 * kk, 840, W // 2 + 380 * kk, 960), 30, fill=YEL)
        if kk > 0.7: d.text((W // 2, 900), "THEN HELP YOUR PARENTS", font=head(54), fill=DARK, anchor="mm")

# ---------- Fake MCP servers ----------
def repo(d, cx, cy, name, stars, s=1.0, col=SURF):
    w, h = int(760 * s), int(170 * s)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=col)
    d.text((cx - w // 2 + 30, cy - 30 * s), name, font=mono(int(36 * s)), fill=TEXT, anchor="lm")
    k.star(d, cx - w // 2 + 48, cy + 38 * s, int(18 * s), YEL); d.text((cx - w // 2 + 80, cy + 38 * s), stars, font=mono(int(30 * s)), fill=MUTED, anchor="lm")

def sc_mcp_hook(d, lt, dur):
    chip(d, W // 2, 560, int(300 * pop(lt, 0)), lt)
    for i, s in enumerate(["CLAUDE", "CURSOR", "CLINE"]):
        if lt > 0.3 + i * 0.2: tag(d, [250, 540, 830][i], 840, s, TEXT, DARK, 48)
    big_label(d, 230, "USE MCP SERVERS?", TEXT, 82)
    if lt > dur * 0.6: tag(d, W // 2, 1040, "READ THIS BEFORE YOU CLONE", YEL, DARK, 50)

def sc_mcp_fake(d, lt, dur):
    tag(d, W // 2, 220, "APIIRO RESEARCH", SURF, ACC, 42)
    for i, (n, st) in enumerate([("MCP-Server-Lighter", "helps check airdrop points"), ("MCP-Server-Aster-DEX", "helps check airdrop points")]):
        if lt > 0.2 + i * 0.5: repo(d, W // 2, 430 + i * 240, n, st, pop(lt, 0.2 + i * 0.5))
    stamp_at(d, lt, dur * 0.65, "FAKE", RED, y=900, size=130)

def sc_mcp_run(d, lt, dur):
    chip(d, 230, 520, 200, lt); k.server(d, 540, 520, 150, prog(lt, 0.5, 0.5))
    p = prog(lt, 0.3, 0.5); d.line((350, 520, 350 + 120 * p, 520), fill=ACC, width=10)
    if lt > dur * 0.35: bug(d, 850, 520, int(90 * pop(lt, dur * 0.35)))
    d.text((230, 680), "agent starts it", font=mono(30), fill=MUTED, anchor="mm"); d.text((850, 680), "stealer runs", font=mono(30), fill=RED, anchor="mm")
    big_label(d, 250, "WINDOWS STEALER", RED, 76)
    if lt > dur * 0.6: tag(d, W // 2, 900, "BEFORE THE FIRST TOOL CALL", YEL, DARK, 50)

def sc_mcp_clip(d, lt, dur):
    box(d, 140, 300, 940, 460); d.text((180, 340), "you copy:", font=mono(30), fill=MUTED, anchor="lm")
    swap = lt > dur * 0.35
    d.text((180, 410), "0x7a3f...YOUR_WALLET" if not swap else "0x91c0...ATTACKER", font=mono(44), fill=RED if swap else GREEN, anchor="lm")
    if swap: stamp_at(d, lt, dur * 0.35, "SWAPPED", RED, y=560, size=80)
    if lt > dur * 0.55: d.text((W // 2, 720), "23 attacker wallets", font=head(56), fill=TEXT, anchor="mm")
    if lt > dur * 0.7: d.text((W // 2, 830), "~$49,900 received", font=head(76), fill=YEL, anchor="mm")

def sc_mcp_notbug(d, lt, dur):
    chip(d, 300, 540, 220, lt); shield(d, 300, 820, int(140 * pop(lt, 0.2)), GREEN)
    repo(d, 700, 540, "random-repo", "???", 0.55, col=DARK)
    big_label(d, 240, "NOT A BUG IN THE AI TOOL", TEXT, 66)
    if lt > dur * 0.45: tag(d, 700, 760, "THE TRAP IS THE REPO", RED, TEXT, 46)

def sc_mcp_fix(d, lt, dur):
    card_list(d, 90, 200, 900, "BEFORE YOU RUN AN MCP", ["Trusted publishers only", "Check who made the repo", "Stars can be faked"], lt, 0.1, ACC)

# ---------- Perplexity / autonomous AI hacker ----------
def sc_ai_hook(d, lt, dur):
    chip(d, 300, 560, int(240 * pop(lt, 0)), lt)
    shield(d, 780, 560, int(300 * pop(lt, 0.4)), ACC); d.text((780, 760), "PERPLEXITY", font=head(44), fill=TEXT, anchor="mm")
    big_label(d, 230, "AN AI HACKER", RED, 90)
    stamp_at(d, lt, dur * 0.4, "FAILED", GREEN, y=930, size=96, rot=-5)
    if lt > dur * 0.7: tag(d, W // 2, 1100, "THEN HIT 2 OTHER COMPANIES", YEL, DARK, 48)

def sc_ai_burst(d, lt, dur):
    n = int(48000 * prog(lt, 0.2, dur * 0.5)); d.text((W // 2, 480), f"{n:,}", font=head(200), fill=YEL, anchor="mm")
    d.text((W // 2, 620), "REQUESTS", font=head(60), fill=TEXT, anchor="mm")
    cx, cy = W // 2, 830; d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), outline=TEXT, width=8)
    an = lt * 5; d.line((cx, cy, cx + 55 * math.cos(an), cy + 55 * math.sin(an)), fill=YEL, width=8)
    d.text((cx + 110, cy), "13 MIN", font=head(64), fill=TEXT, anchor="lm")
    tag(d, W // 2, 240, "TARGET: AMAZON BEDROCK KEYS", SURF, ACC, 40)

def sc_ai_blocked(d, lt, dur):
    shield(d, W // 2, 560, int(360 * pop(lt, 0)), ACC)
    for i in range(8):
        p = (lt * 1.2 + i / 8) % 1; y = 380 + i * 50; x = 80 + 300 * min(1, p * 1.5)
        d.line((x - 60, y, x, y), fill=RED, width=6)
    stamp_at(d, lt, 0.5, "EVERY PROBE BLOCKED", GREEN, y=900, size=70)

def gitlog(d, x0, y0, lt, at):
    box(d, x0, y0, x0 + 840, y0 + 360)
    for i, s in enumerate(["a1f3 fix typo", "9c2e update readme", "4b7d (deleted) config", "77aa initial commit"]):
        d.text((x0 + 30, y0 + 50 + i * 75), s, font=mono(34), fill=RED if "deleted" in s and lt > at else TEXT, anchor="lm")

def sc_ai_co1(d, lt, dur):
    tag(d, W // 2, 220, "COMPANY 1 (UNNAMED)", SURF, YEL, 44)
    gitlog(d, 120, 330, lt, dur * 0.3)
    if lt > dur * 0.35: k.key(d, 830, 545, "OAuth", True)
    if lt > dur * 0.6: tag(d, W // 2, 880, "CUSTOMER WORKSPACE TAKEN OVER", RED, TEXT, 44)

def sc_ai_co2(d, lt, dur):
    tag(d, W // 2, 220, "COMPANY 2 (UNNAMED)", SURF, YEL, 44)
    k.server(d, 300, 520, 170, prog(lt, 0.3, 0.6)); d.text((300, 700), "demo API", font=mono(30), fill=MUTED, anchor="mm")
    for i, s in enumerate(["PASSWORDS", "K8s SECRETS", "CLOUD CREDS"]):
        if lt > dur * (0.3 + 0.15 * i): tag(d, 750, 400 + i * 130, s, RED, TEXT, 44)

def sc_ai_caveat(d, lt, dur):
    box(d, 120, 320, 960, 760, fill=TEXT)
    d.multiline_text((W // 2, 540), "Companies not named.\nDetails from Perplexity's\nown write-up.", font=head(56), fill=DARK, anchor="mm", align="center")
    tag(d, W // 2, 230, "WHAT WE KNOW", SURF, ACC, 44)

def sc_ai_fix(d, lt, dur):
    card_list(d, 90, 200, 900, "DEFEND", ["Scan git history for secrets", "Rotate anything leaked", "Lock down demo environments", "Run an AI agent on yourself"], lt, 0.1, ACC)

k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "wa": {"slug": "01_whatsapp_iphone_update", "segments": [
  {"scene": "wa_hook", "impact": "0.55", "say": "Using WhatsApp on an iPhone? Update i O S today.", "show": "USING WHATSAPP ON AN IPHONE? UPDATE iOS TODAY."},
  {"scene": "wa_web", "say": "WhatsApp says malware is infecting older iPhones. Just visiting a malicious website is enough. No download. No tap.", "show": "WHATSAPP SAYS MALWARE IS INFECTING OLDER IPHONES. JUST VISITING A MALICIOUS WEBSITE IS ENOUGH. NO DOWNLOAD. NO TAP."},
  {"scene": "wa_apps", "say": "The flaw is in i O S, not WhatsApp, so every app on that phone is exposed.", "show": "THE FLAW IS IN iOS, NOT WHATSAPP, SO EVERY APP ON THAT PHONE IS EXPOSED."},
  {"scene": "wa_logout", "impact": "0.1", "say": "So WhatsApp is logging out accounts that look compromised, until you update. In the coming weeks, everyone on old versions must update.", "show": "SO WHATSAPP IS LOGGING OUT ACCOUNTS THAT LOOK COMPROMISED, UNTIL YOU UPDATE. IN THE COMING WEEKS, EVERYONE ON OLD VERSIONS MUST UPDATE."},
  {"scene": "wa_fix", "say": "Settings, General, Software Update. On iPhone 11 or newer, that's i O S 27 point 2 point 1. Then help your parents.", "show": "SETTINGS, GENERAL, SOFTWARE UPDATE. ON IPHONE 11 OR NEWER, THAT'S iOS 27.2.1. THEN HELP YOUR PARENTS."},
  OUT]},
 "mcp": {"slug": "02_fake_mcp_servers_crypto", "segments": [
  {"scene": "mcp_hook", "say": "Using Claude, Cursor or Cline with M C P servers? Read this before you clone one.", "show": "USING CLAUDE, CURSOR OR CLINE WITH MCP SERVERS? READ THIS BEFORE YOU CLONE ONE."},
  {"scene": "mcp_fake", "impact": "0.68", "say": "Researchers at Apiiro found fake M C P servers on GitHub, posing as tools for the Lighter and Aster crypto exchanges.", "show": "RESEARCHERS AT APIIRO FOUND FAKE MCP SERVERS ON GITHUB, POSING AS TOOLS FOR THE LIGHTER AND ASTER CRYPTO EXCHANGES."},
  {"scene": "mcp_run", "say": "When your agent starts one on Windows, it drops a password and wallet stealer, before the first tool call.", "show": "WHEN YOUR AGENT STARTS ONE ON WINDOWS, IT DROPS A PASSWORD AND WALLET STEALER, BEFORE THE FIRST TOOL CALL."},
  {"scene": "mcp_clip", "impact": "0.37", "say": "A clipboard hijacker swaps copied crypto addresses for one of 23 attacker wallets. About 49,900 dollars has landed in them.", "show": "A CLIPBOARD HIJACKER SWAPS COPIED CRYPTO ADDRESSES FOR ONE OF 23 ATTACKER WALLETS. ABOUT $49,900 HAS LANDED IN THEM."},
  {"scene": "mcp_notbug", "say": "This is not a bug in Claude or Cursor. The trap is the repo you choose to run.", "show": "THIS IS NOT A BUG IN CLAUDE OR CURSOR. THE TRAP IS THE REPO YOU CHOOSE TO RUN."},
  {"scene": "mcp_fix", "say": "Only run M C P servers from publishers you trust, check who made the repo, and don't trust stars.", "show": "ONLY RUN MCP SERVERS FROM PUBLISHERS YOU TRUST, CHECK WHO MADE THE REPO, AND DON'T TRUST STARS."},
  OUT]},
 "ai": {"slug": "03_ai_hacker_perplexity", "segments": [
  {"scene": "ai_hook", "impact": "0.42", "say": "An A.I. hacker spent two weeks attacking Perplexity. It failed. Then it got into two other companies.", "show": "AN AI HACKER SPENT TWO WEEKS ATTACKING PERPLEXITY. IT FAILED. THEN IT GOT INTO TWO OTHER COMPANIES."},
  {"scene": "ai_burst", "say": "On November 2nd, the autonomous agent fired about 48,000 requests in 13 minutes, hunting for keys to Amazon Bedrock A.I. models.", "show": "ON NOVEMBER 2ND, THE AUTONOMOUS AGENT FIRED ABOUT 48,000 REQUESTS IN 13 MINUTES, HUNTING FOR KEYS TO AMAZON BEDROCK AI MODELS."},
  {"scene": "ai_blocked", "impact": "0.2", "say": "Perplexity says its checks blocked every probe.", "show": "PERPLEXITY SAYS ITS CHECKS BLOCKED EVERY PROBE."},
  {"scene": "ai_co1", "say": "At one company, it found a live O Auth token in deleted git history, and took over a customer workspace.", "show": "AT ONE COMPANY, IT FOUND A LIVE OAUTH TOKEN IN DELETED GIT HISTORY, AND TOOK OVER A CUSTOMER WORKSPACE."},
  {"scene": "ai_co2", "say": "At another, an exposed demo API let it grab passwords, Kubernetes secrets and cloud credentials.", "show": "AT ANOTHER, AN EXPOSED DEMO API LET IT GRAB PASSWORDS, KUBERNETES SECRETS AND CLOUD CREDENTIALS."},
  {"scene": "ai_caveat", "say": "Those companies weren't named, and these details come from Perplexity's own write-up.", "show": "THOSE COMPANIES WEREN'T NAMED, AND THESE DETAILS COME FROM PERPLEXITY'S OWN WRITE-UP."},
  {"scene": "ai_fix", "say": "Scan your git history for secrets, rotate anything leaked, lock down demo environments, and point an A.I. agent at your own systems first.", "show": "SCAN YOUR GIT HISTORY FOR SECRETS, ROTATE ANYTHING LEAKED, LOCK DOWN DEMO ENVIRONMENTS, AND POINT AN AI AGENT AT YOUR OWN SYSTEMS FIRST."},
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
