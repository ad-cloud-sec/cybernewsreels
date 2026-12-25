# Cyber 101 #9 reel: the CIA triad as a bakery heist. Facts and sources in cyber101/2026-12-25-cia-triad/reel.md
from stories_dec22 import S, H, Y, W, R_
def R(n, t): return [H([f"RULE {n}", W, 120], [t, Y, 128], y=245, at=.0)]
STORIES = {"cia": dict(slug="c101_09_cia_triad_bakery_heist", set="bakery_reel", theme="storybook", mood="sea", pill=["CYBER 101 · #9", Y],
  source="SOURCES: NIST FIPS 199 · CISA #STOPRANSOMWARE GUIDE · ILLUSTRATION",
  keywords=r"three|rules|one|two|secret|leak|correct|salt|bank|open|blocks|offline|confidentiality|integrity|availability|triad|which|broke", segments=[
   S("Almost every hack breaks one of three rules. Watch this thief break them all.", beat="hook+plan", ov=[H(["3 RULES", W, 200], ["HACKERS BREAK", Y, 130], y=240, at=.0, to=.5)]),
   S("Rule one. Keep it secret. Only the baker sees the recipe.", beat="vault", ov=R(1, "KEEP IT SECRET"), impact=.4),
   S("Too late. Now the whole town has it. That's a data leak.", beat="leak", impact=.05),
   S("Rule two. Keep it correct. He swaps sugar, for salt.", beat="swap", ov=R(2, "KEEP IT CORRECT"), impact=.45),
   S("Nobody notices, until the first bite.", beat="bite", impact=.55),
   S("Same trick as changing the bank details on your bill.", beat="bill", impact=.35),
   S("Rule three. Keep it open. A fake crowd blocks the door.", beat="mob", ov=R(3, "KEEP IT OPEN"), impact=.3),
   S("Real customers can't get in. That's a website knocked offline.", beat="offline", impact=.1),
   S("Confidentiality. Integrity. Availability. Experts call it the C.I.A. triad.", "Confidentiality. Integrity. Availability. Experts call it the CIA triad.", "triad"),
   S("So next time you hear about a hack, ask: which rule broke?", beat="caught", impact=.12, ov=[H(["WHICH RULE", W, 130], ["BROKE?", Y, 170], y=245, at=.55)])])}
