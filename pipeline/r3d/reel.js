import { THREE, setup, lock, plinth, block, easel, phone, coin, label, textTex, C, eo, eb, lerp, pop, clamp, mat } from './lib.js';
await document.fonts.load('700 40px "Space Grotesk"'); await document.fonts.load('600 40px "Inter"');
const { renderer, scene, camera } = setup();
const TL = await (await fetch('timeline.json')).json();
const groups = [];
const G = () => { const g = new THREE.Group(); g.visible = false; scene.add(g); groups.push(g); return g; };
const at = (o, x, y, z) => { o.position.set(x, y, z); return o; };

function post(name, sub, lines, foot) {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 680; const g = cv.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 1024, 680);
  g.fillStyle = '#2a2d34'; g.beginPath(); g.arc(90, 90, 46, 0, 7); g.fill();
  g.fillStyle = '#fff'; g.font = '700 40px "Space Grotesk"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(name.split(' ').map(w => w[0]).join('').slice(0, 2), 90, 92);
  g.textAlign = 'left'; g.fillStyle = '#111'; g.font = '700 40px "Inter"'; g.fillText(name, 160, 72); g.fillStyle = '#6b6f78'; g.font = '500 30px "Inter"'; g.fillText(sub, 160, 116);
  g.fillStyle = '#111'; let s = 50; g.font = `600 ${s}px "Inter"`;
  while (Math.max(...lines.map(l => g.measureText(l).width)) > 900) { s -= 2; g.font = `600 ${s}px "Inter"`; }
  lines.forEach((l, i) => g.fillText(l, 56, 220 + i * s * 1.3));
  g.fillStyle = '#6b6f78'; g.font = '500 28px "Inter"'; g.fillText(foot, 56, 630);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const plate = (txt, w, h, col, tcol = '#1d1f24', d = 0.3) => { const g = new THREE.Group(); g.add(block(w, h, d, col, Math.min(0.12, h / 4))); const l = label(txt, w * 0.92, h * 0.8, { color: tcol, size: 220 }); l.position.z = d / 2 + 0.01; g.add(l); return g; };
function field(g, n = 60, size = 0.42, z0 = -4, tint = C.clay) { for (let i = 0; i < n; i++) { const l = lock({ size, color: tint }); const a = i * 2.39996, r = 3.4 + Math.sqrt(i) * 1.5; const zz = -Math.abs(Math.sin(a)) * r + z0; if (Math.abs(Math.cos(a) * r) < 2.5 && zz > -6) continue; l.position.set(Math.cos(a) * r, 0, zz); l.rotation.y = Math.sin(i) * 0.4; g.add(l); } }
const cam = (lt, dur, p0, p1, l0, l1, imp) => {
  const k = eo(lt / dur * 1.1); camera.position.set(lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k), lerp(p0[2], p1[2], k));
  const L = [lerp(l0[0], l1[0], k), lerp(l0[1], l1[1], k), lerp(l0[2], l1[2], k)];
  const Z = 1.6; camera.position.set(L[0] + (camera.position.x - L[0]) * Z, L[1] + (camera.position.y - L[1]) * Z, L[2] + (camera.position.z - L[2]) * Z);
  if (imp != null && lt > imp && lt < imp + 0.3) { const a = 0.08 * (1 - (lt - imp) / 0.3); camera.position.x += a * Math.sin(lt * 90); camera.position.y += a * Math.cos(lt * 70); }
  camera.lookAt(...L);
};

