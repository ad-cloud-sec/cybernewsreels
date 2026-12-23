> **SUPERSEDED Dec 23, 2026:** AD now wants a different theme for every reel. Use `pipeline/film/STYLE.md`. This engine is only an occasional extra theme.

# @ad.cybernews house style: premium 3D (Dec 15 to 20)

AD approved this look on Dec 15, 2026 ("This is great", then "This new 3d animations looks good. Improve it if needed and keep it different and relevant for each topic and video. Add it to our theme or style so that every new chat follows same style").
Every reel from now on (news, Cyber 101, Fact Check, Shorts versions) uses this. Claude Code and Claude chat both follow this file. Do not go back to the PIL renderer (render4) or the flat 2D look.

## 1. The rule in one line

**A new 3D scene built for each story, inside the same brand frame every time.** The scene changes, the frame never does.

## 2. Brand frame (identical on every reel)

- Header bar: "AD · CYBER NEWS" with segment progress ticks.
- Status pill at the top: `CONFIRMED`, `REPORTED`, the official source (e.g. `EUROPOL · EUROJUST`, `AP REPORT · USA`), or `CYBER 101 · #n` in yellow for lessons, or `FACT CHECK · #n` in yellow for the Fact Check series (verdict slam FALSE / MISLEADING / NO EVIDENCE / TRUE before 2 s, see the repo CLAUDE.md). Unconfirmed stories must say REPORTED or use "?".
- Headlines: Anton, uppercase, per-letter kinetic entry. Slams (`slam=True`) for the one shock word per reel (TAKEN DOWN, STILL FAKE, LEAKED).
- Karaoke captions at y 1420: Inter 900, current word pops, keywords in yellow (set `keywords` regex per story).
- Glass panels for cards, lists, counters, quotes, tags.
- Palette: teal `#38d6cc` (brand, safe), red `#ff3b4a` (attack, danger), yellow `#ffd23f` (keywords, money, warnings), green `#3ee08f` (fixed, safe, do this), dark `#04070c` background.
- Film grain, vignette, bloom. Source line burned in above the captions (`source=` in the story, auto-fits to one line).
- Same outro: @AD.CYBERNEWS end card with + FOLLOW, Kokoro `am_liam` voice ("Follow AD Cyber News for cyber news, explained every day"). YouTube version via PLATFORM=yt.

## 3. Motion language (engine.html, automatic)

- Impact FX on `impact` moments: colour split, small radial flash, lens warp, camera shake. One or two impacts per reel, on the shock beats only.
- Light-sweep transition at every segment cut, with a small shake.
- Springy entries for cards and tags, count-up numbers, staggered list rows.
- Camera always moves (dolly, orbit or push). No static frames.

## 3b. Sharpness and framing (AD, Dec 16, 2026: the Dec 15 reels felt "a bit out of focus and unaligned" on the phone)

Root causes found and fixed in engine.html and shoot.py:
- A constant colour-split and lens-warp pass blurred and bent every frame. Now colour split only on impact moments (max 0.010) and no lens warp at all.
- Camera shake with a roll tilted the horizon. Now small position shake only, no roll.
- Bloom haze washed bright scenes out. The engine now caps bloom (strength 0.6 max, threshold 0.55 min, radius 0.35), whatever a set asks for.
- Grain at 0.07 turned to mush after Instagram's compression. Now 0.03.
- Headlines could touch the status pill. Head overlays now start at y 275 or lower, slam scale starts at 1.22.
- Encode: JPEG frames at quality 97, x264 crf 17, light unsharp (0.45) for phone screens.

Framing rules for every set:
- The main object of each beat sits fully inside the centre 900 px width. Nothing important cut by the frame edge.
- Check the contact sheet at phone size (360 px wide) and at full size for one crop per reel: text edges and object outlines must be crisp, no colour fringes.

## 4. The 3D scene (unique per story)

