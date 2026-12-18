// ID verification provider breached (Booking.com, Dec 18): a travel platform tower on the left sends ID cards
// through a glass pipe to an outside "ID checker" block with a face-scan ring. The checker flashes red and the
// cards burst out of it into the dark. The platform tower gets its own teal shield (own systems not hit).
// Then a phone rises with a green shield: only pay in the official app.
// beats: hook | provider | leaked | unaffected | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.018);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(260, 260), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(260, 104, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // platform tower (left)
  const winTex = U.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h);
    for (let r = 0; r < 28; r++) for (let c = 0; c < 5; c++) if (U.rnd() < .6) { x.fillStyle = U.rnd() < .8 ? '#38d6cc' : '#eef3f5'; x.fillRect(c * 50 + 12, r * 18 + 5, 28, 9); } });
  const tM = new THREE.MeshStandardMaterial({ color: 0x0e1b24, emissive: 0xffffff, emissiveMap: winTex, emissiveIntensity: .9, map: winTex, metalness: .5, roughness: .35 });
  const tower = new THREE.Mesh(new U.RoundedBoxGeometry(7, 16, 7, 3, .6), tM); tower.position.set(-8, 8, 0); scene.add(tower);
  const towerShieldM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: 0, toneMapped: false });
  const towerShield = new THREE.Mesh(new THREE.IcosahedronGeometry(9.5, 2), towerShieldM); towerShield.position.set(-8, 8, 0); towerShield.scale.y = 1.15; scene.add(towerShield);
  // checker block (right) with face-scan ring
  const cM = new THREE.MeshStandardMaterial({ color: 0x15222c, emissive: 0x38d6cc, emissiveIntensity: .25, metalness: .6, roughness: .3 });
  const checker = new THREE.Mesh(new U.RoundedBoxGeometry(9, 9, 7, 3, .8), cM); checker.position.set(8, 4.5, 0); scene.add(checker);
  const ringM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(2.6, .28, 12, 48), ringM); ring.position.set(8, 5, 3.7); scene.add(ring);
  const faceM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, wireframe: true, transparent: true, opacity: .8, toneMapped: false });
  const face = new THREE.Mesh(new THREE.SphereGeometry(1.5, 10, 8), faceM); face.scale.set(.85, 1.1, .6); face.position.set(8, 5, 3.8); scene.add(face);
  // glass pipe from tower to checker
  const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(-4.5, 12, 0), new THREE.Vector3(-1.5, 15, 2), new THREE.Vector3(3, 14, 2), new THREE.Vector3(6, 9.5, 0)]);
  const pipeM = new THREE.MeshStandardMaterial({ color: 0x0b2a30, emissive: 0x38d6cc, emissiveIntensity: .35, transparent: true, opacity: .35, depthWrite: false });
  scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 80, .9, 14), pipeM));
  // ID cards (instanced): ride the pipe, then burst out of the checker
  const idTex = U.canvasTex(256, 160, (x, w, h) => { x.fillStyle = '#1d3f74'; x.fillRect(0, 0, w, h); x.fillStyle = '#e8c76a'; x.fillRect(0, 0, w, 26);
    x.fillStyle = '#cfd8de'; x.beginPath(); x.arc(56, 88, 28, 0, 7); x.fill(); x.fillRect(28, 118, 56, 26);
    x.fillStyle = '#e8c76a'; x.fillRect(110, 56, 120, 12); x.fillRect(110, 84, 96, 12); x.fillRect(110, 112, 110, 12); });
  const NC = 40; const cardM = new THREE.MeshBasicMaterial({ map: idTex, side: THREE.DoubleSide, transparent: true });
  const cards = new THREE.InstancedMesh(new THREE.PlaneGeometry(2.4, 1.5), cardM, NC); scene.add(cards);
  const ci = []; for (let i = 0; i < NC; i++) ci.push({ ph: i / NC, dx: (U.rnd() - .5) * 2, dy: .6 + U.rnd(), dz: .4 + U.rnd() * .9, r: U.rnd() * 6, sp: .7 + U.rnd() * .6 });
  // phone for the safe beat
  const phTex = U.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#071018'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#3ee08f'; x.beginPath(); x.moveTo(128, 120); x.lineTo(200, 150); x.lineTo(200, 240); x.quadraticCurveTo(200, 320, 128, 350); x.quadraticCurveTo(56, 320, 56, 240); x.lineTo(56, 150); x.closePath(); x.fill();
    x.strokeStyle = '#04070c'; x.lineWidth = 18; x.beginPath(); x.moveTo(92, 238); x.lineTo(120, 268); x.lineTo(168, 208); x.stroke();
    x.fillStyle = '#38d6cc'; x.fillRect(60, 400, 136, 22); x.fillStyle = '#1d2b38'; x.fillRect(60, 436, 100, 16); });
  const phone = new THREE.Group(); scene.add(phone);
  const body = new THREE.Mesh(new U.RoundedBoxGeometry(5.2, 10, .7, 4, .5), new THREE.MeshStandardMaterial({ color: 0x1d2b38, metalness: .7, roughness: .3 }));
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 9.2), new THREE.MeshBasicMaterial({ map: phTex, toneMapped: false })); scr.position.z = .37;
  phone.add(body, scr); phone.position.set(0, -12, 8);
  // lights
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const teal = new THREE.PointLight(0x38d6cc, 55, 60); teal.position.set(-6, 18, 10); scene.add(teal);
  const alarm = new THREE.PointLight(0xff2e44, 0, 50); alarm.position.set(8, 8, 10); scene.add(alarm);
  const green = new THREE.PointLight(0x3ee08f, 0, 50); green.position.set(0, 10, 16); scene.add(green);
  U.particles(600, 120, 30, 0x9fd8e8, .06);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tLeak = bStart('leaked'), tUn = bStart('unaffected'), tSafe = bStart('safe');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1);
  return {
    update(t, si, lt, dur, beat) {
      const hot = t >= tLeak; const ph = Math.floor(t * 5) % 2;
      const col = t >= tSafe ? 0x3ee08f : hot ? 0xff3b4a : 0x38d6cc;
      ringM.color.set(col); faceM.color.set(col); cM.emissive.set(hot && t < tSafe ? 0xff2e44 : 0x38d6cc);
      cM.emissiveIntensity = hot && t < tSafe ? (ph ? .9 : .35) : .25;
      ring.rotation.z = t * 1.2; face.rotation.y = Math.sin(t) * .5;
      alarm.intensity = hot && t < tSafe ? (ph ? 80 : 20) : 0;
      towerShieldM.opacity = .5 * U.ease(U.seg(t, tUn, tUn + .8)); towerShield.rotation.y = t * .1;
      tM.emissiveIntensity = .9;
      // cards
      ci.forEach((c, i) => {
        if (!hot) { const u = (t * .12 * c.sp + c.ph) % 1; curve.getPointAt(u, v); e.set(0, 0, t + c.r); }
        else { const age = t - tLeak; const k = Math.min(1, age * .5) * (1 + c.ph);
          v.set(8 + c.dx * 9 * k, 6 + c.dy * 7 * k - (t >= tSafe ? (t - tSafe) * (t - tSafe) * 3 : 0), 3 + c.dz * 14 * k); e.set(t * 1.3 + c.r, t * .8 + c.r, 0); }
        if (v.y < .2) v.y = .2;
        q.setFromEuler(e); M.compose(v, q, s1); cards.setMatrixAt(i, M);
      });
      cards.instanceMatrix.needsUpdate = true; cardM.color.set(t >= tSafe ? 0x55606a : 0xffffff);
      // phone
      const pr = U.spring(U.seg(t, tSafe, tSafe + 1.0)); phone.position.y = U.lerp(-12, 13.5, pr); phone.rotation.y = Math.sin(t * .8) * .25;
      green.intensity = 70 * pr; teal.intensity = 55;
      // camera
      if (beat === 'hook') { cam.position.set(Math.sin(t * .3) * 5, 10, 62 - t * 1.6); cam.lookAt(0, 9, 0); }
      else if (beat === 'provider') { cam.position.set(14 + lt * .6, 10, 34 - lt * .7); cam.lookAt(6, 7, 0); }
      else if (beat === 'leaked') { cam.position.set(2, 9, 46 - lt * .6); cam.lookAt(7, 10, 6); }
      else if (beat === 'unaffected') { cam.position.set(-18 + lt * .8, 12, 34); cam.lookAt(-7, 9, 0); }
      else if (beat === 'safe') { cam.position.set(Math.sin(t * .25) * 5, 9, 32); cam.lookAt(0, 7, 6); }
      else { const a = t * .18; cam.position.set(Math.sin(a) * 36, 16, Math.cos(a) * 36); cam.lookAt(0, 8, 0); }
      U.bloom.threshold = .58; U.bloom.strength = .6;
    }
  };
}
