# Burns a small on-screen source credit into the Dec 13 reels (whole duration, under the header).
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(R, "out4")
F = os.path.join(R, "fonts/FiraSans-SemiBold.ttf")
SRC = {"28_ryanair_apexx_500k_passengers": "SOURCES: RYANAIR STATEMENT · BLEEPINGCOMPUTER · SECURITY AFFAIRS · IRISH EXAMINER",
       "29_github_may_breach_4300_repos": "SOURCES: GITHUB UPDATE · THE HACKER NEWS · BLEEPINGCOMPUTER · SECURITYWEEK",
       "30_stealers_target_ai_coding_agents": "SOURCES: STEPSECURITY · SOCKET · GEN DIGITAL · CYBER SECURITY NEWS",
       "31_hyderabad_operation_octopus_61_arrested": "SOURCES: HYDERABAD POLICE VIA IANS · SIASAT · THE420",
       "32_uk_fusion_agency_cyber_incident": "SOURCES: UKAEA STATEMENTS · OXFORD MAIL · UKNIP · THURSDAY TIMES",
       "33_vite_dev_server_flaw_exploited": "SOURCES: UNIT 42 · CISA KEV · SOPHOS · THE HACKER NEWS"}
for slug, text in [(a,b) for a,b in SRC.items() if len(sys.argv)<2 or a.startswith(sys.argv[1])]:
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
