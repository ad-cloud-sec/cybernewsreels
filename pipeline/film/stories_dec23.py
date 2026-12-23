# Dec 23, 2026: reels 65 to 67. First batch with a different theme per reel. Facts and sources in captions/2026-12-23.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "kansas": dict(slug="65_kansas_ai_attack_disaster_emergency", set="kansas", theme="neon", pill=["CONFIRMED BY KANSAS", Y],
  source="SOURCES: KANSAS GOVERNOR'S OFFICE (EO 26-08) · KDOL · GOVTECH · KWCH · KMBC",
  keywords=r"agent|disaster|Kansas|unemployment|personal|2018|Social|bank|offline|thirty|fraudulent|attacker|Freeze|credit", segments=[
   S("Your personal data, taken by an A.I. agent. One U.S. state just called it a disaster.", "Your personal data, taken by an AI agent. One US state just called it a disaster.", "hook", [H(["AI ATTACK", W, 170], ["STATE EMERGENCY", R_, 130], y=235, at=.02)], .5),
   S("Kansas declared a disaster emergency, after an attack on its unemployment system.", beat="seal", impact=.3),
   S("The state says A.I. powered the attack, and that the agent obtained personal information.", "The state says AI powered the attack, and that the agent obtained personal information.", "grab"),
   S("Anyone who filed a claim since July 2018 may be affected. That can include Social Security numbers and bank details.", beat="people", ov=[lab("CLAIMS SINCE JULY 2018", at=.08)]),
   S("The system went offline, so people couldn't file new claims.", beat="shut", impact=.35),
   S("And Kansas says it was one of more than thirty states targeted.", beat="states", ov=[lab("30+ STATES TARGETED", R_, .3)]),
   S("So far, officials report no fraudulent claims. No attacker has been named.", beat="trail"),
   S("Filed a claim there? Freeze your credit, and watch your bank account.", beat="freeze", impact=.2)]),
 "iphone": dict(slug="66_iphone_backup_zero_day_update", set="iphone", theme="comic", mood="sea", pill=["CONFIRMED BY APPLE", Y],
  source="SOURCES: APPLE SECURITY NOTES (IOS 27.3.1) · CISA · 9TO5MAC · BETANEWS",
  keywords=r"iPhone|update|skip|backups|booby|code|sophisticated|specific|wait|Christmas|Settings|Software|27", segments=[
   S("Your iPhone has an update waiting. Don't skip this one.", beat="hook", ov=[H(["IPHONE USERS", W, 150], ["UPDATE NOW", Y, 190], y=235, at=.02)], impact=.5),
   S("Apple just fixed a hole in the part that handles your backups.", beat="belt"),
   S("A booby-trapped file could let an attacker run code on your phone.", beat="trap+code", impact=.2),
   S("Apple says it may have been used in an extremely sophisticated attack, against specific people.", beat="target", ov=[lab("TARGETED ATTACK", R_, .35)]),
   S("So this wasn't aimed at everyone. But the fix is out now, so don't wait.", beat="patch", impact=.3),
   S("U.S. federal agencies have until Christmas Day to install it.", "US federal agencies have until Christmas Day to install it.", "xmas", impact=.3),
   S("Open Settings, then General, then Software Update. Look for twenty seven point three point one.", "Open Settings, then General, then Software Update. Look for 27.3.1.", "settings", ov=[lab("iOS 27.3.1", at=.6)])]),
 "postal": dict(slug="67_us_postal_service_cyberattack", set="postal", theme="woodblock", mood="sea", pill=["CONFIRMED BY USPS", Y],
  source="SOURCES: USPS STATEMENT VIA REUTERS AND BLEEPINGCOMPUTER · CYBERSCOOP",
  keywords=r"package|Postal|cyberattack|Cabal|claims|customer|verified|contained|moving|fake|texts|link|tracking|official", segments=[
   S("Waiting for a Christmas package? The U.S. Postal Service just confirmed a cyberattack.", "Waiting for a Christmas package? The US Postal Service just confirmed a cyberattack.", "hook+crack", [H(["US POSTAL SERVICE", W, 122], ["CYBERATTACK", Y, 180], y=235, at=.02)], .62),
   S("A group calling itself The Cabal claims it stole customer, employee and financial records.", beat="cabal", ov=[lab("CLAIM, NOT VERIFIED", R_, .2)]),
   S("The Postal Service hasn't said whether any data was taken.", beat="unknown", impact=.45),
   S("It does say the attack is contained, and the mail is still moving.", beat="flow"),
   S("But news like this is perfect cover for fake delivery texts.", beat="lure", impact=.3),
   S("Don't tap the link. Type your tracking number into the official site yourself.", beat="official")]),
}
