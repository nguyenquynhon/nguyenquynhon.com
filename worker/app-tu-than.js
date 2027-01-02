// App Đồng hành sức khỏe (/app/, Thầy Nhơn giao 01/01/2027): hồ sơ + nhật ký từng ngày, đồng bộ nhiều máy.
// Chạy trong Durable Object ThucHanh, dùng chung tài khoản. Đường dẫn: app/dong-bo, app/xoa. Bảng app_ho_so, app_ngay (migration 0006).
// Mọi truy vấn lọc theo user_id của phiên. Quản trị (qtApp, chỉ Admin) thấy thông tin đăng ký; kết quả giải mã, tự đánh giá và số ngày tập CHỈ hiện
// khi người ấy tự bấm chia sẻ để được tư vấn (dh). Chữ viết tay (ghi) chỉ hiện khi người ấy bật thêm ô riêng (dg).
import { nhomApp, vaiCua, xinVai, chuyenSau, qtChuyenSau } from './chuyen-sau.js';
import { xoaLuuTam } from './luu-tam.js';
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const RE_NGAY = /^20\d{2}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/, RE_MA = /^[a-z0-9-]{1,40}$/i, LAM_TOI_DA = 80, NGAY_MOI_LAN = 400;
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').slice(0, n);
const so = (v, tran) => Math.max(0, Math.min(tran, Math.floor(+v) || 0));
const gio = () => Date.now();

