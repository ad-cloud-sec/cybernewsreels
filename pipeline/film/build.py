# Film-look reel builder. KOKORO_VOICE=am_liam python3 build.py <stories_module> <key> [plan|stills|render|mix]
import sys, os, json, subprocess, importlib, asyncio, http.server, threading, functools
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path[:0] = [HERE, PIPE]
os.environ.setdefault("KOKORO_VOICE", "am_liam"); FPS = 24
OUT = os.path.join(PIPE, "out4"); TMP = os.path.join(HERE, "tl"); os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)

async def shoot(tl, frames, out=None, clean=False):
    from playwright.async_api import async_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=HERE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport=dict(width=1080, height=1920)); pg.on("pageerror", lambda e: print("pageerror", e, flush=True)); pg.on("console", lambda m: print(m.text[:600], flush=True) if m.type == "error" else None)
        await pg.goto(f"http://127.0.0.1:{srv.server_port}/film.html?tl={tl}" + ("&clean=1" if clean else "") + (f"&theme={os.environ['THEME']}" if os.environ.get("THEME") else "")); await pg.wait_for_function("window.READY===true", timeout=120000)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE) if out else None
        for t in frames:
            await pg.evaluate(f"renderAt({t})")
            if ff: ff.stdin.write(await pg.screenshot(type="jpeg", quality=95))
            else: await pg.screenshot(path=f"/tmp/fs_{os.path.basename(tl)[:-5]}_{t:06.2f}.jpg", type="jpeg", quality=90)
        if ff: ff.stdin.close(); assert ff.wait() == 0
        await b.close()

def serious(n, SR, cuts, hits):
    """Documentary tension: low drone, cello pulse, clock tick, low brass swells and deep hits. No bells."""
    t = np.arange(n) / SR; T = n / SR; rng = np.random.default_rng(8); lp = lambda x, f, o=2: sosfilt(butter(o, f, output="sos", fs=SR), x); out = np.zeros(n)
    saw = lambda f, x, d=0: 2 * ((f * x + d) % 1) - 1
    roots = [0, 0, -4, -2, 0, 0, -4, -5]; L = 60 / 84 * 8  # D minor, slow
    pad = np.zeros(n); cel = np.zeros(n); beat = 60 / 84
    for i in range(int(T / L) + 1):
        a, b = int(i * L * SR), min(n, int((i * L + L + .8) * SR))
        if a >= n: break
        x = t[:b - a]; env = np.minimum(1, x / .8) * np.clip((L + .8 - x) / .8, 0, 1); r = 73.42 * 2 ** (roots[i % 8] / 12)
        for m, g in ((.5, .8), (1, .6), (1.4983, .35), (2.3784 if roots[i % 8] in (0, -5) else 2.5198, .22)):
            for d in (-.003, .004): pad[a:b] += env * g * saw(r * m * (1 + d), x, rng.random())
        for k in range(16):
            q = a + int(k * beat / 2 * SR); m = min(n - q, int(.34 * SR))
            if m > 0: y = np.arange(m) / SR; cel[q:q + m] += (1 if k % 4 == 0 else .55) * np.minimum(1, y / .012) * np.exp(-y * 9) * (saw(r, y) + .6 * saw(r * 1.003, y, .3))
    grow = .55 + .45 * np.clip(t / (T * .7), 0, 1); out += .10 * lp(pad, 420) * (.8 + .2 * np.sin(2 * np.pi * t / 7)) + .30 * lp(cel, 620) * grow
    for k in range(int(T / beat) + 1):
        q = int(k * beat * SR); m = min(n - q, int(.05 * SR))
        if m > 0: y = np.arange(m) / SR; out[q:q + m] += .05 * np.sin(2 * np.pi * (1900 if k % 2 else 1500) * y) * np.exp(-y * 130)
    def boom(at, g):
        q = max(0, int(at * SR)); m = min(n - q, int(2.2 * SR))
        if m > 0: y = np.arange(m) / SR; out[q:q + m] += g * (np.sin(2 * np.pi * (36.7 * y + 1.8 * (1 - np.exp(-y * 20)))) * np.exp(-y * 2.1) + .25 * lp(rng.standard_normal(m), 260) * np.exp(-y * 9))
    def brass(at, g):
        q = max(0, int((at - .12) * SR)); m = min(n - q, int(2 * SR))
        if m > 0: y = np.arange(m) / SR; e = np.minimum(1, y / .12) * np.exp(-np.maximum(0, y - .25) * 2.2); out[q:q + m] += g * e * lp(sum(saw(f, y, d) for f, d in ((36.7, 0), (73.6, .2), (73.1, .6), (110.1, .4))), 520)
    for c in cuts: boom(c, .26)
    for h in hits: boom(h, .55); brass(h, .13)
    return np.tanh(out * 1.5)

