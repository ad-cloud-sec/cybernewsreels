// Cyber 101 #6, ransomware: a wall of file tiles. A red wave locks them one by one (flip to a lock face),
// a giant red padlock drops in front, coins orbit it (pay in crypto). Copies of files fly out (double extortion).
// A green backup drive tower rises, a green sweep restores every tile, the padlock falls away.
// beats: hook | encrypt | ransom | leak | backup | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.016);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(240, 96, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // tiles: front = file, back = lock (two-sided via two instanced planes back to back)
  const fileTex = U.canvasTex(128, 160, (x, w, h) => { x.fillStyle = '#eef3f5'; x.fillRect(0, 0, w, h); x.fillStyle = '#9fb3bd'; x.fillRect(88, 0, 40, 40);
    x.fillStyle = '#38d6cc'; x.fillRect(16, 56, 96, 12); x.fillStyle = '#1d2b38'; x.fillRect(16, 84, 96, 10); x.fillRect(16, 106, 70, 10); x.fillRect(16, 128, 84, 10); });
  const lockTex = U.canvasTex(128, 160, (x, w, h) => { x.fillStyle = '#2a070c'; x.fillRect(0, 0, w, h); x.strokeStyle = '#ff3b4a'; x.lineWidth = 12;
    x.beginPath(); x.arc(64, 64, 24, Math.PI, 0); x.stroke(); x.fillStyle = '#ff3b4a'; x.fillRect(28, 64, 72, 58); x.fillStyle = '#2a070c'; x.fillRect(59, 80, 10, 24); });
  const COLS = 9, ROWS = 7, N = COLS * ROWS;
  const fM = new THREE.MeshStandardMaterial({ map: fileTex, emissive: 0xffffff, emissiveMap: fileTex, emissiveIntensity: .25, roughness: .5, color: 0xc4ced4, side: THREE.FrontSide });
  const lM = new THREE.MeshBasicMaterial({ map: lockTex, toneMapped: false, side: THREE.FrontSide });
  const g = new THREE.PlaneGeometry(2.4, 3);
  const fronts = new THREE.InstancedMesh(g, fM, N), backs = new THREE.InstancedMesh(g, lM, N); scene.add(fronts, backs);
  const tiles = []; for (let i = 0; i < N; i++) { const c = i % COLS, r = Math.floor(i / COLS); const x = (c - (COLS - 1) / 2) * 2.9, y = 2.6 + r * 3.5;
    tiles.push({ x, y, d: Math.hypot(x, y - 13) / 14 + U.rnd() * .15, fly: U.rnd() < .3, fx: (U.rnd() - .5) * 2, fy: U.rnd(), sp: .6 + U.rnd() * .6 }); }
  // padlock
  const lockG = new THREE.Group(); scene.add(lockG);
  const redM = new THREE.MeshStandardMaterial({ color: 0x5a0a12, emissive: 0xff3b4a, emissiveIntensity: .9, metalness: .6, roughness: .3 });
  const shackle = new THREE.Mesh(new THREE.TorusGeometry(2.6, .55, 16, 40, Math.PI), new THREE.MeshStandardMaterial({ color: 0xaab8c0, metalness: .95, roughness: .2 })); shackle.position.y = 2.6; lockG.add(shackle);
  const legL = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, 1.6, 14), shackle.material); legL.position.set(-2.6, 1.8, 0); lockG.add(legL);
  const legR = legL.clone(); legR.position.x = 2.6; lockG.add(legR);
  lockG.add(new THREE.Mesh(new U.RoundedBoxGeometry(7.4, 6, 2.4, 3, .6), redM));
  const hole = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, 2.6, 14), new THREE.MeshBasicMaterial({ color: 0x0b0205 })); hole.rotation.x = Math.PI / 2; lockG.add(hole);
  lockG.position.set(0, 40, 8);
  // coins orbiting the lock
  const NCo = 16, coinM = new THREE.MeshStandardMaterial({ color: 0xffd23f, emissive: 0xffb000, emissiveIntensity: .7, metalness: .8, roughness: .25 });
  const coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(.8, .8, .2, 22), coinM, NCo); scene.add(coins);
  // backup tower
  const bk = new THREE.Group(); scene.add(bk); const gM = new THREE.MeshStandardMaterial({ color: 0x0f2a1c, emissive: 0x3ee08f, emissiveIntensity: .8, metalness: .6, roughness: .3 });
  for (let k = 0; k < 4; k++) { const d = new THREE.Mesh(new U.RoundedBoxGeometry(5, 1.8, 4, 2, .3), gM); d.position.y = 1 + k * 2.1; bk.add(d); }
  bk.position.set(11, -12, 9);
  const sweepM = new THREE.MeshBasicMaterial({ color: 0x3ee08f, transparent: true, opacity: .0, toneMapped: false });
  const sweep = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 28), sweepM); sweep.position.set(0, 13, 1.2); scene.add(sweep);
  // lights
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const teal = new THREE.PointLight(0x38d6cc, 50, 60); teal.position.set(0, 16, 16); scene.add(teal);
  const red = new THREE.PointLight(0xff2e44, 0, 60); red.position.set(0, 12, 14); scene.add(red);
  const green = new THREE.PointLight(0x3ee08f, 0, 60); green.position.set(10, 12, 14); scene.add(green);
  U.particles(500, 110, 30, 0x9fd8e8, .06);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tEnc = bStart('encrypt'), tRan = bStart('ransom'), tLeak = bStart('leak'), tBk = bStart('backup'), tSafe = bStart('safe');
  const tLock0 = Math.min(tEnc, 1.4);   // the hook already shows the first wave
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  const tRestore = tBk + 1.2;
  return {
    update(t, si, lt, dur, beat) {
      // tile flip: 0 = file side, PI = lock side. Locks spread from the top centre, restore sweeps left to right.
      tiles.forEach((p, i) => {
        const lk = U.ease(U.seg(t, tLock0 + p.d * 1.6, tLock0 + p.d * 1.6 + .45));
        const rs = U.ease(U.seg(t, tRestore + (p.x + 13) / 26 * 1.6, tRestore + (p.x + 13) / 26 * 1.6 + .4));
        const ang = Math.PI * lk * (1 - rs);
        let x = p.x, y = p.y, z = 0;
        if (p.fly && t >= tLeak && t < tRestore + 2) { const a = Math.min(1, (t - tLeak) * .45 * p.sp); const back = U.ease(U.seg(t, tRestore, tRestore + 1.5));
          x += p.fx * 10 * a * (1 - back); y += (4 + p.fy * 6) * a * (1 - back); z += 16 * a * (1 - back); }
        e.set(0, ang, 0); q.setFromEuler(e); v.set(x, y, z); M.compose(v, q, s1); fronts.setMatrixAt(i, M);
        e.set(0, ang + Math.PI, 0); q.setFromEuler(e); M.compose(v, q, s1); backs.setMatrixAt(i, M);
      });
      fronts.instanceMatrix.needsUpdate = true; backs.instanceMatrix.needsUpdate = true;
      // padlock drop, fall away at restore
      const ld = U.spring(U.seg(t, tRan, tRan + .9)); const lf = U.ease(U.seg(t, tRestore + .8, tRestore + 2));
      lockG.position.set(0, U.lerp(40, 13, ld) - lf * 30, 8); lockG.rotation.set(lf * .8, Math.sin(t * .7) * .3, lf * .5);
      shackle.position.y = 2.6 + (t >= tSafe ? U.ease(U.seg(t, tSafe, tSafe + .5)) * 1.5 : 0);
      // coins
      const cv = t >= tRan + .4 && t < tRestore;
      for (let i = 0; i < NCo; i++) { const a = i / NCo * Math.PI * 2 + t * 1.2; v.set(Math.cos(a) * 7, 13 + Math.sin(a * 2 + t) * 1.2, 8 + Math.sin(a) * 7);
        e.set(Math.PI / 2, a, 0); q.setFromEuler(e); M.compose(v, q, cv ? s1 : s0); coins.setMatrixAt(i, M); }
      coins.instanceMatrix.needsUpdate = true;
      // backup tower + sweep
      const br = U.spring(U.seg(t, tBk, tBk + 1)); bk.position.y = U.lerp(-12, 0, br);
      const sw = U.seg(t, tRestore, tRestore + 2); sweep.position.x = U.lerp(-14, 14, sw); sweepM.opacity = sw > 0 && sw < 1 ? .8 : 0;
      const locked = t >= tLock0 + .4 && t < tRestore + 1;
      red.intensity = locked ? 60 + 20 * Math.sin(t * 6) : 0; green.intensity = 80 * br; teal.intensity = locked ? 25 : 50;
      // camera
      if (beat === 'hook') { cam.position.set(Math.sin(t * .3) * 5, 13, 40 - t * 1.6); cam.lookAt(0, 13, 0); }
      else if (beat === 'encrypt') { cam.position.set(-10 + lt * .9, 12, 26); cam.lookAt(0, 12, 0); }
      else if (beat === 'ransom') { cam.position.set(4, 14, 30 - lt * .8); cam.lookAt(0, 13, 6); }
      else if (beat === 'leak') { cam.position.set(12 - lt * .6, 15, 40); cam.lookAt(0, 14, 8); }
      else if (beat === 'backup') { cam.position.set(20 - lt * .8, 10, 34); cam.lookAt(5, 9, 4); }
      else { cam.position.set(Math.sin(t * .2) * 10, 14, 38); cam.lookAt(0, 12, 0); }
      U.bloom.threshold = .58; U.bloom.strength = .6;
    }
  };
}
