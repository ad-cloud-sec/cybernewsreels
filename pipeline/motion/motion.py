# Premium motion renderer: voice + timeline in Python, frames drawn by HTML/CSS in headless Chromium.
# Usage: PLATFORM=ig|yt python3 motion.py <key> [stills]
import os, sys, subprocess
import numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, PIPE); os.chdir(PIPE)
import render4 as k, platform_cfg as PF, render_dec09 as day
from render import tts, music_bed, whoosh, SR
from playwright.sync_api import sync_playwright

FPS = 30
OUT = os.path.join(PIPE, "out4"); os.makedirs(OUT, exist_ok=True)

def narration(key, i, say):
    # VOICE=el uses pre-generated ElevenLabs clips in out4/vo/<key>/<segment>.mp3, otherwise Kokoro.
    if os.environ.get("VOICE") != "el": return tts(say)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(OUT, "vo", key, f"{i}.mp3"), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32); idx = np.where(np.abs(a) > 0.01)[0]
    return a[max(0, idx[0] - 200): idx[-1] + 1600].copy()

def build(key, stills=False):
    story = day.STORIES[key]; slug = story["slug"] + ("_liam" if os.environ.get("VOICE") == "el" else "")
    t = 0.15; tl = []; voice = []
    for i, s in enumerate(story["segments"]):
        a = narration(key, i, s["say"]); dur = len(a) / SR + 0.12
        words = s["show"].split()
        tl.append(dict(scene=s["scene"], start=t, dur=dur, words=words, wt=[t + x for x in k.word_times(a, len(words))], impact=s.get("impact")))
        voice.append((t, a)); t += dur
    total = t + 0.6; n = int(total * SR)
    mix = np.zeros(n, np.float32)
    for st, a in voice: mix[int(st * SR):int(st * SR) + len(a)] += a
    mix += music_bed(n, bpm=124) * 0.55
    for x in tl[1:]:
        s0 = int(x["start"] * SR) - int(0.12 * SR); w = whoosh(); mix[s0:s0 + len(w)] += w[: n - s0] * 1.2
    for x in tl:
        if x["impact"]:
            s1 = int((x["start"] + float(x["impact"]) * x["dur"]) * SR); bm = k.boom()[: n - s1]; mix[s1:s1 + len(bm)] += bm
    mix = mix / np.abs(mix).max() * 0.92
    wav = os.path.join(OUT, slug + PF.SUFFIX + ".wav"); sf.write(wav, mix, SR)
    data = dict(tl=tl, total=total, handle=PF.HANDLE, brand={"ig": "CYBER NEWS", "yt": "CYBERSEC"}[PF.P], cta=PF.CTA)
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        errors = []; pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto("file://" + os.path.join(ROOT, "engine.html"))
        pg.evaluate("d => init(d)", data); pg.evaluate("document.fonts.ready")
        def shot(tt, q=92):
            pg.evaluate("t => seek(t)", tt)
            if errors: raise RuntimeError(errors[0])
            return pg.screenshot(type="jpeg", quality=q)
        if stills:
            from PIL import Image
            import io
            sheet = Image.new("RGB", (360 * 4, 640 * len(tl)))
            for r, x in enumerate(tl):
                for c, f in enumerate([0.12, 0.4, 0.68, 0.92]):
                    sheet.paste(Image.open(io.BytesIO(shot(x["start"] + f * x["dur"]))).resize((360, 640)), (360 * c, 640 * r))
            sheet.save(f"/tmp/motion_{key}.jpg", quality=85); print("total", round(total, 1)); br.close(); return
        mp4 = os.path.join(OUT, slug + PF.SUFFIX + ".mp4")
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-r", str(FPS), "-i", "-", "-i", wav,
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                               "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
        for fi in range(int(total * FPS)):
            ff.stdin.write(shot(fi / FPS))
        ff.stdin.close(); ff.wait(); br.close()
        print(mp4, round(total, 1))

if __name__ == "__main__":
    build(sys.argv[1], len(sys.argv) > 2)
