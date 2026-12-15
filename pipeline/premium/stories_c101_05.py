# Cyber 101 #5: What is two-factor authentication (2FA / MFA)? Premium 3D, set double_lock.
S = lambda say, show=None, beat="", ov=None, impact=None: dict(say=say, show=(show or say), beat=beat, ov=ov or [], impact=impact)

STORIES = {
 "c101_05": dict(slug="c101_05_what_is_2fa", set="double_lock", pill=["CYBER 101 · #5", "yel"],
  source="SOURCES: CISA, MORE THAN A PASSWORD · MICROSOFT RESEARCH MFA STUDY (2023)",
  keywords=r"PASSWORD|LEAKED|TWO|KNOW|HAVE|PHONE|SECOND|LOCK|99%|99|PASSKEYS|SECURITY|KEYS|APP|SMS|NEVER|CODE|TODAY",
  segments=[
   S("Your password just leaked. Can a hacker get in? Not if you've turned this on.", beat="leak", impact=.3,
     ov=[dict(t="head", lines=[["YOUR PASSWORD", "white", 120]], y=260, at=.02),
         dict(t="head", lines=[["LEAKED", "red", 210]], y=400, at=.25, slam=True)]),
   S("Two factor authentication means logging in takes two things: something you know, like your password, and something you have, like your phone.",
     "Two-factor authentication means logging in takes two things: something you know, like your password, and something you have, like your phone.", beat="two",
     ov=[dict(t="head", lines=[["TWO-FACTOR", "white", 130], ["AUTHENTICATION", "teal", 100]], y=250, at=.02),
         dict(t="cards", items=[["key", "PASSWORD", "YOU KNOW", "teal"], ["otp", "PHONE CODE", "YOU HAVE", "green"]], y=1000, at=.35, step=.9)]),
   S("So even with your stolen password, the hacker hits a second lock they can't open.", beat="blocked", impact=.62,
     ov=[dict(t="tag", text="ACCESS DENIED", bg="red", y=300, at=.55, rot=-2)]),
   S("In a Microsoft study of business accounts, it cut the risk of takeover by more than ninety nine percent.",
     "In a Microsoft study of business accounts, it cut the risk of takeover by more than 99%.", beat="stat",
     ov=[dict(t="count", to=99, fmt="{}%+", label="LOWER RISK (MICROSOFT STUDY)", y=250, at=.45, dur=1.3, color="green")]),
   S("Strongest first: passkeys or security keys, then an authenticator app, then S.M.S. codes. Any of them beats none.",
     "Strongest first: passkeys or security keys, then an authenticator app, then SMS codes. Any of them beats none.", beat="types",
     ov=[dict(t="list", title="STRONGEST → WEAKEST", rows=["Passkey / security key", "Authenticator app", "SMS code"], color="green", y=420, at=.05, step=.9)]),
   S("Turn it on today for email, banking and social media. And never share the code, even with someone who says they're your bank.",
     "Turn it on today for email, banking and social media. And never share the code, even with someone who says they're your bank.", beat="safe",
     ov=[dict(t="list", title="DO IT TODAY", rows=["Email first", "Banking & UPI apps", "Social media", "Never share the code"], color="teal", y=640, at=.05, step=.8)]),
  ]),
}