// Chỉ giữ những ô app dùng; lạ thì bỏ
export function sachNgay(n) {
  if (!n || typeof n !== 'object') return null;
  const ra = { s: so(n.s, gio() + 864e5), lam: [] };
  for (const x of Array.isArray(n.lam) ? n.lam.slice(0, LAM_TOI_DA) : []) {
    if (!x || !RE_MA.test(x.i || '') || !RE_MA.test(x.b || '')) continue;
    const y = { i: x.i, b: x.b };
    if (/^\d{1,2}:\d{2}$/.test(x.g || '')) y.g = x.g;
    for (const k of ['t', 'c', 'n', 'k']) if (RE_MA.test(x[k] || '')) y[k] = x[k];
    for (const k of ['p', 'm']) if (x[k]) y[k] = so(x[k], 600);
    ra.lam.push(y);
  }
  ra.bo = (Array.isArray(n.bo) ? n.bo : []).filter((x) => RE_MA.test(x || '')).slice(0, 200);
  for (const k of ['ngu', 'nguoi', 'long', 'day']) if (RE_MA.test(n[k] || '')) ra[k] = n[k];
  ra.noi = (Array.isArray(n.noi) ? n.noi : []).filter((x) => RE_MA.test(x || '')).slice(0, 8);
  ra.cho = (Array.isArray(n.cho) ? n.cho : []).filter((x) => RE_MA.test(x || '')).slice(0, 12);
  for (const k of ['ghi', 'tri', 'on']) if (n[k]) ra[k] = chu(n[k], 2000);  // tri: điều nhận ra, on: điều biết ơn; quản trị không xem được hai ô này
  return ra;
}
// Hai máy cùng ghi một ngày: gộp các lần tập, ô khác lấy bản sửa sau
export function gopNgay(a, b) {
  const [cu, moi] = (a.s || 0) <= (b.s || 0) ? [a, b] : [b, a], bo = [...new Set([...(a.bo || []), ...(b.bo || [])])], lam = new Map();
  for (const x of [...(cu.lam || []), ...(moi.lam || [])]) if (!bo.includes(x.i)) lam.set(x.i, { ...lam.get(x.i), ...x });
  return { ...moi, bo, lam: [...lam.values()].sort((x, y) => (x.g || '').padStart(5, '0').localeCompare((y.g || '').padStart(5, '0'))) };
}
const HANH = ['Mộc', 'Hỏa', 'Thổ', 'Kim', 'Thủy'], GM_TOI_DA = 24;
// Lịch sử giải mã: lối (so: thần số học, dy: Đông y), các tạng nên chăm, điểm năm tạng nếu có
const sachGM = (ds) => (Array.isArray(ds) ? ds : []).filter((x) => x && so(x.t, 9e15) && ['so', 'dy'].includes(x.l)).map((x) => ({ t: so(x.t, 9e15), l: x.l, v: (Array.isArray(x.v) ? x.v : []).filter((h) => HANH.includes(h)).slice(0, 5), ...(x.d && typeof x.d === 'object' && { d: Object.fromEntries(HANH.map((h) => [h, so(x.d[h], 8)])) }), ...(x.kham && { kham: so(x.kham, 2) }) }));
const gopGM = (a, b) => [...new Map([...(a || []), ...(b || [])].map((x) => [x.t, x])).values()].sort((x, y) => x.t - y.t).slice(-GM_TOI_DA);
// Bản app cũ không gửi ô nào thì ô ấy giữ nguyên
function sachHoSo(h, cu = {}) {
  const ra = { ...cu, s: so(h.s, gio() + 864e5) };
  for (const [k, n] of [['ten', 60], ['phapDanh', 60], ['loi', 120], ['tinh', 40], ['diaChi', 160]]) if (k in h || !(k in ra)) ra[k] = chu(h[k], n).trim();
  if ('sinh' in h || !('sinh' in ra)) ra.sinh = /^(19|20)\d{2}-\d{2}-\d{2}$/.test(h.sinh || '') ? h.sinh : '';
  if ('sdt' in h) ra.sdt = /^(0\d{9}|\+\d{9,15})$/.test(h.sdt || '') ? h.sdt : '';
  if ('gioi' in h) ra.gioi = ['nu', 'nam'].includes(h.gioi) ? h.gioi : '';
  for (const k of ['dy', 'lh', 'dh', 'dg']) if (k in h) { const v = h[k] ? 1 : 0; if (v && !ra[k]) ra[`${k}Luc`] = gio(); if (!v) delete ra[`${k}Luc`]; ra[k] = v; }
  // Cho phép lưu nhật ký (nk): người dùng tự chọn, máy nào chọn SAU thì theo máy ấy (nkT); ghi lại lúc cho phép, lúc thôi để đối chiếu
  if ('nk' in h && [0, 1].includes(h.nk) && so(h.nkT, gio() + 864e5) >= (ra.nkT || 0)) { if (ra.nk !== h.nk) ra[h.nk ? 'nkLuc' : 'nkThoi'] = gio(); ra.nk = h.nk; ra.nkT = so(h.nkT, gio() + 864e5); }
  if ('gm' in h) ra.gm = gopGM(cu.gm, sachGM(h.gm));
  if (!choLuu(ra)) { ra.gm = []; for (const k of ['dh', 'dg']) if (ra[k]) { ra[k] = 0; delete ra[`${k}Luc`]; } }
  return ra;
}
// Chưa chọn nk là người đăng ký trước 02/01/2027: họ đã đánh dấu ô đồng ý lưu nhật ký (dy)
export const choLuu = (h) => !!h && (h.nk === undefined ? !!h.dy : h.nk === 1);
export async function appTuThan(kho, u, viec, phuong, t) {
  if (phuong !== 'POST') return json({ loi: 'Không có chức năng này.' }, 404);
  if (viec === 'xoa') { if (t.xac_nhan !== 'XOA') return json({ loi: 'Thiếu xác nhận.' }, 400); await kho.run('DELETE FROM app_ngay WHERE user_id=?', u.id); await xoaLuuTam(kho, u.id); const h = (await kho.all('SELECT data FROM app_ho_so WHERE user_id=?', u.id))[0]; if (h) await kho.run('UPDATE app_ho_so SET data=? WHERE user_id=?', JSON.stringify({ ...JSON.parse(h.data), gm: [] }), u.id); return json({ ok: true }); }
  if (viec === 'hoi') {
    const nd = chu(t.noi_dung, 900).trim(); if (!nd) return json({ loi: 'Xin ghi câu hỏi trước.' }, 400);
    if ((await kho.all('SELECT COUNT(*) AS n FROM app_hoi WHERE user_id=? AND created_at>?', u.id, gio() - 864e5))[0].n >= 5) return json({ loi: 'Hôm nay bạn đã gửi 5 câu. Xin gửi tiếp vào ngày mai, hoặc gọi 0915.472.315.' }, 429);
    await kho.run('INSERT INTO app_hoi(id,user_id,chu_de,noi_dung,xong,created_at) VALUES(?,?,?,?,0,?)', crypto.randomUUID(), u.id, chu(t.chu_de, 40).trim(), nd, gio());
    return json({ ok: true });
  }
  if (viec.startsWith('hoc')) return chuyenSau(kho, u, viec, t);
  if (viec !== 'dong-bo') return json({ loi: 'Không có chức năng này.' }, 404);
  const gui = Object.entries(t.ngay && typeof t.ngay === 'object' ? t.ngay : {});
  if (gui.length > NGAY_MOI_LAN) return json({ loi: `Mỗi lần gửi tối đa ${NGAY_MOI_LAN} ngày.` }, 413);
  // mốc luôn tăng, không để hai lần ghi trùng mốc
  const cuoi = (await kho.all('SELECT MAX(updated_at) AS m FROM app_ngay WHERE user_id=?', u.id))[0].m || 0, moc = Math.max(gio(), cuoi + 1);
  const ghiNgay = async () => { for (const [k, v] of gui) {
    const n = RE_NGAY.test(k) && sachNgay(v); if (!n) continue;
    const cu = (await kho.all('SELECT data FROM app_ngay WHERE user_id=? AND ngay=?', u.id, k))[0];
    await kho.run('INSERT INTO app_ngay(user_id,ngay,data,updated_at) VALUES(?,?,?,?) ON CONFLICT(user_id,ngay) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', u.id, k, JSON.stringify(cu ? gopNgay(JSON.parse(cu.data), n) : n), moc);
  } };
  let hs = (await kho.all('SELECT data FROM app_ho_so WHERE user_id=?', u.id))[0]; hs = hs ? JSON.parse(hs.data) : null;
  if (t.ho_so && typeof t.ho_so === 'object') {
    const m = sachHoSo(t.ho_so, hs || {});
    if (!hs || m.s >= hs.s) {
      hs = m; await kho.run('INSERT INTO app_ho_so(user_id,data,updated_at) VALUES(?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', u.id, JSON.stringify(m), moc);
      if (m.ten) await kho.run('UPDATE users SET ten_hien_thi=? WHERE id=?', m.ten, u.id);
    }
  }
  // Chưa cho phép thì máy chủ không nhận nhật ký; đổi sang không cho phép thì xóa phần đã lưu
  if (choLuu(hs)) await ghiNgay(); else if (hs && hs.nk === 0) await kho.run('DELETE FROM app_ngay WHERE user_id=?', u.id);
  if (t.vai_tro) await xinVai(kho, u.id, t.vai_tro);
  const ds = await kho.all('SELECT ngay,data,updated_at FROM app_ngay WHERE user_id=? AND updated_at>? ORDER BY updated_at', u.id, so(t.moc, 9e15));
  return json({ ngay: Object.fromEntries(ds.map((r) => [r.ngay, JSON.parse(r.data)])), ho_so: hs, moc: ds.length ? ds[ds.length - 1].updated_at : so(t.moc, 9e15), vai: await vaiCua(kho, u.id), nhom: await nhomApp(kho), nguoi: { id: u.id, ten: u.ten_hien_thi, dang_nhap: u.ten_dang_nhap } });
}
export async function xuatApp(kho, uid) {
  const h = (await kho.all('SELECT data FROM app_ho_so WHERE user_id=?', uid))[0];
  return { app_ho_so: h ? JSON.parse(h.data) : null, app_ngay: Object.fromEntries((await kho.all('SELECT ngay,data FROM app_ngay WHERE user_id=? ORDER BY ngay', uid)).map((r) => [r.ngay, JSON.parse(r.data)])), app_hoi: await kho.all('SELECT chu_de,noi_dung,xong,created_at FROM app_hoi WHERE user_id=? ORDER BY created_at', uid), app_vai_tro: await kho.all('SELECT vai,tt,hoc,xin_luc,duyet_luc FROM app_vai_tro WHERE user_id=?', uid), app_cap_quyen: await kho.all('SELECT vai,han,luc FROM app_cap_quyen WHERE user_id=? ORDER BY id', uid), app_hoc: await kho.all('SELECT bai,diem,tong,luc FROM app_hoc WHERE user_id=?', uid) };
}
export async function xoaApp(kho, uid) { for (const b of ['app_hoc', 'app_cap_quyen', 'app_vai_tro', 'app_hoi', 'app_ngay', 'app_ho_so']) await kho.run(`DELETE FROM ${b} WHERE user_id=?`, uid); }

