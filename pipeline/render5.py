# Face + own voice edit: face intro -> kinetic scenes over AD's voiceover (face bubble) -> face outro.
import os, sys, math, subprocess
os.environ["AI_TAG"] = "0"
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render3 as b
import render4 as k
from render import music_bed, whoosh, ease_out, ease_back

W, H, FPS, SR = 1080, 1920, 30, 48000
FACE = os.environ.get("FACE_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "face"))
ACC, TEXT, DARK = b.ACC, b.TEXT, b.DARK
head, mono = b.head, b.mono

def words(s):
    out = []
    for tok in s.split():
        w, t = tok.rsplit("@", 1); out.append((w, float(t)))
    return out

INTRO = dict(src="intro_clean.mp4", ss=0.0, dur=4.25, cap=words(
    "HEY,@0.00 IT'S@0.64 AD.@0.92 IF@1.86 YOU@2.06 DOWNLOAD@2.16 GAME@2.40 CHEATS,@2.70 YOU@3.08 NEED@3.32 TO@3.46 SEE@3.58 THIS.@3.76"))
OUTRO = dict(src="outro_clean.mp4", ss=0.30, dur=3.10, cap=words(
    "STAY@0.18 SAFE.@0.64 I'M@1.46 AD.@1.64 FOLLOW@2.18 FOR@2.28 MORE.@2.44"))
VO = dict(src="vo_edit.mp4", ss=0.0, dur=29.80)
SCN = [  # (scene, vo start, impact offset, caption words with vo-local times)
    ("fake_pages", 0.0, None, words("RESEARCHERS@0.00 AT@0.42 JFROG@0.76 FOUND@1.20 OVER@1.54 5,000@1.90 FAKE@3.02 CHEAT@3.26 PAGES@3.58 ON@3.84 HUGGING@4.46 FACE@4.70 AND@4.96 GITHUB.@5.18")),
    ("stars", 5.9, 2.0, words("TO@6.06 LOOK@6.22 LEGIT,@6.42 THEY@6.96 TRADED@7.00 ABOUT@7.26 340,000@7.88 FAKE@9.40 GITHUB@9.64 STARS.@9.96")),
    ("clickfix", 10.7, None, words("THEN@10.84 A@11.00 FAKE@11.56 DOWNLOAD@11.76 PAGE@12.06 TELLS@12.44 YOU@12.70 TO@12.94 PRESS@13.02 WINDOWS@13.22 +@13.54 R,@14.00 PASTE@14.88 A@15.00 COMMAND,@15.18 AND@15.34 HIT@15.64 ENTER.@16.08")),
    ("steal", 16.6, 0.6, words("THAT@16.76 INSTALLS@16.82 MALWARE@17.16 BUILT@17.46 TO@17.76 STEAL@17.96 YOUR@18.14 BROWSER@18.34 PASSWORDS,@18.56 COOKIES,@19.26 AND@19.98 STEAM@20.06 AND@20.46 ROBLOX@21.52 LOGINS.@22.42")),
    ("rule", 23.1, 1.2, words("SO@23.28 HERE'S@23.48 THE@23.74 RULE.@23.84 NEVER@24.30 PASTE@24.44 COMMANDS@25.00 FROM@25.48 DOWNLOAD@25.78 PAGES.@26.08 ALREADY@26.38 DID?@26.86 CHANGE@27.24 YOUR@27.78 PASSWORDS@27.96 FROM@28.22 ANOTHER@28.78 DEVICE.@29.00")),
]
T_VO = INTRO["dur"]; T_OUT = T_VO + VO["dur"] + 0.1; TOTAL = T_OUT + OUTRO["dur"]

def chunks(ws):
    out, cur = [], []
    for i, (w, t) in enumerate(ws):
        cur.append(i)
        if len(cur) == 3 or w[-1] in ".,?!" or (len(cur) == 2 and len(w) > 9):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def draw_caption(c, ws, tt, y):
    cs = chunks(ws); wi = max([i for i, (_, t) in enumerate(ws) if t <= tt] or [0])
    grp = next(g for g in cs if wi in g)
    k.caption.__globals__  # same style as render4, custom y
    d = ImageDraw.Draw(c); f = head(112)
    line = " ".join(ws[i][0] for i in grp)
    while d.textlength(line, font=f) > W - 140: f = head(f.size - 6)
    x = (W - d.textlength(line, font=f)) / 2; age = tt - ws[wi][1]
    for i in grp:
        w = ws[i][0]; cur = i == wi
        sc = 1 + (0.12 * (1 - ease_out(min(1, age / 0.12))) if cur else 0)
        ff = head(int(f.size * sc)) if sc != 1 else f
        wb = d.textlength(w, font=f)
        d.text((x + wb / 2, y), w, font=ff, fill=ACC if cur else TEXT, stroke_width=8, stroke_fill=DARK, anchor="mm")
        x += wb + d.textlength(" ", font=f) + 8

def reader(src, ss, dur):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(FACE, src),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", str(FPS), "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) == W * H * 3: last = Image.frombuffer("RGB", (W, H), buf); yield last
        else:
            while True: yield last

