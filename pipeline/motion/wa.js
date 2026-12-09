// Scenes for the WhatsApp Scam Alert reel. Each: build(root) -> update(localTime, duration).
const title = (root, html, top, size) => el(root, 'h', html, {top: top+'px', fontSize: size+'px'});
const shieldSVG = (w) => `<svg width="${w}" height="${w*1.12}" viewBox="0 0 100 112"><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5eead4"/><stop offset="1" stop-color="#0284c7"/></linearGradient></defs>
<path d="M50 3 L94 19 V54 C94 82 75 101 50 109 C25 101 6 82 6 54 V19 Z" fill="url(#sg)" stroke="#ccfbf1" stroke-width="1.5"/>
<path class="tick" d="M31 55 L45 69 L71 41" fill="none" stroke="#04201d" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="62" stroke-dashoffset="62"/></svg>`;
const lockSVG = `<svg width="200" height="230" viewBox="0 0 100 115"><path d="M28 52 V34 a22 22 0 0 1 44 0 V52" fill="none" stroke="#a5f3fc" stroke-width="11"/><rect x="12" y="48" width="76" height="62" rx="16" fill="#2dd4bf"/><circle cx="50" cy="74" r="9" fill="#04201d"/><rect x="46" y="76" width="8" height="18" rx="4" fill="#04201d"/></svg>`;

function phone(root, top) {
  const p = el(root, 'phone', '<div class="screen"></div><div class="island"></div>', {top: top+'px'});
  return p;
}
function chatHead(p) { el(p, 'bar', '<div class="av">?</div><div>Unknown number<div style="font:500 24px IN;color:#7f97a3">not in your contacts</div></div>'); }

