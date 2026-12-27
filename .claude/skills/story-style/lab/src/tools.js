// Tools: every tool has userData.pose(point, angleDeg, opening) so a scene only says where, which way and how open.
import { T, V, mat, mesh, sculpt, sd, smin, lerp, clamp, tube } from './kit.js';
const steel = (c, glass) => mat({ color: c, metalness: .35, roughness: .34, clearcoat: .4, side: T.DoubleSide, ...(glass ? { transparent: true, opacity: glass } : {}) });
function blade(pts, depth, bevel = .015) { const s = new T.Shape(pts.map(p => new T.Vector2(...p))); const g = new T.ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, curveSegments: 12 }); g.translate(0, 0, -depth / 2); return g; }
// tip at the origin, body along +x
export function tweezers({ len = 6, w = .22, open = .06, color = 0x75858b, edge = 0, z = .22, end = 2.6, inn = end - 1.5, tip = 0 } = {}) {
  const g = new T.Group(), m = edge ? [steel(color), steel(edge)] : steel(color), arm = s => { const o = mesh(blade([[0, tip], [len * .12, w * .5 + tip * .5], [len, w * end], [len, w * inn], [len * .12, w * .02], [0, -.02]], z), m); if (s < 0) { o.scale.y = -1; } const h = new T.Group(); h.add(o); g.add(h); return h; }; const a = arm(1), b = arm(-1);
  g.userData.pose = (p, deg, op = open, far = 0) => { g.position.copy(p); g.rotation.z = deg * Math.PI / 180; a.rotation.z = op - far; b.rotation.z = far - op; a.position.y = len * Math.sin(far); b.position.y = -a.position.y; }; /* op opens at the tip's hinge, far hinges the arms at the far end, as real tweezers do */ return g;
}
// crossing point of the edges near the origin, handles along +x
export function scissors({ len = 4.2, color = 0x7f8d92, glass = 0, ball = false, w = .34, cut = 1.15, th = .07, pivot = true, edge = 0, tipC = 0xc9d0d2, pivC } = {}) {
  const g = new T.Group(), m = edge ? [steel(color), steel(edge)] : steel(color, glass), sm = steel(tipC);
  const arm = s => { const h = new T.Group(); const o = mesh(blade([[-cut, -.03], [-cut * .97, .05], [-cut * .4, w * .62], [0, w * .6], [cut * .8, w * .42], [len, w * .55], [len, -w * .1], [cut * .8, -w * .1], [0, -w * .32], [-cut * .5, -w * .1]], th), m); o.position.z = s * th * .6; if (s < 0) o.scale.y = -1; h.add(o); if (ball) h.add(mesh(new T.SphereGeometry(ball === true ? .07 : ball, 20, 14), sm, { pos: [-cut, 0, s * th * .6] })); g.add(h); return h; };
  const a = arm(1), b = arm(-1); if (pivot) g.add(mesh(new T.CylinderGeometry(pivot === true ? .085 : pivot, pivot === true ? .085 : pivot, th * 3.2, 24), steel(pivC || edge || 0x59636a), { rot: [Math.PI / 2, 0, 0], pos: [.1, 0, 0] }));
  g.userData.pose = (p, deg, open) => { const r = Math.PI / 180, d = deg * r; g.position.set(p.x + Math.cos(d) * cut * .55, p.y + Math.sin(d) * cut * .55, p.z); g.rotation.z = d; a.rotation.z = -open * r; b.rotation.z = open * r; }; return g;
}
