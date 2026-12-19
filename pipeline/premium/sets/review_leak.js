// Shop-vendor breach: three generic shop buildings (awnings, no brands) feed glowing review-star cards along tracks
// into one central vendor cube. The cube cracks red, order slips (name, email, item) spill out and fly at a giant
// phone whose screen shows a fake "delivery" message quoting a real order. The payment card in the cube stays teal
// (not taken). End: the phone shows a green shield, check in the shop's own app.
// beats: hook | vendor | data | shops | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.022);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .3, metalness: .8 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 100, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // shops
  const shopX = [-10, 0, 10], AW = [0x38d6cc, 0xffd23f, 0x3ee08f], shops = [];
  shopX.forEach((sx, i) => {
    const g = new THREE.Group(); g.position.set(sx, 0, -24); scene.add(g);
    const b = new THREE.Mesh(new THREE.BoxGeometry(8, 9, 6), new THREE.MeshStandardMaterial({ color: 0x111c25, metalness: .4, roughness: .4 })); b.position.y = 5; g.add(b);
    const win = new THREE.Mesh(new THREE.PlaneGeometry(6, 4), new THREE.MeshBasicMaterial({ color: AW[i], transparent: true, opacity: .35, toneMapped: false })); win.position.set(0, 4, 3.01); g.add(win);
    for (let k = 0; k < 4; k++) { const s = new THREE.Mesh(new THREE.BoxGeometry(2, .5, 2.6), new THREE.MeshStandardMaterial({ color: k % 2 ? 0xeef3f5 : AW[i], emissive: AW[i], emissiveIntensity: k % 2 ? .05 : .5 }));
      s.position.set(-3 + k * 2, 7.5, 4); s.rotation.x = .35; g.add(s); }
    shops.push({ g, win });
  });
  // central vendor cube
  const cubeM = new THREE.MeshStandardMaterial({ color: 0x0e1a22, emissive: 0x38d6cc, emissiveIntensity: .5, metalness: .7, roughness: .25 });
  const cube = new THREE.Mesh(new U.RoundedBoxGeometry(9, 9, 9, 4, .6), cubeM); cube.position.set(0, 8, 0); scene.add(cube);
  const edges = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(9.3, 9.3, 9.3)), new THREE.LineBasicMaterial({ color: 0x38d6cc, toneMapped: false }));
  edges.position.copy(cube.position); scene.add(edges);
  const starTex = U.canvasTex(256, 128, (x, w, h) => { x.fillStyle = 'rgba(12,20,28,.95)'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 18); x.fill();
    x.fillStyle = '#ffd23f'; x.font = '900 52px Inter'; x.textAlign = 'center'; x.fillText('★★★★★', w / 2, 82); });
  // review cards flowing shop -> cube
  const NR = 18, revs = [];
  for (let i = 0; i < NR; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 1.6), new THREE.MeshBasicMaterial({ map: starTex, transparent: true, toneMapped: false, side: THREE.DoubleSide })); scene.add(m); revs.push(m); }
  // order slips spilling out
  const slipTex = (a, b, c) => U.canvasTex(320, 200, (x, w, h) => { x.fillStyle = '#eef3f5'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 16); x.fill();
    x.fillStyle = '#ff3b4a'; x.fillRect(4, 4, w - 8, 36); x.fillStyle = '#fff'; x.font = '800 24px Inter'; x.fillText('ORDER #', 18, 31);
    x.fillStyle = '#0b1219'; x.font = '800 30px Inter'; x.fillText(a, 18, 84); x.font = '600 24px Inter'; x.fillStyle = '#334'; x.fillText(b, 18, 124); x.fillText(c, 18, 162); });
  const SL = [['A. Customer', 'a.c@mail.com', 'Desk lamp'], ['R. Buyer', '+00 98xx xx', 'Football scarf'], ['S. Reader', 's.r@mail.com', '3 books'], ['J. Doe', 'j.d@mail.com', 'Kids bottle']];
  const NS = 14, slips = [];
  for (let i = 0; i < NS; i++) { const [a, b, c] = SL[i % SL.length];
    const m = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 2.25), new THREE.MeshBasicMaterial({ map: slipTex(a, b, c), color: 0xb4b4b4, transparent: true, side: THREE.DoubleSide })); scene.add(m);
    slips.push({ m, a: U.rnd() * 6.28, sp: .6 + U.rnd() * .6, y: U.rnd() * 6 }); }
  // payment card inside (stays safe)
  const cardTex = U.canvasTex(320, 200, (x, w, h) => { x.fillStyle = '#0f3a3a'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 20); x.fill();
    x.fillStyle = '#e8c76a'; x.fillRect(30, 60, 56, 42); x.fillStyle = '#38d6cc'; x.font = '800 28px Inter'; x.fillText('•••• ••••', 30, 160); x.fillText('PAYMENT', 160, 50); });
  const card = new THREE.Mesh(new THREE.PlaneGeometry(4, 2.5), new THREE.MeshBasicMaterial({ map: cardTex, toneMapped: false, transparent: true })); card.position.set(0, 8, 4.8); scene.add(card);
  // phone
  const phone = new THREE.Group(); phone.position.set(9, 9, 10); phone.rotation.y = -.18; scene.add(phone);
  phone.add(new THREE.Mesh(new U.RoundedBoxGeometry(6.5, 13, .6, 5, .8), new THREE.MeshPhysicalMaterial({ color: 0x1b2630, metalness: .7, roughness: .25, clearcoat: 1 })));
  const ph = (mode) => U.canvasTex(600, 1200, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h); x.fillStyle = '#eef3f5'; x.font = '700 32px Inter'; x.fillText('9:41', 36, 60);
    if (mode === 'scam') { x.fillStyle = '#eef3f5'; x.beginPath(); x.roundRect(28, 260, w - 56, 470, 30); x.fill();
      x.fillStyle = '#ff3b4a'; x.font = '800 30px Inter'; x.fillText('DELIVERY PROBLEM', 60, 320);
      x.fillStyle = '#0b1219'; x.font = '800 40px Inter'; x.fillText('Your order:', 60, 390); x.fillStyle = '#c2181f'; x.fillText('Desk lamp', 60, 445);
      x.fillStyle = '#334'; x.font = '600 32px Inter'; x.fillText('Hi A. Customer, pay', 60, 510); x.fillText('a small fee to reschedule', 60, 552);
      x.fillStyle = '#ff3b4a'; x.beginPath(); x.roundRect(60, 600, 300, 70, 35); x.fill(); x.fillStyle = '#fff'; x.font = '800 30px Inter'; x.fillText('PAY NOW', 135, 646); }
    else if (mode === 'safe') { x.fillStyle = '#3ee08f'; x.beginPath(); x.moveTo(w / 2, 300); x.lineTo(w / 2 + 170, 360); x.lineTo(w / 2 + 150, 620); x.lineTo(w / 2, 720); x.lineTo(w / 2 - 150, 620); x.lineTo(w / 2 - 170, 360); x.fill();
      x.strokeStyle = '#04070c'; x.lineWidth = 30; x.beginPath(); x.moveTo(w / 2 - 70, 500); x.lineTo(w / 2 - 15, 560); x.lineTo(w / 2 + 80, 440); x.stroke();
      x.fillStyle = '#eef3f5'; x.font = '800 48px Inter'; x.textAlign = 'center'; x.fillText("Check in the shop's", w / 2, 840); x.fillText('own app', w / 2, 900); }
    else { x.fillStyle = '#38d6cc'; x.font = '800 44px Inter'; x.textAlign = 'center'; x.fillText('Inbox', w / 2, 200); } });
  const PT = { idle: ph('idle'), scam: ph('scam'), safe: ph('safe') };
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(5.9, 12.2), new THREE.MeshBasicMaterial({ map: PT.idle, color: 0xa8a8a8 })); scr.position.z = .31; phone.add(scr);
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .7));
  const key = new THREE.PointLight(0x38d6cc, 80, 80); key.position.set(0, 20, 20); scene.add(key);
  const red = new THREE.PointLight(0xff3b4a, 0, 40); red.position.set(0, 10, 8); scene.add(red);
  U.particles(600, 120, 40, 0x9fd8e8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tHook = bStart('hook'), tV = bStart('vendor'), tD = bStart('data'), tSh = bStart('shops'), tSafe = bStart('safe');
  const hookDur = TL.segments[0].dur;
  return {
    update(t, si, lt, dur, beat) {
      const breach = U.seg(t, tV + .6, tV + 1.4), safe = t >= tSafe, blink = Math.floor(t * 4) % 2;
      // review flow
      revs.forEach((m, i) => { const s = i % 3, u = ((t * .35 + i / NR * 3) % 1);
        const a = new THREE.Vector3(shopX[s], 8, -20), b = new THREE.Vector3(0, 8, 0);
        m.position.lerpVectors(a, b, u); m.position.y += Math.sin(u * Math.PI) * 5; m.lookAt(cam.position); m.scale.setScalar(u > .92 ? (1 - u) * 12 : 1); });
      cubeM.emissive.set(safe ? 0x3ee08f : breach > .5 ? (blink ? 0xff3b4a : 0x7a1a22) : 0x38d6cc);
      edges.material.color.set(safe ? 0x3ee08f : breach > .5 ? 0xff3b4a : 0x38d6cc);
      cube.rotation.y = t * .25; edges.rotation.y = t * .25; cube.position.x = breach > 0 && breach < 1 ? Math.sin(t * 60) * .15 : 0; edges.position.x = cube.position.x;
      red.intensity = breach > .5 && !safe ? (blink ? 80 : 30) : 0;
      // slips spill from data beat on, then fly to phone in shops beat; vanish in safe
      const spill = U.seg(t, tD + .1, tD + 1.2), toPhone = U.seg(t, tSh, tSh + 2.2), gone = U.seg(t, tSafe, tSafe + .8);
      slips.forEach((s, i) => { const r = 5 + spill * 4 + Math.sin(t + i) * .5, ang = s.a + t * s.sp * .5;
        const orbit = new THREE.Vector3(Math.cos(ang) * r, 8 + s.y - 3 + Math.sin(t * 1.3 + i) * .8, Math.sin(ang) * r);
        const k = U.easeIO(U.clamp(toPhone * 1.6 - i / NS * .6));
        s.m.position.lerpVectors(orbit, phone.position, k); s.m.lookAt(cam.position);
        s.m.scale.setScalar(spill * (1 - k * .8) * (1 - gone) + 1e-4); });
      card.lookAt(cam.position); card.position.y = 8 + Math.sin(t * 1.5) * .3; card.scale.setScalar(beat === 'data' ? 1 + .15 * Math.sin(t * 4) : 1); card.visible = breach > .5 && !safe;
      scr.material.map = safe ? PT.safe : (t > tHook + hookDur * .45 && (beat === 'hook' || t >= tSh + 1.2)) ? PT.scam : PT.idle;
      key.color.set(safe ? 0x3ee08f : 0x38d6cc);
      if (beat === 'hook') { cam.position.set(10 + Math.sin(t * .4), 9.5, 34 - lt * 1.2); cam.lookAt(9, 9.5, 10); }
      else if (beat === 'vendor') { cam.position.set(Math.sin(t * .3) * 4, 15, 46 - lt * 1.2); cam.lookAt(0, 8, -10); }
      else if (beat === 'data') { cam.position.set(-3 + lt * .6, 10, 34); cam.lookAt(0, 8, 0); }
      else if (beat === 'shops') { cam.position.set(4 + lt * .6, 11, 40); cam.lookAt(5, 8, 3); }
      else { cam.position.set(10, 9.5, 32 - (lt || 0) * .5); cam.lookAt(9, 9.5, 10); }
      U.bloom.threshold = .6; U.bloom.strength = .55;
    }
  };
}
