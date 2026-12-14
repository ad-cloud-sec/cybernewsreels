# Premium 3D look (SAMPLE, not adopted yet)

Dec 14, 2026: AD said "We are still on the basic animations. We need to upgrade our visuals" and asked Claude to pick the best direction.
Sample: samples/2026-12-14_premium_3d_nasa_hook.mp4 (10 s hook of reel 37).

- three.js scene (instanced "data city" towers, emissive window textures, bloom, fog, particles, cinematic camera dolly) rendered in headless Chrome (system google-chrome, SwiftShader), plus HTML/CSS overlay: glass panels with 3D tilt, spring animations, Anton headlines, karaoke captions with keyword highlight, film grain, vignette.
- index.html exposes renderAt(t); words.js (window.WORDS = [[word,start,end],...]) drives captions; shoot.py films it: `PORT=8771 python3 shoot.py video 0 5 out.mp4` (run two halves in parallel on 2 CPUs; ~1 min per 5 s).
- node_modules: symlink to pipeline/r3d/node_modules (three 0.170, `cd r3d && npm ci`).
- Not the channel style until AD confirms (rule: new looks are shown first).