// ---------- scenes ----------
const S = {};
{ // hook
  const g = G(); const hero = at(lock({ text: 'RSA' }), 0, 0.5, 0); g.add(hero, plinth(3.4, 2.4, 0.5)); field(g);
  const card = at(easel(post('Matthew Prince', 'CEO, Cloudflare · on X', ['Asked if RSA-2048 was cracked:', '', '“There are things', 'worse than that.”'], 'Dec 3, 2026'), 3.6, 2.4), 3.0, 0, 1.2); card.rotation.y = -0.45; g.add(card);
  S.hook = (lt, d, x) => { hero.scale.setScalar(pop(lt, 0.05)); card.scale.setScalar(pop(lt, d * 0.4)); cam(lt, d, [-0.6, 3.0, 7.5], [1.6, 3.6, 10.5], [0, 1.4, 0], [1.4, 1.6, 0.4], x.imp); };
}
{ // agencies
  const g = G(); const names = ['NSA', 'CISA', 'ONCD'];
  const P = names.map((n, i) => { const p = at(plate(n, 1.8, 0.8, C.clay), -2.1 + i * 2.1, 3.2, 0); const b = at(block(1.4, 2.4, 1.4, C.plinth), -2.1 + i * 2.1, 1.2, 0); g.add(p, b); return [p, b]; });
  const doc = at(easel(textTex(['AI companies disclosed', 'discoveries that impact', 'some cryptography', 'in use today'], { w: 1024, h: 660, size: 84, bg: '#ffffff', color: '#111' }), 3.8, 2.4), 0, 0, 3.0); g.add(doc); field(g, 30, 0.35, -6);
  S.agencies = (lt, d, x) => { P.forEach(([p, b], i) => { const s = pop(lt, 0.1 + i * 0.3); p.scale.setScalar(s); b.scale.set(1, s, 1); }); doc.scale.setScalar(pop(lt, d * 0.45)); cam(lt, d, [0, 4.2, 13], [0.6, 3.4, 10.5], [0, 2.2, 0], [0, 2.0, 1.5]); };
}
{ // eight
  const g = G(); const center = at(lock({ shackle: C.teal }), 0, 0, 0); g.add(center);
  const N = ['AMAZON', 'ANTHROPIC', 'APPLE', 'CLOUDFLARE', 'GOOGLE', 'MICROSOFT', 'OPENAI', 'ORACLE'];
  const T = N.map((n, i) => { const a = -Math.PI * 0.9 + i * (Math.PI * 1.8 / 7); const t = at(plate(n, 1.9, 0.62, C.clay, '#1d1f24', 0.25), Math.sin(a) * 2.9, 0.5 + (i % 2) * 1.1, -Math.cos(a) * 2.2 - 0.5); t.lookAt(0, t.position.y, 6); g.add(t); return t; });
  const asap = at(plate('AS SOON AS POSSIBLE', 5.4, 0.9, C.yel), 0, 3.9, 1.0); g.add(asap);
  S.eight = (lt, d, x) => { center.scale.setScalar(pop(lt, 0)); T.forEach((t, i) => t.scale.setScalar(pop(lt, 0.2 + i * d * 0.06))); const k = clamp((lt - d * 0.72) / 0.35); asap.position.y = lerp(9, 3.9, eb(k)); asap.visible = k > 0; cam(lt, d, [0, 3.6, 13.5], [0, 4.4, 12], [0, 1.6, 0], [0, 2.2, 0], d * 0.72 + 0.3); };
}
{ // prince
  const g = G(); const card = at(easel(post('Matthew Prince', 'CEO, Cloudflare · on X', ['“Do not ignore this.', 'Yes, we were briefed on something.', 'Yes, it’s a big deal.', 'No, we can’t give you all', 'the details yet.”'], 'Dec 2, 2026'), 4.6, 3.05), 0, 0, 0); g.add(card); field(g, 40, 0.4, -5);
  S.prince = (lt, d, x) => { card.scale.setScalar(pop(lt, 0.05)); cam(lt, d, [-2.2, 2.8, 9], [0.4, 2.9, 7.2], [0, 2.3, 0], [0, 2.5, 0]); };
}
{ // assume
  const g = G(); const L = [['RSA', -1.9], ['ECC', 1.9]].map(([t, xx]) => { const l = at(lock({ text: t }), xx, 0.5, 0); const p = at(plinth(3.2, 2.2, 0.5), xx, 0, 0); const tag = at(plate('ASSUME AFFECTED', 3.0, 0.62, C.red, '#ffffff', 0.2), xx, 3.6, 0.8); tag.rotation.z = xx < 0 ? 0.08 : -0.08; g.add(l, p, tag); return [l, tag]; }); field(g, 50, 0.4, -5);
  S.assume = (lt, d, x) => { L.forEach(([l, tag], i) => { l.scale.setScalar(pop(lt, i * 0.2)); const k = clamp((lt - d * (0.42 + i * 0.15)) / 0.3); tag.visible = k > 0; tag.position.y = lerp(8, 3.6, eb(k)); }); cam(lt, d, [0, 3.8, 13], [0, 3.2, 11], [0, 1.8, 0], [0, 1.9, 0], d * 0.42 + 0.3); };
}
{ // bank
  const g = G();
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 1080; const c = cv.getContext('2d'); c.fillStyle = '#f3f4f6'; c.fillRect(0, 0, 512, 1080); c.fillStyle = '#1f3b73'; c.fillRect(30, 90, 452, 220);
  c.fillStyle = '#fff'; c.font = '700 64px "Space Grotesk"'; c.textAlign = 'center'; c.fillText('Bank', 256, 215); c.fillStyle = '#d9dce2'; [380, 470, 560].forEach(y => c.fillRect(50, y, 412, 60));
  c.fillStyle = '#2563eb'; c.fillRect(140, 680, 232, 80); c.fillStyle = '#fff'; c.font = '600 40px "Inter"'; c.fillText('Log in', 256, 733);
  const st = new THREE.CanvasTexture(cv); st.colorSpace = THREE.SRGBColorSpace; const ph = at(phone(st), -2.4, 2.0, 0); ph.rotation.y = 0.35; g.add(ph);
  const bank = new THREE.Group(); bank.add(at(block(3, 0.35, 2, C.clay), 0, 0.18, 0)); for (let i = 0; i < 4; i++) bank.add(at(new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.2, 2, 20), mat(C.clay)), -1.05 + i * 0.7, 1.35, 0.5)); bank.add(at(block(3.2, 0.35, 2.2, C.clay), 0, 2.5, 0));
  const roof = new THREE.Mesh(new THREE.CylinderGeometry(0, 1.9, 0.9, 3), mat(C.clay)); roof.rotation.set(Math.PI / 2, 0, 0); roof.scale.set(1, 1, 0.6); bank.add(at(roof, 0, 3.05, 0)); bank.traverse(m => m.isMesh && (m.castShadow = true)); at(bank, 2.4, 0, -0.5); g.add(bank);
  const keys = [0, 1, 2].map(() => { const k = lock({ size: 0.28, color: C.yel }); g.add(k); return k; });
  const same = at(plate('SAME MATHS', 3.4, 0.8, C.teal), 0, 4.6, 0.5); g.add(same);
  S.bank = (lt, d, x) => { ph.scale.setScalar(pop(lt, 0)); bank.scale.setScalar(pop(lt, 0.25)); keys.forEach((k, i) => { const p = ((lt * 0.55 + i / 3) % 1); const dir = i % 2 ? 1 - p : p; k.visible = lt > 0.6; k.position.set(lerp(-1.6, 1.6, dir), 2.6 + Math.sin(dir * Math.PI) * 1.3, 0.3); k.rotation.y = lt * 2; }); same.scale.setScalar(pop(lt, d * 0.72)); cam(lt, d, [0, 3.5, 11.5], [0.3, 3.8, 10], [0, 2.2, 0], [0, 2.4, 0]); };
}
{ // separate
  const g = G(); const A = at(plate('ANTHROPIC\nPAPERS', 2.6, 2.0, C.clay), -2.0, 2.2, 0); const B = at(plate('THE\nBRIEFING', 2.6, 2.0, C.dark, '#ffffff'), 2.0, 2.2, 0);
  A.children[1].material.map = textTex(['ANTHROPIC', 'PAPERS'], { size: 200, h: 800 }); B.children[1].material.map = textTex(['THE', 'BRIEFING'], { size: 200, h: 800, color: '#ffffff' });
  const ta = at(plate('PUBLIC', 1.8, 0.5, C.teal, '#1d1f24', 0.15), -2.0, 0.85, 0.3), tb = at(plate('UNDISCLOSED', 2.2, 0.5, C.red, '#ffffff', 0.15), 2.0, 0.85, 0.3);
  const neq = at(plate('VS', 1.1, 0.9, C.yel), 0, 2.2, 0.4); g.add(A, B, ta, tb, neq, at(block(9, 0.4, 3, C.plinth), 0, 0.2, 0)); field(g, 30, 0.35, -6);
  S.separate = (lt, d, x) => { A.scale.setScalar(pop(lt, 0)); B.scale.setScalar(pop(lt, 0.3)); ta.scale.setScalar(pop(lt, 0.5)); tb.scale.setScalar(pop(lt, 0.7)); neq.scale.setScalar(pop(lt, d * 0.55)); cam(lt, d, [0, 3.2, 12], [0, 3.0, 10], [0, 2.0, 0], [0, 2.0, 0]); };
}
{ // btc crash
  const g = G(); const btc = at(coin('BTC', 0xf7931a), 0, 5.4, 0); btc.scale.setScalar(1.3); g.add(btc);
  const b1 = at(block(1.8, 1, 1.8, C.teal), -1.8, 0, 0), b2 = at(block(1.8, 1, 1.8, C.red), 1.8, 0, 0); g.add(b1, b2);
  const l1 = at(plate('DEC 2 ~$60K', 2.6, 0.6, C.clay, '#1d1f24', 0.15), -1.8, 0, 1.0), l2 = at(plate('DEC 3 LOW $50.7K', 3.0, 0.6, C.red, '#ffffff', 0.15), 1.8, 0, 1.0); g.add(l1, l2);
  const low = at(plate('LOWEST SINCE AUG 2024', 4.6, 0.7, C.yel), 0, 0.5, 2.0); g.add(low);
  S.btc = (lt, d, x) => { btc.rotation.y = lt * 1.6; btc.scale.setScalar(1.3 * pop(lt, 0)); const h1 = 4.2 * eo(lt / 0.8); const k = eo((lt - d * 0.4) / (d * 0.3)); const h2 = lerp(4.2, 3.55, k) * eo(lt / 0.8);
    b1.scale.y = Math.max(0.01, h1); b1.position.y = h1 / 2; b2.scale.y = Math.max(0.01, h2); b2.position.y = h2 / 2; l1.position.y = h1 + 0.5; l2.position.y = h2 + 0.5; l2.visible = lt > d * 0.4; low.scale.setScalar(pop(lt, d * 0.75)); cam(lt, d, [0, 3.6, 13], [0.8, 3.2, 11], [0, 2.6, 0], [0, 2.4, 0], d * 0.55); };
}
{ // etf
  const g = G(); const coins = []; for (let i = 0; i < 14; i++) { const c0 = coin('$', 0x4b8b5e); c0.rotation.x = -Math.PI / 2; g.add(c0); coins.push(c0); }
  const lab = at(plate('$6.8B ETF OUTFLOWS · 30 DAYS', 6.0, 0.7, C.clay), 0, 4.4, 0); const nj = at(plate('NOT JUST QUANTUM', 3.8, 0.7, C.yel), 0, 3.4, 0.4); g.add(lab, nj, at(block(3, 0.4, 3, C.plinth), -1.5, 0.2, 0));
  S.etf = (lt, d, x) => { coins.forEach((c0, i) => { const k = clamp((lt - 0.3 - i * 0.12) / 0.8); c0.position.set(lerp(-1.5, 4.5, eo(k)), 0.5 + i * 0.13 * (1 - k) + Math.sin(k * Math.PI) * 1.2, lerp(0, 1.5, k)); c0.visible = k < 0.98; }); lab.scale.setScalar(pop(lt, 0.2)); nj.scale.setScalar(pop(lt, d * 0.6)); cam(lt, d, [0, 3.4, 11], [0, 3.0, 10], [0, 2.4, 0], [0, 2.4, 0]); };
}
{ // wallets
  const g = G(); const W13 = []; for (let i = 0; i < 13; i++) { const ch = new THREE.Group(); ch.add(block(1, 0.7, 0.8, 0x8b6b4a)); const lid = at(block(1.04, 0.22, 0.84, 0x6f553b), 0, 0.45, 0); ch.add(lid); const t = label('50', 0.6, 0.4, { color: '#f7c948', size: 300 }); t.position.set(0, 0, 0.41); ch.add(t); ch.userData.lid = lid; at(ch, -2.4 + (i % 5) * 1.2, 0.35 + Math.floor(i / 5) * 0, -Math.floor(i / 5) * 1.3 + 0.8); g.add(ch); W13.push(ch); }
  const lab = at(plate('13 WALLETS · 50 BTC EACH', 5.6, 0.75, C.clay), 0, 3.6, 0); const yrs = at(plate('17 YEARS DORMANT', 4.0, 0.7, C.yel), 0, 2.6, 0.5); g.add(lab, yrs);
  S.wallets = (lt, d, x) => { W13.forEach((ch, i) => { ch.scale.setScalar(pop(lt, i * 0.06)); const k = eo((lt - d * 0.45 - i * 0.12) / 0.3); ch.userData.lid.rotation.x = -1.2 * k; ch.userData.lid.position.set(0, 0.45 + 0.2 * k, -0.3 * k); }); lab.scale.setScalar(pop(lt, 0.3)); yrs.scale.setScalar(pop(lt, 0.8)); cam(lt, d, [0, 5.5, 10.5], [0, 4.6, 9], [0, 1.4, -0.5], [0, 1.6, -0.5]); };
}
{ // keys
  const g = G(); const pub = at(plate('PUBLIC KEY', 2.4, 1.0, C.teal), -2.2, 2.0, 0); const o1 = at(plate('OLD ADDRESS', 2.4, 0.5, C.clay, '#1d1f24', 0.15), -2.2, 0.9, 0.3);
  const box = at(block(2.6, 1.4, 1.4, C.clay), 2.2, 1.9, 0); const q = label('HIDDEN', 2.2, 0.8, { size: 220 }); q.position.set(2.2, 1.9, 0.71); const o2 = at(plate('NEW ADDRESS', 2.4, 0.5, C.clay, '#1d1f24', 0.15), 2.2, 0.9, 0.3);
  const arrow = at(block(1.2, 0.2, 0.2, C.yel), 0, 2.0, 0); const stamp = at(plate('CUSTODY UPGRADE, NOT A HACK', 6.4, 0.85, C.green), 0, 4.0, 0.8); stamp.rotation.z = -0.05;
  const qc = at(new THREE.Mesh(new THREE.IcosahedronGeometry(0.5, 1), mat(C.red, 0.4)), -2.2, 3.4, 0); g.add(pub, o1, box, q, o2, arrow, stamp, qc, at(block(9, 0.4, 3, C.plinth), 0, 0.2, 0));
  S.keys = (lt, d, x) => { pub.scale.setScalar(pop(lt, 0)); o1.scale.setScalar(pop(lt, 0.2)); qc.scale.setScalar(pop(lt, d * 0.18) * (1 + 0.1 * Math.sin(lt * 8))); qc.rotation.y = lt; const k = clamp((lt - d * 0.4) / 0.4); arrow.scale.x = Math.max(0.01, eo(k)); [box, q, o2].forEach(o => o.scale.setScalar(pop(lt, d * 0.5))); const s = clamp((lt - d * 0.78) / 0.3); stamp.visible = s > 0; stamp.position.y = lerp(9, 4.0, eb(s)); cam(lt, d, [0, 3.4, 12], [0, 3.6, 10.5], [0, 2.2, 0], [0, 2.4, 0], d * 0.78 + 0.3); };
}
{ // musk
  const g = G(); const card = at(easel(post('Elon Musk', 'on X', ['“Very important to upgrade', 'your cryptography.', 'Older protocols are', 'no longer secure.”'], 'Dec 3, 2026'), 4.4, 2.9), 0, 0, 0); g.add(card); field(g, 40, 0.4, -5);
  S.musk = (lt, d, x) => { card.scale.setScalar(pop(lt, 0.05)); cam(lt, d, [2.0, 2.8, 9], [-0.3, 2.9, 7.4], [0, 2.3, 0], [0, 2.5, 0]); };
}
{ // calm
  const g = G(); const hero = at(lock({ text: 'YOUR BANK' }), 0, 0.5, 0); g.add(hero, plinth(3.4, 2.4, 0.5)); field(g, 50);
  const ok = at(plate('NO PROOF IT’S BROKEN', 4.6, 0.75, C.green), 0, 4.3, 0.8); const ni = at(plate('NOT AN IMMEDIATE THREAT', 5.0, 0.7, C.clay), 0, 5.2, 0.6); g.add(ok, ni);
  S.calm = (lt, d, x) => { hero.scale.setScalar(pop(lt, 0)); ok.scale.setScalar(pop(lt, d * 0.3)); ni.scale.setScalar(pop(lt, d * 0.6)); cam(lt, d, [0, 3.6, 12], [0, 3.8, 10.5], [0, 2.4, 0], [0, 2.6, 0]); };
}
{ // act
  const g = G(); const old = at(lock({ text: 'RSA', color: 0x9a9ca3 }), 0, 0.5, 0); const neu = at(lock({ text: 'PQ', color: C.teal, textColor: '#0f1117' }), 0, 0.5, 0); g.add(old, neu, plinth(3.4, 2.4, 0.5)); field(g, 40, 0.4, -5, C.teal);
  const mv = at(plate('MOVE TO POST-QUANTUM NOW', 5.6, 0.8, C.yel), 0, 4.6, 0.8); g.add(mv);
  S.act = (lt, d, x) => { const k = eo((lt - d * 0.25) / 0.7); old.position.x = lerp(0, -9, k); neu.position.x = lerp(9, 0, k); mv.scale.setScalar(pop(lt, d * 0.55)); cam(lt, d, [0, 3.4, 12], [0, 3.6, 10.5], [0, 2.2, 0], [0, 2.4, 0]); };
}
{ // outro
  const g = G(); const h = at(plate('@ad.cybernews', 5.2, 1.0, C.teal), 0, 3.4, 0); const f = at(plate('FOLLOW', 2.6, 0.8, C.clay), 0, 2.1, 0.3); g.add(h, f, at(lock({ size: 0.7, shackle: C.teal }), 0, 0, -0.5)); field(g, 50, 0.4, -5);
  S.outro = (lt, d, x) => { h.scale.setScalar(pop(lt, 0)); f.scale.setScalar(pop(lt, 0.5)); cam(lt, d, [0, 3.0, 10.5], [0, 3.2, 9.5], [0, 2.4, 0], [0, 2.4, 0]); };
}
const order = ['hook', 'agencies', 'eight', 'prince', 'assume', 'bank', 'separate', 'btc', 'etf', 'wallets', 'keys', 'musk', 'calm', 'act', 'outro'];
window.renderFrame = (t) => {
  let i = 0; TL.forEach((s, j) => { if (t >= s.start - 0.02) i = j; });
  const s = TL[i]; groups.forEach((g, j) => g.visible = order[j] === s.scene);
  S[s.scene](Math.max(0, t - s.start), s.dur, s); renderer.render(scene, camera);
};
window.ready = true;
