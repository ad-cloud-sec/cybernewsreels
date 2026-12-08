# @ad.cybernews reels, Dec 8 2026: captions, pinned comments, fact-check

Instagram captions below. YouTube descriptions use the same text with the follow line swapped to "Subscribe for cyber news, explained. Instagram: @ad.cybernews" and ">" replaced by "→".

---

## 1. Chrome will distrust P-256 certificate authorities on March 15, 2027

**Caption**

Run a website? From March 15, 2027, Chrome may show your visitors a full-page warning. 🔐⚠️

Google says Chrome will stop trusting certificate authority keys that use ECDSA P-256. Any site whose certificate chain runs through one of those CAs gets a full-page interstitial. Microsoft set the same date for Edge.

Google didn't give a reason. Days later, OpenAI and Anthropic confirmed their unreleased AI models found weaknesses in cryptography securing the internet, without naming the algorithms. It's not confirmed the two are related.

✅ Check every certificate in your chain, not just your own leaf
✅ If any CA in it uses a P-256 key, get a replacement chain from your CA or host before March 15
✅ Google also recommends hybrid ML-KEM key agreement (X25519MLKEM768)

Save this and send it to whoever runs your website 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• Google Chrome Security blog: blog.google/security/keeping-https-connections-safe-in-chrome
• BleepingComputer: bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings
• BleepingComputer: bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet
• Anthropic: anthropic.com/news/discovering-cryptographic-weaknesses

Follow @ad.cybernews for cyber news, explained every day 🔐

#chrome #tls #pki #encryption #postquantum #websecurity

**Pinned comment:** Have you checked your site's certificate chain yet? What CA are you on? 👇

---

## 2. Police shut down SEVA, a ransomware laundering service

**Caption**

Police just shut down a service that laundered ransomware money for over a decade. 🚔💸

SEVA had been laundering crypto for criminals since at least 2015. On Dec 1, police in Belgrade arrested its two alleged operators, a man and a woman, both 37. German authorities say its clients included the Conti and Rhysida ransomware gangs and the TrickBot crew.

Investigators froze more than €270 million (about $292M) in assets and seized accounting records and millions of chat messages. German police say those records reveal SEVA's criminal customers.

Ransomware only pays if the money can be cashed out. Cut the pipeline and the business model breaks.

Save this and send it to someone who still thinks crypto crime is untraceable 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• AP via WSOC-TV: wsoctv.com/news/technology/serbian-police/EQZY2FT4LIYZ7FK2VS36EGV42E
• TECHBOOK: techbook.de/shop-pay/payment-services/krypto-geldwaesche-seva
• Blogspan: blogspan.net/bka-seva-geldwaesche-rhysida-conti

Follow @ad.cybernews for cyber news, explained every day 🔐

#ransomware #cybercrime #crypto #lawenforcement #cybersecurity #infosec

**Pinned comment:** Should crypto exchanges be forced to block laundering services faster? 👇

---

## 3. Hisense TV kept tracking with personalised ads off

**Caption**

Own a Hisense smart TV? Turning off personalised ads may not stop the tracking. 📺👀

Researcher Gabriel Werneck tested a UK Hisense TV running VIDAA. With personalised ads off, it kept sending audio fingerprints of what was on screen to ad firm Nexxen, about every 2.7 seconds.

It's not recording your conversations. It fingerprints the sound the TV itself plays, to recognise what you're watching. That runs under a separate consent, "Enhanced Viewing Service", that was switched on at setup.

✅ Settings > Support > Disclaimer and Privacy
✅ Untick "Enhanced Viewing Service"
✅ Recheck after every software update

He tested one model, so others may differ, and Hisense hasn't responded publicly.

Save this and send it to your family 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• Tech-ish: tech-ish.com/2026/11/26/hisense-tv-viewing-data-personalised-ads-off
• GadgetReview: gadgetreview.com/hisense-smart-tv-found-tracking-users-after-ad-toggle-was-off-researcher-finds
• Eastern Herald: easternherald.com/2026/12/06/hisense-tv-sent-viewing-data-to-an-ad-firm-every-2-7-seconds-researcher-says

Follow @ad.cybernews for cyber news, explained every day 🔐

#privacy #smarttv #hisense #tracking #cybersecurity #india

**Pinned comment:** Which TV brand do you have? Want me to cover how to turn off tracking on yours? 👇

---

## Fact-check sheet

| Reel | Claim | Source | Caveat |
|---|---|---|---|
| 1 | Chrome stops trusting ECDSA P-256 CA keys from March 15, 2027 | Google blog (via BleepingComputer, Help Net Security, Neowin) | Google's wording is "intends to" |
| 1 | Full-page warning for sites chaining to a P-256 CA | Google blog quoted by OODA Loop, PBX Science | |
| 1 | Edge same date | ghacks | Single source, caption only |
| 1 | OpenAI and Anthropic confirmed AI found crypto flaws, algorithms not named | BleepingComputer; Anthropic; Calcalist | |
| 1 | Not confirmed the two are related | BleepingComputer; ghacks | |
| 1 | Check every cert in the chain, replace P-256 CA chains | Google blog; hwbusters | |
| 2 | SEVA laundering since at least 2015 | AP (German authorities); Blogspan (BKA) | |
| 2 | Dec 1 arrests in Belgrade, man and woman, both 37 | AP; TECHBOOK | Described as main suspects, so "alleged operators" |
| 2 | Clients: Conti, Rhysida, TrickBot | Blogspan citing authorities | Authorities' claim |
| 2 | €270M+ frozen | AP; TECHBOOK | |
| 2 | Accounting records reveal criminal clients | AP | |
| 2 | Millions of chat messages | TECHBOOK; Blogspan (12 million) | |
| 3 | Audio fingerprints to Nexxen every ~2.7 s with personalised ads off | GadgetReview; Eastern Herald | One UK model, 55U65QEVS |
| 3 | Fingerprints TV audio, not your voice | free-codecs; Tech-ish | |
| 3 | Fix: untick Enhanced Viewing Service | free-codecs; Tech-ish | Menu path may vary by model |
| 3 | No public response from Hisense | Eastern Herald | As of Dec 6 |

Posting times (IST): Hisense around 1 PM, P-256 and SEVA between 7 and 9 PM.
