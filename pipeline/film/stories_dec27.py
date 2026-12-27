# Dec 27, 2026: reels 76 to 78. Facts and sources in captions/2026-12-27.md
from stories_dec22 import S, H, Y, W, R_
lab = lambda t, c=Y, at=.1, y=250, to=1.0: dict(t="lab", text=t, y=y, at=at, c=c, to=to)
STORIES = {
 "vault": dict(slug="76_coinbase_christmas_heist", set="vault", theme="pixel", mood="dark", pill=["CONFIRMED BY COINBASE", Y],
  source="SOURCES: COINBASE STATEMENT (DEC 25, 2026) · FOX BUSINESS · BENZINGA · LOOKONCHAIN (UNCONFIRMED FIGURE) · ILLUSTRATION",
  keywords=r"Christmas|stealing|Coinbase|bug|own|customer|small|\$86|million|confirmed|fixed|morning|fake|refund|never|code", segments=[
   S("While you opened presents on Christmas Day, someone was stealing from Coinbase.", beat="hook", ov=[H(["CHRISTMAS", W, 150], ["COINBASE HEIST", Y, 130], y=250, at=.0)], impact=.55),
   S("Coinbase says nobody got into its systems. The thief used a bug in how it processes deposits.", beat="machine", impact=.5),
   S("The cash was the company's own. It says customer money wasn't touched.", beat="chests", ov=[lab("CUSTOMERS: SAFE", W, .5)]),
   S("How much? Coinbase calls it a small amount.", beat="small"),
   S("But a blockchain tracker flagged more than eighty-six million dollars in withdrawals.", "But a blockchain tracker flagged more than $86 million in withdrawals.", "mountain", [lab("$86M?", Y, .3)], .35),
   S("Coinbase hasn't confirmed that number, or that it's all from this theft.", beat="question"),
   S("It says the bug was fixed that same morning, and it's going after whoever did it.", beat="patch+chase", impact=.55),
   S("Use Coinbase? Watch for fake refund messages. Open the app yourself, and never share a code.", beat="phish", impact=.3)]),
 "backdoor": dict(slug="77_linux_backdoor_one_year", set="backdoor", theme="neon", mood="dark", pill=["FOUND BY GOOGLE", Y],
  source="SOURCES: GOOGLE SECURITY VIA OSS-SECURITY (DEC 24, 2026) · UBUNTU USN-9926-1 · DEBIAN TRACKER · CVE-2026-159651 · ILLUSTRATION",
  keywords=r"secret|door|year|Google|anacron|fix|safety|one|file|full|control|26\.10|Kali|Debian|not|reported|updates|now|Ubuntu", segments=[
   S("Your Linux computer may have had a secret door in it, for a year.", beat="hook", ov=[H(["SECRET DOOR", W, 120], ["HIDDEN FOR A YEAR", Y, 100], y=250, at=.0)], impact=.45),
   S("Google found it in Anna-cron, a small tool that runs scheduled jobs.", "Google found it in anacron, a small tool that runs scheduled jobs.", "clock"),
   S("It was slipped in as a bug fix. It even looked like a safety check.", beat="courier+turn", impact=.62),
   S("Really, it was waiting for one secret file. Then it would hand over full control.", beat="wait+crown", impact=.55),
   S("It reached Ubuntu twenty-six ten, Kahlee, and the test version of Debian.", "It reached Ubuntu 26.10, Kali, and the test version of Debian.", "three", impact=.2),
   S("Ubuntu's long-term versions, and stable Debian, are not affected.", beat="safe", ov=[lab("NOT AFFECTED", W, .3)]),
   S("No attacks using it have been reported. And what the secret file was isn't known.", beat="mystery"),
   S("On one of those three? Install your updates now. The fix is out.", beat="update", impact=.6)]),
 "police": dict(slug="78_nz_police_system_hacked", set="police", theme="noir", mood="serious", pill=["CONFIRMED BY POLICE", Y],
  source="SOURCES: NEW ZEALAND POLICE STATEMENT VIA RNZ AND 1NEWS (DEC 27, 2026) · MALAY MAIL · ILLUSTRATION",
  keywords=r"call|police|hacked|New|Zealand|Christmas|Eve|supplier|shut|early|information|taken|core|not|suppliers|fast", segments=[
   S("Who do you call, when it's the police who get hacked?", beat="hook", ov=[H(["WHO DO YOU CALL?", W, 150], ["POLICE SYSTEM HACKED", Y, 150], y=240, at=.0)], impact=.6),
   S("This is New Zealand. On Christmas Eve, police noticed something wrong in one of their systems.", beat="desk", impact=.6),
   S("It came from an outside supplier. Together, they shut it down.", beat="plug", impact=.6),
   S("Police believe they stopped it early. But the attackers still got some information.", beat="gate", impact=.5),
   S("What was taken? Police say they're still working that out.", beat="cabinet"),
   S("The national broadcaster reports it was a key intelligence system.", beat="board", ov=[lab("REPORTED", R_, .1)]),
   S("Police say their core systems were not affected.", beat="radio"),
   S("Run a business? Ask what your suppliers hold on you, and how fast they can shut it off.", beat="lever", impact=.6)]),
}
