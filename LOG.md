# Reels log

Newest first. Update after every render, approval and post, and push straight away. Both Claude Code and Claude chat read this file.

## Open items

- [ ] Long video #2 (first in AD's real voice): "Is your smart TV spying on you? How to check any brand". Script APPROVED by AD Dec 9. Split into 13 recording chunks in longform/smart-tv-tracking/script.md. NEXT: AD records 01.m4a to 13.m4a on his phone. Then: clean audio, word timings, render. Recheck before publishing: Hisense reply, Texas cases for Sony, Hisense and TCL. Weekday for long videos not chosen yet
- [ ] AD: pin the question comments on the Dec 8 posts (3 Instagram, 3 YouTube)
- [ ] AD: choose a daily time for the scheduled run, then approve the scheduled task card
- [ ] Set up the daily scheduled task once the time is chosen
- [x] Laptop (Windows) Claude Code set up Dec 8: Python 3.12 venv, setup.sh ok, Composio via the claude.ai connector, IG and YT verified with read-only checks
- [x] Laptop: test render done Dec 8 (Hisense reel, Instagram, 40.1 s, not posted)
- [ ] AD: pin the question comments on the Exchange reel (Instagram and YouTube)
- [ ] After Dec 8 Patch Tuesday (about 11:30 PM IST): check for an Exchange patch. If one shipped, update both captions and comment on both posts
- [ ] After the YouTube quota resets (1:30 PM IST Dec 9): read and draft a reply to the new comment on the long PQC video (youtu.be/OB8UO1Pi2UQ). Reply only with AD's approval
- [ ] Retry after the YouTube API quota resets (hit Dec 8, 16:04 UTC): set publicStatsViewable true on aHxk52zpyuY, V-gfO9GaLhQ, X6WDzPHL7qI (full status body as in CLAUDE.md step 3). Only extended stats are hidden, view counts stay visible. CLAUDE.md step 3 is fixed

## 2026-12-09 (code: pipeline/render_dec09.py, pipeline/motion/)

Status: SAMPLE of new "premium motion" style (WhatsApp, Instagram cut) waiting for AD's OK. NOT posted.

AD found the PIL animations too basic and chose premium motion (HTML/CSS in headless Chromium). Today's 3 stories wait for the new style:
- WhatsApp Scam Alert (sample: reels/2026-12-09/08_whatsapp_scam_alert.mp4)
- Chaos ransomware takedown (script ready, motion scenes not built)
- December Patch Tuesday, 2 exploited zero-days (script ready, motion scenes not built)

Voice: AD asked for a more natural voice, then said to use ElevenLabs. Sent 4 stock-voice samples (Liam, Chris, Brian, Jessica, Multilingual v2). AD picked 1 = Liam (voice_id TX3LPaxmHKxFdv7VOQHJ). Preview with Liam sent to AD as a file, not pushed to Pages. Render with VOICE=el, clips in pipeline/out4/vo/<key>/<segment>.mp3. WAITING: paid plan decision (free tier has no commercial license, do not publish or post free-tier audio).

Exchange check Dec 9: most outlets report no patch for CVE-2026-145693, BleepingComputer says patched. MSRC not checked directly. Yesterday's captions unchanged.

## 2026-12-08, second batch (captions: captions/2026-12-08-exchange.md, code: pipeline/render_dec8b.py)

Status: POSTED Dec 8, 15:52 UTC (approved by AD). No patch at 15:50 UTC.

| Story | Instagram | YouTube |
|---|---|---|
| Exchange Server zero-day CVE-2026-145693 | https://www.instagram.com/reel/DgsXg4-gp8F/ | https://youtu.be/xB5YvQfQ2-4 |

Exchange Server zero-day CVE-2026-145693. Verified Dec 8 against MSRC, CVE.org, NVD and the CISA KEV catalog.

Note: the chat session wrongly rejected this CVE earlier on Dec 8 because search results hadn't indexed it yet (disclosed Dec 6). Lesson: check MSRC, NVD and CISA KEV directly before rejecting a new CVE.

## Laptop setup (Windows), done 2026-12-08

Test render of the Dec 8 TV reel works (40 s, about 2 min 15 s). Nothing posted or added to `reels/`.

