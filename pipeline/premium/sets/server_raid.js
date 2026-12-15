// Ransomware server hall being raided: two rows of racks with blinking LEDs, police strobes sweep in,
// racks go dark one by one, a glowing seizure padlock rises at the end of the aisle, coins drain upward.
// beats: lair | raid | seized | money | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.022);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 200), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .18, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(200, 100, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  const N = 14, rackG = new THREE.BoxGeometry(2.6, 8, 2.4), rackTex = U.canvasTex(128, 384, (x, w, h) => { x.fillStyle = '#3a4a58'; x.fillRect(0, 0, w, h); for (let r = 0; r < 14; r++) { x.fillStyle = '#10171e'; x.fillRect(10, 10 + r * 26.5, w - 20, 20); x.fillStyle = '#5a6e7e'; for (let c = 0; c < 9; c++) x.fillRect(16 + c * 11, 14 + r * 26.5, 6, 12); } x.strokeStyle = '#4a5c6a'; x.lineWidth = 4; x.strokeRect(2, 2, w - 4, h - 4); }),
    rackM = new THREE.MeshStandardMaterial({ map: rackTex, color: 0x8899a6, metalness: .55, roughness: .45, emissive: 0x6f8ea0, emissiveMap: rackTex, emissiveIntensity: .55 });
  const racks = new THREE.InstancedMesh(rackG, rackM, N * 2); scene.add(racks);
  const LPR = 14, leds = new THREE.InstancedMesh(new THREE.BoxGeometry(.08, .1, .5), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), N * 2 * LPR);
  scene.add(leds);
  const M = new THREE.Matrix4(), info = []; let li = 0;
  for (let side = 0; side < 2; side++) for (let i = 0; i < N; i++) {
    const x = side ? 4.4 : -4.4, z = -i * 3.4; M.makeTranslation(x, 4, z); racks.setMatrixAt(side * N + i, M);
    for (let k = 0; k < LPR; k++) {
      M.makeTranslation(x + (side ? -1.33 : 1.33), .9 + k * .5, z + (U.rnd() - .5) * 1.6); leds.setMatrixAt(li, M);
      info.push({ i, ph: U.rnd() * 6.28, sp: 2 + U.rnd() * 9, off: U.rnd() }); leds.setColorAt(li, new THREE.Color(0xff3b4a)); li++;
    }
  }
  // cable trays overhead
  for (const x of [-4.4, 4.4]) { const tr = new THREE.Mesh(new THREE.BoxGeometry(2.2, .2, N * 3.4 + 6), new THREE.MeshStandardMaterial({ color: 0x1a2530, metalness: .7, roughness: .4 })); tr.position.set(x, 9.2, -N * 1.7 + 1.7); scene.add(tr); }
  // seizure padlock
  const lock = new THREE.Group(); scene.add(lock);
  const lmat = new THREE.MeshStandardMaterial({ color: 0x0b2a4a, emissive: 0x2f8cff, emissiveIntensity: 1.4, metalness: .6, roughness: .3 });
  const body = new THREE.Mesh(new U.RoundedBoxGeometry(5, 4.2, 1.6, 4, .4), lmat); lock.add(body);
  const shackle = new THREE.Mesh(new THREE.TorusGeometry(1.7, .38, 16, 40, Math.PI), lmat); shackle.position.y = 2.1; lock.add(shackle);
  const hole = new THREE.Mesh(new THREE.CylinderGeometry(.35, .35, 1.7, 20), new THREE.MeshBasicMaterial({ color: 0x02060c })); hole.rotation.x = Math.PI / 2; hole.position.y = -.2; lock.add(hole);
  lock.position.set(0, -6, -N * 3.4 - 2); lock.scale.setScalar(.62);
  // coins
  const NC = 90, coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .35, .08, 20), new THREE.MeshStandardMaterial({ color: 0xffc83a, metalness: .45, roughness: .3, emissive: 0x8a5e00, emissiveIntensity: .35 }), NC);
  const cinfo = []; for (let i = 0; i < NC; i++) cinfo.push({ x: (U.rnd() - .5) * 8, z: -12 - U.rnd() * 16, ph: U.rnd(), sp: .6 + U.rnd() * .7, r: U.rnd() * 6 });
  scene.add(coins);
  // lights
  scene.add(new THREE.HemisphereLight(0x4fa8c8, 0x05070a, 1.1));
  for (let i = 0; i < N; i += 2) { const strip = new THREE.Mesh(new THREE.BoxGeometry(.25, .06, 2.6), new THREE.MeshBasicMaterial({ color: 0x9fe8ff, toneMapped: false })); strip.position.set(0, 9.6, -i * 3.4); scene.add(strip); }
  const aisle = new THREE.PointLight(0x8fdcff, 50, 30); scene.add(aisle);
  const red = new THREE.PointLight(0xff2e44, 40, 40); red.position.set(0, 6, -10); scene.add(red);
  const blue = new THREE.PointLight(0x2f7bff, 0, 60), pred = new THREE.PointLight(0xff2244, 0, 60); scene.add(blue, pred);
  const lockL = new THREE.PointLight(0x4fa0ff, 0, 50); lockL.position.set(0, 5, -N * 3.4 + 4); scene.add(lockL);
  U.particles(700, 30, 12, 0x9fd8e8, .06).position.z = -20;
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tRaid = bStart('raid'), tSeized = bStart('seized'), tMoney = bStart('money'), tSafe = bStart('safe');
  const col = new THREE.Color(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  return {
    update(t, si, lt, dur, beat, seg) {
      const camZ = U.lerp(10, -N * 3.4 + 16, U.easeIO(U.seg(t, 0, tSeized + 3)));
      const raidK = U.seg(t, tRaid, tRaid + 3.2);              // racks shut off far to near
      const safe = t >= tSafe;
      info.forEach((d, k) => {
        const off = raidK > 1 - (d.i / N) * .9 - d.off * .08;
        const blink = Math.sin(t * d.sp + d.ph) > -.2 ? 1 : .15;
        if (safe) col.setRGB(.15, .9 * blink, .55 * blink); else if (off) col.setRGB(.02, .03, .05);
        else col.setRGB(1 * blink, (beat === 'lair' ? .25 : .2) * blink, .22 * blink);
        leds.setColorAt(k, col);
      });
      leds.instanceColor.needsUpdate = true;
      // strobes
      const strobe = t >= tRaid && t < tSafe ? 1 : 0;
      const ph = Math.floor(t * 6) % 2;
      blue.intensity = strobe * (ph ? 160 : 10); pred.intensity = strobe * (ph ? 10 : 140);
      const sx = Math.sin(t * 2.2) * 5; blue.position.set(sx, 7, -8 - (t * 3 % 30)); pred.position.set(-sx, 7, -14 - (t * 3 % 30));
      red.intensity = t < tRaid ? 40 + 25 * Math.sin(t * 5) : 6;
      // lock rises
      const lk = U.spring(U.seg(t, tSeized, tSeized + 1.4));
      const gone = U.easeIO(U.seg(t, tMoney, tMoney + .8)); lock.position.y = U.lerp(-6, 9.5, lk) + gone * 14; aisle.position.set(0, 7, camZ - 8); lock.rotation.y = Math.sin(t * .7) * .25; lockL.intensity = 90 * lk * (safe ? .35 : 1);
      
      // coins drain upward during money beat
      const mk = t >= tMoney && t < tSafe ? 1 : 0;
      cinfo.forEach((c, i) => {
        const p = ((t - tMoney) * c.sp + c.ph) % 1, y = mk ? p * 16 : -5;
        e.set(t * 3 + i, t * 2, 0); q.setFromEuler(e); v.set(c.x + Math.sin(p * 6 + c.r) * .8, y - 2, camZ + c.z); sc.setScalar(mk ? 1 : 0);
        M.compose(v, q, sc); coins.setMatrixAt(i, M);
      });
      coins.instanceMatrix.needsUpdate = true;
      // camera: slow dolly down the aisle, then look at the lock / up at coins
      const z = U.lerp(10, -N * 3.4 + 16, U.easeIO(U.seg(t, 0, tSeized + 3)));
      const lookUp = beat === 'money' ? U.easeIO(U.seg(lt, 0, 1.5)) * 3 : 0;
      cam.position.set(Math.sin(t * .3) * 1.6, 3.6 + Math.sin(t * .5) * .3, z);
      cam.lookAt(Math.sin(t * .23) * 2.2, 3.4 + lookUp + (t >= tSeized ? 1.6 : 0), z - 18);
      U.bloom.threshold = .35; U.bloom.strength = .95;
    }
  };
}
