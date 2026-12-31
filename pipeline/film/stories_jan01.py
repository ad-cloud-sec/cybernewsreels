# Jan 1, 2027: reels 87 and 88, plus an Instagram Story. Facts and sources in captions/2027-01-01.md
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "iphone": dict(slug="87_iphone_password_thief", set="p7thief", theme="noir", mood="serious", pill=["REPORTED BY IVERIFY", Y],
  source="SOURCES: IVERIFY THREAT INTELLIGENCE (DEC 29, 2026) · THE HACKER NEWS · BRANDEFENSE · ILLUSTRATION",
  keywords=r"iPhone|passwords|thousands|90|infected|fake|Google|ads|notes|crypto|hides|logos|pixels|old|latest|protected|Settings|General|Software|Update", segments=[
   S("If your iPhone is out of date, one bad website could steal your saved passwords.", beat="hook", ov=[H(["IPHONES", W, 170], ["ROBBED", R_, 230], y=235, at=.0)], impact=.45),
   S("Security firm eye-Verify says thousands are already infected, in more than ninety countries.", "Security firm iVerify says thousands are already infected, in more than 90 countries.", "world", impact=.4),
   S("The trap? Fake video and book sites. One was even pushed through Google ads.", beat="trap", impact=.4),
   S("Then the malware grabs your saved passwords, your notes, and your crypto wallets.", beat="grab", impact=.3),
   S("Here's the clever part. It hides its secret server list inside the pixels of famous logos.", beat="picture+pixels", impact=.5),
   S("Those brands did nothing wrong. Thieves just copied their pictures.", beat="copy"),
   S("The good news? It needs an old version of iOS. The latest update protects you.", "The good news? It needs an old version of iOS. The latest update protects you.", "shield", impact=.6),
   S("So check yours now. Settings. General. Software Update.", beat="settings", impact=.75)]),
 "woolies": dict(slug="88_woolworths_billion_dollar_hack", set="supermarket", theme="comic", mood="dark", pill=["CONFIRMED BY WOOLWORTHS", Y],
  source="SOURCES: WOOLWORTHS GROUP ASX UPDATE (DEC 31, 2026) · AP · ABC NEWS AUSTRALIA · ILLUSTRATION",
  keywords=r"supermarket|billion|23|hackers|Woolworths|biggest|twice|hand|bare|Christmas|farmers|rot|14|million|half|birthdays|payment|January|fake|yourself", segments=[
   S("Hackers just cost one supermarket a billion dollars in sales. In twenty-three days.", "Hackers just cost one supermarket a billion dollars in sales. In 23 days.", "hook", [H(["A$1 BILLION", Y, 215], ["GONE IN 23 DAYS", W, 120], y=235, at=.0)], .45),
   S("It's Woolworths, Australia's biggest supermarket chain. And it was hit twice in one week.", beat="twice", impact=.6),
   S("Warehouse staff had to check stock by hand. And in some areas, shelves went bare before Christmas.", beat="hand+shelf", impact=.55),
   S("Some farmers left their crops to rot, because they couldn't find another buyer.", beat="farm"),
   S("The hackers also reached details of about fourteen million customers. That's about half the country.", "The hackers also reached details of about 14 million customers. That's about half the country.", "crowd", impact=.4),
   S("Names, addresses, birthdays. But not payment details.", beat="cards", impact=.6),
   S("Online shopping still isn't back. The company expects it by the end of January.", beat="cart"),
   S("So if a shop you use gets hacked, expect fake refund texts. Don't tap. Go to the real site yourself.", beat="scam", impact=.55)]),
 "story": dict(slug="story_iphone_check", set="p7thief", theme="noir", mood="serious", pill=["NEW YEAR CHECK", Y],
  source="SOURCE: IVERIFY (DEC 29, 2026) · ILLUSTRATION", keywords=r"iPhone|thousands|infected|Settings|General|Software|Update|reel", segments=[
   S("New year, first job. Check your iPhone.", beat="hook", ov=[H(["CHECK YOUR", W, 150], ["IPHONE", R_, 230], y=240, at=.0)], impact=.3),
   S("Thousands of outdated iPhones were caught sending data to thieves.", beat="grab", impact=.3),
   S("Settings. General. Software Update.", beat="settings", impact=.7),
   S("The full story is in our new reel.", beat="shield", ov=[H(["NEW REEL", W, 150], ["ON OUR PAGE", R_, 150], y=235, at=.0)], impact=.6)]),
}
