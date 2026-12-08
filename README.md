# cybernewsreels

Video hosting and production pipeline for the [@ad.cybernews](https://www.instagram.com/ad.cybernews/) Instagram reels and [@ad.cybersec](https://www.youtube.com/@ad.cybersec) YouTube videos.

- `pipeline/`: the renderers (Python + Kokoro TTS + ffmpeg, plus a three.js 3D style). Run `pipeline/setup.sh` once.
- `captions/`: captions, pinned comments and fact-check sheets per day.
- `LOG.md`: everything posted, plus open items.
- `CLAUDE.md`: the workflow and rules Claude follows.

Each reel is served by GitHub Pages at:

`https://ad-cloud-sec.github.io/cybernewsreels/reels/<YYYY-MM-DD>/<slug>.mp4`

Instagram fetches the video from that public link when a reel is published.

Blog: https://ad-cloud-sec.github.io
