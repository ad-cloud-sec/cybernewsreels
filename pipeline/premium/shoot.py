# Films engine.html: python3 shoot.py stills <tl.json> t1 t2 ...   |   python3 shoot.py video <tl.json> <a> <b> <out.mp4>
import sys, asyncio, subprocess, os, http.server, threading, functools, socket
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Q, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return port
async def main(mode, tl, args):
    port = serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: print("pageerror:", e, flush=True))
        await pg.goto(f"http://127.0.0.1:{port}/engine.html?tl={tl}" + ("&clean=1" if os.environ.get("CLEAN") else ""))
        await pg.wait_for_function("window.READY===true", timeout=120000)
        if mode == "stills":
            for t in args:
                await pg.evaluate(f"renderAt({t})"); await pg.screenshot(path=f"/tmp/st_{os.path.basename(tl)}_{t}.jpg", type="jpeg", quality=88)
        else:
            a, e, out = float(args[0]), float(args[1]), args[2]
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                                   "-crf", "17", "-vf", "unsharp=5:5:0.45:5:5:0", "-pix_fmt", "yuv420p", "-r", "30", out + ".tmp.mp4"], stdin=subprocess.PIPE)
            n = int(round((e - a) * 30))
            for i in range(n):
                await pg.evaluate(f"renderAt({a + i / 30})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=97))
            ff.stdin.close(); ff.wait()
            if ff.returncode == 0: os.replace(out + ".tmp.mp4", out)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
