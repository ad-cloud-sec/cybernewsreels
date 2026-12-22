# Film-look cover for reel 64. Reuses covers_dec22.py with its own job.
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(HERE, "covers_dec22.py"); src = open(__file__).read()
a, b = src.index("JOBS = ["), src.index("for slug, t, kick")
job = 'JOBS = [("64_openai_agents_virtual_wedding", 2.3, "REAL. OPENAI SAYS SO", [("AI AGENTS PLANNED", W), ("A WEDDING", Y)], None)]\n'
exec(compile(src[:a] + job + src[b:].replace('"62": 330', '"62": 330, "64": 330').replace("base.crop((0, 0, 1080, 6)).resize(", "base.crop((0, 0, 1080, 6)).resize((1, 1)).resize(").replace("(d, 540, 1555,", "(d, 540, 1770,"), __file__, "exec"))