// Quản trị: danh sách người đăng ký app. Gọi từ thuc-hanh.js sau khi đã kiểm quyền Admin.
export async function qtApp(kho, viec, phuong, t, ai = 'Admin') {
  const cs = await qtChuyenSau(kho, viec, phuong, t, ai); if (cs) return cs;
  if (viec === 'hoi-xong' && phuong === 'POST') { await kho.run('UPDATE app_hoi SET xong=? WHERE id=?', t.xong ? 1 : 0, String(t.id || '')); return json({ ok: true }); }
  if (viec || phuong !== 'GET') return json({ loi: 'Không có chức năng này.' }, 404);
  const ds = await kho.all('SELECT h.user_id, h.data, u.ten_dang_nhap, u.created_at FROM app_ho_so h JOIN users u ON u.id=h.user_id ORDER BY u.created_at DESC LIMIT 1000'), ra = [];
  const tu = new Date(gio() + 7 * 36e5 - 29 * 864e5).toISOString().slice(0, 10);
  for (const r of ds) {
    const h = JSON.parse(r.data), x = { uid: r.user_id, vai: await vaiCua(kho, r.user_id, 1), ten: h.ten, sdt: h.sdt || r.ten_dang_nhap, diaChi: h.diaChi, tinh: h.tinh, sinh: h.sinh, luc: r.created_at, lh: h.lh ? 1 : 0, dh: h.dh ? 1 : 0 };
    x.hoi = await kho.all('SELECT id,chu_de,noi_dung,xong,created_at FROM app_hoi WHERE user_id=? ORDER BY created_at DESC LIMIT 20', r.user_id);
    if (h.dh) {
      const ng = (await kho.all('SELECT ngay, data FROM app_ngay WHERE user_id=? AND ngay>=? ORDER BY ngay', r.user_id, tu)).map((z) => [z.ngay, JSON.parse(z.data)]);
      x.gm = h.gm || []; x.tap = ng.filter(([, n]) => (n.lam || []).length).length;
      x.ngay = ng.map(([k, n]) => ({ k, ...Object.fromEntries(['day', 'ngu', 'nguoi', 'long'].filter((q) => n[q]).map((q) => [q, n[q]])), cho: n.cho || [], ...(h.dg && n.ghi && { ghi: n.ghi }) })).filter((n) => n.day || n.ngu || n.nguoi || n.long || n.cho.length || n.ghi);
    }
    ra.push(x);
  }
  return json({ ds: ra, nhom: await nhomApp(kho) });
}
