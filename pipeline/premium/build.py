# Premium 3D reel builder. Usage: KOKORO_VOICE=am_liam python3 build.py <stories_module> <key> [plan|stills|render]
import sys, os, json, subprocess, importlib
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, PIPE); sys.path.insert(0, HERE)
os.environ.setdefault("KOKORO_VOICE", "am_liam")
import render as R, render4 as k
from render import music_bed, whoosh, SR
OUT = os.path.join(PIPE, "out4"); TMP = os.path.join(HERE, "tl"); os.makedirs(TMP, exist_ok=True)

def platform(p):
    os.environ["PLATFORM"] = p; import platform_cfg as PF; return importlib.reload(PF)

def plan(st):
    t = 0.2; body = []; voice = []
    for s in st["segments"]:
        a = R.tts(s["say"]); d = len(a) / SR; words = s["show"].upper().split()
        wt = k.word_times(a, len(words)); ends = list(wt[1:]) + [d]
        seg = dict(start=round(t, 4), dur=round(d + 0.12, 4), words=[[w, round(t + x, 3), round(t + y, 3)] for w, x, y in zip(words, wt, ends)],
                   ov=s.get("ov", []), beat=s.get("beat", ""), impact=s.get("impact"))
        body.append(seg); voice.append((t, a)); t += d + 0.12
    return body, voice, t

def outro(p, t):
    PF = platform(p); a = R.tts(PF.OUTRO_SAY); d = len(a) / SR
    cta = "+ FOLLOW" if p == "ig" else "SUBSCRIBE"
    seg = dict(start=round(t, 4), dur=round(d + 0.6, 4), words=[], outro=True, beat="outro",
               ov=[{"t": "end", "cta": cta, "handle": PF.HANDLE.upper(), "at": 0.0}])
    return seg, a, t + d + 0.6

def audio(body, voice, oseg, oa, total, wav):
    n = int(total * SR); v = np.zeros(n, np.float32)
    for st, a in voice + [(oseg["start"], oa)]: v[int(st * SR):int(st * SR) + len(a)] += a
    mix = v + music_bed(n, bpm=124) * 0.55
    for x in body[1:] + [oseg]:
        s0 = max(0, int(x["start"] * SR) - int(0.1 * SR)); w = whoosh(); mix[s0:s0 + len(w)] += w[: n - s0] * 1.3
    for x in body:
        if x.get("impact") is not None:
            s1 = int((x["start"] + x["impact"] * x["dur"]) * SR); bm = k.boom(); mix[s1:s1 + len(bm)] += bm[: n - s1]
    mix = mix / np.abs(mix).max() * 0.92; sf.write(wav, mix, SR)

def run(cmds):
    ps = [subprocess.Popen(c) for c in cmds]
    for p in ps: p.wait()
    assert all(p.returncode == 0 for p in ps), "shoot failed"

if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1]); key = sys.argv[2]; mode = sys.argv[3] if len(sys.argv) > 3 else "render"
    st = mod.STORIES[key]; slug = st["slug"]
    body, voice, B = plan(st)
    tls = {}
    for p in ("ig", "yt"):
        oseg, oa, total = outro(p, B)
        tl = dict(set=st["set"], target=st.get("target"), pill=st["pill"], keywords=st.get("keywords", ""), source=st.get("source"), segments=body + [oseg], total=round(total, 3))
        path = os.path.join(TMP, f"{slug}_{p}.json"); json.dump(tl, open(path, "w"))
        tls[p] = (f"tl/{slug}_{p}.json", oseg, oa, total)
    print("plan", slug, "body", round(B, 1), "s", flush=True)
    if mode == "plan": sys.exit()
    if mode == "stills":
        ts = [round(s["start"] + f * s["dur"], 2) for s in body for f in (0.15, 0.6, 0.95)] + [round(B + 1.0, 2)]
        subprocess.run(["python3", os.path.join(HERE, "shoot.py"), "stills", tls["ig"][0]] + [str(x) for x in ts], check=True)
        print("stills", ts); sys.exit()
    tlig = tls["ig"][0]; mid = round(B / 2, 3)
    parts = [os.path.join(TMP, f"{slug}_b{i}.mp4") for i in range(2)]
    run([["python3", os.path.join(HERE, "shoot.py"), "video", tlig, "0", str(mid), parts[0]],
         ["python3", os.path.join(HERE, "shoot.py"), "video", tlig, str(mid), str(B), parts[1]]])
    outs = {p: os.path.join(TMP, f"{slug}_o_{p}.mp4") for p in ("ig", "yt")}
    run([["python3", os.path.join(HERE, "shoot.py"), "video", tls[p][0], str(B), str(tls[p][3]), outs[p]] for p in ("ig", "yt")])
    for p in ("ig", "yt"):
        _, oseg, oa, total = tls[p]; suf = "" if p == "ig" else "_yt"
        wav = os.path.join(TMP, f"{slug}{suf}.wav"); audio(body, voice, oseg, oa, total, wav)
        lst = os.path.join(TMP, f"{slug}_{p}.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in parts + [outs[p]]))
        final = os.path.join(OUT, slug + suf + ".mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final + ".tmp.mp4"], check=True)
        os.replace(final + ".tmp.mp4", final); print("done", final, round(total, 1), "s", flush=True)
