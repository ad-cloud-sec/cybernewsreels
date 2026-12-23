# Reel 69 (Dec 23, 2026), cinema theme. GPT-Ada, invite-only. Facts: OpenAI Voyager post + GPT-Ada system card addendum, Dec 21, 2026.
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "ada": dict(slug="69_gpt_ada_ai_you_cant_use", set="ada", theme="cinema", mood="serious", pill=["CONFIRMED · OPENAI", Y],
  source="SOURCES: OPENAI VOYAGER ANNOUNCEMENT · GPT-ADA SYSTEM CARD (DEC 21, 2026) · VENTUREBEAT",
  keywords=r"can't|Ada|invites|chips|five|Linux|simulation|Chrome|95|first|critical|misuse|public|Update|restart",
  segments=[
   S("Open A.I. has a powerful new A.I., and you can't use it.", "OpenAI has a powerful new AI, and you can't use it.", "hook", [H(["THE AI", W, 150], ["YOU CAN'T USE", Y, 150], y=250, at=-.15)], .55),
   S("It's called G P T Ada. Only companies Open A.I. invites can get in.", "It's called GPT-Ada. Only companies OpenAI invites can get in.", "invite", impact=.5),
   S("It can design computer chips.", beat="city"),
   S("Open A.I. says its working designs averaged five times the reference, in simulated estimates.", "OpenAI says its working designs averaged five times the reference, in simulated estimates.", "stack", impact=.42),
   S("In simulation, one even starts up Linux.", beat="boot"),
   S("Now the scary part. Open A.I. tested it on recent Chrome bugs. It ran attack code on the first try, ninety-five percent of the time.", "Now the scary part. OpenAI tested it on recent Chrome bugs. It ran attack code on the first try, 95 percent of the time.", "target+shatter", ov=[H(["95%", R_, 250], y=250, at=.72)], impact=.5),
   S("Open A.I. rates its hacking skills critical.", "OpenAI rates its hacking skills critical.", "gauge", impact=.6),
   S("It says limiting access cuts the risk of misuse.", beat="vault", impact=.62),
   S("The good news? Those bugs were already public. So update Chrome today, and restart it.", "The good news? Those bugs were already public. So update Chrome today, and restart it.", "update", impact=.62),
  ]),
}