def audio(src, ss, dur):
    a = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(FACE, src),
                        "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(a, np.float32).copy()

SHADE = Image.new("L", (1, H))
for y in range(H): SHADE.putpixel((0, y), int(200 * max(0, (y - 1150) / 770) ** 1.3))
SHADE = SHADE.resize((W, H))
BUB_R = 175; BUB_C = (W - 60 - BUB_R, 1640)
BUB_MASK = Image.new("L", (BUB_R * 2, BUB_R * 2)); ImageDraw.Draw(BUB_MASK).ellipse((0, 0, BUB_R * 2 - 1, BUB_R * 2 - 1), fill=255)

def face_full(fr, lt, dur, seg_i, ws, outro=False):
    z = 1.0 + 0.06 * (lt / dur)  # slow push-in
    lw, lh = int(W * z), int(H * z)
    im = fr.resize((lw, lh), Image.BILINEAR).crop(((lw - W) // 2, int((lh - H) * 0.4), (lw - W) // 2 + W, int((lh - H) * 0.4) + H)).convert("RGBA")
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 10), Image.new("L", (W, H), 12), Image.new("L", (W, H), 18), SHADE)))
    d = ImageDraw.Draw(im)
    b.header(im, seg_i, len(SCN) + 2, min(1, lt / dur), lt)
    d.rectangle((0, 170, 10, H), fill=ACC)
    if outro:  # handle + follow pill
        p = max(0.1, ease_back(min(1, max(0, lt - 1.9) / 0.4)))
        f = head(int(64 * p)); txt = "@ad.cybernews"; tw_ = d.textlength(txt, font=f)
        y = 1720; d.rounded_rectangle((W / 2 - tw_ / 2 - 40, y - 60, W / 2 + tw_ / 2 + 40, y + 60), 60, fill=ACC)
        d.text((W / 2, y), txt, font=f, fill=b.ON_ACC, anchor="mm")
    draw_caption(im, ws, lt, 1450 if not outro else 1450)
    return im

