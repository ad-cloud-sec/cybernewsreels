# Cyber news reels: shared brain for Claude Code and Claude chat

AD (Amardip Deshpande, cloud security, Pune, IST) runs two channels with daily cyber news videos made by Claude:

- Instagram **@ad.cybernews** ("AD | Cyber News"), reels
- YouTube **@ad.cybersec**, Shorts plus long-form explainers

AD may ask from Claude Code (laptop) or Claude chat (phone). Both work from THIS repo. The repo is the single source of truth.

## Sync rules (do these every time)

1. `git pull --rebase` before doing anything.
2. Read `LOG.md`: what's already posted (don't repeat a story) and the **Open items** section.
3. After each milestone (reels rendered, posted, a decision made), update `LOG.md` and push straight away, even mid-task. The other surface could pick up at any moment.
4. Commit as `ad-cloud-sec <263130755+ad-cloud-sec@users.noreply.github.com>`.
5. Never commit secrets, tokens, AD's face recordings or the `tts/` models.

## Hard rules

- **Never clone AD's voice** (ElevenLabs instant clone or any other tool), for any video. AD decided this on Dec 8, 2026. AI narration uses stock voices only. AD's real voice is used only when he records it himself.
- **Never post without AD's explicit approval** in the current conversation ("post them", "post", "yes post"). Rendering and pushing to Pages is fine without asking.
- **No em dashes** anywhere: scripts, captions, comments, commit messages. Use periods, commas, colons or hyphens.
- **Accuracy:**
  - Every claim needs a source.
  - Attacker claims are labelled as claims. Arrested people are "alleged".
  - Never say a company was breached unless it confirmed.
  - Say what isn't confirmed.
  - Before rejecting a brand-new CVE, check the primary sources (MSRC or the vendor advisory, NVD, CISA KEV), not just web search, which can lag a day or two.
  - Reject stories that don't verify. Trending claims are often wrong, e.g. a "max severity" bug that's really 8.8, or a CVE number that doesn't exist.
- **Never include:** exploit instructions, company logos, copied article text, or real people's photos.
- **AI disclosure, every time:**
  - The caption line `🎙️ AI voiceover. Researched from the sources below.`
  - YouTube `containsSyntheticMedia: true`.
- **YouTube:** descriptions can't contain `<` or `>`. Replace them with `→`.

## Legal check, every topic (AD, Dec 11, 2026: "Always make sure that we are legally safe for posting the topic for each reel or post or video")

Before sending AD anything for approval (reels, Shorts, long videos, Cyber 101 posts, Fact Checks), run this check per item and write the result as a **Legal check** line under that item's fact-check in the captions file. Tell AD in one line per item when sending for approval. If any point fails, fix it or drop the topic. Claude is not a lawyer: flag anything uncertain to AD instead of guessing.

1. **Defamation:** every claim about a named company or person is either confirmed by them, an official body, or court record, or is clearly labelled ("reportedly", "claims", "alleged"). No "X was hacked" unless X confirmed it. Headlines and covers count too: use "?" or "REPORTED" when unconfirmed.
2. **Ongoing cases:** for lawsuits or arrests, say "alleged" and "allegations, not a court finding". Don't name private individuals who aren't public figures.
3. **Copyright:** script and captions in our own words, no copied article text, sources credited. Stock assets only under a verified Free licence (see Stock media), logged in licenses.md. Music and SFX from our own code or Free-licence sources. No screenshots of news sites or paywalled content.
4. **Trademarks:** brand names only to report news about them (nominative use). No logos, no brand colours or styling that suggests we're affiliated, no stock footage that looks like a named company's store or office.
5. **Security content:** no exploit steps, payloads, working malicious links or attacker IPs/IOCs reproduced in the video. Point to the vendor advisory instead.
6. **Privacy:** no leaked personal data shown, no real people's photos or faces of private individuals, no doxxing of attackers or victims.
7. **Platform rules:** AI disclosure line in the caption, Instagram AI label, YouTube `containsSyntheticMedia: true`. Not financial or legal advice (crypto/scam stories give safety steps, not investment calls).
8. **Politics and national security:** neutral, facts and official statements only, no opinions on parties or officials, no speculation on attribution.

## Story scope: corporate, government, global (AD, Dec 22, 2026)

AD: "Going forward we will not cover any local issues like something from Pune crime. It should be corporate or government etc. The Pune news or that WhatsApp news make our channel local."

- **Cover:** companies, governments, agencies, major platforms, and threats that matter to viewers in any country.
- **Skip:** city or state police cases, local arrests, local fraud busts, and India-only WhatsApp forwards or scheme hoaxes. This applies to news, Fact Checks and the examples used in Cyber 101.
- This overrides the India-specific items in the sweep below and the older "India focus" suggestion. Still scan them, but only pick one that passes the scope above.

