# Jan 2, 2027: reel 89, Fact Check #7 (WhatsApp old phone lists). Facts and sources in captions/2027-01-02.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "phones": dict(slug="89_whatsapp_old_phones_fact_check", set="partydoor", theme="cinema", mood="sea", pill=["FACT CHECK · #7", Y],
  source="SOURCES: WHATSAPP HELP CENTER · GIZBOT · TECH-ISH · PROPAKISTANI · BLEEPINGCOMPUTER · ILLUSTRATION",
  keywords=r"WhatsApp|January|misleading|lists|everywhere|no|new|list|already|months|Android|fine|iPhones|blocked|update|malware|outdated|Settings|General|Software|send", segments=[
   S("WhatsApp is dropping these phones on January first? That's misleading.", "\"WhatsApp is dropping these phones on January 1?\" That's misleading.", "hook", [H(["\"WHATSAPP DROPS", W, 120], ["THESE PHONES JAN 1\"", Y, 120], y=240, at=.0), dict(t="stamp", text="MISLEADING", y=1120, at=.33, px=104, c="#ffc94a")], .36, gap=.35),
   S("Lists of doomed phones are everywhere this week.", beat="lists", impact=.3),
   S("But WhatsApp never published a new list for January.", beat="nolist", impact=.45),
   S("Most phones on those lists were already cut off, months ago.", beat="museum", impact=.5),
   S("On Android six or newer? You're fine.", "On Android 6 or newer? You're fine.", "android", impact=.5),
   S("Here's what the lists miss. WhatsApp says that from January, it will stop working on iPhones with unsafe, outdated software.", beat="scan+blocked", impact=.52),
   S("Why? It found malware infecting outdated iPhones.", beat="malware", impact=.35),
   S("The fix is free. Settings, General, Software Update.", beat="update", impact=.6),
   S("Now send this to whoever sent you the list.", beat="share", impact=.4)]),
}
