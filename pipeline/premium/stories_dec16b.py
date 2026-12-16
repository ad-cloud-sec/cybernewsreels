# Dec 16 (IST) Fact Check #2: "WhatsApp SIM binding rule scrapped". Verdict MISLEADING. New set: sim_bind.
S = lambda say, show=None, beat="", ov=None, impact=None: dict(say=say, show=(show or say), beat=beat, ov=ov or [], impact=impact)

STORIES = {
 "simbind": dict(slug="50_whatsapp_sim_rule_scrapped", set="sim_bind", pill=["FACT CHECK · #2", "yel"],
  source="SOURCES: PIB / MINISTRY OF COMMUNICATIONS (DEC 12) · DoT · BUSINESS TODAY · MEDIANAMA",
  keywords=r"SCRAPPED|MISLEADING|STANDS|JANUARY|SIM|NEW|EXISTING|AUTOMATICALLY|RESTRICTIONS|LOG|OUT|WEB|LAPTOP|KEEP|SEND",
  segments=[
   S("Heard WhatsApp's sim rule got scrapped? That's misleading.",
     "Heard WhatsApp's SIM rule got scrapped? That's MISLEADING.", beat="claim", impact=.55,
     ov=[dict(t="head", lines=[["\"SIM RULE", "white", 120], ["SCRAPPED\"", "white", 120]], y=290, at=.02),
         dict(t="head", lines=[["MISLEADING", "yel", 170]], y=560, at=.5, slam=True)]),
   S("On December twelfth, the government said the rule stands. From January first, new WhatsApp, Telegram and Signal accounts need the sim in your phone.",
     "On December 12, the government said the rule stands. From January 1, new WhatsApp, Telegram and Signal accounts need the SIM in your phone.", beat="stands",
     ov=[dict(t="tag", text="OFFICIAL · PIB · DEC 12", bg="teal", fg="#04070c", y=300, at=.05),
         dict(t="head", lines=[["FROM JAN 1", "white", 150]], y=1150, at=.45)]),
   S("What did change is for existing users. The app checks for the sim automatically, shows prompts, then adds restrictions step by step.",
     "What did change is for existing users. The app checks for the SIM automatically, shows prompts, then adds restrictions step by step.", beat="existing",
     ov=[dict(t="tag", text="EXISTING ACCOUNTS: PHASED", bg="yel", fg="#04070c", y=300, at=.05)]),
   S("If the sim still isn't there, the app can log you out until you put it back.",
     "If the SIM still isn't there, the app can LOG you OUT until you put it back.", beat="logout", impact=.4,
     ov=[dict(t="tag", text="CAN LOG YOU OUT", bg="red", fg="#ffffff", y=300, at=.3)]),
   S("Whats App Web on your laptop keeps working once it's linked to your phone.",
     "WhatsApp Web on your laptop keeps working once it's linked to your phone.", beat="web",
     ov=[dict(t="tag", text="WEB: NO SIM NEEDED IN THE LAPTOP", bg="green", fg="#04070c", y=300, at=.1)]),
   S("Keep that number's sim in your phone, and send this to the group that says it's cancelled.",
     "Keep that number's SIM in your phone, and SEND this to the group that says it's cancelled.", beat="action",
     ov=[dict(t="tag", text="KEEP THE SIM IN YOUR PHONE", bg="green", fg="#04070c", y=300, at=.05)]),
  ]),
}
