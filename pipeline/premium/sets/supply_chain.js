// Software supply chain: package boxes ride a conveyor into a glowing AI core. A poisoned red package drops in,
// the core turns red and spreads tendrils, then a tractor beam lifts the bad package out and a clean one goes in.
// beats: flow | poison | inside | pulled | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.02);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .3, metalness: .7 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 120, 0x123c44, 0x0a1a20); grid.position.y = -1.99; scene.add(grid);
  const beltTex = U.canvasTex(512, 64, (x, w, h) => { x.fillStyle = '#0d151c'; x.fillRect(0, 0, w, h); x.fillStyle = '#1f6f74'; for (let i = 0; i < 16; i++) x.fillRect(i * 32, 0, 4, h); });
  beltTex.wrapS = THREE.RepeatWrapping; beltTex.repeat.set(10, 1);
  const belt = new THREE.Mesh(new THREE.BoxGeometry(70, .6, 4.4), [0, 0, new THREE.MeshStandardMaterial({ map: beltTex, roughness: .6 }), 0, 0, 0].map(m => m || new THREE.MeshStandardMaterial({ color: 0x121a20, metalness: .8, roughness: .3 })));
  belt.position.set(-18, -.3, 0); scene.add(belt);
  for (const z of [-2.4, 2.4]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(70, .25, .2), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); rail.position.set(-18, .1, z); scene.add(rail); }
  // AI core
  const coreM = new THREE.MeshStandardMaterial({ color: 0x08202a, emissive: 0x38d6cc, emissiveIntensity: .7, metalness: .5, roughness: .2, flatShading: true });
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(4.2, 2), coreM); core.position.set(22, 4, 0); scene.add(core);
  const rings = []; for (let i = 0; i < 3; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(6 + i * 1.2, .09, 8, 140), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); r.position.copy(core.position); scene.add(r); rings.push(r); }
  const pkgTex = (c, label) => U.canvasTex(256, 256, (x, w, h) => { x.fillStyle = c; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(w / 2 - 18, 0, 36, h);
    x.fillStyle = '#04070c'; x.font = '700 40px SG'; x.textAlign = 'center'; x.fillText(label, w / 2, h - 30); });
  const okTex = pkgTex('#2a8c8a', 'pkg'), badTex = pkgTex('#e0303f', 'v0.18.1'), cleanTex = pkgTex('#3ee08f', 'v0.18.0');
  const boxG = new U.RoundedBoxGeometry(2.6, 2.6, 2.6, 3, .25);
  const NB = 14, boxes = []; for (let i = 0; i < NB; i++) { const m = new THREE.Mesh(boxG, new THREE.MeshStandardMaterial({ map: okTex, roughness: .5, metalness: .1 })); scene.add(m); boxes.push(m); }
  const badM = new THREE.MeshStandardMaterial({ map: badTex, emissive: 0xff2e44, emissiveIntensity: .5, roughness: .4 });
  const bad = new THREE.Mesh(boxG, badM); scene.add(bad);
  const clean = new THREE.Mesh(boxG, new THREE.MeshStandardMaterial({ map: cleanTex, emissive: 0x3ee08f, emissiveIntensity: .35, roughness: .4 })); scene.add(clean);
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 2.4, 30, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0x7fd8ff, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false, toneMapped: false })); scene.add(beam);
  // tendrils of infection spreading from the core
  const NT = 300, tend = new THREE.InstancedMesh(new THREE.SphereGeometry(.12, 6, 6), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false }), NT); scene.add(tend);
  const ti = []; for (let i = 0; i < NT; i++) ti.push({ dir: new THREE.Vector3(U.rnd() - .5, U.rnd() - .4, U.rnd() - .5).normalize(), sp: .5 + U.rnd(), ph: U.rnd() });
  // small "machines" around the core that get infected
  const devs = []; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const d = new THREE.Mesh(new U.RoundedBoxGeometry(2.6, 1.8, .3, 3, .15), new THREE.MeshStandardMaterial({ color: 0x0f1a22, emissive: 0x38d6cc, emissiveIntensity: .6 }));
    d.position.set(22 + Math.cos(a) * 13, 4 + Math.sin(a) * 8, -6 + Math.sin(a * 2) * 3); d.lookAt(22, 4, 20); scene.add(d); devs.push(d); }
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const key = new THREE.PointLight(0x38d6cc, 120, 70); key.position.set(22, 10, 10); scene.add(key);
  const redL = new THREE.PointLight(0xff2e44, 0, 60); redL.position.set(12, 6, 6); scene.add(redL);
  U.particles(800, 120, 30, 0x5fe8de, .07).position.y = -6;
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tPoison = bStart('poison'), tInside = bStart('inside'), tPulled = bStart('pulled'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  const BX0 = -52, BX1 = 16, SPEED = 4.2;
  return {
    update(t, si, lt, dur, beat, seg) {
      beltTex.offset.x = -t * SPEED / 7;
      boxes.forEach((b, i) => { const x = BX0 + ((t * SPEED + i * 5) % (BX1 - BX0)); b.position.set(x, 1.3, 0); const into = U.seg(x, BX1 - 4, BX1); b.scale.setScalar(1 - into * .9); b.rotation.y = 0; });
      // bad package: drops onto belt at poison, rides into the core during inside
      const drop = U.spring(U.seg(t, tPoison + .6, tPoison + 1.4));
      let bx = -6, by = U.lerp(16, 1.3, drop), bs = t >= tPoison + .5 ? 1 : 0;
      if (t >= tInside) { const k = U.easeIO(U.seg(t, tInside, tInside + 1.6)); bx = U.lerp(-6, 21, k); by = U.lerp(1.3, 4, k); bs = 1 - k * .7; }
      const pulled = U.easeIO(U.seg(t, tPulled + .2, tPulled + 2.6));
      if (t >= tPulled) { bx = 21 - pulled * 4; by = 4 + pulled * 22; bs = .3 + pulled * .7; }
      bad.position.set(bx, by, 0); bad.scale.setScalar(bs + 1e-4); bad.rotation.set(t * .6, t * .9, 0); badM.emissiveIntensity = .5 + .4 * Math.sin(t * 8);
      beam.position.set(bx, by + 12, 0); beam.material.opacity = t >= tPulled && t < tSafe + .5 ? .16 + .05 * Math.sin(t * 10) : 0;
      // clean package enters at safe
      const ck = U.easeIO(U.seg(t, tSafe, tSafe + 2.4)); clean.position.set(U.lerp(-10, 18, ck), 1.3 + ck * 2.7, 0); clean.scale.setScalar(t >= tSafe ? 1 - ck * .6 : 1e-4); clean.rotation.y = t;
      const infected = t >= tInside + 1.2 && t < tPulled + 2.2, inf = infected ? U.seg(t, tInside + 1.2, tInside + 2.4) : 0;
      coreM.emissive.set(infected ? 0xff2e44 : (t >= tSafe ? 0x3ee08f : 0x38d6cc));
      rings.forEach((r, i) => { r.rotation.set(t * (.3 + i * .2), t * (.2 - i * .1), i); r.material.color.set(infected ? 0xff3b4a : (t >= tSafe ? 0x3ee08f : 0x38d6cc)); });
      core.rotation.set(t * .25, t * .35, 0); core.scale.setScalar(1 + (infected ? .06 * Math.sin(t * 9) : 0));
      ti.forEach((d, i) => { const p = ((t - tInside) * d.sp * .35 + d.ph) % 1; v.copy(core.position).addScaledVector(d.dir, 4 + p * 14 * inf); M.compose(v, q, infected ? s1 : s0); tend.setMatrixAt(i, M); });
      tend.instanceMatrix.needsUpdate = true;
      devs.forEach((d, i) => d.material.emissive.set(infected && inf > i / 6 ? 0xff2e44 : (t >= tSafe ? 0x3ee08f : 0x38d6cc)));
      redL.intensity = infected ? 140 : (t >= tPoison && t < tPulled ? 50 : 0);
      // camera: follows packages along the belt, then frames the core
      let px = U.lerp(-30, -14, U.easeIO(U.seg(t, 0, tPoison))), look = new THREE.Vector3(px + 14, 2, 0);
      if (beat === 'poison') { px = -12; look.set(-6, U.lerp(8, 2, drop), 0); }
      if (beat === 'inside' || beat === 'pulled') { px = 6; look.set(18, beat === 'pulled' ? 4 + pulled * 10 : 4, 0); }
      if (beat === 'safe' || beat === 'outro') { px = 2; look.set(18, 4, 0); }
      cam.position.set(px + Math.sin(t * .3) * 2, 8 + Math.sin(t * .4), beat === 'inside' || beat === 'pulled' ? 26 : 20); cam.lookAt(look);
      U.bloom.threshold = .5; U.bloom.strength = .85;
    }
  };
}
