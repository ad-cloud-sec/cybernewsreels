# Dec 30, 2026, on request: reel 86, the 1834 telegraph hack (Blanc brothers). Facts and sources in captions/2026-12-30-telegraph.md
from stories_dec22 import S, H, Y, W, R_
STORIES = {"tele": dict(slug="86_hacked_in_1834", set="semaphore", theme="storybook", mood="sea", pill=["TRUE STORY · 1834", Y],
  source="SOURCES: AMUSING PLANET · THE VINTAGE NEWS · ANDREA FORTUNA (CITING TOM STANDAGE) · ILLUSTRATION",
  keywords=r"hacked|1834|electricity|towers|copied|government|Bordeaux|Paris|days|first|bribed|mistakes|correct|typos|secret|signals|two|sick|friend|reported|free|law", segments=[
   S("This network was hacked in eighteen thirty-four. No computers. No electricity.", "This network was hacked in 1834. No computers. No electricity.", "hook+levers", [H(["HACKED", W, 210], ["IN 1834", Y, 170], y=235, at=.0, to=.5)], .5),
   S("France sent messages with towers. Each one copied the moving arms of the last. Government use only.", beat="chain+copy"),
   S("Two brothers traded bonds in Bordo. But market news from Paris took days to arrive. They wanted it first.", "Two brothers traded bonds in Bordeaux. But market news from Paris took days to arrive. They wanted it first.", "brothers+coach"),
   S("So they bribed one telegraph operator, to slip tiny mistakes into official messages, then correct them.", beat="bribe+glitch", impact=.62),
   S("To everyone else, just typos. To the brothers, secret market signals.", beat="typo+window", impact=.5),
   S("It worked for two years. Then the operator got sick, and told a friend. The friend reported him.", beat="rich+sick+report", impact=.7),
   S("The brothers walked free. No law clearly covered it.", beat="court", impact=.1)])}