def score(n, SR, cuts, hits, mood):
    """Own synth score: slow string pad, low drums on cuts, soft bell line. No beat bed."""
    if mood == "serious": return serious(n, SR, cuts, hits)
    t = np.arange(n) / SR; out = np.zeros(n); rng = np.random.default_rng(4)
    prog = {"dark": [[0, 7, 12, 15], [-4, 3, 8, 12], [-7, 5, 8, 12], [-5, 2, 7, 11]], "sea": [[0, 7, 14, 15], [-2, 5, 10, 14], [-4, 3, 8, 15], [-5, 2, 7, 14]]}[mood]
    L = 4.0; i = 0
    while i * L < n / SR:
        a, b = int(i * L * SR), min(n, int((i * L + L + 1.2) * SR)); x = t[:b - a]; env = np.minimum(1, x / 1.1) * np.clip((L + 1.2 - x) / 1.2, 0, 1)
        for nt in prog[i % 4]:
            f = 73.42 * 2 ** (nt / 12)
            for dt in (-.004, 0, .005):
                ph = f * (1 + dt) * x + .002 * np.sin(2 * np.pi * 5 * x); out[a:b] += env * .05 * (2 * (ph % 1) - 1)
        for j, nt in enumerate((prog[i % 4][2], prog[i % 4][3], prog[i % 4][1])):
            s = a + int((.5 + j * 1.0) * SR); m = min(n - s, int(1.8 * SR))
            if m > 0: y = np.arange(m) / SR; f = 293.66 * 2 ** (nt / 12); out[s:s + m] += .035 * np.exp(-y * 3) * (np.sin(2 * np.pi * f * y) + .4 * np.sin(2 * np.pi * f * 2.76 * y) * np.exp(-y * 6))
        i += 1
    out = sosfilt(butter(2, 1500, output="sos", fs=SR), out)
    def drum(at, g):
        s = max(0, int(at * SR)); m = min(n - s, int(1.1 * SR))
        if m > 0: y = np.arange(m) / SR; out[s:s + m] += g * np.sin(2 * np.pi * (46 * y + 2.2 * (1 - np.exp(-y * 28)))) * np.exp(-y * 4.5) + g * .12 * rng.standard_normal(m) * np.exp(-y * 45)
    for c in cuts: drum(c, .33)
    for h in hits: drum(h, .75); drum(h + .16, .3)
    return out

def main():
    import render as R, render4 as k, platform_cfg; SR = R.SR
    mod = importlib.import_module(sys.argv[1]); st = mod.STORIES[sys.argv[2]]; mode = sys.argv[3] if len(sys.argv) > 3 else "render"; slug = st["slug"]
    t = .25; body = []; voice = []; cuts = []; hits = []
    for s in st["segments"]:
        a = R.tts(s["say"]); d = len(a) / SR; ws = s["show"].split(); wt = k.word_times(a, len(ws)); gap = s.get("gap", .16)
        seg = dict(start=round(t, 4), dur=round(d + gap, 4), words=[[w, round(t + x, 3)] for w, x in zip(ws, wt)], ov=s["ov"], beat=s["beat"]); body.append(seg); voice.append((t, a))
        nb = len(s["beat"].split("+")); cuts += [t + j * seg["dur"] / nb for j in range(nb)]
        if s.get("impact") is not None: hits.append(t + s["impact"] * seg["dur"])
        t += d + gap
    B = t; tl = {}
    for p in ("ig", "yt"):
        os.environ["PLATFORM"] = p; PF = importlib.reload(platform_cfg); oa = R.tts(PF.OUTRO_SAY); total = B + len(oa) / SR + .7
        o = dict(start=round(B, 4), dur=round(total - B, 4), words=[], outro=True, beat="outro", ov=[dict(t="end", cta=PF.CTA, handle=PF.HANDLE, at=0)])
        json.dump(dict(set=st["set"], theme=st.get("theme", "film"), pill=st["pill"], keywords=st["keywords"], source=st["source"], segments=body + [o]), open(f"{TMP}/{slug}_{p}.json", "w")); tl[p] = (oa, total)
    print("plan", slug, round(B, 1), "s, ig", round(tl["ig"][1], 1), flush=True)
    if mode == "plan": return
    if mode == "stills":
        fr = [round(float(x), 2) for x in sys.argv[4:]] or [round(c + .55 * ((cuts[1:] + [B])[i] - c), 2) for i, c in enumerate(cuts)] + [round(B + 1, 2)]
        asyncio.run(shoot(f"tl/{slug}_ig.json", fr)); return
    N = round(B * FPS); T = {p: round(tl[p][1] * FPS) for p in tl}
    jobs = [("ig", 0, N // 2, "b0"), ("ig", N // 2, N, "b1"), ("ig", N, T["ig"], "oig"), ("yt", N, T["yt"], "oyt")]
    for pair in (() if mode == "mix" else (jobs[:2], jobs[2:])):
        ps = [subprocess.Popen([sys.executable, __file__, "--part", f"tl/{slug}_{p}.json", str(a), str(b), f"{TMP}/{slug}_{x}.mp4"]) for p, a, b, x in pair]
        assert all(q.wait() == 0 for q in ps), "shoot failed"
    for p, suf in (("ig", ""), ("yt", "_yt")):
        oa, total = tl[p]; n = int(total * SR); v = np.zeros(n)
        for a0, a in voice + [(B, oa)]: i = int(a0 * SR); v[i:i + len(a)] += a[:n - i]
        m = score(n, SR, cuts, hits, st.get("mood", "dark")); e = sosfilt(butter(1, 3, output="sos", fs=SR), np.abs(v)); duck = 1 - .55 * np.clip(e / (e.max() * .35), 0, 1)
        x = v / np.abs(v).max() + m / np.abs(m).max() * .42 * duck; x[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR)); sf.write(f"{TMP}/a{suf}.wav", x / np.abs(x).max() * .92, SR)
        open(f"{TMP}/l.txt", "w").write("".join(f"file '{TMP}/{slug}_{q}.mp4'\n" for q in ("b0", "b1", "o" + p)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l.txt", "-i", f"{TMP}/a{suf}.wav", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{OUT}/{slug}{suf}.mp4"], check=True); print("done", slug + suf, round(total, 1), flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "--part": a, b = int(sys.argv[3]), int(sys.argv[4]); asyncio.run(shoot(sys.argv[2], [i / FPS for i in range(a, b)], sys.argv[5]))
    elif sys.argv[1] == "--clean": asyncio.run(shoot(sys.argv[2], [float(x) for x in sys.argv[3:]], clean=True))
    else: main()