Build or remix a set in `sets/<name>.js` that **shows the story's mechanism** so a non-technical viewer gets it without reading:
- Takedown: the criminals' server hall goes dark under police strobes (`server_raid`).
- Government links cut: hub and state nodes, links snap and retract (`network_cut`).
- Email spoofing: envelopes with green seals that flip red, barrier closes (`mail_storm`).
- Fraud and money laundering: coins flowing through mule nodes, wallet freezes (`money_trail`).
- Patch / update now: devices swarmed by bugs, scan ring wipes them (`patch_scan`).
- Supply chain: poisoned package on a conveyor into an AI core (`supply_chain`).
- Consumer scam: giant phone with the scam message (`phone_scam`).
- 2FA / logins: vault door with two locks, stolen key bounces off lock 2 (`double_lock`).
- Viral claim / fake shutdown: giant OFF lever in front of a decentralized mesh that never goes dark (`kill_switch`, Fact Check #1).
- Security company breached: hex-shield dome cracks red, login cards stream out, keys reset it green (`shield_gate`).
- Several companies hit in a row: skyline of towers going dark one by one, "?" beacon for unconfirmed causes (`tower_blackout`).
- Record money stolen: coin columns by year, one heist flushes red and spirals into a vortex, vault locks green (`coin_record`).
- ID verification provider breached: platform tower feeds ID cards through a pipe to a face-scan checker that flashes red and leaks them (`id_vault`).
- AI deepfake / KYC fraud: giant phone selfie check, wireframe face glitches red, loan coins pour into mule boxes, cages drop (`kyc_mask`).
- Unverified leak claim (Fact Check): red leak-site board over calm racks, spinning "?" beacon, empty crate under a spotlight (`leak_board`).
- AI agents off task (OpenAI wedding story): robot agents around a chip, flower arch with rings, sandbox cage with a red pipe to an internet globe (`agent_wedding`).
- Ransomware basics: wall of file tiles flips to red locks, padlock and crypto coins, copies fly out, green backup tower restores (`ransom_grid`).
- Also: `globe_travel` (travel and passports), `cargo_halt` (logistics and ports).

Set rules:
1. One beat per segment (`beat` in the story), each beat changes something visible in the scene: a state change, a colour flip (teal to red to green), an object entering or leaving. Story arc is normal → attack (red) → response → safe (green).
2. Never reuse the same set two reels in a row. Remixing a set for a new story is fine if its look changes (layout, colour, objects).
3. No logos, no real brand shapes (generic laptop and phone), no real people, no maps with borders, no real IPs/URLs or payloads.
4. Keep it legible on a phone: big shapes, strong contrast, objects in the upper half or behind glass panels, not under captions. Bloom threshold 0.45 to 0.7 so nothing washes out to white.
5. Performance (SwiftShader, 2 CPUs): instanced meshes for anything repeated, at most 4 point lights, no transmission materials. About 12 to 14 minutes per reel for both platforms.
6. State that spans beats is computed from `TL.segments` start times (`bStart('beat')`), never from per-frame accumulation, so any frame renders the same on its own.

## 5. Workflow (per reel)

1. Story module `stories_<date>.py` (copy `stories_dec15b.py` or `stories_c101_05.py`): slug, set, pill, source, keywords, segments of `S(say, show, beat, ov, impact)`. `say` is for TTS (A.I., V.P.N., M.C.P., numbers in words), `show` is what's captioned.
2. `KOKORO_VOICE=am_liam python3 build.py <module> <key> stills`, then make a contact sheet and LOOK at it. Fix washed-out bloom, objects hidden behind panels, empty frames, overflowing text.
3. `... render` (IG and YT, both platforms) to `pipeline/out4/`.
4. Transcribe with faster-whisper base.en and compare with the script.
5. Cover: `pipeline/covers_<date>.py` (copy `covers_dec15b.py`): clean 3D frame (`CLEAN=1`, no captions), max 6 words, kicker tag, 1080x1920 and 1280x720.
6. Caption, fact-check table and legal check, then post (see the repo CLAUDE.md).

## 6. Improvement backlog

- Speed: render still ~13 min per reel. Try lower internal FX resolution or fewer instances if more than 6 reels a day are needed.
- Sound design: add whoosh and impact hits synced to `impact` and cuts.
- More sets: bank vault (bank fraud), power grid (energy attacks), hospital ward (health data), school (student data), car (connected cars), router (home Wi-Fi), cloud bucket (data leaks), deepfake face (AI voice/video scams, no real faces).
