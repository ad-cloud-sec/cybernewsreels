import sys, asyncio, subprocess, os, http.server, threading, functools
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.abspath(__file__))
def serve():
    h=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    http.server.ThreadingHTTPServer.allow_reuse_address=True
    srv=http.server.ThreadingHTTPServer(("127.0.0.1",int(os.environ.get("PORT","8765"))),h); threading.Thread(target=srv.serve_forever,daemon=True).start()
    import logging
async def main(mode, args):
    serve()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("console", lambda m: print("console:", m.text))
        pg.on("pageerror", lambda e: print("pageerror:", e))
        await pg.goto("http://127.0.0.1:"+os.environ.get("PORT","8765")+"/index.html")
        await pg.wait_for_function("window.READY===true", timeout=60000)
        if mode=="stills":
            for t in args:
                await pg.evaluate(f"renderAt({t})"); await pg.screenshot(path=f"/tmp/still_{t}.jpg", type="jpeg", quality=90)
                print("still", t)
        else:
            a,b_,out=float(args[0]),float(args[1]),args[2]
            ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",out+".tmp.mp4"],stdin=subprocess.PIPE)
            n=int(round((b_-a)*30))
            for i in range(n):
                t=a+i/30
                await pg.evaluate(f"renderAt({t})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
                if i%30==0: print("frame",i,"/",n, flush=True)
            ff.stdin.close(); ff.wait()
            if ff.returncode==0: os.replace(out+".tmp.mp4", out)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2:]))
