// v4: grey hair plucked again and again (bad) against cut (good)
import { T, V, C, rng, lerp, ss, lin, clamp, keys, inC, outC, bg, lights, cam, mat, mesh, tube, cells, noise, fbm, skinMat, SKIN, streakBump, once } from './kit.js';
import { Section, hairGeo, barkMat, sleeveGeo, sleeveMat } from './section.js';
import { scissors, tweezers } from './tools.js';

const whiteMat = () => mat({ color: 0xe9ebee, roughness: .4, clearcoat: .3, emissive: 0x8899aa, emissiveIntensity: .08 });
const ROLL = t => keys(t, 2.7, -1.3, 9, 0, 15.5, .8);
function inside(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene);
  const camera = cam({ elev: 15 }), S = new Section(scene, { y0: .26, yv: -2.3, seed: 4 }), X = -.02, bot = -1.82, sm = sleeveMat(), bm = barkMat();
  const roots = [V(-2.93, -1.95, .08), V(2.92, -2.1, .08)], tips = [V(-3.12, 4.2, .1), V(3.18, 4.2, .1)], R = rng(5);
  const dots = new T.Group(); scene.add(dots);
  roots.forEach((a, i) => { const b = tips[i], sp = (.26 - a.y) / (b.y - a.y), pt = k => a.clone().lerp(b, k); scene.add(mesh(hairGeo([0, .33, .66, 1].map(pt), { split: sp }), bm), mesh(sleeveGeo([a.clone().add(V(0, -.17, .05)), pt(sp * .5).add(V(0, 0, .05)), pt(sp).add(V(0, 0, .05))]), sm, { cast: false }));
    const dm = mat({ color: 0x5a2a24, roughness: .35, clearcoat: .5 }); for (let k = 0; k < 80; k++) { const q = k < 30 ? .01 + R() * .16 : R(), p = pt(q * sp * .95), s = (.012 + R() * .018) * (q < .18 ? 1.3 : 1); dots.add(mesh(new T.SphereGeometry(s, 10, 8), dm, { pos: [p.x + (R() - .5) * (q < .17 ? .2 : .1), p.y + R() * .07, .2 + R() * .06] })); } });
  const SL = mesh(sleeveGeo([V(X, bot - .17, .14), V(X, -.8, .14), V(X, .42, .14)], { r: .19, flare: 1.05 }), sm, { cast: false }); scene.add(SL);
  // the white hair is one unit-long tube with its own bulb; length and thickness change
  const full = 6.1, wm = whiteMat(), hairOf = r => mesh(hairGeo([V(X, bot, .1), V(X, bot + 2, .1), V(X, bot + 4, .1), V(X, bot + full, .1)], { r, dark: 0xffffff, inside: 0xf6efec, split: .33, bulb: 1.8, bulbLen: .2 }), mat({ vertexColors: true, color: 0xeceef1, roughness: .4, clearcoat: .3 }));
  const clipP = new T.Plane(V(0, -1, 0), 9); // the cut or growing end
  const set = (o, len) => { o.material.clippingPlanes = [clipP]; clipP.constant = bot + len; };
  const tipBall = mesh(new T.SphereGeometry(1, 16, 10, 0, 6.3, 0, 1.6), wm); scene.add(tipBall);
  const zoom = t => keys(t, 2.7, 1, 6, 1.02, 9, 1.07, 12.5, 1.16, 16.6, 1.2);
  if (bad) {
    const H = [.1, .078, .052].map(hairOf); H.forEach(h => scene.add(h)); const rr = [.1, .078, .052];
    const tw = tweezers({ len: 5, w: .3, open: .05, color: 0xa9bec6, z: .3, end: 1.9, inn: .35 }); scene.add(tw);
    const plug = mesh(tube([V(X, bot - .05, .16), V(X, -1.5, .16), V(X, -1, .16), V(X, .3, .16)], u => .15 * (1 + .35 * Math.exp(-(((u - .12) / .12) ** 2)) + .55 * ss(.93, 1, u)) * Math.sqrt(clamp(u / .05 + .12)), { rad: 24, seg: 80 }), mat({ color: 0xb8232a, roughness: .4, clearcoat: .4 })); scene.add(plug); const lid = mesh(new T.SphereGeometry(.235, 32, 16), mat({ color: 0xb8262b, roughness: .4, clearcoat: .3 }), { pos: [X, .34, .16], scale: [1, .16, 1] }); plug.add(lid);
    const M = 20, K = cells(M, scene), W = (px, py, z) => V(X + (px - 240) / 76, -2.3 + (372 - py) / 75, z), SLOTS = [[285, 152], [295, 180], [332, 200], [287, 218], [329, 258], [285, 292], [264, 294], [298, 347], [256, 352], [217, 328], [240, 200], [225, 180], [208, 200], [202, 212], [188, 262], [180, 235], [195, 255], [213, 190], [190, 246], [234, 190]];
    // cells come out of the vessel one after the other, from left to right, and climb to the wound; the first ones end on the right side
    const kk = SLOTS.map((q, i) => { const g = [0, .9, 2.6, 3, 3.3, 5.8, 6.4, 8, 8.4, 8.9, 10.8, 11.2, 11.5, 13.2, 13.6, 14, 16.2, 16.6, 18.2, 19][i], e = lerp(28, 470, g / 19) + (R() - .5) * 18, up = (R() - .5) * 34, first = i < 7, z = .5 + R() * .25, j = () => (R() - .5) * 26; return { t0: 10.3 + g * .098, path: new T.CatmullRomCurve3(first ? [W(e, 374, .15), W(e + 25, 345 + up * .7, .4), W(150 + i * 9 + j(), 295 + up, .55), W(236 + j() * 1.6, 262 - i * 6 + j(), .7), W(...q, z)] : [W(e, 374, .15), W(e - 12, 350 + up * .6, .4), W(lerp(e, 270, .55) + j() * 1.6, 318 + up, .55), W(250 + j(), 282 + j(), .7), W(...q, z)]), d: first ? 1.95 : 1.55, rot: [R() * 6, R() * 6, R() * 6], s: .84 + R() * .1, out: first ? 14.15 + R() * .4 : 14.7 + R() * .5 }; });
    const NF = 84, fib = new T.InstancedMesh(tube([V(0, -.3, 0), V(.05, -.1, .02), V(.055, .1, 0), V(-.01, .3, .01)], u => .023 * Math.sqrt(Math.sin(Math.PI * clamp(u * .94 + .03))), { seg: 14, rad: 8 }), mat({ color: 0xffffff, roughness: .6 }), NF); fib.castShadow = fib.receiveShadow = true; fib.frustumCulled = false; scene.add(fib); for (let i = 0; i < NF; i++) fib.setColorAt(i, R() < .33 ? C(0xb99a94) : C(0xf4e3cf).lerp(C(0xe9b5a6), R() ** 2)); const o = new T.Object3D(), F = Array.from({ length: NF }, () => ({ p: V(X + (R() + R() - 1) * .52, lerp(-1.85, .1, R()), .05 + R() * .16), r: R() * 6.28, y: R() * .8 - .4, t0: 12.2 + R() * 2, s: .7 + R() * .8 }));
    const pl = [4.74, 8.3, 10.72], grow0 = [0, 5.15, 8.45];
    return { scene, camera, update(t) {
      camera.aim(zoom(t), [lerp(0, -.06, ss(4, 13, t)), 0, 0], 15, 0, ROLL(t));
      const c = t < pl[0] ? 0 : t < pl[1] ? 1 : t < pl[2] ? 2 : 3; const near = pl[Math.min(c, 2)], strain = c < 3 ? (c === 2 ? ss(near - .45, near - .1, t) : ss(near - 1.0, near - .12, t)) : 0, out = c < 3 ? inC(lin(near - .28, near, t)) : 0, lift = strain * .42 + out * 6;
      const len = c === 0 ? full : c === 1 ? keys(t, grow0[1], .04, grow0[1] + 1.75, full * .76, grow0[1] + 2.05, full) : c === 2 ? full * lerp(.007, 1, lin(8.45, 9.66, t) ** 1.9) : 0;
      H.forEach((h, i) => { h.visible = i === c && len > .05; h.position.y = lift; }); if (c < 3) { set(H[c], len + lift); tipBall.visible = len > .3 && len < full; tipBall.scale.setScalar(rr[c]); tipBall.position.set(X, bot + len + lift - .01, .1); } else tipBall.visible = false;
      const tin = c < 3 ? (c === 2 ? ss(near - .95, near - .5, t) : ss(near - 1.25, near - .75, t)) : 0; tw.visible = c < 3 && (c === 0 || tin > 0); tw.userData.pose(V(X + (c === 0 ? 0 : (1 - tin) * 2.4), 1.72 + lift + (c === 0 ? 0 : (1 - tin) * 2.4), .15), 56, .02 + (1 - (c === 0 ? 1 : tin)) * .05);
      const hump = strain * (1 - ss(near, near + .3, t)) * [.2, .32, .5, 0][c], red = [.06, .22, .5][Math.min(c, 2)] * 1, sw = ss(8.8, 11.0, t) * (1 - ss(13.0, 14.8, t));
      const scar = ss(12.6, 15, t), R0 = keys(t, 4, 0, 5, .16, 8, .3, 9, .6, 10.5, .95, 11.4, 1.35, 12.6, 1.25, 13.4, .85, 14.9, 0);
      S.update({ bump: (x, z) => { const d = x - X; return hump * Math.exp(-(d * d) / .16 - z * z * 1.1) + sw * .36 * Math.exp(-(d * d) / 1.5 - z * z * .5); }, red: (x, y) => { const d = x - X; return 1.25 * R0 * Math.exp(-(d * d) / (1.5 + .9 * R0) - ((y + .75) ** 2) / 2.3); }, tint: (x, y, col) => { const d = x - X; col.lerp(C1, .8 * scar * Math.exp(-(d * d) / .34) * (1 - ss(-1.7, -2.1, y))); }, topTint: (x, z, col) => col.lerp(C3, .85 * sw * (1 - scar) * Math.exp(-(((x - X) / .85) ** 4))).lerp(C2, .8 * scar * Math.exp(-((x - X) ** 2) / .4)) });
      const p1 = [[4.5, 4.7, 5.0, 5.4], [8.08, 8.26, 8.5, 8.8], [10.64, 10.85, 11.75, 12.8]].map(k => ss(k[0], k[1], t) * (1 - ss(k[2], k[3], t))); const pi = p1.indexOf(Math.max(...p1)), pv = p1[pi]; plug.visible = pv > .02; const pw = pi === 2 ? 1.35 : 1; plug.scale.set(pv * pw, 1 + sw * .06, pv * pw); plug.position.x = X * (1 - pv * pw); plug.position.y = sw * .1 + (pi === 2 ? .34 * pv : .12 * pv);
      const sl = 1 + ss(8.5, 9.2, t) * .35 + sw * .25; SL.visible = scar < .6; SL.scale.x = sl; SL.position.x = X * (1 - sl); SL.position.z = sw * .06; SL.position.y = strain * .06;
      kk.forEach((q, i) => { const k = lin(q.t0, q.t0 + q.d, t); if (k <= 0) return K.set(i, V(0, -20), 0); const p = q.path.getPoint(lerp(k, ss(0, 1, k), .5)); p.x += .02 * Math.sin(t * 3 + i * 1.7); p.y += .015 * Math.cos(t * 2.6 + i); K.set(i, p, q.s * ss(0, .22, k) * (1 - ss(q.out, q.out + .6, t)), [q.rot[0] + t * .4, q.rot[1] + k * 4, q.rot[2]]); }); K.done();
      F.forEach((q, i) => { const k = ss(q.t0, q.t0 + .8, t); o.position.copy(q.p); o.rotation.set(0, q.y, q.r); o.scale.set(Math.max(k, 1e-4), q.s * Math.max(k, 1e-4), Math.max(k, 1e-4)); o.updateMatrix(); fib.setMatrixAt(i, o.matrix); }); fib.instanceMatrix.needsUpdate = true;
    } };
  }
  const h = hairOf(.092); h.material.color.set(0xf4f9fc); h.material.emissive.set(0x8fa6b4); h.material.emissiveIntensity = .12; scene.add(h); const sc = scissors({ color: 0xc3d0d1, ball: .13, w: .4, cut: 1.2, th: .12, pivot: false }); scene.add(sc);
  const cuts = [3.9, 8.05, 10.5], cl = 3.4, piece = mesh(tube([V(0, 0, .1), V(0, 3, .1)], .095, { rad: 14 }), wm); scene.add(piece);
  return { scene, camera, update(t) {
    camera.aim(zoom(t), [lerp(0, -.06, ss(4, 13, t)), 0, 0], 15, 0, ROLL(t)); S.update({});
    let len = full, last = -9, next = 99; for (const q of cuts) if (t >= q) last = q; else { next = q; break; }
    if (last > 0) len = keys(t, last + .4, cl, last + 2.2, cl + 1.4, last + 3, full); set(h, len); tipBall.visible = len < full; tipBall.scale.setScalar(.092); tipBall.position.set(X, bot + len - .01, .1);
    const k = t - last; piece.visible = last > 0 && k < .5; piece.position.set(X + k * .6, bot + cl + k * 5, .02); piece.rotation.z = -k * .5;
    const n = next < 99 ? ss(next - 1.05, next - .6, t) : 0, away = last > 0 ? ss(last + .2, last + .6, t) : 1, on = Math.max(n, 1 - away), dist = Math.min(Math.abs(t - next), Math.abs(t - last)); sc.visible = on > .01; sc.userData.pose(V(X - .6 + (1 - on) * 4.6, bot + cl + (1 - on) * 2.6, .5), 33, lerp(1.2, 14, clamp(dist / .3)));
  } };
}
const C3 = C(0xe08e88), C1 = C(0xf6e6dc), C2 = C(0xfffaf2);

