// The cross-section set: air, cream layer, pink tissue, red and blue vessel, fat.
import { T, V, C, noise, fbm, lerp, ss, clamp, tex, once, mat, mesh, tube, tissueBump, tissueMap, skinBump, streakBump, rng } from './kit.js';
const fatTex = () => once('fat', () => { const r = rng(5), pts = [], n = 19; for (let j = 0; j < 6; j++) for (let i = 0; i < n; i++) pts.push([(i + .15 + r() * .7) / n, (j + .15 + r() * .7) / 6]);
  return tex(1024, 256, (u, v) => { let a = 9, b = 9; u += (fbm(u * 30, v * 8, 3, 2) - .5) * .012; for (const p of pts) { let dx = Math.abs(p[0] - u); dx = Math.min(dx, 1 - dx); const d = Math.hypot(dx * 19, (p[1] - v) * 6); if (d < a) { b = a; a = d; } else if (d < b) b = d; } const e = b - a, k = ss(.03, .2, e), s = .9 + .16 * fbm(u * 70, v * 20, 1, 3); return [lerp(.76, .97, k) * s, lerp(.55, .86, k) * s, lerp(.18, .45, k) * s].map(x => clamp(x)); }, { mirror: false }); });
export const PINK = C(0xeea69b), CREAM = C(0xf0d3bf), OCHRE = C(0xc98a66), HOT = C(0xc9211c);

