// Fact check: "the internet will shut down". A giant OFF lever in front of a decentralized mesh:
// 13 glowing root hubs, each with a swarm of copies, linked to each other. Two clusters flicker red
// (separate outages), then recover. The lever is pulled and nothing goes dark: the mesh brightens.
// beats: post | viral | outages | notattack | mesh | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.011);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tViral = bStart('viral'), tOut = bStart('outages'), tNot = bStart('notattack'), tMesh = bStart('mesh'), tSafe = bStart('safe');
  const C = new THREE.Vector3(0, 7, -42), R = 24;

  // ---------- the lever ----------
  const lever = new THREE.Group(); scene.add(lever);
  const metal = new THREE.MeshStandardMaterial({ color: 0x1a2630, metalness: .8, roughness: .3 });
  const base = new THREE.Mesh(new U.RoundedBoxGeometry(7, 2.2, 4.4, 4, .4), metal); base.position.y = -3.4; lever.add(base);
  const plateTex = U.canvasTex(1024, 256, (x, w, h) => {
    x.fillStyle = '#0b1219'; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#ff3b4a'; x.lineWidth = 10; x.strokeRect(12, 12, w - 24, h - 24);
    x.fillStyle = '#ff3b4a'; x.font = '400 150px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('INTERNET  OFF', w / 2, h / 2 + 6);
  });
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(6.6, 1.65), new THREE.MeshBasicMaterial({ map: plateTex, toneMapped: false }));
  plate.position.set(0, -3.4, 2.22); lever.add(plate);
  const slotM = new THREE.MeshStandardMaterial({ color: 0x05080c, emissive: 0xff2e44, emissiveIntensity: .8 });
  const slot = new THREE.Mesh(new THREE.BoxGeometry(.9, .3, 3.4), slotM); slot.position.y = -2.25; lever.add(slot);
  const pivot = new THREE.Group(); pivot.position.y = -2.3; lever.add(pivot);
  const arm = new THREE.Mesh(new THREE.CylinderGeometry(.32, .38, 7, 20), metal); arm.position.y = 3.5; pivot.add(arm);
  const knobM = new THREE.MeshStandardMaterial({ color: 0x40060c, emissive: 0xff2e44, emissiveIntensity: 1.1, metalness: .3, roughness: .25 });
  const knob = new THREE.Mesh(new THREE.SphereGeometry(1.15, 32, 24), knobM); knob.position.y = 7.2; pivot.add(knob);
  lever.position.set(0, 0, 0);

  // ---------- the mesh: 13 root hubs + swarms of copies ----------
  const hubs = [], NH = 13;
  for (let i = 0; i < NH; i++) {
    const y = 1 - (i + .5) / NH * 2, r = Math.sqrt(1 - y * y), a = i * 2.39996;
    hubs.push(new THREE.Vector3(Math.cos(a) * r, y * .8, Math.sin(a) * r).multiplyScalar(R).add(C));
  }
  // two neighbouring clusters flicker (two separate outages)
  let OUT = [0, 1], best = 1e9;
  for (let i = 0; i < NH; i++) for (let j = i + 1; j < NH; j++) { const d = hubs[i].distanceTo(hubs[j]); if (d < best && hubs[i].z + hubs[j].z > 2 * C.z) { best = d; OUT = [i, j]; } }
  const OM = hubs[OUT[0]].clone().add(hubs[OUT[1]]).multiplyScalar(.5), ON = OM.clone().sub(C).normalize();
  const hubM = []; const hubG = new THREE.IcosahedronGeometry(1.5, 1);
  hubs.forEach((p, i) => { const m = new THREE.Mesh(hubG, new THREE.MeshStandardMaterial({ color: 0x0c2a33, emissive: 0x38d6cc, emissiveIntensity: 1.2, flatShading: true, metalness: .4, roughness: .3 }));
    m.position.copy(p); scene.add(m); hubM.push(m); });
  const PER = 70, NS = NH * PER, sat = new THREE.InstancedMesh(new THREE.SphereGeometry(.26, 8, 8), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), NS);
  const sInfo = [], M = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), sc = new THREE.Vector3();
  for (let i = 0; i < NS; i++) { const h = Math.floor(i / PER);
    const d = new THREE.Vector3(U.rnd() - .5, U.rnd() - .5, U.rnd() - .5).normalize().multiplyScalar(2.5 + U.rnd() * 4.5);
    sInfo.push({ h, d, ph: U.rnd() * 6.28, sp: .2 + U.rnd() * .5 }); }
  scene.add(sat);
  // links: copies to their hub, hubs to near hubs
  const mk = (pts, color, op) => { const g = new THREE.BufferGeometry().setFromPoints(pts); const l = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color, transparent: true, opacity: op })); scene.add(l); return l; };
  const norm = [], bad = [];
  sInfo.forEach((s, i) => { if (i % 3) return; const arr = OUT.includes(s.h) ? bad : norm; arr.push(hubs[s.h], hubs[s.h].clone().add(s.d)); });
  const pairs = [];
  for (let i = 0; i < NH; i++) for (let j = i + 1; j < NH; j++) if (hubs[i].distanceTo(hubs[j]) < R * 1.05) pairs.push([i, j]);
  const hubLines = [];
  pairs.forEach(([i, j]) => { hubLines.push(hubs[i], hubs[j]); });
  const linkN = mk(norm, 0x38d6cc, .35), linkB = mk(bad, 0x38d6cc, .35), linkH = mk(hubLines, 0x5fe8de, .5);
  // pulses travelling along hub links
  const NP = pairs.length * 2, pulses = new THREE.InstancedMesh(new THREE.SphereGeometry(.32, 10, 10), new THREE.MeshBasicMaterial({ color: 0xbffcf6, toneMapped: false }), NP);
  const pInfo = []; for (let i = 0; i < NP; i++) pInfo.push({ p: pairs[i % pairs.length], o: U.rnd(), dir: i < pairs.length ? 1 : -1 });
  scene.add(pulses);
  // viral shares: yellow sparks rising from the lever into the sky
  const NV = 130, shares = new THREE.InstancedMesh(new THREE.OctahedronGeometry(.18), new THREE.MeshBasicMaterial({ color: 0xffd23f, toneMapped: false }), NV);
  const vInfo = []; for (let i = 0; i < NV; i++) vInfo.push({ a: U.rnd() * 6.28, r: .5 + U.rnd() * 10, o: U.rnd(), sp: .25 + U.rnd() * .3 });
  scene.add(shares);
  // sparks when the lever is pulled
  const NK = 160, sparks = new THREE.InstancedMesh(new THREE.SphereGeometry(.1, 6, 6), new THREE.MeshBasicMaterial({ color: 0xffd23f, toneMapped: false }), NK);
  const kInfo = []; for (let i = 0; i < NK; i++) kInfo.push({ d: new THREE.Vector3(U.rnd() - .5, U.rnd() * .8 + .1, U.rnd() - .5).normalize(), sp: 4 + U.rnd() * 7 });
  scene.add(sparks);
  // floor grid
  const grid = new THREE.GridHelper(200, 80, 0x1a6a70, 0x0d2a30); grid.position.y = -4.6; grid.material.transparent = true; grid.material.opacity = .35; scene.add(grid);
  scene.add(new THREE.HemisphereLight(0x4fd0ff, 0x05070a, .7));
  const key = new THREE.PointLight(0x9fe8ff, 60, 40); key.position.set(6, 8, 10); scene.add(key);
  const redL = new THREE.PointLight(0xff2e44, 80, 30); redL.position.set(0, 4, 4); scene.add(redL);
  const meshL = new THREE.PointLight(0x38d6cc, 120, 90); meshL.position.copy(C); scene.add(meshL);
  U.particles(700, 120, 40, 0x5fe8de, .08).position.set(0, -6, -30);

  const teal = new THREE.Color(0x38d6cc), red = new THREE.Color(0xff3b4a), green = new THREE.Color(0x3ee08f), dim = new THREE.Color(0x0e3a40), tmp = new THREE.Color();
  const tPull = tMesh + 0.9;
  return {
    update(t, si, lt, dur, beat, seg) {
      const safe = t >= tSafe;
      // lever angle: up and threatening, then yanked down
      const pull = U.spring(U.seg(t, tPull, tPull + .7));
      pivot.rotation.x = U.lerp(-.55, .95, pull) + (pull < .01 ? Math.sin(t * 2.2) * .04 : 0);
      const pulled = t > tPull + .3, leverHot = !safe && !pulled;
      knobM.emissive.set(safe ? 0x3ee08f : pulled ? 0x38d6cc : 0xff2e44); knobM.emissiveIntensity = safe || pulled ? .7 : 1.1 + .4 * Math.sin(t * 4);
      slotM.emissive.set(safe ? 0x3ee08f : pulled ? 0x38d6cc : 0xff2e44);
      redL.color.set(safe ? 0x3ee08f : 0xff2e44); redL.intensity = leverHot ? 70 + 25 * Math.sin(t * 4) : 40;
      // mesh brightness: dim at the start (looming threat), full during and after the pull
      const live = U.lerp(.45, 1, U.easeIO(U.seg(t, tViral, tViral + 2)));
      const boost = 1 + .8 * Math.max(0, 1 - Math.abs(t - tPull - .5) * 1.2) * (t > tPull ? 1 : 0);
      const outK = (beat === 'outages') ? 1 : 0;
      const recover = U.easeIO(U.seg(t, tNot, tNot + 1.2));
      hubM.forEach((m, i) => {
        const isBad = OUT.includes(i) && t >= tOut + .3 && t < tNot + 1.2;
        const flick = isBad ? (Math.sin(t * 13 + i) > .2 ? 1 : .15) * (1 - recover) + recover : 1;
        m.material.emissive.copy(safe ? green : isBad && recover < .5 ? red : teal);
        m.material.emissiveIntensity = 1.2 * live * flick * boost;
        m.rotation.set(t * .3 + i, t * .4, 0);
        m.scale.setScalar(isBad && recover < .5 ? 1.35 : 1 + .25 * (boost - 1));
      });
      sInfo.forEach((s, i) => {
        const isBad = OUT.includes(s.h) && t >= tOut + .3 && t < tNot + 1.2 && recover < .5;
        const off = isBad && Math.sin(t * 11 + i * .7) < -.1;
        v.copy(s.d).applyAxisAngle(new THREE.Vector3(0, 1, 0), t * s.sp + s.ph).add(hubs[s.h]);
        sc.setScalar(off ? .001 : 1); M.compose(v, q, sc); sat.setMatrixAt(i, M);
        tmp.copy(safe ? green : isBad ? red : teal).multiplyScalar(live * (.7 + .3 * Math.sin(t * 3 + s.ph)) * boost); sat.setColorAt(i, tmp);
      });
      sat.instanceMatrix.needsUpdate = true; sat.instanceColor.needsUpdate = true;
      linkB.material.color.copy(outK && recover < .5 ? red : safe ? green : teal); linkB.material.opacity = outK ? (Math.sin(t * 13) > 0 ? .6 : .12) : .35 * live;
      linkN.material.color.copy(safe ? green : teal); linkN.material.opacity = .35 * live * boost;
      linkH.material.color.copy(safe ? green : teal); linkH.material.opacity = .5 * live * boost;
      pInfo.forEach((p, i) => { const f = (t * .35 + p.o) % 1, a = hubs[p.p[0]], b = hubs[p.p[1]];
        v.lerpVectors(p.dir > 0 ? a : b, p.dir > 0 ? b : a, f); M.compose(v, q, t > tViral ? one : sc.setScalar(.001)); pulses.setMatrixAt(i, M); });
      pulses.instanceMatrix.needsUpdate = true; pulses.material.color.set(safe ? 0xc9ffe0 : 0xbffcf6);
      // viral shares rise only during the viral beat
      const vk = beat === 'viral' ? 1 : 0;
      vInfo.forEach((s, i) => { const f = (lt * s.sp + s.o) % 1;
        v.set(Math.cos(s.a + f * 2) * s.r * (.3 + f), 3 + f * 26, Math.sin(s.a + f * 2) * s.r * (.3 + f) - f * 20);
        sc.setScalar(vk ? 1 - f * .5 : .001); q.setFromEuler(new THREE.Euler(t * 2 + i, t * 3, 0)); M.compose(v, q, sc); shares.setMatrixAt(i, M); });
      q.identity(); shares.instanceMatrix.needsUpdate = true;
      kInfo.forEach((s, i) => { const age = t - tPull - .15, vis = age > 0 && age < 1.1;
        v.set(0, -1.5, 1).addScaledVector(s.d, age * s.sp); v.y -= age * age * 4; M.compose(v, q, sc.setScalar(vis ? 1 : .001)); sparks.setMatrixAt(i, M); });
      sparks.instanceMatrix.needsUpdate = true;
      meshL.color.copy(safe ? green : teal); meshL.intensity = 120 * live * boost;
      // camera: tight on the lever, then reveal the mesh behind it
      const look = new THREE.Vector3();
      if (beat === 'post') { const k = U.easeIO(U.seg(t, 0, 4)); cam.position.set(Math.sin(t * .25) * 5, U.lerp(1, 3, k), U.lerp(30, 35, k)); look.set(0, .3, 0); }
      else if (beat === 'viral') { const k = U.easeIO(U.seg(lt, 0, dur)); cam.position.set(U.lerp(-4, 6, k), U.lerp(3, 8, k), U.lerp(35, 38, k)); look.set(0, U.lerp(.3, 12, k), U.lerp(0, -25, k)); }
      else if (beat === 'outages' || beat === 'notattack') { const a = t * .15; v.set(Math.cos(a) * 6, 4 + Math.sin(a) * 3, 0); cam.position.copy(OM).addScaledVector(ON, 38).add(v); look.copy(OM); look.y -= 7; }
      else if (beat === 'mesh') { const k = U.easeIO(U.seg(lt, 0, .8)), k2 = U.easeIO(U.seg(lt, 1.6, Math.min(dur, 5))); cam.position.set(U.lerp(8, 0, k) + Math.sin(t * .3) * 2, U.lerp(2, 6, k2), U.lerp(28, 36, k2)); look.set(0, U.lerp(.3, 20, k2), U.lerp(0, -30, k2)); }
      else { const a = t * .08 - .3; cam.position.set(Math.sin(a) * 18, 16 + Math.sin(t * .3) * 2, 26 + Math.cos(a) * 8); look.set(0, 9, -36); }
      cam.lookAt(look);
      U.bloom.threshold = .5; U.bloom.strength = .75;
    }
  };
}
