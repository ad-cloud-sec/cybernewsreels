# Dec 22, 2026 batch, film look. 61 Bank of Maharashtra, 62 Eurostar, 63 Fact Check #4 (free recharge), Cyber 101 #8 (Trojan).
S = lambda say, show=None, beat="", ov=None, impact=None, **k: dict(say=say, show=show or say, beat=beat, ov=ov or [], impact=impact, **k)
H = lambda *l, **k: dict(t="head", lines=list(l), **k)
Y, W, R_, B = "#ffcf5a", "#fff4dc", "#ff4a3a", "#9fd8ff"
STORIES = {
 "bank": dict(slug="61_bank_of_maharashtra_92_crore", set="bank", pill=["PUNE POLICE · BANK FILING", Y],
  source="SOURCES: PUNE POLICE (VIA ANI, PTI) · BANK OF MAHARASHTRA EXCHANGE FILING · DECCAN HERALD · FREE PRESS JOURNAL",
  keywords=r"92|crore|four|two|maker|checker|beaten|1,113|57|six|15|low|phone|savings",
  segments=[
   S("Ninety-two crore rupees, gone from a bank in four days.", "₹92 crore, gone from a bank in four days.", "vault", [H(["₹92 CRORE", Y, 210], ["GONE IN 4 DAYS", W, 110], y=250, at=.04)], .1),
   S("Pune police say it was taken through Bank of Maharashtra's payment portal for companies.", beat="facade"),
   S("Payments like these need two people. A maker, who sends it, and a checker, who approves it.", "Payments like these need two people. A maker, who sends it, and a checker, who approves it.", "maker+checker",
     [dict(t="lab", text="THE MAKER", y=225, at=.25, to=.5, c=Y), dict(t="lab", text="THE CHECKER", y=225, at=.55, c=Y)]),
   S("Investigators suspect that check was beaten.", beat="pass", impact=.45),
   S("One thousand, one hundred and thirteen transfers went out, to fifty-seven banks.", "1,113 transfers went out, to 57 banks.", "river", [H(["1,113 TRANSFERS", W, 120], ["57 BANKS", Y, 120], y=250, at=.3)]),
   S("Six people are detained, and around fifteen crore is frozen. Police see no sign that personal savings were touched.", "Six people are detained, and around ₹15 crore is frozen. Police see no sign that personal savings were touched.", "frozen+lantern"),
   S("Run a business? Set low payment limits, and confirm big transfers by phone.", beat="dawn"),
  ]),
 "eurostar": dict(slug="62_eurostar_trip_details", set="eurostar", pill=["EUROSTAR · CONFIRMED", Y],
  source="SOURCES: EUROSTAR STATEMENT (DEC 19) · BLEEPINGCOMPUTER · THE RECORD · THE REGISTER · PPC LAND",
  keywords=r"seat|supplier|names|emails|December|booking|not|passports|cards|passwords|fake|right|links|official|app",
  segments=[
   S("A stranger may know which train seat you booked.", "A stranger may know which train seat you booked.", "window", [H(["THEY KNOW", W, 130], ["YOUR SEAT", Y, 190], y=240, at=.04)], .1),
   S("Eurostar says someone got into an app run by one of its suppliers, on December seventeenth.", "Eurostar says someone got into an app run by one of its suppliers, on December 17.", "platform+intruder", impact=.52),
   S("Names, emails and December trips may be exposed. Routes, booking references, even seat numbers.", beat="tickets"),
   S("Passports, payment cards and passwords were not touched, the company says.", beat="chest", ov=[dict(t="lab", text="NOT TOUCHED", y=240, at=.3, c="#8ff0d0")]),
   S("The real danger comes next. A fake message that gets your trip exactly right.", beat="conductor", impact=.4),
   S("Don't tap links about your journey. Check it in the official app.", beat="sunrise"),
  ]),
 "recharge": dict(slug="63_free_recharge_fact_check", set="recharge", pill=["FACT CHECK · #4", Y], mood="sea",
  source="SOURCES: PIB FACT CHECK · FACTLY (DEC 14) · FACT CRESCENDO (DEC 7) · CHECKED DEC 22, 2026",
  keywords=r"three|free|false|link|AI|voice|unrelated|no|scheme|own|app|send",
  segments=[
   S("Three months of free recharge? It's false.", "\"3 months of free recharge?\" It's false.", "lure", [H(["3 MONTHS", Y, 150], ["FREE RECHARGE?", W, 130], y=240, at=.0), dict(t="stamp", text="FALSE", y=880, at=.56)], .56, gap=.7),
   S("Videos and links have been going around, promising it to everyone.", beat="lights"),
   S("In one viral clip, the voice was made with A.I., fact checkers found.", "In one viral clip, the voice was made with AI, fact-checkers found.", "puppet"),
   S("And one of the links? It opened an unrelated website, not a phone company.", beat="angler", impact=.42),
   S("The government's own fact check unit says there is no such scheme.", "The government's own fact-check unit says there is no such scheme.", "beacon"),
   S("Check offers in your phone company's own app. And send this to whoever forwarded it.", beat="surface"),
  ]),
 "trojan": dict(slug="c101_08_what_is_a_trojan", set="trojan", pill=["CYBER 101 · #8", Y],
  source="SOURCES: NIST GLOSSARY · CISA · RAJKOT RURAL POLICE (VIA HINDUSTAN TIMES, THE420) · THE TROJAN HORSE IS A LEGEND",
  keywords=r"oldest|gift|horse|inside|file|wedding|Trojan|malware|yourself|6\.57|lakh|APK|don't",
  segments=[
   S("One of the oldest tricks in the world was a gift.", beat="horse", ov=[H(["THE OLDEST TRICK", W, 126], ["WAS A GIFT", Y, 170], y=240, at=.04)], impact=.1),
   S("In the legend, a city pulls a wooden horse through its own gates. The enemy is hiding inside.", beat="gate+eyes", impact=.6),
   S("Today it's a file. It can look like a wedding invite, a bill or a game.", beat="phone"),
   S("That's a Trojan. Malware that looks harmless, so you let it in yourself.", beat="hatch", ov=[H(["TROJAN", R_, 230], y=240, at=.03)], impact=.05),
   S("Near Rajkot, one fake wedding invite on WhatsApp cost a retired man over six and a half lakh rupees, police say.", "Near Rajkot, one fake wedding invite on WhatsApp cost a retired man ₹6.57 lakh, police say.", "loss"),
   S("A real invite is a picture or a P.D.F. If the file ends in A.P.K., don't install it.", "A real invite is a picture or a PDF. If the file ends in .APK, don't install it.", "shut"),
  ]),
}
