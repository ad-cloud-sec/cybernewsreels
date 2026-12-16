// Insurers hit one after another: a skyline of tall glass towers, lit teal. Tower by tower the windows
// cut out and red alarm light pulses (Principal, then Athene). A third tower goes dark under a yellow "?" beacon
// (Allstate: shut down on purpose, cause not said). At the end the lights come back on in green, floor by floor.
// beats: hook | principal | athene | allstate | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.018);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .2, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 120, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  const mkTex = (c1, c2, dens) => U.canvasTex(256, 1024, (x, w, h) => { x.fillStyle = '#060b10'; x.fillRect(0, 0, w, h);
    for (let r = 0; r < 64; r++) for (let c = 0; c < 6; c++) if (U.rnd() < dens) { x.fillStyle = U.rnd() < .85 ? c1 : c2; x.fillRect(c * 42 + 8, r * 16 + 3, 28, 9); } });
  const texOn = mkTex('#38d6cc', '#eef3f5', .62), texRed = mkTex('#ff3b4a', '#ff7a3a', .35), texGreen = mkTex('#3ee08f', '#eef3f5', .6);
  // three hero towers + background skyline
  const hero = [];
  const HX = [-14, 0, 14], HH = [34, 40, 31];
  for (let i = 0; i < 3; i++) {
    const m = new THREE.MeshStandardMaterial({ color: 0x0b141b, map: texOn, emissive: 0xffffff, emissiveMap: texOn, emissiveIntensity: 1, metalness: .6, roughness: .3 });
    const tw = new THREE.Mesh(new THREE.BoxGeometry(8, HH[i], 8), m); tw.position.set(HX[i], HH[i] / 2, 0); scene.add(tw);
    const cap = new THREE.Mesh(new THREE.BoxGeometry(8.6, .6, 8.6), new THREE.MeshStandardMaterial({ color: 0x0e1b24, emissive: 0x38d6cc, emissiveIntensity: .8 })); cap.position.set(HX[i], HH[i] + .3, 0); scene.add(cap);
    const beacon = new THREE.PointLight(0xff2e44, 0, 40); beacon.position.set(HX[i], HH[i] + 4, 6); scene.add(beacon);
    hero.push({ tw, m, cap, beacon, h: HH[i] });
  }
  // background skyline (instanced)
  const NB = 40, bg = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ color: 0x0b141b, map: texOn, emissive: 0xffffff, emissiveMap: texOn, emissiveIntensity: .35, metalness: .5, roughness: .4 }), NB);
  const M = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3();
  for (let i = 0; i < NB; i++) { const h = 8 + U.rnd() * 22; v.set((U.rnd() - .5) * 120, h / 2, -20 - U.rnd() * 50); sc.set(5 + U.rnd() * 4, h, 5 + U.rnd() * 4); M.compose(v, q, sc); bg.setMatrixAt(i, M); }
  scene.add(bg);
  // "?" beacon above tower 3
  const qTex = U.canvasTex(256, 256, (x, w, h) => { x.fillStyle = 'rgba(0,0,0,0)'; x.fillRect(0, 0, w, h); x.font = '900 220px Inter'; x.fillStyle = '#ffd23f'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('?', 128, 140); });
  const qm = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), new THREE.MeshBasicMaterial({ map: qTex, transparent: true, toneMapped: false, depthWrite: false }));
  qm.position.set(HX[2], HH[2] + 7, 2); scene.add(qm);
  // alarm sweep particles
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .7));
  const key = new THREE.PointLight(0x38d6cc, 70, 90); key.position.set(0, 30, 30); scene.add(key);
  const yel = new THREE.PointLight(0xffd23f, 0, 40); yel.position.set(HX[2], HH[2] + 6, 8); scene.add(yel);
  U.particles(700, 140, 50, 0x9fd8e8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tP = bStart('principal'), tA = bStart('athene'), tS = bStart('allstate'), tSafe = bStart('safe');
  const offAt = [tP + .3, tA + .3, tS + .3];
  return {
    update(t, si, lt, dur, beat, seg) {
      const ph = Math.floor(t * 4) % 2, safe = t >= tSafe;
      hero.forEach((h, i) => {
        const off = U.seg(t, offAt[i], offAt[i] + .9);
        if (safe) { const g = U.seg(t, tSafe + i * .35, tSafe + i * .35 + 1.2); h.m.map = h.m.emissiveMap = g > .02 ? texGreen : (i < 2 ? texRed : texOn); h.m.emissiveIntensity = i < 2 && g <= .02 ? .5 : .3 + .8 * g; }
        else if (i < 2) { h.m.map = h.m.emissiveMap = off > .5 ? texRed : texOn; h.m.emissiveIntensity = off > .5 ? (.35 + .35 * ph) : 1 - off * .6; }
        else { h.m.map = h.m.emissiveMap = texOn; h.m.emissiveIntensity = 1 - off * .93; }
        h.m.needsUpdate = false;
        h.beacon.color.set(i === 2 ? 0xffd23f : 0xff2e44);
        h.beacon.intensity = safe ? 0 : (off > 0 ? (i === 2 ? 40 : (ph ? 120 : 30)) : 0);
        h.cap.material.emissive.set(safe ? 0x3ee08f : off > .5 ? (i === 2 ? 0xffd23f : 0xff3b4a) : 0x38d6cc);
      });
      const qk = U.spring(U.seg(t, offAt[2] + .6, offAt[2] + 1.4)) * (safe ? 1 - U.seg(t, tSafe, tSafe + .6) : 1);
      qm.scale.setScalar(qk + 1e-4); qm.position.y = HH[2] + 7 + Math.sin(t * 2) * .4; qm.lookAt(cam.position); yel.intensity = 60 * qk;
      key.color.set(safe ? 0x3ee08f : 0x38d6cc);
      // camera tracks the tower in trouble
      let fx = 0, fy = 18;
      if (beat === 'principal') fx = HX[0]; else if (beat === 'athene') fx = HX[1]; else if (beat === 'allstate') { fx = HX[2]; fy = 26; }
      const d = beat === 'hook' ? 70 - lt * 3 : beat === 'safe' || beat === 'outro' ? 64 : 42;
      cam.position.set(fx * .6 + Math.sin(t * .25) * 6, beat === 'hook' ? 10 + lt * 1.5 : 14, d);
      cam.lookAt(fx, beat === 'hook' || beat === 'safe' ? 20 : fy, 0);
      U.bloom.threshold = .55; U.bloom.strength = .6;
    }
  };
}
