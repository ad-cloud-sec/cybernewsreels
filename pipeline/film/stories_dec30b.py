# Dec 30, 2026, reel 85, on request: the 1903 Marconi demo hack. Facts and sources in captions/2026-12-30-marconi.md
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "marconi": dict(slug="85_first_hack_1903_magician", set="marconi", theme="film", mood="sea", pill=["HACK HISTORY · 1903", Y],
  source="SOURCES: ROYAL INSTITUTION · NPR · WNYC · EVENING POST (1903) · ILLUSTRATION",
  keywords=r"first|hack|1903|hacker|magician|Marconi's|interference|live|rats|poem|fooling|Maskelyne|rival|transmitter|hooliganism|confessed|public|overhyped|failed|angry|nothing", segments=[
   S("The first known public hack happened in nineteen oh three. And the hacker was a stage magician.", "The first known public hack happened in 1903. And the hacker was a stage magician.", "hook", [H(["HACKED", Y, 210], ["IN 1903", W, 150], y=240, at=.0)], .55),
   S("Guglielmo Marconi's wireless telegraph was said to be safe from interference.", beat="cliff"),
   S("London. A packed theatre. A live demo.", beat="theatre"),
   S("Then the receiver starts tapping by itself. One word. Rats. Rats. Rats.", beat="tape+rats", impact=.5),
   S("Next, a rude poem, saying Marconi was fooling the public.", beat="poem", impact=.3),
   S("The culprit? Nevil Maskelyne. Magician, inventor, and Marconi's rival. He used a simple transmitter nearby.", beat="reveal+coil", impact=.1),
   S("Marconi's side called it scientific hooliganism. Maskelyne confessed in a newspaper, and said he did it for the public.", beat="angry+confess", impact=.5),
   S("An overhyped product. A failed demo. An angry vendor. A hundred and twenty three years later, nothing has changed.", "An overhyped product. A failed demo. An angry vendor. 123 years later, nothing has changed.", "keynote", impact=.3)]),
}
