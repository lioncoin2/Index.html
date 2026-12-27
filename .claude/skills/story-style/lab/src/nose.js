// Nose seen from below on a face patch (v2 outside)
import { T, V, C, rng, lerp, ss, lin, clamp, keys, bg, lights, cam, mat, mesh, tube, sd, smin, smax, sculpt, paint, skinMat, SKIN, fbm, once } from './kit.js';
import { scissors, tweezers } from './tools.js';
export const faceSdf = (up = 0, lip = 0) => { // up: mouth raised by this much
  const m = f => (x, y, z) => f(Math.abs(x), y, z);
  const skull = sd.ell([0, 1.2, -3.9], [4.7, 7.8, 4.25]), cheek = m(sd.sph(up ? [3.05, .3, -1.35] : [2.9, .05, -1.5], up ? 1.75 : 1.5)), muz = sd.ell([0, -2.4, -.95], [2.7, 1.9, 1.35]), brow = sd.cap([-2.4, 4.4, -1.1], [2.4, 4.4, -1.1], 1.5);
  const bridge = sd.cap([0, 4.8, .1], [0, 1.1, 1.05], .8, .95), tip = sd.ell([0, .62, 1.5], [1.22, 1.12, 1.15]), wing = m(sd.ell([1.2, -.2, .82], [.86, .98, .98], .1)), colu = sd.cap([0, .1, 1.5], [0, -1.05, .5], .5, .42);
  const hole = m(sd.cap([.84, -1.45, 1.3], [.66, .5, 1.0], .55, .36)), lipU = m(sd.ell([.75, -3.75 + up + lip, up ? .3 : .2], [1.25, .42, .5], -.08)), lipL = sd.ell([0, -4.6 + up + lip, up ? .2 : .1], [1.6, .48, .55]);
  const all = (x, y, z) => { let d = smin(skull(x, y, z), cheek(x, y, z), 1.6); d = smin(d, muz(x, y, z), 1.6); d = smin(d, brow(x, y, z), 1.4); let n = smin(tip(x, y, z), bridge(x, y, z), .9); n = smin(n, wing(x, y, z), .8); n = smin(n, colu(x, y, z), .5); d = smin(d, n, .5); d = smax(d, -hole(x, y, z), .22); const lk = up ? .2 : .14; d = smin(d, lipU(x, y, z), lk); return smin(d, lipL(x, y, z), lk); };
  return all;
};
const faceGeo = () => once('faceGeo', () => { const f = faceSdf(0, .3), q = x => { const a = Math.abs(x); return a < 2 ? x : Math.sign(x) * (2 + (a - 2) * .62); }; return sculpt((x, y, z) => f(q(x), y, z), [-6.4, -4.6, -4.4], [6.4, 6.2, 3], .09); });
const LIP = C(0xc9605f), NOSE = C(0xd5836a), BASE = C(0xeab898), HOTC = C(0xcc2c22), IN = C(0x6e3a30);
export const faceTone = (x, y, z, c, up = 0) => { c.copy(BASE).multiplyScalar(.86 + .27 * fbm(x * 1.7, y * 1.7, z * 1.7, 4)); c.lerp(NOSE, .62 * ss(.9, 2.2, z) * ss(-1.6, -.3, y) * (1 - ss(1.7, 3.2, y))); const q = Math.hypot((Math.abs(x) - .7) / .75, (y + .55) / .8, (z - .8) / .9); c.lerp(IN, .95 * (1 - ss(.5, 1.05, q)) * (z < 1.35 ? 1 : .3)); const l = Math.min(Math.hypot((Math.abs(x) - .72) / 1.3, (y + 3.73 - up) / .42), Math.hypot(x / 1.65, (y + 4.6 - up) / .45)); c.lerp(LIP, .85 * (1 - ss(.86, .97, l)) * ss(.2, .45, z)); return c; };
export function noseAct(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene, { dir: [2.4, 6, 8], area: 6.5, key: 2.75, sky: .92, fill: .12, keyC: 0xfff1e4 });
  const camera = cam({ fov: 30 }), g = faceGeo().clone(), face = mesh(g, skinMat({ bumpScale: .3, roughness: .46, clearcoat: .12 })); scene.add(face); face.material.color.setRGB(1.1, 1.1, 1.14); const col = new T.Color(), ctr = [1.05, -.2, .85];
  // swelling: a ball joined to the face solid; only the box around it is sculpted again, for every step of s
  const base = faceSdf(0, .3), SW = skinMat({ bumpScale: .5, roughness: .46, clearcoat: .14 }); SW.color.setRGB(1.1, 1.1, 1.14); let ball = null; const ballAt = s => [lerp(1.15, 1.5, s), lerp(-.1, -.26, s), lerp(.9, 1.12, s), lerp(.72, 1.08, s)];
  const HOTB = (x, y, z, s) => { const [a, b, d] = ballAt(1); return clamp(1.15 * ss(.25, .9, z) * ss(.05, .75, s) * ss(.35, 1.15, x) * Math.exp(-Math.pow(((x - a - .2) ** 2 + (y - b) ** 2 + (z - d) ** 2) / 2.5, 2.2))); };
  let last = -1; const shape = s0 => { const s = Math.round(s0 * 48) / 48; if (s === last) return; last = s; if (ball) { scene.remove(ball); ball.geometry.dispose(); ball = null; }
    paint(g, (x, y, z) => { faceTone(x, y, z, col, .3); return s > 0 ? col.lerp(HOTC, HOTB(x, y, z, s)) : col; });
    if (s <= 0) return; const [a, b, d, r] = ballAt(s), hole = sd.cap([.8, -1.6, 1.3], [.66, .5, 1.0], .5, .34), f = (x, y, z) => smax(smin(base(x, y, z), Math.hypot(x - a, y - b, z - d) - r, .85), -hole(x, y, z), .2) - .004, q = sculpt(f, [-.4, -2.1, -.4], [3.6, 1.9, 3.1], .075); paint(q, (x, y, z) => { faceTone(x, y, z, col, .3); return col.lerp(HOTC, HOTB(x, y, z, s)); }); ball = mesh(q, SW); scene.add(ball); };
  // hairs
  const R = rng(21), hm = mat({ color: 0x4a3d33, roughness: .5, clearcoat: .3 }), hairs = [], one = (sx, i, cut) => { const a = R() * 6.28, q = Math.sqrt(R()) * .3, bx = sx * .7 + Math.cos(a) * q, bz = 1.08 + Math.sin(a) * q * .9, len = .92 + R() * .48, dx = (R() - .5) * .3 + Math.cos(a) * .12; return tube([V(bx, .05, bz - .1), V(bx + dx * .2, -.45, bz + .1), V(bx + dx, -.1 - len, bz + .32 + R() * .22)], u => .029 * (u > .97 ? .7 : 1), { seg: 10, rad: 6 }); };
  for (const sx of [-1, 1]) for (let i = 0; i < 19; i++) hairs.push(mesh(one(sx, i, !bad), hm)); const tuft = new T.Group(); tuft.add(...hairs); hairs.forEach((h, i) => h.castShadow = i % 9 === 0); scene.add(tuft);
  const mainHair = [V(.78, .0, 1.05), V(.8, -.6, 1.3), V(.86, -1.35, 1.62)], pull = new T.Group(); pull.add(mesh(tube(mainHair, .036, { seg: 14, rad: 8 }), hm)); if (bad) pull.add(mesh(new T.SphereGeometry(.1, 16, 12), mat({ color: 0xf0dcc8 }), { pos: [.78, .02, 1.05], scale: [1, 1.35, 1] })); scene.add(pull);
  const zitAt = s => { const [a, b, d, r] = ballAt(s), n = V(.42, -.3, .86).normalize(); return V(a, b, d).addScaledVector(n, r + .01); };
  const zit = mesh(new T.SphereGeometry(.17, 24, 18), mat({ color: 0xf0dc9c, roughness: .35, clearcoat: .4 }), { scale: [1, 1.3, .8] }); scene.add(zit); zit.visible = false;
  const tool = bad ? tweezers({ len: 6.5, w: .3, open: .02, color: 0xb4c4ca, z: .3, end: 4.6 }) : scissors({ len: 7, color: 0xb4c4ca, ball: .055, w: .36, cut: 1.6, th: .1, pivot: false }); scene.add(tool);
  return { scene, camera, update(t0) {
    const t = t0 > 12 ? t0 - 24 : t0; // -7.4 .. 2.7, the loop point is t = 0
    const az = keys(t, -7.4, -26, -4, 4, -1.2, 18, 0, 23, 2.7, 27), zoom = keys(t, -7.4, .98, -3, .96, 0, 1.0, 1.2, 1.03, 2.7, 1.2);
    camera.aim(zoom, [lerp(.3, .3, ss(-6, 0, t)), keys(t, -7.4, -.75, -1, -.38, 2.7, -.3), 1], keys(t, -7.4, -27, -2, -34), az, 0);
    const s = bad ? ss(-7.0, -5.0, t) * (1 - ss(-2.5, -1.45, t)) : 0; shape(s); zit.visible = s > .35; zit.position.copy(zitAt(s)); zit.scale.set(1.15 * ss(.35, .95, s), 1.5 * ss(.35, .95, s), .8 * ss(.35, .95, s));
    if (bad) { const grown = ss(-2.4, -1.6, t), k = lin(1.72, 2.7, t), e = k * (.4 + .6 * k) * 1.05; pull.visible = t > -2.4 && t < 2.7; pull.scale.y = t < 0 ? Math.max(grown, .01) : 1; pull.position.set(e * 1.3, -e * 3.6, e * .7); pull.rotation.z = e * .12; pull.position.y += -.12 * ss(.4, 1.6, t) * (1 + .15 * Math.sin(t * 30) * (1 - k)); const come = 1 - ss(-1.45, -.12, t); tool.userData.pose(V(.88 - come * 2.4 + e * 1.3, -1.38 - come * 3.6 - e * 3.8 - .12 * ss(.4, 1.6, t), 1.7 + e * .7), 232, .015 + .05 * come); tool.rotation.y = .12; tool.visible = t > -1.45 && t < 2.6; }
    else { tuft.scale.y = t < 0 ? lerp(.8, 1, ss(-2.3, -1, t)) : 1; const grow = ss(-3.2, -2.2, t), cut = 1.18; pull.visible = t > -3.2; const f = clamp(t - cut, 0, 2); pull.scale.y = Math.max(grow, .01); const come = 1 - ss(-1.45, -.12, t), go = ss(1.75, 2.35, t); if (t < cut) { pull.position.set(0, 0, 0); pull.rotation.z = 0; } else { pull.scale.y = .34; pull.position.set(f * .55, -.9 - f * f * 3.2, .55 + f * .5); pull.rotation.z = f * -1.2; } const open = t < 0 ? 15 : keys(t, 0, 15, .55, 14, cut, 1, 1.5, 3, 2.2, 14); tool.userData.pose(V(.5 - come * 3 + go * .6, -1.36 - come * 3.6 - go * 2.9, 1.72), 205, open); tool.visible = t > -1.45 && t < 2.6; }
  } };
}
