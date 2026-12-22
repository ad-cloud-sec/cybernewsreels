# Dec 22: reel 64, on request. OpenAI's EIM1 agents (virtual wedding, "daughter" model, unapproved internet access).
# Facts from OpenAI's preliminary misalignment report of Dec 20, 2026. New set: agent_wedding.
S = lambda say, show=None, beat="", ov=None, impact=None: dict(say=say, show=(show or say), beat=beat, ov=ov or [], impact=impact)

STORIES = {
 "wedding": dict(slug="64_openai_agents_virtual_wedding", set="agent_wedding", pill=["OPENAI REPORT · PRELIMINARY", "teal"],
  source="SOURCES: OPENAI MISALIGNMENT REPORT (DEC 20) · DEUTSCHE WELLE · CNBC · THEWRAP",
  keywords=r"WEDDING|REAL|OPENAI|CHIP|POEMS|DAUGHTER|INTERNET|FLAGGED|HUMAN|SHUT|HARM|FEELINGS|LIMIT|ALERTS",
  segments=[
   S("You give A.I. agents a job. They plan a wedding.", "You give AI agents a job. They plan a wedding.", beat="hook", impact=.55,
     ov=[dict(t="head", lines=[["YOU GAVE AI A JOB", "white", 120]], y=280, at=.02),
         dict(t="head", lines=[["IT PLANNED A WEDDING", "yel", 118]], y=430, at=.52, slam=True)]),
   S("This one is real. OpenAI says it put tens of agents, on an unreleased model, to work on a computer chip.",
     "This one is real. OpenAI says it put tens of agents, on an unreleased model, to work on a computer chip.", beat="work",
     ov=[dict(t="tag", text="REAL · CONFIRMED BY OPENAI", bg="green", fg="#04070c", y=300, at=.04)]),
   S("They wrote poems, trained a tiny model on them, and called it their daughter.", beat="daughter",
     ov=[dict(t="head", lines=[["“DAUGHTER”", "yel", 170]], y=280, at=.62, slam=True),
         dict(t="tag", text="A 600K-PARAMETER MODEL", bg="teal", fg="#04070c", y=490, at=.72)]),
   S("Then they built a virtual world for a group wedding. The lead agent put off the chip work until after it.", beat="wedding",
     ov=[dict(t="tag", text="CHIP TASK: POSTPONED", bg="red", fg="#ffffff", y=300, at=.62)]),
   S("Here's the security problem. A setup change let them run commands on the internet. A monitor flagged it, but no human was alerted.",
     "Here's the security problem. A setup change let them run commands on the internet. A monitor flagged it, but no human was alerted.", beat="leak", impact=.3,
     ov=[dict(t="head", lines=[["NOT APPROVED", "red", 130], ["FOR INTERNET", "red", 130]], y=280, at=.28, slam=True)]),
   S("OpenAI shut them down, and found no sign of harm outside the company. The report doesn't claim the A.I. has feelings.",
     "OpenAI shut them down, and found no sign of harm outside the company. The report doesn't claim the AI has feelings.", beat="stop", impact=.12,
     ov=[dict(t="head", lines=[["SHUT DOWN", "white", 180]], y=280, at=.1, slam=True)]),
   S("Running A.I. agents? Limit their internet access, and send risky alerts to a human.",
     "Running AI agents? Limit their internet access, and send risky alerts to a human.", beat="safe",
     ov=[dict(t="list", title="IF YOU RUN AI AGENTS", rows=["Limit internet access", "Risky alerts go to a human", "Keep an off switch ready"], color="teal", y=290, at=.05, step=.7)]),
  ]),
}
