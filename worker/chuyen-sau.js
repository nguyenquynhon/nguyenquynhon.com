// App Đồng hành sức khỏe · vai trò và tài liệu chuyên sâu (Thầy Nhơn giao 02/01/2027).
// Thành viên cộng đồng vào ngay, không thấy tài liệu. Vai trò chuyên môn chờ Thầy Nhơn duyệt; duyệt rồi chỉ mở được phần nền chung và nhóm của mình.
// 'gv' (giảng viên) chỉ Admin cấp: xem mọi nhóm, cả bài chưa mở. Quyền kiểm ở đây, mỗi lần mở bài; trình duyệt không tự mở được.
// KHO MÃ NGUỒN LÀ CÔNG KHAI: không đưa nội dung bài học vào kho. Bài nằm trong bảng app_tai_lieu, soạn ở /quan-tri/#app.
import { khoaCuaNhom } from './khoa-hoc.js';
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').slice(0, n).trim();

// NHÓM HỌC (Thầy Nhơn 02/01/2027: sẽ còn nhiều nhóm khác): nhóm và phần nằm trong bảng app_nhom, Thầy thêm sửa ở trang quản trị. KHUNG chỉ gieo lần đầu.
// Mỗi phần có số riêng (i) không đổi, nên đổi tên hay xếp lại thứ tự không làm lạc bài. 'chung' là nền chung, ai có một nhóm còn hạn thì xem được.
// HỌC THEO THỨ TỰ: chưa đạt một trắc nghiệm thì mọi bài đứng sau trong nhóm đều khóa. QUYỀN: mãi mãi (han trống) hoặc tới hết một ngày; lịch sử cấp ở app_cap_quyen.
const GIEO = [
  ['chung', 'Nền chung', 'Mọi vai trò chuyên môn đều học', 0],
  ['ytl', 'Huấn luyện viên Yoga trị liệu', 'Bài học và trắc nghiệm Yoga trị liệu', 1],
  ['tn', 'Kỹ thuật viên chăm sóc sức khỏe tự nhiên', 'Ăn uống, vận động, lối sống', 1],
  ['yhct', 'Kỹ thuật viên chăm sóc sức khỏe theo y học cổ truyền', 'Xoa bóp, ấn huyệt, dưỡng sinh', 1],
];
export const KHUNG = {
  chung: ['Đạo đức và giới hạn nghề', 'An toàn, khi nào mời đi khám', 'Hỏi thăm và quan sát trước khi chăm sóc', 'Ghi chép và giữ kín thông tin'],
  ytl: ['Giải phẫu chức năng', 'Quan sát tư thế và vận động', 'Yoga cho cổ, vai, gáy', 'Yoga cho lưng và hông', 'Yoga cho gối và các khớp', 'Hơi thở và thư giãn', 'Y học cổ truyền trong Yoga', 'Soạn lộ trình cho một người và cả lớp'],
  tn: ['Nguyên lý chăm sóc tự nhiên', 'Ăn uống lành mạnh', 'Vận động và nghỉ ngơi', 'Hơi thở và thư giãn', 'Hiểu tạng thể mỗi người', 'Chăm sóc tại nhà', 'Đồng hành thay đổi thói quen'],
  yhct: ['Âm dương, ngũ hành', 'Tạng phủ và kinh lạc', 'Nhận diện thể trạng', 'Kỹ thuật xoa bóp', 'Huyệt thường dùng và cách ấn', 'Chăm sóc theo từng vùng', 'Dưỡng sinh hằng ngày', 'Một buổi chăm sóc trọn vẹn'],
};
const DAT = 80;  // phần trăm câu đúng để ghi là đạt

