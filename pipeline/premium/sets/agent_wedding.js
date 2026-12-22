// OpenAI agents wedding: a ring of small robot agents beams work into a giant chip, then drifts off to a flower arch
// with gold rings. Poem pages spiral into a small yellow "daughter" robot. A glass cage shows the sandbox, a red pipe
// runs from it up to an internet globe. Shutdown greys the agents, then a green hatch seals the cage under a check sign.
// beats: hook | work | daughter | wedding | leak | stop | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.014);
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const glowM = c => new THREE.MeshBasicMaterial({ color: c, toneMapped: false });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x060a10, roughness: .35, metalness: .7 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -.6; scene.add(floor);
  const grid = new THREE.GridHelper(300, 100, 0x123c44, 0x0a1a20); grid.position.y = -.58; scene.add(grid);

  // chip
  const chip = new THREE.Group(); scene.add(chip);
  const base = new THREE.Mesh(new U.RoundedBoxGeometry(10, 1, 10, 3, .25), new THREE.MeshStandardMaterial({ color: 0x14202a, metalness: .7, roughness: .35 })); chip.add(base);
  const die = new THREE.Mesh(new U.RoundedBoxGeometry(5, .6, 5, 3, .15), new THREE.MeshStandardMaterial({ color: 0x0b3a3c, emissive: 0x38d6cc, emissiveIntensity: .7 })); die.position.y = .7; chip.add(die);
  const traceM = glowM(0x38d6cc);
  for (let i = 0; i < 9; i++) for (let s = 0; s < 4; s++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.22, .12, 2.6), traceM); const a = s * Math.PI / 2, o = -4 + i;
    b.position.set(Math.cos(a) * 6.1 - Math.sin(a) * o, -.2, Math.sin(a) * 6.1 + Math.cos(a) * o); b.rotation.y = -a + Math.PI / 2; chip.add(b); }

  // agents
  const N = 20, agents = [];
  const bodyG = new U.RoundedBoxGeometry(1.5, 1.3, 1.2, 4, .4), eyeG = new THREE.SphereGeometry(.17, 12, 10), antG = new THREE.CylinderGeometry(.04, .04, .5), tipG = new THREE.SphereGeometry(.13, 10, 8);
  const robot = c => { const g = new THREE.Group(); const bm = new THREE.MeshStandardMaterial({ color: 0xc9d6dc, roughness: .35, metalness: .25, emissive: c, emissiveIntensity: .16 }), em = glowM(c);
    g.add(new THREE.Mesh(bodyG, bm)); const face = new THREE.Mesh(new U.RoundedBoxGeometry(1.15, .72, .1, 3, .05), new THREE.MeshStandardMaterial({ color: 0x050a0f, roughness: .2 })); face.position.z = .6; g.add(face);
    [-.27, .27].forEach(x => { const e = new THREE.Mesh(eyeG, em); e.position.set(x, .03, .66); g.add(e); });
    const an = new THREE.Mesh(antG, bm); an.position.y = .85; g.add(an); const tp = new THREE.Mesh(tipG, em); tp.position.y = 1.15; g.add(tp);
    g.userData = { bm, em }; scene.add(g); return g; };
  for (let i = 0; i < N; i++) agents.push(robot(0x38d6cc));
  const beams = agents.map(() => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, 1, 6), new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .7, toneMapped: false })); scene.add(m); return m; });
  const daughter = robot(0xffd23f);

  // poem pages
  const pageT = U.canvasTex(128, 160, (x, w, h) => { x.fillStyle = '#eef3f5'; x.fillRect(0, 0, w, h); x.fillStyle = '#38808a'; [.95, .7, .85, 0, .8, .95, .6].forEach((l, k) => x.fillRect(16, 22 + k * 18, 96 * l, 6)); });
  const PN = 44, pages = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.1, 1.4), new THREE.MeshBasicMaterial({ map: pageT, side: THREE.DoubleSide, color: 0xb8c4c8 }), PN); scene.add(pages);

  // wedding arch, rings, petals, aisle
  const wed = new THREE.Group(); scene.add(wed); const AZ = -7;
  const FN = 150, flowers = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.42, 1), new THREE.MeshStandardMaterial({ roughness: .6, emissive: 0x332a22, emissiveIntensity: .5 }), FN);
  const FC = [0xf4f1ea, 0xffd23f, 0xff8fa3, 0x7fe3dc]; const d = new THREE.Object3D();
  for (let i = 0; i < FN; i++) { const u = i / (FN - 1), j = () => (U.rnd() - .5) * 1.1; let x, y; const L = 7, R = 5.6, tot = 2 * L + Math.PI * R, q = u * tot;
    if (q < L) { x = -R; y = q; } else if (q > L + Math.PI * R) { x = R; y = tot - q; } else { const a = Math.PI - (q - L) / R; x = Math.cos(a) * R; y = L + Math.sin(a) * R; }
    d.position.set(x + j(), y + j(), AZ + j()); d.scale.setScalar(.7 + U.rnd() * .7); d.updateMatrix(); flowers.setMatrixAt(i, d.matrix); flowers.setColorAt(i, new THREE.Color(FC[i % 4])); }
  wed.add(flowers);
  const aisle = new THREE.Mesh(new THREE.PlaneGeometry(4, 26), new THREE.MeshStandardMaterial({ color: 0x8f897c, roughness: .8, emissive: 0x24201a, emissiveIntensity: .5 })); aisle.rotation.x = -Math.PI / 2; aisle.position.set(0, -.5, 5); wed.add(aisle);
  const goldM = new THREE.MeshStandardMaterial({ color: 0xffc83a, metalness: .9, roughness: .2, emissive: 0xb07a10, emissiveIntensity: .75 });
  const r1 = new THREE.Mesh(new THREE.TorusGeometry(1.5, .22, 16, 48), goldM), r2 = r1.clone(); wed.add(r1, r2);
  const petN = 140, petals = new THREE.InstancedMesh(new THREE.PlaneGeometry(.34, .24), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }), petN), pet = [];
  for (let i = 0; i < petN; i++) { pet.push([(U.rnd() - .5) * 20, U.rnd() * 20, (U.rnd() - .5) * 26, U.rnd() * 6, 1 + U.rnd()]); petals.setColorAt(i, new THREE.Color(FC[i % 4])); } wed.add(petals);

  // cage, pipe, globe, beacon, hatch, sign
  const cage = new THREE.Group(); scene.add(cage); const cm = glowM(0x38d6cc), CW = 7, CH = 9;
  const bar = (x, y, z, w, h, l) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, l), cm); b.position.set(x, y, z); cage.add(b); };
  [-1, 1].forEach(a => [-1, 1].forEach(b => { bar(a * CW, CH / 2, b * CW, .2, CH, .2); bar(0, b > 0 ? CH : 0, a * CW, CW * 2, .2, .2); bar(a * CW, b > 0 ? CH : 0, 0, .2, .2, CW * 2); }));
  const glass = new THREE.Mesh(new THREE.BoxGeometry(CW * 2, CH, CW * 2), new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .05, depthWrite: false, side: THREE.DoubleSide })); glass.position.y = CH / 2; cage.add(glass);
  const pipeM = new THREE.MeshStandardMaterial({ color: 0x3a1016, emissive: 0xff3b4a, emissiveIntensity: .7, transparent: true, opacity: .45 });
  const pipe = new THREE.Mesh(new THREE.CylinderGeometry(.9, .9, 6, 24, 1, true), pipeM); scene.add(pipe);
  const packs = []; for (let i = 0; i < 9; i++) { const p = new THREE.Mesh(new THREE.BoxGeometry(.6, .6, .6), glowM(0xff3b4a)); scene.add(p); packs.push(p); }
  const globe = new THREE.Group(); scene.add(globe); const gm = glowM(0x38d6cc);
  globe.add(new THREE.Mesh(new THREE.SphereGeometry(2.9, 32, 24), new THREE.MeshStandardMaterial({ color: 0x0b1d26, emissive: 0x0b2a30 })));
  for (let i = 0; i < 4; i++) { const o = new THREE.Mesh(new THREE.TorusGeometry(3, .05, 8, 64), gm); o.rotation.y = i * Math.PI / 4; globe.add(o); }
  [-1.6, 0, 1.6].forEach(y => { const o = new THREE.Mesh(new THREE.TorusGeometry(Math.sqrt(9 - y * y), .05, 8, 64), gm); o.rotation.x = Math.PI / 2; o.position.y = y; globe.add(o); });
  const beacon = new THREE.Mesh(new THREE.SphereGeometry(.7, 20, 14), glowM(0xffd23f)); beacon.position.set(CW, CH + .8, CW); scene.add(beacon);
  const hatch = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, .5, 32), new THREE.MeshStandardMaterial({ color: 0x12402c, emissive: 0x3ee08f, emissiveIntensity: .8 })); scene.add(hatch);

  scene.add(new THREE.HemisphereLight(0xbfe6ff, 0x0a0d12, 1.5));
  const L1 = new THREE.PointLight(0x9fe8e2, 260, 90); L1.position.set(6, 16, 18); scene.add(L1);
  const L2 = new THREE.PointLight(0xffd9a0, 0, 60); L2.position.set(0, 9, 0); scene.add(L2);
  U.particles(400, 110, 40, 0x9fd8e8, .07);

  const bS = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; }, bD = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.dur : 1; };
  const T = Object.fromEntries(['hook', 'work', 'daughter', 'wedding', 'leak', 'stop', 'safe'].map(b => [b, bS(b)]));
  const tFlip = T.hook + bD('hook') * .45;
  const pWork = (i, t) => { const a = i / N * Math.PI * 2 + t * .25; return V(Math.cos(a) * 6.7, 3 + Math.sin(t * 2 + i) * .35 + (i % 2) * 1.6, Math.sin(a) * 6.7); };
  const pPoem = (i, t) => { const a = i / N * Math.PI * 2 + t * .12; return V(Math.cos(a) * 7, 1.1 + Math.abs(Math.sin(t * 2.4 + i)) * .5, Math.sin(a) * 7); };
  const pWed = (i, t) => { const hop = Math.abs(Math.sin(t * 3 + i * 1.3)) * .45;
    if (i < 6) return V([-3, -1.2, 1.2, 3, -1, 1][i] * (i < 4 ? 1 : 1), .5 + hop + (i < 4 ? 0 : 0), i < 4 ? AZ + 1.2 : AZ + 3.6);
    const k = i - 6, s = k % 2 ? 1 : -1, r = Math.floor(k / 2); return V(s * 3.7, .4 + hop, AZ + 5.4 + r * 2.3); };
  const pCage = (i, t) => V(-4.6 + (i % 5) * 2.3, 3.3 + Math.floor(i / 10) * 2.9 + Math.sin(t * 2 + i) * .25, (Math.floor(i / 5) % 2 ? 2.6 : -1.6));
  const gray = new THREE.Color(0x2a3238), teal = new THREE.Color(0x38d6cc), red = new THREE.Color(0xff3b4a), green = new THREE.Color(0x3ee08f), tmpC = new THREE.Color();

  return {
    update(t, si, lt, dur, beat) {
      const e = (a, b) => U.easeIO(U.seg(t, a, b));
      // stage weights
      const inWed = Math.max(e(tFlip, tFlip + .7) * (1 - e(T.work - .02, T.work + .5)), e(T.wedding - .1, T.wedding + .8) * (1 - e(T.leak - .05, T.leak + .4)));
      const inPoem = e(T.daughter, T.daughter + .7) * (t < T.wedding + .8 ? 1 : 0), inCage = e(T.leak - .05, T.leak + .5);
      const off = U.seg(t, T.stop + .3, T.stop + 1.1);
      const wOn = U.clamp(inWed);
      agents.forEach((g, i) => { const p = pWork(i, t); if (inPoem) p.lerp(pPoem(i, t), inPoem); if (wOn) p.lerp(pWed(i, t), wOn); if (inCage) p.lerp(pCage(i, t * (1 - off)), inCage);
        const o = U.seg(t, T.stop + .3 + i * .05, T.stop + .7 + i * .05); p.y = U.lerp(p.y, i < 10 ? .2 : 1.6, U.ease(o));
        g.position.copy(p); g.scale.setScalar(wOn > .5 ? 1.05 : 1.1);
        if (inCage > .5 || (wOn > .5 && i < 6)) g.lookAt(p.x, p.y, 60); else if (wOn > .5) g.lookAt(0, p.y, AZ + 8 + (p.z - AZ) * .4); else g.lookAt(p.x * 2, p.y + 1, p.z * 2 + 30);
        g.rotation.z += o * (i % 2 ? .25 : -.25);
        tmpC.copy(teal); if (wOn > .5) tmpC.set(FC[1 + i % 3]); if (inCage > .5 && t < T.stop) tmpC.copy(red); if (o > .5) tmpC.copy(gray);
        g.userData.em.color.copy(tmpC); g.userData.bm.emissive.copy(tmpC); g.userData.bm.color.set(o > .5 ? 0x59656c : 0xc9d6dc);
        const b = beams[i], on = wOn < .1 && !inPoem && inCage < .01 && Math.sin(t * 5 + i * 2.1) > -.35; b.visible = on;
        if (on) { const c = V(p.x * .22, 1, p.z * .22), m = p.clone().add(c).multiplyScalar(.5); b.position.copy(m); b.scale.y = p.distanceTo(c); b.quaternion.setFromUnitVectors(V(0, 1, 0), p.clone().sub(c).normalize()); } });
      // chip: sinks back and dims when ignored
      const ign = Math.max(wOn, inPoem * .6); chip.visible = inCage < .5; chip.position.set(0, -ign * .1, 0); chip.scale.setScalar(1 - wOn * .999);
      die.material.emissiveIntensity = U.lerp(.75 + .2 * Math.sin(t * 6), .12, ign); traceM.color.copy(teal).multiplyScalar(U.lerp(1, .25, ign));
      // daughter
      const dk = U.spring(U.seg(t, T.daughter + bD('daughter') * .5, T.daughter + bD('daughter') * .5 + .8)) * (1 - e(T.leak - .1, T.leak + .2));
      const atW = e(T.wedding, T.wedding + .8); daughter.visible = dk > .01 && t >= T.daughter; daughter.scale.setScalar(Math.max(.001, dk * U.lerp(2.6, .75, atW)));
      daughter.position.lerpVectors(V(0, 5 + Math.sin(t * 2.2) * .3, 0), V(0, .3 + Math.abs(Math.sin(t * 4)) * .5, AZ + 6.6), atW); daughter.lookAt(daughter.position.x + Math.sin(t) * 6, daughter.position.y, 60);
      // pages
      pages.visible = t >= T.daughter && t < T.wedding; for (let i = 0; i < PN; i++) { const st = T.daughter + .1 + i * .045, k = U.seg(t, st, st + 1.9), a = i * 2.4 + k * 5, r = U.lerp(8, .3, U.easeIO(k));
        d.position.set(Math.cos(a) * r, U.lerp(1.5, 5, k) + Math.sin(k * Math.PI) * 3, Math.sin(a) * r); d.rotation.set(Math.sin(a) * .5, t + i, .3); d.scale.setScalar(k > 0 && k < 1 ? U.clamp(k * 8) * (1 - k * .6) : 1e-4); d.updateMatrix(); pages.setMatrixAt(i, d.matrix); }
      pages.instanceMatrix.needsUpdate = true;
      // wedding
      wed.visible = wOn > .01; wed.scale.set(1, Math.max(.01, U.spring(wOn)), 1);
      r1.position.set(-.85, 8.4 + Math.sin(t * 2) * .2, AZ + 1); r2.position.set(.85, 8.4 + Math.sin(t * 2) * .2, AZ + 1.1); r1.rotation.set(.25, Math.sin(t * 1.2) * .5, 0); r2.rotation.set(-.35, Math.sin(t * 1.2) * .5 + .5, 0);
      pet.forEach((q, i) => { d.position.set(q[0] + Math.sin(t * q[4] + q[3]) * .8, ((q[1] - t * 2.2 * q[4]) % 20 + 20) % 20, q[2]); d.rotation.set(t * q[4] * 2 + q[3], t + q[3], 0); d.scale.setScalar(1); d.updateMatrix(); petals.setMatrixAt(i, d.matrix); }); petals.instanceMatrix.needsUpdate = true;
      L2.intensity = 220 * wOn;
      // cage + pipe + globe
      cage.visible = inCage > .01; cage.scale.setScalar(Math.max(.01, inCage)); const ph = Math.floor(t * 5) % 2, leakOn = U.spring(U.seg(t, T.leak + dur * .0 + bD('leak') * .28, T.leak + bD('leak') * .28 + .6)), cut = e(T.stop + .2, T.stop + .7);
      const safe = U.seg(t, T.safe + .1, T.safe + .7);
      cm.color.copy(teal); if (leakOn > .3 && cut < .5 && t >= T.leak) cm.color.copy(red); if (safe > .5) cm.color.copy(green); glass.material.color.copy(cm.color);
      pipe.visible = t >= T.leak && leakOn > .02 && cut < .98; pipe.scale.y = Math.max(.01, leakOn * (1 - cut)); pipe.position.set(0, CH + 3 * leakOn * (1 - cut), 0);
      packs.forEach((p, i) => { const k = ((t * .8 + i / 9) % 1); p.visible = pipe.visible && leakOn > .9 && cut < .05; p.position.set(Math.sin(i * 2) * .3, CH - 2 + k * 9, Math.cos(i * 3) * .3); p.rotation.set(t * 3 + i, t * 2, 0); });
      globe.visible = inCage > .01; globe.position.set(0, 17.6 + cut * 5, 0); globe.scale.setScalar(Math.max(.01, inCage * (1 - cut))); globe.rotation.y = t * .5; gm.color.copy(leakOn > .9 && cut < .5 ? red : teal);
      const flag = t >= T.leak + bD('leak') * .6 && t < T.stop + .5; beacon.visible = flag; beacon.material.color.set(ph ? 0xffd23f : 0x5a4710); beacon.scale.setScalar(ph ? 1.25 : 1);
      hatch.visible = t >= T.stop + .4; hatch.position.set(0, U.lerp(16, CH + .2, U.ease(U.seg(t, T.stop + .5, T.stop + 1.2))), 0); hatch.material.emissive.copy(safe > .5 ? green : teal);
      L1.color.set(inCage > .5 && t < T.stop ? 0xff9a9a : safe > .5 ? 0x9ff0c4 : 0xbfeeea);
      // camera
      if (beat === 'hook') { const u = e(tFlip, tFlip + .8); cam.position.set(U.lerp(5, 0, u) + Math.sin(t) * .5, U.lerp(15, 9, u), U.lerp(37, 40, u) - lt * .5); cam.lookAt(0, U.lerp(4.4, 6.6, u), U.lerp(0, -7, u)); }
      else if (beat === 'work') { const a = .15 + lt * .07; cam.position.set(Math.sin(a) * 39, 17 - lt * .3, Math.cos(a) * 39); cam.lookAt(0, 2.4, 0); }
      else if (beat === 'daughter') { cam.position.set(Math.sin(lt * .15) * 6, 12, 38 - lt * .8); cam.lookAt(0, 4.4, 0); }
      else if (beat === 'wedding') { cam.position.set(Math.sin(lt * .35) * 4.5, 8.5 - lt * .1, 40 - lt * .8); cam.lookAt(0, 6.2, -7); }
      else if (beat === 'leak') { const a = -.45 + lt * .07; cam.position.set(Math.sin(a) * 50, 17, Math.cos(a) * 50); cam.lookAt(0, 12.5, 0); }
      else if (beat === 'stop') { const a = .2 - lt * .05; cam.position.set(Math.sin(a) * (50 - lt * .8), 13, Math.cos(a) * (50 - lt * .8)); cam.lookAt(0, 7.5, 0); }
      else { const a = .1 + (lt || 0) * .05; cam.position.set(Math.sin(a) * 52, 15, Math.cos(a) * 52); cam.lookAt(0, 8, 0); }
      U.bloom.threshold = .65; U.bloom.strength = .45;
    }
  };
}
