# Reel 68 (Dec 23, 2026), storybook theme. Claude drops DSA and finite field DH on Jan 4, 2027. Facts: Anthropic customer email + claude.com docs, Dec 23.
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "dh": dict(slug="68_claude_drops_old_encryption", set="winter", theme="storybook", pill=["CONFIRMED · ANTHROPIC", Y],
  source="SOURCES: ANTHROPIC CUSTOMER EMAIL · CLAUDE.COM DOCS (DEC 2026) · NSA ADVISORY (DEC 2026)",
  keywords=r"January|DSA|Diffie|size|notice|fail|Azure|CodeCommit|HTTPS|newer|4\.|NSA",
  segments=[
   S("Does Claude connect to your servers? Check them before January fourth.", "Does Claude connect to your servers? Check them before January 4.", "hook", [H(["CLAUDE IS DROPPING", W, 118], ["OLD ENCRYPTION", Y, 140], y=240, at=.02)], .45),
   S("Anthropic is ending support for two old standards. First, D S A signatures.", "Anthropic is ending support for two old standards. First, DSA signatures.", "seal", impact=.14),
   S("And the original Diffie Hellman key exchange.", "And the original Diffie-Hellman key exchange.", "shake", ov=[H(["DIFFIE-HELLMAN", W, 130], y=270, at=.05)]),
   S("Diffie Hellman goes at every key size. Anthropic says that's stricter than recent N S A guidance.", "Diffie-Hellman goes at every key size. Anthropic says that's stricter than recent NSA guidance.", "sizes+bars", ov=[H(["GONE AT", W, 130], ["ANY KEY SIZE", Y, 160], y=240, at=.06, to=.5)], impact=.13),
   S("Most people won't notice.", beat="cross"),
   S("But if a server supports nothing newer, Claude's connection can fail.", beat="snap", ov=[H(["CONNECTION", W, 140], ["CAN FAIL", R_, 170], y=240, at=.36)], impact=.3),
   S("In Cowork, git over S S H also stops working with Azure Dev Ops and A W S Code Commit. Use H T T P S instead.", "In Cowork, git over SSH also stops working with Azure DevOps and AWS CodeCommit. Use HTTPS instead.", "rail+arrive", impact=.16),
   S("So ask whoever runs your servers to add a newer method. The deadline is January fourth.", "So ask whoever runs your servers to add a newer method. The deadline is January 4.", "swap+date", impact=.27),
  ]),
}
