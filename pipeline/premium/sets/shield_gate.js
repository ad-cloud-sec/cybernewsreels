// Security company breached: a glowing hex-shield dome guards a portal building with gate servers around it.
// One gate server flashes red, a crack runs up the dome, login cards stream out of the hole into the dark.
// Then the stolen cards grey out and drop (passwords reset), fresh green keys orbit, dome turns green.
// beats: hook | breach | taken | reset | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.02);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .22, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(240, 96, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // portal building
  const winTex = U.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h);
    for (let r = 0; r < 30; r++) for (let c = 0; c < 6; c++) if (U.rnd() < .55) { x.fillStyle = U.rnd() < .85 ? '#38d6cc' : '#eef3f5'; x.fillRect(c * 42 + 10, r * 17 + 4, 24, 8); } });
  const bM = new THREE.MeshStandardMaterial({ color: 0x0e1b24, emissive: 0xffffff, emissiveMap: winTex, emissiveIntensity: .9, map: winTex, metalness: .5, roughness: .35 });
  const bld = new THREE.Mesh(new THREE.BoxGeometry(7, 15, 7), bM); bld.position.y = 7.5; scene.add(bld);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(5.2, 3, 4), new THREE.MeshStandardMaterial({ color: 0x0e1b24, emissive: 0x38d6cc, emissiveIntensity: .6 })); roof.position.y = 16.5; roof.rotation.y = Math.PI / 4; scene.add(roof);
  // dome shield (hex-ish wire + soft shell)
  const domeG = new THREE.IcosahedronGeometry(16, 2);
  const wireM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: .55, toneMapped: false });
  const dome = new THREE.Mesh(domeG, wireM); dome.scale.y = .78; scene.add(dome);
  const shellM = new THREE.MeshStandardMaterial({ color: 0x0b2a30, emissive: 0x38d6cc, emissiveIntensity: .25, transparent: true, opacity: .12, side: THREE.DoubleSide, depthWrite: false });
  const shell = new THREE.Mesh(domeG, shellM); shell.scale.copy(dome.scale); scene.add(shell);
  // crack on the dome (front), grows during breach
  const crackPts = []; let p = new THREE.Vector3(0, 1.2, 15.4);
  for (let i = 0; i < 14; i++) { crackPts.push(p.clone()); p = p.clone().add(new THREE.Vector3((U.rnd() - .5) * 2.4, 1.0, -.35)); }
  const crackCurve = new THREE.CatmullRomCurve3(crackPts);
  const crackM = new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false });
  const crack = new THREE.Mesh(new THREE.TubeGeometry(crackCurve, 80, .16, 6), crackM); scene.add(crack);
  // gate servers on a ring
  const NG = 8, gates = [];
  const gTex = U.canvasTex(64, 192, (x, w, h) => { x.fillStyle = '#26333e'; x.fillRect(0, 0, w, h); for (let r = 0; r < 8; r++) { x.fillStyle = '#0b1219'; x.fillRect(6, 8 + r * 22, w - 12, 14); } });
  for (let i = 0; i < NG; i++) {
    const a = Math.PI / 2 + i / NG * Math.PI * 2;
    const m = new THREE.MeshStandardMaterial({ map: gTex, color: 0x9fb3bd, emissive: 0x38d6cc, emissiveIntensity: .35, metalness: .5, roughness: .4 });
    const g = new THREE.Mesh(new THREE.BoxGeometry(2, 5, 2), m); g.position.set(Math.cos(a) * 11, 2.5, Math.sin(a) * 11); g.lookAt(0, 2.5, 0); scene.add(g);
    gates.push({ g, m, a });
  }
  // login cards (instanced): stream out of the front gate through the crack
  const NC = 44; const cardTex = U.canvasTex(256, 160, (x, w, h) => { x.fillStyle = '#ffd23f'; x.fillRect(0, 0, w, h); x.fillStyle = '#04070c';
    x.beginPath(); x.arc(52, 70, 26, 0, 7); x.fill(); x.fillRect(26, 104, 52, 34); x.fillRect(100, 40, 130, 16); x.fillRect(100, 74, 90, 16);
    for (let i = 0; i < 6; i++) { x.beginPath(); x.arc(110 + i * 22, 122, 7, 0, 7); x.fill(); } });
  const cardM = new THREE.MeshBasicMaterial({ map: cardTex, side: THREE.DoubleSide, transparent: true, opacity: .9 });
  const cards = new THREE.InstancedMesh(new THREE.PlaneGeometry(2.2, 1.4), cardM, NC); scene.add(cards);
  const ci = []; for (let i = 0; i < NC; i++) ci.push({ ph: U.rnd(), sp: .25 + U.rnd() * .25, x: (U.rnd() - .5) * 18, y: 4 + U.rnd() * 12, r: U.rnd() * 6 });
  // fresh keys orbiting during reset/safe
  const NK = 10, keyG = new THREE.Group(); scene.add(keyG); const keys = [];
  const keyM = new THREE.MeshStandardMaterial({ color: 0x1a3a2a, emissive: 0x3ee08f, emissiveIntensity: 1.2, metalness: .6, roughness: .3 });
  for (let i = 0; i < NK; i++) { const k = new THREE.Group();
    const ring = new THREE.Mesh(new THREE.TorusGeometry(.55, .16, 10, 26), keyM); const sh = new THREE.Mesh(new THREE.BoxGeometry(1.6, .24, .24), keyM); sh.position.x = 1.3;
    const t1 = new THREE.Mesh(new THREE.BoxGeometry(.2, .5, .22), keyM); t1.position.set(1.8, -.3, 0); k.add(ring, sh, t1); keyG.add(k); keys.push(k); }
  // lights
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const teal = new THREE.PointLight(0x38d6cc, 60, 60); teal.position.set(0, 18, 10); scene.add(teal);
  const alarm = new THREE.PointLight(0xff2e44, 0, 50); alarm.position.set(0, 4, 14); scene.add(alarm);
  const green = new THREE.PointLight(0x3ee08f, 0, 60); green.position.set(0, 16, 0); scene.add(green);
  U.particles(600, 120, 30, 0x9fd8e8, .06);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tBreach = bStart('breach'), tTaken = bStart('taken'), tReset = bStart('reset'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3(), cr = new THREE.Color();
  return {
    update(t, si, lt, dur, beat, seg) {
      const br = U.seg(t, tBreach, tBreach + 1.2), reset = U.seg(t, tReset, tReset + 1.5), safe = t >= tSafe;
      const ph = Math.floor(t * 5) % 2;
      // gates: front gate (index 0) goes red on breach
      gates.forEach((g, i) => { const hot = i === 0 && t >= tBreach && t < tReset;
        g.m.emissive.set(hot ? 0xff2e44 : (t >= tReset ? 0x3ee08f : 0x38d6cc)); g.m.emissiveIntensity = hot ? (ph ? 1.6 : .7) : .4; });
      // dome colour: teal -> red flicker -> green
      const domeCol = t < tBreach ? 0x38d6cc : t < tReset ? 0xff3b4a : 0x3ee08f;
      wireM.color.set(domeCol); shellM.emissive.set(domeCol);
      wireM.opacity = t >= tBreach && t < tReset ? .35 + .25 * ph : .55;
      dome.rotation.y = shell.rotation.y = t * .05;
      // crack grows, then heals
      crack.geometry.setDrawRange(0, Math.floor(U.ease(br) * (1 - reset) * 80 * 6 * 6));
      crack.visible = br > 0 && reset < 1;
      alarm.intensity = t >= tBreach && t < tReset ? (ph ? 90 : 25) : 0;
      teal.intensity = t < tBreach ? 60 : 20; green.intensity = 80 * reset;
      // cards: fly out of the front during taken, grey + drop during reset
      const out = t >= tBreach + .6;
      ci.forEach((c, i) => {
        const age = Math.max(0, t - (tBreach + .6) - c.ph * 2);
        const fly = (age * c.sp) % 1.2;
        v.set(c.x * fly, 2 + c.y * fly, 15 + fly * 30);
        if (t >= tReset) { const d = t - tReset; v.y = Math.max(.2, v.y - d * d * 8); }
        e.set(t * 1.5 + c.r, t + c.r, 0); q.setFromEuler(e);
        M.compose(v, q, out && age > 0 ? s1 : s0); cards.setMatrixAt(i, M);
      });
      cards.instanceMatrix.needsUpdate = true;
      cardM.color.set(t >= tReset ? 0x3a434a : 0x8a7a3a);
      // keys orbit
      keys.forEach((k, i) => { const a = i / NK * Math.PI * 2 + t * .6; const s = U.spring(U.seg(t, tReset + .3 + i * .08, tReset + .9 + i * .08));
        k.position.set(Math.cos(a) * 9, 12 + Math.sin(t * 2 + i) * .8, Math.sin(a) * 9); k.rotation.set(0, -a, Math.sin(t + i) * .4); k.scale.setScalar(s * 1.4 + 1e-4); });
      bM.emissiveIntensity = t >= tBreach && t < tReset ? .45 : .9;
      // camera
      if (beat === 'hook') { cam.position.set(Math.sin(t * .25) * 8, 10, 46 - t * 1.2); cam.lookAt(0, 8, 0); }
      else if (beat === 'breach') { cam.position.set(6 + Math.sin(t * .4) * 2, 6, 34 - lt * .8); cam.lookAt(0, 6, 12); }
      else if (beat === 'taken') { cam.position.set(-12 + lt * 1.2, 13, 62); cam.lookAt(0, 9, 20); }
      else if (beat === 'reset') { cam.position.set(Math.sin(t * .3) * 20, 18, 30); cam.lookAt(0, 9, 0); }
      else { const a = t * .18; cam.position.set(Math.sin(a) * 36, 16, Math.cos(a) * 36); cam.lookAt(0, 8, 0); }
      U.bloom.threshold = .55; U.bloom.strength = .6;
    }
  };
}
