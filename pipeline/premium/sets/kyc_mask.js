// AI selfies beat online KYC (Delhi loan fraud, Dec 18): a giant phone shows a selfie check with a scan line.
// A wireframe face (no real person) glitches red as a fake, a forged ID card slides in, the check passes anyway.
// Loan coins pour out of the phone into mule-account boxes. Police strobes, cages drop over the boxes.
// Then a green credit-report sheet rises: check what's in your name.
// beats: hook | fake | loans | arrested | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.018);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(240, 96, 0x1a2f44, 0x0a1420); grid.position.y = .01; scene.add(grid);
  // phone
  const scrTex = U.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#06101a'; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#38d6cc'; x.lineWidth = 8; const B = (a, b, dx, dy) => { x.beginPath(); x.moveTo(a + dx * 40, b); x.lineTo(a, b); x.lineTo(a, b + dy * 40); x.stroke(); };
    B(40, 110, 1, 1); B(216, 110, -1, 1); B(40, 390, 1, -1); B(216, 390, -1, -1);
    x.fillStyle = '#1d2b38'; x.fillRect(48, 430, 160, 18); x.fillRect(70, 460, 116, 14); });
  const phone = new THREE.Group(); scene.add(phone);
  phone.add(new THREE.Mesh(new U.RoundedBoxGeometry(9, 17, 1, 4, .9), new THREE.MeshStandardMaterial({ color: 0x1d2b38, metalness: .7, roughness: .3 })));
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(8, 16), new THREE.MeshBasicMaterial({ map: scrTex, toneMapped: false })); scr.position.z = .52; phone.add(scr);
  phone.position.set(0, 10, 0);
  // wireframe face in front of the screen
  const faceM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: .85, toneMapped: false });
  const face = new THREE.Mesh(new THREE.IcosahedronGeometry(2.6, 3), faceM); face.scale.set(.82, 1.08, .7); face.position.set(0, 11.6, 1.6); scene.add(face);
  const scanM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .8, toneMapped: false });
  const scan = new THREE.Mesh(new THREE.PlaneGeometry(7, .18), scanM); scan.position.set(0, 10, 1.9); scene.add(scan);
  // forged ID card
  const idTex = U.canvasTex(256, 160, (x, w, h) => { x.fillStyle = '#eef3f5'; x.fillRect(0, 0, w, h); x.fillStyle = '#ff3b4a'; x.fillRect(0, 0, w, 24);
    x.fillStyle = '#9fb3bd'; x.beginPath(); x.arc(54, 90, 26, 0, 7); x.fill(); x.fillRect(28, 118, 52, 24);
    x.fillStyle = '#1d2b38'; x.fillRect(104, 54, 124, 12); x.fillRect(104, 82, 100, 12); x.fillRect(104, 110, 116, 12);
    x.save(); x.translate(160, 110); x.rotate(-.35); x.strokeStyle = '#ff3b4a'; x.lineWidth = 6; x.strokeRect(-60, -22, 120, 44); x.fillStyle = '#ff3b4a'; x.font = '700 30px SG'; x.textAlign = 'center'; x.fillText('FAKE', 0, 11); x.restore(); });
  const idCard = new THREE.Mesh(new THREE.PlaneGeometry(6, 3.75), new THREE.MeshBasicMaterial({ map: idTex, side: THREE.DoubleSide, color: 0xa8b2b8 })); scene.add(idCard);
  // mule boxes + cages
  const NB = 4, boxes = [];
  for (let i = 0; i < NB; i++) { const x = (i - 1.5) * 8;
    const m = new THREE.MeshStandardMaterial({ color: 0x15222c, emissive: 0xffd23f, emissiveIntensity: .15, metalness: .5, roughness: .4 });
    const b = new THREE.Mesh(new U.RoundedBoxGeometry(4, 3, 4, 2, .4), m); b.position.set(x, 1.5, 14); scene.add(b);
    const cage = new THREE.Group(); for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2;
      const bar = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, 5, 6), new THREE.MeshStandardMaterial({ color: 0x9fb3bd, metalness: .9, roughness: .2 })); bar.position.set(Math.cos(a) * 2.9, 2.5, Math.sin(a) * 2.9); cage.add(bar); }
    const lid = new THREE.Mesh(new THREE.TorusGeometry(2.9, .12, 6, 30), new THREE.MeshStandardMaterial({ color: 0x9fb3bd, metalness: .9 })); lid.rotation.x = Math.PI / 2; lid.position.y = 5; cage.add(lid);
    cage.position.set(x, 30, 14); scene.add(cage); boxes.push({ b, m, cage, x }); }
  // coins (instanced) from phone to boxes
  const NCo = 48; const coinM = new THREE.MeshStandardMaterial({ color: 0xffd23f, emissive: 0xffb000, emissiveIntensity: .7, metalness: .8, roughness: .25 });
  const coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(.6, .6, .16, 20), coinM, NCo); scene.add(coins);
  const co = []; for (let i = 0; i < NCo; i++) co.push({ ph: U.rnd(), to: i % NB, r: U.rnd() * 6 });
  // green report sheet (safe)
  const repTex = U.canvasTex(256, 340, (x, w, h) => { x.fillStyle = '#eef3f5'; x.fillRect(0, 0, w, h); x.fillStyle = '#3ee08f'; x.fillRect(0, 0, w, 40);
    for (let r = 0; r < 6; r++) { x.fillStyle = '#1d2b38'; x.fillRect(24, 70 + r * 42, 140, 12); x.fillStyle = '#3ee08f'; x.beginPath(); x.arc(214, 76 + r * 42, 11, 0, 7); x.fill(); } });
  const report = new THREE.Mesh(new THREE.PlaneGeometry(6, 8), new THREE.MeshBasicMaterial({ map: repTex, side: THREE.DoubleSide, color: 0xb0bac0 })); scene.add(report);
  // lights
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const key = new THREE.PointLight(0x38d6cc, 50, 60); key.position.set(0, 16, 14); scene.add(key);
  const red = new THREE.PointLight(0xff2e44, 0, 50); red.position.set(-10, 8, 18); scene.add(red);
  const blue = new THREE.PointLight(0x2e6bff, 0, 50); blue.position.set(10, 8, 18); scene.add(blue);
  const green = new THREE.PointLight(0x3ee08f, 0, 50); green.position.set(0, 14, 12); scene.add(green);
  U.particles(500, 110, 30, 0x9fd8e8, .06);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tFake = bStart('fake'), tLoans = bStart('loans'), tArr = bStart('arrested'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  return {
    update(t, si, lt, dur, beat) {
      const fake = t >= tFake && t < tSafe; const ph = Math.floor(t * 6) % 2;
      const fc = t >= tSafe ? 0x3ee08f : fake ? 0xff3b4a : 0x38d6cc;
      faceM.color.set(fc); scanM.color.set(t >= tFake && t < tArr ? 0x3ee08f : fc);
      face.rotation.y = Math.sin(t * .9) * .5;
      face.position.x = fake && t < tArr ? Math.sin(t * 37) * .12 * ph : 0;
      scan.position.y = 10 + Math.sin(t * 2.2) * 5.5;
      // ID card slides in
      const ic = U.spring(U.seg(t, tFake + .3, tFake + 1.1)) * (1 - U.ease(U.seg(t, tArr, tArr + 1)));
      idCard.position.set(U.lerp(-22, -7.5, ic), 6.5, 3); idCard.rotation.set(0, .45, -.12 + Math.sin(t) * .05); idCard.visible = ic > .01;
      // coins
      const flowing = t >= tLoans && t < tArr + .6;
      co.forEach((c, i) => { const u = (t * .45 + c.ph) % 1; const bx = boxes[c.to].x;
        v.set(U.lerp(0, bx, u), U.lerp(6, 2.6, u) + Math.sin(u * Math.PI) * 6, U.lerp(1, 14, u));
        e.set(t * 3 + c.r, c.r, t * 2); q.setFromEuler(e); M.compose(v, q, flowing ? s1 : s0); coins.setMatrixAt(i, M); });
      coins.instanceMatrix.needsUpdate = true;
      boxes.forEach((b, i) => { b.m.emissiveIntensity = flowing ? .5 + .3 * Math.sin(t * 6 + i) : .15;
        const d = U.ease(U.seg(t, tArr + .2 + i * .15, tArr + .9 + i * .15)); b.cage.position.y = U.lerp(30, 0, d); });
      const police = t >= tArr && t < tSafe; red.intensity = police ? (ph ? 90 : 0) : 0; blue.intensity = police ? (ph ? 0 : 90) : 0;
      // report
      const rp = U.spring(U.seg(t, tSafe + .2, tSafe + 1.1)); report.position.set(5.5, U.lerp(-8, 16, rp), -1); report.scale.setScalar(.6); report.rotation.y = -.4 + Math.sin(t * .7) * .1;
      green.intensity = 70 * rp; key.intensity = 50;
      // camera
      if (beat === 'hook') { cam.position.set(Math.sin(t * .4) * 5, 12, 34 - t * 1.6); cam.lookAt(0, 10.5, 0); }
      else if (beat === 'fake') { cam.position.set(-8 + lt * .5, 10, 24); cam.lookAt(-2, 9, 1); }
      else if (beat === 'loans') { cam.position.set(14, 14, 36 - lt * .5); cam.lookAt(0, 5, 8); }
      else if (beat === 'arrested') { cam.position.set(-6 + lt * .7, 9, 34); cam.lookAt(0, 3, 12); }
      else if (beat === 'safe') { cam.position.set(4 + Math.sin(t * .3) * 4, 11, 28); cam.lookAt(3, 9, 2); }
      else { const a = t * .18; cam.position.set(Math.sin(a) * 34, 15, Math.cos(a) * 34); cam.lookAt(0, 8, 4); }
      U.bloom.threshold = .58; U.bloom.strength = .6;
    }
  };
}
