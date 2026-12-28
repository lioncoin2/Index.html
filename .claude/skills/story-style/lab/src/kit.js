// Shared kit of the split-3d style. 1 unit = 100 px of the 720x637 panel at z = 0.
import * as T from 'three';
export { T };
export const W = 720, PH = 637, GAP = 6;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ss = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
export const lin = (a, b, x) => clamp((x - a) / (b - a));
export const outC = k => 1 - Math.pow(1 - clamp(k), 3);
export const inC = k => Math.pow(clamp(k), 3);
export const keys = (t, ...kv) => { // keys(t, t0,v0, t1,v1, ...) smooth between keys
  if (t <= kv[0]) return kv[1];
  for (let i = 2; i < kv.length; i += 2) if (t <= kv[i]) return lerp(kv[i - 1], kv[i + 1], ss(kv[i - 2], kv[i], t));
  return kv[kv.length - 1];
};
export const glide = (t, ...kv) => { // like keys, but the speed never stops at a middle key: for every camera (monotone cubic, no overshoot)
  const n = kv.length / 2, X = i => kv[2 * i], Y = i => kv[2 * i + 1], h = i => X(i + 1) - X(i), d = i => (Y(i + 1) - Y(i)) / h(i); if (t <= X(0)) return Y(0); if (t >= X(n - 1)) return Y(n - 1);
  const m = i => { if (n < 3) return d(0); if (i === 0 || i === n - 1) { const a = i ? n - 2 : 0, b = i ? n - 3 : 1, s = ((2 * h(a) + h(b)) * d(a) - h(a) * d(b)) / (h(a) + h(b)); return s * d(a) <= 0 ? 0 : Math.abs(s) > 3 * Math.abs(d(a)) ? 3 * d(a) : s; } const a = d(i - 1), b = d(i); if (a * b <= 0) return 0; const p = 2 * h(i) + h(i - 1), q = h(i) + 2 * h(i - 1); return (p + q) / (p / a + q / b); };
  let i = 0; while (t > X(i + 1)) i++; const H = h(i), s = (t - X(i)) / H, s2 = s * s, s3 = s2 * s; return (2 * s3 - 3 * s2 + 1) * Y(i) + (s3 - 2 * s2 + s) * H * m(i) + (3 * s2 - 2 * s3) * Y(i + 1) + (s3 - s2) * H * m(i + 1);
};
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const V = (x, y, z = 0) => new T.Vector3(x, y, z);
export const P = (px, py, z = 0) => V((px - 360) / 100, (318 - py) / 100, z);
export const C = h => new T.Color(h);

// ---------- noise
const PERM = (() => { const r = rng(7), p = [...Array(256).keys()]; for (let i = 255; i; i--) { const j = r() * (i + 1) | 0; [p[i], p[j]] = [p[j], p[i]]; } return new Uint8Array([...p, ...p]); })();
const h3 = (i, j, k) => PERM[PERM[PERM[i & 255] + (j & 255)] + (k & 255)] / 255;
const f = x => x * x * (3 - 2 * x);
export function noise(x, y = 0, z = 0) { // 0..1 value noise
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = f(x - i), v = f(y - j), w = f(z - k);
  const g = (a, b, c) => h3(i + a, j + b, k + c);
  return lerp(lerp(lerp(g(0, 0, 0), g(1, 0, 0), u), lerp(g(0, 1, 0), g(1, 1, 0), u), v), lerp(lerp(g(0, 0, 1), g(1, 0, 1), u), lerp(g(0, 1, 1), g(1, 1, 1), u), v), w);
}
export const fbm = (x, y = 0, z = 0, o = 4) => { let s = 0, a = .5, n = 0; for (let i = 0; i < o; i++) { s += a * noise(x, y, z); n += a; x = x * 2 + 17; y = y * 2 + 5; z = z * 2 + 3; a *= .5; } return s / n; };

