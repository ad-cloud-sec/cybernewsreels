// Password reuse: a row of four account doors (mail, bank, cart, chat icons on glowing frames) and one giant teal key
// that fits all of them. A small site tower leaks the key (turns red, copies spray out); bot drones carry red copies
// to every door and the doors swing open red one by one (credential stuffing). Then each door gets its own key in a
// different colour, the doors close and lock, a vault (password manager) holds the keys, and the frames go green.
// beats: hook | leak | stuff | unique | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.022);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ color: 0x05080c, roughness: .3, metalness: .8 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(300, 100, 0x123c44, 0x0a1a20); grid.position.y = .01; scene.add(grid);
  // key geometry (shared)
  const keyShape = () => { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0x38d6cc, emissive: 0x38d6cc, emissiveIntensity: .6, metalness: .8, roughness: .25 });
    const bow = new THREE.Mesh(new THREE.TorusGeometry(1.2, .38, 12, 32), m); g.add(bow);
    const shaft = new THREE.Mesh(new THREE.BoxGeometry(4.2, .55, .5), m); shaft.position.x = 3.2; g.add(shaft);
    [4.4, 5.2].forEach(x => { const t = new THREE.Mesh(new THREE.BoxGeometry(.4, .9, .5), m); t.position.set(x, -.6, 0); g.add(t); });
    g.userData.m = m; return g; };
  const ICON = ['MAIL', 'BANK', 'SHOP', 'CHAT'];
  const iconTex = ic => U.canvasTex(256, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#eef3f5'; x.font = '900 70px Inter'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ic, 128, 140); });
  const doors = [], DX = [-4.4, 4.4, -4.4, 4.4], DY = [13.4, 13.4, 0, 0];
  DX.forEach((dx, i) => {
    const g = new THREE.Group(); g.position.set(dx, DY[i], 0); g.scale.setScalar(.95); scene.add(g);
    const fm = new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false });
    [[-3.6, 6, .5, 12.4], [3.6, 6, .5, 12.4], [0, 12.2, 7.7, .5]].forEach(([x, y, w, h]) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, .6), fm); b.position.set(x, y, 0); g.add(b); });
    const pivot = new THREE.Group(); pivot.position.set(-3.3, 0, 0); g.add(pivot);
    const leaf = new THREE.Mesh(new THREE.BoxGeometry(6.6, 11.8, .4), new THREE.MeshStandardMaterial({ color: 0x15212b, metalness: .6, roughness: .35, emissive: 0x06181c }));
    leaf.position.set(3.3, 5.9, 0); pivot.add(leaf);
    const ic = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 3.4), new THREE.MeshBasicMaterial({ map: iconTex(ICON[i]), transparent: true, toneMapped: false })); ic.position.set(3.3, 8, .22); pivot.add(ic);
    const lock = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, .3, 20), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); lock.rotation.x = Math.PI / 2; lock.position.set(5.8, 5, .3); pivot.add(lock);
    const glow = new THREE.PointLight(0xff3b4a, 0, 14); glow.position.set(0, 6, -3); g.add(glow);
    doors.push({ g, fm, pivot, lock, glow });
  });
  // master key
  const master = keyShape(); master.scale.setScalar(1.3); scene.add(master);
  // leaky site tower (left back)
  const tower = new THREE.Mesh(new THREE.BoxGeometry(6, 14, 6), new THREE.MeshStandardMaterial({ color: 0x111c25, emissive: 0x38d6cc, emissiveIntensity: .3, metalness: .5 })); tower.position.set(-16, 7, -14); scene.add(tower);
  // bot drones carrying red keys
  const bots = [];
  for (let i = 0; i < 4; i++) { const g = new THREE.Group(); scene.add(g);
    const b = new THREE.Mesh(new THREE.SphereGeometry(.9, 16, 12), new THREE.MeshStandardMaterial({ color: 0x1a2630, emissive: 0xff3b4a, emissiveIntensity: .8 })); g.add(b);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(.3, 8, 6), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false })); eye.position.z = .8; g.add(eye);
    const k = keyShape(); k.scale.setScalar(.45); k.position.set(.6, -1.4, 0); k.userData.m.color.set(0xff3b4a); k.userData.m.emissive.set(0xff3b4a); g.add(k);
    bots.push(g); }
  // unique keys
  const KC = [0x38d6cc, 0xffd23f, 0x3ee08f, 0xb48cff], uks = KC.map(c => { const k = keyShape(); k.userData.m.color.set(c); k.userData.m.emissive.set(c); k.scale.setScalar(.7); scene.add(k); return k; });
  // vault (password manager)
  const vault = new THREE.Group(); vault.position.set(0, 30, -2); scene.add(vault);
  vault.add(new THREE.Mesh(new U.RoundedBoxGeometry(8, 5, 3, 4, .5), new THREE.MeshStandardMaterial({ color: 0x15212b, metalness: .8, roughness: .25, emissive: 0x0a3a2a, emissiveIntensity: .7 })));
  const vd = new THREE.Mesh(new THREE.TorusGeometry(1.6, .3, 10, 32), new THREE.MeshBasicMaterial({ color: 0x3ee08f, toneMapped: false })); vd.position.z = 1.6; vault.add(vd);
  scene.add(new THREE.HemisphereLight(0x8fd8ff, 0x05070a, .8));
  const key = new THREE.PointLight(0x38d6cc, 80, 80); key.position.set(0, 16, 20); scene.add(key);
  U.particles(600, 120, 40, 0x9fd8e8, .07);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tHook = bStart('hook'), tL = bStart('leak'), tS = bStart('stuff'), tU = bStart('unique'), tSafe = bStart('safe');
  const hookDur = TL.segments[0].dur;
  return {
    update(t, si, lt, dur, beat) {
      const ph = Math.floor(t * 4) % 2;
      const leaked = U.seg(t, tL + .4, tL + 1.2), fixed = U.seg(t, tU + .4, tU + 2.4), safe = t >= tSafe;
      // master key: hovers in front, in hook flies along the doors; in leak it moves to the tower and turns red
      let mp;
      if (t < tL) { const u = U.easeIO(U.seg(t, tHook + .2, tHook + hookDur)); mp = new THREE.Vector3(-9 + 18 * u, 12.8 + Math.sin(t * 2) * .4, 6); }
      else { mp = new THREE.Vector3(-14, 17 + Math.sin(t * 2) * .4, -9); }
      master.position.copy(mp); master.rotation.set(0, t * .8, Math.sin(t * 1.5) * .2);
      master.userData.m.color.set(leaked > .5 ? 0xff3b4a : 0x38d6cc); master.userData.m.emissive.set(leaked > .5 ? 0xff3b4a : 0x38d6cc);
      master.visible = t < tU + .4; master.scale.setScalar(1.3 * (1 - U.seg(t, tU, tU + .4)) + 1e-4);
      tower.material.emissive.set(leaked > .5 ? (ph ? 0xff3b4a : 0x7a1a22) : 0x38d6cc); tower.material.emissiveIntensity = leaked > .5 ? .9 : .3;
      // bots: fly from tower to each door during stuff, staggered; door opens on arrival
      bots.forEach((b, i) => { const a0 = tS + .3 + i * .7, k = U.easeIO(U.seg(t, a0, a0 + 1.1));
        const from = new THREE.Vector3(-14, 15, -10), to = new THREE.Vector3(DX[i] + 2.5, DY[i] + 5.5, 2.5);
        b.position.lerpVectors(from, to, k); b.position.y += Math.sin(k * Math.PI) * 4 + Math.sin(t * 6 + i) * .15;
        b.visible = t >= tS && t < tU + .3; b.lookAt(cam.position); });
      doors.forEach((d, i) => { const a0 = tS + .3 + i * .7 + 1.1;
        const open = U.spring(U.seg(t, a0, a0 + .7)) * (1 - U.ease(U.seg(t, tU + .3 + i * .3, tU + 1.1 + i * .3)));
        d.pivot.rotation.y = -1.25 * open;
        const isOpen = open > .3;
        d.fm.color.set(safe ? 0x3ee08f : isOpen ? 0xff3b4a : fixed > .3 ? KC[i] : 0x38d6cc);
        d.lock.material.color.set(safe || fixed > .6 ? 0x3ee08f : isOpen ? 0xff3b4a : 0x38d6cc);
        d.glow.intensity = isOpen ? (ph ? 60 : 25) : 0; });
      // unique keys fly to each door then up to the vault in safe
      uks.forEach((k, i) => { const a0 = tU + .4 + i * .3, kk = U.ease(U.seg(t, a0, a0 + .9));
        const start = new THREE.Vector3(DX[i], 34, 6), door = new THREE.Vector3(DX[i] + 1.4, DY[i] + 5, 2.2), vlt = new THREE.Vector3(-2.4 + i * 1.6, 30, .2);
        const up = U.ease(U.seg(t, tSafe + .3 + i * .2, tSafe + 1.3 + i * .2));
        k.position.lerpVectors(start, door, kk); k.position.lerp(vlt, up); k.rotation.set(0, 0, -Math.PI / 2 * (1 - up) + t * up);
        k.scale.setScalar((t >= a0 ? .7 : 1e-4) * (1 - up * .55)); });
      const vk = U.spring(U.seg(t, tU + 1.6, tU + 2.4)); vault.scale.setScalar(vk + 1e-4); vd.rotation.z = t * 1.5;
      key.color.set(safe ? 0x3ee08f : 0x38d6cc);
      if (beat === 'hook') { cam.position.set(Math.sin(t * .4) * 3, 12, 50 - lt * 1.5); cam.lookAt(0, 11, 0); }
      else if (beat === 'leak') { cam.position.set(-6 - lt * .4, 14, 32); cam.lookAt(-13, 14, -10); }
      else if (beat === 'stuff') { cam.position.set(-6 + lt * 1.2, 12, 48); cam.lookAt(-2 + lt * .5, 11, 0); }
      else if (beat === 'unique') { cam.position.set(Math.sin(t * .3) * 4, 16, 54); cam.lookAt(0, 15, 0); }
      else { cam.position.set(Math.sin(t * .25) * 5, 17, 58 - (lt || 0) * .6); cam.lookAt(0, 16, 0); }
      U.bloom.threshold = .6; U.bloom.strength = .55;
    }
  };
}
