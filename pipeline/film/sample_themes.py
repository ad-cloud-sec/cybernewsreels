# Contact sheet of one timeline in several themes: python3 sample_themes.py tl/<slug>_ig.json out.jpg "t1 t2 t3" [themes...]
import sys, os, subprocess, cv2, numpy as np
tl, out, ts = sys.argv[1], sys.argv[2], sys.argv[3].split(); th = sys.argv[4:] or "film comic storybook noir riso neon pixel woodblock".split()
rows = {t: [] for t in ts}; code = "import asyncio,sys,build;asyncio.run(build.shoot(sys.argv[1],[float(x) for x in sys.argv[2:]]))"
for h in th:
    subprocess.run([sys.executable, "-c", code, tl, *ts], env={**os.environ, "THEME": h}, check=True)
    for t in ts: rows[t].append(cv2.resize(cv2.imread(f"/tmp/fs_{os.path.basename(tl)[:-5]}_{float(t):06.2f}.jpg"), (324, 576), interpolation=cv2.INTER_AREA))
cv2.imwrite(out, np.vstack([np.hstack(r) for r in rows.values()]), [1, 92]); print("ok", th)
