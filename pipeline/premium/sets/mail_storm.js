// Storm of envelopes flying through a giant "inbox" gate. Each carries a seal: green "verified" checks,
// that flip red when revealed as forged. Then a red barrier closes the gate and envelopes shatter on it.
// beats: flood | pass | forged | fixed | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.018);
  const envTex = U.canvasTex(256, 160, (x, w, h) => {
    x.fillStyle = '#e9eef0'; x.beginPath(); x.roundRect(2, 2, w - 4, h - 4, 12); x.fill();
    x.strokeStyle = '#9fb0b8'; x.lineWidth = 5; x.beginPath(); x.moveTo(8, 10); x.lineTo(w / 2, h * .62); x.lineTo(w - 8, 10); x.stroke();
    x.fillStyle = '#c9d3d8'; x.fillRect(22, h - 40, 90, 10); x.fillRect(22, h - 24, 60, 8);
  });
  const NE = 150, env = new THREE.InstancedMesh(new THREE.PlaneGeometry(2.2, 1.4), new THREE.MeshBasicMaterial({ map: envTex, side: THREE.DoubleSide, toneMapped: true, color: 0x6d787e }), NE);
  const seals = new THREE.InstancedMesh(new THREE.CircleGeometry(.32, 24), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false, side: THREE.DoubleSide }), NE);
  scene.add(env, seals);
  const info = []; for (let i = 0; i < NE; i++) { const a = U.rnd() * 6.28, r = 1.5 + U.rnd() * 9; info.push({ x: Math.cos(a) * r, y: Math.sin(a) * r * .9 + 1, z0: U.rnd(), sp: .9 + U.rnd() * .6, rot: U.rnd() * 6.28, fake: U.rnd() < .85 }); seals.setColorAt(i, new THREE.Color(0x3ee08f)); }
  // the gate
  const gateM = new THREE.MeshStandardMaterial({ color: 0x0e1a22, emissive: 0x38d6cc, emissiveIntensity: 1.2, metalness: .7, roughness: .3 });
  const gate = new THREE.Mesh(new THREE.TorusGeometry(12, .7, 24, 120), gateM); scene.add(gate);
  const gate2 = new THREE.Mesh(new THREE.TorusGeometry(13.4, .12, 8, 160), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); scene.add(gate2);
  const barrier = new THREE.Mesh(new THREE.CircleGeometry(11.8, 64), new THREE.MeshBasicMaterial({ color: 0xff2e44, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false, toneMapped: false })); scene.add(barrier);
  const hexTex = U.canvasTex(512, 512, (x, w, h) => { x.strokeStyle = 'rgba(255,120,130,.9)'; x.lineWidth = 3; const s = 36;
    for (let r = 0; r < 18; r++) for (let c = 0; c < 10; c++) { const cx = c * s * 1.5 + (r % 2) * s * .75, cy = r * s * .43; x.beginPath(); for (let k = 0; k < 6; k++) { const an = k * Math.PI / 3; x.lineTo(cx + Math.cos(an) * s * .5, cy + Math.sin(an) * s * .5); } x.closePath(); x.stroke(); } });
  const hex = new THREE.Mesh(new THREE.CircleGeometry(11.8, 64), new THREE.MeshBasicMaterial({ map: hexTex, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false, toneMapped: false })); hex.position.z = .05; scene.add(hex);
  // tunnel rings behind
  for (let i = 1; i < 10; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(12, .06, 6, 100), new THREE.MeshBasicMaterial({ color: 0x1b5a62, transparent: true, opacity: .6 - i * .05 })); r.position.z = -i * 9; scene.add(r); }
  const NS = 220, shards = new THREE.InstancedMesh(new THREE.PlaneGeometry(.35, .22), new THREE.MeshBasicMaterial({ color: 0xffd0d4, side: THREE.DoubleSide, toneMapped: false }), NS); scene.add(shards);
  const sh = []; for (let i = 0; i < NS; i++) sh.push({ x: (U.rnd() - .5) * 18, y: (U.rnd() - .5) * 16, v: new THREE.Vector3(U.rnd() - .5, U.rnd() - .5, U.rnd() * .8 + .2).multiplyScalar(8), ph: U.rnd() });
  scene.add(new THREE.HemisphereLight(0x7fd8ff, 0x05070a, .7));
  const gl = new THREE.PointLight(0x38d6cc, 50, 60); gl.position.set(0, 0, 4); scene.add(gl);
  U.particles(900, 70, 40, 0x5fe8de, .07).position.set(0, -20, -30);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tForged = bStart('forged'), tFixed = bStart('fixed'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3(0, 0, 0), c = new THREE.Color();
  const L = 90; // path length from z=-70 to z=+20
  return {
    update(t, si, lt, dur, beat, seg) {
      const fixed = t >= tFixed, safe = t >= tSafe;
      const reveal = U.seg(t, tForged, tForged + 1.6);
      const density = safe ? .25 : 1;
      info.forEach((d, i) => {
        let p = (d.z0 + t * d.sp * .16) % 1, z = -70 + p * L;
        const show = (i / NE) < density;
        let fall = 0;
        if (fixed && z > -.4 && !safe) { const over = z + .4; z = -.4; fall = over; }  // blocked at the barrier
        e.set(Math.sin(t + d.rot) * .4, d.rot + t * .5 * (fall ? 3 : 1), Math.sin(t * .7 + d.rot) * .3); q.setFromEuler(e);
        v.set(d.x, d.y - fall * fall * .4, z); M.compose(v, q, show && fall < 6 ? s1 : s0); env.setMatrixAt(i, M);
        v.z += .02; M.compose(v, q, show && fall < 6 ? s1 : s0); seals.setMatrixAt(i, M);
        const red = d.fake && reveal > (i % 17) / 17;
        c.set(safe ? 0x3ee08f : red ? 0xff3b4a : 0x3ee08f); seals.setColorAt(i, c);
      });
      env.instanceMatrix.needsUpdate = true; seals.instanceMatrix.needsUpdate = true; seals.instanceColor.needsUpdate = true;
      const bk = U.spring(U.seg(t, tFixed, tFixed + .7));
      barrier.material.opacity = fixed && !safe ? .08 * bk + .03 * Math.sin(t * 9) : 0; hex.material.opacity = fixed && !safe ? .35 * bk : 0;
      sh.forEach((d, i) => { const age = ((t - tFixed) * .9 + d.ph) % 1; const vis = fixed && !safe;
        v.set(d.x * (1 - age * .2), d.y, 0).addScaledVector(d.v, age * .6); e.set(age * 9, age * 7 + i, 0); q.setFromEuler(e); M.compose(v, q, vis ? s1 : s0); shards.setMatrixAt(i, M); });
      shards.instanceMatrix.needsUpdate = true;
      const gc = safe ? 0x3ee08f : fixed ? 0xff2e44 : reveal > .3 ? (Math.sin(t * 14) > 0 ? 0xff2e44 : 0x38d6cc) : (beat === 'pass' ? 0x3ee08f : 0x38d6cc);
      gateM.emissive.set(gc); gate2.material.color.set(gc); gl.color.set(gc);
      gate.rotation.z = t * .15; gate2.rotation.z = -t * .1;
      // camera: inside the stream looking back at the gate, drifting
      const push = U.easeIO(U.seg(t, 0, 3));
      cam.position.set(Math.sin(t * .25) * 5, 2 + Math.sin(t * .4) * 1.5, U.lerp(40, 26, push) - (beat === 'forged' ? 6 * U.easeIO(U.seg(lt, 0, 2)) : 0));
      cam.lookAt(0, 0, -10);
      U.bloom.threshold = .72; U.bloom.strength = .55;
    }
  };
}
