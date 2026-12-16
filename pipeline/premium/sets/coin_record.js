// Record crypto theft year: four columns of stacked coins (2023 to 2026) rise from the floor; 2026 towers over
// the rest. One giant chunk of the 2026 column flushes red (one single heist = most of the year), then coins spiral
// out of the tower into a dark vortex. At the end a cold-storage vault cube locks shut in green.
// beats: record | single | where | ai | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.018);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(260, 260), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .2, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(260, 104, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // coin columns: heights in coins, 2026 = ~3x 2025
  const COLS = [{ x: -10.5, n: 14 }, { x: -4.5, n: 20 }, { x: 1.5, n: 26 }, { x: 8.5, n: 80 }];
  const R = 2.4, H = .42;
  const total = COLS.reduce((a, c) => a + c.n, 0);
  const coinM = new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: .35, roughness: .35, emissive: 0x8a5e00, emissiveIntensity: 1.0 });
  const coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(R, R, H * .9, 32), coinM, total); scene.add(coins);
  const ci = []; COLS.forEach((c, k) => { for (let i = 0; i < c.n; i++) ci.push({ k, i, x: c.x, big: k === 3 && i < Math.round(c.n * .71), r: U.rnd() * .4 - .2, sp: .6 + U.rnd() }); });
  const gold = new THREE.Color(0xffc83a), redC = new THREE.Color(0xff3b4a), grey = new THREE.Color(0x6a7884);
  // year labels as glowing plates
  const yrs = ['2023', '2024', '2025', '2026'];
  COLS.forEach((c, k) => { const tx = U.canvasTex(256, 96, (x, w, h) => { x.font = '900 72px Inter'; x.fillStyle = k === 3 ? '#ffd23f' : '#9fb3bd'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(yrs[k], 128, 52); });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(5.4, 2), new THREE.MeshBasicMaterial({ map: tx, transparent: true, toneMapped: false })); pl.position.set(c.x, .05, 4.6); pl.rotation.x = -Math.PI / 2 + .5; scene.add(pl); });
  // vortex (dark ring portal) to the right
  const vort = new THREE.Group(); vort.position.set(28, 18, -6); scene.add(vort);
  const rings = []; for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(3 + i * 1.6, .18, 8, 64), new THREE.MeshBasicMaterial({ color: 0xff3b4a, transparent: true, opacity: .7 - i * .11, toneMapped: false })); vort.add(r); rings.push(r); }
  const hole = new THREE.Mesh(new THREE.CircleGeometry(3, 48), new THREE.MeshBasicMaterial({ color: 0x010203 })); vort.add(hole);
  vort.lookAt(0, 18, 30);
  // cold storage vault cube
  const vaultM = new THREE.MeshStandardMaterial({ color: 0x0c1a14, emissive: 0x3ee08f, emissiveIntensity: .9, metalness: .8, roughness: .25 });
  const vault = new THREE.Group(); scene.add(vault); vault.position.set(-4, -12, 8); vault.scale.setScalar(.75);
  const vb = new THREE.Mesh(new U.RoundedBoxGeometry(9, 9, 9, 4, .8), vaultM); vault.add(vb);
  const dial = new THREE.Mesh(new THREE.TorusGeometry(2.2, .4, 12, 40), new THREE.MeshStandardMaterial({ color: 0xdfe8ec, metalness: 1, roughness: .2 })); dial.position.z = 4.6; vault.add(dial);
  const spokes = []; for (let i = 0; i < 4; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(4, .3, .3), dial.material); s.position.z = 4.7; s.rotation.z = i * Math.PI / 4; vault.add(s); spokes.push(s); }
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const goldL = new THREE.PointLight(0xffc83a, 90, 90); goldL.position.set(4, 22, 16); scene.add(goldL);
  const front = new THREE.PointLight(0xfff0c8, 70, 90); front.position.set(-2, 14, 34); scene.add(front);
  const redL = new THREE.PointLight(0xff2e44, 0, 70); redL.position.set(14, 20, 10); scene.add(redL);
  const grnL = new THREE.PointLight(0x3ee08f, 0, 60); grnL.position.set(-4, 14, 22); scene.add(grnL);
  U.particles(700, 120, 40, 0xffe9a8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tSingle = bStart('single'), tWhere = bStart('where'), tAI = bStart('ai'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3(1, 1, 1), c = new THREE.Color();
  const vp = new THREE.Vector3(28, 18, -6);
  return {
    update(t, si, lt, dur, beat, seg) {
      const safe = t >= tSafe;
      ci.forEach((d, idx) => {
        const rise = U.ease(U.seg(t, .15 + d.k * .35 + d.i * .012, .65 + d.k * .35 + d.i * .012));
        let y = (d.i * H + H / 2) * rise + (1 - rise) * -2;
        v.set(d.x + Math.sin(d.i * .7) * .12, y, Math.cos(d.i * .9) * .12);
        e.set(0, d.i * .5 + t * (d.k === 3 ? .25 : .1), 0);
        // where: the red chunk spirals out to the vortex
        if (d.k === 3 && t >= tWhere && !safe) {
          const p = U.ease(U.seg(t, tWhere + (d.i / 80) * 2.5, tWhere + (d.i / 80) * 2.5 + 1.6));
          const a = p * 9 + d.i; const rr = (1 - p) * 4;
          v.lerp(vp, p); v.x += Math.cos(a) * rr; v.y += Math.sin(a) * rr; e.set(a, a * .5, 0);
          sc.setScalar(1 - p * .85);
        } else sc.setScalar(1);
        if (safe && d.k === 3) { sc.setScalar(0); }
        q.setFromEuler(e); M.compose(v, q, sc); coins.setMatrixAt(idx, M);
        const redK = d.big ? U.seg(t, tSingle + .3, tSingle + 1.1) : 0;
        c.copy(gold).lerp(redC, redK); if (d.k === 3 && t >= tAI && !safe) c.lerp(grey, .2);
        coins.setColorAt(idx, c);
      });
      coins.instanceMatrix.needsUpdate = true; coins.instanceColor.needsUpdate = true;
      const vk = U.spring(U.seg(t, tWhere - .2, tWhere + .8)) * (safe ? 1 - U.seg(t, tSafe, tSafe + .8) : 1);
      vort.scale.setScalar(vk + 1e-4); rings.forEach((r, i) => r.rotation.z = t * (1.5 - i * .2) * (i % 2 ? -1 : 1));
      redL.intensity = t >= tSingle && !safe ? 70 + 30 * Math.sin(t * 6) : 0;
      goldL.intensity = safe ? 30 : 90;
      const vk2 = U.spring(U.seg(t, tSafe, tSafe + 1.2)); vault.position.y = U.lerp(-12, 6, vk2); grnL.intensity = 90 * vk2;
      spokes.forEach((s, i) => s.rotation.z = i * Math.PI / 4 + U.ease(U.seg(t, tSafe + .8, tSafe + 2)) * Math.PI * 1.5); vault.rotation.y = -.35 + Math.sin(t * .4) * .15;
      // camera
      if (beat === 'record') { cam.position.set(-1 + lt * .6, 14 + lt * 1.2, 60 - lt * 1.5); cam.lookAt(0, 15 + lt, 0); }
      else if (beat === 'single') { cam.position.set(16 + Math.sin(t * .4) * 2, 20, 40); cam.lookAt(8.5, 17, 0); }
      else if (beat === 'where') { cam.position.set(26 - lt * 1.2, 22, 52); cam.lookAt(18, 18, -3); }
      else if (beat === 'ai') { const a = -.3 + lt * .06; cam.position.set(Math.sin(a) * 52, 24, Math.cos(a) * 52); cam.lookAt(0, 18, 0); }
      else { cam.position.set(-4 + Math.sin(t * .3) * 4, 12, 52); cam.lookAt(-4, 8, 8); }
      U.bloom.threshold = .55; U.bloom.strength = .6;
    }
  };
}
