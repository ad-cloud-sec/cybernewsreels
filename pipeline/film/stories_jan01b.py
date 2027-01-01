# Reel 83, version 3 (Jan 1, 2027): adds the chat-title claim and the lawsuit. Replaces the Dec 30 versions, which were never posted.
from stories_dec30 import S, H, W, Y
STORIES = {
 "claude": dict(slug="83_claude_hidden_device_check", set="fingerprint", theme="neon", mood="dark", pill=["AS OF JAN 1", Y],
  source="SOURCES: ANTHROPIC HELP CENTER · TOM'S HARDWARE · BLEEPINGCOMPUTER · FORBES · COURT FILING (DEC 29 TO 31, 2026) · ILLUSTRATION",
  keywords=r"Claude|hidden|checking|suing|serial|security|VPN|Anthropic|fake|10%|chats|further|sorry|deleting|titles|outside|messages|stopped|answered|allegations|update|rename", segments=[
   S("The Claude app was quietly checking some people's computers. Now, users are suing.", beat="hook", ov=[H(["CLAUDE'S APP HAD A", W, 100], ["HIDDEN CHECK", Y, 150], y=245, at=.0)], impact=.6),
   S("The hidden code could collect serial numbers, security settings, and whether you use a V.P.N.", "The hidden code could collect serial numbers, security settings, and whether you use a VPN.", "scan"),
   S("Anthropic, which makes Claude, says it was a test to catch fake accounts, on fewer than ten percent of personal desktop users.", "Anthropic, which makes Claude, says it was a test to catch fake accounts, on fewer than 10% of personal desktop users.", "fakes"),
   S("It says no chats were read. It has said sorry, ended the test, and says it's deleting the data.", beat="shred"),
   S("Then, a second claim. A researcher says the app also sent the titles of his chats to an outside fraud-checking company.", beat="titles", impact=.3),
   S("Titles, not the messages. Reports say that has stopped. We found no public answer from Anthropic yet.", beat="stopped", impact=.4),
   S("The lawsuit is about the hidden check. These are allegations, not a court finding.", beat="court", impact=.35),
   S("For now, update the app, and rename any chat whose title gives away something private.", beat="update", impact=.4)]),
}
