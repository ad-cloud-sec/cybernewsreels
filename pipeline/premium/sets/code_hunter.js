// AI bug hunter: a titanium AI core hovers over a city of code blocks. A scan beam sweeps the code and red
// bug markers pop up (zero-days found), then the markers flip green one by one (patched). A cage of bars rises
// around the core (access restricted to vetted defenders), red attack shards bounce off it, all turns green.
// beats: hook | what | found | chrome | locked | why | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.022);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .22, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(240, 120, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);

  // code city: instanced blocks with a code-line texture
  const codeTex = U.canvasTex(128, 256, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h);
    for (let r = 0; r < 22; r++) { const ind = (U.rnd() * 3 | 0) * 12; x.fillStyle = U.rnd() < .8 ? '#38d6cc' : '#eef3f5'; x.fillRect(10 + ind, r * 11 + 4, 20 + U.rnd() * 70, 5); } });
  const N = 13, NB = N * N, sp = 2.3;
  const blk = new THREE.InstancedMesh(new THREE.BoxGeometry(1.8, 1, 1.8),
    new THREE.MeshStandardMaterial({ map: codeTex, emissive: 0xffffff, emissiveMap: codeTex, emissiveIntensity: .75, metalness: .4, roughness: .4 }), NB);
  scene.add(blk);
  const B = [], M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const x = (i - (N - 1) / 2) * sp, z = (j - (N - 1) / 2) * sp, d = Math.hypot(x, z);
    const h = .5 + U.rnd() * 2.6 + Math.max(0, 3 - d * .2);
    B.push({ x, z, h }); M.compose(v.set(x, h / 2, z), q.identity(), sc.set(1, h, 1)); blk.setMatrixAt(B.length - 1, M);
  }
  const cTeal = new THREE.Color(0x6fb8b4), cRed = new THREE.Color(0xff3b4a), cGreen = new THREE.Color(0x3ee08f);
  B.forEach((b, i) => blk.setColorAt(i, cTeal));

  // bug markers on chosen blocks
  const NM = 34, picks = [];
  while (picks.length < NM) { const i = U.rnd() * NB | 0; const b = B[i]; if (!picks.includes(i) && Math.hypot(b.x, b.z) > 3) picks.push(i); }
  const mk = new THREE.InstancedMesh(new THREE.OctahedronGeometry(.55, 0), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), NM); scene.add(mk);
  for (let k = 0; k < NM; k++) mk.setColorAt(k, cRed);
  const mkInfo = picks.map((i, k) => ({ i, k, ph: U.rnd() * 6 }));

  // titanium AI core
  const core = new THREE.Group(); core.position.set(0, 10, 0); scene.add(core);
  const ti = new THREE.MeshPhysicalMaterial({ color: 0x8e979e, metalness: .85, roughness: .45, clearcoat: .2, flatShading: true });
  const shell = new THREE.Mesh(new THREE.IcosahedronGeometry(2.4, 1), ti); core.add(shell);
  const innerM = new THREE.MeshBasicMaterial({ color: 0x23a39b, toneMapped: false });
  const inner = new THREE.Mesh(new THREE.IcosahedronGeometry(1.35, 2), innerM); core.add(inner);
  const rings = [0, 1].map(k => { const r = new THREE.Mesh(new THREE.TorusGeometry(3.0 + k * .6, .07, 8, 160), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); core.add(r); return r; });

  // scan beam (cone from core to the code)
  const beamM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .16, depthWrite: false, side: THREE.DoubleSide, toneMapped: false });
  const beam = new THREE.Mesh(new THREE.ConeGeometry(2.6, 1, 48, 1, true), beamM); scene.add(beam);
  const spot = new THREE.Mesh(new THREE.RingGeometry(2.2, 2.6, 48), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false, side: THREE.DoubleSide })); spot.rotation.x = -Math.PI / 2; scene.add(spot);

  // cage of bars around the core
  const NBR = 28, bars = new THREE.InstancedMesh(new THREE.CylinderGeometry(.09, .09, 1, 8), new THREE.MeshStandardMaterial({ color: 0xffd23f, emissive: 0xffd23f, emissiveIntensity: .4, metalness: .6, roughness: .3 }), NBR); scene.add(bars);
  const ringT = new THREE.Mesh(new THREE.TorusGeometry(5.6, .14, 8, 160), new THREE.MeshBasicMaterial({ color: 0xffd23f, toneMapped: false })); ringT.rotation.x = Math.PI / 2; scene.add(ringT);
  const ringB = ringT.clone(); ringB.material = ringT.material; scene.add(ringB);

  // attack shards
  const NS = 60, sh = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(.4, 0), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false }), NS); scene.add(sh);
  const shI = []; for (let i = 0; i < NS; i++) { const a = U.rnd() * 6.28; shI.push({ a, y: 6 + U.rnd() * 8, d: U.rnd() * 3.2, r0: 26 + U.rnd() * 10 }); }

  scene.add(new THREE.HemisphereLight(0x9fd8ff, 0x05070a, .8));
  const key = new THREE.SpotLight(0xdff6ff, 420, 90, .6, .5, 1.2); key.position.set(-10, 26, 16); scene.add(key, key.target);
  const coreL = new THREE.PointLight(0x38d6cc, 60, 40); core.add(coreL);
  const redL = new THREE.PointLight(0xff2e44, 0, 40); redL.position.set(0, 4, 8); scene.add(redL);
  U.particles(700, 70, 34, 0x5fe8de, .07).position.y = -6;

  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const bEnd = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start + s.dur : 1e9; };
  const tWhat = bStart('what'), tFound = bStart('found'), tChrome = bStart('chrome'), tLock = bStart('locked'), tWhy = bStart('why'), tSafe = bStart('safe');
  const s0 = new THREE.Vector3(0, 0, 0), tmpC = new THREE.Color();

  return {
    update(t, si, lt, dur, beat) {
      const safe = t >= tSafe;
      // beam sweep path during what/found
      const scanning = t >= tWhat && t < tChrome;
      const u = (t - tWhat) * .55;
      const fx = Math.sin(u * 1.3) * 10, fz = Math.cos(u * .9) * 9;
      beam.visible = spot.visible = scanning;
      if (scanning) {
        const top = core.position.clone(), foot = new THREE.Vector3(fx, 3.2, fz), mid = top.clone().add(foot).multiplyScalar(.5);
        const L = top.distanceTo(foot); beam.position.copy(mid); beam.scale.set(1, L, 1);
        beam.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), foot.clone().sub(top).normalize());
        spot.position.set(fx, 3.3, fz); beamM.opacity = .14 + .05 * Math.sin(t * 9);
      }
      // markers: appear during found (staggered), patched during chrome (staggered)
      const fAppear = U.seg(t, tFound, bEnd('found') - .3), fPatch = U.seg(t, tChrome + .3, bEnd('chrome') - .2);
      const nShown = t < tWhat ? 0 : t < tFound ? 4 : Math.max(4, Math.round(fAppear * NM));
      const nPatched = t < tChrome ? 0 : Math.round(fPatch * NM);
      B.forEach((b, i) => blk.setColorAt(i, safe ? tmpC.copy(cTeal).lerp(cGreen, .35) : cTeal));
      mkInfo.forEach((m, k) => {
        const b = B[m.i], on = k < nShown, fixed = k < nPatched || safe;
        const pop = on ? U.spring(U.seg(t, tFound + k / NM * (bEnd('found') - tFound - .3), tFound + k / NM * (bEnd('found') - tFound - .3) + .5)) : 0;
        const s = on ? (t < tFound ? 1 : pop) * (fixed ? .8 : 1 + .15 * Math.sin(t * 6 + m.ph)) : 0;
        v.set(b.x, b.h + 1.3 + .3 * Math.sin(t * 2 + m.ph), b.z); e.set(0, t * 2 + m.ph, 0); q.setFromEuler(e);
        M.compose(v, q, on ? sc.set(s, s, s) : s0); mk.setMatrixAt(k, M); mk.setColorAt(k, fixed ? cGreen : cRed);
        if (on) blk.setColorAt(m.i, fixed ? cGreen : cRed);
      });
      mk.instanceMatrix.needsUpdate = true; mk.instanceColor.needsUpdate = true; blk.instanceColor.needsUpdate = true;
      const redness = nShown > 4 ? (1 - nPatched / NM) : 0;
      redL.intensity = safe ? 0 : redness * (40 + 15 * Math.sin(t * 7));
      // core
      core.position.y = 10 + Math.sin(t * 1.2) * .35;
      shell.rotation.set(t * .25, t * .4, 0); inner.rotation.set(-t * .6, t * .3, 0);
      inner.scale.setScalar(1 + .08 * Math.sin(t * 5));
      rings[0].rotation.set(Math.PI / 2 + Math.sin(t * .7) * .4, t * .8, 0); rings[1].rotation.set(Math.PI / 2.6, -t * .6, Math.cos(t * .5) * .3);
      const cc = safe ? 0x3ee08f : 0x38d6cc; innerM.color.set(safe ? 0x2cb874 : 0x23a39b); rings.forEach(r => r.material.color.set(cc)); coreL.color.set(cc);
      // cage rises during locked, stays after
      const cg = U.easeIO(U.seg(t, tLock + .1, tLock + 1.6));
      const cy = core.position.y, R = 5.6, Hc = 9;
      for (let i = 0; i < NBR; i++) {
        const a = i / NBR * Math.PI * 2 + t * .15;
        const hh = Hc * cg; v.set(Math.cos(a) * R, cy - Hc / 2 + hh / 2 + (1 - cg) * -4, Math.sin(a) * R);
        M.compose(v, q.identity(), cg > .01 ? sc.set(1, Math.max(.01, hh), 1) : s0); bars.setMatrixAt(i, M);
      }
      bars.instanceMatrix.needsUpdate = true;
      ringT.visible = ringB.visible = cg > .01;
      ringB.position.set(0, cy - Hc / 2 + (1 - cg) * -4, 0); ringT.position.set(0, cy - Hc / 2 + Hc * cg + (1 - cg) * -4, 0);
      const barCol = safe ? 0x3ee08f : 0xffd23f; bars.material.color.set(barCol); bars.material.emissive.set(barCol); ringT.material.color.set(barCol);
      // shards attack the cage in why, bounce off
      for (let i = 0; i < NS; i++) {
        const s = shI[i]; const lt2 = t - tWhy - s.d * .5; let r = 1e3;
        if (t >= tWhy && t < tSafe && lt2 > 0) { const cyc = (lt2 % 1.8) / 1.8; r = cyc < .55 ? U.lerp(s.r0, R + .6, cyc / .55) : U.lerp(R + .6, s.r0 * .8, (cyc - .55) / .45); }
        v.set(Math.cos(s.a) * r, s.y, Math.sin(s.a) * r); e.set(t * 4 + i, t * 3, 0); q.setFromEuler(e);
        M.compose(v, q, r < 200 ? sc.set(1, 1, 1) : s0); sh.setMatrixAt(i, M);
      }
      sh.instanceMatrix.needsUpdate = true;
      if (t >= tWhy && t < tSafe) redL.intensity = 30 + 20 * Math.sin(t * 10);
      // camera
      let a = t * .09 + .3, r = 30, y = 15, tgt = new THREE.Vector3(0, 6, 0);
      if (beat === 'hook') { r = U.lerp(44, 27, U.easeIO(U.seg(t, 0, 3))); y = U.lerp(20, 14, U.easeIO(U.seg(t, 0, 3))); tgt.set(0, 13, 0); }
      if (beat === 'what') { r = 28; y = 16; tgt.set(0, 12, 0); }
      if (beat === 'found') { r = U.lerp(30, 36, U.seg(t, tFound, bEnd('found'))); y = 24; tgt.set(0, 2, 0); }
      if (beat === 'chrome') { r = 32; y = 20; tgt.set(0, 3, 0); }
      if (beat === 'locked' || beat === 'why') { r = U.lerp(36, 31, U.seg(t, tLock, bEnd('why'))); y = 14; tgt.set(0, 12.5, 0); }
      if (beat === 'safe' || beat === 'outro') { r = 34; y = 16; tgt.set(0, 12.5, 0); }
      cam.position.set(Math.sin(a) * r, y + Math.sin(t * .4) * .6, Math.cos(a) * r); cam.lookAt(tgt);
      U.bloom.threshold = .55; U.bloom.strength = .6;
    }
  };
}
