# YouTube thumbnails (1280x720) for the Dec 10 reels, made for the Dec 29 catch-up.
# Background: a text-free strip of each reel's own licensed B-roll.
import subprocess, io, os, sys, re
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(R, "covers_dec11.py")).read().split('make("14_')[0]
__file__ = os.path.join(R, "covers_dec11.py"); exec(src)
D = os.path.join(R, "..", "reels", "2026-12-10"); OUT = os.path.join(D, "covers"); os.makedirs(OUT, exist_ok=True)
def go(slug, t, box, lines, kicker):
    global frame
    raw = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",os.path.join(D, slug+"_yt.mp4"),"-frames:v","1","-f","image2pipe","-vcodec","png","-"],capture_output=True).stdout
    im = Image.open(io.BytesIO(raw)).convert("RGB").crop(box)
    im = ImageEnhance.Brightness(im).enhance(1.5)
    frame = lambda c, t: im
    make(slug, "", 0, 0.5, lines, kicker)
    os.remove(os.path.join(OUT, slug + ".jpg"))
go("11_hashicorp_terraform_breach", 1, (0,420,1080,1028), [("TERRAFORM", WHITE, True), ("CLOUD BREACHED", RED, True)], "HASHICORP CONFIRMED · DEC 9")
go("12_nemesiis_patched_tuesday_hacked_wednesday", 1, (0,330,1080,938), [("PATCHED TUESDAY", WHITE, True), ("HACKED WEDNESDAY", RED, True)], "WINDOWS WEB SERVERS")
if len(sys.argv) > 1 and sys.argv[1] == "13":
    go("13_india_ai_agent_bank_fraud_warning", 1, (0,480,1080,1088), [("INDIA WARNS BANKS", WHITE, True), ("AI AGENT ATTACKS", RED, True)], "HOME MINISTRY ALERT · DEC 2026")
