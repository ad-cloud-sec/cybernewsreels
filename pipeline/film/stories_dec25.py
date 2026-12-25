# Dec 25, 2026: reels 74 and 75. Facts and sources in captions/2026-12-25.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "muse": dict(slug="74_fake_ai_apps_facebook", set="fakeapps", theme="comic", mood="dark", pill=["APPS REMOVED BY APPLE", Y],
  source="SOURCES: HUSSEIN SALEH (DEC 17, 2026) · MALWAREBYTES · BITDEFENDER · ILLUSTRATION",
  keywords=r"fake|Facebook|two-factor|five|Muse|harmless|switch|real|password|code|session|signed|top|ad|removed|known|delete|sign|everywhere", segments=[
   S("This A.I. app wants your Facebook account. And two-factor codes won't stop it.", "This AI app wants your Facebook account. And two-factor codes won't stop it.", "hook", [H(["FAKE AI APP", W, 190], ["WANTS YOUR FACEBOOK", Y, 130], y=240, at=.0)], .5),
   S("A security researcher found five fake Meta apps in Apple's App Store. Some posed as Muse, Meta's new A.I. assistant.", "A security researcher found five fake Meta apps in Apple's App Store. Some posed as Muse, Meta's new AI assistant.", "shelf"),
   S("They looked harmless when Apple checked them. Then someone flipped a switch, from far away.", beat="inspect+flip", impact=.72),
   S("Now the app shows a Facebook login. And here's the trick: the login page is real.", beat="login", ov=[lab("THE REAL PAGE", W, .6)]),
   S("You type your password, and your code. Then, he says, the app grabs your signed-in session.", beat="grab", impact=.68),
   S("Some even paid for the top ad spot in search.", beat="podium", impact=.4),
   S("Apple has removed all five. How many people installed them isn't known.", beat="removed", impact=.25),
   S("Used one? Delete it, sign out everywhere, and then change your password.", beat="fix")]),
 "idcheck": dict(slug="75_id_checker_hacked_coinbase", set="idcheck", theme="cinema", mood="serious", pill=["CONFIRMED BY COINBASE", Y],
  source="SOURCES: COINBASE NOTICE (DEC 18, 2026) · AU10TIX · THESTREET · ESECURITY PLANET · ILLUSTRATION",
  keywords=r"ID|hacked|AU10TIX|flaw|25|Coinbase|names|birth|numbers|links|selfies|confirmed|money|safe|passwords|dropped|Saxo|stop|app", segments=[
   S("You sent your I.D. to prove it's really you. Then the company that checked it got hacked.", "You sent your ID to prove it's really you. Then the company that checked it got hacked.", "hook", [H(["YOU SENT YOUR ID", W, 120], ["THEY GOT HACKED", Y, 126], y=245, at=.0)], .62),
   S("The checker is called Authentics. It found an intruder on November twenty-fifth, who got in through a flaw.", "The checker is called AU10TIX. It found an intruder on November 25, who got in through a flaw.", "archive", impact=.45),
   S("Coinbase says some of its customers were hit. Names, birth dates, and I.D. numbers.", "Coinbase says some of its customers were hit. Names, birth dates, and ID numbers.", "drawers", impact=.45),
   S("The records also held links to I.D. photos and selfies. Whether anyone opened them isn't confirmed.", "The records also held links to ID photos and selfies. Whether anyone opened them isn't confirmed.", "photos"),
   S("Coinbase says customer money is safe, and it saw no sign that passwords were taken.", beat="safe"),
   S("But it has now dropped the checker. And Saxo Bank has warned some of its customers too.", beat="unplug+others", impact=.3),
   S("So if a message asks for a new selfie or I.D., stop. Open the real app, and check there first.", "So if a message asks for a new selfie or ID, stop. Open the real app, and check there first.", "stop", impact=.5)]),
}
