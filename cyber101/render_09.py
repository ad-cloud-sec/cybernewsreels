# Cyber 101 #9 carousel (CIA triad). python3 render_09.py art  -> scene stills, then: python3 render_09.py slides
import sys, os, json, asyncio, threading, functools, http.server
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = f"{HERE}/../pipeline/film"; OUT = f"{HERE}/2026-12-25-cia-triad"; os.makedirs(f"{OUT}/art", exist_ok=True)
S = ["cover", "secret", "change", "open", "recap"]
W = lambda t: f'<b>{t}</b>'
SL = [("", ["THE 3 RULES", "Y:OF CYBERSECURITY"], "Almost every attack breaks one of them.<br>Learn all 3 in one little bakery. Swipe →"),
      ("C = CONFIDENTIALITY", ["Y:KEEP IT SECRET"], f"Only the right people can see it.<br>{W('Broken when:')} passwords or private data leak."),
      ("I = INTEGRITY", ["Y:KEEP IT CORRECT"], f"Nobody changes it without permission.<br>{W('Broken when:')} a bill's bank details get swapped."),
      ("A = AVAILABILITY", ["Y:KEEP IT OPEN"], f"It works when you need it.<br>{W('Broken when:')} fake traffic knocks a website offline."),
      ("SAVE THIS", ["WHICH RULE", "Y:DID IT BREAK?"], f"{W('Ransomware?')} A: your files are locked.<br>If they also steal the data, C breaks too.")]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def html(i):
    tag, head, body = SL[i]; h = "".join(f'<div class="h" style="color:{"#ffd257" if l[:2]=="Y:" else "#fff6e2"}">{l.removeprefix("Y:")}</div>' for l in head)
    lab = "" if i != 4 else "".join(f'<div class="l" style="left:{x}px"><b>{a}</b><br>{b}</div>' for x, a, b in [(206, "C: SECRET", "Data leak"), (540, "I: CORRECT", "Fake edit"), (874, "A: OPEN", "Site down")])
    dots = "".join(f'<i class="{"on" if j==i else ""}"></i>' for j in range(5))
    return f'''<meta charset=utf-8><style>@font-face{{font-family:L;src:url(/pipeline/film/fonts/LilitaOne.ttf)}}@font-face{{font-family:SG;src:url(/pipeline/film/SpaceGrotesk.ttf)}}@font-face{{font-family:IN;src:url(/pipeline/film/Inter.ttf)}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;color:#fff6e2}}img{{position:absolute;inset:0;width:1080px;height:1350px}}
.s{{position:absolute;inset:0;background:linear-gradient(#1c0f2cdd,#1c0f2c66 24%,#1c0f2c00 38%)}}
.t{{position:absolute;top:44px;font:700 25px SG;letter-spacing:3px;-webkit-text-stroke:7px #2a1440;paint-order:stroke fill}}
.c{{position:absolute;top:98px;left:0;right:0;text-align:center}}.k{{display:inline-block;background:#e2402f;border-radius:40px;padding:9px 32px 11px;font:400 40px L;letter-spacing:2px;margin-bottom:10px}}
.h{{display:table;margin:0 auto;font:400 124px/1.03 L;white-space:nowrap;-webkit-text-stroke:18px #2a1440;paint-order:stroke fill;text-shadow:0 9px 0 #2a1440}}
.p{{position:absolute;left:44px;right:44px;bottom:64px;background:#2a1440f2;border:5px solid #ffd257;border-radius:30px;padding:24px 34px 26px;font:700 39px/1.3 IN;text-align:center}}.p b{{color:#ffd257;font-weight:800}}
.l{{position:absolute;top:966px;transform:translateX(-50%);width:300px;text-align:center;font:700 34px/1.25 IN;-webkit-text-stroke:9px #2a1440;paint-order:stroke fill}}.l b{{font:400 54px L;color:#ffd257}}
.d{{position:absolute;bottom:24px;left:0;right:0;text-align:center}}.d i{{display:inline-block;width:15px;height:15px;border-radius:9px;background:#fff6e288;margin:0 6px}}.d .on{{background:#ffd257;width:40px}}</style>
<img src="art/{i+1:02d}.png?{os.path.getmtime(f"{OUT}/art/{i+1:02d}.png")}"><div class="s"></div><div class="t" style="left:48px">AD · CYBER NEWS</div><div class="t" style="right:48px;color:#ffd257">CYBER 101 · #9</div>
<div class="c">{f'<span class="k">{tag}</span>' if tag else ''}{h}</div>{lab}<div class="p">{body}</div><div class="d">{dots}</div>
<script>document.fonts.ready.then(()=>{{document.querySelectorAll('.h').forEach(e=>{{const w=e.offsetWidth;if(w>960)e.style.fontSize=124*960/w+'px'}});window.OK=1}})</script>'''
async def main(mode, only):
    root = os.path.abspath(f"{HERE}/.."); srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = f"http://127.0.0.1:{srv.server_port}"
    async with async_playwright() as p:
        ex = next(x for x in ["/usr/bin/google-chrome", "/opt/pw-browsers/chromium", None] if x is None or os.path.isfile(x)); b = await p.chromium.launch(executable_path=ex, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        if mode == "art":
            tl = {"slug": "c101_09", "set": "bakery", "theme": "storybook", "pill": ["CYBER 101", "#ffcf5a"], "segments": [{"start": i * 4, "dur": 4, "beat": s, "words": []} for i, s in enumerate(S)]}
            json.dump(tl, open(f"{FILM}/tl/c101_09_ig.json", "w")); pg = await b.new_page(viewport={"width": 1080, "height": 1920}); pg.on("console", lambda m: print(m.text[:300]) if m.type == "error" else None); pg.on("pageerror", lambda e: print("ERR", e))
            await pg.goto(f"{base}/pipeline/film/film.html?tl=tl/c101_09_ig.json&clean=1"); await pg.wait_for_function("window.READY===true", timeout=120000); await pg.evaluate("document.fonts.load('40px LilitaOne')")
            for i in only: await pg.evaluate(f"renderAt({i*4+2.3})"); await pg.screenshot(path=f"{OUT}/art/{i+1:02d}.png", clip={"x": 0, "y": 285, "width": 1080, "height": 1350})
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i in only:
            open(f"{OUT}/_s.html", "w").write(html(i)); await pg.goto(f"{base}/cyber101/{os.path.basename(OUT)}/_s.html?{i}"); await pg.wait_for_function("window.OK===1"); await pg.screenshot(path=f"{OUT}/{i+1:02d}.jpg", type="jpeg", quality=93)
        os.remove(f"{OUT}/_s.html"); await b.close()
asyncio.run(main(sys.argv[1], [int(x) - 1 for x in sys.argv[2:]] or range(5)))
