# Themed cover for any reel. Font, colours and art style follow the reel's theme.
# python3 covers.py <slug> <date> <t> "KICKER" "LINE 1:w" "LINE 2:y" [--stamp FALSE]   (w white, y yellow, r red). Writes reels/<date>/covers/<slug>.jpg and _yt.jpg
import sys, os, re, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; stp = None
if "--stamp" in a: i = a.index("--stamp"); stp = a[i + 1]; del a[i:i + 2]
slug, date, t, kick, lines = a[0], a[1], float(a[2]), a[3], a[4:]
th = os.environ.get("THEME") or json.load(open(f"{HERE}/tl/{slug}_ig.json")).get("theme", "film")
row = next(l for l in open(f"{HERE}/themes.js") if re.match(rf"\s*{th}:", l)); hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
font = re.search(r"head:'(\w+)'", row); cols = re.search(r"c:\[([^\]]+)\]", row)
__file__ = f"{HERE}/covers_dec22.py"; src = open(__file__).read(); x, y = src.index("JOBS = ["), src.index("for slug, t, kick")
head, tail = src[:x].replace("2026-12-22", date), src[y:]
g = {"__file__": __file__, "__name__": "covers"}; exec(compile(head, __file__, "exec"), g)
if font: g["F"] = lambda s, P=f"{HERE}/fonts/{font.group(1)}.ttf": g["ImageFont"].truetype(P, int(s * (.62 if "Press" in P else .8)))
if cols:
    w, ye, rd = [hx(c) for c in re.findall(r"#\w{6}", cols.group(1))]; g.update(W=w, Y=ye, R=rd)
if th == "riso": g["INK"] = (255, 246, 228)
if th == "storybook": g["INK"] = (42, 20, 64)
g["JOBS"] = [(slug, t, kick, [(l.rsplit(":", 1)[0], g[l.rsplit(":", 1)[1].upper()]) for l in lines], stp)]; g["sys"].argv = ["covers.py"]
tail = tail.replace("}.get(slug[:2], 0)", "}.get(slug[:2], 330)").replace("base.crop((0, 0, 1080, 6)).resize(", "base.crop((0, 0, 1080, 6)).resize((1, 1)).resize(").replace("(d, 540, 1555,", "(d, 540, 1770,")
if th in ("storybook", "cinema", "comic"): tail = tail.replace("base.crop((0, 0, 1080, 6)).resize((1, 1)).resize((1080, off + 2))", "base.crop((0, 0, 1080, off or 6)).transpose(1)")  # mirror the top, a flat band shows a seam
if th == "cinema": tail = tail.replace("(d, 540, 1770,", "(d, 540, 1838,")
if stp and len(stp) > 8: tail = tail.replace("stamp(im, stp, 540, 1400, 210)", "stamp(im, stp, 540, 1040, 140)").replace("stamp(yt, stp, 960, 520, 110)", "stamp(yt, stp, 960, 235, 76)").replace("(ImageDraw.Draw(im), 540, 1590,", "(ImageDraw.Draw(im), 540, 1690,")  # long verdicts
exec(compile(tail, __file__, "exec"), g)