// Trắc nghiệm viết bằng chữ thường: dòng đầu là câu hỏi, "- " là đáp án, "* " là đáp án đúng, "> " là lời giải thích; cách một dòng trống là câu mới
export function docTN(s) {
  const ra = [];
  for (const k of String(s || '').replace(/\r/g, '').split(/\n\s*\n/)) {
    const c = { h: '', ds: [], d: -1, vi: '' };
    for (const x of k.split('\n').map((z) => z.trim()).filter(Boolean)) {
      if (/^[-*]\s/.test(x)) { if (x[0] === '*') c.d = c.d < 0 ? c.ds.length : -2; c.ds.push(x.slice(1).trim()); } else if (x[0] === '>') c.vi += (c.vi ? ' ' : '') + x.slice(1).trim(); else c.h += (c.h ? ' ' : '') + x;
    }
    if (c.h || c.ds.length) ra.push(c);
  }
  return ra;
}
export const saiTN = (cau) => { if (!cau.length) return 'Chưa có câu hỏi nào.'; const i = cau.findIndex((c) => !c.h || c.ds.length < 2 || c.d < 0); return i < 0 ? '' : `Câu ${i + 1} cần có câu hỏi, từ hai đáp án, và đúng một đáp án bắt đầu bằng dấu *.`; };

