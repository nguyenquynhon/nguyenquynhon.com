// App Sức khỏe tự thân (/app/, Thầy Nhơn giao 01/01/2027): hồ sơ + nhật ký từng ngày, đồng bộ nhiều máy.
// Chạy trong Durable Object ThucHanh, dùng chung tài khoản. Đường dẫn: app/dong-bo, app/xoa. Bảng app_ho_so, app_ngay (migration 0006).
// Mọi truy vấn lọc theo user_id của phiên. KHÔNG có đường nào cho quản trị xem nhật ký; muốn mở cho Thầy Nhơn xem thì phải hỏi riêng người dùng.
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
  for (const k of ['ngu', 'nguoi', 'long']) if (RE_MA.test(n[k] || '')) ra[k] = n[k];
  ra.noi = (Array.isArray(n.noi) ? n.noi : []).filter((x) => RE_MA.test(x || '')).slice(0, 8);
  if (n.ghi) ra.ghi = chu(n.ghi, 2000);
  return ra;
}
// Hai máy cùng ghi một ngày: gộp các lần tập, ô khác lấy bản sửa sau
export function gopNgay(a, b) {
  const [cu, moi] = (a.s || 0) <= (b.s || 0) ? [a, b] : [b, a], bo = [...new Set([...(a.bo || []), ...(b.bo || [])])], lam = new Map();
  for (const x of [...(cu.lam || []), ...(moi.lam || [])]) if (!bo.includes(x.i)) lam.set(x.i, { ...lam.get(x.i), ...x });
  return { ...moi, bo, lam: [...lam.values()].sort((x, y) => (x.g || '').padStart(5, '0').localeCompare((y.g || '').padStart(5, '0'))) };
}
function sachHoSo(h) {
  const ra = { s: so(h.s, gio() + 864e5) };
  for (const [k, n] of [['ten', 60], ['phapDanh', 60], ['loi', 120], ['tinh', 40]]) ra[k] = chu(h[k], n).trim();
  ra.sinh = /^(19|20)\d{2}-\d{2}-\d{2}$/.test(h.sinh || '') ? h.sinh : '';
  return ra;
}
export async function appTuThan(kho, u, viec, phuong, t) {
  if (phuong !== 'POST') return json({ loi: 'Không có chức năng này.' }, 404);
  if (viec === 'xoa') { if (t.xac_nhan !== 'XOA') return json({ loi: 'Thiếu xác nhận.' }, 400); await kho.run('DELETE FROM app_ngay WHERE user_id=?', u.id); return json({ ok: true }); }
  if (viec !== 'dong-bo') return json({ loi: 'Không có chức năng này.' }, 404);
  const gui = Object.entries(t.ngay && typeof t.ngay === 'object' ? t.ngay : {});
  if (gui.length > NGAY_MOI_LAN) return json({ loi: `Mỗi lần gửi tối đa ${NGAY_MOI_LAN} ngày.` }, 413);
  // mốc luôn tăng, không để hai lần ghi trùng mốc
  const cuoi = (await kho.all('SELECT MAX(updated_at) AS m FROM app_ngay WHERE user_id=?', u.id))[0].m || 0, moc = Math.max(gio(), cuoi + 1);
  for (const [k, v] of gui) {
    const n = RE_NGAY.test(k) && sachNgay(v); if (!n) continue;
    const cu = (await kho.all('SELECT data FROM app_ngay WHERE user_id=? AND ngay=?', u.id, k))[0];
    await kho.run('INSERT INTO app_ngay(user_id,ngay,data,updated_at) VALUES(?,?,?,?) ON CONFLICT(user_id,ngay) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', u.id, k, JSON.stringify(cu ? gopNgay(JSON.parse(cu.data), n) : n), moc);
  }
  let hs = (await kho.all('SELECT data FROM app_ho_so WHERE user_id=?', u.id))[0]; hs = hs ? JSON.parse(hs.data) : null;
  if (t.ho_so && typeof t.ho_so === 'object') {
    const m = sachHoSo(t.ho_so);
    if (!hs || m.s >= hs.s) {
      hs = m; await kho.run('INSERT INTO app_ho_so(user_id,data,updated_at) VALUES(?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', u.id, JSON.stringify(m), moc);
      if (m.ten) await kho.run('UPDATE users SET ten_hien_thi=? WHERE id=?', m.ten, u.id);
    }
  }
  const ds = await kho.all('SELECT ngay,data,updated_at FROM app_ngay WHERE user_id=? AND updated_at>? ORDER BY updated_at', u.id, so(t.moc, 9e15));
  return json({ ngay: Object.fromEntries(ds.map((r) => [r.ngay, JSON.parse(r.data)])), ho_so: hs, moc: ds.length ? ds[ds.length - 1].updated_at : so(t.moc, 9e15), nguoi: { id: u.id, ten: u.ten_hien_thi, dang_nhap: u.ten_dang_nhap } });
}
export async function xuatApp(kho, uid) {
  const h = (await kho.all('SELECT data FROM app_ho_so WHERE user_id=?', uid))[0];
  return { app_ho_so: h ? JSON.parse(h.data) : null, app_ngay: Object.fromEntries((await kho.all('SELECT ngay,data FROM app_ngay WHERE user_id=? ORDER BY ngay', uid)).map((r) => [r.ngay, JSON.parse(r.data)])) };
}
export async function xoaApp(kho, uid) { for (const b of ['app_ngay', 'app_ho_so']) await kho.run(`DELETE FROM ${b} WHERE user_id=?`, uid); }
