# Burns a small on-screen source credit into the Dec 11 batch 3 reels (whole duration, under the header).
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(R, "out4")
F = os.path.join(R, "fonts/FiraSans-SemiBold.ttf")
SRC = {"18_us_cyber_command_breach_reported": "SOURCES: NBC NEWS (VIA SOURCES) · BLEEPINGCOMPUTER · PENTAGON STATEMENT",
       "19_australia_cyberattack_wave": "SOURCES: WOOLWORTHS · WESFARMERS · ABC NEWS · HELP NET SECURITY",
       "20_fortimanager_exploited": "SOURCES: FORTINET ADVISORY FG-IR-26-290 · CISA KEV · CUHK ITSC"}
for slug, text in SRC.items():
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
