# Jan 2, 2027: reel 90, family secret word vs AI voice clones. Facts and sources in captions/2027-01-02-family-word.md
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "word": dict(slug="90_family_secret_word", set="momcall", theme="cinema", mood="serious", pill=["SEND TO FAMILY", Y],
  source="SOURCES: FBI ALERT I-120324-PSA (DEC 2024) · MCAFEE VOICE CLONE TEST (2023) · FORTUNE (OCT 2026) · ILLUSTRATION",
  keywords=r"voice|isn't|copy|AI|three|seconds|birthday|secret|never|FBI|word|out|loud|Hang|back|family|scammer", segments=[
   S("Your mom calls you, crying. It's her voice. But it isn't her.", beat="hook", ov=[H(["IT'S HER VOICE", W, 130], ["IT'S NOT HER", R_, 170], y=240, at=.0)], impact=.72),
   S("Scammers can copy a voice with A.I. In one test, three seconds of audio was enough.", "Scammers can copy a voice with AI. In one test, three seconds of audio was enough.", "machine+timer", impact=.55),
   S("That's one birthday video you posted.", beat="cake"),
   S("But A.I. can't copy a secret it has never heard.", "But AI can't copy a secret it has never heard.", "secret", impact=.55),
   S("So do what the F B I recommends. Pick a secret family word. Say it out loud. Never post it.", "So do what the FBI recommends. Pick a secret family word. Say it out loud. Never post it.", "table+whisper", impact=.3),
   S("Next time a call feels wrong, ask for the word.", beat="ask", ov=[H(["WHAT'S THE", W, 110], ["SECRET WORD?", Y, 150], y=250, at=.3)], impact=.6),
   S("No word? Hang up. Then call them back yourself.", beat="hang+callback", impact=.25),
   S("Now send this to your family, before a scammer calls them.", beat="share", impact=.4)])}
