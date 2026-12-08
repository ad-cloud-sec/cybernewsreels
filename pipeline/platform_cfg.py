# One switch for platform-specific branding. PLATFORM=ig (default) or yt.
import os
P = os.environ.get("PLATFORM", "ig")
HANDLE = {"ig": "@ad.cybernews", "yt": "@ad.cybersec"}[P]
CTA = {"ig": "+ FOLLOW", "yt": "SUBSCRIBE"}[P]
SUFFIX = {"ig": "", "yt": "_yt"}[P]
OUTRO_SAY = {"ig": "PH:fˈɑːloʊ ˈeɪ dˈiː sˈaɪbɚ nˈuːz, fɔːɹ sˈaɪbɚ nˈuːz ɛksplˈeɪnd ˈɛvɹi dˈeɪ.",
             "yt": "PH:səbskɹˈaɪb tʊ ˈeɪ dˈiː sˈaɪbɚ sˈɛk, fɔːɹ sˈaɪbɚ nˈuːz ɛksplˈeɪnd ˈɛvɹi dˈeɪ."}[P]
OUTRO_SHOW = {"ig": "FOLLOW AD CYBER NEWS FOR CYBER NEWS, EXPLAINED EVERY DAY.",
              "yt": "SUBSCRIBE TO AD CYBERSEC FOR CYBER NEWS, EXPLAINED EVERY DAY."}[P]
OUTRO_CAPS = {"ig": ["FOLLOW *@AD.CYBERNEWS*", "CYBER NEWS, *EXPLAINED*", "*EVERY DAY*"],
              "yt": ["SUBSCRIBE *@AD.CYBERSEC*", "CYBER NEWS, *EXPLAINED*", "*EVERY DAY*"]}[P]
