// Đóng gói BẢN XEM THỬ RIÊNG của ngân hàng đề: chạy đúng mã worker/ngan-hang.js ngay trong trang (sql.js), Thầy duyệt câu và thử làm bài.
// node kiem-thu/ngan-hang/dong-goi.mjs <tệp ngân hàng.json> <thư mục ra, NGOÀI KHO> <sql-asm.js>
// Gói có đủ câu hỏi và đáp án: chỉ để ở trang riêng tư, không đưa vào kho, không chia sẻ cho học viên.
// Quyết định của Thầy lưu ở cơ sở dữ liệu của trang, bộ "duyet", mỗi câu một bản {ma,pb,kq,thi,ghi,cau,luc}; cau là nội dung Thầy đã sửa (nếu có).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const [tep, ra, sql] = process.argv.slice(2), G = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
if (!tep || !ra || !sql) throw new Error('Thiếu tham số, xem đầu tệp.');
if (path.resolve(ra).startsWith(G)) throw new Error('Thư mục ra phải nằm ngoài kho mã.');
fs.mkdirSync(ra, { recursive: true });
const doc = (f) => fs.readFileSync(path.join(G, f), 'utf8'), css = doc('site/assets/style.css');
const bien = [...css.matchAll(/--tn-[a-z0-9-]+:[^;}]+/g)].map((m) => m[0].replace('"Lora DNT"', 'Lora')).join(';');
fs.writeFileSync(ra + '/on-tap.css', doc('site/assets/on-tap.css')); fs.copyFileSync(sql, ra + '/sql-asm.js'); fs.writeFileSync(ra + '/cau-hoi.json', JSON.stringify(JSON.parse(fs.readFileSync(tep, 'utf8'))));
fs.writeFileSync(ra + '/ngan-hang.js', doc('worker/ngan-hang.js')); for (const f of ['on-tap.js', 'quan-tri-ngan-hang.js']) fs.writeFileSync(ra + '/' + f, doc('site/assets/' + f));
fs.writeFileSync(ra + '/xem-thu.js', `import { NGAN_HANG_SQL, onTap, qtNganHang } from './ngan-hang.js';
const $ = (s) => document.querySelector(s), bao = (t, loi) => { const e = $('#xt-bao'); e.textContent = t; e.hidden = !t; e.className = loi ? 'loi' : ''; }, tra = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json' } });
const han = (p, ms) => Promise.race([p, new Promise((_, x) => setTimeout(() => x(new Error('quá lâu')), ms))]);
const ten = (q) => q.split(';').map((x) => x.trim()).filter(Boolean);
const taoKho = async (S) => { const db = new S.Database(), all = (q, p) => { const c = db.prepare(q); try { c.bind(p.map((x) => (x === undefined ? null : x))); const r = []; while (c.step()) r.push(c.getAsObject()); return r; } finally { c.free(); } }; for (const c of ten(NGAN_HANG_SQL.replace(/--.*$/gm, ''))) db.exec(c); return { all: async (q, ...p) => all(q, p), run: async (q, ...p) => { all(q, p); } }; };
const goc = window.fetch.bind(window), ds = history.pushState.bind(history), rs = history.replaceState.bind(history); for (const [k, f] of [['pushState', ds], ['replaceState', rs]]) history[k] = (...a) => { try { f(...a); } catch (e) { /* khung xem thử không cho đổi địa chỉ */ } };
try {
  const S = await window.initSqlJs(), tep = await (await goc('cau-hoi.json')).json(), BO = tep.bank_id, A = await taoKho(S), B = await taoKho(S);
  const qt = (v, t) => qtNganHang(A, v, 'POST', { bo: BO, ...t }, 'Thầy Nhơn'), cau = async () => (await (await qt('cau')).json()).cau;
  await qt('nhap', { tep });
  let db = null, kho = null; try { db = window.claude && (await han(window.claude.use('db'), 20000)); if (db) { kho = db.collection('duyet'); const s = await han(kho.get(), 15000), theo = new Map((await cau()).map((c) => [c.id, c])); let n = 0;
    for (const d of s.docs) { const x = d.data(), c = theo.get(x.ma); if (!c) continue; let pb = c.pb; if (x.cau) { const r = await (await qt('sua', { ma: x.ma, pb, cau: x.cau })).json(); if (r.pb) pb = r.pb; } if (x.kq !== 'cho') await qt('duyet', { ma: x.ma, pb, kq: x.kq, thi: x.thi, ghi: x.ghi }); n++; } } } catch (e) { kho = null; }
  if (!kho) bao('Trang chưa nối được chỗ lưu nên chưa duyệt được. Xin Thầy tải lại trang.', 1);
  // Lưu trước, xong mới báo "đã duyệt"; chưa lưu được thì nói thật
  const luu = async (ma, them) => { if (!kho) return false; const d = kho.doc(ma), cu = await han(d.get(), 15000), x = cu.exists ? cu.data() : {}; await han(d.set({ ma, kq: 'cho', thi: 0, ghi: '', cau: x.cau || null, ...them, luc: Date.now() }), 15000); return true; };
  const quanTri = async (v, m, t) => {
    if (v === '' || v === 'cau' || v === 'nhat-ky') return qtNganHang(A, v, m, t, 'Thầy Nhơn');
    if (v === 'duyet' || v === 'sua') { try { if (!(await luu(t.ma, v === 'sua' ? { cau: t.cau } : { kq: t.kq, thi: t.thi ? 1 : 0, ghi: t.ghi || '' }))) throw 0; } catch (e) { return tra({ loi: 'Chưa lưu được. Xin Thầy kiểm tra mạng rồi bấm lại.' }, 503); } return qtNganHang(A, v, m, t, 'Thầy Nhơn'); }
    return tra({ loi: 'Việc này làm trên web thật, sau khi Thầy duyệt xong.' }, 409);
  };
  const saoSangB = async () => { await qtNganHang(B, 'nhap', 'POST', { tep: { ...tep, questions: await cau() } }, 'xem thử'); await B.run("UPDATE nh_cau SET tt='duyet', on_tap=1, thi=1 WHERE hien_tai=1"); await B.run('UPDATE nh_bo SET mo=1, thi=1'); };
  window.fetch = async (u, o = {}) => {
    const p = String(u && u.url ? u.url : u).match(/\\/api\\/thuc-hanh\\/(.*)$/); if (!p) return goc(u, o); const t = o.body ? JSON.parse(o.body) : {}, m = o.method || 'GET';
    if (p[1].startsWith('qt/ngan-hang')) return quanTri(p[1].slice(13).replace(/^\\//, ''), m, t);
    if (p[1].startsWith('on-tap/')) return onTap(B, { id: 'xem-thu' }, p[1].slice(7), m, t, [{ v: 'gv', tt: 'duyet' }]);
    return tra({ loi: 'Không có chức năng này.' }, 404);
  };
  const nap = (f) => new Promise((k, x) => { const s = document.createElement('script'); s.src = f; s.onload = k; s.onerror = x; document.body.append(s); }); let daNap = false;
  const sang = async (hv) => { if (hv) await saoSangB(); $('#xt-duyet').hidden = hv; $('#xt-hv').hidden = !hv; $('#xt-nhan').hidden = !hv; document.documentElement.classList.toggle('xt-hv', hv); for (const [i, v] of [['#xt-b1', !hv], ['#xt-b2', hv]]) $(i).setAttribute('aria-pressed', String(v)); if (hv && !daNap) { daNap = true; await nap('on-tap.js'); } window.scrollTo(0, 0); };
  $('#xt-b1').onclick = () => sang(false); $('#xt-b2').onclick = () => sang(true); await nap('quan-tri-ngan-hang.js'); document.documentElement.dataset.xong = '1';
} catch (e) { bao('Trang chưa mở được. Xin Thầy tải lại. (' + e.message + ')', 1); }
`);
fs.writeFileSync(ra + '/index.html', `<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>Duyệt câu hỏi Xoa bóp Bấm huyệt</title>
<meta name="claude:search" content="Bản nội bộ để duyệt 100 câu hỏi ôn tập xoa bóp bấm huyệt: mỗi màn một câu, bấm Đúng hoặc Cần sửa. Có phần làm thử như học viên: ôn tập, tự đánh giá, bài thi, xem kết quả.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap">
<link rel="stylesheet" href="on-tap.css">
<style>:root{color-scheme:light;${bien}}*{box-sizing:border-box}body{margin:0;background:var(--tn-giay);color:#26332C;font:16px/1.55 "Be Vietnam Pro",system-ui,sans-serif}[hidden]{display:none!important}html{scroll-padding-top:12px}
.xt{background:#1F4730;color:#fff;padding:10px 16px}.xt div{max-width:900px;margin:auto;display:flex;gap:8px}.xt button{flex:1;min-height:46px;border:1px solid #fff9;border-radius:12px;background:none;color:#fff;font:600 16px/1.2 "Be Vietnam Pro",system-ui,sans-serif;cursor:pointer}.xt [aria-pressed=true]{background:#fff;color:#1F4730}.xt button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.xt p{max-width:900px;margin:8px auto 0;font-size:15px}#xt-bao.loi{background:#FCEBE8;color:#7E2A22;padding:10px 12px;border-radius:10px}
.nh-tab button:nth-child(n+3){display:none}.ot{min-height:0}</style></head><body>
<header class="xt"><div role="group" aria-label="Chọn phần xem"><button id="xt-b1" type="button" aria-pressed="true">Thầy duyệt câu</button><button id="xt-b2" type="button" aria-pressed="false">Làm thử</button></div>
<p id="xt-nhan" hidden>Bản nội bộ, dùng cả câu chưa duyệt. Kết quả làm thử mất khi tải lại trang.</p><p id="xt-bao" role="status" hidden></p></header>
<main><section class="ot" id="xt-duyet"><div class="ot__khung" data-ngan-hang aria-busy="true"><p>Đang mở…</p></div></section>
<section class="ot" id="xt-hv" hidden><div class="ot__khung" data-on-tap="${JSON.parse(fs.readFileSync(tep, 'utf8')).bank_id}" data-ten="Ôn tập Xoa bóp Bấm huyệt" data-ve="https://nguyenquynhon.com/cong-viec/xoa-bop-bam-huyet/" aria-busy="true"><p>Đang mở…</p></div></section></main>
<script src="sql-asm.js"></script><script type="module" src="xem-thu.js"></script></body></html>`);
console.log('Đã đóng gói vào', ra);
