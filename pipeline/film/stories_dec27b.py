# Dec 27, 2026, second batch: reels 79, 80 and Cyber 101 #10. Facts and sources in captions/2026-12-27-batch2.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "voda": dict(slug="79_vodafone_customer_breach", set="phoneshop", theme="riso", mood="serious", pill=["CONFIRMED BY VODAFONE", Y],
  source="SOURCES: VODAFONE STATEMENT (DEC 27, 2026) · TECHCRUNCH · ISPREVIEW · DAILY PIONEER · ILLUSTRATION",
  keywords=r"Vodafone|inbox|hackers|22|offline|25,000|bank|account|sort|codes|card|not|real|hang|call|website", segments=[
   S("With Vodafone in the U K? Check your inbox. Hackers got into some customers' records.", "With Vodafone in the UK? Check your inbox. Hackers got into some customers' records.", "hook", [H(["VODAFONE", W, 170], ["CUSTOMERS HIT", Y, 130], y=245, at=.0)], .5),
   S("Vodafone says it found the intruder on December twenty-second, and pulled those systems offline.", "Vodafone says it found the intruder on December 22, and pulled those systems offline.", "intruder+offline", impact=.52),
   S("Fewer than twenty-five thousand people are affected, according to reports.", "Fewer than 25,000 people are affected, according to reports.", "crowd"),
   S("Emails to them list contact details, bank account numbers, sort codes, and part of their card details.", beat="letter", impact=.4),
   S("Passwords and pins were not taken, the emails say.", "Passwords and PINs were not taken, the emails say.", "safe", [lab("NOT TAKEN", W, .1)]),
   S("But with those details, a scam call can sound very real.", beat="scam", impact=.5),
   S("So if your phone company calls, hang up. Then call back, using the number on its own website.", beat="hangup", impact=.35)]),
 "thumbs": dict(slug="80_ai_pin_thumbs_fact_check", set="thumbs", theme="comic", mood="sea", pill=["FACT CHECK · #6", Y],
  source="SOURCES: THE VERGE (DEC 17, 2026) · ANDROID POLICE · THE NEXT WEB · CLAIM BY INTELLIGENCE, THE STARTUP · ILLUSTRATION",
  keywords=r"steal|PIN|thumbs|proof|one|startup|hidden|ten|four|five|tiny|sound|Verge|random|nobody|confirmed|face|fingerprint|send", segments=[
   S("A.I. can steal your pin by watching your thumbs? There's no proof.", "\"AI can steal your PIN by watching your thumbs?\" There's no proof.", "hook", [H(["\"AI STEALS YOUR PIN", W, 120], ["FROM YOUR THUMBS\"", Y, 120], y=240, at=.0), dict(t="stamp", text="NO EVIDENCE", y=1010, at=.42, px=150)], .42, gap=.5),
   S("The viral claim comes from one startup, testing Open A.I.'s newest model.", "The viral claim comes from one startup, testing OpenAI's newest model.", "lab"),
   S("It filmed someone typing, with the screen hidden. It says the A.I. found the code within ten tries, in four out of five videos.", "It filmed someone typing, with the screen hidden. It says the AI found the code within ten tries, in four out of five videos.", "film+score", impact=.55),
   S("But five videos is a tiny test. And the clips had sound.", beat="tiny", impact=.3),
   S("When The Verge tried it, the A.I. did little better than random guesses.", "When The Verge tried it, the AI did little better than random guesses.", "verge", impact=.4),
   S("So far, nobody outside has confirmed it.", beat="nobody"),
   S("Still worried? Use your face or fingerprint in public. And send this to whoever shared it.", beat="share", impact=.3)]),
 "vpn": dict(slug="c101_10_what_is_a_vpn", set="tunnel", theme="film", mood="sea", pill=["CYBER 101 · #10", Y],
  source="SOURCES: US FEDERAL TRADE COMMISSION · EFF SURVEILLANCE SELF-DEFENSE · CENTER FOR DEMOCRACY AND TECHNOLOGY · ILLUSTRATION",
  keywords=r"VPN|not|invisible|provider|see|tunnel|locked|address|company|trust|scams|fake|password|sign|knows|check", segments=[
   S("A V.P.N. does not make you invisible online. Here's what it really does.", "A VPN does not make you invisible online. Here's what it really does.", "hook", [H(["A VPN WON'T", W, 150], ["MAKE YOU INVISIBLE", Y, 120], y=245, at=.0)], .5),
   S("Normally, your internet provider can see which sites you visit.", beat="road"),
   S("A V.P.N. is like a private tunnel. Your traffic goes in locked, and they can't see where it's headed.", "A VPN is like a private tunnel. Your traffic goes in locked, and they can't see where it's headed.", "enter+inside", [H(["VPN", Y, 200], ["A PRIVATE TUNNEL", W, 110], y=240, at=.0, to=.5)], .05),
   S("It comes out at the V.P.N.'s own server. So sites see its address, not yours.", "It comes out at the VPN's own server. So sites see its address, not yours.", "exit"),
   S("But now the V.P.N. company can see where you go. So pick one you trust.", "But now the VPN company can see where you go. So pick one you trust.", "keeper", impact=.3),
   S("Sign in to an account, and that site still knows it's you.", beat="signin"),
   S("And it won't stop scams. Type your password on a fake site, and it's still gone.", beat="fake", impact=.6),
   S("It's handy on Wi-Fi you don't trust. Just check who runs it first.", beat="cafe")]),
}
