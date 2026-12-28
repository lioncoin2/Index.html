// The cross-section set: air, cream layer, pink tissue, red and blue vessel, fat.
import { T, V, C, relief, noise, fbm, lerp, ss, clamp, tex, once, mat, mesh, tube, tissueBump, tissueMap, skinBump, streakBump, rng } from './kit.js';
const fatTex = () => once('fat5', () => { const r = rng(5), pts = [], n = 17; for (let j = 0; j < 4; j++) for (let i = 0; i < n; i++) pts.push([(i + .1 + r() * .8) / n, (j + .1 + r() * .8) / 4]);
  return tex(2048, 420, (u, v) => { let a = 9, b = 9; const u0 = u; u += (fbm(u * 30, v * 8, 3, 2) - .5) * .006; for (const p of pts) { let dx = Math.abs(p[0] - u); dx = Math.min(dx, 1 - dx); const d = Math.hypot(dx * 17, (p[1] - v) * 4); if (d < a) { b = a; a = d; } else if (d < b) b = d; } const e = b - a, k = ss(-.03, .25, e), s = .93 + .13 * fbm(u0 * 90, v * 26, 1, 3); return [lerp(.79, .98, k) * s, lerp(.57, .88, k) * s, lerp(.2, .47, k) * s].map(x => clamp(x)); }, { mirror: false }); });
export const PINK = C(0xf2ada2), CREAM = C(0xf4e0d0), OCHRE = C(0xc4845c), HOT = C(0xc9211c), WARM = new T.Color(1.05, 1.05, .97), EDGE = new T.Color();

// skin seen from above: soft grey hollows between the folds, fine fibres along them, and a thin line where one fold lies over the next
const topTex = (rough, half, depth, seed) => once('top' + [half, depth, seed], () => { const W = 2048, H = 320, X = u => lerp(-half, half, u), Z = v => -depth * (1 - v);
  const F = relief((u, v) => { const x = X(u), z = Z(v), s = v + .16 * rough(x, z) + .03 * Math.sin(x * 1.9); return .42 * noise(u * 30 + v * 3, s * 30, 3) + .34 * noise(u * 26 + v * 4 + .8 * s, s * 95, 6) + .3 * noise(u * 60 + v * 4, s * 150, 8); }, W, H, .0004, .005, 1.5);
  const line = (x, z) => { let k = 1; for (const [x0, len, z0, z1] of [[-3.2, 3.1, -.1, -1.9], [.05, 2.1, -.25, -2.3], [2.5, 2.4, -.2, -2.2], [-5.4, 1.9, -.4, -2.2]]) { const a = (x - x0 - (seed % 3) * .12) / len; if (a < 0 || a > 1) continue; const zl = lerp(z0, z1, a ** 1.25) + .1 * Math.sin(a * 9), d = z - zl, f = ss(0, .12, a) * ss(1, .8, a); const wd = lerp(.16, .5, noise(a * 5 + x0, 3, 5)); k *= 1 - f * .3 * ss(.05, -.02, d) * Math.exp(d / wd * (d < 0)); k += f * .05 * Math.exp(-(((d - .16) / .11) ** 2)); } return k; };
  return tex(W, H, (u, v) => { const x = X(u), z = Z(v), h = rough(x, z), ao = h - .25 * (rough(x - .3, z) + rough(x + .3, z) + rough(x, z - .4) + rough(x, z + .4)), sl = rough(x - .06, z - .1) - rough(x + .06, z + .1); const k = clamp((1.03 + .9 * clamp(ao, -.05, .03) - .35 * clamp(sl, -.05, .05) - clamp(F(u, v) * .13, -.035, .05) - .11 * ss(.5, .22, noise((x + z * 1.25) * 1.25 + seed, (x - z) * .42 + 4, 7)) - .07 * ss(.5, .25, noise((x + z * 1.1) * 2.6 + seed, (x - z) * .8 + 9, 2))) * line(x, z)); const g = clamp((.97 - k) * 2.2); return [clamp(k + .03 - .02 * g), clamp(k + .03 + .02 * g), clamp(k + .03 + .06 * g)]; }, { mirror: false }); });