// ---------- outside: top of the head with a parting
const hy = (x, z) => 0.74 - .142 * x * x + .0011 * x * x * x * x - .125 * z * z - .17 * Math.exp(-x * x / .3) * ss(3.4, -2.5, z) - .03 * Math.exp(-x * x / .02), MID = 1.28;
function strands(bald) {
  const R = rng(31), N = 1500, S = 16, Q = 4, pos = new Float32Array(2 * N * (S + 1) * (Q + 1) * 3), col = new Float32Array(pos.length), idx = [], c = new T.Color(), A = C(0x080605), B = C(0x2c1f14), BL = C(0x1c2a33), G = C(0x8b9197); let v = 0;
  for (let i = 0; i < N; i++) { const s = i % 2 ? 1 : -1, z0 = lerp(-3.4, 3.0, (i + R()) / N) + (R() - .5) * .08, jag = .1 + Math.pow(R(), 2.4) * .3, dz = z0 - MID, hr = R(), hole = bald && Math.abs(dz) < .56 ? Math.sqrt(1 - (dz / .56) ** 2) * (.5 + hr * .52) : 0, x0 = Math.max(jag, hole), L0 = 5.4, r = .018 + R() * .017, gx = .5 + Math.pow(R(), .9) * 2.2, gray = Math.abs(dz) < .5 + (R() - .5) * .42 && R() < .85, wig = R() * 6, lift = R() * .035 + (gray ? .022 : 0), shade = R(), sweep = .05 + R() * .03;
    for (let two = 0; two < 2; two++) for (let k = 0; k <= S; k++) { const u = k / S, gr = two === 1, L = gr ? Math.max(gx + 1.35, x0 + .4) : L0, x = s * (x0 + (L - x0) * Math.pow(u, 1.35)), a = Math.abs(x), z = z0 + (z0 - .6) * .045 * a - .052 * a * a + .04 * Math.sin(a * 1.4 + wig), y = hy(x, z) + .02 + (gr ? lift : lift * .3) * ss(0, .1, u); const taper = gr ? (gray ? r * (u < .04 ? .5 : 1) * Math.sqrt(clamp((1 - u) / .6)) : 0) : r * (u < .04 ? .5 : 1);
      c.copy(A).lerp(shade > .86 ? BL : B, shade * shade * .85); if (gr) c.copy(G); c.multiplyScalar(.85 + .3 * shade);
      for (let q = 0; q <= Q; q++, v++) { const w = q / Q * 6.2832; pos[v * 3] = x; pos[v * 3 + 1] = y + Math.cos(w) * taper; pos[v * 3 + 2] = z + Math.sin(w) * taper; col.set([c.r, c.g, c.b], v * 3); if (k < S && q < Q) { const b = v + Q + 1; s > 0 ? idx.push(v, v + 1, b, b, v + 1, b + 1) : idx.push(v, b, v + 1, b, b + 1, v + 1); } } } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('color', new T.BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
function outside(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene, { area: 6, dir: [-3, 7, 6], key: 2.3, sky: 1.35 }); const camera = cam({ fov: 28 });
  const under = new T.PlaneGeometry(13, 6.75, 160, 90); under.rotateX(-Math.PI / 2); const up = under.attributes.position; for (let i = 0; i < up.count; i++) { const z = up.getZ(i) - .02; up.setXYZ(i, up.getX(i), hy(up.getX(i), z) - .012, z); } under.computeVertexNormals(); const uc = new T.Color(), HOT2 = C(0xe9a08c), HOT3 = C(0xcf6f5c), K1 = C(0x1a1410), K2 = C(0xe9b9a3);
  const paintU = b => { const c = under.attributes.color ??= new T.BufferAttribute(new Float32Array(up.count * 3), 3); for (let i = 0; i < up.count; i++) { const x = up.getX(i), z = up.getZ(i), a = Math.abs(x), d = Math.hypot(x, (z - MID) * 1.3); uc.copy(K2).lerp(K1, ss(.3, .55, a) * (1 - ss(2.75, 2.95, z)) * (1 - b * (1 - ss(.72, 1.0, d)))); uc.lerp(HOT3, b * .5 * Math.exp(-d * d / .12)); uc.lerp(HOT2, b * .7 * (1 - ss(.45, 1.0, d + .5 * (noise(x * 7, z * 7) - .5) + .22 * (noise(x * 19, z * 15) - .5)))); c.setXYZ(i, uc.r, uc.g, uc.b); } c.needsUpdate = true; }; scene.add(mesh(under, skinMat({ side: T.DoubleSide })));
  const fg = new T.PlaneGeometry(13, 3.4, 120, 40); fg.rotateX(-Math.PI / 2); const fp = fg.attributes.position, fc = new Float32Array(fp.count * 3); for (let i = 0; i < fp.count; i++) { const x = fp.getX(i), z = fp.getZ(i) + 4.3; const h = .74 - .166 * x * x + .0011 * x * x * x * x - .125 * z * z - .05; fp.setXYZ(i, x, h, z); uc.copy(K2).multiplyScalar(1.02); fc.set([uc.r, uc.g, uc.b], i * 3); } fg.setAttribute('color', new T.BufferAttribute(fc, 3)); fg.computeVertexNormals(); scene.add(mesh(fg, skinMat()));
  const g0 = strands(false), g1 = bad ? strands(true) : null, a0 = g0.attributes.position.array.slice(), a1 = g1 && g1.attributes.position.array, hair = mesh(g0, mat({ vertexColors: true, roughness: .5, specularIntensity: .4 })); scene.add(hair);
  const base = V(-.1, hy(.1, MID) + .02, MID), wpts = [V(0, 0, 0), V(.02, .75, 0), V(.03, 1.5, 0), V(-.09, 2.3, 0), V(-.03, 3.1, 0), V(.09, 3.95, 0)], wg = tube(wpts, u => .044 * (u > .98 ? .8 : 1), { seg: 70, rad: 10 }), white = new T.Group(), wm = whiteMat(), gm = whiteMat(), gp = new T.Plane(V(0, -1, 0), 99); gm.clippingPlanes = [gp]; white.add(mesh(wg, gm)); white.add(mesh(new T.SphereGeometry(.1, 14, 10), mat({ color: 0xf2e2d2 }), { scale: [1, 1.5, 1] })); scene.add(white); const stub = mesh(tube([V(0, 0, 0), V(.02, .42, 0)], .05, { rad: 10, seg: 6 }), wm, { pos: base.toArray() }); scene.add(stub);
  const tool = bad ? tweezers({ len: 7, w: .32, open: .015, color: 0x7d9fae, z: .24, end: 2.8, inn: .3 }) : scissors({ len: 7, color: 0x5d676c, ball: .08, tipC: 0x6d787d, w: .3, cut: 2.15 }); tool.traverse(q => q.castShadow = false); scene.add(tool); let lb = -1;
  return { scene, camera, update(t0) { const t = t0 > 12 ? t0 - 24 : t0;
    camera.aim(keys(t, -7.4, 1, -1, .98, 1.2, 1, 2.7, 1.04), [keys(t, -7.4, .1, 0, .25, 2.7, .2), keys(t, -7.4, .1, -2, .7, 0, .95, 1.4, 1.14, 2.7, 1.44), .5], keys(t, -7.4, 42, -2, 41, 0, 38), keys(t, -7.4, -20, -5.2, -5, -2.3, 9, 0, 11, 2.7, 15), 0);
    const b = bad ? 1 - ss(-2.6, -1.7, t) : 0; if (b !== lb) { paintU(b); if (bad) { const p = g0.attributes.position; for (let i = 0; i < p.array.length; i++) p.array[i] = a0[i] + (a1[i] - a0[i]) * b; p.needsUpdate = true; } lb = b; }
    if (t > 0 && bad) b;
    if (bad) { const g = ss(-2.3, -1.95, t), k = lin(1.68, 2.2, t); white.children[1].visible = t < 0 ? false : k > 0; const e = k * k, come = 1 - ss(-1.75, -.55, t); white.visible = t > -2.3 && t < 2.5; gp.constant = t < -1.92 ? base.y + g * 3.8 : 99; const st = .1 * ss(.6, 1.7, t); white.position.copy(base).add(V(e * .5, st + e * 5.5, 0)); stub.visible = false; tool.visible = t > -1.7 && t < 2.5; tool.userData.pose(base.clone().add(V(.02 + e * .5 + come * 4, 1.4 + st + e * 5.5 + come * 2.4, .1)), 32, come * .05); }
    else { const cut = 1.45, k = clamp(t - cut, 0, 2); white.visible = t < 0 || t < 2.05; white.position.copy(base).add(V(-k * 2.2 * (k > 0), .42 * (k > 0) + k * 1.2 - k * k * 3, k * .6)); white.rotation.z = k * 1.5; white.children[1].visible = false; white.scale.y = k > 0 ? .88 : 1; stub.visible = t >= cut; const come = 1 - ss(-1.65, -.7, t), go = ss(2.0, 2.75, t); tool.visible = t > -1.65; tool.userData.pose(base.clone().add(V(.4 + come * 4 + go * 4.2, 1.3 + come * 1.4 + go * 2.2, .85)), 33, t < 0 ? 16 : keys(t, 0, 16, 1.15, 16, cut, 1, 1.8, 3, 2.3, 11)); }
  } };
}
export default { dur: 24, acts: [{ from: 0, to: 2.7, share: 'out', build: outside }, { from: 2.7, to: 16.6, build: inside }, { from: 16.6, to: 24, share: 'out', build: outside }] };