const SCENES = {
  w_hook(root) {
    const t = title(root, 'STRANGER<br><span class="grad">IN YOUR CHAT?</span>', 215, 98);
    const p = phone(root, 410); chatHead(p);
    const msgs = ['Hi! Sir, one stock tip for you 📈', 'Double your money in 7 days', 'Send ₹5,000 to join today'].map((m,i) => el(p, 'msg', m, {top: (260+i*170)+'px'}));
    const warn = el(root, 'pill', '⚠️  LOOKS LIKE A SCAM', {top:'1180px', background:'linear-gradient(95deg,#e11d48,#f97316)', fontSize:'52px'});
    return (lt, d) => {
      set(t, {y: 60*(1-out(lt/.45)), o: out(lt/.3)});
      set(p, {s: .9, y: 500*(1-out(lt/.7)), ry: -16 + 20*io(lt/d), rx: 8 - 6*io(lt/d)});
      msgs.forEach((m,i) => { const k = spring(lt - .35 - i*d*.17); set(m, {s: .3+.7*k, o: k*2, z: 40*k}); });
      const w = spring(lt - d*.66); set(warn, {c:true, s: .4+.6*w, o: w*2, z: 160, rz: -3});
    };
  },
  w_alert(root) {
    const tag = el(root, 'pill', 'NEW ON WHATSAPP', {top:'220px', color:'#5eead4'});
    const name = title(root, 'SCAM <span class="grad">ALERT</span>', 340, 150);
    const rings = [0,1,2].map(() => el(root, '', '', {left:'240px', top:'560px', width:'600px', height:'600px', borderRadius:'50%', border:'3px solid rgba(94,234,212,.7)'}));
    const sh = el(root, '', shieldSVG(430), {left:'325px', top:'620px', filter:'drop-shadow(0 40px 60px rgba(45,212,191,.45))'});
    const sub = el(root, 'pill', '⏸  Pauses suspicious chats', {top:'1200px'});
    return (lt, d) => {
      set(tag, {c:true, y: -50*(1-out(lt/.4)), o: out(lt/.3)});
      set(name, {s: .6+.4*spring(lt-.1), o: out((lt-.1)/.2)});
      rings.forEach((r,i) => { const p = (lt*.55 + i/3) % 1; set(r, {s: .45+.85*p, o: (1-p)*.8}); });
      const k = spring(lt-.2); set(sh, {s: k, ry: 28*Math.sin(lt*1.7), o: k*2});
      sh.querySelector('.tick').style.strokeDashoffset = 62*(1-io((lt-.7)/.5));
      const u = spring(lt - d*.52); set(sub, {c:true, y: 80*(1-u), o: u*1.6});
    };
  },
  w_phone(root) {
    const t = title(root, 'CHECKED <span class="grad">ON YOUR PHONE</span>', 230, 74);
    const p = phone(root, 400);
    const lock = el(p, '', lockSVG, {left:'196px', top:'330px'});
    const beam = el(p, '', '', {left:'30px', width:'532px', height:'150px', background:'linear-gradient(180deg,transparent,rgba(94,234,212,.38),transparent)'});
    const cloud = el(root, 'pill', '☁️  Cloud', {top:'385px', left:'840px', fontSize:'34px'});
    const cross = el(root, '', '', {left:'710px', top:'423px', width:'270px', height:'10px', borderRadius:'9px', background:'#fb7185'});
    const enc = el(root, 'pill', '🔒  Chats stay encrypted', {top:'1230px'});
    return (lt, d) => {
      set(t, {o: out(lt/.3), y: 40*(1-out(lt/.4))});
      set(p, {ry: 18 - 30*io(lt/d), rx: 5, s: .84 + .04*out(lt/1)});
      set(lock, {s: spring(lt-.25), z: 80});
      beam.style.top = (120 + 760*((lt*.7)%1)) + 'px';
      set(cloud, {c:true, o: out((lt-d*.25)/.3)*.75, z:100});
      set(cross, {o: out((lt-d*.4)/.2), rz: -14, s: out((lt-d*.4)/.3), z:120});
      const u = spring(lt - d*.55); set(enc, {c:true, y: 80*(1-u), o: u*1.6, z: 150});
    };
  },
  w_off(root) {
    const a = title(root, 'THE CATCH?', 300, 110);
    const b = title(root, '<span class="hot">OFF BY DEFAULT</span>', 450, 104);
    const track = el(root, '', '', {left:'240px', top:'720px', width:'600px', height:'290px', borderRadius:'200px', boxShadow:'inset 0 12px 30px rgba(0,0,0,.5),0 40px 80px rgba(0,0,0,.45)'});
    const knob = el(track, '', '', {top:'22px', left:'22px', width:'246px', height:'246px', borderRadius:'50%', background:'linear-gradient(160deg,#fff,#cbd5e1)', boxShadow:'0 18px 40px rgba(0,0,0,.45)'});
    const state = title(root, 'OFF', 1090, 130);
    return (lt, d) => {
      set(a, {o: out(lt/.25), s: .8+.2*spring(lt)});
      const k = spring(lt-.35); set(b, {o: k*2, s: 1.5-.5*k});
      const on = io((lt - d*.84)/.3);
      track.style.background = on > .5 ? 'linear-gradient(95deg,#0d9488,#2dd4bf)' : '#26343d';
      set(track, {ry: -14+28*io(lt/d), rx: 14});
      set(knob, {x: 310*on});
      state.textContent = on > .5 ? 'ON' : 'OFF'; state.style.color = on > .5 ? '#5eead4' : '#64748b';
      set(state, {o: out((lt-.5)/.3)});
    };
  },
  w_fix(root) {
    const t = title(root, 'TURN IT <span class="grad">ON</span>', 215, 120);
    const p = phone(root, 390);
    const head = el(p, 'bar', '‹&nbsp; Settings');
    const rows = ['Privacy', 'Account', 'Chats', 'Notifications'].map((n,i) => el(p, 'row', `<span>${n}</span><span style="color:#64808d">›</span>`, {top:(260+i*150)+'px'}));
    const back = ['Security notifications', 'Passkeys', 'Scam Alert'].map((n,i) => el(p, 'row', `<span>${n}</span>` + (i===2 ? '<span class="sw" style="width:120px;height:66px;border-radius:40px;background:#3b4a53;position:relative"><i style="position:absolute;left:7px;top:7px;width:52px;height:52px;border-radius:50%;background:#fff"></i></span>' : '<span style="color:#64808d">›</span>'), {top:(260+i*150)+'px'}));
    const tap = el(p, '', '', {left:'380px', width:'110px', height:'110px', borderRadius:'50%', background:'rgba(255,255,255,.4)', border:'5px solid #fff'});
    const fam = el(root, 'pill', '👨‍👩‍👧  Do it for your parents too', {top:'1230px', background:'linear-gradient(95deg,#0d9488,#0284c7)'});
    return (lt, d) => {
      set(t, {o: out(lt/.3), y: 40*(1-out(lt/.4))});
      set(p, {s: .84, ry: -8 + 12*io(lt/d), rx: 4});
      const page2 = lt > d*.34, knobOn = io((lt - d*.60)/.3);
      head.innerHTML = page2 ? '‹&nbsp; Account' : '‹&nbsp; Settings';
      rows.forEach((r,i) => { r.style.display = page2 ? 'none' : 'flex'; set(r, {x: 60*(1-out((lt-i*.07)/.35)), o: out((lt-i*.07)/.3)}); r.style.borderColor = i===1 && lt > d*.2 ? '#2dd4bf' : 'transparent'; });
      back.forEach((r,i) => { r.style.display = page2 ? 'flex' : 'none'; set(r, {x: 500*(1-out((lt-d*.34-i*.05)/.35))}); r.style.borderColor = i===2 && lt > d*.5 ? '#2dd4bf' : 'transparent'; });
      const sw = back[2].querySelector('.sw'); sw.style.background = knobOn > .5 ? '#14b8a6' : '#3b4a53'; sw.firstChild.style.left = (7+54*knobOn)+'px';
      const t1 = (lt - d*.23)/.35, t2 = (lt - d*.57)/.35;
      const q = t2 > 0 ? t2 : t1; tap.style.top = (t2 > 0 ? 575 : 425) + 'px'; tap.style.left = (t2 > 0 ? 410 : 330) + 'px';
      set(tap, {s: 1.3 - .5*io(q), o: q > 0 && q < 1.2 ? 1-clamp(q-.7)*2 : 0});
      const u = spring(lt - d*.74); set(fam, {c:true, y: 80*(1-u), o: u*1.6, z: 160});
    };
  },
  w_caveat(root) {
    const t = title(root, 'GOOD TO <span class="grad">KNOW</span>', 240, 100);
    const items = [['⏳','Rolling out in phases','You may not see it yet'], ['🎯','Not perfect','Some scams can slip through'], ['🚫','Golden rule','Never pay a stranger']];
    const cards = items.map((c,i) => el(root, 'glass', `<div style="font-size:84px">${c[0]}</div><div><div style="font:700 52px SG">${c[1]}</div><div style="font:500 34px IN;color:#9fbac4;margin-top:8px">${c[2]}</div></div>`, {left:'90px', top:(440+i*270)+'px', width:'900px', height:'230px', display:'flex', alignItems:'center', gap:'44px', padding:'0 56px'}));
    return (lt, d) => {
      set(t, {o: out(lt/.3)});
      cards.forEach((c,i) => { const at = [.1, d*.34, d*.66][i], k = spring(lt-at); set(c, {x: (i%2?1:-1)*500*(1-k), ry: (i%2?-1:1)*30*(1-k), o: k*2, s: i===2 ? 1+.03*Math.sin(lt*7) : 1}); c.style.borderColor = i===2 ? '#fbbf24' : 'rgba(148,233,222,.22)'; });
    };
  },
  outro(root, data) {
    const ring = el(root, '', '<div style="position:absolute;inset:14px;border-radius:50%;background:#0b161d;display:flex;align-items:center;justify-content:center;font:700 150px SG">AD</div>', {left:'340px', top:'420px', width:'400px', height:'400px', borderRadius:'50%'});
    const n = title(root, 'AD <span class="grad">' + data.brand + '</span>', 900, 92);
    const s = title(root, 'Cyber news, explained every day', 1040, 46); s.style.color = '#9fbac4';
    const b = el(root, 'pill', data.cta, {top:'1180px', background:'linear-gradient(95deg,#14b8a6,#0ea5e9)', fontSize:'62px', padding:'30px 90px'});
    return (lt) => {
      ring.style.background = `conic-gradient(from ${lt*140}deg,#2dd4bf,#0ea5e9,#a78bfa,#2dd4bf)`;
      set(ring, {s: spring(lt)}); set(n, {o: out((lt-.2)/.3), y: 40*(1-out((lt-.2)/.4))}); set(s, {o: out((lt-.4)/.3)});
      set(b, {c:true, s: spring(lt-.5) * (1 + .035*Math.sin(lt*7)), o: out((lt-.5)/.2)});
    };
  },
};
