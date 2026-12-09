# Stock-footage renderer: Mixkit clips (free licence, commercial use, no attribution) + big word-highlight captions.
# Usage: KOKORO_VOICE=am_liam PLATFORM=ig|yt python3 stock/stock.py <key> [stills]
import os, sys, json, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, PIPE); os.chdir(PIPE)
import render4 as k, platform_cfg as PF, render_dec09 as day
from render import tts, music_bed, whoosh, SR
W, H, FPS = 1080, 1920, 30
CLIPS = os.environ.get("CLIPS", "/tmp/stock"); OUT = os.path.join(PIPE, "out4"); os.makedirs(OUT, exist_ok=True)
FONT = ImageFont.truetype(os.path.join(PIPE, "fonts/FiraSans-Black.ttf"), 92)
SMALL = ImageFont.truetype(os.path.join(PIPE, "fonts/FiraSans-Black.ttf"), 38)
GRAD = np.zeros((H, 1, 1), np.float32)
for y in range(H): GRAD[y] = 1 - 0.78 * max(0, (y - 1000) / 920) - 0.1

def chunks(words, wt):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if len(cur) >= 4 or w[-1] in ".,?!:" : out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def caption(frame, words, ch, active, d_scale=1.0):
    im = Image.fromarray(frame); d = ImageDraw.Draw(im)
    lines, cur = [], []
    for i in ch:
        if cur and d.textlength(" ".join(words[j] for j in cur + [i]), font=FONT) > 940: lines.append(cur); cur = []
        cur.append(i)
    lines.append(cur); y = 1480 - len(lines) * 60; sp = d.textlength(" ", font=FONT)
    for ln in lines:
        tot = sum(d.textlength(words[i], font=FONT) for i in ln) + sp * (len(ln) - 1); x = (W - tot) / 2
        for i in ln:
            wl = d.textlength(words[i], font=FONT)
            if i == active:
                d.rectangle([x - 12, y - 4, x + wl + 12, y + 112], fill=(255, 214, 10)); d.text((x, y), words[i], font=FONT, fill="black")
            else:
                d.text((x + 3, y + 3), words[i], font=FONT, fill=(0, 0, 0)); d.text((x, y), words[i], font=FONT, fill="white")
            x += wl + sp
        y += 125
    d.text((60, 70), "AD | CYBER NEWS" if PF.P == "ig" else "AD | CYBERSEC", font=SMALL, fill="white")
    return np.asarray(im)

def bg_frames(clip, start, dur):
    n = int(dur * FPS) + 1
    vf = f"scale=1188:2112:force_original_aspect_ratio=increase,crop=1080:1920:x='(iw-1080)*t/{max(dur,1):.3f}':y='(ih-1920)/2'"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", str(start), "-i", f"{CLIPS}/{clip}.mp4", "-t", f"{dur+0.1:.3f}", "-r", str(FPS),
                          "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.kill()

def build(key, stills=False):
    story = day.STORIES[key]; slug = story["slug"]; cm = json.load(open(os.path.join(ROOT, "clips.json")))[key]
    t = 0.15; tl = []; voice = []
    for i, s in enumerate(story["segments"]):
        a = tts(s["say"]); dur = len(a) / SR + 0.12
        words = s["show"].split() if i < len(story["segments"]) - 1 else PF.OUTRO_SHOW.split()
        tl.append(dict(start=t, dur=dur, words=words, wt=[t + x for x in k.word_times(a, len(words))], impact=s.get("impact"), clip=cm[min(i, len(cm) - 1)]))
        voice.append((t, a)); t += dur
    total = t + 0.6; n = int(total * SR); mix = np.zeros(n, np.float32)
    for st, a in voice: mix[int(st * SR):int(st * SR) + len(a)] += a
    mix += music_bed(n, bpm=124) * 0.45
    for x in tl[1:]:
        s0 = int(x["start"] * SR) - int(0.12 * SR); w = whoosh(); mix[s0:s0 + len(w)] += w[: n - s0] * 1.0
    for x in tl:
        if x["impact"]:
            s1 = int((x["start"] + float(x["impact"]) * x["dur"]) * SR); bm = k.boom()[: n - s1]; mix[s1:s1 + len(bm)] += bm
    mix = mix / np.abs(mix).max() * 0.92
    voice_tag = os.environ.get("KOKORO_VOICE", "am_michael"); slug_out = slug + ("_stock") + PF.SUFFIX
    wav = os.path.join(OUT, slug_out + ".wav"); sf.write(wav, mix, SR)
    def frame(fi, bgs):
        tt = fi / FPS
        x = next((q for q in reversed(tl) if q["start"] - 0.06 <= tt), tl[0])
        return x, tt
    mp4 = os.path.join(OUT, slug_out + ".mp4"); sheet = []
    ff = None if stills else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    fi = 0; total_frames = int(total * FPS)
    for si, x in enumerate(tl):
        end = tl[si + 1]["start"] if si + 1 < len(tl) else total
        nf = int(round(end * FPS)) - fi
        chs = chunks(x["words"], x["wt"]); cur = 0
        for j, bg in enumerate(bg_frames(x["clip"][0], x["clip"][1], nf / FPS + 0.2)):
            if j >= nf: break
            tt = fi / FPS
            act = max([w for w in range(len(x["words"])) if x["wt"][w] - 0.03 <= tt] or [0])
            ch = next(c for c in chs if act in c)
            f = (bg.astype(np.float32) * GRAD).astype(np.uint8)
            f = caption(f, x["words"], ch, act)
            if ff: ff.stdin.write(f.tobytes())
            elif j in (int(nf * 0.5),): sheet.append(Image.fromarray(f).resize((360, 640)))
            fi += 1
    if ff: ff.stdin.close(); ff.wait(); print(mp4, round(total, 1))
    else:
        S = Image.new("RGB", (360 * 4, 640 * ((len(sheet) + 3) // 4)))
        for i, im in enumerate(sheet): S.paste(im, ((i % 4) * 360, (i // 4) * 640))
        S.save(f"/tmp/stock_{key}.jpg", quality=88); print("stills", len(sheet), round(total, 1))

if __name__ == "__main__":
    build(sys.argv[1], len(sys.argv) > 2)
