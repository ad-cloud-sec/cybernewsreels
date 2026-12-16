// Fact check #2: "WhatsApp SIM binding rule scrapped". A phone seen at three-quarter angle with an open
// SIM tray; a gold SIM chip; a glowing tether from the SIM to a floating chat bubble (the account).
// beats: claim | stands | existing | logout | web | action
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.02);
  const bStart = b => { const s = TL.segments.find(x => x.beat === b); return s ? s.start : 1e9; };
  const tEx = bStart('existing'), tLog = bStart('logout'), tWeb = bStart('web'), tAct = bStart('action');
  const TEAL = 0x38d6cc, RED = 0xff3b4a, YEL = 0xffd23f, GRN = 0x3ee08f;

  // phone
  const phone = new THREE.Group(); scene.add(phone);
  const body = new THREE.Mesh(new U.RoundedBoxGeometry(5.2, 10.4, .6, 6, .7),
    new THREE.MeshPhysicalMaterial({ color: 0x17212b, metalness: .75, roughness: .25, clearcoat: 1, clearcoatRoughness: .1, emissive: 0x0a2a30 }));
  phone.add(body); phone.scale.setScalar(.62);
  const rim = new THREE.Mesh(new U.RoundedBoxGeometry(5.5, 10.7, .3, 6, .8), new THREE.MeshBasicMaterial({ color: TEAL, transparent: true, opacity: .35, toneMapped: false })); rim.position.z = -.25; phone.add(rim);
  const scrTex = {};
  const shot = k => U.canvasTex(520, 1040, (x, w, h) => {
    const bg = x.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#0d1a26'); bg.addColorStop(1, '#050a10'); x.fillStyle = bg; x.fillRect(0, 0, w, h);
    x.textAlign = 'center'; x.fillStyle = '#eef3f5'; x.font = '700 30px Inter'; x.fillText('9:41', w / 2, 56);
    const c = { claim: '#ffd23f', stands: '#38d6cc', existing: '#ffd23f', logout: '#ff3b4a', web: '#3ee08f', action: '#3ee08f' }[k];
    // big chat bubble icon
    x.fillStyle = c; x.beginPath(); x.roundRect(w / 2 - 150, 230, 300, 230, 60); x.fill();
    x.beginPath(); x.moveTo(w / 2 - 90, 440); x.lineTo(w / 2 - 130, 520); x.lineTo(w / 2 - 20, 455); x.fill();
    x.fillStyle = '#04070c'; for (let i = -1; i <= 1; i++) { x.beginPath(); x.arc(w / 2 + i * 70, 345, 22, 0, 7); x.fill(); }
    x.fillStyle = '#eef3f5'; x.font = '800 64px Inter';
    const L = { claim: 'SIM rule?', stands: 'SIM check', existing: 'Insert SIM', logout: 'Logged out', web: 'Web linked', action: 'SIM OK' }[k];
    x.fillText(L, w / 2, 680);
    if (k === 'existing') { x.fillStyle = 'rgba(255,210,63,.18)'; x.beginPath(); x.roundRect(60, 800, w - 120, 110, 30); x.fill(); x.fillStyle = '#ffd23f'; x.font = '700 34px Inter'; x.fillText('Step 1 of 3', w / 2, 868); }
    if (k === 'stands' || k === 'action') { x.strokeStyle = c; x.lineWidth = 16; x.beginPath(); x.moveTo(w / 2 - 50, 860); x.lineTo(w / 2 - 10, 900); x.lineTo(w / 2 + 60, 820); x.stroke(); }
  });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(4.7, 9.9), new THREE.MeshBasicMaterial({ map: shot('claim'), toneMapped: false, color: 0xffffff }));
  scr.position.z = .31; phone.add(scr);
  // SIM tray slot on the right edge
  const slot = new THREE.Mesh(new THREE.BoxGeometry(.12, 1.9, .3), new THREE.MeshStandardMaterial({ color: 0x05080c, emissive: TEAL, emissiveIntensity: .6 }));
  slot.position.set(2.62, 1.2, 0); phone.add(slot);
  // SIM card (gold chip on a plastic card)
  const sim = new THREE.Group(); scene.add(sim);
  const simM = new THREE.MeshStandardMaterial({ color: 0x0e1a22, metalness: .2, roughness: .5, emissive: TEAL, emissiveIntensity: .25 });
  const card = new THREE.Mesh(new U.RoundedBoxGeometry(2.0, 1.4, .12, 3, .12), simM); sim.add(card);
  const chip = new THREE.Mesh(new THREE.BoxGeometry(.9, .7, .14), new THREE.MeshStandardMaterial({ color: 0xd9a93a, metalness: 1, roughness: .25, emissive: 0x6b4a00, emissiveIntensity: .6 }));
  chip.position.set(-.3, 0, .02); sim.add(chip);
  for (let i = 0; i < 3; i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(.92, .03, .16), new THREE.MeshBasicMaterial({ color: 0x7a5810 })); l.position.set(-.3, -.22 + i * .22, .03); sim.add(l); }
  // the account bubble floating above
  const bub = new THREE.Group(); scene.add(bub);
  const bubM = new THREE.MeshStandardMaterial({ color: 0x0b2a30, emissive: TEAL, emissiveIntensity: 1.1, roughness: .3, metalness: .3 });
  const bb = new THREE.Mesh(new U.RoundedBoxGeometry(3.2, 2.3, .8, 5, .6), bubM); bub.add(bb);
  const tail = new THREE.Mesh(new THREE.ConeGeometry(.45, 1, 4), bubM); tail.position.set(-.9, -1.4, 0); tail.rotation.z = .5; bub.add(tail);
  const dotM = new THREE.MeshBasicMaterial({ color: 0x04070c }); for (let i = -1; i <= 1; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(.22, 16, 12), dotM); d.position.set(i * .8, 0, .42); bub.add(d); }
  
  // tether: chain of glowing links from SIM to bubble
  const NL = 14, links = [];
  const linkG = new THREE.TorusGeometry(.26, .07, 8, 20);
  for (let i = 0; i < NL; i++) { const m = new THREE.Mesh(linkG, new THREE.MeshBasicMaterial({ color: TEAL, toneMapped: false })); scene.add(m); links.push(m); }
  // laptop for the web beat
  const lap = new THREE.Group(); scene.add(lap);
  const lapM = new THREE.MeshStandardMaterial({ color: 0x1a2630, metalness: .8, roughness: .3 });
  const baseL = new THREE.Mesh(new U.RoundedBoxGeometry(7, .3, 4.6, 3, .12), lapM); lap.add(baseL);
  const lidTex = U.canvasTex(700, 440, (x, w, h) => { x.fillStyle = '#0b1219'; x.fillRect(0, 0, w, h); x.fillStyle = '#3ee08f'; x.beginPath(); x.roundRect(w / 2 - 90, 90, 180, 130, 34); x.fill();
    x.fillStyle = '#04070c'; for (let i = -1; i <= 1; i++) { x.beginPath(); x.arc(w / 2 + i * 42, 155, 13, 0, 7); x.fill(); } x.fillStyle = '#eef3f5'; x.font = '800 44px Inter'; x.textAlign = 'center'; x.fillText('Web: linked to phone', w / 2, 300); x.fillStyle = '#9fb3bd'; x.font = '600 32px Inter'; x.fillText('no SIM needed here', w / 2, 360); });
  const lid = new THREE.Mesh(new THREE.PlaneGeometry(6.6, 4.1), new THREE.MeshBasicMaterial({ map: lidTex, toneMapped: false, color: 0xcccccc }));
  const lidG = new THREE.Group(); lidG.position.set(0, .15, -2.2); lid.position.set(0, 2.1, .02); lidG.add(lid);
  const lidBack = new THREE.Mesh(new U.RoundedBoxGeometry(7, 4.4, .2, 3, .1), lapM); lidBack.position.set(0, 2.1, -.12); lidG.add(lidBack);
  lap.add(lidG); lap.scale.setScalar(.7); lap.rotation.y = -.45;
  const webLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3()]), new THREE.LineDashedMaterial({ color: GRN, dashSize: .5, gapSize: .3, transparent: true, opacity: 0 }));
  scene.add(webLine);
  // floor and atmosphere
  const grid = new THREE.GridHelper(160, 64, 0x1a6a70, 0x0d2a30); grid.position.y = -7; grid.material.transparent = true; grid.material.opacity = .3; scene.add(grid);
  U.particles(700, 90, 40, 0x5fe8de, .08).position.set(0, -10, -20);
  scene.add(new THREE.HemisphereLight(0x4fd0ff, 0x05070a, .75));
  const key = new THREE.PointLight(0x9fe8ff, 70, 50); key.position.set(-6, 8, 12); scene.add(key);
  const mood = new THREE.PointLight(TEAL, 60, 40); mood.position.set(4, 3, 6); scene.add(mood);

  const col = new THREE.Color(), v = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3();
  let cur = '';
  return {
    update(t, si, lt, dur, beat) {
      const b = ['claim', 'stands', 'existing', 'logout', 'web', 'action'].includes(beat) ? beat : (t < 1 ? 'claim' : 'action');
      if (b !== cur) { scr.material.map = scrTex[b] = scrTex[b] || shot(b); scr.material.needsUpdate = true; cur = b; }
      const lw0 = U.easeIO(U.seg(t, tWeb, tWeb + 1.2)) * (1 - U.easeIO(U.seg(t, tAct + .5, tAct + 1.6)));
      phone.position.set(-2.4 - lw0 * .6, .6 + Math.sin(t * .7) * .15, 0);
      phone.rotation.set(-.05, .35 + Math.sin(t * .3) * .12, .03);
      phone.updateMatrixWorld();
      // SIM position: in the tray, pulled out during existing/logout, back in for action
      const slotW = slot.getWorldPosition(new THREE.Vector3()); sim.scale.setScalar(.75);
      const out = U.easeIO(U.seg(t, tEx + .6, tEx + 1.8)) * (1 - U.spring(U.seg(t, tWeb, tWeb + .8)));
      const outPos = slotW.clone().add(new THREE.Vector3(3.6, -2.6, 2));
      sim.position.lerpVectors(slotW.clone().add(new THREE.Vector3(.7, 0, .2)), outPos, out);
      sim.rotation.set(.2 + out * .5, -.45 + Math.sin(t) * .1 * out, out * .6);
      // status colour by beat
      const c = { claim: YEL, stands: TEAL, existing: YEL, logout: RED, web: GRN, action: GRN }[b] || TEAL;
      col.set(c); bubM.emissive.copy(col); mood.color.copy(col); slot.material.emissive.copy(col); simM.emissive.copy(col);
      bubM.emissiveIntensity = b === 'logout' ? (Math.sin(t * 9) > 0 ? 1.2 : .25) : 1.1;
      bub.scale.setScalar(.75); bub.position.set(3.4 + Math.sin(t * .6) * .2 - lw0 * .6, 3.0 + Math.sin(t * .9) * .2 - (b === 'logout' ? U.easeIO(U.seg(t, tLog + .5, tLog + 2)) * 1.2 : 0), -.5);
      bub.rotation.set(0, Math.sin(t * .5) * .3, Math.sin(t * .4) * .05);
      // tether from SIM chip to bubble: taut when bound, sagging and broken when SIM is out
      A.copy(sim.position); B.copy(bub.position).add(new THREE.Vector3(-.6, -1.1, 0));
      const broken = b === 'logout' ? U.easeIO(U.seg(t, tLog + .3, tLog + 1.2)) : 0;
      links.forEach((m, i) => { const f = i / (NL - 1);
        v.lerpVectors(A, B, f); v.y -= Math.sin(f * Math.PI) * (out * 1.6 + .15); v.x += Math.sin(t * 2 + i) * .05 * out;
        if (broken && f > .45 && f < .6) v.y -= broken * 6; // gap in the chain
        m.position.copy(v); m.rotation.set(t * .5 + i * 1.57, i % 2 ? Math.PI / 2 : 0, 0);
        const vis = !(broken > .2 && f > .45 && f < .6);
        m.visible = vis; m.material.color.set(c);
        const s = b === 'stands' ? 1 + .25 * Math.max(0, Math.sin(t * 4 - i * .5)) : 1; m.scale.setScalar(s);
      });
      // laptop slides in for the web beat
      const lw = lw0;
      lap.position.set(U.lerp(16, 3.0, lw), -3.6, 1.5); lidG.rotation.x = U.lerp(1.4, -.15, U.easeIO(U.seg(t, tWeb + .5, tWeb + 1.5)));
      webLine.geometry.setFromPoints([phone.position.clone().add(new THREE.Vector3(1.4, -1, .5)), lap.position.clone().add(new THREE.Vector3(-1.5, 1.2, 0))]);
      webLine.computeLineDistances(); webLine.material.opacity = lw * .9; webLine.material.dashOffset = -t * 2;
      // camera: everything framed in the middle band, clear of headlines and captions
      const look = new THREE.Vector3(.4, .9, 0);
      if (b === 'claim') cam.position.set(Math.sin(t * .2) * 2 + 1, 2, U.lerp(27, 23, U.easeIO(U.seg(lt, 0, dur))));
      else if (b === 'stands') { const k = U.easeIO(U.seg(lt, 0, dur)); cam.position.set(U.lerp(3, -2, k), 2.5, 22); }
      else if (b === 'existing' || b === 'logout') { cam.position.set(2 + Math.sin(t * .2), 1.5, 23); look.set(.6, .2, 0); }
      else if (b === 'web') { cam.position.set(1, 2.5, 24); look.set(.2, .2, 0); }
      else cam.position.set(Math.sin(t * .15) * 3, 2, 23);
      cam.lookAt(look);
      U.bloom.threshold = .55; U.bloom.strength = .55;
    }
  };
}