export class Section {
  // y0: front edge of the surface; yv: height of the red vessel; waveX: shift of the vessel wave
  constructor(scene, { y0 = .1, yv = -2.22, waveX = 0, half = 5, depth = 2.6, cream = CREAM, seed = 0, fat = true, nx = 200, nz = 44 } = {}) {
    Object.assign(this, { scene, y0, yv, half, depth, cream, seed });
    this.wave = x => .17 * Math.sin((x + waveX) * Math.PI * 2 / 2.95 + 4.85);
    const ny = 60; this.nx = nx; this.nz = nz; this.ny = ny;
    // surface seen from slightly above, with a small rounded lip in front
    this.top = new T.PlaneGeometry(1, 1, nx, nz); this.topM = mesh(this.top, mat({ vertexColors: true, roughness: .62, map: topTex((x, z) => this.rough(x, z), half, depth, seed) }), { cast: false });
    this.front = new T.PlaneGeometry(1, 1, nx, ny); this.frontM = mesh(this.front, mat({ vertexColors: true, roughness: .68, map: tissueMap(), bumpMap: tissueBump(), bumpScale: 3.4 }), { cast: false });
    const uvT = this.top.attributes.uv, uvF = this.front.attributes.uv;
    for (let i = 0; i < uvT.count; i++) uvT.setXY(i, uvT.getX(i), uvT.getY(i));
    for (let i = 0; i < uvF.count; i++) uvF.setXY(i, uvF.getX(i) * 1.35 - .17, (1 - Math.pow(1 - uvF.getY(i), 1.5)) * .62);
    scene.add(this.topM, this.frontM);
    const w = dy => Array.from({ length: 41 }, (_, i) => { const x = lerp(-half, half, i / 40); return V(x, yv + dy + this.wave(x), .1); });
    this.red = mesh(tube(w(0), .114, { seg: 200, rad: 16 }), mat({ color: 0xe03038, roughness: .32, clearcoat: .35, clearcoatRoughness: .3 }));
    this.blue = mesh(tube(w(-.34), .114, { seg: 200, rad: 16 }), mat({ color: 0x506ace, roughness: .35, clearcoat: .35, clearcoatRoughness: .3 }));
    scene.add(this.red, this.blue);
    if (fat) { const m = fatTex(), b = once('fatBump', () => { const t = tissueBump().clone(); t.repeat.set(1.7, .33); t.needsUpdate = true; return t; }); this.fatM = mesh(new T.PlaneGeometry(half * 2, 1.9), mat({ map: m, bumpMap: b, bumpScale: 3.2, roughness: .55 }), { cast: false, pos: [0, yv - 1.0, -.16] }); scene.add(this.fatM); }
    this.update();
  }
  rough(x, z) { const s = this.seed; const a = x + z * 1.25, b = x - z; return .2 * (noise(a * .95 + 3 + s, b * .3 + 2, 1) - .5) + .1 * (noise(a * 1.7 + s, b * .7 + 8, 4) - .5) + .012 * (noise(x * 6 + s, z * 5, 2) - .5); /* smooth folds that run away to the right */ }
  edge(x, bump = 0) { return this.y0 + this.rough(x, 0) * 1.1 + bump; }
  // bump(x, z): lift of the surface; red(x, y): 0..1 inflammation; tint(x, y, color): free recolouring; topTint(x, z, color)
  update({ bump = () => 0, red = () => 0, tint, topTint, side } = {}) {
    const { nx, nz, ny, half, depth } = this, p = this.top.attributes.position, c = (this.top.attributes.color ??= new T.BufferAttribute(new Float32Array(p.count * 3), 3)), col = new T.Color();
    for (let j = 0, i = 0; j <= nz; j++) for (let k = 0; k <= nx; k++, i++) { const x = lerp(-half, half, k / nx), q = j / nz; // j = 0 is the back
      let z = -depth * (1 - q), b = bump(x, z), y = this.y0 + this.rough(x, z) + b; const lip = ss(-.5, 0, z); y = lerp(y, this.edge(x, b), lip); p.setXYZ(i, x + (side ? side(x, z) : 0), y, z + .02);
      const n = fbm(x * 3, z * 5, 2, 3); col.copy(this.cream).multiplyScalar(.93 + .14 * n); col.lerp(HOT, clamp(red(x, this.y0)) * .28); topTint && topTint(x, z, col); c.setXYZ(i, col.r, col.g, col.b); }
    p.needsUpdate = c.needsUpdate = true; this.top.computeVertexNormals();
    const uv = this.front.attributes.uv, g = this.front.attributes.position, d = (this.front.attributes.color ??= new T.BufferAttribute(new Float32Array(g.count * 3), 3));
    for (let j = 0, i = 0; j <= ny; j++) for (let k = 0; k <= nx; k++, i++) { const x = lerp(-half, half, k / nx), v = Math.pow(j / ny, 1.5), b = bump(x, 0), yt = this.edge(x, b), yb = this.yv + this.wave(x) - .28, y = lerp(yt, yb, v), rest = lerp(this.y0, yb, v);
      g.setXYZ(i, x + (side ? side(x, 0) * (1 - v) : 0), y, 0); uv.setY(i, 2.8 + y * .2); const h = yt - y, nn = fbm(x * 5, 3 + h * 9, 1, 3) * .13;
      col.copy(PINK).lerp(OCHRE, .78 * (1 - ss(.16, .5 + nn, h))).lerp(EDGE.copy(this.cream).multiply(WARM), 1 - ss(.035 + nn * .4, .085 + nn * .8, h)); col.multiplyScalar(.95 + .1 * fbm(x * 1.7, y * 1.7, 6, 2)); col.lerp(HOT, clamp(red(x, rest)) * .85); tint && tint(x, y, col, h); d.setXYZ(i, col.r, col.g, col.b); }
    g.needsUpdate = d.needsUpdate = uv.needsUpdate = true; this.front.computeVertexNormals();
  }
}
// ---------- hair with root in a see-through sleeve. path: from root (0) to tip (1); split: share of the length inside the tissue
export const barkMat = (o = {}) => mat({ vertexColors: true, roughness: .4, bumpMap: once('barkBump', () => tex(256, 1024, (u, v) => { const a = fbm(u * 9, v * 26, 3, 2), b = noise(u * 24, v * 60, 6); return clamp(.5 * a + .5 * b); }, { srgb: false })), bumpScale: 1.7, clearcoat: .6, clearcoatRoughness: .17, ...o });
export function hairGeo(pts, { r = .1, bulb = 2.1, split = .5, dark = 0x382b20, inside = 0x602823, tip = 1, seg = 90, bulbLen = .31, taper = .75 } = {}) {
  const c = pts.getPoint ? pts : new T.CatmullRomCurve3(pts), L = c.getLength(), bl = bulbLen * 2 / L;
  const rf = u => { const s = u * L, b = s < bulbLen * 2.4 ? 1 + (bulb - 1) * Math.sin(clamp(s / (bulbLen * 2.4)) ** .8 * Math.PI) : 1; const cq = clamp(s / .2), cap = Math.sqrt(cq * (2 - cq)); const end = tip < 1 ? lerp(1, tip, ss(L - taper, L, s)) : 1; const e2 = u > 1 - .05 / L ? Math.sqrt(clamp((1 - u) * L / .05)) : 1; return r * b * cap * end * e2 + 1e-4; };
  const g = tube(c, rf, { seg, rad: 24 }), p = g.attributes.position, col = new Float32Array(p.count * 3), a = C(dark), b = C(inside), q = new T.Color(), rad = 24;
  for (let i = 0, k = 0; i <= seg; i++) for (let j = 0; j <= rad; j++, k++) { q.copy(i / seg < split ? b : a).multiplyScalar(.82 + .36 * fbm(i * .35, j * .3, 5, 2)); col.set([q.r, q.g, q.b], k * 3); }
  g.setAttribute('color', new T.BufferAttribute(col, 3)); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) { const s = uv.getX(i) * L; if (s < bulbLen * 2.6) uv.setXY(i, .5, bulbLen * 2.6 * .35); else uv.setXY(i, uv.getY(i) * 1.5, s * .35); } return g;
}
export const sleeveMat = () => { const m = new T.MeshPhysicalMaterial({ color: 0xffe6dc, transparent: true, opacity: 1, roughness: .3, depthWrite: false }); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `float fr = 1. - abs(dot(normalize(vViewPosition), normal)); diffuseColor.a = .12 + .88 * pow(fr, 2.3); outgoingLight = mix(outgoingLight, vec3(1., .9, .86), .42);\n#include <opaque_fragment>`); }; return m; };
export function sleeveGeo(pts, { r = .15, bulb = 1.75, flare = 1.25 } = {}) { const c = new T.CatmullRomCurve3(pts), L = c.getLength(); return tube(c, u => { const s = u * L; return r * (1 + (bulb * 1.12 - 1) * Math.sin(clamp(s / 1.0) ** .8 * Math.PI)) * Math.sqrt(clamp(s / .16) * (2 - clamp(s / .16))) * lerp(1, flare, ss(.7, 1, u)) + 1e-4; }, { seg: 60, rad: 24 }); }
