// Fact Check: a gang's leak-site claim with no proof (Amazon "102M records" claim, Dec 18).
// A huge red leak board hangs over a calm teal warehouse of server racks. A giant yellow "?" beacon spins.
// "No sample": an open crate under a spotlight, empty. Company says secure: racks stay teal, a scan ring passes,
// the board flickers and greys out.
// beats: claim | posted | nosample | company | action
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.016);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(260, 260), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .25, metalness: .85 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(260, 104, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // server racks (instanced), rows
  const rackTex = U.canvasTex(64, 192, (x, w, h) => { x.fillStyle = '#16232d'; x.fillRect(0, 0, w, h); for (let r = 0; r < 12; r++) { x.fillStyle = '#0b1219'; x.fillRect(5, 6 + r * 15, w - 10, 10); x.fillStyle = r % 3 ? '#38d6cc' : '#3ee08f'; x.fillRect(w - 14, 9 + r * 15, 5, 4); } });
  const rackM = new THREE.MeshStandardMaterial({ map: rackTex, emissive: 0xffffff, emissiveMap: rackTex, emissiveIntensity: 1.0, metalness: .5, roughness: .4 });
  const NR = 60, racks = new THREE.InstancedMesh(new THREE.BoxGeometry(2, 6, 2), rackM, NR); scene.add(racks);
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1);
  for (let i = 0; i < NR; i++) { const row = Math.floor(i / 10), c = i % 10; v.set((c - 4.5) * 3.2, 3, -6 - row * 5); M.compose(v, q, s1); racks.setMatrixAt(i, M); }
  // leak board
  const boardTex = U.canvasTex(1024, 640, (x, w, h) => { x.fillStyle = '#0c0608'; x.fillRect(0, 0, w, h); x.fillStyle = '#ff3b4a'; x.fillRect(0, 0, w, 90);
    x.fillStyle = '#0c0608'; x.font = '700 54px SG'; x.textAlign = 'left'; x.fillText('LEAK SITE  ·  NEW LISTING', 36, 64);
    x.fillStyle = '#ff9aa2'; x.font = '700 44px SG'; x.fillText('CLAIMED RECORDS', 60, 190);
    x.fillStyle = '#ffffff'; x.font = '700 128px SG'; x.fillText('102,377,393', 60, 330);
    x.fillStyle = '#ffd23f'; x.font = '700 50px SG'; x.fillText('SAMPLE:  NONE', 60, 440);
    x.fillStyle = '#ff9aa2'; x.font = '700 44px SG'; x.fillText('PUBLISH DATE (CLAIMED): DEC 22', 60, 540);
    x.strokeStyle = '#ff3b4a'; x.lineWidth = 10; x.strokeRect(8, 8, w - 16, h - 16); });
  const boardM = new THREE.MeshBasicMaterial({ map: boardTex, toneMapped: false, transparent: true });
  const board = new THREE.Mesh(new THREE.PlaneGeometry(22, 13.75), boardM); board.position.set(0, 18, -4); scene.add(board);
  const frame = new THREE.Mesh(new THREE.BoxGeometry(23, 14.7, .5), new THREE.MeshStandardMaterial({ color: 0x1a0c10, metalness: .7, roughness: .3 })); frame.position.set(0, 18, -4.35); scene.add(frame);
  // question mark beacon
  const qM = new THREE.MeshStandardMaterial({ color: 0x2a2208, emissive: 0xffd23f, emissiveIntensity: 1.3, metalness: .4, roughness: .3 });
  const qG = new THREE.Group(); scene.add(qG);
  const arc = new THREE.Mesh(new THREE.TorusGeometry(2, .55, 14, 40, Math.PI * 1.35), qM); arc.rotation.z = -Math.PI * .35; arc.position.y = 3; qG.add(arc);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, 1.8, 16), qM); stem.position.set(0, .2, 0); qG.add(stem);
  const dot = new THREE.Mesh(new THREE.SphereGeometry(.65, 18, 14), qM); dot.position.y = -1.8; qG.add(dot);
  qG.position.set(15, 14, 2);
  // empty crate under a spotlight
  const crate = new THREE.Group(); scene.add(crate);
  const wood = new THREE.MeshStandardMaterial({ color: 0x2a2016, emissive: 0x1a1006, emissiveIntensity: .15, roughness: .7 });
  const wall = (w, h, d, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wood); m.position.set(x, y, z); crate.add(m); };
  wall(6, .3, 6, 0, .15, 0); wall(.3, 3, 6, -2.85, 1.5, 0); wall(.3, 3, 6, 2.85, 1.5, 0); wall(6, 3, .3, 0, 1.5, -2.85); wall(6, 3, .3, 0, 1.5, 2.85);
  const lid = new THREE.Mesh(new THREE.BoxGeometry(6, .3, 6), wood); lid.position.set(-2.6, 3.4, 0); lid.rotation.z = .9; crate.add(lid);
  crate.position.set(0, 0, 10);
  const spot = new THREE.SpotLight(0xfff2d0, 0, 40, .32, .5, 1); spot.position.set(0, 16, 12); spot.target = crate; scene.add(spot);
  // scan ring (company check)
  const scanM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .7, toneMapped: false, side: THREE.DoubleSide });
  const scanR = new THREE.Mesh(new THREE.RingGeometry(1, 1.4, 64), scanM); scanR.rotation.x = -Math.PI / 2; scanR.position.set(0, .3, -14); scene.add(scanR);
  // lights
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const teal = new THREE.PointLight(0x38d6cc, 50, 70); teal.position.set(0, 12, -10); scene.add(teal);
  const red = new THREE.PointLight(0xff2e44, 40, 50); red.position.set(0, 18, 4); scene.add(red);
  U.particles(600, 120, 30, 0x9fd8e8, .06);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tNo = bStart('nosample'), tCo = bStart('company'), tAct = bStart('action');
  return {
    update(t, si, lt, dur, beat) {
      const ph = Math.floor(t * 7) % 3;
      // board flicker and grey-out after the company statement
      const grey = U.ease(U.seg(t, tCo + .5, tCo + 2));
      boardM.opacity = (t < tCo ? (ph === 0 ? .85 : 1) : 1) * (1 - .55 * grey);
      boardM.color.setRGB(1 - .45 * grey, 1 - .55 * grey, 1 - .5 * grey);
      red.intensity = 40 * (1 - grey) * (ph ? 1 : .6);
      board.position.y = 18 + Math.sin(t * .8) * .25;
      qG.rotation.y = t * 1.1; qG.position.y = 14 + Math.sin(t * 1.5) * .5;
      spot.intensity = 260 * U.ease(U.seg(t, tNo, tNo + .4)) * (t < tAct ? 1 : .6);
      const sr = U.seg(t, tCo, tCo + 2.6); scanR.scale.setScalar(1 + sr * 22); scanM.opacity = .7 * (1 - sr) * (sr > 0 ? 1 : 0);
      rackM.emissiveIntensity = 1.0 + .25 * Math.sin(t * 2);
      teal.intensity = 50 + 40 * U.ease(U.seg(t, tCo, tCo + 1));
      // camera
      if (beat === 'claim') { cam.position.set(Math.sin(t * .4) * 3, 15, 66 - t * 1.2); cam.lookAt(0, 23, -4); }
      else if (beat === 'posted') { cam.position.set(-5 + lt * .6, 14, 50); cam.lookAt(0, 21, -4); }
      else if (beat === 'nosample') { cam.position.set(4, 10, 26 - lt * .6); cam.lookAt(0, 0, 10); }
      else if (beat === 'company') { cam.position.set(14 - lt * .9, 7, 14); cam.lookAt(0, 5, -12); }
      else { const a = t * .2; cam.position.set(Math.sin(a) * 30, 15, 14 + Math.cos(a) * 20); cam.lookAt(0, 10, -2); }
      U.bloom.threshold = .6; U.bloom.strength = .55;
    }
  };
}
