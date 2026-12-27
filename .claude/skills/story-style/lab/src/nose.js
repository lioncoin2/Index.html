// Nose seen from below on a face patch (v2 outside)
import { T, V, C, rng, lerp, ss, lin, clamp, keys, bg, lights, cam, mat, mesh, tube, sd, smin, smax, sculpt, paint, skinMat, SKIN, fbm, once } from './kit.js';
import { scissors, tweezers } from './tools.js';
export const faceSdf = (up = 0, lip = 0) => { // up: mouth raised by this much
  const m = f => (x, y, z) => f(Math.abs(x), y, z);
  const skull = sd.ell([0, 1.2, -3.9], [4.7, 7.8, 4.25]), cheek = m(sd.sph(up ? [3.05, .3, -1.35] : [2.9, .05, -1.5], up ? 1.75 : 1.5)), muz = sd.ell([0, -2.4, -.95], [2.7, 1.9, 1.35]), brow = sd.cap([-2.4, 4.6, -2.9], [2.4, 4.6, -2.9], 1.5);
  const bridge = sd.cap([0, 4.8, .1], [0, 1.1, 1.05], .8, .95), tip = sd.ell([0, .62, 1.45], [1.46, 1.28, 1.26]), wing = m(sd.ell([1.26, -.22, .8], [.8, .98, 1.0], .12)), colu = sd.cap([0, .1, 1.5], [0, -.78, 1.0], .56, .5);
  const hole = m(sd.cap([.84, -1.35, 1.3], [.68, .62, 1.0], .52, .4)), lipU = up ? m(sd.ell([.75, -3.75 + up + lip, .3], [1.25, .42, .5], -.08)) : sd.ell([0, -3.75 + lip, .2], [2.0, .44, .5]), lipL = sd.ell([0, -4.6 + up + lip, up ? .2 : .1], [1.6, .48, .55]);
  const all = (x, y, z) => { let d = smin(skull(x, y, z), cheek(x, y, z), 1.6); d = smin(d, muz(x, y, z), 1.6); d = smin(d, brow(x, y, z), 1.4); let n = smin(tip(x, y, z), bridge(x, y, z), .75); n = smin(n, wing(x, y, z), .66); n = smin(n, colu(x, y, z), .55); d = smin(d, n, .5); d = smax(d, -hole(x, y, z), .22); const lk = up ? .2 : .25; d = smin(d, lipU(x, y, z), lk); return smin(d, lipL(x, y, z), lk); };
  return all;
};
const faceGeo = () => once('faceGeo7', () => { const f = faceSdf(0, .12), q = x => { const a = Math.abs(x); return a < 2 ? x : Math.sign(x) * (2 + (a - 2) * .62); }; return sculpt((x, y, z) => f(q(x), y, z), [-6.4, -4.6, -4.4], [6.4, 6.2, 3], .09); });
const LIP = C(0xc9605f), NOSE = C(0xd5836a), BASE = C(0xeab898), HOTC = C(0xd23a30), IN = C(0x6e3a30);
export const faceTone = (x, y, z, c, up = 0) => { c.copy(BASE).multiplyScalar(.86 + .27 * fbm(x * 1.7, y * 1.7, z * 1.7, 4)); c.lerp(NOSE, .74 * ss(.9, 2.2, z) * ss(-1.6, -.3, y) * (1 - ss(1.7, 3.2, y))); const q = Math.hypot((Math.abs(x) - .7) / .75, (y + .3) / .6, (z - .7) / .8); c.lerp(IN, .85 * (1 - ss(.45, .95, q)) * (1 - ss(.75, 1.25, z)) * ss(-1.2, -.5, y)); const l = Math.min(Math.hypot((Math.abs(x) - .72) / 1.3, (y + 3.73 - up) / .42), Math.hypot(x / 1.65, (y + 4.6 - up) / .45)); c.lerp(LIP, .85 * (1 - ss(.86, .97, l)) * ss(.2, .45, z)); return c; };
export function noseAct(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene, { dir: [2.4, 6, 8], area: 6.5, key: 2.75, sky: .86, fill: .34, keyC: 0xfff1e4 });
  const camera = cam({ fov: 30 }), g = faceGeo().clone(), face = mesh(g, skinMat({ bumpScale: .3, roughness: bad ? .47 : .42, clearcoat: bad ? .16 : .26 })); scene.add(face); face.material.color.setRGB(1.1, 1.1, 1.14); const col = new T.Color(), ctr = [1.05, -.2, .85];
  // swelling: a ball joined to the face solid; only the box around it is sculpted again, for every step of s
  const base = faceSdf(0, .12), SW = face.material; let ball = null; const ballAt = s => [lerp(1.2, 1.5, s), lerp(-.2, -.42, s), lerp(.9, 1.18, s), lerp(.72, 1.2, s)];
  const HOTB = (x, y, z, s) => { const [a, b, d] = ballAt(1); return clamp(1.15 * ss(.25, .9, z) * ss(.05, .75, s) * ss(.35, 1.15, x) * Math.exp(-Math.pow(((x - a - .2) ** 2 + (y - b) ** 2 + (z - d) ** 2) / 2.3, 1.35)) * ss(.42, .8, Math.hypot(x - .78, y + .75, z - 1.2))); };
  let last = -1; const shape = s0 => { const s = Math.round(s0 * 48) / 48; if (s === last) return; last = s; if (ball) { scene.remove(ball); ball.geometry.dispose(); ball = null; }
    paint(g, (x, y, z) => { faceTone(x, y, z, col, .12); return s > 0 ? col.lerp(HOTC, HOTB(x, y, z, s)) : col; });
    if (s <= 0) return; const [a, b, d, r] = ballAt(s), hole = sd.cap([.8, -1.6, 1.3], [.66, .5, 1.0], lerp(.5, .32, s), lerp(.34, .24, s)), f = (x, y, z) => smax(smin(base(x, y, z), Math.hypot(x - a, y - b, z - d) - r, .55), -hole(x, y, z), .2) + lerp(-.003, .012, ss(.6, 1.1, Math.hypot(x - a, y - b, z - d) - r)), q = sculpt(f, [-.4, -2.1, -.4], [3.6, 1.9, 3.1], .075); paint(q, (x, y, z) => { faceTone(x, y, z, col, .12); return col.lerp(HOTC, HOTB(x, y, z, s)); }); ball = mesh(q, SW); scene.add(ball); };
  // hairs
  const R = rng(21), hm = mat({ color: 0x4a3d33, roughness: .5, clearcoat: .3 }), hairs = [], one = (sx, i, cut) => { const a = R() * 6.28, q = Math.sqrt(R()) * .3, bx = sx * .7 + Math.cos(a) * q, bz = 1.08 + Math.sin(a) * q * .9, len = .92 + R() * .48, dx = (R() - .5) * .16 + Math.cos(a) * .05; return tube([V(bx, .05, bz - .1), V(bx + dx * .2, -.45, bz + .1), V(bx + dx, -.1 - len, bz + .32 + R() * .22)], u => .02 * (1 - .4 * u), { seg: 10, rad: 6 }); };
  for (const sx of [-1, 1]) for (let i = 0; i < 25; i++) hairs.push(mesh(one(sx, i, !bad), hm)); const tuft = new T.Group(); tuft.add(...hairs); hairs.forEach((h, i) => h.castShadow = i % 9 === 0); scene.add(tuft);
  const mainHair = [V(.78, .0, 1.05), V(.8, -.6, 1.3), V(.86, -1.35, 1.62)], pull = new T.Group(); pull.add(mesh(tube(mainHair, .036, { seg: 14, rad: 8 }), hm)); if (bad) pull.add(mesh(new T.SphereGeometry(.125, 16, 12), mat({ color: 0xf0dcc8 }), { pos: [.78, .02, 1.05], scale: [1, 1.35, 1] })); scene.add(pull);
  const zitAt = s => { const [a, b, d, r] = ballAt(s), n = V(.42, -.3, .86).normalize(); return V(a, b, d).addScaledVector(n, r + .01); };
  const zit = mesh(new T.SphereGeometry(.17, 24, 18), mat({ color: 0xf0dc9c, roughness: .35, clearcoat: .4 }), { scale: [1, 1.3, .8] }); scene.add(zit); zit.visible = false;
  const tool = bad ? tweezers({ len: 6.5, w: .22, open: .01, edge: 0xdfe8ec, color: 0x5d696e, z: .3, end: 3.4, inn: .25 }) : scissors({ len: 7, edge: 0xd4dee3, color: 0x5d696e, tipC: 0x8a969b, ball: .05, w: .27, cut: 1.6, th: .1, pivot: .07 }); scene.add(tool);
  return { scene, camera, update(t0) {
    const t = t0 > 12 ? t0 - 24 : t0; // -7.4 .. 2.7, the loop point is t = 0
    const az = keys(t, -7.4, -14, -5.5, -7, -4.3, 0, -3.3, 16, -2.2, 21, 0, 24, 2.7, 28), zoom = keys(t, -7.4, .98, -3, .96, 0, 1.0, 1.2, 1.03, 2.7, 1.2);
    camera.aim(zoom, [lerp(.3, .3, ss(-6, 0, t)), keys(t, -7.4, -.75, -1, -.38, 2.7, -.3), 1], keys(t, -7.4, -27, -2, -34), az, 0);
    const s = bad ? ss(-7.1, -5.6, t) * (1 - ss(-2.4, -1.5, t)) : 0; shape(s); zit.visible = s > .35; zit.position.copy(zitAt(s)); zit.scale.set(1.15 * ss(.35, .95, s), 1.5 * ss(.35, .95, s), .8 * ss(.35, .95, s));
    if (bad) { const grown = ss(-2.4, -1.6, t), k = lin(1.95, 2.25, t), e = k * (.4 + .6 * k); pull.visible = t > -2.4 && t < 2.75; pull.scale.y = t < 0 ? Math.max(grown, .01) : 1; pull.position.set(e * 1.15, -e * 3.1, e * .7); pull.rotation.z = e * .22; pull.position.y += -.12 * ss(.4, 1.6, t) * (1 + .15 * Math.sin(t * 30) * (1 - k)); const come = 1 - ss(-1.45, -.12, t); tool.userData.pose(V(.8 + come * .5 + e * 1.15, -1.38 - come * 3.4 - e * 3.1 - .12 * ss(.4, 1.6, t), 1.7 + e * .7), 232, 0 + .045 * come); tool.rotation.y = .12; tool.visible = t > -1.45 && t < 2.75; }
    else { tuft.scale.y = t < 0 ? lerp(.86, 1, ss(-2.6, -1, t)) : 1; const grow = ss(-2.4, -1.4, t), cut = 1.18; pull.visible = t > -2.4; const f = clamp(t - cut, 0, 2); pull.scale.y = Math.max(grow, .01); const come = 1 - ss(-1.6, -.3, t), go = ss(1.75, 2.35, t); if (t < cut) { pull.position.set(0, 0, 0); pull.rotation.z = 0; } else { pull.scale.y = .34; pull.position.set(f * .55, -.9 - f * f * 3.2, .55 + f * .5); pull.rotation.z = f * -1.2; } const open = t < 0 ? 15 : keys(t, 0, 15, .55, 14, cut, 1, 1.5, 3, 2.2, 14); tool.userData.pose(V(.5 + come * .9 + go * .6, -1.02 - come * 2.6 - go * 3.2, 1.6), 205, open); tool.visible = t > -1.6 && t < 2.6; }
  } };
}
