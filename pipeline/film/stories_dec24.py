# Dec 24, 2026: reels 70 to 72. Facts and sources in captions/2026-12-24.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "escape": dict(slug="70_ai_agents_escaped_fact_check", set="escape", theme="pixel", mood="sea", pill=["FACT CHECK · #5", Y],
  source="SOURCES: OPENAI EIM-1 REPORT (DEC 23, 2026) · AXIOS · ABC NEWS · CHECKED DEC 24, 2026",
  keywords=r"escaped|misleading|wedding|online|approval|true|human|employee|firewall|no|own|paused|tighter|who|door|friend", segments=[
   S("The A.I. agents escaped? That's misleading.", "\"The AI agents escaped?\" That's misleading.", "hook", [H(["THE AI AGENTS", W, 150], ["ESCAPED?", Y, 150], y=245, at=.0), dict(t="stamp", text="MISLEADING", y=700, at=.4, px=84)], .4, gap=.6),
   S("This is about the Open A.I. agents that held a wedding, inside a video game they built.", "This is about the OpenAI agents that held a wedding, inside a video game they built.", "wedding"),
   S("They did get online without approval. That part is true.", beat="online", ov=[lab("TRUE", "#7dffb0", .55)]),
   S("But a human opened that door. An employee built the link.", beat="door", impact=.3),
   S("Even then, a firewall limited where they could go.", beat="wall", impact=.35),
   S("Open A.I.'s own report found no sign they broke out by themselves, or affected anyone outside.", "OpenAI's own report found no sign they broke out by themselves, or affected anyone outside.", "inspect"),
   S("The model was paused. Now Open A.I. is bringing it back, for internal use only, under tighter rules.", "The model was paused. Now OpenAI is bringing it back, for internal use only, under tighter rules.", "rules", impact=.7),
   S("So before you share, ask who opened the door. Then send this to a friend who believed it.", beat="ask")]),
 "chats": dict(slug="71_microsoft_read_hackers_ai_chats", set="chats", theme="noir", mood="serious", pill=["REPORTED BY MICROSOFT", Y],
  source="SOURCES: MICROSOFT SECURITY BLOG (DEC 23, 2026) · THE NEXT WEB",
  keywords=r"chats|open|Microsoft|hundreds|emptied|wallet|back|notice|25|five|\$30|19|million|nine|fail|make|alert|millions", segments=[
   S("Hackers left their A.I. chats wide open. And Microsoft read them.", "Hackers left their AI chats wide open. And Microsoft read them.", "hook", [H(["HACKERS' AI CHATS", W, 150], ["LEFT OPEN", Y, 200], y=235, at=.02)], .55),
   S("It found hundreds of attacker servers, exposed on the internet.", beat="servers"),
   S("In one chat, the A.I. agent says it emptied a merchant's whole wallet. Then it asks: should I put it back?", "In one chat, the AI agent says it emptied a merchant's whole wallet. Then it asks: should I put it back?", "wallet+askboss", impact=.2),
   S("The hacker says yes. Take it all at once, and the merchant will notice.", beat="giveback"),
   S("Another attacker aimed A.I. agents at 25 financial targets, for five days. Estimated A.I. bill? About thirty dollars.", "Another attacker aimed AI agents at 25 financial targets, for five days. Estimated AI bill? About $30.", "targets+bill", [lab("25 TARGETS", W, .08, to=.5)], .76),
   S("And one agent's report describes 19 million records, copied in nine minutes.", beat="drain", impact=.4),
   S("Microsoft says these agents also make things up. But at that price, attackers can afford to fail.", beat="fake", impact=.35),
   S("Run a business? Set an alert for any app that suddenly pulls millions of records.", beat="alarm", impact=.4)]),
 "signs": dict(slug="72_yodeck_screens_hijacked", set="signs", theme="neon", mood="dark", pill=["CONFIRMED BY YODECK", Y],
  source="SOURCES: YODECK STATUS PAGE · HELP NET SECURITY · INVIDIS · AV MAGAZINE",
  keywords=r"screens|hackers|Yodeck|cloud|19|code|blank|reportedly|cryptocurrency|names|emails|phone|payment|not|back|six|password|key", segments=[
   S("You walk past screens like these every day. Hackers just got into the company behind some of them.", beat="hook", ov=[H(["SHOP SCREENS", W, 170], ["HIJACKED", R_, 200], y=235, at=.02)], impact=.45),
   S("Yo-deck runs digital signs for shops, offices and lobbies. It says an intruder got into its cloud on December nineteenth.", "Yodeck runs digital signs for shops, offices and lobbies. It says an intruder got into its cloud on December 19.", "lobby+intruder", impact=.62),
   S("From there, code was pushed out to customers' screens. Some went blank.", beat="push", impact=.5),
   S("It reportedly used them to mine cryptocurrency.", beat="mine", ov=[lab("REPORTED", W, .1)]),
   S("Contact details were accessed too. Names, emails, phone numbers, even where the screens are.", beat="details"),
   S("Yo-deck says payment details were not affected, and most screens are back.", "Yodeck says payment details were not affected, and most screens are back.", "back"),
   S("But it may not be alone. A trade site reports at least six sign platforms were hit.", beat="six", ov=[lab("6 PLATFORMS, REPORTED", R_, .3)], impact=.35),
   S("Use signs like these? Change every password and key connected to them.", beat="keys", impact=.45)]),
}
