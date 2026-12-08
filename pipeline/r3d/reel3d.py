# 3D clay-style reel: Kokoro voice -> timeline.json -> three.js frames (headless Chrome) -> captions -> ffmpeg.
import os, sys, json, math, hashlib, pickle, asyncio, subprocess, io
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render as R, render4 as k
from render import music_bed, whoosh, SR
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ROOT, "out"); CACHE = os.path.join(OUT, "cache"); os.makedirs(CACHE, exist_ok=True)
W, H, FPS = 1080, 1920, 30
TEAL, DARK, WHITE = (56, 178, 172), (15, 17, 23), (240, 240, 236)
F = lambda s, w=700: (lambda f: (f.set_variation_by_axes([14, w]) if True else None, f)[1])(ImageFont.truetype(os.path.join(ROOT, "Inter.ttf"), s))
SG = lambda s: (lambda f: (f.set_variation_by_axes([700]), f)[1])(ImageFont.truetype(os.path.join(ROOT, "SpaceGrotesk.ttf"), s))

SEGS = [
 ("hook", "Cloudflare's C E O was asked if R S A had been cracked. His reply? There are things worse than that."),
 ("agencies", "On December 2nd, the N S A, Sisa and the White House cyber office said A I companies disclosed discoveries that affect some encryption in use today."),
 ("eight", "Hours later, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, Open A I and Oracle told everyone to move to post-quantum encryption, as soon as possible."),
 ("prince", "Then Cloudflare's boss, Matthew Prince, posted. Do not ignore this. Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet."),
 ("assume", "Asked which systems are affected, he said, assume anything that uses R S A, or elliptic curve cryptography."),
 ("bank", "That's the maths behind almost every login. When your banking app connects, your phone and your bank agree on keys using exactly this."),
 ("separate", "And according to CoinDesk, he said this briefing is separate from Anthropic's lattice papers, the research everyone was already talking about."),
 ("btc", "Markets panicked. Bitcoin signs every transaction with elliptic curves. On December 3rd it fell below 58 thousand dollars, and hit about 50,700, its lowest since August 2024."),
 ("etf", "Analysts also point to 6.8 billion dollars of E T F outflows in a month. So the scare wasn't the only reason."),
 ("wallets", "Then something stranger. 13 Bitcoin wallets, each holding 50 coins, moved after 17 years of silence."),
 ("keys", "Wallets that old show their public key on the blockchain. A big enough quantum computer could work back to the private key. Researchers say the owners moved to newer addresses that hide it. A custody upgrade, not a hack."),
 ("musk", "Even Elon Musk posted that older protocols are no longer secure."),
 ("calm", "So, is your bank broken? Nobody has shown that. The agencies say this is not an immediate, widespread threat."),
 ("act", "But when the N S A, eight tech giants and Cloudflare's C E O all say move now, don't wait. Keep your devices updated, and if you run security, start the switch to post-quantum today."),
 ("outro", "PH:fˈɑːloʊ ˈeɪ dˈiː sˈaɪbɚ nˈuːz fɔːɹ wʌt hˈæpənz nˈɛkst."),
]
SHOW = {"outro": "Follow AD Cyber News for what happens next."}
SPOKEN = [("C E O", "CEO"), ("Open A I", "OpenAI"), ("N S A", "NSA"), ("Sisa", "CISA"), ("A I", "AI"), ("R S A", "RSA"), ("E T F", "ETF")]
IMP = {"hook": lambda d: None, "eight": lambda d: d * 0.72 + 0.3, "assume": lambda d: d * 0.42 + 0.3, "btc": lambda d: d * 0.55, "keys": lambda d: d * 0.78 + 0.3}

def shown(scene, say):
    if scene in SHOW: return SHOW[scene]
    for a, b in SPOKEN: say = say.replace(a, b)
    return say

def tts(text, n_words):
    fp = os.path.join(CACHE, hashlib.md5(("v3" + text).encode()).hexdigest() + ".pkl")
    if os.path.exists(fp): return pickle.load(open(fp, "rb"))
    if text.startswith("PH:"): a = R.tts(text)
    else:
        R.tts("warm up"); s, _ = R._kok.create(text, voice="am_michael", speed=1.15, lang="en-us")
        idx = np.where(np.abs(s) > 0.01)[0]; a = s[max(0, idx[0] - 200): idx[-1] + 800].astype(np.float32)
    wt = k.word_times(a, n_words); pickle.dump((a, wt), open(fp, "wb")); return a, wt

def plan():
    t = 0.15; tl = []; voice = []
    for scene, say in SEGS:
        words = shown(scene, say).split(); a, wt = tts(say, len(words)); d = len(a) / SR + 0.3
        imp = IMP.get(scene, lambda d: None)(d)
        tl.append(dict(scene=scene, start=round(t, 4), dur=round(d, 4), imp=imp, words=words, wt=[t + x for x in wt])); voice.append((t, a)); t += d
    return tl, voice, t + 0.6

def audio(tl, voice, total):
    n = int(total * SR); v = np.zeros(n, np.float32)
    for st, a in voice: v[int(st * SR):int(st * SR) + len(a)] += a
    mix = v + music_bed(n, bpm=100) * 0.33
    for x in tl[1:]:
        s0 = int((x["start"] - 0.1) * SR); w = whoosh() * 1.0; mix[s0:s0 + len(w)] += w
    for x in tl:
        if x["imp"] is not None:
            s1 = int((x["start"] + x["imp"]) * SR); b = k.boom(); mix[s1:s1 + len(b)] += b[: n - s1]
    mix = mix / np.abs(mix).max() * 0.92; sf.write(os.path.join(OUT, "audio.wav"), mix, SR)

