// Federal data hub linked to a ring of state nodes. Data pulses flow, then links snap and retract,
// a shield bubble closes over the hub, and the attacked state nodes flash red.
// beats: links | cut | wait | attack | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.02);
  const hubM = new THREE.MeshStandardMaterial({ color: 0x0c2a33, emissive: 0x38d6cc, emissiveIntensity: .3, metalness: .6, roughness: .25, flatShading: true });
  const hub = new THREE.Mesh(new THREE.IcosahedronGeometry(3, 1), hubM); scene.add(hub);
  const cage = new THREE.Mesh(new THREE.IcosahedronGeometry(4.2, 1), new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: .35 })); scene.add(cage);
  const shield = new THREE.Mesh(new THREE.SphereGeometry(6.5, 48, 32), new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false })); scene.add(shield);
  const shieldW = new THREE.Mesh(new THREE.SphereGeometry(6.55, 24, 16), new THREE.MeshBasicMaterial({ color: 0x7ff5ec, wireframe: true, transparent: true, opacity: 0 })); scene.add(shieldW);
  // rings of platforms
  const ringG = new THREE.TorusGeometry(16, .05, 6, 160);
  for (const [y, o] of [[-4, .5], [0, .25], [4, .5]]) { const r = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({ color: 0x1a6a70, transparent: true, opacity: o })); r.rotation.x = Math.PI / 2; r.position.y = y; scene.add(r); }
  const NN = 26, nodes = [], nodeG = new U.RoundedBoxGeometry(1.4, 1.4, 1.4, 3, .25);
  const attacked = [3, 9, 15, 21];
  for (let i = 0; i < NN; i++) {
    const a = i / NN * Math.PI * 2, y = [-4, 0, 4][i % 3];
    const m = new THREE.Mesh(nodeG, new THREE.MeshStandardMaterial({ color: 0x10202a, emissive: 0x38d6cc, emissiveIntensity: .8, metalness: .5, roughness: .3 }));
    m.position.set(Math.cos(a) * 16, y, Math.sin(a) * 16); scene.add(m);
    const lg = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3()]);
    const line = new THREE.Line(lg, new THREE.LineBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .8 })); scene.add(line);
    const pulse = new THREE.Mesh(new THREE.SphereGeometry(.22, 10, 10), new THREE.MeshBasicMaterial({ color: 0xbffcf6, toneMapped: false })); scene.add(pulse);
    nodes.push({ m, line, pulse, a, y, d: U.rnd(), bad: attacked.includes(i) });
  }
  // sparks for snapping links
  const NS = 200, sparks = new THREE.InstancedMesh(new THREE.SphereGeometry(.09, 6, 6), new THREE.MeshBasicMaterial({ color: 0xffd23f, toneMapped: false }), NS);
  const sinfo = []; for (let i = 0; i < NS; i++) sinfo.push({ n: i % NN, dir: new THREE.Vector3(U.rnd() - .5, U.rnd() - .3, U.rnd() - .5).normalize(), sp: 3 + U.rnd() * 6 });
  scene.add(sparks);
  scene.add(new THREE.HemisphereLight(0x4fd0ff, 0x05070a, .6));
  const key = new THREE.PointLight(0x38d6cc, 90, 60); key.position.set(0, 10, 10); scene.add(key);
  const redL = new THREE.PointLight(0xff2e44, 0, 70); redL.position.set(0, 2, 0); scene.add(redL);
  U.particles(800, 90, 30, 0x5fe8de, .08).position.y = -12;
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tCut = bStart('cut'), tWait = bStart('wait'), tAtk = bStart('attack'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), q = new THREE.Quaternion();
  return {
    update(t, si, lt, dur, beat, seg) {
      hub.rotation.set(t * .2, t * .3, 0); cage.rotation.set(-t * .12, -t * .18, 0);
      const safe = t >= tSafe;
      nodes.forEach((n, i) => {
        const cutAt = tCut + .8 + n.d * 2.2, ck = U.spring(U.seg(t, cutAt, cutAt + .6)); // 0 linked, 1 cut
        const p = n.m.position; const len = 1 - Math.min(1, ck);
        // line from node toward hub, retracting toward node
        const pos = n.line.geometry.attributes.position; pos.setXYZ(0, p.x, p.y, p.z);
        pos.setXYZ(1, p.x * (1 - len) + 0 * len, p.y * (1 - len), p.z * (1 - len)); pos.needsUpdate = true;
        n.line.material.opacity = len > .01 ? .8 : 0;
        const pp = (t * .5 + n.d) % 1; n.pulse.position.set(p.x * (1 - pp), p.y * (1 - pp), p.z * (1 - pp)); n.pulse.visible = len > .98;
        const hot = n.bad && t >= tCut + .3 && !safe;
        const flash = beat === 'attack' && n.bad ? (Math.sin(t * 10) > 0 ? 1.6 : .6) : 1;
        n.m.material.emissive.set(safe ? 0x3ee08f : hot ? 0xff2e44 : 0x38d6cc);
        n.m.material.emissiveIntensity = (hot ? 1.2 : (t >= tCut + 3 ? .35 : .8)) * flash;
        n.m.scale.setScalar(beat === 'attack' && n.bad ? 1.5 + .15 * Math.sin(t * 8) : 1);
        n.m.rotation.set(t * .4 + i, t * .3, 0);
        n.line.material.color.set(hot ? 0xff3b4a : 0x38d6cc); n.pulse.material.color.set(hot ? 0xff7a84 : 0xbffcf6);
        n.ck = ck; n.cutAt = cutAt;
      });
      sinfo.forEach((s, i) => { const n = nodes[s.n], age = t - n.cutAt; const vis = age > 0 && age < .9;
        v.copy(n.m.position).multiplyScalar(.5).addScaledVector(s.dir, age * s.sp); M.compose(v, q, vis ? one : v.set(0, 0, 0).clone().setScalar(0)); sparks.setMatrixAt(i, M); });
      sparks.instanceMatrix.needsUpdate = true;
      const sk = U.easeIO(U.seg(t, tWait - .4, tWait + .8));
      shield.material.opacity = .05 * sk + .02 * sk * Math.sin(t * 3); shieldW.material.opacity = .16 * sk; shieldW.rotation.y = t * .2;
      hubM.emissive.set(safe ? 0x3ee08f : 0x38d6cc);
      redL.intensity = beat === 'attack' ? 120 : (t >= tCut && !safe ? 30 : 0);
      // camera orbit, pulls in on the hub during wait, wide for attack
      const r = beat === 'wait' ? 20 : beat === 'attack' ? 36 : U.lerp(42, 30, U.easeIO(U.seg(t, 0, 4)));
      const a = t * .12 + .6;
      cam.position.set(Math.cos(a) * r, (beat === 'attack' ? 16 : 8) + Math.sin(t * .3) * 2, Math.sin(a) * r);
      cam.lookAt(0, 0, 0);
      U.bloom.threshold = .55; U.bloom.strength = .7;
    }
  };
}
