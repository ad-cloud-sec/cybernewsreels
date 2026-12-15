// Money trail: gold coins pour out of a fintech tower and race along a glowing path through a chain of
// mule-account nodes into a crypto wallet. Police rings drop on the nodes, then the wallet freezes over in ice.
// beats: drain | raid | mules | frozen | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.016);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .8 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 120, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // tower (the fintech platform)
  const towerM = new THREE.MeshStandardMaterial({ color: 0x0e1b24, emissive: 0x38d6cc, emissiveIntensity: .5, metalness: .6, roughness: .3 });
  const tower = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 4, 22, 6), towerM); tower.position.set(-30, 11, 0); scene.add(tower);
  const winTex = U.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h); for (let r = 0; r < 40; r++) for (let c = 0; c < 8; c++) { if (U.rnd() < .45) { x.fillStyle = U.rnd() < .8 ? '#38d6cc' : '#ffd23f'; x.fillRect(c * 32 + 8, r * 12 + 3, 16, 6); } } });
  const shell = new THREE.Mesh(new THREE.CylinderGeometry(3.45, 4.05, 21.8, 6, 1, true), new THREE.MeshBasicMaterial({ map: winTex, transparent: true, opacity: .8, toneMapped: false })); shell.position.copy(tower.position); scene.add(shell);
  // path through mule nodes to wallet
  const pts = [new THREE.Vector3(-30, 6, 0), new THREE.Vector3(-20, 2.5, 8), new THREE.Vector3(-11, 2.5, -6), new THREE.Vector3(-2, 2.5, 7), new THREE.Vector3(7, 2.5, -6), new THREE.Vector3(16, 2.5, 6), new THREE.Vector3(26, 4, 0)];
  const curve = new THREE.CatmullRomCurve3(pts);
  const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 200, .12, 8), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: .45, toneMapped: false })); scene.add(tube);
  const nodes = [];
  for (let i = 1; i < pts.length - 1; i++) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, 1.2, 6), new THREE.MeshStandardMaterial({ color: 0x1a1608, emissive: 0xffb02e, emissiveIntensity: .7, metalness: .6, roughness: .3 }));
    m.position.copy(pts[i]); m.position.y = 1.2; scene.add(m);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(2.4, .14, 10, 60), new THREE.MeshBasicMaterial({ color: 0x2f7bff, toneMapped: false })); ring.rotation.x = Math.PI / 2; scene.add(ring);
    nodes.push({ m, ring, p: pts[i], d: i / pts.length });
  }
  // wallet
  const walletM = new THREE.MeshStandardMaterial({ color: 0x1a1a10, emissive: 0xffd23f, emissiveIntensity: .8, metalness: .9, roughness: .2 });
  const wallet = new THREE.Mesh(new U.RoundedBoxGeometry(6, 4.4, 3, 4, .5), walletM); wallet.position.set(30, 4, 0); scene.add(wallet);
  const ice = new THREE.Group(); scene.add(ice); ice.position.copy(wallet.position);
  const iceM = new THREE.MeshStandardMaterial({ color: 0xbfefff, emissive: 0x5fc8ff, emissiveIntensity: .18, metalness: .1, roughness: .05, transparent: true, opacity: .85, flatShading: true });
  const spikes = []; for (let i = 0; i < 26; i++) { const s = new THREE.Mesh(new THREE.ConeGeometry(.5 + U.rnd() * .5, 2 + U.rnd() * 3, 5), iceM);
    const dir = new THREE.Vector3(U.rnd() - .5, U.rnd() - .2, U.rnd() - .5).normalize(); s.position.copy(dir).multiplyScalar(2.6); s.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); ice.add(s); spikes.push(s); }
  const iceBox = new THREE.Mesh(new U.RoundedBoxGeometry(7.2, 5.6, 4.2, 3, .6), new THREE.MeshStandardMaterial({ color: 0xcff4ff, emissive: 0x3aa8ff, emissiveIntensity: .3, transparent: true, opacity: .18, roughness: .05 })); ice.add(iceBox);
  // coins
  const NC = 140, coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(.5, .5, .1, 22), new THREE.MeshStandardMaterial({ color: 0xffc83a, metalness: 1, roughness: .22, emissive: 0x4a3200 }), NC); scene.add(coins);
  const ci = []; for (let i = 0; i < NC; i++) ci.push({ u: i / NC, o: new THREE.Vector3((U.rnd() - .5) * 1.2, (U.rnd() - .5) * 1.2, (U.rnd() - .5) * 1.2), r: U.rnd() * 6 });
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .7));
  const gold = new THREE.PointLight(0xffc83a, 80, 50); gold.position.set(0, 8, 0); scene.add(gold);
  const blue = new THREE.PointLight(0x2f7bff, 0, 70), red = new THREE.PointLight(0xff2244, 0, 70); blue.position.set(-6, 10, 10); red.position.set(10, 10, -8); scene.add(blue, red);
  const iceL = new THREE.PointLight(0x7fd0ff, 0, 40); iceL.position.set(30, 10, 8); scene.add(iceL);
  U.particles(700, 120, 26, 0xffe9a8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tRaid = bStart('raid'), tMules = bStart('mules'), tFrozen = bStart('frozen'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  let flowT = 0, lastT = 0;
  const flowAt = (t) => { // integrated flow progress, slows to a stop once frozen
    const sp = x => x < tFrozen ? 1 : Math.max(0, 1 - (x - tFrozen) / 1.5);
    let acc = 0; const step = 1 / 30; for (let x = 0; x < t; x += step) acc += sp(x) * step; return acc;
  };
  return {
    update(t, si, lt, dur, beat, seg) {
      const ft = flowAt(t) * .09;
      const frozen = U.seg(t, tFrozen, tFrozen + 1.6), safe = t >= tSafe;
      ci.forEach((c, i) => { const u = (c.u + ft) % 1; curve.getPointAt(u, v); v.add(c.o); e.set(t * 4 + c.r, t * 3, c.r); q.setFromEuler(e);
        const vis = !(frozen >= 1 && u > .92); M.compose(v, q, vis ? s1 : s0); coins.setMatrixAt(i, M); });
      coins.instanceMatrix.needsUpdate = true;
      towerM.emissive.set(t < tRaid ? 0xff2e44 : 0x38d6cc); towerM.emissiveIntensity = t < tRaid ? .5 + .3 * Math.sin(t * 6) : .5;
      const raid = t >= tRaid && !safe; const ph = Math.floor(t * 6) % 2;
      blue.intensity = raid ? (ph ? 150 : 15) : 0; red.intensity = raid ? (ph ? 15 : 140) : 0;
      nodes.forEach((n, i) => { const at = tRaid + .4 + i * .35, k = U.spring(U.seg(t, at, at + .6));
        n.ring.position.set(n.p.x, U.lerp(14, 1.3, k), n.p.z); n.ring.material.opacity = 1; n.ring.visible = t >= at - .3;
        n.ring.scale.setScalar(beat === 'mules' ? 1 + .08 * Math.sin(t * 6 + i) : 1);
        n.m.material.emissive.set(t >= at + .6 ? 0x2f7bff : 0xffb02e); n.m.rotation.y = t * .5 + i;
        n.m.scale.setScalar(beat === 'mules' ? 1.25 : 1); });
      spikes.forEach((s, i) => s.scale.setScalar(U.spring(U.seg(t, tFrozen + i * .04, tFrozen + i * .04 + .6)) + 1e-4));
      iceBox.scale.setScalar(U.ease(frozen) + 1e-4); iceL.intensity = 35 * frozen;
      walletM.emissive.set(frozen > .5 ? 0x5fc8ff : 0xffd23f);
      ice.rotation.y = wallet.rotation.y = Math.sin(t * .4) * .3;
      // camera follows the money: starts at the tower, glides along the trail, ends at the wallet
      const cu = beat === 'frozen' || beat === 'safe' || beat === 'outro' ? .97 : U.lerp(.05, .75, U.easeIO(U.seg(t, 0, tFrozen)));
      const target = curve.getPointAt(Math.min(cu, .99));
      const look = beat === 'frozen' || safe ? wallet.position : target;
      const off = beat === 'mules' ? new THREE.Vector3(0, 26, 30) : new THREE.Vector3(-8, 9, 22);
      cam.position.copy(target).add(off).add(new THREE.Vector3(Math.sin(t * .3) * 3, 0, 0));
      if (beat === 'frozen' || safe) cam.position.set(30 - 10 + Math.sin(t * .4) * 3, 8, 18);
      if (beat === 'drain') cam.position.set(-30 + 22 + Math.sin(t * .3) * 2, 10, 26);
      cam.lookAt(beat === 'drain' ? new THREE.Vector3(-22, 6, 0) : look);
      U.bloom.threshold = .55; U.bloom.strength = .8;
    }
  };
}
