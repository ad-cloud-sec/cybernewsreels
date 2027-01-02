# Reels log

Newest first. Update after every render, approval and post, and push straight away. Both Claude Code and Claude chat read this file.

## Performance analysis, Dec 25 2026 19:00 UTC (findings, not rules until AD agrees)

- YouTube: 12 of the 16 Shorts since Dec 19 stopped at 877 to 1,100 views. Analytics (data to Dec 22): only 20% of views are engaged views (1,314 of 6,573), 88% come from the Shorts feed, and most viewers with a known country are in the US. A 900-view Short is about 160 people who stayed.
- Retention on the 5 big Shorts checked: roughly half the audience is gone a third of the way in (about 10 s).
- Instagram, 77 reels since Dec 8: skip rate tracks views (rank correlation -0.6). Under 45% skip: median 131 views, none under 60. 60% or more: median 43, 24 of 41 under 60.
- Film engine reels (Dec 22 on): median skip 46% (was 69% on Dec 8 to 14), watch 8.4 s (was 5.4 s), 0 of 16 under 60 views.
- Best reel: 71 (Microsoft read hackers' AI chats, noir): 1,208 views, 9 saves, 14.3 s watch, 37% skip. Also the top recent Short (1.1K).
- Weakest link is follows: Dec 12 to 25 Instagram reached 5,432 accounts, 7 profile visits, still 24 followers. YouTube 6 subscribers.
- US daytime posting: no clear effect in the data. Post time is mixed up with style and topic.
- YouTube Analytics API (youtubeanalytics.googleapis.com/v2/reports, ids=channel==MINE) works through the Composio proxy even when the Data API quota is used up.

## Open items

- [ ] **YOUTUBE CATCH-UP (AD, Dec 25: "Make sure we have everything on both sites").** Audit Dec 25 03:40 UTC: Instagram 89 posts, YouTube 60 (58 Shorts, 2 long). 28 Instagram videos were not on YouTube. The chat that did this audit (reels 74 and 75) runs the uploads daily after 08:00 UTC. Don't upload these from another chat. Quota allows about 5 uploads a day, and new reels use the same quota.
  - Dec 25 DONE: 70, 71, 72, 74, 75
  - Dec 26 DONE ~08:32 UTC (AI label, thumbnail, question comment on each, facts rechecked). AD: pin the comments.
    - 68 https://youtube.com/shorts/X0gPNOrOC9Y
    - 73 https://youtube.com/shorts/v8fhHoHzoqc
    - 45 https://youtube.com/shorts/LR-GZgbP3yg
    - Cyber 101 #5 https://youtube.com/shorts/oSThHHIY5dI
    - 43 https://youtube.com/shorts/flwFcKZvUHg (description notes the gang's leak site was reported still online)
  - Dec 27 DONE ~08:35 UTC (AI label, thumbnail, question comment on each, facts rechecked, dated notes added to the descriptions). AD: pin the comments.
    - 48 https://youtube.com/shorts/TAtTqvog_Uo (note: 0.18.2 on GitHub and Docker also carried the malware)
    - 40 https://youtube.com/shorts/yS366AYGeHg
    - 38 https://youtube.com/shorts/yGSXSecBu38 (note: Mailbird now says 4.39.2 or later, the Instagram caption still says 4.39.1)
    - 37 https://youtube.com/shorts/0k3nuEY5mek
    - 36 https://youtube.com/shorts/d6qztFtft_A
  - Dec 28 DONE: new reels 76, 77, 78 (another chat, ~08:10 UTC) plus 39 and 42 (~08:35 UTC). That is the 5 a day limit. 39 and 42 have the AI label, thumbnail and question comment, facts rechecked. AD: pin the comments.
    - 39 https://youtube.com/shorts/R3RosJ699kw (note: Russia rejects the accusation)
    - 42 https://youtube.com/shorts/8SSTwZthkdo (note: 12,000 is the ministry's Dec 14 estimate)
  - Dec 29 DONE ~08:35 UTC (AI label, thumbnail, question comment on each, facts rechecked, dated notes in the descriptions). AD: pin the comments.
    - 44 https://youtube.com/shorts/bnRu8TzHCVc (note: SSA was still working to restore links per Dec 25 reports)
    - 41 https://youtube.com/shorts/VqaQAnBoB1o (title says Dec 13, note: services partly back, cargo bookings unconfirmed)
    - 47 https://youtube.com/shorts/x4tpdtKhHYY (note: iOS 27.3.1 is newer)
    - 12 https://youtube.com/shorts/tPifrBT1gXc (note: a second IIS fix, CVE-2026-105519, came Dec 10. The Instagram caption doesn't mention it)
    - 11 https://youtube.com/shorts/JSjUmZfF8Lg (title says Dec 9, note: HCP Terraform restored Dec 15)
  - Dec 30 DONE ~08:35 UTC (AI label, thumbnail, question comment on each, facts rechecked). All 5 slots used. AD: pin the comments.
    - 79 https://youtube.com/shorts/4O5tpUzkow0 (note: Vodafone itself confirmed fewer than 25,000)
    - 80 https://youtube.com/shorts/FJpxKTk1w8E
    - Cyber 101 #9 https://youtube.com/shorts/XRNbuk7ZFcE
    - Cyber 101 #10 https://youtube.com/shorts/TlLk217VOT0
    - 13 https://youtube.com/shorts/d_Xeh6Fqkuk (note at the top: the Haryana fraud is a separate case, reports don't say it used AI. The Instagram caption doesn't say this)
  - Dec 31 DONE ~08:35 UTC (AI label, thumbnail, question comment on each, facts rechecked). All 5 slots used. AD: pin the comments.
    - 81 https://youtube.com/shorts/x-R2MJDsMKI
    - 82 https://youtube.com/shorts/77N2Bz3sz0M (corrected version)
    - 84 https://youtube.com/shorts/9FyGioh0e_Y
    - 35 https://youtube.com/shorts/HTnidSzDBj4
    - 46 https://youtube.com/shorts/GscYo7R5W4U (took the slot of 83, which is on hold)
  - Jan 1 DONE ~08:35 UTC (AI label, thumbnail, question comment on each, facts rechecked). AD: pin the comments. The queue is finished except 61.
    - 34 https://youtube.com/shorts/V7s5kuR43N0 (date in title, note: 287 cancellations, outage over, Microsoft's review blames its own security scan and a hidden bug)
    - 63 https://youtube.com/shorts/zprUqAhNOx8
    - **61 HELD, not uploaded.** The video says police see no sign personal savings were touched. Pune's additional commissioner for crime said money also went from some private account holders (Tribune, Indian Express via mymaharashtra), small sums, and another officer said ordinary customers weren't hit. Also out of date: 10 arrested (PTI, Dec 30), not six detained. AD to decide: skip it on YouTube (suggested) or fix the narration. The Instagram reel 61 caption has the same line and needs a correction.
  - Slots today: 34, 63 and 85 used (85 DONE: https://youtube.com/shorts/b_8Jvbu4G7k). Two are left for 83 v3, 87 or 88 if AD approves them for YouTube.
    - 85: use the YouTube title "The first known public hack was in 1903, by a magician #Shorts" (adds "known", to match the video).
  - Any new reel approved for YouTube uses the same 5 slots, so the queue slips by that many.
  - Dec 27 09:30 UTC: AD said "Post them" when asked about the last 7 and the six on hold (13, 34, 35, 46, 61, 63). Taken as yes to all 13. The six go last so he can still stop them. The Dec 22 scope rule still applies to NEW reels. 34 (IndiGo) is out of date: put the date in its title and description.
  - Dec 25 19:00 UTC (another chat): AD asked again ("Post all the remaining videos on YouTube which are ther in Instagram but not in YouTube"). This is his YouTube approval for the queue above, including 68 and 73, which were marked Instagram only. Nothing uploaded: quota is used up until Dec 26 08:00 UTC (even list calls return 403). No new Instagram videos since the audit, so 17 queued + 6 on hold are left. The same chat keeps the uploads (next run Dec 26 08:30 UTC). ON HOLD reels asked again, they stay on hold until he answers.
  - Recheck facts on each before upload, most are 1 to 2 weeks old. 47 (Apple 347 fixes) is superseded by the iOS 27.3.1 reel (66).
  - 11, 12 and 13 have no YouTube thumbnail and were rendered before the Dec 11 header fix (check for the AD · CYBER NEWS header).
  - Not video, so not on YouTube: 2 carousels from Dec 10 (passkeys, supply chain). Only on YouTube: the long post-quantum explainer.

- [x] Dec 23: AD wants every reel at reel 64's quality with a DIFFERENT THEME each time. Rule in CLAUDE.md (Visual style) and pipeline/film/STYLE.md. 8 themes built: film, comic, blueprint, noir, riso, neon, pixel, woodblock. Last themes used: 61, 62, 63, Cyber 101 #8 and 64 all film, so the next 4 reels must each use a different non-film theme.
- [ ] AD: say which of the 8 themes to drop, if any (sampler video sent Dec 23, chat).

- [x] Dec 22: AD decided no more local stories (city crime, India-only forwards). Corporate, government and global only. Rule in CLAUDE.md, "Story scope".

- [x] Dec 16: AD started a **Fact Check** series (rules in CLAUDE.md). Reel 49 = Fact Check #1 (153 views / 136 viewers in ~2 h vs ~15 typical, skip 35.7% lower than usual; weak: ~10 s avg watch of 43 s, 0 shares, 0 follows). Fact Check #2 done (reel 50). Fact Check #3 done (reel 57). Fact Check #4 done (reel 63). Next is **Fact Check #5**: add a viral-claims pass to every sweep.

- [x] Dec 16: AD said the Dec 15 3D reels look "a bit out of focus and unaligned" on the phone. Measured: premium reels have about half the edge sharpness of the older ones. Fixed in the engine (see STYLE.md 3b): no constant colour split or lens warp, no camera roll, capped bloom, grain 0.03, crf 17 + light unsharp, headlines clear of the pill, two cameras reframed. Applies to all new reels.
- [x] Dec 16: AD decided "Fix it from today for all reels": no re-posting of the Dec 15 reels. The sharpness and framing fix (STYLE.md 3b) applies to every reel from Dec 16 on.

- [x] Dec 15: AD approved the premium 3D sample ("This is great") and wants unique graphics for each reel from now on. Locked in CLAUDE.md (Visual style section).
- [x] Premium reel pipeline built Dec 14 (UTC): pipeline/premium/build.py <stories module> <key> [plan|stills|render]. Renders body once (2 parallel Chrome processes), outro per platform, audio per platform. ~5 min per reel. Sets so far: phone_scam, cargo_halt, globe_travel (+ data city in index.html sample).
- [ ] Premium engine to-dos: burn the source line in (engine overlay), make covers from a clean 3D frame (renderAt with captions hidden) instead of a blurred frame.

- [ ] GitHub Pages stopped deploying new files on Dec 11 (~12:00 UTC): tracked files are ~982 MB, at the 1 GB Pages site limit. Old posted videos need moving out of the Pages site (e.g. delete posted mp4s from reels/ or move hosting) before new videos go live on Pages. Ask AD before deleting. Workaround used: raw.githubusercontent.com URLs for Instagram video_url.

- [x] Long video #2 "Is your smart TV spying on you? How to check any brand": AD said Dec 11 to make it with the Kokoro am_liam voice and post it. RENDERED (8:03, pipeline/render_tv.py, transcript checked, facts rechecked Dec 11), on Pages at reels/2026-12-11/smart_tv_tracking_long.mp4, thumbnail covers/smart_tv_long_yt.jpg, title/description/tags/pinned comment in longform/smart-tv-tracking/youtube.md. UPLOAD to YouTube after the quota reset (08:00 UTC Dec 11), with containsSyntheticMedia true (AI voice). Weekday for long videos still not chosen
  - YouTube POSTED Dec 11 08:16 UTC: https://youtu.be/IKBU3gY_tCE (containsSyntheticMedia true, thumbnail set, question comment posted, AD to pin).
  - Instagram version POSTED Dec 11 ~03:35 UTC (AD: "Let's post this ad.cybernews video to Instagram for now"): https://www.instagram.com/reel/DgyxHIMN-kf/ . 9:16 frame around the 16:9 guide, "AD · CYBER NEWS" header, @ad.cybernews end card and outro (TVPLAT=ig in render_tv.py), cover covers/smart_tv_long_ig.jpg, caption captions/2026-12-11-smart-tv-long-ig.md. Question comment posted, AD to pin. YouTube version still scheduled for 08:15 UTC.
- [ ] AD: pin the question comments on the Dec 8 posts (3 Instagram, 3 YouTube)
- [ ] AD: choose a daily time for the scheduled run, then approve the scheduled task card
- [ ] Set up the daily scheduled task once the time is chosen
- [x] Laptop (Windows) Claude Code set up Dec 8: Python 3.12 venv, setup.sh ok, Composio via the claude.ai connector, IG and YT verified with read-only checks
- [x] Laptop: test render done Dec 8 (Hisense reel, Instagram, 40.1 s, not posted)
- [ ] AD: pin the question comments on the Exchange reel (Instagram and YouTube)
- [ ] After Dec 8 Patch Tuesday (about 11:30 PM IST): check for an Exchange patch. If one shipped, update both captions and comment on both posts
- [ ] After the YouTube quota resets (1:30 PM IST Dec 9): read and draft a reply to the new comment on the long PQC video (youtu.be/OB8UO1Pi2UQ). Reply only with AD's approval
- [ ] Retry after the YouTube API quota resets (hit Dec 8, 16:04 UTC): set publicStatsViewable true on aHxk52zpyuY, V-gfO9GaLhQ, X6WDzPHL7qI (full status body as in CLAUDE.md step 3). Only extended stats are hidden, view counts stay visible. CLAUDE.md step 3 is fixed

## 2027-01-02 (chat) reel 90, on request: family secret word vs AI voice clones (captions: captions/2027-01-02-family-word.md, code: pipeline/film/stories_jan02b.py)

AD: "Generate a insta video that can give me 40 million views right now". Evergreen and global, built to be sent to family. Number 90 RESERVED.
- 90_family_secret_word. Theme: cinema. Shots: momcall.js
- Different angle from reel 23 (Ludhiana voice clone case): this one is the fix, no case or victim.
Status: RENDERED (28.2 s IG, 28.7 s YT), transcript checked, cover done, legal check PASS. AD approved Instagram Jan 2 ("Post it").
- [x] Instagram POSTED Jan 2 16:00 UTC (cover, question comment, AI label confirmed on): https://www.instagram.com/reel/DhswPkUPt0b/
- [ ] AD: pin the Instagram question comment.
- [ ] YouTube: not approved yet.
- Theme used: cinema. Clash: reel 89 and Cyber 101 #11 are cinema too, so space the three out with 87 (noir) and 88 (comic).
- Compare shares per view and 3 s skip rate against reel 71.
- No news sweep was done for this one.

## 2027-01-02 (chat) reel 89, Fact Check #7 (captions: captions/2027-01-02.md, code: pipeline/film/stories_jan02.py)

AD: "Post a new fact check video". Nothing was rendered yet, so AD sees the finished video before anything is posted. Number 89 and FACT CHECK #7 RESERVED.
- 89_whatsapp_old_phones_fact_check: "WhatsApp stops working on these phones on January 1". Verdict MISLEADING. Global claim, not the India forwards AD ruled out.
Status: RENDERED (31.7 s IG, 32.2 s YT), verdict on screen at 1.5 s, transcripts checked, covers done, legal check PASS. AD approved Jan 2 ("Post it", both platforms).
- [x] Instagram POSTED Jan 2 16:00 UTC (cover, question comment, AI label on): https://www.instagram.com/reel/DhswV_0gko_/
- [ ] AD: pin the Instagram question comment.
- [ ] YouTube: 89 APPROVED. Daily quota was exhausted Jan 2. Scheduled for Jan 3 08:40 UTC (2:10 PM IST, after the Cyber 101 #11 upload) by the chat that made it, other chats please don't upload it. Uses 1 of the 5 slots.
- Theme used: cinema. Shots: partydoor.js. Next fact check is #8.
- Engine: stamp overlays now take a colour (c="#ffc94a" for MISLEADING and PARTLY TRUE).
- Sweep picked/skipped at the end of the captions file. News spare: d0wnp0ur iPhone attack kit (Dec 31, wide coverage), close to unposted reel 87.
- Theme clash: Cyber 101 #11 is also cinema. Post another reel between them if possible.
- Mix-up Jan 2: the 89 question comment was first posted on the Cyber 101 #11 reel by mistake (comment 18040800296669888). Added to 89 afterwards. Removing the stray one waits for AD's OK.
- Lesson: the Composio workbench shares its Python variables between chats. Put posting code inside a function and use literal post IDs, never globals such as mid or cap.

## 2027-01-02 (chat) Cyber 101 #11: quantum cryptography (caption: captions/2027-01-02-c101-11.md, code: pipeline/film/stories_c101_11.py, new shots pipeline/film/shots/lighthouse.js)

AD: "create a 3d video of quantum cryptography and post on insta YouTube as next cyber 101". Cyber 101 #11 RESERVED.
- c101_11_quantum_cryptography. Theme: cinema (3D, as AD asked). Shots: lighthouse.js
Status: RENDERED (41.4 s IG, 42 s YT), reels/2027-01-02/, transcript checked, covers done, legal check PASS. AD approved Jan 2 ("Post it") for Instagram and YouTube.
- [x] Instagram POSTED Jan 2 16:00 UTC (cover, question comment, AI label confirmed on): https://www.instagram.com/reel/DhswVEANpdh/
- [ ] YouTube: APPROVED, not uploaded. Quota was used up at 15:59 UTC Jan 2 (403 on list calls). This chat uploads it Jan 3 ~08:10 UTC, don't upload it from another chat. Uses 1 of the 5 slots.
- [ ] AD: pin the Instagram question comment.
- Next Cyber 101 is #12.

## 2027-01-01 (chat) reels 87 and 88 + an Instagram Story (captions: captions/2027-01-01.md, code: pipeline/film/stories_jan01.py)

AD: "Let's post 2 reel make it viral. Add a story as well". Numbers 87 and 88 RESERVED by this batch.
- 87_iphone_password_thief: iVerify report on the P7 iPhone stealer, Dec 29. Theme: noir. Shots: p7thief.js
- 88_woolworths_billion_dollar_hack: ASX update Dec 31, follow-up to reel 19. Theme: comic. Shots: supermarket.js
- Story: short iPhone update check, made from reel 87.
Status: RENDERED (87 is 35.3 s, 88 is 38.3 s, Story 9.5 s), transcripts checked, covers done, legal check PASS. WAITING FOR AD'S YES. Nothing posted.
- [ ] Instagram: 87, 88, Story (reels/2027-01-01/, post the Story after 87 because it says "new reel").
- [ ] YouTube: not approved yet.
- Themes used: noir, comic. Noir grain makes 160 MB files at crf 17: re-encode with -crf 20 -maxrate 11M before committing (GitHub limit 100 MB).
- Sweep Dec 31 18:45 UTC, seen but skipped: Crypto.com and ScyllaDB (may have been exposed, thin), Zoho customer data (spare), Hong Kong Adventist Hospital 1.6M records (spare), Slovakia government office (spare), CISA KEV Trellix and vCenter (admins only), Xchanging Italy (regional), Google Gemini follow-ups (covered in 81).

## 2026-12-30 (chat) reel 86, on request: hacked in 1834 (captions: captions/2026-12-30-telegraph.md, code: pipeline/film/stories_dec30c.py, new shots pipeline/film/shots/semaphore.js)

AD saw the script on Dec 28 and said "Post it" on Dec 30. Nothing was rendered yet, so AD sees the video before anything is posted. Number 86 RESERVED (first built as 81, renumbered after the other chat took 81 to 85).
- 86_hacked_in_1834: the 1834 French telegraph hack. Theme: storybook. Shots: semaphore.js
Status: RENDERED (34.4 s IG, 35 s YT), transcript checked, covers done, legal check PASS. AD approved the finished video Dec 30 ("Yes", taken as post now).
- [x] Instagram POSTED Dec 30 10:20 UTC (cover, question comment, AI label confirmed on): https://www.instagram.com/reel/DhkbGTCBKgN/
- [ ] AD: pin the Instagram question comment.
- Caption is written as the prequel to reel 85 (1903 hack).
- Theme used: storybook.
- Same theme as reel 84 (storybook). If 84 isn't posted yet, put another reel between them.
- YouTube: not approved yet.

## 2026-12-30 (chat) reel 85, on request: the 1903 Marconi hack (captions: captions/2026-12-30-marconi.md, code: pipeline/film/stories_dec30b.py, new shots pipeline/film/shots/marconi.js)

AD saw the script on Dec 28 and said "Post it" on Dec 30. Nothing was rendered yet, so AD sees the video before anything is posted. Number 85 RESERVED.
- 85_first_hack_1903_magician. Theme: film. Shots: marconi.js
Status: RENDERED (39.0 s IG, 39.5 s YT), transcript checked, covers done, legal check PASS. AD approved the finished video Dec 30 ("Post it rn").
- [x] Instagram POSTED Dec 30 03:30 UTC (cover, question comment, AI label confirmed on): https://www.instagram.com/reel/DhjsNJgoLUy/
- [ ] AD: pin the Instagram question comment.
- [x] YouTube POSTED Jan 1 ~09:02 UTC (AI label set, confirmed in the PUT response, thumbnail, question comment): https://youtube.com/shorts/b_8Jvbu4G7k
- [ ] AD: pin the YouTube question comment.
- Theme used: film.
- No cape on the magician, because of the no-cloak rule.

## 2026-12-30 (chat) reels 81 to 84 (captions: captions/2026-12-30.md, code: pipeline/film/stories_dec30.py)

AD: "Post today's reels. There are many big stories" (nothing was rendered yet, so AD sees the videos before anything is posted). Numbers 81 to 84 RESERVED by this batch.
- 81_google_gemini_code_stolen: confirmed by Google and Alphabet's SEC filing, Dec 29. Theme: cinema. Shots: gemcore.js
- 82_wyoming_cyber_emergency: state of emergency, Dec 28. Theme: woodblock. Shots: wyoming.js
- 83_claude_hidden_device_check: Anthropic removed it and apologised, Dec 29. Theme: neon. Shots: fingerprint.js
- 84_blackboard_global_outage: confirmed Dec 27. Theme: storybook. Shots: campus.js
Status: AD approved all 4 on Dec 30 ("Yes": Instagram now, YouTube tomorrow).
- [x] 81 Instagram POSTED Dec 30 10:21 UTC (cover, question comment, AI label on): https://www.instagram.com/reel/DhkbNj3NAjb/
- [x] 84 Instagram POSTED Dec 30 10:22 UTC (cover, question comment, AI label on): https://www.instagram.com/reel/DhkbUe_iz0B/
- [x] 82 Instagram POSTED Dec 30 10:30 UTC (corrected signs: Maryland, Missouri, Kansas, Wyoming; cover, question comment, AI label on): https://www.instagram.com/reel/DhkcSh8BAxQ/. The first version said Rhode Island and was never posted.
- [ ] AD: pin the question comments on 81, 82 and 84.
- [ ] 83 VERSION 3 RENDERED Jan 1 (chat, 42.3 s, reels/2027-01-01/), transcript checked, covers done, legal check PASS, WAITING FOR AD'S YES. Nothing posted. Recheck for an Anthropic reply on Sift before posting. Adds the chat-title claim (Sift) and the Dec 30 lawsuit. Don't post the older file. Captions: captions/2027-01-01-claude.md, code: stories_jan01b.py. Older note: version 2 was rendered (38 s), waiting for AD's yes for Instagram and YouTube. On Dec 30 a developer said the updated app still has two other device checks (Sift, Glistening Summit), with no answer from Anthropic found. Added as a new scene, pill changed to AS OF DEC 30. Recheck for an Anthropic reply before posting.
- [x] YouTube POSTED Dec 31 08:35 UTC: 81, 82 (new file) and 84, links in the catch-up item. 83 not uploaded: waiting for AD's yes to its new version.
- 83 is about Anthropic and is made with Claude: disclosed in the caption, AD asked to read it himself.
- Themes used: cinema, woodblock, neon, storybook. Next fact check is #7, next Cyber 101 is #11.
- Sweep (picked and skipped) is at the end of the captions file. Best spares: Singapore Pools, Quest Diagnostics, Mistral AI.

## 2026-12-27 (chat, second batch) reels 79, 80 + Cyber 101 #10 (captions: captions/2026-12-27-batch2.md, code: pipeline/film/stories_dec27b.py)

AD: "Post the next 1 reel, 1 cyber 101 basic topic, 1 fact check" (nothing was rendered yet, so AD sees the videos before anything is posted). Numbers 79, 80 and Cyber 101 #10 RESERVED by this batch.
- 79_vodafone_customer_breach: confirmed Dec 27. Theme: riso. Shots: phoneshop.js
- 80_ai_pin_thumbs_fact_check: FACT CHECK #6, "AI can steal your PIN by watching your thumbs". Theme: comic. Shots: thumbs.js
- c101_10_what_is_a_vpn: Cyber 101 #10. Theme: film. Shots: tunnel.js
Status: RENDERED (79: 32 s, 80: 31 s, c101_10: 33 s), transcripts checked, covers done, legal check PASS on all 3. AD approved Dec 27 ("Post them", sent while the final checks were running).
- [x] Instagram POSTED Dec 27 18:33 UTC (covers, question comments, AI label confirmed on):
  - 79 https://www.instagram.com/reel/Dhdk6oSh3Yg/
  - 80 https://www.instagram.com/reel/Dhdk1gwhVhK/
  - Cyber 101 #10 https://www.instagram.com/reel/Dhdk1kYh-dQ/
- [ ] AD: pin the 3 Instagram question comments.
- [ ] YouTube: NOT approved yet for these three. Dec 28 quota is already taken by 76 to 78 and the catch-up.
- Themes used: riso, comic, film. Next fact check is #7, next Cyber 101 is #11.
- Sweep Dec 27 18:10 UTC, seen but skipped: Rogers breach (same type of story as Vodafone, same week, smaller region), Ivanti cloud ITSM still offline (spare), WA Sync WhatsApp Web malware (strong spare, consumer and small business). Viral claims skipped: "banks shut down in 96 hours" (deadline passed Dec 21, same account as Fact Check #1), "saying hello clones your voice" (evergreen spare), peace sign fingerprints (old).

## 2026-12-27 (chat) reels 76 to 78 (captions: captions/2026-12-27.md, code: pipeline/film/stories_dec27.py)

AD: "Post today's reels" (go-ahead for today's batch, nothing was rendered yet, so AD sees the videos before anything is posted). Numbers 76 to 78 RESERVED by this batch.
- 76_coinbase_christmas_heist: deposit bug used to take Coinbase's own cash, Dec 25. Theme: pixel. Shots: vault.js
- 77_linux_backdoor_one_year: anacron root backdoor, CVE-2026-159651. Theme: neon. Shots: backdoor.js
- 78_nz_police_system_hacked: NZ Police vendor system, Christmas Eve. Theme: noir. Shots: police.js
Status: RENDERED (76: 34 s, 77: 32 s, 78: 30 s), transcripts checked, covers done, legal check PASS on all 3. AD approved Dec 27 ("Post them"): Instagram now, YouTube Dec 28 ahead of the catch-up group.
- [x] Instagram POSTED Dec 27 17:47 UTC (covers, question comments, AI label confirmed on):
  - 76 https://www.instagram.com/reel/DhdfyrJC-W4/
  - 77 https://www.instagram.com/reel/Dhdf1D5hBp_/
  - 78 https://www.instagram.com/reel/Dhdf1Fazp8A/
- [ ] AD: pin the 3 Instagram question comments.
- [x] YouTube POSTED Dec 28 ~08:10 UTC (facts rechecked, dated notes in the descriptions, thumbnails, question comments, AI disclosure sent as true):
  - 76 https://youtube.com/shorts/Wrt4y3O7lR8
  - 77 https://youtube.com/shorts/NwZF6wuBu3o
  - 78 https://youtube.com/shorts/RgX-nEHkV3c
- [ ] AD: pin the 3 YouTube question comments.
- 78 is re-encoded at max 14 Mbps (noir grain, GitHub 100 MB limit).
- Themes used: pixel, neon, noir. Next reels: avoid those three and storybook.
- Sweep Dec 27, seen but skipped: Ivanti cloud ITSM offline (strong, spare for the next batch), PaperCut AI-built attacks (fix due Dec 28, better after it ships), Lowe's and PartyLine card skimmers (Lowe's scope unconfirmed, 10+ days old), Supre and Nexi card theft (smaller, regional), Rogers and Yonsei (not verified yet), EU agencies warning (NemesIIS already covered), Bank of Maharashtra and Central Bank fraud (India-local). Viral claims pass: no fresh qualifying claim found, no Fact Check today.

## 2026-12-25 (chat) Cyber 101 #9: the CIA triad (5-slide carousel)

AD: "Let's post some cyber security basic concepts with the perfect illustration as cyber 101. Start with first topic which beginners or even experts need." Cyber 101 #9 RESERVED.
- Files: cyber101/2026-12-25-cia-triad/ (01 to 05.jpg, caption.md with fact-check and legal check). Theme: storybook. Scenes: pipeline/film/shots/bakery.js. Code: cyber101/render_09.py (`art` renders scenes and slides, `slides` only the text layer).
- Engine: storybook now keeps in-scene lettering sharp (material alpha .5 marks it, see pic() in bakery.js).
Status: RENDERED, legal check PASS. AD approved Dec 25 ("Post it").
- [x] Instagram POSTED Dec 25 03:39 UTC (AI label confirmed on, question comment posted, no music): https://www.instagram.com/p/DhW1MWEjRu5/
- [ ] AD: pin the question comment.
- Carousels: INSTAGRAM_CREATE_CAROUSEL_CONTAINER with child_image_urls and is_ai_generated works in one call, then INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH.
- AD after posting: "I wanted reel buddy. Posts do not get any views at all." RULE: Cyber 101 goes out as REELS from now on, no carousels unless AD asks.
- REEL VERSION: c101_09_cia_triad_bakery_heist (35 s IG, 35.6 s YT), reels/2026-12-25/. Theme: storybook. Shots: bakery_reel.js. Story: pipeline/film/stories_c101_09.py. Caption, fact-check and legal check: cyber101/2026-12-25-cia-triad/reel.md. Transcript checked, covers done, legal check PASS. AD approved Dec 26 IST ("Post it") for Instagram.
  - [x] Instagram POSTED Dec 25 19:01 UTC (AI label confirmed on, custom cover, question comment posted): https://www.instagram.com/reel/DhYexYDBaKc/
  - [ ] YouTube Short: NOT posted, needs AD's approval and free quota.
  - [ ] AD: pin the question comment on the reel.
- Next is Cyber 101 #10 (reel).

## 2026-12-25 (chat) reels 74 and 75 (captions: captions/2026-12-25.md, code: pipeline/film/stories_dec25.py)

AD: "Post next 2 reels". Numbers 74 and 75 RESERVED by this batch.
- 74_fake_ai_apps_facebook: fake Muse AI apps in the App Store. Theme: comic. Shots: fakeapps.js
- 75_id_checker_hacked_coinbase: AU10TIX breach, Coinbase customers notified. Theme: cinema. Shots: idcheck.js
Status: RENDERED (74: 36 s, 75: 36 s), transcripts checked, covers done, legal check PASS on both. AD approved Dec 25 ("Post them").
- [x] Instagram POSTED Dec 25 02:00 UTC (covers, question comments, AI label confirmed on):
  - 74 https://www.instagram.com/reel/DhWprD7tIvo/
  - 75 https://www.instagram.com/reel/DhWpxtMSm0s/
- [ ] AD: pin the 2 Instagram question comments.
- [x] YouTube POSTED Dec 25 ~09:02 UTC, both with containsSyntheticMedia true, thumbnail and question comment:
  - 74 https://youtube.com/shorts/fNLjHCfO0ng
  - 75 https://youtube.com/shorts/tIw6hMntGC4
- [ ] AD: pin the 2 YouTube question comments.
- New helper file pipeline/film/kit3.js: cinema materials and lights, import it for any cinema reel instead of copying from ada.js.
- Booking.com (reel 55) has NOT confirmed AU10TIX was its provider. Don't link them.

## 2026-12-24 (chat, late) reel 73, on request: the AI wedding photos are out (captions: captions/2026-12-24-ai-wedding-photos.md, code: pipeline/film/stories_dec24b.py, new shots pipeline/film/shots/lake.js)

AD asked about the newly released wedding pictures, then: "Post the reel then make it best". Number 73 RESERVED. Follow-up to reel 64 from OpenAI's FULL report (Dec 23). Angle: the photos and the wedding facts. Reel 70 (Fact Check #5) owns the "did they escape" angle, so 73 gives that one line only. Theme: film (last used on 64). Original robot characters and lantern-lake world, none of OpenAI's images used.
Status: RENDERED (36.8 s IG, 37.3 s YT), transcript checked, own cover (covers_dec24b.py) and captions done, legal check PASS. AD approved Dec 25 ("Ok post it for now then", Instagram). Added the on-screen line SEE THE REAL PHOTOS at 10 to 13.4 s. POSTED to Instagram Dec 25 00:04 UTC with AI label and question comment: https://www.instagram.com/reel/DhWclchs6Iu/ [ ] AD: pin the comment. [ ] YouTube Short NOT approved yet (the _yt.mp4 does not have the SEE THE REAL PHOTOS line). [ ] AD may email OpenAI (partnercomms@openai.com) for permission to use the real screenshots in a follow-up. YouTube quota is used up until Dec 25 08:00 UTC, and 70 to 72 upload first at 08:05.

## 2026-12-24 (chat) reels 70 to 72 (captions: captions/2026-12-24.md, code: pipeline/film/stories_dec24.py)

AD: "Post them" (go-ahead for today's reels, nothing was rendered yet). Numbers 70 to 72 RESERVED by this batch.
- 70_ai_agents_escaped_fact_check: FACT CHECK #5, verdict MISLEADING. Theme: pixel. Shots: escape.js
- 71_microsoft_read_hackers_ai_chats. Theme: noir. Shots: chats.js
- 72_yodeck_screens_hijacked. Theme: neon. Shots: signs.js
Status: RENDERED (70: 34 s, 71: 39 s, 72: 37 s), transcripts checked, covers done, legal check PASS on all 3. AD approved ("Post"). Facts rechecked before posting, unchanged.
- [x] Instagram POSTED Dec 24 19:30 UTC (covers, question comments, AI label sent through the API):
  - 70 https://www.instagram.com/reel/DhV9GQPnse1/
  - 71 https://www.instagram.com/reel/DhV9GeXlPd7/
  - 72 https://www.instagram.com/reel/DhV9GtiIO4C/
- [x] YouTube POSTED Dec 25 ~08:07 UTC (AI disclosure confirmed true, thumbnails, question comments, all processed):
  - 70 https://youtube.com/shorts/W9SApaPhGFM
  - 71 https://youtube.com/shorts/bE-k9PtYZPs
  - 72 https://youtube.com/shorts/hJa1fcLYP6A
- [ ] AD: pin the 3 YouTube question comments.
- [ ] AD: pin the 3 Instagram question comments.
- [ ] Compare views: posted in US daytime (AD's Dec 14 test), themes pixel, noir, neon.
- YouTube quota was already used up on Dec 24 at 16:50 UTC. Uploads have to wait for the reset (08:00 UTC Dec 25).
- 71 is re-encoded at max 14 Mbps, because noir grain made it 187 MB and GitHub refuses files over 100 MB. Do the same for any noir reel.
- Engine: stamp overlays take px= for long verdicts, and covers.py shrinks long stamps.
- Next fact check is #6.
- Reel 64 recheck: OpenAI's full report is out (Dec 23). It now says 17 agents, a deliberate relay built by an employee, and internal use resuming. Reel 70 covers the update.

## 2026-12-23 (chat) reel 69, on request: GPT-Ada, the AI you can't use (code: pipeline/film/stories_dec23c.py, new shots pipeline/film/shots/ada.js)

AD: "Post gpt ada reel", then shared a rival Short on GPT-Ada (youtube.com/shorts/uMRolofMPEs, 13K likes) and said "We need better than this". Number 69 RESERVED. Theme: cinema (NEW: physically lit 3D, reflections, bloom, no ink lines).
Captions: captions/2026-12-23-gpt-ada.md. Verified against OpenAI's Voyager post and system card addendum. Legal check PASS.
Status: RENDERED (36.6 s IG, 37.2 s YT), transcript checked, covers done. AD approved Dec 23: "post it but with a more serious music". Remixed with the new "serious" score (mood="serious" in the story, build.py).
- Instagram POSTED Dec 23 14:06 UTC: https://www.instagram.com/reel/DhSzXoGi9Pz/ (cover, question comment, AI label set through the API with is_ai_generated)
- YouTube POSTED Dec 23 ~14:08 UTC: https://youtube.com/shorts/K9Aqi9SH6wU (public)
- [x] YouTube finished Dec 24 08:13 UTC: containsSyntheticMedia set (PUT response confirmed true), thumbnail set, question comment posted. 582 views, 2 likes at that point (18 h).
- [ ] AD: pin the question comment on Instagram and on YouTube (both are posted).
- The rival Short could not be watched (YouTube sign-in wall), only its title and like count were seen.
- [x] Cinema look kept in the theme list: AD said "perfect" about the final version (Dec 23).

## 2026-12-23 (chat) reel 68, on request: Claude drops DSA and Diffie-Hellman on Jan 4 (code: pipeline/film/stories_dec23b.py, new shots pipeline/film/shots/winter.js)

AD shared Anthropic's customer email and asked for a reel. Number 68 RESERVED (65 to 67 belong to the other chat). Theme: storybook
Captions: captions/2026-12-23-claude-dh.md. Verified against Anthropic's email and claude.com docs. Legal check PASS.
AD on the first version (blueprint): "Graphics are too plane and boring follow my recent guidelines". REDONE with all new scenes in a new theme, storybook (shots/winter.js). Blueprint removed from the theme list.
Status: storybook version RENDERED (35.9 s IG, 36.4 s YT, transcript checked), new covers done. AD approved Dec 23 ("Post it").
- Instagram POSTED Dec 23 08:37 UTC: https://www.instagram.com/reel/DhSNqE6qvC7/ (cover_url, question comment posted)
- [ ] YouTube: rendered, not uploaded. AD approved Instagram only, ask first.
- [ ] AD: pin the question comment and turn on the Instagram AI label.
Robed hero and carved walls removed per the Dec 23 rule: the engineer is now `human` from kit2.js, castle walls are server racks.

## 2026-12-23 (chat) reels 65 to 67 (captions: captions/2026-12-23.md, code: pipeline/film/stories_dec23.py)

AD: "On post next reels". Numbers 65 to 67 RESERVED. First batch with a different theme per reel. Picked: Kansas disaster emergency after AI-driven attack, iPhone zero-day fix (iOS 27.3.1), USPS confirms cyberattack.
- 65_kansas_ai_attack_disaster_emergency. Theme: neon. Shots: kansas.js
- 66_iphone_backup_zero_day_update. Theme: comic. Shots: iphone.js
- 67_us_postal_service_cyberattack. Theme: woodblock. Shots: postal.js
Sweep picked/skipped at the end of the captions file. No Fact Check (nothing strong enough), next is still #5. New shared props in pipeline/film/kit2.js (person, thief, phone, letters, lock, check, cam helper).
AD, mid-batch: no "pharaoh theme" (robed hero, robed crowds, golden-field outro). All three were rebuilt with modern, story-relevant characters and their own endings. Rule added to CLAUDE.md and STYLE.md.
Status: RENDERED (65: 37 s, 66: 29 s, 67: 26 s), transcripts checked, themed covers done, legal check PASS on all 3. AD approved Dec 23 ("Post them").
- [x] POSTED Dec 23 ~08:38 UTC, Instagram and YouTube (covers, question comments, YouTube AI disclosure done):
  - 65 https://www.instagram.com/reel/DhSNuiKnJ2Q/ and https://youtube.com/shorts/1mqTQK3xDww
  - 66 https://www.instagram.com/reel/DhSNusOtWc5/ and https://youtube.com/shorts/UoBWktB1TsQ
  - 67 https://www.instagram.com/reel/DhSNuvblUvA/ and https://youtube.com/shorts/v0qt-p83NhI
- [ ] AD: pin the 6 question comments and turn on the Instagram AI label on all 3.
- [ ] Compare views and watch time by theme (neon, comic, woodblock) after 24 h.
- Kansas update after posting: benefit payments restarted Dec 21, new claims by phone planned for Dec 23 (KMBC, Fox4). Video wording is past tense, still correct.

## 2026-12-22 (chat) reel 64, on request: OpenAI agents wedding (captions: captions/2026-12-22-openai-agents.md, code: pipeline/film/stories_dec22b.py, new shots pipeline/film/shots/agents.js, cover: pipeline/film/covers_dec22b.py)

AD shared an igr_media reel (Palki Sharma Show, 100k likes) and asked if it is true, and if so to make a proper reel in our style. VERIFIED against OpenAI's own misalignment report (Dec 20, preliminary). Number 64 RESERVED. Single on-request reel, no full sweep. First rendered in premium 3D, then REDONE IN THE FILM LOOK because AD said "You didn't go for the new theme I just shared with you in other chat". The film version replaces the 3D one in reels/2026-12-22/. The unused 3D set stays in premium/sets/agent_wedding.js. Lesson: when AD has just shared a new look, use it or ask, don't fall back to the locked style.
Status: RENDERED in film look (37.3 s IG, 37.8 s YT, transcript checked), covers and captions done, legal check PASS. AD approved Dec 23 ("Post it"). OpenAI page rechecked, still preliminary, facts unchanged.
- Instagram POSTED Dec 23 01:18 UTC: https://www.instagram.com/reel/DhRbfqshR1c/ (cover_url, question comment posted)
- [x] YouTube POSTED Dec 23 ~08:18 UTC: https://youtube.com/shorts/Y9s2gJk38vg (question comment, thumbnail, AI disclosure sent). AD to pin.
- [ ] AD: pin the question comment and turn on the Instagram AI label.
- [ ] When OpenAI's full report is out, recheck the claims and update the caption if a fact changes.

## 2026-12-22 (chat) reels 61 to 63 + Cyber 101 #8 (film look trial: pipeline/film/, captions: captions/2026-12-22.md)

AD: "Post the next 2 reels and 1 cyber 101 and 1 fact check, I want quality to be like this" plus a reference reel (hand-painted 2D film made with Midjourney 9 and Kling 4.5). Numbers 61 to 63 RESERVED by this batch.
- 61_bank_of_maharashtra_92_crore, 62_eurostar_trip_details, 63_free_recharge_fact_check (FACT CHECK #4, verdict FALSE), c101_08_what_is_a_trojan.
New sets in pipeline/film/shots/: bank, eurostar, recharge, trojan. Legal check PASS on all 4 (captions file). Transcripts checked.
FILM LOOK IS A TRIAL: AD asked for the reference's quality, he has NOT yet confirmed this as the channel style. Premium 3D stays the locked style until he does. Generators checked: Kling 0 credits, Gemini API free tier has 0 image quota, so everything is drawn by our own code.
Render: about 5 min per reel for both platforms. Usage: KOKORO_VOICE=am_liam python3 build.py stories_dec22 <key> stills|render|mix, covers: covers_dec22.py.
Status: ALL 4 POSTED on Instagram Dec 22 ~05:20 UTC (cover_url, question comments posted). YouTube PENDING.
  - 61 https://www.instagram.com/reel/DhPRwpjhyZd/
  - Cyber 101 #8 https://www.instagram.com/reel/DhPRw0WpuBh/
  - 63 Fact Check #4 https://www.instagram.com/reel/DhPR0i1BQVB/
  - 62 https://www.instagram.com/reel/DhPR3c_B4VO/
- YouTube for 61 (Pune bank) and 63 (recharge) ON HOLD after AD's Dec 22 scope decision. Upload them only if he says so.
- [x] YouTube, posted Dec 22 ~08:07 UTC (AI label, thumbnail, comment): 62 https://youtube.com/shorts/LLcUG0JxrYM and Cyber 101 #8 https://youtube.com/shorts/HZ5CaAwEaa8 . 61 and 63 not uploaded (on hold, see above).
- [ ] AD: pin the 4 question comments and turn on the Instagram AI label on each.
- [x] (settled Dec 23, see Open items) AD: confirm or reject the film look as the channel style. Dec 22: he called it "the new theme" and wanted reel 64 in it, but has not yet said to lock it for every reel. Asked again.
- Next fact check is #5. Amazon n0n claim (Fact Check #3): recheck after the Dec 22 08:46 UTC deadline.

## 2026-12-20 (chat) reels 58 to 60 + Cyber 101 #7 (captions: captions/2026-12-20.md, code: pipeline/premium/stories_dec20.py, new sets fuel_halt, review_leak, scroll_stack, key_domino, covers: pipeline/covers_dec20.py)

AD: "Post today's reels" (go-ahead). Numbers 58 to 60 RESERVED by this batch. Sweep picked/skipped at the end of the captions file. No Fact Check today (no qualifying viral claim), next is still #4.
- 58_orlen_cyberattack_fuel_cards (fuel_halt): Orlen confirmed cyberattack Dec 17, card payments failed at some stations, refinery cut off from IT, gas trading halted, 30 Lithuanian stations shut. Attacker not named. Hook reworded after whisper heard "card" as "car".
- 59_yotpo_breach_real_order_scams (review_leak): Yotpo breach, names/emails/phones/order details, B&N and Liverpool FC store warned, IKEA investigating.
- 60_eu_fines_tiktok_addictive_design (scroll_stack): EC record EUR 1.91B DSA fine Dec 17, TikTok will appeal.
- c101_07_why_password_reuse_is_dangerous (key_domino): Cyber 101 #7.
Legal check PASS on all 4. Engine: count overlay supports decimals (dec=).
- 59 Instagram POSTED Dec 19 ~20:44 UTC: https://www.instagram.com/reel/DhJNyPDhd5q/ (cover_url, question comment posted). AD to pin and turn on the Instagram AI label.
- 59 YouTube UPLOADED public https://youtube.com/shorts/mISr2IUL260 , then the YouTube quota ran out (20:45 UTC). PENDING after reset 08:00 UTC Dec 20: status PUT with containsSyntheticMedia true (full body), thumbnail covers/59_..._yt.jpg, question comment. Then upload 58, 60, c101_07 Shorts.
- 60 Instagram POSTED Dec 19 ~20:52 UTC: https://www.instagram.com/reel/DhJOksoh0Aj/ (comment posted). AD to pin, AI label.
- Cyber 101 #7 Instagram POSTED Dec 19 ~20:53 UTC: https://www.instagram.com/reel/DhJOq0xiJIv/ (comment posted). AD to pin, AI label.
- 58 Instagram POSTED Dec 19 ~21:02 UTC: https://www.instagram.com/reel/DhJPM1Tw-W1/ (comment posted). AD to pin, AI label.
Status: ALL 4 POSTED on Instagram and YouTube. YouTube done Dec 20 ~08:10 UTC, each with containsSyntheticMedia true, custom thumbnail and question comment:
  - 58 https://youtube.com/shorts/Q9phVtNiebs
  - 59 https://youtube.com/shorts/mISr2IUL260 (status, thumbnail, comment fixed after reset)
  - 60 https://youtube.com/shorts/TGcNXrGPLwY
  - Cyber 101 #7 https://youtube.com/shorts/3VfIdL-9atc
- [ ] AD: pin the question comments on the Dec 20 posts (4 Instagram, 4 YouTube) and turn on the Instagram AI label on each.

## 2026-12-18 (chat) reels 55 to 57 + Cyber 101 #6 (captions: captions/2026-12-18.md, code: pipeline/premium/stories_dec18.py, new sets id_vault, kyc_mask, leak_board, ransom_grid, covers: pipeline/covers_dec18.py)

AD: "Post 2 of the best reel for cyber news, 1 for fact check and reel for cyber 101" (go-ahead). Numbers 55 to 57 RESERVED by this batch. Sweep picked/skipped at the end of the captions file.
- 55_booking_id_checker_breach (id_vault): Booking.com notice, outside ID verification provider breached (ID details, uploaded images, check results). Provider not named (unconfirmed).
- 56_ai_selfie_loan_fraud_delhi (kyc_mask): Delhi Police via PTI/ANI, 3 arrested (alleged), forged Aadhaar + AI selfies beat KYC, 11 loans over Rs 22 lakh. Accused not named.
- 57_amazon_102m_leak_claim (leak_board): FACT CHECK #3, verdict NO EVIDENCE. n0n claims 102M records, no sample, Amazon says no evidence of a security event. Next fact check is #4. Recheck after the claimed Dec 22 deadline and update the caption if anything changes.
- c101_06_what_is_ransomware (ransom_grid): Cyber 101 #6.
Legal check PASS on all 4. Status: ALL POSTED.
- 57 POSTED Dec 18 ~17:01 UTC. Instagram https://www.instagram.com/reel/DhGPWSizRvV/ . YouTube https://youtube.com/shorts/stPR7XsyoE8 (containsSyntheticMedia true, thumbnail, comment). AD to pin both and turn on the Instagram AI label.
- 55 POSTED Dec 18 ~17:10 UTC. Instagram https://www.instagram.com/reel/DhGP8OphN6v/ . YouTube https://youtube.com/shorts/hOHCOAtIo_k (AI label, thumbnail, comment). AD to pin both and turn on the Instagram AI label.
- 56 POSTED Dec 18 ~17:12 UTC. Instagram https://www.instagram.com/reel/DhGQnncQTWR/ . YouTube https://youtube.com/shorts/PF3_v3lZjUE (AI label, thumbnail, comment). AD to pin both and turn on the Instagram AI label.
- Cyber 101 #6 POSTED Dec 18 ~17:16 UTC. Instagram https://www.instagram.com/reel/DhGRL8oIHWl/ . YouTube https://youtube.com/shorts/f43yP08oZH4 (AI label, thumbnail, comment). AD to pin both and turn on the Instagram AI label.
ALL 4 POSTED. Render time on this run was about 4 min per reel (both platforms). New sets added: id_vault (ID checker breached), kyc_mask (AI selfie beats KYC), leak_board (gang leak claim, no proof), ransom_grid (files locked then restored from backup).

## 2026-12-16 (chat) reel 54, on request: Google Gemini Titanium (captions: captions/2026-12-16-titanium.md, code: pipeline/premium/stories_dec16e.py, new set sets/code_hunter.js, cover: pipeline/covers_dec16e.py)

AD asked for a reel on Gemini Titanium (announced today) and said "Post it now. Do your best yet" (go-ahead). Single on-request reel, no full sweep.
- 54_google_gemini_titanium_locked_ai (code_hunter: titanium AI core scans a city of code, red zero-day markers, patched green, cage of bars = vetted access only): 42.3 s IG / 42.8 s YT, transcript checked. Head-to-head benchmark scores left out (outlets disagree on rival model versions). Legal check PASS.
RENDERED and pushed.
Instagram POSTED Dec 16 17:50 UTC (cover_url): https://www.instagram.com/reel/DhBLb2NH8A7/ . YouTube POSTED: https://youtube.com/shorts/WtBg6339bmA (containsSyntheticMedia true, thumbnail set). Question comments posted on both, AD to pin and to switch on the Instagram AI label.

## 2026-12-16 (chat) BATCH 2, 3 news reels 51 to 53 (captions: captions/2026-12-16-batch2.md, code: pipeline/premium/stories_dec16c.py, new sets shield_gate, tower_blackout, coin_record, covers: pipeline/covers_dec16d.py)

AD: "Let's post next 3 reels right now" (go-ahead). Numbers 51 to 53 RESERVED by this batch (50 is Fact Check #2). Sweep picked/skipped at the end of the captions file.
- 53_trend_micro_partner_portal_breach (shield_gate): 28.6 s, transcript checked. Instagram POSTED https://www.instagram.com/reel/DhAv1c1B8CA/ . YouTube POSTED https://youtube.com/shorts/l-XnoKgzPWU (AI label, comment, thumbnail). AD to pin both comments and turn on the Instagram AI label.
- 51_us_insurers_hit_one_after_another (tower_blackout): 34.2 s, transcript checked. Instagram POSTED https://www.instagram.com/reel/DhAww6QBCGS/ . YouTube POSTED https://youtube.com/shorts/g3-taL4qNFE (AI label, comment, thumbnail). AD to pin both and turn on the Instagram AI label.
- 52_record_9_billion_crypto_stolen (coin_record): 32.9 s, transcript checked. Instagram POSTED https://www.instagram.com/reel/DhAxtEDB-g0/ . YouTube POSTED https://youtube.com/shorts/R0IgSDVSoKI (AI label, comment, thumbnail). AD to pin both and turn on the Instagram AI label.
ALL 3 POSTED. New sets added to the catalogue: shield_gate (security firm breached), tower_blackout (companies going dark one by one), coin_record (record money stolen). Note: two chat sessions both used stories_dec16b.py and reel 50 today; this batch moved to stories_dec16c.py / covers_dec16d.py. Always check LOG.md and the latest reel number right before naming files.

## 2026-12-16 (chat) FACT CHECK #2 (captions: captions/2026-12-16.md second section, code: pipeline/premium/stories_dec16b.py, new set sets/sim_bind.js, cover: pipeline/covers_dec16c.py)

AD: "Go ahead post it. Make sure it is the most trending." (approval to post Fact Check #2).
Viral-claims pass: picked "WhatsApp SIM binding rule scrapped" (verdict MISLEADING, primary PIB release 2348812 of Dec 12). Skipped: AI fake new banknotes video (RBI/PIB Dec 10-11, candidate for Fact Check #3), Piyush Goyal F-35 deepfake (politics), Jammu helicopter crash claim (national security), iPhone WhatsApp hijacks in NL (real, news candidate).
- 50_whatsapp_sim_rule_scrapped: 30.2 s IG / 30.7 s YT, verdict on screen at 1.9 s, transcript checked, "sim" spoken as a word (write "sim" lowercase in say, uppercase SIM is spelled out). Legal check PASS.
RENDERED and pushed. Next fact check is #3.
Instagram POSTED Dec 16 13:45 UTC (cover covers/50_whatsapp_sim_rule_scrapped.jpg): https://www.instagram.com/reel/DhAvSaihFTA/ . YouTube POSTED: https://youtube.com/shorts/q4pd6khP3sw (containsSyntheticMedia true, thumbnail set). Question comments posted on both, AD to pin and to switch on the Instagram AI label.

## 2026-12-16 (chat) FACT CHECK reel, on request (captions: captions/2026-12-16.md, code: pipeline/premium/stories_dec16.py, new set sets/kill_switch.js, cover: pipeline/covers_dec16.py)

AD shared a screenshot of the viral @Skynetonsol post ("In 42 hours, the Internet will shut down") and asked for a debunk reel "with evidences and accuracies". NOT yet approved to post.
- 49_internet_shutdown_hoax (set kill_switch, pill FACT CHECK): anonymous meme/crypto account, 19M+ views, real Azure (Dec 13) and Meta (Dec 14) outages made it look real, both said not cyberattacks, no off switch (13 root names, 12 operators, 2,000+ copies), deadline passed Tue Dec 15 14:25 UTC.
Legal check PASS, transcript checked (42.7 s IG / 43.3 s YT). Single on-request reel, no full sweep.
RENDERED and pushed: reels/2026-12-16/49_internet_shutdown_hoax.mp4 and _yt.mp4, covers in reels/2026-12-16/covers/. 
AD: "Post it" plus "We need to fix our cover as well, I don't think people are attracted". New covers made (pipeline/covers_dec16b.py): A = recreated post card (no X branding) with a big red FALSE stamp, "THIS WENT VIRAL / HERE'S THE TRUTH"; B = red 00:00:00 countdown, "NOTHING HAPPENED". AD picked A. Use this post-card-plus-verdict-stamp pattern for future viral-claim fact checks.
Instagram POSTED Dec 16 ~04:37 UTC with cover A: https://www.instagram.com/reel/Dg_wq6Fzxb6/ (question comment posted, AD to pin, AD to turn on the AI label).
  [x] YouTube POSTED Dec 16 08:11 UTC after quota reset: https://youtube.com/shorts/vfW6UcIzj3I (status PUT with containsSyntheticMedia true, thumbnail A_yt set, question comment posted, AD to pin).

## 2026-12-15, second batch, 6 reels, upgraded 3D engine (chat, Dec 15 UTC) ALL 6 POSTED (code: pipeline/premium/stories_dec15b.py, new sets in pipeline/premium/sets/)

AD: "Upgrade the animation and graphics as if you are running your channel and post next 6 reels now" (go-ahead to post).
Engine upgrade: impact FX pass (chromatic split, flash, lens warp), camera shake on impacts and cuts, light-sweep transitions, per-letter kinetic headlines, source line burned in by the engine, clean mode (?clean=1) for covers.
Stories (6 new sets): 43 Akira takedown (server_raid), 44 SSA cuts state links (network_cut), 45 Microsoft 365 SoftSeal spoofing (mail_storm), 46 CBI AI-enabled fintech attack (money_trail), 47 Apple 347 fixes (patch_scan), 48 Zotero MCP server hijack (supply_chain).
Captions, fact-check and legal check (PASS all 6): captions/2026-12-15-batch2.md. Covers from clean 3D frames: pipeline/covers_dec15b.py. Hosting: raw.githubusercontent.com at commit SHA (Pages still over limit). Render speed with the upgraded engine: about 13 min per reel on 2 CPUs.
Instagram POSTED (cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- 43 Akira takedown: https://www.instagram.com/reel/Dg-bpzkhQZj/ (Dec 15 16:15 UTC)
- 44 SSA cuts state links: https://www.instagram.com/reel/Dg-bqsqPKih/ (Dec 15 16:15 UTC)
- 45 Microsoft 365 SoftSeal: https://www.instagram.com/reel/Dg-b9dJARgX/ (Dec 15 16:17 UTC)
- 46 CBI AI fintech attack: https://www.instagram.com/reel/Dg-cvjWtwKB/ (Dec 15 16:25 UTC)
- 47 Apple 347 fixes: https://www.instagram.com/reel/Dg-dhPRx87q/ (Dec 15 16:31 UTC)
- 48 Zotero MCP hijack: https://www.instagram.com/reel/Dg-edKQvW-A/ (Dec 15 16:40 UTC)
  [ ] YouTube: add 43 to 48 to the Shorts backlog (titles and comments in the captions file, thumbnails covers/<slug>_yt.jpg, _yt.mp4 in reels/2026-12-15/).
  [ ] Engine to-dos: canvas screen text in patch_scan falls back to a serif font (load Inter before drawing canvas textures); render takes ~13 min per reel, consider lighter FX or fewer instances for speed.

## 2026-12-15 IST batch (chat, Dec 14 ~19:40 UTC) FIRST PREMIUM 3D BATCH (captions: captions/2026-12-15.md, code: pipeline/premium/stories_dec15.py, sets/, covers: pipeline/covers_dec15.py)

AD: "Yeah You decide for now. Do what is best. Post next 3 reels right now" (go-ahead). Sweep picked/skipped at the end of the captions file.
- 40_amazon_scam_warning (set phone_scam): Amazon's own warning about impersonation scams (fake orders, account locks, OTP requests).
- 41_ana_cargo_halted_cyber (set cargo_halt): ANA confirms attempted unauthorized access, domestic cargo suspended at all airports; Japan Post/Yamato/Sagawa delays. Narration says "All Nippon Airways" (Kokoro mangles "A N A").
- 42_korea_keta_breach (set globe_travel): Korea Justice Ministry confirms K-ETA breach, ~12,000 foreign travelers. Narration avoids "K-ETA" (Kokoro mangles it), on-screen text keeps it.
Pronunciation rule: avoid spelled acronyms Kokoro can't say; use the full name in `say`, keep the acronym in `show`.
Legal check PASS for all 3, transcripts checked. Instagram POSTED Dec 14 ~20:40 UTC (cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- 40 Amazon scam warning: https://www.instagram.com/reel/Dg8TXZrvQAh/
- 41 ANA cargo halt: https://www.instagram.com/reel/Dg8TXGhT3lx/
- 42 Korea K-ETA breach: https://www.instagram.com/reel/Dg8TXHhg-Oc/
  [ ] YouTube: add to the Shorts backlog (titles/comments in the captions file, thumbnails covers/<slug>_yt.jpg).

## 2026-12-14, second batch, US daytime (chat) (captions: captions/2026-12-14-batch2.md, code: pipeline/render_dec14b.py, covers_dec14b.py, srcline_dec14b.py)

AD: "Feel like we get more views in usa day time. Let's post 3 more reels now" (picked News reels; go-ahead). Sweep result (picked/skipped) at the end of the captions file. AD's view: US daytime (roughly 14:00 to 22:00 UTC) gets more views, worth testing a second daily slot.
- 37_nasa_agencies_ai_hacking_wave: Reuters, NASA/DOE/USPTO + ~80 agencies via Microsoft IIS flaw and AI tools. Labelled "reportedly". Etherscan confirmed breach via same flaws folded in.
- 38_mailbird_update_shipped_malware: Mailbird confirmed tampered Next 4.38.2 Windows installers/updates. Fix 4.39.1.
- 39_uk_blames_russia_energy_cyberattack: UK attributes June energy attack to FSB Centre 16 ("almost certainly"), sanctions it.
All animated, legal check PASS for all 3, transcripts checked, source lines burned in, covers in reels/2026-12-14/covers/. Instagram POSTED Dec 14 ~16:05 UTC (cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- 37 NASA/agencies: https://www.instagram.com/reel/Dg74R88BTnK/
- 38 Mailbird: https://www.instagram.com/reel/Dg74R9PhcWV/
- 39 UK/FSB energy: https://www.instagram.com/reel/Dg74R_Oxfzg/
  [ ] YouTube: add to the Shorts backlog (after 29 to 36 and Cyber 101 #4). Titles and comments in the captions file, thumbnails covers/<slug>_yt.jpg.
  [ ] Compare views of this US-daytime batch with the 06:30 UTC batch after 48 h to decide on a second daily slot.

## 2026-12-14 (chat) (captions: captions/2026-12-14.md, code: pipeline/render_dec14.py, covers_dec14.py, srcline_dec14.py)

AD: "Post today's 3 posts" (go-ahead, ~05:22 UTC). Nothing was prepared, so swept, made and posted 3. Picked and skipped stories listed at the end of the captions file.
- 34_azure_outage_grounds_indigo: Azure Storage outage (Host Agent), IndiGo 250+ cancellations, Microsoft says not a cyberattack.
- 35_delhi_police_84_crore_nbfc_fraud: Delhi Police IFSO, 41 arrested, Rs 84 crore allegedly siphoned from NBFCs, Rs 27 crore frozen.
- 36_fnatic_ai_assisted_breach: Fnatic confirmed "AI-assisted" attack, 265k+ emails, The Cabal claims it.
All animated, no stock clips. Legal check PASS for all 3. Transcripts checked (narration says "Indigo" and "Fanatic" so Kokoro pronounces them right; on-screen text keeps IndiGo/Fnatic). Source lines burned in. Covers in reels/2026-12-14/covers/.
RENDERED and pushed (reels/2026-12-14/34_, 35_, 36_ mp4 and _yt.mp4, raw URLs return 200).
Instagram post FAILED Dec 14 05:31 to 05:39 UTC: POST /media and GET content_publishing_limit return 500 "unknown error" (OAuthException code 1); /me and /me/media reads work. Same Meta-side error hit Cyber 101 #4. Nothing published.
Instagram API recovered ~06:30 UTC. Instagram POSTED Dec 14 ~06:31 UTC (cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- 34 Azure/IndiGo: https://www.instagram.com/reel/Dg60LnBRnvP/
- 35 Delhi NBFC fraud: https://www.instagram.com/reel/Dg60J4FhdSH/
- 36 Fnatic: https://www.instagram.com/reel/Dg60K4JKEHb/
  [ ] YouTube: queue after Dec 12 batch 2 fixes and Dec 13 uploads, likely Dec 15.

## 2026-12-13 (chat) (captions: captions/2026-12-13.md, code: pipeline/render_dec13.py, covers_dec13.py, srcline_dec13.py)

AD: "Post today's 6 reels" (go-ahead). Catch-up sweep done, picked and skipped stories listed at the end of the captions file.
All animated, no stock clips. Legal check PASS for all 6. Transcripts checked. Source lines burned in. Covers in reels/2026-12-13/covers/ (blurred frames of our own scenes).
Instagram POSTED Dec 13 (raw.githubusercontent.com URLs, cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- 28 Ryanair/APEXX 500k: https://www.instagram.com/reel/Dg5eszxAxnw/
- 29 GitHub 4,300 repos: https://www.instagram.com/reel/Dg5eu5kIs-y/
- 30 AI agent stealers: https://www.instagram.com/reel/Dg5eyIZAAOa/
- 31 Operation Octopus 4.0: https://www.instagram.com/reel/Dg5etJ8QQEh/
- 32 UKAEA: https://www.instagram.com/reel/Dg5etQah127/
- 33 Vite: https://www.instagram.com/reel/Dg5exw_hZF9/
YouTube: 28 Ryanair UPLOADED (public) https://youtube.com/shorts/riWDlSeeryY , then quota ran out.
  [x] Done 08:25 UTC Dec 14: all 6 Shorts public with AI label (containsSyntheticMedia true), question comment (AD to pin) and custom thumbnail.
  - 28 Ryanair: https://youtube.com/shorts/riWDlSeeryY
  - 29 GitHub: https://youtube.com/shorts/_QIS2ufumUQ
  - 30 AI agent stealers: https://youtube.com/shorts/f6byITiQzAs
  - 31 Octopus 4.0: https://youtube.com/shorts/nMn-85mvzEs
  - 32 UKAEA: https://youtube.com/shorts/9It4hAZKZik
  - 33 Vite: https://youtube.com/shorts/eimqdJ9yFlw
  Quota used today: about 8,900 of 10,000 units (5 uploads plus status, comment and thumbnail calls), so no room for another upload: Dec 14 batch and Cyber 101 #4 YouTube uploads go after the next reset (08:00 UTC Dec 15).

## 2026-12-12, second batch (chat) (captions: captions/2026-12-12-batch2.md, code: pipeline/render_dec12b.py, covers_dec12b.py, srcline_dec12b.py)

Why: AD asked "Did we post today's 3-6 reels?" Only 1 new reel had gone out on Dec 12 IST (border systems). AD: "Post them now" (go-ahead for 2 to 3 more).

Catch-up sweep (Dec 10 to 12): picked
- 25_samsung_files_leaked_via_partner: Samsung internal docs (10GB+) reportedly leaked via a Korean cloud partner (IT Chosun via SamMobile, Android Headlines, Sammy Fans). Samsung says it is investigating. Labelled REPORTED.
- 26_deloitte_payroll_breach: Deloitte confirmed US employee payroll records breach (Dec 11); Bloomberg: attack Sep 21, staff told Dec 10. Clients unaffected, it says.
- 27_us_unemployment_systems_attacked: at least 17 US states' unemployment systems hit, 7 portals offline (AP, Stateline, FOX).
Skipped: Microsoft out-of-band IIS fix CVE-2026-105519 (too close to reel 12 NemesIIS), Citrix NetScaler FLASHHILL bootkit (admin-only, maybe next batch), Apple 5-hour outage (no cyber link confirmed), NBC News cyber event (single unnamed source), Dimon/Solomon White House AI roundtable (no news beyond the meeting), HCP Terraform (already reel 11), Cyber Command (already reel 18), Java4Shell (Nov 17, old), Germany attributing attacks to Russia (Dec 12 date in CERT-EU brief is from 2025, not current).
All animated, no stock clips. Legal check PASS for all 3 (see captions file). Transcripts checked. Source lines burned in. Covers in reels/2026-12-12/covers/ (drawn from our own scenes).
Instagram POSTED Dec 12 ~17:38-17:41 UTC (raw.githubusercontent.com URLs, cover_url, question comments posted, AD to pin, AD to turn on the AI label):
- Samsung: https://www.instagram.com/reel/Dg22ypbuD-B/
- Deloitte: https://www.instagram.com/reel/Dg220PQPy-6/
- US unemployment: https://www.instagram.com/reel/Dg23IQjhdte/
YouTube UPLOADED Dec 13 ~17:45 UTC (public): Samsung https://youtube.com/shorts/bAOwILbv-Sg (title changed to "Samsung's files reportedly leaked via a partner #Shorts"), Deloitte https://youtube.com/shorts/xqCR03ylQtk, unemployment https://youtube.com/shorts/B2ciSrYh2d0. Quota ran out right after the 3 uploads.
  DONE Dec 14 ~08:07 UTC: containsSyntheticMedia true (full status body), question comments and thumbnails set on bAOwILbv-Sg, xqCR03ylQtk, B2ciSrYh2d0. AD to pin the comments.
Note: the first render of reel 27 was killed mid-encode (moov atom missing); re-rendered fine.

## 2026-12-12 (chat) (captions: captions/2026-12-12.md, code: pipeline/render_dec12.py, covers_dec12.py, srcline_dec12.py)

Why: AD spotted a viral Firstpost reel (555k views) on Eaton Zveare's "God Mode at the Border" talk (Black Hat Europe, Dec 10) that we had missed: it broke after the Dec 11 batches and nobody swept again. New rule in CLAUDE.md: "Don't miss big stories" (catch-up sweep before every batch, log picked and skipped stories, flag late breakers to AD).

AD: "let's post the reel" (go-ahead).
- 24_border_systems_six_countries_exposed (IG 48.2 s, YT 48.6 s): six countries' immigration portals (Nigeria, Ethiopia, Ghana, Zambia, Sri Lanka, Fiji). All animated, no stock clips, no passport images, famous people named only. Transcript checked. Source line burned in. Cover drawn from our own scene (pipeline/out4/border_bg.png, not committed).
- Instagram POSTED Dec 12 ~17:00 UTC with cover_url (raw.githubusercontent.com): https://www.instagram.com/reel/Dg2yLW5hBPX/ . Question comment posted, AD to pin, AD to turn on the AI label.
- YouTube UPLOADED: https://youtube.com/shorts/V4SJEFPw9Ok (public). Quota ran out right after the upload.
  [x] Done 08:06 UTC Dec 13: status PUT (containsSyntheticMedia true), question comment posted (AD to pin), custom thumbnail set.
- Left out (single source): UK government investigation, Narendra Modi's passport, Nigeria's "2025 cyberattack" statement.

## Cyber 101 series (on @ad.cybernews), started 2026-12-10

AD agreed to run Cyber 101 as a series on @ad.cybernews rather than the separate cyber_sec_101 profile. Beginner lessons, 2 to 3 a week suggested. Carousels or single illustrations are fine, not only video. Lives in `cyber101/`.

- RULE (AD, Dec 14): from now on, Cyber 101 picks BASIC cybersecurity concepts (phishing, passwords, MFA, malware, ransomware, VPN, Wi-Fi safety, backups and so on).
- #1 Supply chain attacks (6-slide carousel): `cyber101/2026-12-10-supply-chain/`, code `cyber101/render_01.py`. POSTED Dec 10 via API without music (AD: post now, he adds music in the app): https://www.instagram.com/p/DgwelVUFe1Y/ . Question comment posted, AD to pin. Images were served from raw.githubusercontent.com because GitHub Pages had not rebuilt.
- Style rule from AD (Dec 10): use Mixkit imagery in Cyber 101 posts where necessary. Free License only, still frames from videos are fine, keep them visible enough to read as a picture, and log each in licenses.md. The overall series theme is not locked yet.
- #2 Passkeys (6-slide carousel, "Chat" theme: lesson as a text conversation. AD asked Claude to pick the best option, Dec 10): `cyber101/2026-12-10-passkeys/`, code `cyber101/render_02.py`. RENDERED, WAITING for AD approval. NOT posted. Cyber 101 stays standalone: no tie-in to or repeat of news posts (AD, Dec 10).
- Dec 10, later: AD liked the direction of a comic-book illustration made by him in the Gemini app (no text in the art), with lettering added by `cyber101/cover_comic.py`. Cover (01.jpg) done and sent, waiting for AD. 02 to 06.jpg are still the REJECTED chat slides: do not post them. Slide art for 2 to 6 still to come from AD. Keep the Gemini watermark and use the AI label.
- Dec 10: AD rejected the Chat theme ("boring, not like cyber security education"). Do not use it. Trying an illustrated attack-diagram look (dark navy circuit background, red attacker, green defence): `cyber101/sample_attack_diagram.py`, 2 sample slides sent, waiting for AD. Nothing from #2 is posted.
- Dec 10: comic art for all 6 slides done (`cyber101/comic.py`). AD approved posting ("Let's post this") and wants Gemini art kept but with a better, more appealing style (read as: from the next post). POSTED: https://www.instagram.com/p/DgwhHikoV18/ . Question comment posted, AD to pin. For #3: show AD a few more appealing style options (Gemini art) before building.
- #3 What is a zero-day? FIRST CYBER 101 REEL (AD Dec 12: "Let's post cyber 101 post, this time we will post reel"). Animated in the news-reel style with a yellow "CYBER 101 · #3" tag on every scene, Kokoro am_liam. Videos reels/2026-12-12/c101_03_what_is_a_zero_day(_yt).mp4, covers in reels/2026-12-12/covers/, caption + fact-check + legal check in cyber101/2026-12-12-zero-day/caption.md, code pipeline/render_c101_03.py and covers_c101_03.py. Topic picked from the #1 pinned question (zero-days / passkeys / phishing; passkeys already done). AD: "Post it". Instagram POSTED Dec 12 ~17:35 UTC with cover_url (raw.githubusercontent.com): https://www.instagram.com/reel/Dg21Vi7gfhh/ . Question comment posted, AD to pin, AD to turn on the AI label.
  - YouTube UPLOADED Dec 13 (public): https://youtube.com/shorts/T3Fba2GxxDU . Quota ran out right after the upload (other Dec 13 Shorts used it).
  [x] Done 08:06 UTC Dec 14: status PUT (containsSyntheticMedia true), question comment posted (AD to pin), custom thumbnail set.
- #4 What is phishing? (reel, basic concept). AD Dec 14: "Post today's cyber 101". reels/2026-12-14/c101_04_what_is_phishing(_yt).mp4, covers reels/2026-12-14/covers/, caption + fact-check + legal check cyber101/2026-12-14-phishing/caption.md, code pipeline/render_c101_04.py, covers_c101_04.py. RENDERED and approved. Instagram post FAILED Dec 14 05:31 UTC: POST /media returns 500 "unknown error" (OAuthException code 1) even with a plain test caption and no cover; reads work, so it's on Meta's side. Nothing was published. Retry 06:06 UTC Dec 14 failed the same way (500 on POST /media). Stopped retrying. AD: "Post it" (Dec 14 15:30 UTC): API worked again. Instagram POSTED Dec 14 ~15:31 UTC with cover_url: https://www.instagram.com/reel/Dg7x8j1KBsI/ . Question comment posted, AD to pin, AD to turn on the AI label.
  [x] YouTube POSTED Dec 15 08:31 UTC: https://youtube.com/shorts/oR_y3qTph24 (containsSyntheticMedia true, question comment posted (AD to pin), thumbnail set). About 1,700 quota units used; the rest of today's quota is free for the Shorts backlog (Dec 14 batches 34 to 39, Dec 15 batch 40 to 42).

- #5 What is two-factor authentication? FIRST CYBER 101 IN THE PREMIUM 3D STYLE (new set double_lock: vault door, stolen key bounces off lock 2). AD Dec 15: "post 1 more cyber 101 video now". Caption, fact-check, legal check: cyber101/2026-12-15-2fa/caption.md. Code pipeline/premium/stories_c101_05.py, cover pipeline/covers_c101_05.py. Instagram POSTED Dec 15 18:42 UTC: https://www.instagram.com/reel/Dg-scGfhEwb/ (cover_url, question comment posted, AD to pin and set the AI label).
  [ ] YouTube: add to the Shorts backlog (reels/2026-12-15/c101_05_what_is_2fa_yt.mp4, thumbnail covers/c101_05_what_is_2fa_yt.jpg).
- Dec 15: AD locked the premium 3D look as the house style for all reels incl. Cyber 101 ("keep it different and relevant for each topic... every new chat follows same style"). Style guide: pipeline/premium/STYLE.md, summary in CLAUDE.md. Engine fix: fonts load before sets draw canvas textures.

## 2026-12-11, fourth batch (chat) (captions: captions/2026-12-11-batch4.md, code: pipeline/render_dec11d.py, covers_dec11d.py, srcline_dec11d.py)

AD: "These three reels got good views looks like timing n topics were good. Let's post 3 more right now. You already know everything" (go-ahead to post).

Status: Instagram POSTED (raw.githubusercontent.com URLs, custom covers, question comments posted, AD to pin):
- Changi: https://www.instagram.com/reel/Dgz1iRITWri/
- I4C APK bust: https://www.instagram.com/reel/Dgz1ifRBbxX/
- AI voice clone: https://www.instagram.com/reel/Dgz1m-ZBqvx/
[x] YouTube POSTED 08:12 UTC Dec 12, all complete (AI label, comment, thumbnail): Changi https://youtu.be/2NpA7TWraJ0 , I4C APK https://youtu.be/dMyp74hZTpw , AI voice clone https://youtu.be/7SnBoI3BFwA . AD to pin comments.
- 21_changi_passport_data_stolen: CAG confirmed ~1.7M passengers' booking + passport data stolen from a cloud environment (detected Dec 6).
- 22_i4c_apk_fraud_bust_49_arrested: MHA/I4C, 49 arrested (alleged), 8 states, fake govt APKs, 26,268 complaints, ~Rs 133 crore. Not a repeat of Dec 10 reel 13 (that was the AI-agent bank fraud advisory).
- 23_ai_voice_clone_scam_ludhiana: PTI, 70-year-old woman lost ~Rs 18.5 lakh to a cloned voice of her US-based son. Victim NOT named (private individual).
Legal check: all PASS (see captions file). Mixkit was rate-limiting (HTTP 429), so only already-verified Free clips were reused (1787, 4915, 42123). Changi cover background is our own drawing (pipeline/out4/changi_bg.png, not committed).
Note: "✓" glyph is missing from the Space Grotesk font (batch 3 Bunnings card showed a box). Draw check marks with lines instead.

## 2026-12-11, third batch (chat) (captions: captions/2026-12-11-batch3.md, code: pipeline/render_dec11c.py, pipeline/fx.py, covers_dec11c.py, srcline_dec11c.py)

Status: POSTED on Instagram and YouTube (AD: "Yes let's post the ones which you have already created").

| Story | Instagram | YouTube |
|---|---|---|
| US Cyber Command reportedly breached | https://www.instagram.com/reel/DgztHEQhDh_/ | https://youtu.be/k_2YPYQLqDE |
| Australia's week of cyberattacks | https://www.instagram.com/reel/DgztEJyPidm/ | https://youtu.be/RsIKFeeop64 |
| FortiManager exploited | https://www.instagram.com/reel/Dgzs__xt5Lc/ | https://youtu.be/EVczEQ32GzE |

IG: custom covers, question comments posted, AD to pin. Video URLs were raw.githubusercontent.com because Pages did not deploy the new mp4s (see Open item on Pages size).
YT quota ran out mid-way. Done: all 3 uploaded, thumbnails on k_2YPYQLqDE and RsIKFeeop64, AI label on RsIKFeeop64 and EVczEQ32GzE, comments on k_2YPYQLqDE and RsIKFeeop64. [x] Finished 08:06 UTC Dec 12: AI label on k_2YPYQLqDE, comment and thumbnail on EVczEQ32GzE. All 3 batch 3 Shorts complete.
- 18_us_cyber_command_breach_reported: NBC (via sources) says 2 internal USCYBERCOM networks breached. Labelled "reportedly", Pentagon statement included, cover "HACKED?" + "REPORTED · NOT CONFIRMED".
- 19_australia_cyberattack_wave: Woolworths (~14M records, online shut after 2nd attack), Bunnings 70k, David Jones, RAB, Adina. Empty-shelves cause left out.
- 20_fortimanager_exploited: CVE-2026-147577 (9.6), exploited per Fortinet FG-IR-26-290, CISA KEV Dec 10, fixed 7.6.9 / 8.0.3.
Motion upgrade (fx.py): drifting network backdrop with packets, kinetic text (overshoot, fade, RGB split), radar sweeps, dot-matrix Australia map with pulsing pins, crack lines, count-ups, 2 B-roll shots per reel. Source line moved to y=1395 (under captions): at y=132 it clipped the top tags.
NEW RULE (AD, Dec 11): legal check for every topic, see CLAUDE.md "Legal check". All 3 pass (see captions file).
Mixkit licences checked: Free 42112, 50737, 42088, 41646, 42123, 993. Restricted: 8764, 5410, 23215, 24033, 25438, 14991, 9085, 23282, 23158, 22760, 46633, 31086, 15914, 6749, 22293.

## 2026-12-11, second batch (chat) (captions: captions/2026-12-11-sim-binding.md, code: pipeline/render_dec11b.py, srcline_dec11b.py, covers_dec11b.py)

Status: Instagram POSTED Dec 11, 02:59 UTC (AD: "Post it"), custom cover via cover_url: https://www.instagram.com/reel/Dgytd7BsNEc/ . Question comment posted, AD to pin. YouTube POSTED Dec 11, 11:51 UTC: https://youtube.com/shorts/FPTxObwtPkQ (status PUT with containsSyntheticMedia true, question comment posted, custom thumbnail set). AD to pin both comments. Legal check line added to captions/2026-12-11-sim-binding.md.
- Hashtags tuned for reach: #whatsapp #simbinding #whatsappupdate #telegram #DoT #india #technews #cybersecurity #cybernews

- 17_india_sim_binding_softened (IG 42.3 s, YT 42.9 s): DoT/PIB Dec 10 graded SIM-binding transition for users existing on Dec 31. Transcript checked against script. On-screen source line burned in. Cover + YT thumbnail in reels/2026-12-11/covers/.
- Wording choice: follows PIB ("graded, non-intrusive approach", SIM binding still to be implemented) rather than Reuters' "dropped". Web logout rules left out (status unclear).

## 2026-12-11 (chat) (captions: captions/2026-12-11.md, code: pipeline/render_dec11.py, covers: pipeline/covers_dec11.py)

Status: Instagram POSTED (AD: "Post them"), with dedicated covers via cover_url. YouTube NOT yet uploaded.

| Story | Instagram | YouTube |
|---|---|---|
| Nestle confirms cyberattack | https://www.instagram.com/reel/DgyB0MVBQzi/ | https://youtu.be/WYefqZIlku0 |
| FBI jobs portal hack, 100,000+ exposed | https://www.instagram.com/reel/DgyB0hhBbhx/ | https://youtu.be/nRDpE-XQ_EU |
| "Quantum upgrade" crypto scam | https://www.instagram.com/reel/DgyB0dIOUBN/ | https://youtu.be/yfl9dxWLPKE |

Question comments posted on all three. AD: pin them (APIs can't pin).
YouTube Shorts uploaded Dec 10 ~20:45 UTC (AD: "Post now"). Quota ran out partway through the follow-up calls. Retry after the reset at 08:00 UTC Dec 11:
- [x] WYefqZIlku0 (Nestle): AI label set, thumbnail set. [x] question comment posted 08:05 UTC Dec 11: "Have you got any \"Nestlé\" or \"Nespresso\" emails this week? 👇"
- [x] nRDpE-XQ_EU (FBI): AI label, comment, thumbnail all done.
- [x] yfl9dxWLPKE (Quantum scam): AI label, comment and thumbnail done at 20:45 UTC Dec 10 (quota had a little room left).
- [ ] Dec 10 Shorts (HashiCorp, NemesIIS, India I4C) still not on YouTube.

AD asked for three more right away after good views on Dec 10.

**Branding fix (AD, Dec 11: "our YouTube channel is ad.cybersec"):** YouTube versions were showing the Instagram name "AD · CYBER NEWS" in the header. Now `render3.BRAND` is "AD · CYBERSEC" when PLATFORM=yt, `render_yt.BRAND` is "AD · CYBERSEC", and YouTube thumbnails say "@AD.CYBERSEC". Smart TV long video re-rendered with the new header. New 1280x720 thumbnails for the 3 Dec 11 Shorts are on Pages (covers/*_yt.jpg). [x] Re-applied with YOUTUBE_UPDATE_THUMBNAIL Dec 11 08:17 UTC (WYefqZIlku0, nRDpE-XQ_EU, yfl9dxWLPKE). The Dec 11 Shorts videos themselves keep the old header (can't replace an uploaded video).

Stories (URLs https://ad-cloud-sec.github.io/cybernewsreels/reels/2026-12-11/<slug>.mp4, covers in covers/<slug>.jpg and <slug>_yt.jpg):
- 14_nestle_confirms_cyberattack: Nestle confirmed Dec 10. Emperador ($80M, 51 GB) and The Cabal (987,400 records) shown as claims.
- 15_fbi_jobs_portal_hack_100k: FBI told Congress 100,000+ exposed (Raskin letter Dec 9/10). Kept neutral, no cover-up allegations.
- 16_quantum_upgrade_crypto_scam: Binance (Dec 5) and Upbit (Dec 10) cold-wallet moves, scam warnings.

Checked Mixkit licenses: Free 41121, 1787, 4985, 40677 (last two not used). Restricted (do not use): 11800, 38731, 46991, 47798, 30687, 31350, 46992, 47795, 47790, 38787 (all the bitcoin clips).
Fix in render_dec11: k.hacker/k.server take a pixel size (render_dec10 n_req passed 1.0, so its hacker was a dot).
Kokoro says "Upbit" as "a bit": write "Up bit" in `say`.
On-screen source line added under the header for all 6 videos (AD: "make sure we add source"), via pipeline/srcline_dec11.py. Sources are also in every caption. AD kept the FBI cover as is.
Rejected for this batch: FortiManager CVE-2026-147577 and Cisco ESG zero-day (admin only), Windows Bluetooth bug (not security), ChatGPT outage (not security).

## 2026-12-10 (chat, TAKEN OVER at 06:0x UTC by a second chat session on AD's instruction "do whatever you need, post these now"; if you are the first session, STOP and do not post) captions: captions/2026-12-10.md, code: pipeline/render_dec10.py

FIRST SESSION STOPPED at ~06:25 UTC after seeing the takeover note: it posted nothing to Instagram or YouTube for Dec 10, deleted its scheduled YouTube follow-up, and only re-encoded reels/2026-12-10/*.mp4 to about 7 to 8 MB (6 Mbps, same content; the first push was 50 to 57 MB because of the film grain). Renderer now caps bitrate (crf 21, maxrate 6M). The Dec 9 YouTube fixes (AI label on dvck_1bgK7A and UstXwbeSaFo, WhatsApp comment) are still open for whichever session owns posting.

Original status: RENDERING in the chat session. AD approved posting ("Good let's post these"). Instagram posts as soon as renders pass QA. YouTube waits for the quota reset at 08:00 UTC (1:30 PM IST); chat has a follow-up scheduled to upload the Shorts then, plus the Dec 9 fixes (AI label on dvck_1bgK7A and UstXwbeSaFo, WhatsApp comment).

Stories: 11 HashiCorp breach (CI bot compromise Dec 5, HCP Terraform suspended Dec 9), 12 NemesIIS CVE-2026-142748 exploited a day after the patch, 13 India I4C warning on AI-agent bank fraud (+ Haryana Rs 100.86 crore).

Animation upgrade (render4.py): B-roll gets a Ken Burns push-in and a crop position (`broll_x`), glitch transitions replace the white flash, and every frame gets a vignette and light film grain. The B-roll code lost in the Dec 9 merge was recovered from a dangling stash.

### 2026-12-10 Instagram POSTED (06:12 UTC, approved by AD: "post these now")
- 11 HashiCorp: https://www.instagram.com/reel/Dgwer31CjOw/ (question comment posted)
- 12 NemesIIS: https://www.instagram.com/reel/DgwesQXhM5p/ (question comment posted)
- 13 India I4C: https://www.instagram.com/reel/DgwesrLIDu-/ (question comment posted)
- YouTube Dec 10 Shorts: NOT yet uploaded, waiting for quota reset at 08:00 UTC. Status of the batch: Instagram done, YouTube pending.
- AD: pin the 3 Instagram question comments (APIs can't pin).

## 2026-12-09 FINAL (chat): animated style + Free-License Mixkit B-roll (captions: captions/2026-12-09.md, code: pipeline/render_dec09_broll.py)

Status: POSTED Dec 9, 18:55 UTC (AD said "Post em"), Instagram and YouTube. Pinned-comment questions posted as comments, AD must pin them (the APIs can't).

YouTube quota ran out mid-run (about 18:56 UTC). The three Shorts are public, but these steps FAILED and must be retried after the quota resets (midnight Pacific, 08:00 UTC Dec 10):
- [ ] PUT videos?part=status with containsSyntheticMedia true (full body as in CLAUDE.md step 3) on dvck_1bgK7A (WhatsApp) and UstXwbeSaFo (Patch). Chaos DNG_Lrj3eXg was set OK. Until then those two lack the YouTube AI label (caption has the AI voiceover line).
- [ ] Post the WhatsApp question comment on dvck_1bgK7A: "Did Scam Alert show up in your settings yet? Android or iPhone? 👇"

| Story | Instagram | YouTube |
|---|---|---|
| WhatsApp Scam Alert | https://www.instagram.com/reel/DgvRReKhHsp/ | https://youtu.be/dvck_1bgK7A |
| Chaos ransomware takedown | https://www.instagram.com/reel/DgvRUpdALTi/ | https://youtu.be/DNG_Lrj3eXg |
| Patch Tuesday, 2 exploited zero-days | https://www.instagram.com/reel/DgvRRk0SWAi/ | https://youtu.be/UstXwbeSaFo |


Voice Kokoro am_liam.

These replace the laptop renders for two reasons. First, 9 of the 18 clips in pipeline/stock/clips.json are Mixkit RESTRICTED License (47491, 23219, 47050, 23282, 14669, 49247, 26778, 19653, 31536), so they can't go on a monetized channel. Second, the laptop's WhatsApp caption called Scam Alert a limited beta, but WhatsApp began the rollout on Dec 8 (MacRumors, GBHackers, Trusted Reviews), with a Mumbai launch alongside SEBI. The laptop files are kept as reels/2026-12-09/*_laptop_RESTRICTED_do_not_post.mp4 and captions/2026-12-09-laptop-outdated.md. To keep the laptop's full stock-footage style, clips.json has to be rebuilt from Free clips only.

Stock clips used (all Free, logged in licenses.md): 4915, 31378, 4290, 50742.

## 2026-12-09 laptop version, SUPERSEDED (see above) (captions: captions/2026-12-09.md, code: pipeline/render_dec09.py, pipeline/stock/)

Status: RENDERED and on Pages (IG and YT versions), captions and fact-check written. WAITING for AD's approval. NOT posted.

Style decision (AD confirmed Dec 9): stock footage plus big word-highlight captions, voice Kokoro am_liam (free, Apache 2.0). Renderer: pipeline/stock/stock.py, clip map in pipeline/stock/clips.json (Mixkit clip ids, files downloaded to /tmp/stock, not committed; Mixkit licence is free commercial use). Run: KOKORO_VOICE=am_liam PLATFORM=ig|yt python3 stock/stock.py wa|chaos|patch. The earlier HTML "premium motion" engine (pipeline/motion/) is dropped: AD said it looks AI-made. AD will not use his own face or voice for now. ElevenLabs not used (AD will not pay, free tier has no commercial licence).

Stories (URLs: https://ad-cloud-sec.github.io/cybernewsreels/reels/2026-12-09/<file>):
- 08_whatsapp_scam_alert(.mp4, _yt.mp4): Scam Alert is optional and off by default. Coverage dates from Jun to Aug 2026 (limited beta), so not same-day news.
- 09_chaos_ransomware_takedown: German LKA/ZCN seized Chaos leak sites. Ukraine arrests were in November, video says "Earlier".
- 10_patch_tuesday_two_zero_days: Exchange CVE-2026-145693 (mitigation only per several reports) and Azure API Management CVE-2026-139934 (fixed service side, rotate secrets).

Exchange patch status still NOT checked directly against MSRC, NVD or CISA KEV from this environment.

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

- 2026-12-10 AD feedback: covers on all posts so far are poor. New cover rule added to CLAUDE.md (dedicated cover images, cover_url, YouTube thumbnails). Applies from the next batch. Open item: retrofit YouTube thumbnails on existing Shorts if AD wants.

### 2026-12-10 08:10 UTC Dec 9 YouTube fixes DONE
- [x] containsSyntheticMedia true set (full status body) on dvck_1bgK7A and UstXwbeSaFo, confirmed in the PUT responses.
- [x] WhatsApp question comment posted on dvck_1bgK7A. AD: pin it.
- [ ] Dec 10 Shorts (HashiCorp, NemesIIS, India I4C) still to upload to YouTube. Quota has reset. Waiting on dedicated thumbnails per the new cover rule.
