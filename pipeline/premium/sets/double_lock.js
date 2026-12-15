// Two-factor authentication: a vault door with two locks. Lock 1 is a keyhole (password), lock 2 is a
// code panel fed by a floating phone. A stolen red copy of the key opens lock 1 but bounces off lock 2.
// Then a shield dome deflects attack sparks, and three 2FA methods float up, strongest on top.
// beats: leak | two | blocked | stat | types | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.022);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .22, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -7; scene.add(floor);
  const grid = new THREE.GridHelper(200, 80, 0x123c44, 0x0a1a20); grid.position.y = -6.99; scene.add(grid);
  // vault door
  const steel = new THREE.MeshStandardMaterial({ color: 0x5d6b76, metalness: .9, roughness: .32 });
  const door = new THREE.Group(); scene.add(door);
  const slab = new THREE.Mesh(new THREE.CylinderGeometry(7, 7, 1.4, 80), steel); slab.rotation.x = Math.PI / 2; door.add(slab);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(7.2, .45, 16, 100), new THREE.MeshStandardMaterial({ color: 0x2b363f, metalness: .9, roughness: .3 })); door.add(rim);
  const rimGlowM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false });
  const rimGlow = new THREE.Mesh(new THREE.TorusGeometry(7.75, .07, 8, 160), rimGlowM); door.add(rimGlow);
  for (let i = 0; i < 12; i++) { const b = new THREE.Mesh(new THREE.CylinderGeometry(.32, .32, .5, 16), steel); const a = i / 12 * Math.PI * 2; b.rotation.x = Math.PI / 2; b.position.set(Math.cos(a) * 6.2, Math.sin(a) * 6.2, .85); door.add(b); }
  // lock 1: keyhole ring
  const l1M = new THREE.MeshStandardMaterial({ color: 0x10202a, emissive: 0x38d6cc, emissiveIntensity: .9, metalness: .5, roughness: .3 });
  const lock1 = new THREE.Group(); lock1.position.set(-2.8, 0, .8); door.add(lock1);
  const l1ring = new THREE.Mesh(new THREE.TorusGeometry(1.5, .22, 12, 60), l1M); lock1.add(l1ring);
  const l1hole = new THREE.Mesh(new THREE.CylinderGeometry(.35, .35, .3, 20), new THREE.MeshBasicMaterial({ color: 0x02060a })); l1hole.rotation.x = Math.PI / 2; l1hole.position.y = .25; lock1.add(l1hole);
  const l1slot = new THREE.Mesh(new THREE.BoxGeometry(.28, .9, .3), new THREE.MeshBasicMaterial({ color: 0x02060a })); l1slot.position.y = -.25; lock1.add(l1slot);
  // lock 2: code panel
  const codeTex = (txt, col) => U.canvasTex(512, 300, (x, w, h) => { x.fillStyle = '#061018'; x.fillRect(0, 0, w, h); x.strokeStyle = col; x.lineWidth = 8; x.strokeRect(8, 8, w - 16, h - 16);
    x.fillStyle = col; x.font = '700 40px SG'; x.textAlign = 'center'; x.fillText('ENTER CODE', w / 2, 80); x.font = '900 110px Inter'; x.fillText(txt, w / 2, 210); });
  const tx = { wait: codeTex('_ _ _ _ _ _', '#38d6cc'), ok: codeTex('482 913', '#3ee08f'), no: codeTex('DENIED', '#ff3b4a') };
  const panelM = new THREE.MeshBasicMaterial({ map: tx.wait, toneMapped: false });
  const lock2 = new THREE.Group(); lock2.position.set(2.8, 0, .8); door.add(lock2);
  const frame = new THREE.Mesh(new U.RoundedBoxGeometry(3.4, 2.3, .4, 4, .2), new THREE.MeshStandardMaterial({ color: 0x1a2630, metalness: .8, roughness: .3 })); lock2.add(frame);
  const panel = new THREE.Mesh(new THREE.PlaneGeometry(3, 1.75), panelM); panel.position.z = .21; lock2.add(panel);
  const force = new THREE.Mesh(new THREE.CircleGeometry(2.4, 48), new THREE.MeshBasicMaterial({ color: 0xff2e44, transparent: true, opacity: 0, toneMapped: false, depthWrite: false })); force.position.z = .5; lock2.add(force);
  // keys
  const keyShape = (mat) => { const g = new THREE.Group(); const bow = new THREE.Mesh(new THREE.TorusGeometry(.55, .18, 12, 32), mat); bow.position.x = -1.2; g.add(bow);
    const shaft = new THREE.Mesh(new THREE.BoxGeometry(2, .22, .22), mat); g.add(shaft); for (const [x, h] of [[.6, .45], [.95, .3]]) { const t = new THREE.Mesh(new THREE.BoxGeometry(.18, h, .2), mat); t.position.set(x, -h / 2, 0); g.add(t); } return g; };
  const goldKey = keyShape(new THREE.MeshStandardMaterial({ color: 0xffc83a, metalness: .8, roughness: .25, emissive: 0x6a4a00 })); scene.add(goldKey);
  const redKey = keyShape(new THREE.MeshStandardMaterial({ color: 0xff3b4a, metalness: .5, roughness: .3, emissive: 0x8a0010, emissiveIntensity: 1 })); scene.add(redKey);
  // leaked password slab breaking into particles
  const pwTex = U.canvasTex(640, 160, (x, w, h) => { x.fillStyle = '#0d1a22'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 26); x.fill(); x.strokeStyle = '#ff3b4a'; x.lineWidth = 6; x.stroke();
    x.fillStyle = '#ff7a84'; x.font = '700 34px SG'; x.fillText('PASSWORD', 34, 58); x.fillStyle = '#eef3f5'; x.font = '900 64px Inter'; x.fillText('••••••••••', 34, 128); });
  const pw = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 1.6), new THREE.MeshBasicMaterial({ map: pwTex, transparent: true, toneMapped: false })); scene.add(pw);
  const NP = 260, bits = new THREE.InstancedMesh(new THREE.BoxGeometry(.12, .12, .12), new THREE.MeshBasicMaterial({ color: 0xff5a66, toneMapped: false }), NP); scene.add(bits);
  const bi = []; for (let i = 0; i < NP; i++) bi.push({ x: (U.rnd() - .5) * 6, y: (U.rnd() - .5) * 1.4, v: new THREE.Vector3(U.rnd() - .2, (U.rnd() - .5) * .8, U.rnd() * .6).multiplyScalar(9) });
  // phone feeding lock 2
  const phone = new THREE.Group(); scene.add(phone);
  const phB = new THREE.Mesh(new U.RoundedBoxGeometry(2, 4, .25, 5, .3), new THREE.MeshPhysicalMaterial({ color: 0x1b2228, metalness: .8, roughness: .25, clearcoat: 1 })); phone.add(phB);
  const phTex = U.canvasTex(300, 600, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b2a33'); g.addColorStop(1, '#04070c'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.textAlign = 'center'; x.fillStyle = '#8aa0ab'; x.font = '700 26px SG'; x.fillText('YOUR CODE', w / 2, 230); x.fillStyle = '#3ee08f'; x.font = '900 64px Inter'; x.fillText('482 913', w / 2, 310);
    x.fillStyle = '#8aa0ab'; x.font = '600 22px Inter'; x.fillText('Never share this code', w / 2, 380); });
  const phS = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 3.7), new THREE.MeshBasicMaterial({ map: phTex, toneMapped: false })); phS.position.z = .14; phone.add(phS);
  const beamM = new THREE.MeshBasicMaterial({ color: 0x3ee08f, transparent: true, opacity: 0, toneMapped: false, depthWrite: false });
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, 1, 8), beamM); scene.add(beam);
  // shield dome and sparks
  const dome = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: 0 })); dome.rotation.x = Math.PI / 2; dome.position.z = -1; scene.add(dome);
  const NS = 160, sparks = new THREE.InstancedMesh(new THREE.SphereGeometry(.12, 6, 6), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false }), NS); scene.add(sparks);
  const si_ = []; for (let i = 0; i < NS; i++) { const a = U.rnd() * 6.28, e = U.rnd() * 1.2; si_.push({ d: new THREE.Vector3(Math.cos(a) * Math.cos(e), Math.sin(a) * Math.cos(e), Math.sin(e) + .3).normalize(), ph: U.rnd() }); }
  // 2FA methods (strongest on top): security key, authenticator app, SMS bubble
  const methods = new THREE.Group(); scene.add(methods);
  const mk = (col, geo) => new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x0f1a22, emissive: col, emissiveIntensity: .9, metalness: .5, roughness: .3 }));
  const fido = mk(0x3ee08f, new U.RoundedBoxGeometry(1.2, 2.6, .5, 4, .25)); const fidoRing = new THREE.Mesh(new THREE.TorusGeometry(.32, .1, 8, 24), new THREE.MeshBasicMaterial({ color: 0xeef3f5, toneMapped: false })); fidoRing.position.set(0, .7, .3); fido.add(fidoRing);
  const app = mk(0x38d6cc, new U.RoundedBoxGeometry(1.4, 2.6, .2, 4, .25)); const appS = new THREE.Mesh(new THREE.CircleGeometry(.42, 32), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); appS.position.z = .12; app.add(appS);
  const sms = mk(0xffd23f, new U.RoundedBoxGeometry(2.4, 1.4, .3, 4, .5));
  const mlist = [fido, app, sms]; mlist.forEach((m, i) => { m.position.set(0, 4 - i * 4, 0); methods.add(m); });
  methods.position.set(11, 0, 1);
  scene.add(new THREE.HemisphereLight(0x9fd8ff, 0x05070a, .9));
  const key = new THREE.SpotLight(0xdff6ff, 500, 80, .5, .6, 1.2); key.position.set(-10, 14, 18); scene.add(key, key.target);
  const redL = new THREE.PointLight(0xff2e44, 0, 40); redL.position.set(-4, 3, 8); scene.add(redL);
  const grnL = new THREE.PointLight(0x3ee08f, 0, 40); grnL.position.set(4, 2, 8); scene.add(grnL);
  U.particles(700, 80, 30, 0x5fe8de, .07).position.y = -8;
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tTwo = bStart('two'), tBlocked = bStart('blocked'), tStat = bStart('stat'), tTypes = bStart('types'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  let cur = null; const setPanel = t => { if (t !== cur) { panelM.map = t; panelM.needsUpdate = true; cur = t; } };
  return {
    update(t, si, lt, dur, beat, seg) {
      const safe = t >= tSafe;
      // leaked password shatters at the start
      const shat = U.seg(t, .9, 2.6);
      pw.position.set(-1, 4.6, 6); pw.material.opacity = 1 - U.seg(t, .9, 1.2); pw.visible = t < tTwo;
      bi.forEach((b, i) => { v.set(-1 + b.x, 4.6 + b.y, 6).addScaledVector(b.v, shat * .6); e.set(t * 4 + i, t * 3, 0); q.setFromEuler(e); M.compose(v, q, shat > 0 && shat < 1 ? s1 : s0); bits.setMatrixAt(i, M); });
      bits.instanceMatrix.needsUpdate = true;
      // red copy of the key appears out of the leak
      const rk = U.spring(U.seg(t, 1.4, 2.4));
      // gold key sits by lock 1 during "two", red key attacks during "blocked"
      goldKey.visible = t >= tTwo && t < tBlocked; goldKey.position.set(-6.5, 2.4, 3); goldKey.rotation.set(0, 0, Math.sin(t * 2) * .1);
      let rx = U.lerp(-1, -7, rk), ry = U.lerp(4.6, 2.4, rk), rz = 6, rrot = Math.sin(t * 2) * .2;
      if (t >= tBlocked) { const k1 = U.easeIO(U.seg(t, tBlocked + .2, tBlocked + 1.2)), k2 = U.seg(t, tBlocked + 1.8, tBlocked + 2.6);
        rx = U.lerp(-7, -4.6, k1) + Math.sin(k2 * Math.PI) * -2.5 * (k2 < 1 ? 1 : 0); ry = U.lerp(2.4, 0, k1); rz = U.lerp(6, 1.8, k1); rrot = 0; }
      redKey.position.set(rx, ry, rz); redKey.rotation.set(0, 0, rrot); redKey.visible = t > 1.3 && t < tStat;
      // lock states
      const l1open = t >= tBlocked + 1.2 && !safe;
      l1ring.rotation.z = l1open ? -Math.PI / 2 * U.spring(U.seg(t, tBlocked + 1.2, tBlocked + 1.7)) : 0;
      l1M.emissive.set(safe ? 0x3ee08f : l1open ? 0xffd23f : 0x38d6cc);
      const deny = t >= tBlocked + 1.6 && t < tStat;
      setPanel(safe ? tx.ok : deny ? tx.no : (t >= tTwo + 2.5 && t < tBlocked) ? tx.ok : tx.wait);
      force.material.opacity = deny ? .3 + .2 * Math.sin(t * 14) : 0;
      redL.intensity = (t < tTwo && t > .9) || deny ? 110 : 0; grnL.intensity = safe || (t >= tTwo + 2.5 && t < tBlocked) ? 90 : 0;
      // phone and beam during "two" and "safe"
      const ph = U.spring(U.seg(t, tTwo + 1.2, tTwo + 2)); const phOn = (t >= tTwo && t < tBlocked) || safe;
      phone.position.set(7.2, U.lerp(-9, 1.5, phOn ? ph : 0), 4); phone.rotation.y = -.5 + Math.sin(t) * .1; phone.visible = phOn;
      const bOn = phOn && t >= tTwo + 2; beamM.opacity = bOn ? .55 + .2 * Math.sin(t * 10) : 0;
      if (bOn) { const a = new THREE.Vector3(6.6, 1.5, 4.2), b2 = new THREE.Vector3(2.8, 0, 1.2); beam.position.copy(a).add(b2).multiplyScalar(.5); beam.scale.set(1, a.distanceTo(b2), 1); beam.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b2.clone().sub(a).normalize()); }
      rimGlowM.color.set(safe ? 0x3ee08f : deny ? 0xff2e44 : 0x38d6cc);
      // shield and sparks during "stat"
      const dk = t >= tStat && t < tTypes ? U.spring(U.seg(t, tStat, tStat + .8)) : 0; dome.material.opacity = .25 * dk; dome.scale.setScalar(.6 + .4 * dk);
      si_.forEach((s, i) => { const p = ((t - tStat) * .7 + s.ph) % 1; const r = 26 - p * 16 + (p > .9 ? (p - .9) * 60 : 0); v.copy(s.d).multiplyScalar(Math.max(10.2, r)); v.z -= 1; M.compose(v, q, dk > .1 && p < .95 ? s1 : s0); sparks.setMatrixAt(i, M); });
      sparks.instanceMatrix.needsUpdate = true;
      // methods rise in during "types"
      const mt = t >= tTypes && t < tSafe; mlist.forEach((m, i) => { const k = U.spring(U.seg(t, tTypes + .3 + i * .5, tTypes + 1 + i * .5)); m.scale.setScalar(mt ? k + 1e-4 : 1e-4); m.rotation.y = Math.sin(t * .8 + i) * .5; });
      door.rotation.y = Math.sin(t * .25) * .12;
      // camera
      let p = new THREE.Vector3(Math.sin(t * .2) * 3, 1.5, 30), look = new THREE.Vector3(0, 0, 0);
      if (beat === 'leak') { p.set(-1 + Math.sin(t * .4) * 1.5, 4, 16); look.set(-2, 3.4, 4); }
      if (beat === 'two') { p.set(1.5, -1.5, 30); look.set(1.5, -1.5, 1); }
      if (beat === 'blocked') { p.set(-2, 1, 20); look.set(-.5, -.5, 1); }
      if (beat === 'stat') { p.set(Math.sin(t * .3) * 10, 8, 30); look.set(0, 0, 0); }
      if (beat === 'types') { p.set(9, -1, 20); look.set(10.5, 3.2, 1); }
      cam.position.copy(p); cam.lookAt(look);
      U.bloom.threshold = .5; U.bloom.strength = .8;
    }
  };
}
