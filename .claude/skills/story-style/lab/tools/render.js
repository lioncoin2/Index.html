// node render.js ID OUT_DIR frames   frames: "0-719" or "15,90,300"; WORKERS=3 PORT=8200. Writes OUT_DIR/0000.jpg ...
// three.js is read from THREE_DIR (a node_modules folder holding "three").
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [id, out, spec] = process.argv.slice(2), SRC = path.join(__dirname, '../src'), NM = process.env.THREE_DIR || path.join(__dirname, '../node_modules'), EXTRA = process.env.EXTRA_SRC;
fs.mkdirSync(out, { recursive: true });
let list = spec.includes('-') ? (([a, b]) => Array.from({ length: b - a + 1 }, (_, i) => a + i))(spec.split('-').map(Number)) : spec.split(',').map(Number);
if (process.env.SKIP) list = list.filter(n => !fs.existsSync(`${out}/${String(n).padStart(4, '0')}.jpg`));
const srv = http.createServer((q, a) => { const u = decodeURI(q.url.split('?')[0]); let f = u.startsWith('/nm/') ? path.join(NM, u.slice(4)) : path.join(SRC, u); if (EXTRA && !fs.existsSync(f)) f = path.join(EXTRA, u); fs.readFile(f, (e, d) => { if (e) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': f.endsWith('js') ? 'text/javascript' : f.endsWith('html') ? 'text/html' : 'application/octet-stream' }); a.end(d); }); }).listen(0, async () => {
  const port = srv.address().port, W = Math.min(+process.env.WORKERS || 3, list.length), t0 = Date.now(); let bad = 0;
  await Promise.all(Array.from({ length: W }, async (_, w) => {
    const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
    p.on('console', m => { const s = m.text(); if (!s.includes('GL Driver') && !s.includes('GPU stall')) console.log(s); }); p.on('pageerror', e => console.log('ERR', e.message));
    await p.goto(`http://localhost:${port}/page.html?v=${id}&ss=${process.env.SS || 2}`); await p.waitForFunction('window.ready', null, { timeout: 25000 }).catch(() => { console.log('ERR page did not start (is three installed? npm i three, or THREE_DIR)'); process.exit(1); });
    const k = Math.ceil(list.length / W), part = list.slice(w * k, (w + 1) * k);
    for (const n of part) { try { const d = await p.evaluate(`frame(${n},${JSON.stringify(process.env.ONLY || '')})`); fs.writeFileSync(`${out}/${String(n).padStart(4, '0')}.jpg`, Buffer.from(d.slice(23), 'base64')); } catch (e) { bad++; console.log('ERR frame', n, e.message.slice(0, 900)); if (bad > 2) process.exit(1); } }
    await b.close();
  }));
  console.log(`${id}: ${list.length} frames, ${((Date.now() - t0) / 1000).toFixed(1)} s, errors ${bad}`); process.exit(bad ? 1 : 0);
});