export async function dsNhom(kho) {
  const doc = async () => (await kho.all('SELECT ma,ten,mo_ta,phan,nhan FROM app_nhom ORDER BY rowid')).map((n) => ({ ...n, phan: JSON.parse(n.phan) }));
  const ds = await doc(); if (ds.length) return ds;
  for (const [ma, ten, mt, nhan] of GIEO) await kho.run('INSERT INTO app_nhom(ma,ten,mo_ta,phan,nhan) VALUES(?,?,?,?,?)', ma, ten, mt, JSON.stringify(KHUNG[ma].map((t, i) => ({ i, t }))), nhan);
  return doc();
}
// Nhóm học riêng của một khóa (worker/khoa-hoc.js): nhập khóa thì tạo nhóm, chưa nhận đăng ký; mở khóa thì nhận đăng ký.
export async function nhomKhoa(kho, n, mo) {
  const ds = await dsNhom(kho); if (n.ten && !ds.some((x) => x.ma === n.ma)) await kho.run('INSERT INTO app_nhom(ma,ten,mo_ta,phan,nhan) VALUES(?,?,?,?,0)', n.ma, n.ten, n.mo_ta || '', '[]');
  if (mo) await kho.run("UPDATE app_nhom SET nhan=1 WHERE ma=? AND ma<>'chung'", n.ma);
}
// Tên nhóm cho app (ai cũng đọc được, không có nội dung bài)
export const nhomApp = async (kho) => (await dsNhom(kho)).map(({ ma, ten, mo_ta, nhan }) => ({ ma, ten, mo_ta, nhan }));
const BAI_XEP = 'SELECT * FROM app_tai_lieu ORDER BY thu_tu, loai, rowid';
const capCua = (kho, uid) => kho.all('SELECT vai,han,ghi,luc,boi FROM app_cap_quyen WHERE user_id=? ORDER BY id DESC', uid);
export async function vaiCua(kho, uid, them) {
  const cap = await capCua(kho, uid);
  return (await kho.all('SELECT vai AS v, tt, hoc, xin_luc FROM app_vai_tro WHERE user_id=?', uid)).map((x) => { const c = cap.filter((y) => y.vai === x.v), han = x.tt === 'duyet' && c[0] && c[0].han; return { v: x.v, tt: x.tt, ...(han && { han }), ...(them && { hoc: x.hoc, xin_luc: x.xin_luc, cap: c.slice(0, 12) }) }; });
}
// Người dùng tự chọn: cộng đồng thì ghi luôn, chuyên môn thì chờ duyệt. Đã duyệt thì giữ nguyên.
export async function xinVai(kho, uid, x) {
  if (!x || (x.vai !== 'cong-dong' && !(await dsNhom(kho)).some((n) => n.ma === x.vai && n.nhan))) return;
  const cu = (await kho.all('SELECT tt FROM app_vai_tro WHERE user_id=? AND vai=?', uid, x.vai))[0]; if (cu && ['cho', 'duyet'].includes(cu.tt)) return;
  await kho.run('INSERT INTO app_vai_tro(user_id,vai,tt,hoc,xin_luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,vai) DO UPDATE SET tt=excluded.tt, hoc=excluded.hoc, xin_luc=excluded.xin_luc, duyet_luc=NULL, duyet_boi=NULL', uid, x.vai, x.vai === 'cong-dong' ? 'duyet' : 'cho', chu(x.hoc, 160), Date.now());
}
async function quyen(kho, uid, nhom) {
  const d = (await vaiCua(kho, uid)).filter((x) => x.tt === 'duyet'), con = d.filter((x) => !x.han || x.han > Date.now()), gv = con.some((x) => x.v === 'gv'), rieng = nhom.map((n) => n.ma).filter((n) => n !== 'chung');
  const n = gv ? rieng : rieng.filter((m) => con.some((x) => x.v === m));
  return { gv, nhom: n.length ? ['chung', ...n] : [], het: d.length > con.length, han: Object.fromEntries(con.filter((x) => x.han).map((x) => [x.v, x.han])) };
}
const dat = (r) => !!(r && r.tong && r.diem * 100 >= DAT * r.tong);
// Bài của một nhóm theo đúng thứ tự phần, kèm dấu khóa. Bài từng làm rồi thì không khóa lại, kể cả khi sau này Thầy thêm trắc nghiệm ở phần trước.
function xepBai(n, tat, xong, gv) {
  const ds = n.phan.flatMap((p) => tat.filter((b) => b.nhom === n.ma && b.phan === p.i && (b.mo || gv))), cuoi = ds.reduce((m, b, i) => (xong[b.id] ? i : m), -1);
  let cho = ''; return ds.map((b, i) => { const khoa = !gv && cho && i > cuoi ? cho : ''; if (b.loai === 'tn' && !dat(xong[b.id]) && !cho) cho = b.ten; return { b, khoa }; });
}
export async function chuyenSau(kho, u, viec, t) {
  const ds = await dsNhom(kho), q = await quyen(kho, u.id, ds);
  if (!q.nhom.length) return loi(q.het ? 'Quyền xem của bạn đã hết hạn. Xin nhắn Thầy Nhơn để được gia hạn.' : 'Phần này dành cho vai trò chuyên môn đã được Thầy Nhơn duyệt.', 403);
  const tat = await kho.all(BAI_XEP), xong = Object.fromEntries((await kho.all('SELECT bai,diem,tong FROM app_hoc WHERE user_id=?', u.id)).map((r) => [r.bai, r])), cua = ds.filter((n) => q.nhom.includes(n.ma)).map((n) => ({ n, bai: xepBai(n, tat, xong, q.gv) }));
  if (viec === 'hoc') {
    const khoa = Object.fromEntries(await Promise.all(cua.map(async ({ n }) => [n.ma, await khoaCuaNhom(kho, n.ma)])));  // khóa học có trang riêng (worker/khoa-hoc.js)
    return json({ gv: q.gv, nhom: cua.map(({ n, bai }) => ({ n: n.ma, ten: n.ten, ...(khoa[n.ma].length && { khoa: khoa[n.ma] }), ...(q.han[n.ma] && !q.gv && { han: q.han[n.ma] }), phan: n.phan.map((p) => ({ ten: p.t, bai: bai.filter((x) => x.b.phan === p.i).map(({ b, khoa }) => ({ id: b.id, loai: b.loai, ten: b.ten, mo: b.mo, ...(khoa && { khoa }) })) })).filter((p) => q.gv || p.bai.length) })),
      xong: Object.fromEntries(Object.values(xong).map((r) => [r.bai, r.tong ? [r.diem, r.tong, dat(r) ? 1 : 0] : 1])) });
  }
  const o = cua.flatMap(({ n, bai }) => bai.map((x) => ({ ...x, n }))).find((x) => x.b.id === String(t.id || '')), b = o && o.b;
  if (!b) return loi('Không tìm thấy bài này, hoặc bạn chưa có quyền xem.', 404);
  if (o.khoa) return loi(`Bài này mở sau khi bạn đạt trắc nghiệm "${o.khoa}".`, 423);
  const cau = b.loai === 'tn' ? docTN(b.noi_dung) : null, ghi = (d, n) => kho.run('INSERT INTO app_hoc(user_id,bai,diem,tong,luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,bai) DO UPDATE SET diem=MAX(excluded.diem,COALESCE(app_hoc.diem,0)), tong=excluded.tong, luc=excluded.luc', u.id, b.id, d, n, Date.now());
  if (viec === 'hoc-bai') return json({ id: b.id, nhom: b.nhom, loai: b.loai, ten: b.ten, phan: o.n.phan.find((p) => p.i === b.phan).t, ten_nhom: o.n.ten, can: DAT, ...(cau ? { cau: cau.map((c) => ({ h: c.h, ds: c.ds })) } : { noi_dung: b.noi_dung }) });
  if (viec === 'hoc-xong' && !cau) { await ghi(null, null); return json({ ok: true }); }
  if (viec === 'hoc-cham' && cau) {
    const tl = Array.isArray(t.tl) ? t.tl : [], dung = cau.filter((c, i) => tl[i] === c.d).length;
    await ghi(dung, cau.length); const qua = dung * 100 >= DAT * cau.length;
    return json({ dung, tong: cau.length, dat: qua, can: DAT, cau: cau.map((c, i) => (qua ? { d: c.d, vi: c.vi } : { sai: tl[i] !== c.d })) });  // chưa đạt thì chỉ báo câu sai, không lộ đáp án
  }
  return loi('Không có chức năng này.', 404);
}
// Quản trị (chỉ Admin, đã kiểm ở thuc-hanh.js)
export async function qtChuyenSau(kho, viec, phuong, t, ai) {
  if (viec === 'vai-tro' && phuong === 'POST') {
    if ((t.vai !== 'gv' && !(await dsNhom(kho)).some((n) => n.ma === t.vai && n.ma !== 'chung')) || !['duyet', 'tu-choi', 'ngung'].includes(t.tt)) return loi('Dữ liệu chưa đúng.');
    if (!(await kho.all('SELECT 1 FROM users WHERE id=?', String(t.uid || ''))).length) return loi('Không tìm thấy người này.', 404);
    let han = null;
    if (t.tt === 'duyet' && t.han !== 'mai') { han = /^20\d{2}-\d{2}-\d{2}$/.test(t.han || '') ? Date.parse(t.han + 'T23:59:59+07:00') : NaN; if (!(han > Date.now())) return loi('Xin chọn thời hạn: mãi mãi, hoặc tới một ngày sau hôm nay.'); }
    await kho.run('INSERT INTO app_vai_tro(user_id,vai,tt,hoc,xin_luc,duyet_luc,duyet_boi) VALUES(?,?,?,?,?,?,?) ON CONFLICT(user_id,vai) DO UPDATE SET tt=excluded.tt, duyet_luc=excluded.duyet_luc, duyet_boi=excluded.duyet_boi', t.uid, t.vai, t.tt, '', Date.now(), Date.now(), ai);
    if (t.tt === 'duyet') await kho.run('INSERT INTO app_cap_quyen(user_id,vai,han,ghi,luc,boi) VALUES(?,?,?,?,?,?)', t.uid, t.vai, han, chu(t.ghi, 160), Date.now(), ai);
    return json({ ok: true });
  }
  if (viec === 'tai-lieu' && phuong === 'GET') return json({ nhom: await dsNhom(kho), ds: await kho.all(BAI_XEP) });
  if (viec === 'nhom' && phuong === 'POST') {
    const ds = await dsNhom(kho), cu = ds.find((n) => n.ma === t.ma), ten = chu(t.ten, 80), gui = (Array.isArray(t.phan) ? t.phan : []).slice(0, 60).map((p) => ({ i: p && Number.isInteger(p.i) ? p.i : -1, t: chu(p && p.t, 120) })).filter((p) => p.t);
    if (t.ma && !cu) return loi('Không tìm thấy nhóm này.', 404);
    if (!ten || !gui.length) return loi('Xin ghi tên nhóm và ít nhất một phần học.');
    if (ds.some((n) => n !== cu && n.ten.toLowerCase() === ten.toLowerCase())) return loi('Đã có nhóm trùng tên này.');
    const co = cu ? cu.phan.map((p) => p.i) : []; let sau = Math.max(-1, ...co) + 1; const da = new Set();
    const phan = gui.map((p) => { const i = co.includes(p.i) && !da.has(p.i) ? p.i : sau++; da.add(i); return { i, t: p.t }; });
    for (const p of cu ? cu.phan : []) if (!da.has(p.i) && (await kho.all('SELECT 1 FROM app_tai_lieu WHERE nhom=? AND phan=? LIMIT 1', cu.ma, p.i)).length) return loi(`Phần "${p.t}" đang có bài. Xin chuyển hoặc xóa bài trong phần ấy trước.`);
    const ma = cu ? cu.ma : 'n' + crypto.randomUUID().slice(0, 8);
    await kho.run('INSERT INTO app_nhom(ma,ten,mo_ta,phan,nhan) VALUES(?,?,?,?,?) ON CONFLICT(ma) DO UPDATE SET ten=excluded.ten, mo_ta=excluded.mo_ta, phan=excluded.phan, nhan=excluded.nhan', ma, ten, chu(t.mo_ta, 120), JSON.stringify(phan), ma !== 'chung' && t.nhan ? 1 : 0);
    return json({ ok: true, ma });
  }
  if (viec === 'nhom-xoa' && phuong === 'POST') {
    const ma = String(t.ma || ''); if (GIEO.some((g) => g[0] === ma)) return loi('Nhóm ban đầu không xóa được. Thầy có thể đổi tên hoặc tắt nhận đăng ký.');
    if ((await kho.all('SELECT 1 FROM app_tai_lieu WHERE nhom=? LIMIT 1', ma)).length || (await kho.all('SELECT 1 FROM app_vai_tro WHERE vai=? LIMIT 1', ma)).length) return loi('Nhóm đang có bài hoặc có học viên nên chưa xóa được.');
    await kho.run('DELETE FROM app_nhom WHERE ma=?', ma); return json({ ok: true });
  }
  if (viec === 'tai-lieu' && phuong === 'POST') {
    const b = { nhom: t.nhom, phan: +t.phan, loai: t.loai, ten: chu(t.ten, 120), nd: chu(t.noi_dung, 60000), tt: Math.max(0, Math.min(999, Math.floor(+t.thu_tu) || 0)) };
    if (!(await dsNhom(kho)).some((n) => n.ma === b.nhom && n.phan.some((p) => p.i === b.phan)) || !['bai', 'tn'].includes(b.loai)) return loi('Xin chọn nhóm, phần và loại bài.');
    if (!b.ten || !b.nd) return loi('Xin ghi tên bài và nội dung.');
    const sai = b.loai === 'tn' ? saiTN(docTN(b.nd)) : ''; if (sai) return loi(sai);
    const id = t.id && (await kho.all('SELECT 1 FROM app_tai_lieu WHERE id=?', String(t.id))).length ? String(t.id) : crypto.randomUUID();
    await kho.run('INSERT INTO app_tai_lieu(id,nhom,phan,loai,ten,noi_dung,thu_tu,mo,updated_at) VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET nhom=excluded.nhom, phan=excluded.phan, loai=excluded.loai, ten=excluded.ten, noi_dung=excluded.noi_dung, thu_tu=excluded.thu_tu, mo=excluded.mo, updated_at=excluded.updated_at', id, b.nhom, b.phan, b.loai, b.ten, b.nd, b.tt, t.mo ? 1 : 0, Date.now());
    return json({ ok: true, id });
  }
  if (viec === 'tai-lieu-xoa' && phuong === 'POST') { await kho.run('DELETE FROM app_hoc WHERE bai=?', String(t.id || '')); await kho.run('DELETE FROM app_tai_lieu WHERE id=?', String(t.id || '')); return json({ ok: true }); }
  return null;
}