// ---------- textures
export function tex(w, h, fn, { srgb = true, repeat = [1, 1], mirror = true } = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'), im = g.createImageData(w, h);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i += 4) { const v = fn(x / w, y / h); const a = typeof v === 'number' ? [v, v, v] : v; im.data[i] = a[0] * 255; im.data[i + 1] = a[1] * 255; im.data[i + 2] = a[2] * 255; im.data[i + 3] = a.length > 3 ? a[3] * 255 : 255; }
  g.putImageData(im, 0, 0); return canvasTex(c, { srgb, repeat, mirror });
}
export function canvasTex(c, { srgb = true, repeat = [1, 1], mirror = true } = {}) {
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = mirror ? T.MirroredRepeatWrapping : T.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; return t;
}
const memo = {}; export const once = (k, fn) => memo[k] ??= fn();
// the same with pores and the fine net of lines that skin has when it is seen near
export const poreBump = () => once('poreBump2', () => tex(1024, 1024, (u, v) => { const w = fbm(u * 5, v * 5, 8, 2) * 1.5, m = noise(u * 9 + w, v * 7 + w, 4), k = noise(u * 19 + w, v * 15 - w, 6), p = noise(u * 110, v * 110, 3), q = noise(u * 62 + 3, v * 78, 5), net = 1 - Math.abs(2 * q - 1); return clamp(.5 + .34 * (m - .5) + .2 * (k - .5) - .26 * ss(.62, .8, p) - .05 * net ** 6 + .1 * (fbm(u * 60, v * 60, 0, 3) - .5)); }, { srgb: false }));
export const skinBump = () => once('skinBump', () => tex(1024, 1024, (u, v) => { const w = fbm(u * 5, v * 5, 8, 2) * 1.5, m = noise(u * 9 + w, v * 7 + w, 4), k = noise(u * 19 + w, v * 15 - w, 6); return clamp(.5 + .09 * (fbm(u * 60, v * 60, 0, 3) - .5) + .5 * (m - .5) + .28 * (k - .5)); }, { srgb: false }));
export const tissueBump = () => once('tissueBump', () => tex(1024, 1024, (u, v) => { const w = fbm(u * 4, v * 4, 9, 2) * .3; const a = fbm(u * 52 + w, v * 70 + w * 1.4, 1, 2), b = noise(u * 130 + w * 3, v * 150 + w * 3, 5); return clamp(.56 * a + .44 * b); }, { srgb: false }));
// carved flesh: the relief is lit once, here, from the upper left (bright upper edge, dark lower edge), so it stays crisp at any size
export const relief = (H, w, h, du, dv, gain) => { const g = new Float32Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) g[y * w + x] = H(x / w, y / h); const X = Math.max(1, Math.round(du * w)), Y = Math.max(1, Math.round(dv * h)); return (u, v) => { const x = Math.round(u * w), y = Math.round(v * h), at = (a, b) => g[Math.min(h - 1, Math.max(0, b)) * w + Math.min(w - 1, Math.max(0, a))]; return (at(x + X, y + Y) - at(x - X, y - Y)) * gain; }; };
export const tissueMap = () => once('tissueMap', () => { const H = (u, v) => { const a = fbm(u * 5, v * 6, 9, 2) * 1.6, b = fbm(u * 6 + 4, v * 6, 2, 2) * 2.2; return .5 * noise(u * 38 + a, v * 58 + b + u * 7, 1) + .34 * noise(u * 84 + a * 2, v * 128 + b * 2 - u * 9, 4) + .2 * noise(u * 190, v * 250, 7); }, L = relief(H, 1024, 1024, .0012, .0026, 1); return tex(1024, 1024, (u, v) => { const q = -L(u, v) * .42, e = clamp(q, -.1, .13), m = .09 * (fbm(u * 9, v * 9, 3, 2) - .5), f = ss(.03, .16, q + .5 * m) * ss(.42, .62, fbm(u * 22, v * 40, 8, 2)); const k = .915 + e * (e > 0 ? .3 + .5 * f : .8) + m; return [clamp(k + .06), clamp(k - .02 + f * .1), clamp(k - .02 + f * .09)]; }); });
// head hair as one wet, combed mass: dark, glossy strands, light patches from a window, a cool rim where it turns away
export const hairMat = ({ rim = 1, window: wn = 1, ...o } = {}) => { const m = mat({ roughness: .42, clearcoat: .6, clearcoatRoughness: .25, bumpMap: once('hairBump', () => tex(512, 512, (u, v) => { const a = fbm(u * 40, v * 6, 2, 3), w = fbm(u * 9, v * 9, 4, 2) * 1.5; return clamp(.5 * a + .32 * noise(u * 46 + w, v * 34 + w, 7) + .18 * noise(u * 110, v * 80, 5)); }, { srgb: false })), bumpScale: 4.5, ...o }); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `vec3 hv = normalize(vViewPosition), hn = normalize(normal); float hf = 1. - clamp(dot(hv, hn), 0., 1.); vec3 hr = reflect(-hv, hn); float hw = smoothstep(.25, .6, hr.y) * smoothstep(.95, .7, hr.y) * smoothstep(-.75, -.3, hr.x) * smoothstep(.55, .1, hr.x); outgoingLight += vec3(.12, .11, .115) * ${wn.toFixed(3)} * hw + vec3(.02, .08, .1) * ${rim.toFixed(3)} * smoothstep(.6, .95, hf);
#include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'hair'; return m; };
export const streakBump = () => once('streakBump', () => tex(256, 512, (u, v) => fbm(u * 40, v * 6, 2, 3), { srgb: false }));

// measured from the references (brightest at 58% of the height, colour every 50 px of distance)
const LUT = { cy: { red: 370, blue: 360, dim: 325, sky: 325 }, red: [[156, 59, 45], [155, 59, 44], [153, 56, 42], [148, 53, 40], [139, 49, 36], [129, 44, 32], [117, 39, 28], [104, 33, 24], [90, 26, 19], [77, 20, 14], [64, 13, 10]], dim: [[121, 99, 91], [121, 99, 91], [120, 98, 90], [118, 96, 88], [117, 95, 87], [115, 93, 85], [110, 88, 80], [104, 83, 73], [97, 77, 67], [90, 70, 61], [84, 64, 55]], sky: [[128, 184, 220], [128, 184, 220], [127, 183, 219], [125, 181, 218], [122, 178, 216], [117, 172, 211], [109, 163, 205], [98, 152, 197], [86, 140, 189], [72, 125, 181], [58, 113, 171]], blue: [[46, 128, 179], [46, 128, 179], [43, 124, 177], [40, 118, 172], [36, 110, 162], [32, 101, 150], [27, 91, 137], [23, 79, 122], [19, 68, 107], [15, 56, 93], [11, 45, 80]] };
export function bg(kind) { // radial gradient background
  if (LUT[kind]) return once('bg' + kind, () => { const L = LUT[kind], cy = LUT.cy[kind], R = rng(3); return tex(W, PH, (u, v) => { const d = clamp(Math.hypot((u - .5) * W, (v * PH - cy) * .9) / 50, 0, 9.999), i = d | 0, k = d - i, n = R() - .5; const c = [0, 1, 2].map(q => lerp(L[i][q], L[i + 1][q], k)), l = .213 * c[0] + .715 * c[1] + .072 * c[2]; return c.map(q => clamp((l + (q - l) / .89 + n) / 255)); /* the page takes 11% of the colour away again */ }); });
  const c = document.createElement('canvas'); c.width = 360; c.height = 318; const g = c.getContext('2d');
  const G = { red: ['#9b3628', '#7c2519', '#3f100a'], blue: ['#2479b3', '#155c94', '#0a3259'] }[kind] || kind;
  const r = g.createRadialGradient(205, 125, 10, 190, 140, 265); r.addColorStop(0, G[0]); r.addColorStop(.45, G[1]); r.addColorStop(1, G[2]);
  g.fillStyle = r; g.fillRect(0, 0, 360, 318); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
}
export const mat = (o = {}) => new T.MeshPhysicalMaterial({ roughness: .5, ...o });
// shadows that are sharp where a thing touches and soft where it is far from what it shades, as from a wide lamp; radius = width of the lamp / width of the shadow camera
{ const k = 'shadowmap_pars_fragment', c = T.ShaderChunk[k], a = c.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )'), b = c.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )', a);
  T.ShaderChunk[k] = c.slice(0, a) + `#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
      float an = 6.2832 * fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( .06711056, .00583715 ) ) ) ), z0 = shadowCoord.z, sum = 0., cnt = 0., w = 1.2 / shadowMapSize.x;
      for ( int i = 0; i < 7; i ++ ) { float q = sqrt( ( float( i ) + .5 ) / 7. ), g = float( i ) * 2.39996 + an, z = unpackRGBAToDepth( texture2D( shadowMap, shadowCoord.xy + vec2( cos( g ), sin( g ) ) * q * shadowRadius * 1.6 ) ); if ( z < z0 - .0016 - q * shadowRadius * .22 ) { sum += z; cnt += 1.; } }
      float far = cnt > 0. ? ( z0 - sum / cnt ) * 30. : 0., rr = clamp( shadowRadius * far, w, shadowRadius * 2.6 ); shadow = 0.;
      for ( int i = 0; i < 14; i ++ ) { float q = sqrt( ( float( i ) + .5 ) / 14. ), g = float( i ) * 2.39996 + an; shadow += texture2DCompare( shadowMap, shadowCoord.xy + vec2( cos( g ), sin( g ) ) * q * rr, z0 - q * ( rr - w ) * .22 ); }
      shadow /= 14.;
    ` + c.slice(b); }
export function lights(scene, { key = 2.0, sky = 1.6, dir = [-3.4, 6, 8], skyC = 0xffffff, gndC = 0xe0c2b8, keyC = 0xfff4ea, area = 5.5, bias = -.0006, fill = .5, lamp = .06 } = {}) {
  const h = new T.HemisphereLight(skyC, gndC, sky); scene.add(h);
  const l = new T.DirectionalLight(keyC, key); l.position.set(...dir); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: .1, far: 30 }); l.shadow.bias = bias; l.shadow.normalBias = .02; l.shadow.radius = lamp / (2 * area); l.shadow.intensity = .74; scene.add(l, l.target);
  const f2 = new T.DirectionalLight(0xdfe9ff, fill); f2.position.set(5, 1, 5); scene.add(f2);
  return { h, l, f2 };
}
export function cam({ fov = 28, elev = 0, dist, look = [0, 0, 0], az = 0 } = {}) {
  const c = new T.PerspectiveCamera(fov, W / PH, .1, 80); const base = dist ?? (PH / 200) / Math.tan(fov * Math.PI / 360);
  c.aim = (zoom = 1, l = look, e = elev, a = az, roll = 0) => { const d = base / zoom, r = Math.PI / 180; c.position.set(l[0] + d * Math.cos(e * r) * Math.sin(a * r), l[1] + d * Math.sin(e * r), l[2] + d * Math.cos(e * r) * Math.cos(a * r)); c.up.set(Math.sin(roll * r), Math.cos(roll * r), 0); c.lookAt(...l); }; c.aim(); return c;
}
export const mesh = (g, m, { cast = true, recv = true, pos, rot, scale } = {}) => { const o = new T.Mesh(g, m); o.castShadow = cast; o.receiveShadow = recv; if (pos) o.position.set(...pos); if (rot) o.rotation.set(...rot); if (scale) typeof scale === 'number' ? o.scale.setScalar(scale) : o.scale.set(...scale); return o; };
export const curve = pts => new T.CatmullRomCurve3(pts.map(p => p.isVector3 ? p : V(...p)));
export function tube(pts, r, { seg = 60, rad = 12 } = {}) { // r: number or fn(0..1); round closed ends come from r -> 0
  const c = pts.getPoint ? pts : curve(pts), g = new T.TubeGeometry(c, seg, 1, rad, false), p = g.attributes.position, rf = typeof r === 'function' ? r : () => r;
  for (let i = 0, k = 0; i <= seg; i++) { const o = c.getPointAt(i / seg), R = rf(i / seg); for (let j = 0; j <= rad; j++, k++) p.setXYZ(k, o.x + (p.getX(k) - o.x) * R, o.y + (p.getY(k) - o.y) * R, o.z + (p.getZ(k) - o.z) * R); }
  g.computeVertexNormals();
  const n = g.attributes.normal; for (let i = 0; i <= seg; i++) { const a = i * (rad + 1), b = a + rad; const x = n.getX(a) + n.getX(b), y = n.getY(a) + n.getY(b), z = n.getZ(a) + n.getZ(b), l = Math.hypot(x, y, z) || 1; for (const k of [a, b]) n.setXYZ(k, x / l, y / l, z / l); }
  return g;
}
export function lumpy(r = 1, amp = .16, fq = 3.2, seed = 0, det = 5) {
  const g = new T.IcosahedronGeometry(r, det), p = g.attributes.position; const v = V(0, 0);
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); const n = noise(v.x * fq + seed + 9, v.y * fq + 9, v.z * fq + 9); v.multiplyScalar(r * (1 + amp * (Math.abs(n - .5) * 4 - 1))); p.setXYZ(i, v.x, v.y, v.z); }
  // shared normals over split vertices
  const m = new Map(), n = V(0, 0), key = i => `${p.getX(i).toFixed(4)},${p.getY(i).toFixed(4)},${p.getZ(i).toFixed(4)}`; g.computeVertexNormals(); const N = g.attributes.normal;
  for (let i = 0; i < p.count; i++) { const k = key(i); (m.get(k) || m.set(k, V(0, 0)).get(k)).add(n.fromBufferAttribute(N, i)); }
  for (let i = 0; i < p.count; i++) { n.copy(m.get(key(i))).normalize(); N.setXYZ(i, n.x, n.y, n.z); } return g;
}
// a crowd of equal solids; set(i, pos, scale, rot) each frame, scale 0 hides
export class Crowd {
  constructor(geo, material, n, scene) { this.m = new T.InstancedMesh(geo, material, n); this.m.castShadow = this.m.receiveShadow = true; this.m.frustumCulled = false; this.o = new T.Object3D(); this.n = n; scene.add(this.m); }
  set(i, p, s = 1, r = [0, 0, 0]) { const o = this.o; o.position.copy(p); typeof s === 'number' ? o.scale.setScalar(Math.max(s, 1e-5)) : o.scale.set(...s); o.rotation.set(...r); o.updateMatrix(); this.m.setMatrixAt(i, o.matrix); }
  done() { this.m.instanceMatrix.needsUpdate = true; }
}
export const crumple = () => once('crumple', () => tex(512, 256, (u, v) => { const a = Math.abs(fbm(u * 10, v * 5, 3, 2) - .5) * 2.4, b = noise(u * 20, v * 10, 8); return clamp(.65 * a + .35 * b); }, { srgb: false }));
export const germs = (n, sc) => new Crowd(new T.CapsuleGeometry(.08, .15, 6, 16), mat({ color: 0x68da48, roughness: .3, clearcoat: .4, clearcoatRoughness: .25, emissive: 0x3a8626, emissiveIntensity: .32 }), n, sc);
// white blood cell: a crumbly ball, grainy like wet sugar, shadows a cool lilac grey, no drawn patches
const cellGeo = () => once('cell22', () => { const g = new T.IcosahedronGeometry(1, 26), p = g.attributes.position, n = g.attributes.normal, cc = new Float32Array(p.count * 3), W = (x, y, z) => .5 * noise(x * 2.3 + 3, y * 2.3 + 5, z * 2.3 + 9), F = (x, y, z) => { const w = W(x, y, z); return clamp(.42 * ss(.25, .68, noise(x * 2.6 + 7 + w, y * 3 + 7, z * 2.6 + 7 - w)) + .38 * ss(.25, .7, noise(x * 6.5 + 3 + w, y * 7.5 + 5 - w, z * 6.5 + 9)) + .2 * ss(.2, .75, noise(x * 13 + 1, y * 13 + 8, z * 13 + 2))); }, r = (x, y, z) => .178 * (1 + .115 * F(x, y, z) + .05 * (noise(x * 1.9 + 7, y * 1.9 + 2, z * 1.9 + 4) - .5)), a = new T.Vector3(), t1 = new T.Vector3(), t2 = new T.Vector3(), q0 = new T.Vector3(), q1 = new T.Vector3(), q2 = new T.Vector3(), E = .035, on = (o, v) => { o.copy(v).normalize(); return o.multiplyScalar(r(o.x, o.y, o.z)); };
  for (let i = 0; i < p.count; i++) { a.fromBufferAttribute(p, i).normalize(); (Math.abs(a.y) < .8 ? t1.set(0, 1, 0) : t1.set(1, 0, 0)).cross(a).normalize(); t2.copy(a).cross(t1); on(q0, a); on(q1, q1.copy(a).addScaledVector(t1, E)); on(q2, q2.copy(a).addScaledVector(t2, E)); q1.sub(q0); q2.sub(q0); q1.cross(q2).normalize(); if (q1.dot(a) < 0) q1.negate(); const R0 = .178 * (1.0 + .075 * F(a.x, a.y, a.z)); p.setXYZ(i, a.x * R0, a.y * R0, a.z * R0); n.setXYZ(i, q1.x, q1.y, q1.z);
    const w = ss(.12, .55, F(a.x, a.y, a.z)); cc.set([lerp(.6, 1, w), lerp(.65, 1, w), lerp(.76, 1, w)], i * 3); }
  g.setAttribute('color', new T.BufferAttribute(cc, 3)); return g; }); 
export const cells = (n, sc) => new Crowd(cellGeo(), mat({ color: 0xeff8ff, vertexColors: true, roughness: .26, metalness: .15, clearcoat: .6, clearcoatRoughness: .16, emissive: 0x9db0c8, emissiveIntensity: .25 }), n, sc);
export const pus = (n, sc) => new Crowd(new T.SphereGeometry(.1, 24, 18), mat({ color: 0xf2dfa0, roughness: .38, emissive: 0x6b5a28, emissiveIntensity: .25 }), n, sc);

// ---------- sculpting: smooth union of solids -> smooth mesh
export const sd = {
  sph: (c, r) => (x, y, z) => Math.hypot(x - c[0], y - c[1], z - c[2]) - r,
  ell: (c, r, rz = 0) => { const ca = Math.cos(rz), sa = Math.sin(rz); return (x, y, z) => { x -= c[0]; y -= c[1]; z -= c[2]; const X = x * ca + y * sa, Y = -x * sa + y * ca; const k0 = Math.hypot(X / r[0], Y / r[1], z / r[2]), k1 = Math.hypot(X / r[0] ** 2, Y / r[1] ** 2, z / r[2] ** 2); return k1 < 1e-9 ? -Math.min(...r) : k0 * (k0 - 1) / k1; }; },
  cap: (a, b, ra, rb = ra) => { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], L = d[0] ** 2 + d[1] ** 2 + d[2] ** 2; return (x, y, z) => { const px = x - a[0], py = y - a[1], pz = z - a[2], h = clamp((px * d[0] + py * d[1] + pz * d[2]) / L); return Math.hypot(px - d[0] * h, py - d[1] * h, pz - d[2] * h) - lerp(ra, rb, h); }; },
};
export const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * .25; };
export const smax = (a, b, k) => -smin(-a, -b, k);
export function sculpt(fn, [x0, y0, z0], [x1, y1, z1], cell = .06) { // surface nets, vertices then pulled onto the surface
  const nx = Math.ceil((x1 - x0) / cell) + 1, ny = Math.ceil((y1 - y0) / cell) + 1, nz = Math.ceil((z1 - z0) / cell) + 1, F = new Float32Array(nx * ny * nz), id = (i, j, k) => i + nx * (j + ny * k);
  const B = 4, skip = B * cell * 1.8; // coarse blocks far from the surface are filled without sampling
  for (let k = 0; k < nz; k += B) for (let j = 0; j < ny; j += B) for (let i = 0; i < nx; i += B) {
    const c = fn(x0 + (i + 2) * cell, y0 + (j + 2) * cell, z0 + (k + 2) * cell), far = Math.abs(c) > skip * 1.6;
    for (let c2 = k; c2 < Math.min(k + B, nz); c2++) for (let b = j; b < Math.min(j + B, ny); b++) for (let a = i; a < Math.min(i + B, nx); a++) F[id(a, b, c2)] = far ? c : fn(x0 + a * cell, y0 + b * cell, z0 + c2 * cell);
  }
  const vi = new Int32Array(nx * ny * nz).fill(-1), pos = [], idx = [];
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    let m = 0; for (let c = 0; c < 8; c++) if (F[id(i + (c & 1), j + (c >> 1 & 1), k + (c >> 2))] < 0) m |= 1 << c; if (m === 0 || m === 255) continue;
    let sx = 0, sy = 0, sz = 0, n = 0;
    for (let a = 0; a < 8; a++) for (const e of [1, 2, 4]) { const b = a | e; if (b === a) continue; if ((m >> a & 1) === (m >> b & 1)) continue; const fa = F[id(i + (a & 1), j + (a >> 1 & 1), k + (a >> 2))], fb = F[id(i + (b & 1), j + (b >> 1 & 1), k + (b >> 2))], h = fa / (fa - fb); sx += (a & 1) + (e === 1 ? h : 0); sy += (a >> 1 & 1) + (e === 2 ? h : 0); sz += (a >> 2) + (e === 4 ? h : 0); n++; }
    vi[id(i, j, k)] = pos.length / 3; pos.push(x0 + (i + sx / n) * cell, y0 + (j + sy / n) * cell, z0 + (k + sz / n) * cell);
  }
  const quad = (a, b, c, d, flip) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; flip ? idx.push(a, c, b, a, d, c) : idx.push(a, b, c, a, c, d); };
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const s = F[id(i, j, k)] < 0;
    if (s !== F[id(i + 1, j, k)] < 0) quad(vi[id(i, j - 1, k - 1)], vi[id(i, j, k - 1)], vi[id(i, j, k)], vi[id(i, j - 1, k)], !s);
    if (s !== F[id(i, j + 1, k)] < 0) quad(vi[id(i - 1, j, k - 1)], vi[id(i - 1, j, k)], vi[id(i, j, k)], vi[id(i, j, k - 1)], !s);
    if (s !== F[id(i, j, k + 1)] < 0) quad(vi[id(i - 1, j - 1, k)], vi[id(i, j - 1, k)], vi[id(i, j, k)], vi[id(i - 1, j, k)], !s);
  }
  const N = new Float32Array(pos.length), uv = new Float32Array(pos.length / 3 * 2), e = cell * .5;
  for (let q = 0; q < pos.length; q += 3) {
    let [x, y, z] = [pos[q], pos[q + 1], pos[q + 2]], g;
    for (let it = 0; it < 3; it++) { g = [fn(x + e, y, z) - fn(x - e, y, z), fn(x, y + e, z) - fn(x, y - e, z), fn(x, y, z + e) - fn(x, y, z - e)]; const l = Math.hypot(...g) || 1; g = g.map(v => v / l); if (it < 2) { const d = clamp(fn(x, y, z), -cell, cell) * .8; x -= g[0] * d; y -= g[1] * d; z -= g[2] * d; } }
    pos[q] = x; pos[q + 1] = y; pos[q + 2] = z; N.set(g, q); uv[q / 3 * 2] = (x + z * .5) * .22; uv[q / 3 * 2 + 1] = (y + z * .5) * .22;
  }
  const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('normal', new T.BufferAttribute(N, 3)); geo.setAttribute('uv', new T.BufferAttribute(uv, 2)); geo.setIndex(idx); return geo;
}
export function paint(geo, fn) { // vertex colours: fn(x,y,z,nx,ny,nz) -> THREE.Color
  const p = geo.attributes.position, n = geo.attributes.normal; let c = geo.attributes.color; if (!c) { c = new T.BufferAttribute(new Float32Array(p.count * 3), 3); geo.setAttribute('color', c); }
  for (let i = 0; i < p.count; i++) { const q = fn(p.getX(i), p.getY(i), p.getZ(i), n.getX(i), n.getY(i), n.getZ(i)); c.setXYZ(i, q.r, q.g, q.b); } c.needsUpdate = true;
}
// moving a finished mesh: fn(x,y,z,out) writes the new place; the rest position is kept
export function warp(geo, fn, normals = true) {
  const p = geo.attributes.position; geo.userData.rest ??= p.array.slice(); const r = geo.userData.rest, o = [0, 0, 0];
  for (let i = 0; i < p.count; i++) { o[0] = r[i * 3]; o[1] = r[i * 3 + 1]; o[2] = r[i * 3 + 2]; fn(o[0], o[1], o[2], o); p.setXYZ(i, ...o); } p.needsUpdate = true; if (normals) geo.computeVertexNormals();
}
export const SKIN = 0xecb797;
export const skinMat = (o = {}) => mat({ vertexColors: true, roughness: .46, bumpMap: skinBump(), bumpScale: 1.2, clearcoat: .12, clearcoatRoughness: .5, ...o });
