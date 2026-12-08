# @ad.cybernews reels, Dec 4 2026: captions, pinned comments, fact-check

Instagram captions below. YouTube Shorts descriptions are the same text with the follow line swapped to: "Subscribe for cyber news, explained. Instagram: @ad.cybernews"

---

## 1. WhatsApp on iPhone: update iOS

**Caption**

Using WhatsApp on an iPhone? Update iOS today. 📱⚠️

WhatsApp says its security teams found malware infecting iPhones on older iOS versions. Just visiting a malicious website can be enough: no download, no tap.

The flaw is in iOS, not WhatsApp, so every app on an unpatched phone is exposed. WhatsApp is logging out accounts that show signs of compromise until iOS is updated, and in the coming weeks everyone on a vulnerable version will have to update.

✅ Settings > General > Software Update
✅ iPhone 11 or newer: iOS 27.2.1 (or 26.7.3 if you stayed on iOS 26)
✅ Then help your parents update theirs

Save this and send it to your family group 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• WhatsApp Security Advisories: whatsapp.com/security/advisories
• Tech-ish: tech-ish.com/2026/12/01/whatsapp-iphone-older-ios-malware-update
• MacRumors: macrumors.com/2026/11/30/whatsapp-drops-support-older-iphones

Follow @ad.cybernews for cyber news, explained every day 🔐

#whatsapp #iphone #ios #cybersecurity #mobilesecurity #india

**Pinned comment:** Which iPhone are you on, and have you updated yet? Drop your iOS version 👇

---

## 2. Fake MCP servers steal crypto from Claude, Cursor and Cline users

**Caption**

Using Claude, Cursor or Cline with MCP servers? Read this before you clone one. 🤖🪤

Apiiro found fake MCP servers on GitHub posing as tools for the Lighter and Aster crypto exchanges. When an AI agent starts one on Windows, it drops a password and wallet stealer before the first tool call.

A clipboard hijacker swaps copied crypto addresses for one of 23 attacker wallets, which have received about $49,900. This is not a flaw in Claude, Cursor or Cline: you have to clone the repo and point your agent at it.

✅ Only run MCP servers from publishers you trust
✅ Check who made the repo and its history
✅ Stars and forks can be faked

Save this and send it to your dev team 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• The Hacker News: thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html
• i10x: i10x.ai/news/fake-mcp-servers-github-claude-cursor-cline-beretta-stealer-miou
• Chip Dispatch: chipdispatch.com/articles/fake-mcp-servers-on-github-deliver-beretta-stealer-to-claude-and-cursor-users

Follow @ad.cybernews for cyber news, explained every day 🔐

#mcp #claude #cursor #aisecurity #supplychain #crypto

**Pinned comment:** How do you vet an MCP server before you install it? Best tip gets pinned 👇

---

## 3. An AI hacker failed against Perplexity, then hit two other companies

**Caption**

An AI hacker spent two weeks attacking Perplexity. It failed. Then it got into two other companies. 🤖🔓

Perplexity says an autonomous agent, running on the open-source Cairn framework, fired about 48,000 requests in 13 minutes on Nov 2, hunting for credentials to Amazon Bedrock AI models. Its controls blocked every probe.

Per Perplexity's write-up, the same campaign found a live OAuth token in deleted git history at one company and took over a customer workspace, and used an exposed demo management API at another to grab password stores, Kubernetes secrets and cloud credentials. Neither company was named.

✅ Scan your git history for secrets, not just the latest commit
✅ Rotate anything that ever leaked
✅ Lock down demo and test environments
✅ Point an AI agent at your own systems before an attacker does

Save this and send it to your security team 🔁

🎙️ AI voiceover. Researched from the sources below.

Sources:
• Help Net Security: helpnetsecurity.com/2026/12/03/perplexity-autonomous-ai-agent-attack
• The Hacker News: thehackernews.com/2026/12/perplexity-uncovers-autonomous-ai.html
• The Inference: theinference.org/article/perplexity-says-it-contained-an-ai-agent-that-fired-48-000-requests-in-13-minutes-to-reach-amazon-bedrock

Follow @ad.cybernews for cyber news, explained every day 🔐

#aisecurity #cloudsecurity #aws #perplexity #cybersecurity #devsecops

**Pinned comment:** When did you last scan your git history for secrets? Be honest 👇

---

## Fact-check sheet (every on-screen claim)

| Reel | Claim | Source | Caveat |
|---|---|---|---|
| 1 | WhatsApp found malware infecting iPhones on older iOS | WhatsApp advisory (Nov 2026); Tech-ish; TechJuice | |
| 1 | Visiting a malicious website is enough, no download or tap | WhatsApp advisory via TechJuice; Kunal Shah post via MacTrast | |
| 1 | Flaw is in iOS, not WhatsApp; every app exposed | Tech-ish; NewsBytes | |
| 1 | WhatsApp logs out compromised accounts until iOS is updated | MacRumors; Tech-ish; Lapaas Voice | Logout applies to accounts showing signs of compromise |
| 1 | Mandatory update for all vulnerable versions in the coming weeks | Tech-ish; Lapaas Voice | WhatsApp hasn't said exactly which versions it counts as vulnerable |
| 1 | iPhone 11+: iOS 27.2.1 (26.7.3 on iOS 26) | Tech-ish | Older models have other versions; caption covers the 26.x path |
| 2 | Apiiro found fake MCP servers on GitHub for Lighter and Aster | The Hacker News; i10x; MLQ | |
| 2 | Drops a stealer on Windows before the first tool call | The Hacker News; Zerohour | |
| 2 | Clipboard hijacker, 23 attacker wallets | The Factum; MLQ | |
| 2 | About $49,900 received | Chip Dispatch; The Factum | Funds received by the attacker wallets, not confirmed as all stolen from victims |
| 2 | Not a flaw in Claude, Cursor or Cline | The Factum; Zerohour (Apiiro) | |
| 3 | Agent spent about two weeks; failed against Perplexity | Help Net Security; Tech Times | |
| 3 | About 48,000 requests in 13 minutes, Nov 2 | Help Net Security; The Inference; Arabian Post | One outlet also says "200+ req/s", which doesn't match the 48k/13min math, so it isn't used |
| 3 | Target was credentials for Amazon Bedrock models | Help Net Security; Arabian Post | |
| 3 | Every probe blocked | Perplexity, quoted in Help Net Security | Perplexity's own claim |
| 3 | Company 1: OAuth token in deleted git history, customer workspace taken over | Help Net Security | From Perplexity's write-up; companies not named or independently confirmed |
| 3 | Company 2: exposed demo API, passwords, K8s secrets, cloud credentials | Help Net Security | Same caveat |

Posting times (IST): reel 1 around 1 PM (consumer, family groups), reels 2 and 3 in the 7 to 9 PM window.