export class Section {
  // y0: front edge of the surface; yv: height of the red vessel; waveX: shift of the vessel wave
  constructor(scene, { y0 = .1, yv = -2.22, waveX = 0, half = 5, depth = 2.6, cream = CREAM, seed = 0, fat = true, nx = 200 } = {}) {
    Object.assign(this, { scene, y0, yv, half, depth, cream, seed });
    this.wave = x => .17 * Math.sin((x + waveX) * Math.PI * 2 / 2.95 + 4.85);
    const nz = 44, ny = 60; this.nx = nx; this.nz = nz; this.ny = ny;
    // surface seen from slightly above, with a small rounded lip in front
    this.top = new T.PlaneGeometry(1, 1, nx, nz); this.topM = mesh(this.top, mat({ vertexColors: true, roughness: .62, bumpMap: skinBump(), bumpScale: 1.4 }));
    this.front = new T.PlaneGeometry(1, 1, nx, ny); this.frontM = mesh(this.front, mat({ vertexColors: true, roughness: .68, map: tissueMap(), bumpMap: tissueBump(), bumpScale: 2.6 }), { cast: false });
    const uvT = this.top.attributes.uv, uvF = this.front.attributes.uv;
    for (let i = 0; i < uvT.count; i++) uvT.setXY(i, uvT.getX(i) * 2.6, uvT.getY(i) * .7);
    for (let i = 0; i < uvF.count; i++) uvF.setXY(i, uvF.getX(i) * 1.5, (1 - Math.pow(1 - uvF.getY(i), 1.5)) * .62);
    scene.add(this.topM, this.frontM);
    const w = dy => Array.from({ length: 41 }, (_, i) => { const x = lerp(-half, half, i / 40); return V(x, yv + dy + this.wave(x), .1); });
    this.red = mesh(tube(w(0), .118, { seg: 200, rad: 16 }), mat({ color: 0xdc2830, roughness: .28, clearcoat: .5, clearcoatRoughness: .3 }));
    this.blue = mesh(tube(w(-.34), .118, { seg: 200, rad: 16 }), mat({ color: 0x4c62cc, roughness: .32, clearcoat: .5, clearcoatRoughness: .3 }));
    scene.add(this.red, this.blue);
    if (fat) { const m = fatTex(); this.fatM = mesh(new T.PlaneGeometry(half * 2, 1.9), mat({ map: m, bumpMap: m, bumpScale: 3, roughness: .6 }), { cast: false, pos: [0, yv - 1.0, -.16] }); scene.add(this.fatM); }
    this.update();
  }
  rough(x, z) { const s = this.seed; const a = x + z * 1.25, b = x - z; return .24 * (noise(a * 1.15 + 3 + s, b * .3 + 2, 1) - .5) + .15 * (noise(a * 2.3 + s, b * .55 + 8, 4) - .5) + .012 * (noise(x * 6 + s, z * 5, 2) - .5); /* smooth folds that run away to the right */ }
  edge(x, bump = 0) { return this.y0 + this.rough(x, 0) * .75 + bump; }
  // bump(x, z): lift of the surface; red(x, y): 0..1 inflammation; tint(x, y, color): free recolouring; topTint(x, z, color)
  update({ bump = () => 0, red = () => 0, tint, topTint, side } = {}) {
    const { nx, nz, ny, half, depth } = this, p = this.top.attributes.position, c = (this.top.attributes.color ??= new T.BufferAttribute(new Float32Array(p.count * 3), 3)), col = new T.Color();
    for (let j = 0, i = 0; j <= nz; j++) for (let k = 0; k <= nx; k++, i++) { const x = lerp(-half, half, k / nx), q = j / nz; // j = 0 is the back
      let z = -depth * (1 - q), b = bump(x, z), y = this.y0 + this.rough(x, z) + b; const lip = ss(-.5, 0, z); y = lerp(y, this.edge(x, b), lip); p.setXYZ(i, x + (side ? side(x, z) : 0), y, z + .02);
      const n = fbm(x * 3, z * 5, 2, 3); col.copy(this.cream).multiplyScalar(.93 + .14 * n); col.lerp(HOT, clamp(red(x, this.y0)) * .28); topTint && topTint(x, z, col); c.setXYZ(i, col.r, col.g, col.b); }
    p.needsUpdate = c.needsUpdate = true; this.top.computeVertexNormals();
    const uv = this.front.attributes.uv, g = this.front.attributes.position, d = (this.front.attributes.color ??= new T.BufferAttribute(new Float32Array(g.count * 3), 3));
    for (let j = 0, i = 0; j <= ny; j++) for (let k = 0; k <= nx; k++, i++) { const x = lerp(-half, half, k / nx), v = Math.pow(j / ny, 1.5), b = bump(x, 0), yt = this.edge(x, b), yb = this.yv + this.wave(x) - .28, y = lerp(yt, yb, v), rest = lerp(this.y0, yb, v);
      g.setXYZ(i, x + (side ? side(x, 0) * (1 - v) : 0), y, 0); uv.setY(i, 3 + y * .2); const h = yt - y, nn = fbm(x * 4, 3, 1, 2) * .1;
      col.copy(PINK).lerp(OCHRE, .7 * (1 - ss(.1, .34 + nn, h))).lerp(this.cream, 1 - ss(.02, .07 + nn * .5, h)); col.multiplyScalar(.95 + .1 * fbm(x * 1.7, y * 1.7, 6, 2)); col.lerp(HOT, clamp(red(x, rest)) * .85); tint && tint(x, y, col, h); d.setXYZ(i, col.r, col.g, col.b); }
    g.needsUpdate = d.needsUpdate = uv.needsUpdate = true; this.front.computeVertexNormals();
  }
}
// ---------- hair with root in a see-through sleeve. path: from root (0) to tip (1); split: share of the length inside the tissue
export const barkMat = (o = {}) => mat({ vertexColors: true, roughness: .4, bumpMap: streakBump(), bumpScale: .6, clearcoat: .55, clearcoatRoughness: .3, ...o });
export function hairGeo(pts, { r = .1, bulb = 2.2, split = .5, dark = 0x3a281e, inside = 0x5c2620, tip = 1, seg = 90, bulbLen = .25, taper = .75 } = {}) {
  const c = pts.getPoint ? pts : new T.CatmullRomCurve3(pts), L = c.getLength(), bl = bulbLen * 2 / L;
  const rf = u => { const s = u * L, b = s < bulbLen * 2.4 ? 1 + (bulb - 1) * Math.sin(clamp(s / (bulbLen * 2.4)) ** .8 * Math.PI) : 1; const cq = clamp(s / .2), cap = Math.sqrt(cq * (2 - cq)); const end = tip < 1 ? lerp(1, tip, ss(L - taper, L, s)) : 1; const e2 = u > 1 - .05 / L ? Math.sqrt(clamp((1 - u) * L / .05)) : 1; return r * b * cap * end * e2 + 1e-4; };
  const g = tube(c, rf, { seg, rad: 14 }), p = g.attributes.position, col = new Float32Array(p.count * 3), a = C(dark), b = C(inside), q = new T.Color(), rad = 14;
  for (let i = 0, k = 0; i <= seg; i++) for (let j = 0; j <= rad; j++, k++) { q.copy(i / seg < split ? b : a).multiplyScalar(.82 + .36 * fbm(i * .35, j * .5, 5, 2)); col.set([q.r, q.g, q.b], k * 3); }
  g.setAttribute('color', new T.BufferAttribute(col, 3)); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) { const s = uv.getX(i) * L; if (s < bulbLen * 2.6) uv.setXY(i, .5, bulbLen * 2.6 * .35); else uv.setXY(i, uv.getY(i) * 1.5, s * .35); } return g;
}
export const sleeveMat = () => { const m = new T.MeshPhysicalMaterial({ color: 0xffe6dc, transparent: true, opacity: 1, roughness: .3, depthWrite: false }); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `float fr = 1. - abs(dot(normalize(vViewPosition), normal)); diffuseColor.a = .1 + .9 * pow(fr, 2.3); outgoingLight = mix(outgoingLight, vec3(1., .9, .86), .42);\n#include <opaque_fragment>`); }; return m; };
export function sleeveGeo(pts, { r = .15, bulb = 1.75, flare = 1.25 } = {}) { const c = new T.CatmullRomCurve3(pts), L = c.getLength(); return tube(c, u => { const s = u * L; return r * (1 + (bulb * 1.12 - 1) * Math.sin(clamp(s / .84) ** .8 * Math.PI)) * Math.sqrt(clamp(s / .16) * (2 - clamp(s / .16))) * lerp(1, flare, ss(.7, 1, u)) + 1e-4; }, { seg: 60, rad: 24 }); }
