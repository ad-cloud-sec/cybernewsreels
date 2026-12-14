// Night airport apron: cargo plane, rows of containers that turn red ("held"), runway lights, red beacons.
// beats: night | halt | held | spread | ok
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.012);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: 0x070b10, roughness: .35, metalness: .6 }));
  ground.rotation.x = -Math.PI / 2; scene.add(ground);
  const grid = new THREE.GridHelper(400, 100, 0x0f3a40, 0x0a1a20); grid.position.y = .02; scene.add(grid);
  // runway lights
  const lightG = new THREE.SphereGeometry(.18, 8, 8);
  for (let i = -40; i <= 40; i++) for (const x of [-14, 14]) {
    const m = new THREE.Mesh(lightG, new THREE.MeshBasicMaterial({ color: i % 2 ? 0x38d6cc : 0xffd23f })); m.position.set(x + 30, .2, i * 3); scene.add(m);
  }
  // plane
  const pm = new THREE.MeshStandardMaterial({ color: 0xdfe8ee, metalness: .3, roughness: .4, emissive: 0x0c141a });
  const plane = new THREE.Group(); scene.add(plane);
  const fus = new THREE.Mesh(new THREE.CapsuleGeometry(2.2, 26, 8, 24), pm); fus.rotation.z = Math.PI / 2; plane.add(fus);
  const wing = new THREE.Mesh(new THREE.BoxGeometry(6, .4, 34), pm); wing.position.set(1, -.6, 0); plane.add(wing);
  const tail = new THREE.Mesh(new THREE.BoxGeometry(4, 6, .4), pm); tail.position.set(-13, 3.5, 0); plane.add(tail);
  const stab = new THREE.Mesh(new THREE.BoxGeometry(3, .3, 12), pm); stab.position.set(-13, 1, 0); plane.add(stab);
  for (const z of [-7, 7]) { const e = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 4, 20), new THREE.MeshStandardMaterial({ color: 0x5c6670, metalness: .7, roughness: .3 })); e.rotation.z = Math.PI / 2; e.position.set(2, -2, z); plane.add(e); }
  const win = new THREE.Mesh(new THREE.BoxGeometry(22, .35, 4.42), new THREE.MeshBasicMaterial({ color: 0x38d6cc })); win.position.y = .9; plane.add(win);
  plane.position.set(-6, 3.4, -10); plane.rotation.y = .5;
  // containers
  const conts = []; const cg = new THREE.BoxGeometry(3.2, 2.4, 2.6);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 9; c++) for (let h = 0; h < 2; h++) {
    if (h === 1 && U.rnd() < .45) continue;
    const mat = new THREE.MeshStandardMaterial({ color: [0x1d4f6e, 0x2b6e74, 0x3a4250, 0x6b4c2e][(r + c) % 4], metalness: .4, roughness: .5, emissive: 0xff2e44, emissiveIntensity: 0 });
    const m = new THREE.Mesh(cg, mat); m.position.set(6 + c * 3.6, 1.2 + h * 2.45, 8 + r * 3.3); scene.add(m);
    conts.push({ m, at: U.rnd() });
  }
  // beacons
  const beacons = [];
  for (const p of [[4, 8, 6], [40, 8, 18], [-20, 8, 6]]) { const l = new THREE.PointLight(0xff2e44, 0, 40); l.position.set(...p); scene.add(l);
    const s = new THREE.Mesh(new THREE.SphereGeometry(.5, 12, 12), new THREE.MeshBasicMaterial({ color: 0xff2e44 })); s.position.set(...p); scene.add(s); beacons.push([l, s]); }
  scene.add(new THREE.HemisphereLight(0x8fc8ff, 0x0a0f14, 1.3));
  const flood = new THREE.SpotLight(0xbfefff, 3.2, 200, .6, .5, 0); flood.position.set(20, 40, 30); flood.target.position.set(10, 0, 5); scene.add(flood, flood.target);
  U.particles(800, 140, 30, 0x5fe8de, .12);
  return {
    update(t, si, lt, dur, beat, seg) {
      const halt = ['halt', 'held', 'spread'].includes(beat) ? 1 : 0;
      const heldK = beat === 'held' || beat === 'spread' ? 1 : (beat === 'halt' ? U.seg(lt, .3, dur) : 0);
      conts.forEach(({ m, at }) => { const on = heldK > at; m.material.emissiveIntensity = on ? .28 + .12 * Math.sin(t * 5 + at * 20) : 0; });
      beacons.forEach(([l, s], i) => { const v = halt ? (Math.sin(t * 8 + i) > 0 ? 1 : .1) : .15; l.intensity = 120 * v; s.material.color.setRGB(v, .18 * v, .25 * v); });
      const k = U.easeIO(U.seg(t, 0, 6));
      const a = t * .06 + si * .5;
      const target = beat === 'held' || beat === 'spread' ? new THREE.Vector3(20, 2, 12) : new THREE.Vector3(-2, 3, -6);
      const r = U.lerp(80, 56, k);
      cam.position.set(target.x + Math.cos(a + 1.2) * r, U.lerp(30, 18, k), target.z + Math.sin(a + 1.2) * r);
      cam.lookAt(target);
      U.bloom.threshold = .45; U.bloom.strength = .8 + (halt ? .2 : 0);
    }
  };
}
