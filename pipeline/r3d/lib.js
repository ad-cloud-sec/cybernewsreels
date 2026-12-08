// Clay-style 3D kit for @ad.cybernews reels (three.js, deterministic frame rendering).
import * as THREE from './node_modules/three/build/three.module.js';
import { RoundedBoxGeometry } from './node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export { THREE };

export const C = {
  bg: 0x2a2d34, floor: 0x33363e, clay: 0xe9e4da, dark: 0x1d1f24, teal: 0x38b2ac, yel: 0xf5c518, red: 0xe5484d,
  green: 0x34d399, steel: 0xc9ccd3, plinth: 0x3b3e47,
};
export const W = 1080, H = 1920;

export function setup() {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(C.bg); scene.fog = new THREE.Fog(C.bg, 24, 55);
  const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 140);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x50535c, 1.25));
  const key = new THREE.DirectionalLight(0xffffff, 2.3); key.position.set(-5, 11, 7); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 6; key.shadow.bias = -0.0004;
  Object.assign(key.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 50 }); scene.add(key);
  const rim = new THREE.DirectionalLight(0xbfd8ff, 0.6); rim.position.set(6, 4, -6); scene.add(rim);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ color: C.floor, roughness: 0.95 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  return { renderer, scene, camera };
}

export const mat = (color, rough = 0.62) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: 0.0 });
const shadowify = (o) => { o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };

// text texture (Canvas2D) using page fonts
export function textTex(lines, { w = 1024, h = 512, size = 180, color = '#1d1f24', bg = null, font = 'Space Grotesk', weight = 700, align = 'center' } = {}) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d');
  if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
  g.fillStyle = color; g.textAlign = align; g.textBaseline = 'middle';
  const L = Array.isArray(lines) ? lines : [lines];
  let s = size; g.font = `${weight} ${s}px "${font}"`;
  while (Math.max(...L.map(l => g.measureText(l).width)) > w * 0.9 && s > 20) { s -= 6; g.font = `${weight} ${s}px "${font}"`; }
  const lh = s * 1.12, y0 = h / 2 - (L.length - 1) * lh / 2;
  L.forEach((l, i) => g.fillText(l, align === 'left' ? w * 0.05 : w / 2, y0 + i * lh));
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
export function label(lines, w, h, opts = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: textTex(lines, { w: 1024, h: Math.round(1024 * h / w), ...opts }), transparent: true, toneMapped: false }));
  return m;
}

// padlock: rounded body + shackle; text on the front
export function lock({ text = '', color = C.clay, textColor = '#2a2d34', shackle = C.steel, size = 1, keyhole = true } = {}) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(2.2, 1.9, 1.1, 6, 0.32), mat(color)); body.position.y = 0.95; g.add(body);
  const sh = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.2, 24, 48, Math.PI), mat(shackle, 0.35)); sh.position.y = 1.9 + 0.55; g.add(sh);
  for (const x of [-0.72, 0.72]) { const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.6, 24), mat(shackle, 0.35)); leg.position.set(x, 2.15, 0); g.add(leg); }
  g.userData.shackle = sh;
  if (keyhole) {
    const kh = new THREE.Group(); const k1 = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.05, 24), mat(C.dark)); k1.rotation.x = Math.PI / 2; k1.position.set(0, 0.62, 0.56);
    const k2 = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.3, 0.05), mat(C.dark)); k2.position.set(0, 0.45, 0.56); kh.add(k1, k2); g.add(kh);
  }
  if (text) { const t = label(text, 1.9, 0.7, { color: textColor, size: 240 }); t.position.set(0, 1.35, 0.565); g.add(t); g.userData.text = t; }
  g.scale.setScalar(size); return shadowify(g);
}
export function plinth(w = 3, d = 2, h = 0.5, color = C.plinth) {
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, 0.08), mat(color, 0.8)); m.position.y = h / 2; return shadowify(m);
}
export function block(w, h, d, color, r = 0.12) { const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, r), mat(color)); return shadowify(m); }
// easel board with a card texture (quote / post card made by us)
export function easel(tex, w = 4, h = 2.6) {
  const g = new THREE.Group();
  const board = new THREE.Mesh(new RoundedBoxGeometry(w + 0.2, h + 0.2, 0.12, 3, 0.04), mat(0xf4f2ee)); board.position.y = 2.6; g.add(board);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false })); face.position.set(0, 2.6, 0.065); g.add(face);
  for (const [x, z, r] of [[-w * 0.35, -0.12, 0.12], [w * 0.35, -0.12, -0.12], [0, -0.7, 0]]) {
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 2.6, 12), mat(0xb9bcc4, 0.4)); leg.position.set(x, 1.25, z); leg.rotation.z = r; leg.rotation.x = z < -0.5 ? -0.25 : 0.0; g.add(leg);
  }
  return shadowify(g);
}
export function phone(screenTex) {
  const g = new THREE.Group();
  const b = new THREE.Mesh(new RoundedBoxGeometry(1.5, 3, 0.16, 6, 0.12), mat(0x1b1d22, 0.3)); g.add(b);
  const s = new THREE.Mesh(new THREE.PlaneGeometry(1.36, 2.86), new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false })); s.position.z = 0.085; g.add(s);
  return shadowify(g);
}
export function coin(sym, color) {
  const g = new THREE.Group();
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.12, 48), mat(color, 0.35)); c.rotation.x = Math.PI / 2; g.add(c);
  const t = label(sym, 0.9, 0.9, { color: '#ffffff', size: 420 }); t.position.z = 0.07; g.add(t);
  return shadowify(g);
}

// easing
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const eo = (x) => 1 - Math.pow(1 - clamp(x), 3);
export const eb = (x) => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
export const lerp = (a, b, t) => a + (b - a) * t;
export const pop = (t, at, d = 0.45) => Math.max(0.0001, eb((t - at) / d));
