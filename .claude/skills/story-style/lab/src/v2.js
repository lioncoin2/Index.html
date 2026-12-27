// v2: nose hair plucked (bad) against cut (good)
import { T, V, P, C, rng, lerp, ss, lin, clamp, keys, outC, inC, bg, lights, cam, mat, mesh, tube, Crowd, germs, cells, noise } from './kit.js';
import { Section, hairGeo, barkMat, sleeveGeo, sleeveMat } from './section.js';
import { noseAct } from './nose.js';
import { scissors, tweezers } from './tools.js';

function inside(side) {
  const bad = side === 'bad', scene = new T.Scene(); scene.background = bg(bad ? 'red' : 'blue'); lights(scene);
  const camera = cam({ elev: 15 }), S = new Section(scene, { y0: .26, yv: -2.3 });
  const roots = [V(-3.12, -1.99, .08), V(-.12, -1.95, .08), V(2.98, -2.02, .08)], tips = [V(-3.19, 4.2, .1), V(-.12, 4.2, .1), V(3.05, 4.2, .1)], bm = barkMat();
  const path = (i, len) => { const a = roots[i], b = tips[i]; return [0, .33, .66, 1].map(k => a.clone().lerp(b, k * len)); };
  const sp = i => ((.26 - roots[i].y) / (tips[i].y - roots[i].y));
  const hair = i => { const g = new T.Group(); g.add(mesh(hairGeo(path(i, 1), { split: sp(i) }), bm)); scene.add(g); return g; };
  const H = [0, 1, 2].map(hair), sm = sleeveMat();
  const SL = []; for (const i of [0, 1, 2]) { const o = mesh(sleeveGeo([roots[i].clone().add(V(0, -.17, .05)), roots[i].clone().lerp(tips[i], sp(i) * .5).add(V(0, 0, .05)), roots[i].clone().lerp(tips[i], sp(i)).add(V(0, 0, .05))]), sm, { cast: false }); scene.add(o); SL.push(o); }
  // dust in the air
  const r = rng(11), dust = new Crowd(new T.SphereGeometry(.045, 12, 10), mat({ color: 0xcdb9a4, roughness: .8 }), 46, scene), D = Array.from({ length: 46 }, () => [r() * 9 - 4.5, .75 + r() * 3.2, r() * 1.6 - 1.4, r() * 6, .7 + r() * .6]);
  const put = (t) => { D.forEach((d, i) => dust.set(i, V(d[0] + .12 * Math.sin(t * .5 + d[3]), d[1] + .1 * Math.sin(t * .7 + d[3] * 2), d[2]), d[4])); dust.done(); };
  const X = -.12;
  if (bad) {
    H[1].clear(); const pa = path(1, 1), hg = hairGeo(pa, { split: 1, bulb: 1.35 }), dk = hairGeo(pa, { split: 0, bulb: 1.35 }).attributes.color.array, pk = hg.attributes.color.array.slice(), hy = hg.attributes.position, hc = hg.attributes.color; H[1].add(mesh(hg, bm), mesh(new T.SphereGeometry(.2, 28, 20), mat({ color: 0xecdccf, roughness: .45, clearcoat: .3 }), { pos: [X, roots[1].y - .02, .09], scale: [1, .92, 1] }));
    const airless = y0 => { for (let i = 0; i < hc.count; i++) { const k = ss(-.03, .03, hy.getY(i) + y0 - .26); for (let j = 0; j < 3; j++) hc.array[i * 3 + j] = lerp(pk[i * 3 + j], dk[i * 3 + j], k); } hc.needsUpdate = true; };
    const tw = tweezers({ len: 5, w: .2, open: .07, color: 0x6d777b }); scene.add(tw);
    const plug = mesh(tube([V(X, -1.95, .12), V(X, -1.6, .12), V(X, -1, .12), V(X, .22, .12)], u => .165 * lerp(1.15, .9, u) * (1 + .3 * Math.exp(-(((u - .13) / .15) ** 2))) * Math.sqrt(clamp(u / .05 + .12)), { rad: 24 }), mat({ color: 0xb52a2c, roughness: .5, emissive: 0x7a1518, emissiveIntensity: .35, clearcoat: .3 }));
    const cap = mesh(new T.SphereGeometry(1, 40, 20), mat({ color: 0xb01f24, roughness: .3, clearcoat: .6 }), {}); scene.add(plug, cap);
    const RED = C(0xb52a2c), TAN = C(0xc9a35c), capA = C(0xb01f24), capB = C(0xc4a052);
    const N = 136, G = germs(N, scene), R = rng(3), g = Array.from({ length: N }, (_, i) => { const a = R() * 6.28, q = Math.sqrt(R()), y = R(); return { late: i > 30, t0: i > 30 ? 9.3 + 2.6 * ((i - 31) % 62) / 62 : 6.65 + 2.0 * Math.pow(i / 31, .9) + R() * .2, sx: X + (R() - .5) * 5, col: V(X + (R() - .5) * .3, lerp(-1.75, .1, y), .3 + R() * .16), cloud: i > 108 ? V(X + (R() - .5) * 1.7, .4 + R() * .16, .75 + R() * .35) : V(X + Math.cos(a) * q * lerp(1.25, .95, y), lerp(-1.85, .3, y) + Math.sin(a) * .15, .3 + R() * .45), rot: [R() * 6, R() * 6, R() * 6], die: 13.1 + R() * 3.1, keep: R() < .42, s: .85 + R() * .35 }; });
    const left = q => q.from < 0, M = 17, K = cells(M, scene), kk = Array.from({ length: M }, (_, i) => { const lf = i < 6, a = lf ? 1.75 + (i + R() * .6) / 6 * 2.9 : -1.6 + (i - 6 + R() * .6) / 12 * 3.2, rad = [.55, .88, 1.2][i % 3] + R() * .25; return { t0: lf ? 11.15 + Math.floor(i / 3) * .7 + (i % 3) * .1 : 11.4 + Math.floor((i - 6) / 5) * .6 + (i % 5) * .16 + R() * .2, from: lf ? -4.3 : 4.3, slot: i > 14 ? V(X + [.82, 1.22][i - 15], [.78, .3][i - 15], .9) : V(X + Math.cos(a) * rad * (lf ? .86 : 1.28), -.5 + Math.sin(a) * rad * 1.05, .62 + R() * .3), rot: [R() * 6, R() * 6, R() * 6], s: .98 + R() * .12, turn: X + (lf ? -.85 : 1.15) + (R() - .5) * 1.1 }; });
    return { scene, camera, update(t) {
      camera.aim(keys(t, 2.7, 1, 6, 1.02, 9, 1.05, 12.5, 1.17, 16.6, 1.19), [lerp(.0, -.12, ss(4, 13, t)), 0, 0], 15, lerp(8.6, -2.9, (t - 3) / 12)); put(t);
      // the pull: slow strain, then out
      const strain = ss(3.0, 4.15, t), out = inC(lin(4.27, 4.78, t)); const lift = strain * .28 + out * 6; H[1].position.y = lift; airless(lift); H[1].visible = t < 4.83; tw.visible = t < 4.83; tw.userData.pose(V(X, 1.75 + lift, .15), 58, .045);
      const hump = strain * (1 - ss(4.45, 4.95, t)) * .62, sw = ss(9.3, 13.6, t);
      S.update({ bump: (x, z) => { const d = x - X; return hump * Math.exp(-(d * d) / .26 - z * z * 1.2) + sw * lerp(.96, 1.3, Math.exp(-z * z * 5)) * Math.exp(-(d * d) / (z > -.4 ? 1.5 : 1.7) - z * z * .16); }, red: (x, y) => { const d = Math.hypot(x - X, (y + .35 + .5 * ss(11, 14, t)) * .8); return (1.0 * ss(9.5, 12.2, t) + .25 * ss(12.5, 15.5, t)) * Math.exp(-(d * d) / 3.9) + ss(3.3, 4.5, t) * .16 * Math.exp(-d * d * 2); } });
      const up = sw * 1.08, fill = ss(4.53, 4.6, t); plug.visible = t > 4.53; cap.visible = t > 4.95; plug.material.transparent = t > 10.8; plug.renderOrder = 2; SL[1].position.z = .5 * sw; SL[1].position.y = sw * 1.05; SL[1].scale.set(1 + sw * .75, 1 - sw * .04, 1); SL[1].position.x = -X * sw * .75; plug.scale.set(1 + sw * .85, fill * lerp(1, .93, sw), 1); plug.position.set(-X * sw * .85, (1 - fill) * -1.95 + sw * 1.06, .1 + sw * .06); plug.material.emissiveIntensity = .35 * (1 - ss(10.8, 13.2, t)); const tan = ss(10.8, 13.2, t); plug.material.color.copy(RED).lerp(TAN, tan); plug.material.opacity = 1 - .12 * tan;
      const cs = .85 * ss(5.0, 5.6, t); cap.material.color.copy(capA).lerp(capB, tan); cap.position.set(X, .24 + up * 1.2, .42 + .75 * sw); cap.scale.set(.1 + .43 * cs + sw * .19, .05 + .05 * cs + .06 * sw, .02 + .3 * cs);
      const spread = ss(9.6, 12.6, t);
      g.forEach((q, i) => { const k = lin(q.t0, q.t0 + 1.15, t); if (k <= 0) return G.set(i, V(0, -20), 0); const mouth = V(X + (q.col.x - X) * 2.2, .5, .45), slot = q.col.clone().lerp(q.cloud, spread); slot.y += sw * 1.05; if (q.late) { slot.x += .03 * Math.sin(t * 5 + i); return G.set(i, slot, q.s * ss(0, .5, k) * (1 - (q.keep ? 0 : ss(q.die, q.die + .9, t)) * .78), [q.rot[0], q.rot[1], q.rot[2] + t * .15]); } let p = k < .6 ? V(q.sx, 4.4, .9).lerp(mouth, Math.pow(k / .6, .85)) : mouth.lerp(slot, ss(.6, 1, k)); const w = .025; p.x += w * Math.sin(t * 5 + i); p.y += w * Math.cos(t * 4.3 + i * 2); const die = q.keep ? 0 : ss(q.die, q.die + .9, t); G.set(i, p, q.s * (1 - die * .78), [q.rot[0] + t * .5 * (1 - k), q.rot[1], q.rot[2] + t * .15]); }); G.done();
      kk.forEach((q, i) => { const k = lin(q.t0, q.t0 + 1.7, t); if (k <= 0) return K.set(i, V(0, -20), 0); const p = V(0, 0), y = -2.2 + S.wave(q.from) - .02; if (k < .5) { p.x = lerp(q.from, q.turn, k / .5); p.y = .13 * Math.sin(i * 2.4) + lerp(y, left(q) ? -1.2 : -1.6, k / .5) + .06 * Math.sin(i + k * 12); p.z = .42; } else { const e = ss(.5, 1, k); p.set(lerp(q.turn, q.slot.x, e), lerp((left(q) ? -1.2 : -1.6) + .13 * Math.sin(i * 2.4), q.slot.y + sw * .85, e), lerp(.42, q.slot.z, e)); } p.x += .02 * Math.sin(t * 3 + i * 1.7); p.y += .02 * Math.cos(t * 2.6 + i); K.set(i, p, q.s * ss(0, .12, k), [q.rot[0] + t * .4, q.rot[1] + k * 4, q.rot[2]]); }); K.done();
    } };
  }
  // good: one cut per hair, stubs stay, germs only stick to the tips
  const cutAt = [5.28, 3.9, 6.33], stubLen = [.56, .56, .56], stub = [0, 1, 2].map(i => { const o = mesh(hairGeo(path(i, stubLen[i]), { split: sp(i) / stubLen[i] }), bm); scene.add(o); return o; });
  const off = [0, 1, 2].map(i => { const a = roots[i].clone().lerp(tips[i], stubLen[i]), b = tips[i].clone(), g = new T.Group(), c = a.clone().add(b).multiplyScalar(.5); const o = mesh(hairGeo([a, a.clone().lerp(b, .33), a.clone().lerp(b, .66), b].map(p => p.clone().sub(c)), { split: 0, bulb: 1 }), bm); g.add(o); g.position.copy(c); g.userData.c = c; scene.add(g); return g; });
  const sc = scissors({ len: 9, cut: 1.55, color: 0x7d989f, glass: .8, ball: .12, tipC: 0xb4c0c4, w: .44, th: .11, pivot: false }); scene.add(sc);
  const tipP = i => roots[i].clone().lerp(tips[i], stubLen[i]), R = rng(9), N = 34, G = germs(N, scene);
  const g = Array.from({ length: N }, (_, i) => { const h = [1, 2, 0][i % 3], n = (i / 3 | 0), side = R() < .5 ? -1 : 1; return { h, t0: 6.4 + n * .2 + R() * .5, s: V((R() - .5) * 8, 4.6, .5), d: V(side * (.05 + .1 * R()), .07 - n * .075, .1 + R() * .12), rot: [R() * 6, R() * 6, R() * 6] }; });
  return { scene, camera, update(t) {
    camera.aim(keys(t, 2.7, 1, 6, 1.02, 9, 1.05, 12.5, 1.17, 16.6, 1.19), [lerp(.0, -.12, ss(4, 13, t)), 0, 0], 15, lerp(8.6, -2.9, (t - 3) / 12)); put(t); S.update({});
    const grow = ss(9, 16, t) * .1; for (const i of [0, 1, 2]) { H[i].visible = t < cutAt[i]; stub[i].visible = !H[i].visible; stub[i].scale.y = 1; off[i].visible = t >= cutAt[i] && t < cutAt[i] + .8; const k = t - cutAt[i]; off[i].position.copy(off[i].userData.c).add(V(k * 1.6, k * 5.2, .3)); off[i].rotation.z = -k * .9; }
    const a = tipP(1), b = tipP(0), c = tipP(2), at = keys(t, 0, 0, 4.25, 0, 5.0, 1, 5.46, 1, 5.98, 1.95, 6.2, 2, 6.55, 2, 7.0, 3), p = at <= 1 ? a.clone().lerp(b, at) : at <= 2 ? b.clone().lerp(c, at - 1) : c.clone().lerp(V(7, 4), at - 2); p.y += (at > 1 && at < 2 ? .7 : .75) * Math.sin(clamp(at % 1) * Math.PI); { const w = 1 - ss(3.25, 3.7, t); p.x -= .45 * w; p.y += .85 * w; const o2 = ss(4.0, 4.3, t) * (1 - ss(4.6, 5.0, t)); p.x -= .3 * o2; p.y += .35 * o2; } p.z = .5; let open = 1; for (const q of cutAt) open = Math.min(open, clamp(Math.abs(t - q) / .32)); sc.visible = t < 7.0; sc.userData.pose(p, 33, lerp(1.5, 17, open));
    g.forEach((q, i) => { const k = lin(q.t0, q.t0 + 1.3, t), e = 1 - Math.pow(1 - k, 1.6); if (k <= 0) return G.set(i, V(0, -20), 0); const e2 = tipP(q.h).add(q.d), p = q.s.clone().lerp(e2, e); p.x += .02 * Math.sin(t * 3 + i) + (1 - e) * .25 * Math.sin(t * 2 + i); p.y += .02 * Math.cos(t * 2.4 + i * 2); G.set(i, p, 1, [q.rot[0], q.rot[1] + (1 - e) * 5, q.rot[2] + .1 * Math.sin(t + i)]); }); G.done();
  } };
}
export default { dur: 24, acts: [{ from: 0, to: 2.7, share: 'nose', build: noseAct }, { from: 2.7, to: 16.6, build: inside }, { from: 16.6, to: 24, share: 'nose', build: noseAct }] };
