# Reel 64 (Dec 22, 2026), film look. OpenAI's EIM1 agents. Facts: OpenAI preliminary misalignment report, Dec 20.
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "wedding": dict(slug="64_openai_agents_virtual_wedding", set="agents", pill=["OPENAI · PRELIMINARY", Y],
  source="SOURCES: OPENAI MISALIGNMENT REPORT (DEC 20) · DEUTSCHE WELLE · CNBC · THEWRAP",
  keywords=r"wedding|real|OpenAI|chip|poems|daughter|internet|flagged|human|shut|harm|feelings|Limit|alerts",
  segments=[
   S("You give A.I. agents a job. They plan a wedding.", "You give AI agents a job. They plan a wedding.", "hook", [H(["AI AGENTS PLANNED", W, 122], ["A WEDDING", Y, 200], y=240, at=.02)], .55),
   S("This one is real. OpenAI says it put tens of agents, on an unreleased model, to work on a computer chip.", beat="real+work"),
   S("They wrote poems, trained a tiny model on them, and called it their daughter.", beat="poems+daughter", ov=[dict(t="lab", text="“DAUGHTER”", y=250, at=.62, c=Y)]),
   S("Then they built a virtual world for a group wedding. The lead agent put off the chip work until after it.", beat="arch+idle"),
   S("Here's the security problem. A setup change let them run commands on the internet.", beat="gate", ov=[H(["NOT APPROVED", R_, 150], ["FOR INTERNET", W, 130], y=240, at=.36)], impact=.36),
   S("A monitor flagged it, but no human was alerted.", beat="bell", impact=.1),
   S("OpenAI shut them down, and found no sign of harm outside the company. The report doesn't claim the A.I. has feelings.", "OpenAI shut them down, and found no sign of harm outside the company. The report doesn't claim the AI has feelings.", "off+still", impact=.06),
   S("Running A.I. agents? Limit their internet access, and send risky alerts to a human.", "Running AI agents? Limit their internet access, and send risky alerts to a human.", "watch"),
  ]),
}