def chunks(words):
    out, cur, ln = [], [], 0
    for i, w in enumerate(words):
        cur.append(i); ln += len(w) + 1
        if len(cur) >= 4 or ln > 20 or w[-1] in ".,?!": out.append(cur); cur, ln = [], 0
    if cur: out.append(cur)
    return out

FONT = F(66); FB = SG(30); FT = SG(64)
def overlay(im, tl, t, total):
    d = ImageDraw.Draw(im, "RGBA")
    # brand + disclosure
    d.rounded_rectangle((44, 60, 84, 100), 8, fill=TEAL); d.text((64, 80), "//", font=SG(24), fill=DARK, anchor="mm")
    d.text((98, 80), "AD · CYBER NEWS", font=FB, fill=WHITE, anchor="lm")
    d.rounded_rectangle((W - 196, 62, W - 44, 98), 8, fill=(0, 0, 0, 120)); d.text((W - 120, 80), "AI VOICE", font=SG(24), fill=TEAL, anchor="mm")
    if t < 2.6:  # hook title
        a = int(255 * min(1, t / 0.2, (2.6 - t) / 0.3))
        for i, (s, c) in enumerate([("WHAT IS CLOUDFLARE'S CEO", WHITE), ("NOT TELLING US?", (245, 197, 24))]):
            d.text((W / 2 + 4, 250 + i * 80 + 4), s, font=FT, fill=(0, 0, 0, a), anchor="mm"); d.text((W / 2, 250 + i * 80), s, font=FT, fill=c + (a,), anchor="mm")
    cur = 0
    for j, x in enumerate(tl):
        if t >= x["start"] - 0.02: cur = j
    x = tl[cur]; words, wt = x["words"], x["wt"]
    wi = max([i for i, s0 in enumerate(wt) if s0 <= t] or [0]); grp = next(g for g in chunks(words) if wi in g)
    sp = d.textlength(" ", font=FONT); widths = [d.textlength(words[i], font=FONT) for i in grp]
    tw = sum(widths) + sp * (len(grp) - 1); x0 = (W - tw) / 2; y = 1540
    d.rounded_rectangle((x0 - 34, y - 58, x0 + tw + 34, y + 58), 22, fill=(20, 22, 28, 225))
    for i, w_ in zip(grp, widths):
        if i == wi: d.rounded_rectangle((x0 - 12, y - 44, x0 + w_ + 12, y + 44), 12, fill=TEAL)
        d.text((x0, y), words[i], font=FONT, fill=DARK if i == wi else WHITE, anchor="lm"); x0 += w_ + sp
    d.rectangle((0, H - 10, int(W * t / total), H), fill=TEAL)
    return im

async def render_range(tl, total, f0, f1, out, stills=None):
    from playwright.async_api import async_playwright
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(8800 + f0 % 97)], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1.0)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={"width": W, "height": H}); pg.on("pageerror", lambda e: print("PAGEERR", e, flush=True))
        await pg.goto(f"http://localhost:{8800 + f0 % 97}/reel.html"); await pg.wait_for_function("window.ready===true", timeout=120000)
        if stills:
            for j, t in enumerate(stills):
                await pg.evaluate(f"renderFrame({t})"); im = Image.open(io.BytesIO(await pg.screenshot(type="jpeg", quality=90))).convert("RGB")
                overlay(im, tl, t, total).resize((360, 640)).save(os.path.join(OUT, f"still{j:02d}.jpg"))
        for fi in range(f0, f1):
            t = fi / FPS; await pg.evaluate(f"renderFrame({t})")
            im = Image.open(io.BytesIO(await pg.screenshot(type="jpeg", quality=93))).convert("RGB")
            ff.stdin.write(overlay(im, tl, t, total).tobytes())
            if fi % 300 == 0: print("frame", fi, flush=True)
        await b.close()
    ff.stdin.close(); ff.wait(); srv.terminate()

if __name__ == "__main__":
    tl, voice, total = plan(); nfr = int(total * FPS)
    json.dump([{kk: x[kk] for kk in ("scene", "start", "dur", "imp")} for x in tl], open(os.path.join(ROOT, "timeline.json"), "w"))
    mode = sys.argv[1]
    if mode == "plan":
        print("total", round(total, 1), "frames", nfr)
        for x in tl: print(f'{x["start"]:6.1f} {x["dur"]:5.1f} {x["scene"]}')
    elif mode == "stills":  # one frame per scene at 75%
        asyncio.run(render_range(tl, total, 0, 0, "/dev/null", [x["start"] + x["dur"] * 0.8 for x in tl]))
    elif mode == "chunk":
        i, n = int(sys.argv[2]), int(sys.argv[3]); f0, f1 = nfr * i // n, nfr * (i + 1) // n
        asyncio.run(render_range(tl, total, f0, f1, os.path.join(OUT, f"chunk{i}.mp4"))); print("done chunk", i, flush=True)
    elif mode == "join":
        n = int(sys.argv[2]); audio(tl, voice, total)
        open(os.path.join(OUT, "list.txt"), "w").write("".join(f"file 'chunk{i}.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "list.txt"), "-i", os.path.join(OUT, "audio.wav"), "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.path.join(OUT, "reel_3d.mp4")])
        print("done join", flush=True)
