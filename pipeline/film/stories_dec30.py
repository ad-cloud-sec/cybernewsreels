# Dec 30, 2026: reels 81 to 84. Facts and sources in captions/2026-12-30.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "google": dict(slug="81_google_gemini_code_stolen", set="gemcore", theme="cinema", mood="serious", pill=["CONFIRMED BY GOOGLE", Y],
  source="SOURCES: GOOGLE STATEMENT AND ALPHABET SEC FILING (DEC 29, 2026) · BLEEPINGCOMPUTER · WASHINGTON POST · ILLUSTRATION",
  keywords=r"Google|hacker|stole|Gemini|Christmas|login|Hydrogen|Carbon|two|no|weights|brain|fake|alerts", segments=[
   S("Google just confirmed it. A hacker stole code from its Gemini A.I.", "Google just confirmed it. A hacker stole code from its Gemini AI.", "hook", [H(["GEMINI CODE", W, 150], ["STOLEN", R_, 190], y=240, at=.0)], .5),
   S("It happened on Christmas Eve and Christmas Day, inside a cloud space used for testing.", beat="xmas"),
   S("Google says the way in was a weakness involving one employee's login.", beat="key", impact=.5),
   S("The thief copied code from two models. Gemini four Hydrogen, and Gemini four Carbon.", "The thief copied code from two models. Gemini 4 Hydrogen, and Gemini 4 Carbon.", "copy", impact=.35),
   S("Google sees no sign that customer or user data was touched.", beat="safe"),
   S("But it hasn't said if the weights, the A.I.'s trained brain, were taken too.", "But it hasn't said if the weights, the AI's trained brain, were taken too.", "brain", impact=.4),
   S("So don't panic about your account. Just watch for fake Google alerts using this news.", beat="alert", impact=.6)]),
 "wyoming": dict(slug="82_wyoming_cyber_emergency", set="wyoming", theme="woodblock", mood="serious", pill=["OFFICIAL · DEC 28", Y],
  source="SOURCES: WYOMING EXECUTIVE ORDER 2026-13 · WYOMING PUBLIC MEDIA · ABC NEWS · BLEEPINGCOMPUTER · ILLUSTRATION",
  keywords=r"US|state|emergency|hackers|four|Christmas|2|AI|personal|websites|dark|National|Guard|fourth|wyo", segments=[
   S("A whole U.S. state just declared an emergency, because of hackers.", "A whole US state just declared an emergency, because of hackers.", "hook", [H(["STATE OF", W, 130], ["EMERGENCY", R_, 170], y=245, at=.0)], .4),
   S("Wyoming and one of its suppliers were hit four times in December. The last one came at two A.M. on Christmas Day.", "Wyoming and one of its suppliers were hit four times in December. The last one came at 2 AM on Christmas Day.", "four+night", impact=.55),
   S("Officials say A.I. helped with two of the attacks, because they were so fast and skilled.", "Officials say AI helped with two of the attacks, because they were so fast and skilled.", "machine", impact=.25),
   S("Some personal information was taken. The state is still working out whose.", beat="files"),
   S("Several state websites went dark. And the National Guard was called in to help.", beat="dark+guard", impact=.25),
   S("It's now the fourth state to declare an emergency over attacks like these.", beat="states", impact=.45),
   S("Live there? Check that a link ends in why-oh dot gov, before you click.", "Live there? Check that a link ends in wyo.gov, before you click.", "link", impact=.45)]),
 "claude": dict(slug="83_claude_hidden_device_check", set="fingerprint", theme="neon", mood="dark", pill=["AS OF DEC 30", Y],
  source="SOURCES: ANTHROPIC HELP CENTER · CYBERSCOOP · BLEEPINGCOMPUTER · ENGADGET · PANEWS (DEC 28 TO 30, 2026) · ILLUSTRATION",
  keywords=r"Claude|hidden|checking|computers|serial|security|VPN|130|Anthropic|fake|ten|10%|chats|further|sorry|deleting|two|yet|update", segments=[
   S("The Claude app was quietly checking some people's computers. Then users found the hidden code.", beat="hook", ov=[H(["CLAUDE'S APP HAD A", W, 100], ["HIDDEN CHECK", Y, 150], y=245, at=.0)], impact=.6),
   S("It collected things like serial numbers, security settings, and whether you use a V.P.N.", "It collected things like serial numbers, security settings, and whether you use a VPN.", "scan"),
   S("Researchers counted more than a hundred and thirty data points it could gather.", "Researchers counted more than 130 data points it could gather.", "count", impact=.45),
   S("Anthropic, which makes Claude, says it was a test to catch fake accounts, on fewer than ten percent of personal desktop users.", "Anthropic, which makes Claude, says it was a test to catch fake accounts, on fewer than 10% of personal desktop users.", "fakes"),
   S("It says no chats were read. But it admits the code could have reached further than it needed to.", beat="reach", impact=.55),
   S("It has said sorry, ended the test, and says it's deleting the data.", beat="shred"),
   S("But a developer now says the updated app still has two other device checks. Anthropic hasn't answered that yet.", beat="more", impact=.35),
   S("For now, update the app, and check what it's allowed to see.", beat="update", impact=.4)]),
 "blackboard": dict(slug="84_blackboard_global_outage", set="campus", theme="storybook", mood="sea", pill=["CONFIRMED BY BLACKBOARD", Y],
  source="SOURCES: BLACKBOARD STATEMENT TO CUSTOMERS · TECHRADAR · ITDAILY · BLEEPINGCOMPUTER (DEC 27 TO 29, 2026) · ILLUSTRATION",
  keywords=r"locked|Blackboard|break-in|lessons|grades|exams|26|intruders|offline|everywhere|one|login|35|January|back|data|fake|emails", segments=[
   S("Students around the world got locked out of class. Blackboard had a break-in.", beat="hook", ov=[H(["CLASS IS", W, 150], ["LOCKED", Y, 200], y=240, at=.0)], impact=.55),
   S("It's the site many universities use for lessons, grades and exams.", beat="uses"),
   S("On December twenty-sixth, the company found intruders inside. So it took everything offline, everywhere.", "On December 26, the company found intruders inside. So it took everything offline, everywhere.", "intruder+plug", impact=.6),
   S("The way in was a setup problem with single sign-on. That's one login that opens many doors.", "The way in was a setup problem with single sign-on. That's one login that opens many doors.", "onekey", impact=.6),
   S("Thirty-five hours later, it was still down. Right before January exams.", "35 hours later, it was still down. Right before January exams.", "clock", impact=.2),
   S("Most schools are back now. But some may have had data taken, and we don't know which.", beat="back"),
   S("Students, watch for fake emails about grades or logins. Go to your university's own site instead.", beat="mail", impact=.35)]),
}