Python 3.12 venv at `pipeline/.venv` (not committed). In Git Bash, from `pipeline/`:

```
source .venv/Scripts/activate
PYTHONUTF8=1 PLATFORM=ig python render_dec8.py tv
```

First-time setup: `py -3.12 -m venv .venv`, activate, `bash setup.sh`. The 3D (`r3d/`) path is not tested on this machine.

## 2026-12-08 (captions: captions/2026-12-08.md, code: pipeline/render_dec8.py)

Status: POSTED (approved by AD)

| Story | Instagram | YouTube |
|---|---|---|
| Chrome distrusts P-256 CAs from Mar 15, 2027 + OpenAI/Anthropic crypto flaws | https://www.instagram.com/reel/DgsNZvfuXe3/ | https://youtu.be/aHxk52zpyuY |
| SEVA ransomware laundering service shut down (Belgrade arrests, €270M+ frozen) | https://www.instagram.com/reel/DgsNYlZibBi/ | https://youtu.be/V-gfO9GaLhQ |
| Hisense VIDAA TV sent ACR fingerprints to Nexxen with personalised ads off | https://www.instagram.com/reel/DgsNYaHBxRb/ | https://youtu.be/X6WDzPHL7qI |

Rejected (failed verification): TeamViewer "max severity" (really high 8.8, fixed in 15.84, not exploited), Android 18 NFC claim.

## 2026-12-05 to 2026-12-07

Nothing posted. The Dec 4 scheduled task was a one-off, not recurring.

## 2026-12-04 (captions: captions/2026-12-04.md, code: pipeline/render_today.py, r3d/)

| Story | Instagram | YouTube |
|---|---|---|
| AI hacker failed against Perplexity, then got into 2 other companies (unnamed) | https://www.instagram.com/reel/DghjDxGhMHY/ | https://youtu.be/c_yTfeaUeiY |
| WhatsApp on iPhone: update iOS | https://www.instagram.com/reel/DghjFNtJSzU/ | https://youtu.be/3HnJ8qmSvPk |
| Fake MCP servers stealing crypto (not a Claude or Cursor bug) | https://www.instagram.com/reel/DghjDjChjlP/ | https://youtu.be/xqkpfwG4TpM |
| Cloudflare CEO "things worse than that" (3D clay reel) | https://www.instagram.com/reel/DghEDmZoliE/ | https://youtu.be/bXodGwAT91Q |
| Long-form: Did AI just break encryption? Post-quantum explainer (captions/2026-12-04-pqc-explainer.txt) | | https://youtu.be/OB8UO1Pi2UQ |

The Dec 3 Instagram reels were also posted to YouTube on Dec 4 (see below).

## 2026-12-03

| Story | Instagram | YouTube (posted Dec 4) |
|---|---|---|
| US government tells the world to switch encryption (PQC) | https://www.instagram.com/reel/DgfXNw1AFZX/ | https://youtu.be/xIUNEt4CfWg |
| WordPress sites hijacked through WP Rocket | https://www.instagram.com/reel/DgehHvlxwbo/ | https://youtu.be/30wZqlKCqMU |
| Foxconn confirms breach, hackers demand $15M in Bitcoin | https://www.instagram.com/reel/Dgeg4MhyLOO/ | https://youtu.be/nv2_QRJY4cs |
| 3 ISP servers backdoored in 13 minutes with AI in the loop | https://www.instagram.com/reel/Dgeg29iOLqV/ | https://youtu.be/DvYe0Swvfgk |

- 2026-12-09: AD decided NOT to use his own face or voice for now. Narration stays ElevenLabs Liam (voice_id TX3LPaxmHKxFdv7VOQHJ), energetic delivery. Visual style still open (AD says the engine look reads as AI-made). Paid ElevenLabs plan still needed before publishing.

- 2026-12-09: AD chose free Kokoro voice am_liam (Apache 2.0) for narration, since he will not pay for ElevenLabs. Use KOKORO_VOICE=am_liam. Visual direction: stock footage plus captions (stills first, not saved as style until AD confirms). Pexels/Pixabay return 403 from the shell, need another route for clips.
