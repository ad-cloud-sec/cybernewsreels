// Dotted data globe. Travel arcs fly IN to a target city (TL.target = [lat, lon]); on "leak" red packets fly OUT.
// Passport-like booklets orbit. beats: apply | leak | portals | probe | safe
export default function (THREE, scene, cam, U, TL) {
  const R = 10, G = new THREE.Group(); scene.add(G);
  const core = new THREE.Mesh(new THREE.SphereGeometry(R * .985, 64, 64), new THREE.MeshStandardMaterial({ color: 0x06111a, roughness: .6, metalness: .3, emissive: 0x041016 }));
  G.add(core);
  const N = 9000, pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) { const y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), th = i * 2.399963;
    pos[i * 3] = Math.cos(th) * r * R; pos[i * 3 + 1] = y * R; pos[i * 3 + 2] = Math.sin(th) * r * R; }
  const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  G.add(new THREE.Points(dg, new THREE.PointsMaterial({ color: 0x38d6cc, size: .07, transparent: true, opacity: .8 })));
  const atm = new THREE.Mesh(new THREE.SphereGeometry(R * 1.08, 48, 48), new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .06, side: THREE.BackSide }));
  G.add(atm);
  const ll = (lat, lon, rr = R) => { const p = (90 - lat) * Math.PI / 180, l = (lon + 180) * Math.PI / 180;
    return new THREE.Vector3(-rr * Math.sin(p) * Math.cos(l), rr * Math.cos(p), rr * Math.sin(p) * Math.sin(l)); };
  const tgt = ll(...(TL.target || [37.5, 127]));
  const hub = new THREE.Mesh(new THREE.SphereGeometry(.35, 16, 16), new THREE.MeshBasicMaterial({ color: 0xffd23f })); hub.position.copy(tgt); G.add(hub);
  const ring = new THREE.Mesh(new THREE.RingGeometry(.6, .8, 48), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, side: THREE.DoubleSide }));
  ring.position.copy(tgt); ring.lookAt(tgt.clone().multiplyScalar(2)); G.add(ring);
  // arcs
  const arcs = [];
  const SRC = [[51, 0], [40, -74], [28, 77], [-33, 151], [35, 139], [1, 104], [48, 2], [55, 37], [19, 73], [-23, -46], [30, 31], [14, 100], [37, -122], [52, 13]];
  SRC.forEach((s, i) => {
    const a = ll(...s), mid = a.clone().add(tgt).multiplyScalar(.5); mid.setLength(R * (1.25 + a.distanceTo(tgt) / R * .25));
    const curve = new THREE.QuadraticBezierCurve3(a, mid, tgt), pts = curve.getPoints(80);
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .9 })); G.add(line);
    const dot = new THREE.Mesh(new THREE.SphereGeometry(.16, 10, 10), new THREE.MeshBasicMaterial({ color: 0xffffff })); G.add(dot);
    arcs.push({ curve, line, dot, off: i * .13 });
  });
  // leak packets
  const leaks = [];
  for (let i = 0; i < 70; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.22, .22, .22), new THREE.MeshBasicMaterial({ color: 0xff2e44 }));
    const dir = new THREE.Vector3(U.rnd() - .5, U.rnd() - .5, U.rnd() - .5).normalize().add(tgt.clone().normalize().multiplyScalar(1.6)).normalize();
    m.userData = { dir, off: U.rnd() * 2, sp: 3 + U.rnd() * 4 }; G.add(m); leaks.push(m); }
  // portals (3 rings around hub)
  const portals = [0, 1, 2].map(i => { const r = new THREE.Mesh(new THREE.TorusGeometry(1.1 + i * .7, .06, 8, 64), new THREE.MeshBasicMaterial({ color: 0xff2e44, transparent: true }));
    r.position.copy(tgt.clone().multiplyScalar(1.02 + i * .05)); r.lookAt(tgt.clone().multiplyScalar(3)); G.add(r); return r; });
  // passports
  const ptex = U.canvasTex(256, 360, (x, w, h) => { x.fillStyle = '#1d3f74'; x.fillRect(0, 0, w, h); x.strokeStyle = '#e8c76a'; x.lineWidth = 6;
    x.beginPath(); x.arc(w / 2, 150, 60, 0, 7); x.stroke(); x.beginPath(); x.moveTo(w / 2 - 60, 150); x.lineTo(w / 2 + 60, 150); x.moveTo(w / 2, 90); x.lineTo(w / 2, 210); x.stroke();
    x.fillStyle = '#e8c76a'; x.font = '700 24px SG'; x.textAlign = 'center'; x.fillText('TRAVEL', w / 2, 270); x.fillText('AUTHORIZATION', w / 2, 302); });
  const books = [];
  for (let i = 0; i < 7; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(1.8, 2.5, .2), [0, 0, 0, 0, 1, 1].map(k => new THREE.MeshStandardMaterial(k ? { map: ptex, roughness: .5 } : { color: 0x16325c })));
    m.userData = { r: 14 + U.rnd() * 3, a: i / 7 * 6.28, y: (U.rnd() - .5) * 10 }; scene.add(m); books.push(m); }
  scene.add(new THREE.HemisphereLight(0x6fd8ff, 0x05070a, .8));
  const dl = new THREE.DirectionalLight(0xffffff, 1.2); dl.position.set(10, 10, 20); scene.add(dl);
  U.particles(1200, 160, 120, 0x5fe8de, .1).position.y = -60;
  // face target to camera: rotate globe so tgt points to +z
  const q = new THREE.Quaternion().setFromUnitVectors(tgt.clone().normalize(), new THREE.Vector3(.25, .35, 1).normalize());
  return {
    update(t, si, lt, dur, beat, seg) {
      const spin = U.lerp(-1.2, 0, U.easeIO(U.seg(t, 0, 3.5)));
      G.quaternion.copy(q).premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), spin + Math.sin(t * .15) * .12));
      const leak = ['leak', 'portals', 'probe'].includes(beat);
      arcs.forEach(({ curve, line, dot, off }) => { const p = ((t * .45 + off) % 1); dot.position.copy(curve.getPoint(p)); line.material.color.set(leak ? 0x1e5a5c : 0x38d6cc); line.material.opacity = leak ? .35 : .9; });
      leaks.forEach(m => { const u = m.userData; const p = leak ? ((t - u.off) * .35 * u.sp / 4) % 1 : 0; m.visible = leak && t > u.off;
        m.position.copy(tgt).addScaledVector(u.dir, p * 9); m.rotation.set(t * 2, t * 3, 0); });
      portals.forEach((r, i) => { r.visible = beat === 'portals' || beat === 'probe'; r.material.opacity = .5 + .5 * Math.sin(t * 6 + i); r.scale.setScalar(1 + .15 * Math.sin(t * 4 + i)); });
      ring.scale.setScalar(1 + (t * 1.2 % 1) * 2.5); ring.material.opacity = 1 - (t * 1.2 % 1);
      hub.material.color.set(leak ? 0xff2e44 : 0xffd23f);
      books.forEach((m, i) => { const u = m.userData, a = u.a + t * .18; m.position.set(Math.cos(a) * u.r, u.y + Math.sin(t + i), Math.sin(a) * u.r * .7); m.rotation.set(.3, -a + 1.2, .1 * Math.sin(t + i)); });
      const k = U.easeIO(U.seg(lt, 0, 1.4)), z = beat === 'leak' ? 28 : beat === 'portals' ? 27 : 34;
      cam.position.set(Math.sin(t * .1) * 4, 2 + Math.sin(t * .2) * 2, U.lerp(z + 6, z, k)); cam.lookAt(0, -1.5, 0);
      U.bloom.strength = leak ? 1.25 : 1.0;
    }
  };
}
