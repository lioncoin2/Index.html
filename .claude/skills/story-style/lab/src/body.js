// Real body parts for the outside view, cut out of a CC0 human body (src/body/*.js, made by tools/bodypart.py): hand arm head back leg foot.
// new Body(scene, 'foot', { at: [x, y, z], dir: [x, y, z] }): `at` is a place near the skin, `dir` the side it is seen from. The nearest point of the skin becomes the SPOT: it is turned to
// face the camera and moved to the origin, so every film works in the same axes: x right, y up, z out of the skin. 1 unit = 100 px as everywhere.
import { T, V, C, lerp, ss, clamp, fbm, once, mesh, skinMat } from './kit.js';
import { subdiv } from './foot.js';
const S1 = C(0xf0bd9d), S2 = C(0xe39a80), S3 = C(0xf6d0b4), HOT = C(0xc62a22);
export class Body {
  constructor(scene, part, { at = [0, 0, 9], dir = [0, 0, 1], up = [0, 1, 0], scale = 1, rings = 3, near = 3, relief = [] } = {}) { this.ready = (async () => {
    const { P, Q } = await import(`./body/${part}.js`); let [p, q] = [P, Q]; for (let i = 0; i < rings; i++) [p, q] = subdiv(p, q);
    const n = p.length / 3, g = this.g = new T.BufferGeometry(), id = new Uint32Array(q.length / 4 * 6); for (let i = 0, k = 0; i < q.length; i += 4) { id[k++] = q[i]; id[k++] = q[i + 1]; id[k++] = q[i + 2]; id[k++] = q[i]; id[k++] = q[i + 2]; id[k++] = q[i + 3]; }
    g.setIndex(new T.BufferAttribute(id, 1)); g.setAttribute('position', new T.BufferAttribute(new Float32Array(p), 3)); g.computeVertexNormals();
    // the spot: the skin point nearest to `at` that looks towards `dir`
    const d = V(...dir).normalize(), N = g.attributes.normal; let best = 1e9, s = 0; for (let i = 0; i < n; i++) { const w = N.getX(i) * d.x + N.getY(i) * d.y + N.getZ(i) * d.z; if (w < .35) continue; const e = Math.hypot(p[i * 3] - at[0], p[i * 3 + 1] - at[1], p[i * 3 + 2] - at[2]) + (1 - w); if (e < best) { best = e; s = i; } }
    const o = V(p[s * 3], p[s * 3 + 1], p[s * 3 + 2]), z = d, x = V(...up).cross(z).normalize(), y = z.clone().cross(x); const R = this.rest = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const a = V(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]).sub(o); R[i * 3] = a.dot(x) * scale; R[i * 3 + 1] = a.dot(y) * scale; R[i * 3 + 2] = a.dot(z) * scale; }
    g.attributes.position.array.set(R); g.computeVertexNormals();
    // bones, tendons and creases that the plain body lacks: { x, y, wx, wy, deg, h } in film units round the spot, pushed out along the skin; kind 'lines': n fine creases
    if (relief.length) { const N0 = g.attributes.normal.array.slice(); for (let i = 0; i < n; i++) { const k = i * 3; if (N0[k + 2] < .05) continue; let h = 0; for (const r of relief) { const a = (r.deg ?? 0) * Math.PI / 180, dx = R[k] - r.x, dy = R[k + 1] - r.y, u = dx * Math.cos(a) + dy * Math.sin(a), v = -dx * Math.sin(a) + dy * Math.cos(a), e = Math.exp(-((u / r.wx) ** 2) - (v / r.wy) ** 2); h += r.lines ? -r.h * e * Math.pow(.5 + .5 * Math.cos(v / r.wy * Math.PI * r.lines + 1.6 * Math.sin(u * 2.3 + r.x)), 7) : r.h * e; } h *= ss(.05, .35, N0[k + 2]); for (let j = 0; j < 3; j++) R[k + j] += N0[k + j] * h; } g.attributes.position.array.set(R); g.computeVertexNormals(); }
    this.n = V(N.getX(s), N.getY(s), N.getZ(s)); const M = g.attributes.normal, base = this.base = new Float32Array(n * 3), uv = new Float32Array(n * 2), c = new T.Color();
    for (let i = 0; i < n; i++) { const a = R[i * 3], b = R[i * 3 + 1], e = R[i * 3 + 2], X = a / scale, Y = b / scale, Z = e / scale; c.copy(S1).multiplyScalar(.92 + .16 * fbm(X * 1.1 + 9, Y * 1.1 + 9, Z * 1.1 + 9, 3)); c.lerp(S2, .4 * clamp(fbm(X * .8 + 5, Y * .8 + 3, Z * .8, 3) * 2 - .6)); c.lerp(S3, .3 * ss(.3, 1, M.getY(i))); base.set([c.r, c.g, c.b], i * 3); const w = Math.abs(M.getZ(i)); uv[i * 2] = (w > .5 ? a : a + e) * .3; uv[i * 2 + 1] = (b + (w > .5 ? 0 : e * .3)) * .3; }
    g.setAttribute('uv', new T.BufferAttribute(uv, 2)); g.setAttribute('color', new T.BufferAttribute(base.slice(), 3)); this.skin = mesh(g, skinMat({ bumpScale: .7, roughness: .42, clearcoat: .8, clearcoatRoughness: .26 })); this.skin.frustumCulled = false; scene.add(this.skin);
    this.idx = []; for (let i = 0; i < n; i++) if (Math.hypot(R[i * 3], R[i * 3 + 1], R[i * 3 + 2]) < near) this.idx.push(i); this.key = ''; return this; })(); }
  // bump(x, y): lift out of the skin; red(x, y): 0..1; paint(x, y, color): free. Only the skin near the spot is touched; key: same key = nothing to do
  update({ bump, red, paint } = {}, key = Math.random()) { if (key === this.key) return; this.key = key; const r = this.rest, p = this.g.attributes.position.array, c = this.g.attributes.color.array, q = new T.Color(), n = this.n;
    for (const i of this.idx) { const k = i * 3, x = r[k], y = r[k + 1], w = ss(2.2, .8, Math.abs(r[k + 2])), h = bump ? bump(x, y) * w : 0; p[k] = x; p[k + 1] = y; p[k + 2] = r[k + 2] + h; q.setRGB(this.base[k], this.base[k + 1], this.base[k + 2]); if (red) q.lerp(HOT, clamp(red(x, y) * w, 0, .92)); if (paint) paint(x, y, q); c[k] = q.r; c[k + 1] = q.g; c[k + 2] = q.b; }
    this.g.attributes.position.needsUpdate = this.g.attributes.color.needsUpdate = true; this.g.computeVertexNormals(); }
}
