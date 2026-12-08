# Story specs. "say" = voiceover text, "caps" = on-screen caption chunks
# (*word* = yellow highlight), "card" = visual for the segment.

import platform_cfg as PF
BRAND = "AD · CYBER NEWS"

OUTRO = {
    "say": PF.OUTRO_SAY,
    "caps": PF.OUTRO_CAPS,
    "card": {"type": "outro"},
}

STORIES = [
    {
        "slug": "01_wp_rocket_rce",
        "segments": [
            {
                "say": "Hackers are hijacking WordPress sites through WP Rocket, a caching plugin used on over five million websites.",
                "caps": ["HACKERS ARE *HIJACKING*", "WORDPRESS SITES", "THROUGH *WP ROCKET*", "ON *5 MILLION+* SITES"],
                "card": {"type": "title", "pill": "ACTIVE EXPLOIT", "big": "WP ROCKET", "sub": ["WORDPRESS SITES", "HIJACKED"]},
            },
            {
                "say": "The bug scores nine point eight out of ten. No login needed.",
                "caps": ["CVSS *9.8* CRITICAL", "*NO LOGIN* NEEDED"],
                "card": {"type": "cve", "pill": "SECURITY FLAW", "id": "CVE-2026-125812", "label": "UNAUTHENTICATED RCE", "score": "9.8"},
            },
            {
                "say": "Here's how it works. One crafted request hits the plugin. WP Rocket writes a P H P file to the server. The attacker opens that file, and their code runs.",
                "caps": ["HERE'S HOW IT *WORKS*", "ONE *CRAFTED* REQUEST", "PLUGIN WRITES *PHP*", "ATTACKER *OPENS IT*", "THEIR *CODE RUNS*"],
                "card": {"type": "flow", "title": "HOW THE ATTACK WORKS", "nodes": {
                    "atk": {"xy": (270, 400), "icon": "attacker", "label": "ATTACKER", "sub": "no login"},
                    "site": {"xy": (810, 400), "icon": "site", "label": "WORDPRESS SITE", "sub": "WP Rocket < 3.24.2"},
                    "file": {"xy": (810, 760), "icon": "file", "label": "wp-media-*.php", "sub": "dropped on server"},
                    "run": {"xy": (270, 760), "icon": "shell", "label": "CODE RUNS", "sub": "site takeover"},
                }, "steps": [
                    ("atk", "site", "Crafted request hits WP Rocket"),
                    ("site", "file", "Plugin writes a PHP file"),
                    ("atk", "file", "Attacker opens that file"),
                    ("file", "run", "Their PHP code executes"),
                ]},
            },
            {
                "say": "The fix shipped November nineteenth. Attacks started six days later.",
                "caps": ["FIX SHIPPED *NOV 19*", "ATTACKS *6 DAYS* LATER"],
                "card": {"type": "timeline", "nodes": [("NOV 4", "Bug reported"), ("NOV 19", "3.24.2 fix"), ("NOV 25", "Attacks begin")]},
            },
            {
                "say": "You're exposed if lazy load for C S S backgrounds, or locally hosted fonts, is turned on.",
                "caps": ["*LAZYLOAD* CSS BACKGROUNDS", "OR *LOCAL FONTS*", "TURNED *ON*"],
                "card": {"type": "checklist", "title": "AT RISK IF ENABLED", "items": [
                    ("warn", "LazyLoad for CSS backgrounds"),
                    ("warn", "Host fonts locally"),
                    ("warn", "Any version below 3.24.2"),
                ]},
            },
            {
                "say": "Update to three point twenty four point two. Then hunt for stray wp media P H P files. Patching won't remove them.",
                "caps": ["UPDATE TO *3.24.2*", "HUNT FOR *WP-MEDIA* FILES", "PATCHING *WON'T*", "CLEAN THEM UP"],
                "card": {"type": "stamp", "stamp": "PATCH NOW", "sub": "UPDATE TO 3.24.2"},
            },
            OUTRO,
        ],
        "caption": (
            "Hackers are hijacking WordPress sites through WP Rocket 🚨\n\n"
            "CVE-2026-125812 (CVSS 9.8) lets attackers with no login drop and run PHP on your server. "
            "The fix (3.24.2) shipped Nov 19, attacks started Nov 25.\n\n"
            "Exposed if LazyLoad for CSS background images or Host Fonts Locally is on.\n\n"
            "✅ Update to 3.24.2\n"
            "✅ Check wp-content for unexpected wp-media-*.php files, the patch won't remove them\n\n"
            "Source: Patchstack advisory\n\n"
            "Follow @ad.cybernews for cyber news, explained every day 🔐\n\n"
            "#cybersecurity #wordpress #wprocket #infosec #cve #vulnerability #websecurity #hacking #patchnow #threatintel"
        ),
    },
    {
        "slug": "02_ai_isp_hack_13_minutes",
        "segments": [
            {
                "say": "Hackers backdoored three servers at an internet provider in just thirteen minutes, with help from A I.",
                "caps": ["*3 SERVERS* BACKDOORED", "IN JUST *13 MINUTES*", "WITH HELP FROM *AI*"],
                "card": {"type": "title", "pill": "AI-ASSISTED ATTACK", "big": "13 MINUTES", "sub": ["ISP SERVERS", "BACKDOORED"]},
            },
            {
                "say": "Microsoft linked it to an attacker-controlled copy of CyberStrike A I, a pen testing platform.",
                "caps": ["MICROSOFT LINKED IT", "TO *CYBERSTRIKEAI*", "A *PENTEST* PLATFORM"],
                "card": {"type": "advisory", "header": "MICROSOFT THREAT INTEL", "rows": [
                    ("TARGET", "Unnamed ISP"), ("TOOLING", "CyberStrikeAI"), ("PAYLOAD", "PHP web shells")]},
            },
            {
                "say": "Seven minutes after the first command, it was pulling subscriber records. Names, phone numbers, addresses.",
                "caps": ["*7 MINUTES* IN", "SUBSCRIBER *DATA* PULLED", "NAMES, *PHONES*,", "ADDRESSES"],
                "card": {"type": "timeline", "nodes": [("T+0", "First command"), ("T+7 MIN", "Subscriber data"), ("T+13 MIN", "3 servers shelled")]},
            },
            {
                "say": "Here's the path. It probed a custom P H P app on a Linux server and recovered database access. Then it planted web shells on three peer servers, and when outbound traffic was blocked, it built an internal relay.",
                "caps": ["HERE'S THE *PATH*", "PROBED A *PHP APP*", "GOT *DATABASE* ACCESS", "SHELLS ON *3 SERVERS*", "OUTBOUND *BLOCKED*?", "BUILT A *RELAY*"],
                "card": {"type": "flow", "title": "HOW THE INTRUSION RAN", "nodes": {
                    "ai": {"xy": (270, 380), "icon": "ai", "label": "AI CONSOLE", "sub": "attacker-run"},
                    "app": {"xy": (810, 380), "icon": "server", "label": "PHP WEB APP", "sub": "Linux server"},
                    "db": {"xy": (810, 660), "icon": "db", "label": "SUBSCRIBER DB", "sub": "records queried"},
                    "peers": {"xy": (270, 660), "icon": "shell", "label": "3 PEER SERVERS", "sub": "PHP web shells"},
                    "relay": {"xy": (540, 900), "icon": "relay", "label": "INTERNAL RELAY", "sub": "outbound blocked"},
                }, "steps": [
                    ("ai", "app", "Recon on a custom PHP app"),
                    ("app", "db", "Database access recovered"),
                    ("app", "peers", "Web shells on 3 peer servers"),
                    ("peers", "relay", "Relay built around the block"),
                ]},
            },
            {
                "say": "Microsoft saw seven more intrusions with the same rapid pattern, against government, telecom, payment and rail targets.",
                "caps": ["*7 MORE* INTRUSIONS", "SAME *RAPID* PATTERN", "GOVT, *TELECOM*,", "PAYMENTS, *RAIL*"],
                "card": {"type": "stat", "big": "+7", "label": "MORE HIGH-TEMPO INTRUSIONS", "sub": "Government · Telecom · Payments · Rail"},
            },
            {
                "say": "Defenders now have minutes, not days. Watch your web servers for new P H P files.",
                "caps": ["MINUTES, *NOT DAYS*", "WATCH FOR *NEW PHP*", "ON WEB SERVERS"],
                "card": {"type": "stamp", "stamp": "HUNT FASTER", "sub": "ALERT ON NEW WEB SHELLS"},
            },
            OUTRO,
        ],
        "caption": (
            "3 ISP servers backdoored in 13 minutes, with AI in the loop 🤖\n\n"
            "Microsoft Threat Intelligence tied the intrusion to an attacker-controlled CyberStrikeAI instance, an AI pentest platform. "
            "Subscriber records (names, phones, addresses) were queried ~7 minutes after the first command. "
            "When outbound traffic failed, the attacker built an internal relay within minutes.\n\n"
            "Microsoft says AI assisted parts of the operation, it wasn't fully autonomous. It also saw 7 more intrusions with the same high-tempo pattern.\n\n"
            "Source: Microsoft Threat Intelligence via The Hacker News\n\n"
            "Follow @ad.cybernews for cyber news, explained every day 🔐\n\n"
            "#cybersecurity #ai #aisecurity #infosec #threatintel #microsoft #hacking #isp #webshell #blueteam"
        ),
    },
    {
        "slug": "03_foxconn_breach_15m_ransom",
        "segments": [
            {
                "say": "Foxconn, Apple's biggest iPhone assembler, just confirmed hackers got into its servers.",
                "caps": ["*FOXCONN* CONFIRMS", "HACKERS GOT INTO", "ITS *SERVERS*"],
                "card": {"type": "title", "pill": "DATA BREACH", "big": "FOXCONN", "sub": ["$15M RANSOM", "DEMAND"]},
            },
            {
                "say": "A group called WhiteArmor claims it stole over thirty thousand files, including two hundred thousand job applicant I D records.",
                "caps": ["*WHITEARMOR* CLAIMS", "*30,120* FILES", "*205K* APPLICANT", "ID RECORDS"],
                "card": {"type": "advisory", "header": "WHITEARMOR CLAIMS", "rows": [
                    ("FILES", "30,120"), ("APPLICANT IDs", "205,512"), ("FACTORY PASSES", "236,580")]},
            },
            {
                "say": "The demand: fifteen million dollars in Bitcoin. About one hundred thirty nine crore rupees.",
                "caps": ["*$15 MILLION*", "IN BITCOIN", "ABOUT *₹139 CRORE*"],
                "card": {"type": "stat", "big": "$15M", "label": "RANSOM IN BITCOIN", "sub": "≈ ₹139 crore"},
            },
            {
                "say": "How it played out. Foxconn hasn't said how they got in. WhiteArmor says it took files, listed Foxconn on its leak site on November twenty ninth, and set a leak deadline of December nineteenth.",
                "caps": ["HOW IT *PLAYED OUT*", "ENTRY: *NOT DISCLOSED*", "FILES *TAKEN*", "LISTED *NOV 29*", "DEADLINE *DEC 19*"],
                "card": {"type": "flow", "title": "HOW IT PLAYED OUT", "nodes": {
                    "entry": {"xy": (270, 380), "icon": "unknown", "label": "ENTRY POINT", "sub": "not disclosed"},
                    "srv": {"xy": (810, 380), "icon": "server", "label": "FOXCONN SERVERS", "sub": "breach confirmed"},
                    "data": {"xy": (810, 660), "icon": "file", "label": "30,120 FILES", "sub": "claimed stolen"},
                    "leak": {"xy": (270, 660), "icon": "leak", "label": "LEAK SITE", "sub": "listed Nov 29"},
                    "pay": {"xy": (540, 900), "icon": "money", "label": "$15M DEMAND", "sub": "deadline Dec 19"},
                }, "steps": [
                    ("entry", "srv", "Attackers get in (method unknown)"),
                    ("srv", "data", "Data taken, per WhiteArmor"),
                    ("data", "leak", "Foxconn listed on Nov 29"),
                    ("leak", "pay", "Pay $15M or leak on Dec 19"),
                ]},
            },
            {
                "say": "Foxconn says it patched the flaws, saw no encryption, and hasn't verified what was taken.",
                "caps": ["*PATCHED* THE FLAWS", "*NO* ENCRYPTION", "CLAIMS *NOT VERIFIED*"],
                "card": {"type": "checklist", "title": "FOXCONN'S STATEMENT", "items": [
                    ("ok", "Servers secured, flaws patched"),
                    ("ok", "No ransomware encryption"),
                    ("warn", "Stolen data not verified"),
                ]},
            },
            {
                "say": "Manufacturing was the most targeted sector in November, with one hundred ninety eight attacks.",
                "caps": ["MANUFACTURING", "*MOST TARGETED*", "*198* ATTACKS", "IN NOVEMBER"],
                "card": {"type": "stat", "big": "198", "label": "MANUFACTURING ATTACKS", "sub": "November 2026 · Comparitech"},
            },
            OUTRO,
        ],
        "caption": (
            "Foxconn confirms a breach, hackers want $15M (≈ ₹139 crore) in Bitcoin 💰\n\n"
            "WhiteArmor claims 30,120 files, including 205,512 job-applicant ID records and 236,580 factory pass records. "
            "Leak deadline: Dec 19.\n\n"
            "Foxconn says it secured the servers, patched the flaws and saw no encryption, but hasn't verified the stolen data claims.\n\n"
            "Manufacturing was the most targeted sector in November (198 incidents, Comparitech).\n\n"
            "Source: Cyber Security News\n\n"
            "Follow @ad.cybernews for cyber news, explained every day 🔐\n\n"
            "#cybersecurity #foxconn #databreach #ransomware #infosec #apple #cybernews #threatintel #hacking #privacy"
        ),
    },
]
