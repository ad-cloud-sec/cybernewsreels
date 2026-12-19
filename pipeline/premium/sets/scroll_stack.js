// Regulator fines a social app over addictive design: an endless tower of generic video-feed panels scrolling up
// forever like a slot reel, a giant stack of euro coins rising beside it with a judge's gavel that slams down,
// red "slot machine" glow, then the scroll stops, a moon sets a night curfew, and a green screen-time ring closes.
// No app logos: generic play triangles and hearts only.
// beats: hook | fine | harm | orders | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.012);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .3, metalness: .8 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 100, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  const HUES = ['#2a6f97', '#7b3fa0', '#a03f5c', '#2f8f6f', '#a0783f', '#3f55a0'];
  const feedTex = HUES.map((c, i) => U.canvasTex(256, 448, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, c); g.addColorStop(1, '#05080c');
    x.fillStyle = g; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,.85)'; x.beginPath(); x.moveTo(108, 180); x.lineTo(108, 268); x.lineTo(176, 224); x.fill();
    x.font = '900 40px Inter'; x.fillStyle = '#ff5a6a'; x.fillText('♥', 200, 300); x.fillStyle = '#eef3f5'; x.font = '700 22px Inter'; x.fillText((i + 1) * 12 + 'K', 196, 330);
    x.fillStyle = 'rgba(255,255,255,.6)'; x.fillRect(20, 380, 150, 12); x.fillRect(20, 402, 100, 12); }));
  // feed tower: 3 columns of panels
  const N = 30, panels = [], PW = 5.6, PH = 9.8, GAP = 10.6;
  for (let i = 0; i < N; i++) { const col = i % 3;
    const m = new THREE.Mesh(new U.RoundedBoxGeometry(PW, PH, .35, 3, .4), [0, 0, 0, 0, 0, 0].map((_, f) => f === 4 ? new THREE.MeshBasicMaterial({ map: feedTex[i % 6], toneMapped: false }) : new THREE.MeshStandardMaterial({ color: 0x141e28, metalness: .6 })));
    scene.add(m); panels.push({ m, col, row: Math.floor(i / 3) }); }
  const frame = new THREE.Mesh(new THREE.BoxGeometry(20, 44, .3), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false, transparent: true, opacity: .12 })); frame.position.set(-6, 21, -.6); scene.add(frame);
  // euro coin stack
  const coinTex = U.canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#d9a92c'; x.beginPath(); x.arc(128, 128, 124, 0, 7); x.fill(); x.strokeStyle = '#a87a12'; x.lineWidth = 12; x.beginPath(); x.arc(128, 128, 100, 0, 7); x.stroke();
    x.fillStyle = '#7a5608'; x.font = '900 130px Inter'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('€', 128, 136); });
  const NC = 40, coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(2.4, 2.4, .55, 40), [new THREE.MeshStandardMaterial({ color: 0xd9a92c, metalness: .9, roughness: .3, emissive: 0x3a2800 }), new THREE.MeshStandardMaterial({ map: coinTex, metalness: .6, roughness: .35 }), new THREE.MeshStandardMaterial({ map: coinTex, metalness: .6, roughness: .35 })], NC);
  scene.add(coins);
  const M4 = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(1, 1, 1);
  // gavel
  const gavel = new THREE.Group(); scene.add(gavel);
  const gm = new THREE.MeshStandardMaterial({ color: 0x5a3418, metalness: .2, roughness: .5 });
  const head = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 6, 24), gm); head.rotation.z = Math.PI / 2; gavel.add(head);
  [-2.6, 2.6].forEach(x0 => { const b = new THREE.Mesh(new THREE.CylinderGeometry(1.75, 1.75, .5, 24), new THREE.MeshStandardMaterial({ color: 0xd9a92c, metalness: .9, roughness: .3 })); b.rotation.z = Math.PI / 2; b.position.x = x0; gavel.add(b); });
  const handle = new THREE.Mesh(new THREE.CylinderGeometry(.45, .45, 10, 12), gm); handle.position.y = 5; gavel.add(handle);
  // moon + ring
  const moon = new THREE.Mesh(new THREE.SphereGeometry(3, 32, 20), new THREE.MeshBasicMaterial({ color: 0xdfe8ff, toneMapped: false })); moon.position.set(-6, 48, -6); scene.add(moon);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(8, .5, 12, 120), new THREE.MeshBasicMaterial({ color: 0x3ee08f, toneMapped: false })); ring.position.set(-6, 24, 1.2); scene.add(ring);
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const key = new THREE.PointLight(0x38d6cc, 80, 90); key.position.set(0, 24, 26); scene.add(key);
  const red = new THREE.PointLight(0xff3b4a, 0, 50); red.position.set(-6, 20, 10); scene.add(red);
  const gold = new THREE.PointLight(0xffd23f, 0, 40); gold.position.set(12, 14, 10); scene.add(gold);
  U.particles(600, 120, 60, 0x9fd8e8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tHook = bStart('hook'), tF = bStart('fine'), tH = bStart('harm'), tO = bStart('orders'), tSafe = bStart('safe');
  const hookDur = TL.segments[0].dur;
  // scroll offset: fast and accelerating until orders+1s, then eases to a stop (closed form)
  const tStop = tO + 1.0;
  const scrollAt = t => { const tt = Math.min(t, tStop); let s = 6 * tt + .25 * tt * tt; if (t > tStop) { const v0 = 6 + .5 * tStop, d = Math.min(t - tStop, 1.6); s += v0 * (d - d * d / 3.2); } return s; };
  return {
    update(t, si, lt, dur, beat) {
      const off = scrollAt(t), ph = Math.floor(t * 5) % 2, harm = t >= tH && t < tO + .5;
      panels.forEach(p => { const y = ((p.row * GAP - off) % (GAP * 10) + GAP * 10) % (GAP * 10) - GAP * 1.2;
        p.m.position.set(-6 + (p.col - 1) * 6.4, y, p.col === 1 ? .4 : 0); });
      frame.material.color.set(t >= tSafe ? 0x3ee08f : harm ? (ph ? 0xff3b4a : 0x7a1a22) : 0x38d6cc); frame.material.opacity = harm ? .22 : .12;
      red.intensity = harm ? (ph ? 110 : 40) : 0;
      // coins rise in the fine beat (and the hook slam)
      const nShow = Math.floor(NC * U.ease(U.seg(t, tHook + hookDur * .5, tF + 1.6)));
      for (let i = 0; i < NC; i++) { const vis = i < nShow ? 1 : 0; const st = Math.floor(i / 20), lv = i % 20;
        v.set(12 + st * 5.4, .3 + lv * .58, 2 - st * 1.5); sc.setScalar(vis ? 1 : 1e-4); q.setFromEuler(new THREE.Euler(0, i * .4, 0)); M4.compose(v, q, sc); coins.setMatrixAt(i, M4); }
      coins.instanceMatrix.needsUpdate = true;
      gold.intensity = nShow > 0 ? 140 : 0;
      // gavel slams at fine start + .4
      const slamT = tF + .35, up = t < slamT ? U.ease(U.seg(t, tF - .3, slamT - .1)) : 0, hit = U.seg(t, slamT - .1, slamT);
      const ang = t < slamT - .1 ? -1.1 * up : -1.1 * (1 - hit); gavel.position.set(16, 14 + (t >= slamT ? Math.exp(-(t - slamT) * 6) * Math.sin((t - slamT) * 30) * .4 : 0), 6); gavel.rotation.set(0, -.4, ang);
      gavel.visible = t >= tF - .3 && t < tO;
      const ms = U.spring(U.seg(t, tO + 1.2, tO + 2)); moon.scale.setScalar(ms + 1e-4); moon.position.y = 48 - ms * 2;
      const rk = U.ease(U.seg(t, tSafe + .3, tSafe + 2.4)); ring.scale.setScalar(rk + 1e-4); ring.rotation.z = -t * .4;
      key.color.set(t >= tSafe ? 0x3ee08f : 0x38d6cc);
      if (beat === 'hook') { cam.position.set(-6 + Math.sin(t * .5) * 4, 22, 30 - lt * 1.5); cam.lookAt(-2, 20, 0); }
      else if (beat === 'fine') { cam.position.set(20 - lt * .5, 15, 46); cam.lookAt(13, 9, 2); }
      else if (beat === 'harm') { cam.position.set(-12 + lt, 20, 24); cam.lookAt(-6, 20, 0); }
      else if (beat === 'orders') { cam.position.set(-6 + Math.sin(t * .3) * 5, 30, 40); cam.lookAt(-6, 26, 0); }
      else { cam.position.set(-6 + Math.sin(t * .25) * 6, 21, 40 - (lt || 0) * .6); cam.lookAt(-4, 20, 0); }
      U.bloom.threshold = .6; U.bloom.strength = .55;
    }
  };
}