def face_bubble(c, fr, t):
    s = 1.0 + 0.03 * math.sin(t * 3)
    side = 1000; cx, cy = 520, 1000  # face centre in source frame
    crop = fr.crop((cx - side // 2, cy - side // 2 - 60, cx + side // 2, cy + side // 2 - 60)).resize((BUB_R * 2, BUB_R * 2), Image.BILINEAR)
    d = ImageDraw.Draw(c); x, y = BUB_C
    d.ellipse((x - BUB_R - 14 + 10, y - BUB_R - 14 + 10, x + BUB_R + 14 + 10, y + BUB_R + 14 + 10), fill=b.SHADOW)
    d.ellipse((x - BUB_R - 12, y - BUB_R - 12, x + BUB_R + 12, y + BUB_R + 12), fill=ACC)
    c.paste(crop, (x - BUB_R, y - BUB_R), BUB_MASK)
    lbl = "AD"; f = mono(26); w = d.textlength(lbl, font=f)
    d.rectangle((x - w / 2 - 16, y + BUB_R - 6, x + w / 2 + 16, y + BUB_R + 34), fill=DARK, outline=ACC, width=3)
    d.text((x, y + BUB_R + 14), lbl, font=f, fill=ACC, anchor="mm")

def build(slug="v3_fake_game_cheats_face"):
    n = int((TOTAL + 0.4) * SR)
    voice = np.zeros(n, np.float32)
    for seg, st in ((INTRO, 0.0), (VO, T_VO), (OUTRO, T_OUT)):
        a = audio(seg["src"], seg["ss"], seg["dur"]); i = int(st * SR); voice[i:i + len(a)] += a[: n - i]
    bed = music_bed(n // 2 + 1, bpm=124)  # render.music_bed is 24k
    bed = np.repeat(bed, 2)[:n] * 0.22
    mix = voice + bed
    cuts = [T_VO + s[1] for s in SCN] + [T_OUT]
    for c0 in cuts:
        w = np.repeat(whoosh(), 2); s0 = max(0, int((c0 - 0.1) * SR)); mix[s0:s0 + len(w)] += w * 0.8
    for sc, st, imp, _ in SCN:
        if imp is not None:
            bm = np.repeat(k.boom(), 2); s1 = int((T_VO + st + imp) * SR); mix[s1:s1 + len(bm)] += bm * 0.7
    mix = mix / np.abs(mix).max() * 0.95
    wav = os.path.join(k.OUT, slug + ".wav"); sf.write(wav, mix, SR)
    mp4 = os.path.join(k.OUT, slug + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                           "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    r_in, r_vo, r_out = reader(**{x: INTRO[x] for x in ("src", "ss", "dur")}), reader(**VO), reader(**{x: OUTRO[x] for x in ("src", "ss", "dur")})
    vo_frames = 0
    for fi in range(int(TOTAL * FPS)):
        tt = fi / FPS
        if tt < T_VO:
            canvas = face_full(next(r_in), tt, INTRO["dur"], 0, INTRO["cap"])
        elif tt < T_OUT:
            vt = tt - T_VO; fr = next(r_vo) if vt < VO["dur"] else next(r_vo)
            cur = max(i for i, s in enumerate(SCN) if vt >= s[1] - 0.03)
            sc, st, imp, ws = SCN[cur]; nxt = SCN[cur + 1][1] if cur + 1 < len(SCN) else VO["dur"]
            dur = nxt - st; lt = max(0, vt - st)
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
            k.SCENES[sc](d, lt, dur)
            z = 1 + 0.05 * min(1, lt / max(1, dur))
            ox = oy = 0
            if imp is not None and 0 <= lt - imp < 0.3:
                amp = 18 * (1 - (lt - imp) / 0.3); ox, oy = int(amp * math.sin(tt * 90)), int(amp * math.cos(tt * 70))
            lw, lh = int(W * z), int(H * z)
            layer = layer.resize((lw, lh), Image.BILINEAR).crop(((lw - W) // 2, (lh - H) // 2, (lw - W) // 2 + W, (lh - H) // 2 + H))
            canvas = b.background(tt)
            b.header(canvas, cur + 1, len(SCN) + 2, min(1, lt / dur), tt)
            canvas.alpha_composite(layer, (ox, oy))
            if lt < 0.08:
                canvas.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(90 * (1 - lt / 0.08)))))
            draw_caption(canvas, ws, vt, 1300)
            face_bubble(canvas, fr, tt)
        else:
            lt = tt - T_OUT
            canvas = face_full(next(r_out), lt, OUTRO["dur"], len(SCN) + 1, OUTRO["cap"], outro=True)
            if lt < 0.08: canvas.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(90 * (1 - lt / 0.08)))))
        ff.stdin.write(canvas.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("done", mp4, round(TOTAL, 1), "s", flush=True)

if __name__ == "__main__":
    build()
