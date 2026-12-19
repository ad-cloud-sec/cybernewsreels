// Energy company cyberattack hits petrol stations: a forecourt of fuel pumps with card-terminal screens, linked by
// glowing data cables to a refinery (tanks + towers) behind. Card screens flip red "DECLINED", the refinery's cables
// snap and a ring isolates it ("island mode") while its flare keeps burning, a row of far pumps goes dark, then green
// "CASH / BACKUP" and finally everything restores green.
// beats: hook | cards | island | stations | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.009);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .8 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 100, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  const scrTex = (top, big, c) => U.canvasTex(256, 320, (x, w, h) => { x.fillStyle = '#060c12'; x.fillRect(0, 0, w, h);
    x.strokeStyle = c; x.lineWidth = 10; x.strokeRect(8, 8, w - 16, h - 16); x.fillStyle = c; x.textAlign = 'center';
    x.font = '800 34px Inter'; x.fillText(top, w / 2, 80); x.font = '900 ' + (big.length > 6 ? 46 : 64) + 'px Inter'; x.fillText(big, w / 2, 190);
    x.fillStyle = c; x.globalAlpha = .5; for (let i = 0; i < 3; i++) x.fillRect(50 + i * 60, 240, 40, 30); });
  const T = { ok: scrTex('PAY', 'CARD ✓', '#38d6cc'), bad: scrTex('ERROR', 'DECLINED', '#ff3b4a'), off: scrTex('', '', '#1a2228'),
    cash: scrTex('PAY BY', 'CASH', '#ffd23f'), green: scrTex('PAY', 'CARD ✓', '#3ee08f') };
  // canopy
  const canopy = new THREE.Mesh(new THREE.BoxGeometry(18, 1.2, 10), new THREE.MeshStandardMaterial({ color: 0x0e1820, emissive: 0x38d6cc, emissiveIntensity: .25, metalness: .6, roughness: .3 }));
  canopy.position.set(0, 13, 4); scene.add(canopy);
  const strip = new THREE.Mesh(new THREE.BoxGeometry(18.4, .35, 10.4), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); strip.position.set(0, 12.3, 4); scene.add(strip);
  [-8.5, 8.5].forEach(xp => { const p = new THREE.Mesh(new THREE.BoxGeometry(1, 13, 1), new THREE.MeshStandardMaterial({ color: 0x1a2630, metalness: .7 })); p.position.set(xp, 6.5, 4); scene.add(p); });
  // pumps
  const pumps = [];
  const PX = [-3.6, 3.6];
  PX.forEach((px, i) => {
    const g = new THREE.Group(); g.position.set(px, 0, 4); scene.add(g);
    const body = new THREE.Mesh(new U.RoundedBoxGeometry(4, 8, 2.4, 4, .3), new THREE.MeshStandardMaterial({ color: 0x16222c, metalness: .55, roughness: .35 }));
    body.position.y = 4; g.add(body);
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(3, 3.75), new THREE.MeshBasicMaterial({ map: T.ok, toneMapped: false })); scr.position.set(0, 5.4, 1.22); g.add(scr);
    const hose = new THREE.Mesh(new THREE.TorusGeometry(1.2, .14, 8, 24, Math.PI), new THREE.MeshStandardMaterial({ color: 0x0b1116 })); hose.position.set(2.1, 3.5, 0); hose.rotation.z = -Math.PI / 2; g.add(hose);
    pumps.push({ g, scr });
  });
  // far station row (Lithuania): small pumps with light caps
  const NF = 6, far = [];
  for (let i = 0; i < NF; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(2.6, 5, 1.6), new THREE.MeshStandardMaterial({ color: 0x101a22, emissive: 0x38d6cc, emissiveIntensity: .9 }));
    m.position.set(-10 + i * 4, 2.5, -20); scene.add(m); far.push(m); }
  // refinery behind
  const ref = new THREE.Group(); ref.position.set(0, 0, -48); scene.add(ref);
  const mtl = new THREE.MeshStandardMaterial({ color: 0x1a2832, metalness: .6, roughness: .35, emissive: 0x1a5a60, emissiveIntensity: .9 });
  const refL = new THREE.PointLight(0x38d6cc, 60, 60); refL.position.set(0, 16, -30); scene.add(refL);
  [[-9, 3.6, 7], [-1, 4.2, 9], [6.5, 3, 6]].forEach(([x, r, h]) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 32), mtl); c.position.set(x, h / 2, 0); ref.add(c); });
  [[11.5, 1.2, 22], [14.5, .9, 17]].forEach(([x, r, h]) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r * .7, r, h, 16), mtl); c.position.set(x, h / 2, 2); ref.add(c); });
  const flare = new THREE.Mesh(new THREE.SphereGeometry(1.4, 16, 12), new THREE.MeshBasicMaterial({ color: 0xffa040, toneMapped: false })); flare.position.set(11.5, 23.2, 2); ref.add(flare);
  const flareL = new THREE.PointLight(0xffa040, 40, 40); flareL.position.set(11.5, 25, 4); ref.add(flareL);
  // isolation ring
  const ring = new THREE.Mesh(new THREE.TorusGeometry(17, .45, 8, 96), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false, transparent: true }));
  ring.rotation.x = Math.PI / 2; ring.position.set(0, .6, -48); scene.add(ring);
  // data cables refinery -> pumps (dashed glow), each with a pulse
  const cables = [];
  PX.forEach((px, i) => {
    const a = new THREE.Vector3(px * 1.5, 7, -44), b = new THREE.Vector3(px, 12, 2);
    const curve = new THREE.QuadraticBezierCurve3(a, new THREE.Vector3(px * .9, 22, -20), b);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, .18, 6), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false, transparent: true }));
    scene.add(tube);
    const dot = new THREE.Mesh(new THREE.SphereGeometry(.45, 10, 8), new THREE.MeshBasicMaterial({ color: 0xeef3f5, toneMapped: false })); scene.add(dot);
    cables.push({ tube, curve, dot });
  });
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .75));
  const key = new THREE.PointLight(0x38d6cc, 90, 80); key.position.set(0, 11, 14); scene.add(key);
  const red = new THREE.PointLight(0xff3b4a, 0, 50); red.position.set(0, 10, 12); scene.add(red);
  U.particles(600, 140, 45, 0x9fd8e8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tHook = bStart('hook'), tCards = bStart('cards'), tIs = bStart('island'), tSt = bStart('stations'), tSafe = bStart('safe');
  const hookDur = TL.segments[0].dur;
  return {
    update(t, si, lt, dur, beat) {
      const declined = t >= tHook + hookDur * .5, safe = t >= tSafe, ph = Math.floor(t * 4) % 2;
      const cashOn = t >= tSafe + 2.2;
      pumps.forEach((p, i) => {
        let tex = T.ok;
        if (declined) tex = T.bad;
        if (safe) tex = cashOn ? T.green : (i % 2 ? T.cash : T.bad);
        if (declined && !safe && t < tCards + .3 && i > 1 && t < tHook + hookDur * .5 + .4 * i) tex = T.ok;
        p.scr.material.map = tex;
      });
      const isl = U.seg(t, tIs + .2, tIs + 1.4), heal = U.seg(t, tSafe + 1.6, tSafe + 3);
      cables.forEach((c, i) => { const cut = Math.max(0, isl - heal); c.tube.material.opacity = 1 - cut * .92;
        c.tube.material.color.set(safe && heal > .5 ? 0x3ee08f : declined ? 0xff3b4a : 0x38d6cc);
        const u = ((t * .5 + i * .27) % 1); c.dot.position.copy(c.curve.getPoint(u)); c.dot.visible = cut < .5; });
      ring.material.opacity = Math.max(0, isl - heal) * (.6 + .4 * ph); ring.scale.setScalar(1 + .03 * Math.sin(t * 3));
      flare.scale.setScalar(1 + .25 * Math.sin(t * 9) + .1 * Math.sin(t * 23));
      const dark = U.seg(t, tSt + .2, tSt + 1.6), back = U.seg(t, tSafe + 1, tSafe + 2.6);
      far.forEach((m, i) => { const off = U.seg(dark * NF, i, i + 1) * (1 - back);
        m.material.emissive.set(back > .1 ? 0x3ee08f : 0x38d6cc); m.material.emissiveIntensity = .9 * (1 - off) + .04; });
      strip.material.color.set(safe ? (heal > .5 ? 0x3ee08f : 0xffd23f) : declined ? (ph ? 0xff3b4a : 0x7a1a22) : 0x38d6cc);
      red.intensity = declined && !safe ? (ph ? 90 : 30) : 0;
      key.color.set(safe && heal > .5 ? 0x3ee08f : 0x38d6cc);
      // camera
      if (beat === 'hook') { cam.position.set(Math.sin(t * .4) * 2, 6.5, 30 - lt * 1.2); cam.lookAt(0, 6.5, 4); }
      else if (beat === 'cards') { cam.position.set(-5 + lt * .8, 12, 40); cam.lookAt(0, 6, -6); }
      else if (beat === 'island') { cam.position.set(6 - lt * .8, 28, 16); cam.lookAt(1, 7, -46); }
      else if (beat === 'stations') { cam.position.set(-3 + lt * .6, 9, 24); cam.lookAt(0, 3, -20); }
      else { cam.position.set(Math.sin(t * .2) * 5, 11, 40 - (lt || 0) * .6); cam.lookAt(0, 6, -8); }
      U.bloom.threshold = .6; U.bloom.strength = .55;
    }
  };
}
