# 2026-12-08 (second batch): Exchange Server zero-day CVE-2026-145693.
import sys
import render4 as k
import render_pqc as P
import render_today as T
import platform_cfg as PF
from render import tts, ease_back, SR

W = k.W
ACC, TEXT, DARK, SURF, LINE, MUTED, RED, GREEN, YEL = k.ACC, k.TEXT, k.DARK, k.SURF, k.LINE, k.MUTED, k.RED, k.GREEN, k.YEL
head, body, mono, big_label = k.head, k.body, k.mono, k.big_label
pop, tag, stamp, card_list = P.pop, P.tag, P.stamp, P.card_list
box, stamp_at = T.box, T.stamp_at

def envelope(d, cx, cy, w, col=TEXT, flap=DARK):
    w = max(40, int(w)); h = int(w * 0.64)
    box(d, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, fill=col)
    d.line((cx - w // 2, cy - h // 2, cx, cy + h // 12), fill=flap, width=8)
    d.line((cx, cy + h // 12, cx + w // 2, cy - h // 2), fill=flap, width=8)

def sc_x_hook(d, lt, dur):
    big_label(d, 220, "YOUR OWN EMAIL SERVER?", TEXT, 70)
    k.server(d, W // 2, 600, max(60, int(300 * pop(lt, 0))), 1.0)
    envelope(d, 800, 480, 220 * pop(lt, 0.4), YEL)
    if lt > dur * 0.55: tag(d, W // 2, 1000, "MICROSOFT EXCHANGE", RED, TEXT, 58)

def sc_x_zero(d, lt, dur):
    tag(d, W // 2, 220, "CVE-2026-145693", SURF, ACC, 46)
    d.text((W // 2, 450), "9.3", font=head(210), fill=RED, anchor="mm")
    d.text((W // 2, 600), "CRITICAL, OUT OF 10", font=head(52), fill=TEXT, anchor="mm")
    if lt > dur * 0.35: tag(d, W // 2, 760, "BEING EXPLOITED NOW", RED, TEXT, 56)
    stamp_at(d, lt, dur * 0.7, "NO PATCH YET", YEL, y=950, size=88)

def sc_x_mail(d, lt, dur):
    tag(d, W // 2, 220, "OUTLOOK ON THE WEB", SURF, ACC, 46)
    box(d, 130, 320, 950, 800, fill=SURF)
    d.rectangle((130, 320, 950, 385), fill=DARK)
    for i, c in enumerate([RED, YEL, GREEN]): d.ellipse((156 + i * 36, 342, 178 + i * 36, 364), fill=c)
    envelope(d, W // 2, 590, 340 * pop(lt, 0.2), RED if lt > dur * 0.4 else TEXT)
    if lt > dur * 0.4: d.text((W // 2, 750), "crafted email, opened", font=head(40), fill=YEL, anchor="mm")
    if lt > dur * 0.65: tag(d, W // 2, 930, "READ OR SEND MAIL AS YOU", RED, TEXT, 50)

def sc_x_who(d, lt, dur):
    rows = [("Exchange Online", "not affected", GREEN, 0.0), ("Subscription Edition", "affected", RED, 0.35), ("Exchange 2016 / 2019", "no patch coming", RED, 0.65)]
    big_label(d, 230, "WHO IS EXPOSED", TEXT, 76)
    for i, (name, state, col, at) in enumerate(rows):
        if lt >= dur * at:
            y = 440 + i * 210
            box(d, 130, y - 75, 950, y + 75, fill=SURF, sh=col)
            d.text((170, y - 24), name, font=head(48), fill=TEXT, anchor="lm")
            d.text((170, y + 36), state, font=mono(34), fill=col, anchor="lm")

def sc_x_fix(d, lt, dur):
    card_list(d, 70, 200, 940, "STOPGAP, AUTOMATIC IF", ["EM Service is on", "June 2026 update or later"], lt, 0.2, ACC)
    if lt > dur * 0.65: tag(d, W // 2, 900, "NOT A PERMANENT FIX", YEL, DARK, 52)

def sc_x_verify(d, lt, dur):
    big_label(d, 230, "DON'T ASSUME", YEL, 88)
    card_list(d, 70, 340, 940, "CHECK TODAY", ["Run Exchange Health Checker", "Confirm mitigation applied", "Removed May's? Reapply it", "Offline? Use Microsoft's EOMT"], lt, 0.2, GREEN)

def sc_x_caveat(d, lt, dur):
    tag(d, W // 2, 240, "LIMITS AND UNKNOWNS", SURF, ACC, 44)
    box(d, 110, 340, 970, 780, fill=TEXT)
    d.multiline_text((W // 2, 560), "Stopgap doesn't cover\nInternet Explorer.\nAttackers not named.\nAs of December 8.", font=head(56), fill=DARK, anchor="mm", align="center")

k.SCENES.update({n[3:]: f for n, f in list(globals().items()) if n.startswith("sc_") and callable(f)})

OUT = {"scene": "outro", "say": PF.OUTRO_SAY, "show": PF.OUTRO_SHOW}
STORIES = {
 "exchange": {"slug": "07_exchange_owa_zero_day", "segments": [
  {"scene": "x_hook", "say": "Does your company run its own Exchange email server? Check it today.", "show": "DOES YOUR COMPANY RUN ITS OWN EXCHANGE EMAIL SERVER? CHECK IT TODAY."},
  {"scene": "x_zero", "impact": "0.7", "say": "Microsoft says attackers are already exploiting a new flaw, and there's no patch yet.", "show": "MICROSOFT SAYS ATTACKERS ARE ALREADY EXPLOITING A NEW FLAW, AND THERE'S NO PATCH YET."},
  {"scene": "x_mail", "say": "A crafted email, opened in Outlook on the web, can let an attacker read or send mail as you.", "show": "A CRAFTED EMAIL, OPENED IN OUTLOOK ON THE WEB, CAN LET AN ATTACKER READ OR SEND MAIL AS YOU."},
  {"scene": "x_who", "say": "Exchange Online isn't affected. Subscription Edition is. And 2016 and 2019 are out of support, so no patch is coming.", "show": "EXCHANGE ONLINE ISN'T AFFECTED. SUBSCRIPTION EDITION IS. AND 2016 AND 2019 ARE OUT OF SUPPORT, SO NO PATCH IS COMING."},
  {"scene": "x_fix", "say": "If you run Subscription Edition, Microsoft's stopgap applies automatically, when the E M Service is on and you have the June update or later.", "show": "IF YOU RUN SUBSCRIPTION EDITION, MICROSOFT'S STOPGAP APPLIES AUTOMATICALLY, WHEN THE EM SERVICE IS ON AND YOU HAVE THE JUNE UPDATE OR LATER."},
  {"scene": "x_verify", "impact": "0.1", "say": "Don't assume. Confirm it with Exchange Health Checker, especially if you removed May's mitigation.", "show": "DON'T ASSUME. CONFIRM IT WITH EXCHANGE HEALTH CHECKER, ESPECIALLY IF YOU REMOVED MAY'S MITIGATION."},
  {"scene": "x_caveat", "say": "That stopgap doesn't cover Internet Explorer, and Microsoft hasn't named the attackers.", "show": "THAT STOPGAP DOESN'T COVER INTERNET EXPLORER, AND MICROSOFT HASN'T NAMED THE ATTACKERS."},
  OUT]},
}

if __name__ == "__main__":
    st = STORIES[sys.argv[1]]
    for s in st["segments"]:
        if isinstance(s.get("impact"), str): s["impact"] = float(s["impact"]) * len(tts(s["say"])) / SR
    k.build(st)
