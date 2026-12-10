import math, random, pathlib
from playwright.sync_api import sync_playwright
FD="file:///home/claude/cybernewsreels/pipeline/fonts/"
C,G,R,W,P="#22d3ee","#2dfc8c","#ff3b5c","#ffffff","#0d1830"
random.seed(4)
def circuit():
    o=""
    for _ in range(46):
        x,y=random.randrange(0,1080,40),random.randrange(0,1350,40); d=f"M{x} {y}"
        for _ in range(3):
            if random.random()<.5: x+=random.choice([-120,80,120]); d+=f" H{x}"
            else: y+=random.choice([-120,80,120]); d+=f" V{y}"
        o+=f'<path d="{d}" fill="none" stroke="#1d4f7a" stroke-width="4" opacity=".45"/><circle cx="{x}" cy="{y}" r="8" fill="#1d4f7a" opacity=".7"/>'
    return o
def T(x,y,t,s,fill=W,anchor="start",fam="A",ls=0,extra=""):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{t}</text>'
def hacker(x,y,s=1):
    return f'''<g transform="translate({x} {y}) scale({s})">
<path d="M-150 190 C-140 70 -95 35 -78 20 C-105 -80 -70 -170 0 -178 C70 -170 105 -80 78 20 C95 35 140 70 150 190Z" fill="#1b2440" stroke="{R}" stroke-width="8"/>
<path d="M-55 -5 C-72 -80 -45 -128 0 -128 C45 -128 72 -80 55 -5 C35 38 -35 38 -55 -5Z" fill="#04060c"/>
<path d="M-38 -55 L-10 -45 L-14 -34 L-36 -42Z M38 -55 L10 -45 L14 -34 L36 -42Z" fill="{R}" filter="url(#glow)"/></g>'''
def laptop_lock(x,y):
    return f'''<g transform="translate({x} {y})"><rect x="-120" y="-80" width="240" height="150" rx="14" fill="#10192f" stroke="{R}" stroke-width="8"/>
<path d="M-165 76 H165 L140 108 H-140Z" fill="#2a3556"/></g>'''
def phone(x,y,col):
    return f'''<g transform="translate({x} {y})"><rect x="-110" y="-205" width="220" height="410" rx="36" fill="#0a1226" stroke="{col}" stroke-width="10"/>
<rect x="-40" y="-188" width="80" height="18" rx="9" fill="{col}"/></g>'''
def page(body):
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url({FD}Anton-Regular.ttf)}}@font-face{{font-family:B;src:url({FD}FiraSans-Bold.ttf)}}
body{{margin:0}}</style><svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#102a52"/><stop offset="1" stop-color="#03060f"/></radialGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1080" height="1350" fill="url(#bg)"/>{circuit()}
<rect x="50" y="48" width="264" height="62" rx="10" fill="{G}"/>{T(182,92,"CYBER 101  #2",36,"#03130a","middle")}
{body}{T(60,1305,"@ad.cybernews",30,"#9fb4d8",fam="B")}{T(1020,1305,"SWIPE →",36,G,"end")}</svg>'''
# cover: password being hooked out of a phone
s1=(T(60,240,"CAN YOUR LOGIN",132)+T(60,400,"BE PHISHED?",150,R,extra='filter="url(#glow)"')
 +phone(300,800,C)
 +f'<g transform="translate(300 790)"><rect x="-82" y="-90" width="164" height="62" rx="10" fill="#16264a"/><rect x="-82" y="-5" width="164" height="62" rx="10" fill="#16264a"/><rect x="-82" y="85" width="164" height="62" rx="31" fill="{C}"/></g>'
 +T(300,750,"you@mail",28,"#9fb4d8","middle","B")+T(300,835,"••••••",44,C,"middle","B")+T(300,917,"SIGN IN",34,"#04121c","middle")
 +hacker(830,760,1.05)+laptop_lock(830,950)+T(830,968,"ATTACKER",44,R,"middle")
 # fishing line carrying the password
 +f'<path d="M760 770 C700 520 520 520 465 700" fill="none" stroke="{W}" stroke-width="7"/><path d="M465 690 V765 C465 805 415 805 415 765 L432 778" fill="none" stroke="{W}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
 +f'<g transform="translate(565 590) rotate(-14)" filter="url(#glow)"><rect x="-120" y="-42" width="240" height="84" rx="14" fill="{R}"/>{T(0,18,"P@ss1234",48,W,"middle","B")}</g>'
 +f'<rect x="60" y="1110" width="960" height="112" rx="18" fill="{P}" stroke="{G}" stroke-width="5"/>'+T(540,1182,"WHY PASSKEYS RESIST PHISHING",52,G,"middle"))
# diagram: attack path, password vs passkey
def lane(y,col,title,chip,verdict,sub,blocked):
    o=f'<rect x="40" y="{y}" width="1000" height="425" rx="30" fill="{P}" stroke="{col}" stroke-width="6"/>'
    o+=T(80,y+72,title,52,col)
    for x,l in [(170,"YOU"),(540,"FAKE SITE"),(905,"ATTACKER")]: o+=T(x,y+310,l,34,W,"middle")
    o+=f'<g transform="translate(170 {y+190})"><circle cy="-30" r="38" fill="{C}"/><path d="M-70 72 C-65 5 65 5 70 72Z" fill="{C}"/></g>'
    o+=f'<g transform="translate(540 {y+190})"><rect x="-100" y="-80" width="200" height="160" rx="16" fill="#071022" stroke="#ffb020" stroke-width="8"/><rect x="-100" y="-80" width="200" height="40" rx="14" fill="#ffb020"/><path d="M0 -20 L42 52 H-42Z" fill="#ffb020"/>{T(0,44,"!",44,"#071022","middle")}</g>'
    o+=hacker(905,y+172,.5)
    def arrow(x1,x2,c): return f'<path d="M{x1} {y+190} H{x2-26}" stroke="{c}" stroke-width="16" stroke-dasharray="30 14"/><path d="M{x2-34} {y+160} L{x2} {y+190} L{x2-34} {y+220}Z" fill="{c}"/>'
    if not blocked:
        o+=arrow(262,430,R)+arrow(650,815,R)
        for x in (345,733): o+=f'<g filter="url(#glow)"><rect x="{x-75}" y="{y+105}" width="150" height="52" rx="10" fill="{R}"/>{T(x,y+141,chip,28,W,"middle","B")}</g>'
    else:
        o+=arrow(262,430,"#4a5878")
        o+=f'<g transform="translate(345 {y+190})" filter="url(#glow)"><path d="M0 -78 L68 -50 V8 C68 50 35 75 0 90 C-35 75 -68 50 -68 8 V-50Z" fill="{G}"/><path d="M-30 2 L-8 26 L34 -22" fill="none" stroke="#03130a" stroke-width="16" stroke-linecap="round"/></g>'
    o+=T(540,y+372,verdict,44,col,"middle")+T(540,y+408,sub,26,"#9fb4d8","middle","B")
    return o
s2=(T(60,220,"SAME FAKE SITE.",100)+T(60,335,"TWO OUTCOMES.",100,G)
 +lane(365,R,"WITH A PASSWORD","P@ss1234","PASSWORD STOLEN","You type it, they get it.",False)
 +lane(810,G,"WITH A PASSKEY","","NOTHING TO STEAL","The passkey only works on the real site.",True))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    for n,body in [("sample_cover",s1),("sample_diagram",s2)]:
        f=pathlib.Path(f"/tmp/cy/{n}.html"); f.write_text(page(body)); pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=f"/tmp/cy/{n}.jpg",type="jpeg",quality=93)
    b.close()
