# Jan 2, 2027: Cyber 101 #11, quantum cryptography. Facts and sources in captions/2027-01-02-c101-11.md
from stories_dec22 import S, H, Y, W, R_
STORIES = {
 "quantum": dict(slug="c101_11_quantum_cryptography", set="lighthouse", theme="cinema", mood="sea", pill=["CYBER 101 · #11", Y],
  source="SOURCES: NSA GUIDANCE ON QUANTUM KEY DISTRIBUTION · UK GOVERNMENT QKD REPORT (JUNE 2026) · NIST · BENNETT AND BRASSARD (1984) · ILLUSTRATION",
  keywords=r"breaks|spy|quantum|cryptography|copy|light|photons|tilted|tilts|change|compare|errors|away|few|locks|special|who|post-quantum|encryption|updates|update", segments=[
   S("Imagine a secret key that breaks when a spy looks at it. That's quantum cryptography.", beat="hook", ov=[H(["THIS KEY", W, 170], ["CATCHES SPIES", Y, 130], y=240, at=.0)], impact=.42),
   S("With a normal digital key, a thief can copy it, and you'd never know.", beat="copy", impact=.5),
   S("Here, the key is sent as tiny particles of light, called photons. Each one is tilted a certain way.", beat="send+tilt"),
   S("If a spy tries to read them on the way, some of those tilts change.", beat="spy", impact=.5),
   S("So both sides compare a small sample. Too many errors? They throw the key away.", beat="compare+toss", impact=.55),
   S("Very few? They clean it up, and that key locks the real message.", beat="lock", impact=.6),
   S("The catch? It needs special equipment. And on its own, it can't prove who's on the other end.", beat="gear+who", impact=.6),
   S("So for most of us, U.S. and U.K. agencies back something else. Post-quantum encryption. New maths, that runs on normal devices.", "So for most of us, US and UK agencies back something else. Post-quantum encryption. New maths, that runs on normal devices.", "pick+maths"),
   S("It's already arriving in browsers and chat apps. So keep yours updated.", beat="update", impact=.6)]),
}
