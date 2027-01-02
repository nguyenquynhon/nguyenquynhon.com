// Đóng gói BẢN XEM THỬ RIÊNG của khóa học: chạy đúng mã worker/khoa-hoc.js và ngan-hang.js ngay trong trang (sql.js). Thầy duyệt bài, duyệt câu hỏi, xem như học viên.
// node kiem-thu/khoa-hoc/dong-goi.mjs <tệp khóa học.json> <thư mục ra, NGOÀI KHO> <sql-asm.js>
// Gói có đủ bài học, đáp án, danh mục nội bộ: chỉ để ở trang riêng tư của Thầy, không đưa vào kho, không chia sẻ cho học viên.
// Quyết định của Thầy lưu ở cơ sở dữ liệu của trang, bộ "duyet", mỗi mục một bản {loai,ma,kq,ghi,thi,nguon,nguon_ghi,d,luc}; loai: bai tc kg dm cau; d là nội dung Thầy đã sửa (nếu có).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { deCuaKhoa } from '../../worker/khoa-hoc.js';
const [tep, ra, sql] = process.argv.slice(2), G = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
if (!tep || !ra || !sql) throw new Error('Thiếu tham số, xem đầu tệp.');
if (path.resolve(ra).startsWith(G)) throw new Error('Thư mục ra phải nằm ngoài kho mã.');
fs.mkdirSync(ra, { recursive: true });
const doc = (f) => fs.readFileSync(path.join(G, f), 'utf8'), T = JSON.parse(fs.readFileSync(tep, 'utf8')), DE = deCuaKhoa(T).bank_id, NHOM = (T.learner_group || { id: 'yhct' }).id;
// Tên hiện trên trang xem thử: [tên khóa, tên phần ôn tập, tên gọn của khóa]
const [TEN, TEN_ON, GON] = { 'SKTT-NLHH-01': ['Năng lượng Huyền học Ứng dụng', 'Ôn tập Linh số', 'Năng lượng Huyền học Ứng dụng'] }[T.course_id] || ['Kỹ thuật viên chăm sóc sức khỏe theo y học cổ truyền', 'Ôn tập Nguồn và an toàn phương dược', 'Kỹ thuật viên Y học cổ truyền'];
const bien = [...doc('site/assets/style.css').matchAll(/--tn-[a-z0-9-]+:[^;}]+/g)].map((m) => m[0].replace('"Lora DNT"', 'Lora')).join(';');
fs.writeFileSync(ra + '/khoa.json', JSON.stringify(T)); fs.copyFileSync(sql, ra + '/sql-asm.js');
for (const f of ['ngan-hang', 'khoa-hoc']) fs.writeFileSync(`${ra}/mc-${f}.js`, doc(`worker/${f}.js`).replaceAll("'./ngan-hang.js'", "'./mc-ngan-hang.js'"));
for (const f of ['on-tap.css', 'khoa-hoc.css', 'on-tap.js', 'khoa-hoc.js', 'quan-tri-ngan-hang.js', 'quan-tri-khoa-hoc.js']) fs.writeFileSync(ra + '/' + f, doc('site/assets/' + f));
fs.writeFileSync(ra + '/xem-thu.js', `import { NGAN_HANG_SQL, onTap, qtNganHang } from './mc-ngan-hang.js';
import { KHOA_HOC_SQL, khoaHoc, qtKhoaHoc } from './mc-khoa-hoc.js';
const $ = (s) => document.querySelector(s), bao = (t, loi) => { const e = $('#xt-bao'); e.textContent = t; e.hidden = !t; e.className = loi ? 'loi' : ''; }, tra = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json' } });
const han = (p, ms) => Promise.race([p, new Promise((_, x) => setTimeout(() => x(new Error('quá lâu')), ms))]), AI = 'Thầy Nhơn', BANG = ['kh_khoa', 'kh_muc', 'nh_bo', 'nh_cau'];
const taoKho = async (S) => { const db = new S.Database(), all = (q, p) => { const c = db.prepare(q); try { c.bind(p.map((x) => (x === undefined ? null : x))); const r = []; while (c.step()) r.push(c.getAsObject()); return r; } finally { c.free(); } }; for (const c of (NGAN_HANG_SQL + ';' + KHOA_HOC_SQL).replace(/--.*$/gm, '').split(';').map((x) => x.trim()).filter(Boolean)) db.exec(c); return { all: async (q, ...p) => all(q, p), run: async (q, ...p) => { all(q, p); } }; };
const goc = window.fetch.bind(window); for (const k of ['pushState', 'replaceState']) { const f = history[k].bind(history); history[k] = (...a) => { try { f(...a); } catch (e) { /* khung xem thử không cho đổi địa chỉ */ } }; }
try {
  const S = await window.initSqlJs(), tep = await (await goc('khoa.json')).json(), KHOA = tep.course_id, BO = '${DE}', A = await taoKho(S), B = await taoKho(S), doc = async (r) => (await r).json();
  const kh = (v, t) => doc(qtKhoaHoc(A, v, 'POST', { khoa: KHOA, ...t }, AI)), nh = (v, t) => doc(qtNganHang(A, v, 'POST', { bo: BO, ...t }, AI));
  const n0 = await kh('nhap', { tep }); if (n0.loi) throw new Error(n0.loi);
  let kho = null; try { const db = window.claude && (await han(window.claude.use('db'), 20000)); if (db) { const c = db.collection('duyet'), s = await han(c.get(), 15000), theo = new Map([...(await kh('muc')).muc.map((m) => [m.loai + '|' + m.d.ma, m.pb]), ...(await nh('cau')).cau.map((q) => ['cau|' + q.id, q.pb])]);
    for (const x of s.docs.map((d) => d.data())) { let pb = theo.get(x.loai + '|' + x.ma); if (!pb) continue; const cau = x.loai === 'cau', g = cau ? nh : kh, chung = { loai: x.loai, ma: x.ma };
      if (x.d) { const r = await g('sua', { ...chung, pb, ...(cau ? { cau: x.d } : { d: x.d }) }); if (r.pb) pb = r.pb; } if (x.nguon) await kh('nguon', { ...chung, pb, nguon: x.nguon, nguon_ghi: x.nguon_ghi }); if (x.kq !== 'cho') await g('duyet', { ...chung, pb, kq: x.kq, thi: x.thi, ghi: x.ghi }); } kho = c; } } catch (e) { kho = null; }
  if (!kho) bao('Trang chưa nối được chỗ lưu nên chưa duyệt được. Xin Thầy tải lại trang.', 1);
  // Kiểm trên máy trước, lưu xong mới báo "đã duyệt"; chưa lưu được thì nói thật
  const luu = async (loai, ma, them) => { if (!kho) throw 0; const d = kho.doc(loai + '_' + ma), cu = await han(d.get(), 15000), x = cu.exists ? cu.data() : {}; await han(d.set({ loai, ma, kq: 'cho', ghi: '', thi: 0, d: null, nguon: '', nguon_ghi: '', ...x, ...them, luc: Date.now() }), 15000); };
  const LOI = () => tra({ loi: 'Chưa lưu được. Xin Thầy kiểm tra mạng rồi bấm lại.' }, 503), SAU = () => tra({ loi: 'Việc này làm trên web thật, sau khi Thầy duyệt xong.' }, 409);
  const quanTri = async (ham, loai, v, m, t) => {
    if (['', 'muc', 'cau', 'nhat-ky'].includes(v)) return ham(A, v, m, t, AI); if (!['duyet', 'sua', 'nguon'].includes(v)) return SAU(); if (!kho) return LOI();
    // Nội dung có liều lượng, câu thiếu đáp án…: máy chủ từ chối thì không lưu gì cả
    const bang = loai ? 'nh_cau' : 'kh_muc', cu = await A.all('SELECT * FROM ' + bang), r = await ham(A, v, m, t, AI); if (!r.ok) return r;
    try { await luu(loai || t.loai, t.ma, v === 'sua' ? { d: loai ? t.cau : t.d, kq: 'cho', ghi: '' } : v === 'nguon' ? { nguon: t.nguon, nguon_ghi: t.nguon_ghi || '' } : { kq: t.kq, thi: t.thi ? 1 : 0, ghi: t.ghi || '' }); return r; } catch (e) { await chep(A, bang, cu); return LOI(); }
  };
  const chep = async (K, b, ds) => { await K.run('DELETE FROM ' + b); for (const r of ds) { const c = Object.keys(r); await K.run('INSERT INTO ' + b + '(' + c.join(',') + ') VALUES(' + c.map(() => '?').join(',') + ')', ...c.map((x) => r[x])); } };
  // Bản học viên dùng nội dung mới nhất và coi như đã duyệt hết, để Thầy thấy trọn khóa
  const sangB = async () => { for (const b of BANG) await chep(B, b, await A.all('SELECT * FROM ' + b)); await B.run("DELETE FROM kh_muc WHERE hien_tai=0"); await B.run("UPDATE kh_muc SET tt='duyet'"); await B.run('UPDATE kh_khoa SET mo=1'); await B.run("UPDATE nh_cau SET tt='duyet', on_tap=1, thi=0 WHERE hien_tai=1"); await B.run('UPDATE nh_bo SET mo=1, thi=0'); };
  window.fetch = async (u, o = {}) => {
    const p = String(u && u.url ? u.url : u).match(/\\/api\\/thuc-hanh\\/(.*)$/); if (!p) return goc(u, o); const t = o.body ? JSON.parse(o.body) : {}, m = o.method || 'GET', v = p[1], sau = (x) => v.slice(x.length).replace(/^\\//, ''), HV = [{ v: '${NHOM}', tt: 'duyet' }];
    if (v.startsWith('qt/khoa-hoc')) return quanTri(qtKhoaHoc, '', sau('qt/khoa-hoc'), m, t);
    if (v.startsWith('qt/ngan-hang')) return quanTri(qtNganHang, 'cau', sau('qt/ngan-hang'), m, t);
    if (v.startsWith('khoa-hoc/')) return khoaHoc(B, { id: 'xem-thu' }, sau('khoa-hoc'), m, t, HV);
    if (v.startsWith('on-tap/')) return onTap(B, { id: 'xem-thu' }, sau('on-tap'), m, t, HV);
    return tra({ loi: 'Không có chức năng này.' }, 404);
  };
  const nap = (f) => new Promise((k, x) => { const s = document.createElement('script'); s.src = f; s.onload = k; s.onerror = x; document.body.append(s); }), MAN = ['bai', 'cau', 'hv', 'on'], da = {};
  const moi = (m) => { const e = $('#xt-' + m + '>div'), c = e.cloneNode(false); c.setAttribute('aria-busy', 'true'); e.replaceWith(c); };
  const sang = async (m) => {
    for (const x of MAN) $('#xt-' + x).hidden = x !== m; for (const b of document.querySelectorAll('.xt button')) b.setAttribute('aria-pressed', String(b.dataset.m === m || (m === 'on' && b.dataset.m === 'hv'))); $('#xt-nhan').hidden = m !== 'hv' && m !== 'on';
    if (m === 'hv') { await sangB(); if (location.hash) history.replaceState(null, '', location.pathname); moi('hv'); await nap('khoa-hoc.js'); } else if (m === 'on') { moi('on'); await nap('on-tap.js'); } else if (!da[m]) { da[m] = 1; await nap(m === 'bai' ? 'quan-tri-khoa-hoc.js' : 'quan-tri-ngan-hang.js'); } window.scrollTo(0, 0);
  };
  for (const b of document.querySelectorAll('.xt button')) b.onclick = () => sang(b.dataset.m);
  document.addEventListener('click', (e) => { const a = e.target.closest && e.target.closest('a'), h = a && a.getAttribute('href'); if (h === '#xt-lam-thu' || h === '#xt-ve-khoa' || h === '/quan-tri/ngan-hang/') { e.preventDefault(); sang(h === '#xt-lam-thu' ? 'on' : h === '#xt-ve-khoa' ? 'hv' : 'cau'); } }, true);
  await sang('bai'); document.documentElement.dataset.xong = '1';
} catch (e) { bao('Trang chưa mở được. Xin Thầy tải lại. (' + e.message + ')', 1); }
`);
const khung = (id, them, an) => `<section class="ot" id="xt-${id}"${an ? ' hidden' : ''}><div class="ot__khung" ${them} aria-busy="true"><p>Đang mở…</p></div></section>`;
fs.writeFileSync(ra + '/index.html', `<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>Duyệt khóa ${GON}</title>
<meta name="claude:search" content="Bản nội bộ để Thầy Nhơn duyệt khóa ${TEN}: duyệt từng bài, phần chấm thực hành, câu hỏi ôn tập; có phần xem như học viên.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap">
<link rel="stylesheet" href="on-tap.css"><link rel="stylesheet" href="khoa-hoc.css">
<style>:root{color-scheme:light;${bien}}*{box-sizing:border-box}body{margin:0;background:var(--tn-giay);color:#26332C;font:16px/1.55 "Be Vietnam Pro",system-ui,sans-serif}[hidden]{display:none!important}html{scroll-padding-top:12px}
.xt{background:#1F4730;color:#fff;padding:10px 12px}.xt div{max-width:900px;margin:auto;display:flex;gap:6px}.xt button{flex:1;min-height:48px;padding:6px;border:1px solid #fff9;border-radius:12px;background:none;color:#fff;font:600 15px/1.25 "Be Vietnam Pro",system-ui,sans-serif;cursor:pointer}.xt [aria-pressed=true]{background:#fff;color:#1F4730}.xt button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.xt p{max-width:900px;margin:8px auto 0;font-size:15px}#xt-bao.loi{background:#FCEBE8;color:#7E2A22;padding:10px 12px;border-radius:10px}
#xt-bai .nh-tab :is([data-tab=th],[data-tab=mo],[data-tab=nhap],[data-tab=nk]),#xt-cau .nh-tab button:nth-child(n+3){display:none}.ot{min-height:0}</style></head><body>
<header class="xt"><div role="group" aria-label="Chọn phần xem"><button type="button" data-m="bai" aria-pressed="true">Duyệt bài</button><button type="button" data-m="cau" aria-pressed="false">Duyệt câu hỏi</button><button type="button" data-m="hv" aria-pressed="false">Xem như học viên</button></div>
<p id="xt-nhan" hidden>Bản nội bộ, hiện cả bài chưa duyệt. Phần học thử mất khi tải lại trang.</p><p id="xt-bao" role="status" hidden></p></header>
<main>${khung('bai', 'data-qt-khoa')}${khung('cau', 'data-ngan-hang', 1)}${khung('hv', `data-khoa-hoc="${T.course_id}" data-ten="${TEN}" data-de='{"${DE}":"#xt-lam-thu"}'`, 1)}${khung('on', `data-on-tap="${DE}" data-ten="${TEN_ON}" data-ve="#xt-ve-khoa"`, 1)}</main>
<script src="sql-asm.js"></script><script type="module" src="xem-thu.js"></script></body></html>`);
console.log('Đã đóng gói vào', ra);
