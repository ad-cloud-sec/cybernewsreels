// Giant glossy phone with scam notifications flying around it. Beats change the phone screen:
// order | locked | otp | warn | safe
export default function (THREE, scene, cam, U, TL) {
  scene.fog = new THREE.FogExp2('#04070c', 0.035);
  const g = new THREE.Group(); scene.add(g);
  const body = new THREE.Mesh(new U.RoundedBoxGeometry(7, 14, 0.7, 6, 0.9),
    new THREE.MeshPhysicalMaterial({ color: 0x1b2630, metalness: 0.7, emissive: 0x06262a, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.1 }));
  g.add(body);
  const screens = {};
  const shot = (beat) => U.canvasTex(640, 1300, (x, w, h) => {
    const bg = x.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#0d1a26'); bg.addColorStop(1, '#050a10'); x.fillStyle = bg; x.fillRect(0, 0, w, h);
    x.fillStyle = '#eef3f5'; x.font = '700 34px Inter'; x.fillText('9:41', 40, 60);
    const card = (y, head, line1, line2, c, btn) => {
      x.fillStyle = 'rgba(255,255,255,.95)'; x.beginPath(); x.roundRect(30, y, w - 60, 300, 34); x.fill();
      x.fillStyle = c; x.font = '800 30px Inter'; x.fillText(head, 64, y + 64);
      x.fillStyle = '#0b1219'; x.font = '800 44px Inter'; x.fillText(line1, 64, y + 132); x.font = '600 36px Inter'; x.fillStyle = '#334'; x.fillText(line2, 64, y + 188);
      if (btn) { x.fillStyle = c; x.beginPath(); x.roundRect(64, y + 214, 300, 64, 32); x.fill(); x.fillStyle = '#fff'; x.font = '800 30px Inter'; x.fillText(btn, 92, y + 257); }
    };
    if (beat === 'order') card(330, 'ORDER CONFIRMED', 'Laptop  $1,299', "Didn't order this?", '#ff3b4a', 'CANCEL NOW');
    if (beat === 'locked') card(330, 'SECURITY ALERT', 'Account locked', 'Verify within 24 hours', '#ff3b4a', 'VERIFY');
    if (beat === 'otp') { card(330, 'SUPPORT CHAT', 'Read us your code', 'to unlock your account', '#ff3b4a', null);
      x.fillStyle = '#ffd23f'; x.font = '700 110px SG'; x.fillText('482 913', 92, 860); }
    if (beat === 'warn') { x.fillStyle = '#ff3b4a'; x.beginPath(); x.moveTo(w / 2, 300); x.lineTo(w / 2 + 200, 650); x.lineTo(w / 2 - 200, 650); x.fill();
      x.fillStyle = '#fff'; x.font = '900 220px Inter'; x.textAlign = 'center'; x.fillText('!', w / 2, 620); x.font = '800 60px Inter'; x.fillText('SCAM', w / 2, 800); }
    if (beat === 'safe') { x.fillStyle = '#3ee08f'; x.beginPath(); x.arc(w / 2, 480, 150, 0, 7); x.fill(); x.strokeStyle = '#04070c'; x.lineWidth = 34;
      x.beginPath(); x.moveTo(w / 2 - 70, 480); x.lineTo(w / 2 - 15, 540); x.lineTo(w / 2 + 80, 420); x.stroke();
      x.fillStyle = '#eef3f5'; x.font = '800 54px Inter'; x.textAlign = 'center'; x.fillText('Check in the', w / 2, 760); x.fillText('official app', w / 2, 830); }
  });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(6.3, 13.2), new THREE.MeshBasicMaterial({ map: shot('order'), color: 0x9a9a9a }));
  scr.position.z = 0.36; g.add(scr);
  const getScreen = (b) => (screens[b] = screens[b] || shot(b));
  // floating notification tiles
  const tiles = [];
  const tileTex = (txt, c) => U.canvasTex(512, 150, (x, w, h) => { x.fillStyle = 'rgba(14,22,30,.92)'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 30); x.fill();
    x.strokeStyle = c; x.lineWidth = 5; x.stroke(); x.fillStyle = c; x.beginPath(); x.arc(70, 75, 26, 0, 7); x.fill();
    x.fillStyle = '#eef3f5'; x.font = '800 40px Inter'; x.fillText(txt, 120, 90); });
  const TXT = [['Order #82-114 placed', '#ff3b4a'], ['Account on hold', '#ff3b4a'], ['Refund pending', '#ffd23f'], ['Share your OTP', '#ff3b4a'], ['Payment failed', '#ffd23f'], ['Unusual sign-in', '#ff3b4a']];
  for (let i = 0; i < 12; i++) {
    const [t, c] = TXT[i % TXT.length];
    const m = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 1.52), new THREE.MeshBasicMaterial({ map: tileTex(t, c), transparent: true, toneMapped: false, side: THREE.DoubleSide }));
    m.userData = { r: 7 + U.rnd() * 5, a: U.rnd() * 6.28, y: (U.rnd() - .5) * 18, s: .15 + U.rnd() * .2 }; scene.add(m); tiles.push(m);
  }
  U.particles(900, 80, 40, 0x5fe8de, 0.09).position.y = -20;
  scene.add(new THREE.HemisphereLight(0x3fd0ff, 0x05070a, .7));
  const key = new THREE.PointLight(0x38d6cc, 60, 60); key.position.set(-8, 6, 10); scene.add(key);
  const red = new THREE.PointLight(0xff2e44, 0, 60); red.position.set(8, -4, 8); scene.add(red);
  let cur = '';
  return {
    update(t, si, lt, dur, beat, seg) {
      const b = beat === 'outro' ? 'safe' : (beat || 'order');
      if (b !== cur) { scr.material.map = getScreen(b); scr.material.needsUpdate = true; cur = b; }
      const push = U.easeIO(U.seg(lt, 0, 1.2));
      const ang = Math.sin(t * .35) * .35 + (si % 2 ? .25 : -.25) * push;
      g.rotation.set(-.08 + Math.sin(t * .5) * .04, ang, Math.sin(t * .3) * .05);
      g.position.y = Math.sin(t * .8) * .3;
      const dist = U.lerp(24, 19, push) - (b === 'otp' ? 3 : 0);
      cam.position.set(Math.sin(t * .1) * 6, 1.5 + Math.sin(t * .2), dist); cam.lookAt(0, -1, 0);
      tiles.forEach((m, i) => { const u = m.userData; const a = u.a + t * u.s; m.position.set(Math.cos(a) * u.r, u.y + Math.sin(t * .5 + i) * .5, Math.sin(a) * u.r * .6 - 2);
        m.lookAt(cam.position); m.material.opacity = b === 'safe' ? .15 : .95; });
      const danger = (b === 'safe') ? 0 : 1;
      red.intensity = danger * (40 + 25 * Math.sin(t * 6)); key.intensity = 60 + (1 - danger) * 40;
      U.bloom.threshold = 0.62; U.bloom.strength = 0.8 + (seg.impact != null ? .5 * Math.exp(-Math.pow((lt - seg.impact * dur) * 5, 2)) : 0);
    }
  };
}
