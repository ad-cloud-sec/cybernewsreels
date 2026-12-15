// Generic laptop and phone (no logos) on a glowing podium, swarmed by red bugs. A scan ring sweeps down and
// wipes the bugs out; screens go from warnings to "update installed".
// beats: bugs | scan | macro | clean | update
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.03);
  const pod = new THREE.Mesh(new THREE.CylinderGeometry(9, 9.6, 1, 64), new THREE.MeshStandardMaterial({ color: 0x0b141b, metalness: .8, roughness: .25 })); pod.position.y = -.5; scene.add(pod);
  const podRing = new THREE.Mesh(new THREE.TorusGeometry(9.2, .08, 8, 160), new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false })); podRing.rotation.x = Math.PI / 2; scene.add(podRing);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ color: 0x04070b, roughness: .3, metalness: .7 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -1; scene.add(floor);
  const alu = new THREE.MeshPhysicalMaterial({ color: 0x9aa6ae, metalness: .9, roughness: .28, clearcoat: .6 });
  const scr = (beat) => U.canvasTex(800, 520, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#0b1a26'); g.addColorStop(1, '#03070c'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.textAlign = 'center';
    if (beat === 'update') { x.fillStyle = '#3ee08f'; x.beginPath(); x.arc(w / 2, 200, 90, 0, 7); x.fill(); x.strokeStyle = '#04070c'; x.lineWidth = 22; x.beginPath(); x.moveTo(w / 2 - 42, 200); x.lineTo(w / 2 - 8, 236); x.lineTo(w / 2 + 48, 168); x.stroke();
      x.fillStyle = '#eef3f5'; x.font = '800 54px Inter'; x.fillText('Update installed', w / 2, 370); x.fillStyle = '#8aa0ab'; x.font = '600 34px Inter'; x.fillText('Your device is up to date', w / 2, 430); return; }
    if (beat === 'scan' || beat === 'clean') { x.fillStyle = '#eef3f5'; x.font = '800 50px Inter'; x.fillText(beat === 'scan' ? 'Installing security fixes' : 'Almost done', w / 2, 200);
      x.fillStyle = '#1d2b38'; x.beginPath(); x.roundRect(120, 260, w - 240, 36, 18); x.fill(); x.fillStyle = '#38d6cc'; x.beginPath(); x.roundRect(120, 260, (w - 240) * (beat === 'scan' ? .45 : .88), 36, 18); x.fill();
      x.fillStyle = '#8aa0ab'; x.font = '600 32px Inter'; x.fillText(beat === 'scan' ? '347 fixes' : 'Restarting soon', w / 2, 360); return; }
    x.fillStyle = '#ff3b4a'; x.beginPath(); x.moveTo(w / 2, 90); x.lineTo(w / 2 + 120, 300); x.lineTo(w / 2 - 120, 300); x.fill();
    x.fillStyle = '#fff'; x.font = '900 150px Inter'; x.fillText('!', w / 2, 285); x.fillStyle = '#eef3f5'; x.font = '800 50px Inter'; x.fillText('Software Update available', w / 2, 400);
  });
  const texs = {}; const tex = b => (texs[b] = texs[b] || scr(b));
  // laptop
  const lap = new THREE.Group(); scene.add(lap);
  const base = new THREE.Mesh(new U.RoundedBoxGeometry(9, .35, 6, 4, .15), alu); lap.add(base);
  const kb = new THREE.Mesh(new THREE.PlaneGeometry(7.6, 3), new THREE.MeshStandardMaterial({ color: 0x14191d, roughness: .8 })); kb.rotation.x = -Math.PI / 2; kb.position.set(0, .18, -.6); lap.add(kb);
  const lid = new THREE.Group(); lid.position.set(0, .15, -2.95); lap.add(lid);
  const lidB = new THREE.Mesh(new U.RoundedBoxGeometry(9, 6, .25, 4, .15), alu); lidB.position.y = 3; lid.add(lidB);
  const lapScr = new THREE.Mesh(new THREE.PlaneGeometry(8.4, 5.4), new THREE.MeshBasicMaterial({ map: tex('bugs'), toneMapped: false, color: 0xbfbfbf })); lapScr.position.set(0, 3, .14); lid.add(lapScr);
  lid.rotation.x = -.22; lap.position.set(-3, 0, 0); lap.rotation.y = .35;
  // phone
  const ph = new THREE.Group(); scene.add(ph);
  const phB = new THREE.Mesh(new U.RoundedBoxGeometry(3, 6.2, .35, 5, .45), new THREE.MeshPhysicalMaterial({ color: 0x1b2228, metalness: .8, roughness: .25, clearcoat: 1 })); ph.add(phB);
  const phScr = new THREE.Mesh(new THREE.PlaneGeometry(2.7, 5.8), new THREE.MeshBasicMaterial({ map: tex('bugs'), toneMapped: false, color: 0xbfbfbf })); phScr.position.z = .18; ph.add(phScr);
  phScr.material.map = scr('bugs'); ph.position.set(5.5, 3.4, 1.5); ph.rotation.y = -.4;
  // bugs
  const NB = 220, bugs = new THREE.InstancedMesh(new THREE.OctahedronGeometry(.22, 0), new THREE.MeshBasicMaterial({ color: 0xff3b4a, toneMapped: false }), NB); scene.add(bugs);
  const bi = []; for (let i = 0; i < NB; i++) bi.push({ r: 3 + U.rnd() * 7, a: U.rnd() * 6.28, y: U.rnd() * 9, sp: (U.rnd() < .5 ? -1 : 1) * (.4 + U.rnd() * .9), w: U.rnd() * 6, keep: i < 4 });
  // scan ring
  const ringM = new THREE.MeshBasicMaterial({ color: 0x38d6cc, toneMapped: false, transparent: true });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(10, .12, 8, 180), ringM); ring.rotation.x = Math.PI / 2; scene.add(ring);
  const disc = new THREE.Mesh(new THREE.RingGeometry(0, 10, 64), new THREE.MeshBasicMaterial({ color: 0x38d6cc, transparent: true, opacity: .07, side: THREE.DoubleSide, depthWrite: false })); disc.rotation.x = -Math.PI / 2; scene.add(disc);
  // confetti sparks for the update
  const NK = 160, conf = new THREE.InstancedMesh(new THREE.PlaneGeometry(.18, .32), new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide, toneMapped: false }), NK); scene.add(conf);
  const ki = []; const pal = [0x38d6cc, 0x3ee08f, 0xffd23f, 0xeef3f5]; for (let i = 0; i < NK; i++) { ki.push({ v: new THREE.Vector3((U.rnd() - .5) * 10, 6 + U.rnd() * 8, (U.rnd() - .5) * 10), ph: U.rnd() }); conf.setColorAt(i, new THREE.Color(pal[i % 4])); }
  scene.add(new THREE.HemisphereLight(0x9fd8ff, 0x05070a, .9));
  const key = new THREE.SpotLight(0xdff6ff, 400, 80, .55, .5, 1.2); key.position.set(-8, 20, 14); scene.add(key, key.target);
  const redL = new THREE.PointLight(0xff2e44, 60, 40); redL.position.set(4, 6, 6); scene.add(redL);
  U.particles(600, 60, 30, 0x5fe8de, .07).position.y = -8;
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tScan = bStart('scan'), tClean = bStart('clean'), tUpd = bStart('update');
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), s0 = new THREE.Vector3();
  let cur = '';
  return {
    update(t, si, lt, dur, beat, seg) {
      const sb = beat === 'outro' ? 'update' : beat === 'macro' ? 'scan' : beat;
      if (sb !== cur) { lapScr.material.map = tex(sb); phScr.material.map = tex(sb); lapScr.material.needsUpdate = phScr.material.needsUpdate = true; cur = sb; }
      // scan ring sweeps top to bottom twice during scan, once more in clean
      const sweep = t < tScan ? -1 : ((t - tScan) / 2.2) % 1; const ry = 11 - sweep * 12;
      ring.position.y = disc.position.y = t >= tScan && t < tUpd ? ry : -50;
      const passes = t < tScan ? 0 : Math.floor((t - tScan) / 2.2);
      const left = t >= tUpd ? 0 : t >= tClean ? 4 : t >= tScan ? Math.max(4, NB - Math.round((passes + sweep) / 2.5 * NB)) : NB;
      bi.forEach((b, i) => { const a = b.a + t * b.sp, y = b.y + Math.sin(t * 2 + b.w) * .6;
        const alive = i < left && !(t >= tScan && t < tUpd && y > ry && passes === 0 && !b.keep && i >= left * .5);
        v.set(Math.cos(a) * b.r, y, Math.sin(a) * b.r); e.set(t * 3 + i, t * 4, 0); q.setFromEuler(e); M.compose(v, q, alive ? s1 : s0); bugs.setMatrixAt(i, M); });
      bugs.instanceMatrix.needsUpdate = true;
      const done = t >= tUpd; const ck = U.seg(t, tUpd, tUpd + 2.5);
      ki.forEach((k, i) => { const p = (ck + k.ph * .3); v.set(k.v.x * p, 3 + k.v.y * p - 9 * p * p, k.v.z * p); e.set(t * 5 + i, t * 3, i); q.setFromEuler(e); M.compose(v, q, done && ck < 1 ? s1 : s0); conf.setMatrixAt(i, M); });
      conf.instanceMatrix.needsUpdate = true;
      ringM.color.set(done ? 0x3ee08f : 0x38d6cc); podRing.material.color.set(done ? 0x3ee08f : left > 4 ? 0xff3b4a : 0x38d6cc);
      redL.intensity = done ? 0 : Math.min(1, left / NB * 3) * (50 + 20 * Math.sin(t * 6));
      // camera
      const a = t * .1 - .2;
      let r = U.lerp(30, 22, U.easeIO(U.seg(t, 0, 4))), y = 9, tgt = new THREE.Vector3(0, 3, 0);
      if (beat === 'macro') { r = 14; y = 6; tgt.set(-3, 3, -1); }
      if (beat === 'clean') { r = 19; }
      cam.position.set(Math.sin(a) * r, y + Math.sin(t * .4), Math.cos(a) * r); cam.lookAt(tgt);
      U.bloom.threshold = .45; U.bloom.strength = .85;
    }
  };
}
