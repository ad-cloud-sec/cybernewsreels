# Hindi channel: @cybersimplified.hindi
# "say" starts with EDGE: (Microsoft Madhur placeholder) until ElevenLabs Raqib is available.
# On-screen text is Roman Hinglish, voice script is Devanagari Hinglish.

BRAND = "CYBER SIMPLIFIED"
HANDLE = "@cybersimplified.hindi"
OUTRO_SUB = "Cyber khabrein, aasan bhasha mein"

OUTRO = {
    "say": "EDGE:ऐसी ही cyber खबरें आसान भाषा में सुनने के लिए, फ़ॉलो करें साइबर सिंप्लिफ़ाइड इन हिंदी.",
    "caps": ["AISI CYBER KHABREIN", "*AASAN BHASHA* MEIN", "*FOLLOW* KAREIN!"],
    "card": {"type": "outro"},
}

STORIES = [
    {
        "slug": "hi_01_foxconn_breach",
        "segments": [
            {
                "say": "EDGE:सोचो, आप iPhone use करते हो, और उसे बनाने वाली company ही hack हो जाए!",
                "caps": ["SOCHO, AAP *iPHONE* USE KARTE HO", "AUR USKI COMPANY HI", "*HACK* HO JAAYE!"],
                "card": {"type": "title", "pill": "DATA BREACH", "big": "FOXCONN", "sub": ["₹139 CRORE KI", "RANSOM DEMAND"]},
            },
            {
                "say": "EDGE:फ़ॉक्सकॉन ने breach confirm किया है। व्हाइट आर्मर नाम के group का दावा है कि उन्होंने तीस हज़ार से ज़्यादा फ़ाइल्स चुराई हैं।",
                "caps": ["FOXCONN NE *BREACH* CONFIRM KIYA", "*WHITEARMOR* KA DAAVA", "*30,120* FILES CHORI"],
                "card": {"type": "advisory", "header": "WHITEARMOR KA DAAVA", "rows": [
                    ("FILES", "30,120"), ("APPLICANT IDs", "2,05,512"), ("FACTORY PASSES", "2,36,580")]},
            },
            {
                "say": "EDGE:और demand? पंद्रह million dollar, यानी करीब एक सौ उनतालीस करोड़ रुपये, वो भी बिटकॉइन में।",
                "caps": ["DEMAND: *$15 MILLION*", "YAANI *₹139 CRORE*", "WOH BHI *BITCOIN* MEIN"],
                "card": {"type": "stat", "big": "₹139 Cr", "label": "BITCOIN MEIN RANSOM", "sub": "$15 million ki demand"},
            },
            {
                "say": "EDGE:Hackers अंदर कैसे घुसे, ये अभी पता नहीं है। उनका दावा है कि डेटा निकाला, उनतीस November को फ़ॉक्सकॉन का नाम leak site पर डाला, और उन्नीस December को सब leak करने की धमकी दी है।",
                "caps": ["ANDAR KAISE GHUSE? *PATA NAHI*", "DATA CHORI KA *DAAVA*", "29 NOV: *LEAK SITE*", "DEADLINE *19 DEC*"],
                "card": {"type": "flow", "title": "KAISE HUA?", "nodes": {
                    "entry": {"xy": (270, 380), "icon": "unknown", "label": "ENTRY POINT", "sub": "abhi pata nahi"},
                    "srv": {"xy": (810, 380), "icon": "server", "label": "FOXCONN SERVERS", "sub": "breach confirm"},
                    "data": {"xy": (810, 660), "icon": "file", "label": "30,120 FILES", "sub": "chori ka daava"},
                    "leak": {"xy": (270, 660), "icon": "leak", "label": "LEAK SITE", "sub": "29 Nov listing"},
                    "pay": {"xy": (540, 900), "icon": "money", "label": "₹139 CR DEMAND", "sub": "deadline 19 Dec"},
                }, "steps": [
                    ("entry", "srv", "Andar kaise ghuse? Abhi pata nahi"),
                    ("srv", "data", "Data nikalne ka daava"),
                    ("data", "leak", "29 Nov: leak site par naam"),
                    ("leak", "pay", "Paise do, warna 19 Dec ko leak"),
                ]},
            },
            {
                "say": "EDGE:फ़ॉक्सकॉन का कहना है कि servers secure कर दिए गए हैं, कोई एन्क्रिप्शन नहीं मिला, लेकिन चोरी हुए डेटा की अभी पुष्टि नहीं हुई है।",
                "caps": ["SERVERS *SECURE* KIYE", "*ENCRYPTION* NAHI MILA", "CHORI ABHI *VERIFY NAHI*"],
                "card": {"type": "checklist", "title": "FOXCONN KA KEHNA", "items": [
                    ("ok", "Servers secure, flaws patch"),
                    ("ok", "Koi encryption nahi mila"),
                    ("warn", "Chori ka daava verify nahi"),
                ]},
            },
            {
                "say": "EDGE:सीख ये है, जब इतनी बड़ी companies hack हो सकती हैं, तो अपने accounts पर strong password और टू-फ़ैक्टर ऑथेंटिकेशन ज़रूर रखो।",
                "caps": ["BADI COMPANIES BHI *SAFE NAHI*", "*STRONG PASSWORD*", "AUR *2FA* ZAROOR"],
                "card": {"type": "stamp", "stamp": "2FA ON KARO", "sub": "STRONG PASSWORD + 2FA"},
            },
            OUTRO,
        ],
        "caption": (
            "iPhone banane wali company Foxconn hack! Hackers maang rahe hain ₹139 crore 💰\n\n"
            "Foxconn ne breach confirm kiya hai. WhiteArmor group ka daava hai ki 30,120 files churayi gayi, "
            "jinmein 2 lakh+ job applicants ke ID records hain. Demand: $15 million (≈ ₹139 crore) Bitcoin mein, deadline 19 December.\n\n"
            "Foxconn ka kehna: servers secure, koi encryption nahi mila, lekin chori ka daava abhi verify nahi hua.\n\n"
            "🔐 Seekh: apne accounts par strong password aur 2FA zaroor rakho.\n\n"
            "Aapko kya lagta hai, Foxconn ko paise dene chahiye? Comment mein batao 👇\n"
            "Save karo aur apne doston ko share karo!\n\n"
            "🎙️ AI voiceover. Neeche diye sources se research kiya gaya.\n\n"
            "Sources:\n"
            "• BleepingComputer: bleepingcomputer.com/news/security/foxconn-confirms-security-breach-after-hackers-demand-15-million\n"
            "• Cyber Security News: cybersecuritynews.com/foxconn-confirms-data-breach\n\n"
            "Follow @cybersimplified.hindi for cyber khabrein, aasan bhasha mein 🔐\n\n"
            "#cybersecurityhindi #databreach #foxconn #cyberawareness #techhindi"
        ),
    },
]
