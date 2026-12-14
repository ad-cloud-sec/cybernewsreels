# Burns the on-screen source credit into the Dec 14 reels.
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(R, "out4")
F = os.path.join(R, "fonts/FiraSans-SemiBold.ttf")
SRC = {
 "34_azure_outage_grounds_indigo": "SOURCES: MICROSOFT AZURE STATUS · ECONOMIC TIMES (VIA PARADE) · THE TRAVELER",
 "35_delhi_police_84_crore_nbfc_fraud": "SOURCES: DELHI POLICE VIA PTI (THEPRINT) · DECCAN HERALD · UNI",
 "36_fnatic_ai_assisted_breach": "SOURCES: FNATIC STATEMENT · INSIDER GAMING · HAVE I BEEN PWNED",
}
import sys
for slug, text in SRC.items():
    if len(sys.argv) > 1 and not any(a in slug for a in sys.argv[1:]): continue
    im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = 28
    while d.textlength(text, font=ImageFont.truetype(F, s)) > 1000: s -= 1
    f = ImageFont.truetype(F, s); w = d.textlength(text, font=f)
    d.rounded_rectangle(((1080 - w) / 2 - 16, 8, (1080 + w) / 2 + 16, 52), 10, fill=(5, 10, 14, 170))
    d.text((540, 30), text, font=f, fill=(220, 230, 232, 255), anchor="mm")
    png = f"/tmp/src_{slug}.png"; im.save(png)
    for suf in ("", "_yt"):
        src = os.path.join(OUT, slug + suf + ".mp4"); dst = os.path.join(OUT, slug + suf + "_src.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", png, "-filter_complex", "[0][1]overlay=0:1395",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], check=True)
        os.replace(dst, src); print("ok", slug + suf)