## Don't miss big stories (AD, Dec 12, 2026)

AD found a viral story we never covered (Eaton Zveare's immigration-system hacks, Black Hat Europe, Firstpost reel at 555k views). It broke after our last batch and nobody looked again. So, before every batch AND at the start of every session that touches the reels:

1. **Catch-up sweep** of the last 24 to 48 hours, beyond the usual threat feeds: mainstream news with cyber angles (Firstpost, BBC, Reuters, The Hindu, NDTV, Times of India, Moneycontrol tech), conference talks (Black Hat, DEF CON, RSA and similar, in the week they run), and India-specific stories (CERT-In, I4C, DoT, MeitY, RBI).
2. **Trending check:** which cyber stories are getting big views on Instagram and YouTube news accounts right now. A story with famous names, a country, or a consumer angle (passports, banking, phones) is a priority even if it isn't the most technical.
3. **Write the result in LOG.md** under the batch: stories picked, and stories seen but skipped with a one-line reason. A big story that is neither posted nor listed as skipped means the sweep wasn't done.
4. If a big story breaks after the day's batch, flag it to AD straight away with a one-line pitch instead of waiting for the next day.

## Fact Check series (AD, Dec 16, 2026: "This subject picked up well. We need to involve such fact check stories as well, probably another series like Cyber 101")

Reel 49 (the "internet shuts down in 42 hours" debunk) is **Fact Check #1**: about 10x the views of a typical reel in its first 2 hours (153 views vs ~15), with a low skip rate. Weak spots to fix in the next ones: average watch only ~10 s of 43 s, 0 shares, 0 follows.

**What qualifies:** a viral claim about tech, cyber, AI, scams, phones, banking or the internet that people are actually sharing right now (trending on X, Instagram, WhatsApp forwards, YouTube). Fake outage or "shutdown" warnings, fake hacker or leak claims, scary forwards ("don't answer this number"), AI deepfake claims, fake government or bank notices. Not politics, elections, religion or health claims (out of scope, see Legal check 8).

**Finding them:** add a "viral claims" pass to every catch-up sweep: what tech or cyber claim is trending, and has a fact-checker (BOOM, Alt News, PIB Fact Check, AFP, Reuters Fact Check, Snopes, Full Fact) or the named company already answered it? List picked and skipped claims in LOG.md like any other story.

**Verdicts (pick exactly one, it goes on the stamp):** FALSE, MISLEADING, NO EVIDENCE, TRUE, PARTLY TRUE. FALSE only when primary sources contradict the claim (the company, a regulator, CERT, measurable fact such as a passed deadline). If it simply can't be shown either way, use NO EVIDENCE. TRUE debunks count too ("yes, this one is real, here's what to do").

**Sourcing:** the claim itself (link the post, never screenshot it into the video), plus 2+ independent sources for the verdict, at least one primary. Describe the poster only with facts reported by outlets (e.g. "anonymous account", "promotes a token"). Never guess motives, never call a person a scammer unless an official body did, never name or hunt down a private individual behind an account.

**Reel format (film engine, theme rotates like every other reel):**
- Pill: `FACT CHECK · #n` in yellow (counter in LOG.md, next is #2).
- 0 to 1.5 s: the claim in quotes, then the verdict slams in. The verdict must be on screen before 2 s.
- Then: who posted it and how far it spread, why people believed it, the real facts, one "how to check" action.
- 25 to 35 s (shorter than news, to lift average watch time). One fact per segment, no lists longer than 3.
- End with a share prompt in the action line, e.g. "Send this to the friend who forwarded it".
- Pinned comment invites the next claim: "Seen a viral tech claim you want checked? Drop it below 👇"
- New shots per claim, as with news reels.

**Cover (locked from reel 49, AD picked it Dec 16):** `pipeline/covers_dec16b.py` option A. A recreated post card (no platform logos, no real avatars, "?" avatar) carrying the exact claim, a big rotated verdict stamp in the verdict's colour (FALSE / NO EVIDENCE red, MISLEADING / PARTLY TRUE yellow, TRUE green) that does not cover the claim text, "THIS WENT VIRAL" above and "HERE'S THE TRUTH" below, AD | CYBER NEWS at the bottom. YouTube 16:9 version from the same script.

**Caption:** starts with the claim in quotes and the verdict, then "What actually happened" bullets, a "Before you share" checklist, sources, AI line. Hashtags include #factcheck.

**Cadence:** whenever a qualifying viral claim exists, up to one a day, in addition to the news batch. Never invent or stretch a claim to fill the slot.

## Visual style: a different theme for every reel (AD, Dec 23, 2026)

AD, about reel 64: "I need such a nice for each and every reel it should come with a different theme so that insta users will find it cool". This replaces the Dec 15 "premium 3D for every reel" rule.

**Read `pipeline/film/STYLE.md` before making any reel.** Summary:

- **Quality bar: reel 64** (OpenAI agents wedding, reels/2026-12-22/). Story told in scenes with characters and a visual metaphor, a new shot every 2 to 4 seconds, very little text on screen. Never ship below it.
- **Engine: `pipeline/film/`** for every reel (news, Cyber 101, Fact Check, Shorts). Premium 3D (`pipeline/premium/`) is kept as an occasional extra theme, not the default.
- **A different theme every reel.** Set `theme="..."` in the story: film, comic, noir, riso, neon, pixel, woodblock, storybook, cinema. (blueprint was dropped Dec 23: AD called reel 68 in it "too plane and boring".) Never the same theme as any of the last 4 reels (check the theme line in LOG.md). Pick the one that suits the story.
- **NO robed or Egyptian-looking figures, in any reel (AD, Dec 23, 2026: "I don't want the pharaoh theme everywhere as I said I want different relevant theme for each type of video we create").** That means no cloaked hero, no robed crowds, no carved glyph walls, no stone guardians, no golden-field outro. They came from one reference reel and only suited that one.
- **The theme must be relevant to the story, and so must the world:** characters, clothes, place and ending come from the story itself (a courier for a postal story, a teen with a phone for an iPhone story, office staff for a government story). Use `human`, `person`, `thief` and `outfit` from `kit2.js`.
- **Full colour and full worlds.** No flat single-colour outline looks. Every shot needs a character, a lit setting with foreground and background, and something moving. Props on an empty floor are not a scene.
- **New scenes every reel too, including a new outro scene.** A theme on recycled shots is not a new reel.
- **Constant on every reel, so people still recognise the channel:** "AD · CYBER NEWS" top left, status pill top right, captions in the same place, the source line, the am_liam voice, the spoken outro and the @ad.cybernews end card.
- Fact Check verdict stamps and all accuracy and legal rules are unchanged: no logos, no real people, "REPORTED" or "?" when unconfirmed.
- Keep adding themes. Show AD a sample of any new one before its first use. If he rejects a theme, delete it from the list.

## Daily workflow

1. **Pick stories** (after the catch-up sweep above):
   - 3 stories from the last 24 to 48 hours, verified across 2+ sources.
   - Mix them, e.g. one for businesses or admins, one consumer or privacy story, one crime or law-enforcement story.
   - Check LOG.md for repeats.
2. **Script, theme and shots** (see `pipeline/film/STYLE.md`):
   - Story module `pipeline/film/stories_<date>.py` (copy `stories_dec22b.py`): slug, set, theme, pill, source, keywords, segments with `say`, `show`, `beat`, overlays and `impact`.
   - Open with a "you" hook in the first 2 seconds and end with one clear action before the outro. Aim for 30 to 40 seconds.
   - Write new shots in `pipeline/film/shots/<set>.js` for THIS story. Theme must differ from the last 4 reels.
3. **Contact sheet:** `KOKORO_VOICE=am_liam python3 build.py <module> <key> stills` (in `pipeline/film/`), tile /tmp/fs_* into one image and look at it. Check faces and props are clear of the captions (y 1350) and headline (y 240 to 620).
4. **Render both platforms:** `KOKORO_VOICE=am_liam python3 build.py <module> <key> render` writes `pipeline/out4/<slug>.mp4` and `<slug>_yt.mp4`, about 10 minutes per reel. Covers: `python3 covers.py <slug> <date> <t> "KICKER" "LINE:w" "LINE:y"` follows the theme.
5. **Verify:**
   - Transcribe with faster-whisper (base.en). Pass a numpy array from a 16 kHz wav, because a file path crashes the installed PyAV.
   - Compare against the script.
6. **Publish to Pages:**
   - Copy the mp4s to `reels/<YYYY-MM-DD>/` and push. The URL is `https://ad-cloud-sec.github.io/cybernewsreels/reels/<date>/<slug>.mp4`, live in about 1 to 2 minutes.
7. **Captions:**
   - Write `captions/<YYYY-MM-DD>.md`: the Instagram caption, a pinned-comment question and a fact-check table per reel.
   - Use the format of `captions/2026-12-08.md`.
   - Instagram: "Follow @ad.cybernews for cyber news, explained every day 🔐".
   - YouTube: "Subscribe for cyber news, explained every day 🔐 Instagram: @ad.cybernews".
8. **Send AD** the links, captions, fact-check and the legal check (see Legal check above), and wait for approval.
9. **Post** (below), then log the permalinks in LOG.md and push.
10. **Remind AD to pin the comments.** The APIs can't pin.

## Long videos (YouTube, AD's real voice)

**Update Dec 9, 2026 (see LOG.md):** AD paused using his own face or voice. All narration, long and short, uses the free Kokoro voice `am_liam` (`KOKORO_VOICE=am_liam`). ElevenLabs is not used, since AD won't pay for it and the free tier has no commercial license. The real-voice steps below apply only if AD turns his voice back on.

Original plan (Dec 8): long videos use **AD's own recorded voice**. Shorts keep the stock Kokoro voice.

1. **Script:** 8 to 12 minutes, evergreen and searchable. Show it to AD first and get his OK.
2. **Recording chunks:** split the approved script into numbered chunks of 30 to 60 seconds and save them to `longform/<slug>/script.md`.
3. **AD records:** one phone voice memo per chunk, named `01.m4a`, `02.m4a` and so on. He can redo any chunk.
4. **Clean the audio:** denoise, loudness to -14 LUFS, and trim long pauses and retakes. Keep his energy, don't flatten it.
5. **Timing:** get word timings with faster-whisper, then drive the `render_yt.py` segments from his audio instead of TTS.
6. **Disclosure:**
   - Since the voice is real, there's no AI-voice label and `containsSyntheticMedia` stays false.
   - The description still says: "Narrated by AD. Script research and animations made with AI assistance. Sources below."
7. **Storage:** raw recordings stay on AD's laptop or this session. Don't commit them. Commit only the final mp4 to `reels/<date>/`.

## Stock media (Mixkit), decided Dec 9, 2026

Use Mixkit (mixkit.co) stock video, music and sound effects **wherever they fit**: B-roll between animations in long videos, music beds and SFX, and an occasional hook shot in Shorts. The animated style stays the brand, so stock supports it and never replaces it.

- **License:** only assets under a Mixkit **Free** License. Never use Restricted License clips, because they ban commercial and monetized use. Check every clip programmatically: fetch its page (`/free-stock-video/<slug>-<id>/`) and require `data-license="videoFree"`. The JSON-LD `license` URL is NOT reliable (it says videoFree even on Restricted clips). On Dec 9, 9 of 18 clips in `stock/clips.json` turned out Restricted.
- **No AI-generated clips** from Mixkit (or anywhere), so the real-voice videos don't need AI-footage labels.
- **No recognizable brands or logos** in clips, and no clips that suggest a real company was hacked.
- **Log every asset** in `licenses.md` at the repo root, with date, video slug, asset title, Mixkit page URL, license type and where it's used.
- **Downloads:** both surfaces can reach mixkit.co (chat's cloud workspace too, tested Dec 9). Keep raw clip files out of git. Commit only the final videos.
- **B-roll in the animated renderer:** add `"broll": "<id>.mp4"` (and optional `"broll_start"`) to a segment. `render4.BRoll` streams it full-bleed, darkened, with an "ILLUSTRATIVE FOOTAGE" label. Example: `pipeline/render_dec09_broll.py` (clips in `pipeline/stock/<id>.mp4`).
- **Photos:** Mixkit has few stills. Use Pexels or Unsplash under the same rules, logged the same way.

## Voice and pronunciation (Kokoro, am_michael)

- Write "A.I." and "API" in `say`. Plain "AI" comes out as "I.I." or "uh".
- Use "Sisa" for CISA, "O Auth" for OAuth, "U K" for UK, and "P two fifty-six" for P-256.
- Outros use phoneme strings from `platform_cfg.py` (a `PH:` prefix).
- `show` text is UPPERCASE and is what appears as captions.

## Covers and thumbnails (AD, Dec 10, 2026: "the cover pics are not at all good, fix it next time")

- Never rely on `thumb_offset` for the cover. It grabs a random mid-animation or mid-glitch frame.
- Make a dedicated cover image per reel at 1080x1920, kept in `reels/<date>/covers/<slug>.jpg`: big hook text (max 6 words, UPPERCASE, high contrast), one clear visual, safe area for the Instagram grid crop (centre 1080x1350 must carry the text), no glitch or half-drawn frames, no logos.
- Instagram: pass `cover_url` (the Pages URL of the jpg) in POST `/media` instead of `thumb_offset`.
- YouTube: make a 1280x720 version and set it with `YOUTUBE_UPDATE_THUMBNAIL` after each upload.
- Look at every cover (contact sheet) and show AD before posting. Posts already live cannot have the Instagram cover changed through the API.

## Posting (Composio MCP)

Both surfaces need the Composio connector, with Instagram and YouTube connected.

**Instagram:** IG user id `29662802483354635`, Composio account `instagram_belion-suist`, graph.instagram.com v21.0, via Composio proxy.
1. POST `/{ig-user}/media` with `media_type=REELS`, `video_url`, `cover_url`, `caption`, `share_to_feed=true` and `is_ai_generated=true` (graph v26.0, sets Instagram's AI label, worked Dec 23, so AD no longer needs to do it by hand). This returns a container id. Use raw.githubusercontent.com URLs pinned to the commit SHA (`https://raw.githubusercontent.com/ad-cloud-sec/cybernewsreels/<sha>/reels/<date>/<slug>.mp4`), since Pages lags or is over its size limit.
2. Poll GET `/{container}?fields=status_code` until it shows `FINISHED`. This takes under a minute.
3. POST `/{ig-user}/media_publish` with `creation_id`.
4. POST `/{media}/comments` with the pinned-comment question.
5. GET `/{media}?fields=permalink`.

**YouTube:** channel `UC8t7kMXKKzNnje-JgbKcEdQ`, Composio account `youtube_kyle-dimera`.
1. In the Composio workbench: download the `_yt.mp4` from Pages, then `upload_local_file` to get an s3key.
2. Run `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with categoryId `28`, privacy `public`, the title ending in `#Shorts`, tags, and the description.
3. PUT `youtube/v3/videos?part=status` with `selfDeclaredMadeForKids: false`, `containsSyntheticMedia: true`, `privacyStatus: public`, `embeddable: true`, `publicStatsViewable: true` and `license: youtube`. Send all of them: a status field left out of this PUT can be reset.
4. POST `commentThreads?part=snippet` with the question comment.
5. Custom thumbnails work via `YOUTUBE_UPDATE_THUMBNAIL`, since the channel is verified.

**YouTube API quota:** about 10,000 units a day, resetting at midnight Pacific (1:30 PM IST). One upload costs about 1,600, so 3 Shorts plus status and comment calls use most of a day. Do comment reads and replies before uploads, and leave room for a long video on its day.

**Comments:** in each daily run, read new comments on all videos (Instagram and YouTube) and draft replies for AD. Never post a reply without his approval.

## Pipeline map (`pipeline/`)

- `film/`: CURRENT engine with 8 themes. `film.html`, `themes.js`, `build.py`, `covers.py`, `sample_themes.py`, `kit.js`, `shots/*.js`, `STYLE.md`. Setup: `setup.sh 3d`, then link `r3d/node_modules` to `film/node_modules`.
- `premium/`: the Dec 15 to 20 engine (premium 3D), now an occasional extra theme. `engine.html`, `build.py`, `shoot.py`, `sets/*.js`, `stories_*.py`, style guide `STYLE.md`. Everything below is older, kept for reference.
- `setup.sh`: installs dependencies and downloads the Kokoro models into `tts/`. `setup.sh 3d` also sets up three.js and Chromium.
- `platform_cfg.py`: `PLATFORM=ig|yt` sets the handle, CTA, outro voice/text and filename suffix.
- `render.py`: TTS, music bed, whoosh and easing.
- `render3.py`: theme and fonts.
- `render4.py`: the kinetic renderer, `build(story)`, and the scene registry `SCENES`.
- `render_pqc.py`, `render_today.py`, `render_dec8.py`: scene libraries plus each day's stories. Reuse their primitives (browser, server, padlock, shield, chip, tag, stamp, card_list, iphone, tv, coin, person and so on).
- `render_yt.py`: the 16:9 long-form explainer (chapters, subtitles, cache), with modes `sheet` / `part i n` / `join n`.
- `render5.py`: face-cam intro and outro edits from AD's recordings. These live in `face/` and are not committed.
- `r3d/`: the 3D clay style (three.js in headless Chrome, about 0.6 s per frame). Use `reel3d.py plan|stills|chunk i n|join n`, then `run.sh`.
- Older styles: `render2.py` ("Paper Terminal") and `stories.py`.

## Open strategy items

- Daily scheduled run (AD to pick the time). Each day it researches, renders and pushes, then waits for approval.
- Quality upgrades proposed:
  - One 3D flagship reel a day.
  - Kling hook shots (needs credits).
  - AD's own face and voice intros.
  - ElevenLabs: on hold. The free plan has no commercial license, and cloning AD's voice is banned.
  - Analytics-driven topic choice.
