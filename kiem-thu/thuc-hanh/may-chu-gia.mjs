// Máy chủ giả lập cục bộ cho kiểm thử Practice Engine (KHÔNG dùng trên web thật).
// - Phục vụ thư mục site/ như Cloudflare (thư mục → index.html).
// - /api/thuc-hanh/*: chạy đúng mã worker/thuc-hanh.js qua khoDO(), với một bộ giả "ctx.storage.sql" dựng trên node:sqlite.
// - DONG=1: giả lập web hiện tại (chưa bật máy chủ) → 503 {mo:false}.
// Chạy: node kiem-thu/thuc-hanh/may-chu-gia.mjs [cổng]
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { DatabaseSync } from 'node:sqlite';
import { xuLy, khoDO, taoBang } from '../../worker/thuc-hanh.js';

const GOC = process.env.PE_SITE ? path.resolve(process.env.PE_SITE) : path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../site');
export function sqlGia(tep = ':memory:') {
  const db = new DatabaseSync(tep);
  db.exec('PRAGMA foreign_keys=ON');
  return { exec: (q, ...p) => { const rows = db.prepare(q).all(...p); return { toArray: () => rows }; }, _db: db };
}
export async function taoKho(tep) { const sql = sqlGia(tep); const kho = khoDO(sql); await taoBang(kho); return { kho, sql }; }

const KIEU = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.mp3': 'audio/mpeg' };
export async function chay(cong = 8790, { dong = false } = {}) {
  const { kho, sql } = await taoKho();
  const sv = http.createServer(async (req, res) => {
    const url = new URL(req.url, `http://${req.headers.host}`);
    if (url.pathname.startsWith('/api/thuc-hanh/')) {
      if (dong) { res.writeHead(503, { 'content-type': 'application/json' }); return res.end('{"mo":false}'); }
      const than = await new Promise(ok => { const c = []; req.on('data', x => c.push(x)); req.on('end', () => ok(Buffer.concat(c))); });
      const r = await xuLy(new Request(url, { method: req.method, headers: req.headers, body: ['GET', 'HEAD'].includes(req.method) ? undefined : than }), kho, { ip: req.socket.remoteAddress });
      const dau = {}; r.headers.forEach((v, k) => { dau[k] = v; });
      res.writeHead(r.status, dau); return res.end(Buffer.from(await r.arrayBuffer()));
    }
    if (url.pathname.startsWith('/api/')) { res.writeHead(404); return res.end(); }
    let p = path.join(GOC, decodeURIComponent(url.pathname));
    if (!p.startsWith(GOC)) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
    if (!fs.existsSync(p)) { res.writeHead(404); return res.end('404'); }
    res.writeHead(200, { 'content-type': KIEU[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(res);
  });
  await new Promise(ok => sv.listen(cong, ok));
  return { sv, kho, sql };
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const c = +(process.argv[2] || 8790);
  chay(c, { dong: process.env.DONG === '1' }).then(() => console.log(`Máy chủ giả lập: http://localhost:${c}/ ${process.env.DONG === '1' ? '(máy chủ thành viên ĐÓNG)' : ''}`));
}
