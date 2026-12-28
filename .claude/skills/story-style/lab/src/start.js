// Starting film: copy to src/ID.js, then replace the outside object, the tool and the story. It already runs, loops and keeps the clock.
// Sources of each claim that is drawn: write claim + link here before drawing.
import { T, V, C, rng, lerp, ss, lin, keys, glide, outC, inC, bg, lights, cam, mat, mesh, germs, sd, smin, sculpt, paint, fbm, skinMat, once } from './kit.js';
import { Section, hairGeo, barkMat, sleeveGeo, sleeveMat } from './section.js';
import { March, ring, surfer } from './parts.js';
import { finger } from './face.js';

// ---------- the hidden place, 2.7 to 16.6
function inside(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene);
  const camera = cam({ elev: 15 }), S = new Section(scene, { y0: .4, yv: -2.3, seed: 6 }), R = rng(5);
  // still things that say "this is skin"
  for (const x of [-2.9, 2.9]) { const a = V(x, -1.6, .1), b = V(x * 1.12, 4.4, .1), at = k => a.clone().lerp(b, k); scene.add(mesh(hairGeo([0, .33, .66, 1].map(at), { split: .33 }), barkMat()), mesh(sleeveGeo([V(x, -1.77, .15), at(.16), at(.33)]), sleeveMat(), { cast: false })); }
  // the hero of the panel: 35 to 55 percent of its height
  const hero = mesh(new T.SphereGeometry(.6, 40, 30), mat({ color: bad ? 0xf3e4ae : 0xd9f0f6, roughness: .3, clearcoat: .6 })); scene.add(hero);
  // what grows (bad) and who answers
  const N = bad ? 70 : 0, G = germs(Math.max(N, 1), scene), gq = Array.from({ length: N }, () => { const a = R() * 6.28, r = .6 + R() * 1.1; return { p: V(Math.cos(a) * r, -.6 + Math.sin(a) * r * .75, .5 + R() * .3), t: 4.6 + R() * 5, rot: [R() * 6, R() * 6, R() * 6], ph: R() * 6 }; });
  const W = bad ? new March(scene, ring(16, [0, -.6], .7, 1.3, .8, R, .9).map((s, i) => ({ slot: s, s: 1 + R() * .3, from: i % 3 ? 4.5 : -4.5, t0: 9.2 + i * .16 })), { yv: -2.2, wave: x => S.wave(x), z: .7, speed: 1.9 }) : null;
  return { scene, camera, update(t) {
    camera.aim(glide(t, 2.7, 1, 8, 1.05, 14, 1.15, 16.6, 1.17), [0, glide(t, 2.7, 0, 13, -.12), 0]);
    const hurt = bad ? ss(5, 13, t) : 0, swell = hurt * .5;
    S.update({ bump: (x, z) => swell * Math.exp(-x * x / 1.2 - z * z * .5), red: (x, y) => 1.3 * hurt * Math.exp(-x * x / 2.6 - (y + .4) ** 2 / 2.2) });
    const k = bad ? lerp(.7, 1.15, ss(3, 13, t)) : lerp(.7, .001, ss(5, 12, t)); hero.scale.setScalar(k); hero.position.set(0, -.6 + .03 * Math.sin(t * 1.7), .3); hero.visible = k > .01;
    gq.forEach((q, i) => { const e = ss(q.t, q.t + .8, t), p = q.p.clone(); p.x += .03 * Math.sin(t * 2.4 + q.ph); p.y += .03 * Math.cos(t * 2.1 + q.ph); G.set(i, p, e * .95, [q.rot[0] + t * .4, q.rot[1], q.rot[2]]); }); if (!N) G.set(0, V(0, -30), 0); G.done(); W && W.update(t);
  } };
}

// ---------- outside, 16.6 to 24 and 0 to 2.7: one shot, t runs from -7.4 to 2.7
const bodyF = () => { const a = sd.ell([0, -1.6, -1.2], [5.2, 3.4, 2.6]), b = sd.ell([1.6, .3, -.6], [1.7, 1.2, 1.3]); return (x, y, z) => smin(a(x, y, z), b(x, y, z), 1.6); };
function outside(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene, { dir: [2, 6, 7.5], area: 6.5, key: 2.3, sky: 1.1, fill: .22 });
  const camera = cam({ fov: 30 }), fn = bodyF(), hit = surfer(fn, 5, -4)(.6, .2), g = once('startBody', () => sculpt(fn, [-6, -5, -4], [6, 3.2, 2.6], .09)).clone(), c = new T.Color(), A = C(0xf2c2a8), HOT = C(0xc92a22); scene.add(mesh(g, skinMat({ bumpScale: .5, roughness: .42, clearcoat: .2 })));
  let last = -1; const setRed = r => { r = Math.round(r * 40) / 40; if (r === last) return; last = r; paint(g, (x, y, z) => c.copy(A).multiplyScalar(.95 + .09 * fbm(x * 1.4, y * 1.4, z, 3)).lerp(HOT, .9 * r * Math.exp(-((x - hit.p.x) ** 2 + (y - hit.p.y) ** 2) / .5))); };
  const spot = mesh(new T.SphereGeometry(.26, 30, 22), mat({ color: 0xf3e4ae, roughness: .3, clearcoat: .5 })), F = finger({ r: .8 }); scene.add(spot, F);
  return { scene, camera, update(t0) { const t = t0 > 12 ? t0 - 24 : t0;
    camera.aim(glide(t, -7.4, 1.08, -3, 1, 0, 1, 2.7, 1.2), [.3, 0, 0], -8, glide(t, -7.4, -8, -2, 2, 2.7, 8), 0);
    // result held from second 17 to 21, gone by 22, tool back by 23.8
    const result = 1 - ss(-2.6, -1.7, t), fresh = t < 0 ? ss(-2.2, -1.4, t) : 1; setRed(bad ? Math.max(result * ss(-7.6, -6.8, t), .35 * fresh) : .35 * fresh);
    spot.position.copy(hit.p).addScaledVector(hit.n, .08); const s = bad ? Math.max(result * 1.3, fresh) : fresh; spot.scale.setScalar(Math.max(s, .001)); spot.visible = s > .02;
    const come = t < 0 ? 1 - outC(lin(-1.6, -.3, t)) : 0, go = inC(lin(1.9, 2.7, t)), press = t < 0 ? 0 : (bad ? .16 : .05) * Math.sin(Math.min(t, 1.9) / 1.9 * 3.14); F.visible = t > -1.6;
    F.userData.place(hit.p.clone().addScaledVector(hit.n, .34 - press).add(V(.3 + (come + go) * 3.4, -(come + go) * 3, .2)), V(.85, -.8, .4), V(.1, .5, 1));
  } };
}
export default { dur: 24, acts: [{ from: 0, to: 2.7, share: 'out', build: outside }, { from: 2.7, to: 16.6, build: inside }, { from: 16.6, to: 24, share: 'out', build: outside }] };
