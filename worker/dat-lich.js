// Đặt lịch chăm sóc (Thầy giao 22/12/2026): lưu đơn, nhớ tên + tình trạng sức khỏe cho khách đã đăng nhập, tối đa 3 khách mỗi ngày.
// Chạy trong Durable Object ThucHanh, dùng chung tài khoản /api/thuc-hanh/. Đường dẫn: /api/thuc-hanh/dat-lich/* và /api/thuc-hanh/qt/dat-lich*.
// Thông tin sức khỏe là dữ liệu nhạy cảm: khách chỉ đọc được của chính mình; quản trị chỉ tài khoản có quyền '*' (Admin) xem được.
export const KHACH_MOI_NGAY = 3;
const XA_NHAT = 60; // nhận đặt trước tối đa 60 ngày
const CHU = { ho_ten: 80, dien_thoai: 15, sinh_ngay: 2, sinh_thang: 2, sinh_nam: 4, gioi_tinh: 20, dia_chi: 160, hinh_thuc: 60, mo_ta: 800, bao_lau: 40,
  chan_doan: 200, noi_dieu_tri: 160, pp_dieu_tri: 160, dung_thuoc: 20, thuoc: 200, bo_sung: 500, ky_vong: 500 };
const DS = ['nhu_cau', 'phuong_phap'];
const TT = ['moi', 'xac_nhan', 'xong', 'huy'];
const RE_ID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const GIU_CHO = "trang_thai<>'huy'";

const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400, them = {}) => json({ loi: m, ...them }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').trim().slice(0, n);
const bayGio = () => new Date().toISOString();
export const ngayVN = (them = 0) => new Date(Date.now() + 7 * 36e5 + them * 864e5).toISOString().slice(0, 10);
// Ngày sớm nhất còn nhận đặt trên web: sau 18 giờ (phòng đóng 19 giờ) thì tính từ hôm sau
const ngayDau = () => ngayVN(new Date(Date.now() + 7 * 36e5).getUTCHours() >= 18 ? 1 : 0);
const laNgay = (s) => /^\d{4}-\d{2}-\d{2}$/.test(s) && !isNaN(Date.parse(s)) && new Date(s).toISOString().slice(0, 10) === s;
const soDT = (v) => chu(v, 30).replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0');

function locHoSo(d) {
  const r = {};
  for (const [k, n] of Object.entries(CHU)) { const v = chu(d && d[k], n); if (v) r[k] = v; }
  for (const k of DS) { const v = (Array.isArray(d && d[k]) ? d[k] : []).slice(0, 20).map(x => chu(x, 80)).filter(Boolean); if (v.length) r[k] = v; }
  return r;
}
async function daDat(kho, ngay, tru = '') {
  return (await kho.all(`SELECT COALESCE(SUM(so_cho),0) AS n FROM bookings WHERE ngay=? AND id<>? AND ${GIU_CHO}`, ngay, tru))[0].n;
}
const raDon = (r) => ({ id: r.id, ma: r.ma, ngay: r.ngay, khung_gio: r.khung_gio, trang_thai: r.trang_thai });
async function maMoi(kho) {
  const bc = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  for (;;) {
    const ma = 'DL-' + [...crypto.getRandomValues(new Uint8Array(5))].map(b => bc[b % 32]).join('');
    if (!(await kho.all('SELECT 1 FROM bookings WHERE ma=?', ma)).length) return ma;
  }
}

// ---- khách (đã đăng nhập hoặc không) ----
export async function datLich(kho, u, viec, phuong, t, chan) {
  if (viec === 'cho' && phuong === 'GET') { // số chỗ còn lại từng ngày, không kèm thông tin ai
    const dau = ngayVN(), r = await kho.all(`SELECT ngay, SUM(so_cho) AS n FROM bookings WHERE ngay>=? AND ${GIU_CHO} GROUP BY ngay`, dau);
    return json({ hom_nay: dau, tu: ngayDau(), den: ngayVN(XA_NHAT), toi_da: KHACH_MOI_NGAY, da_dat: Object.fromEntries(r.map(x => [x.ngay, Math.min(KHACH_MOI_NGAY, x.n)])) });
  }
  if (viec === 'ho-so' && phuong === 'GET') {
    if (!u) return json({ dang_nhap: false });
    const r = (await kho.all('SELECT data, updated_at FROM health_profiles WHERE user_id=?', u.id))[0];
    const don = await kho.all(`SELECT * FROM bookings WHERE user_id=? AND trang_thai IN ('moi','xac_nhan') AND (ngay='' OR ngay>=?) ORDER BY ngay`, u.id, ngayVN());
    return json({ dang_nhap: true, ten: u.ten_hien_thi, ten_dang_nhap: u.ten_dang_nhap, ho_so: r ? JSON.parse(r.data) : null, cap_nhat: r ? r.updated_at : null, don: don.map(raDon) });
  }
  if (viec === 'xoa-ho-so' && phuong === 'POST') {
    if (!u) return loi('Xin đăng nhập.', 401);
    await kho.run('DELETE FROM health_profiles WHERE user_id=?', u.id);
    return json({ ok: true });
  }
  if (viec === 'huy' && phuong === 'POST') {
    if (!u) return loi('Xin đăng nhập.', 401);
    const r = (await kho.all(`SELECT id FROM bookings WHERE id=? AND user_id=? AND trang_thai IN ('moi','xac_nhan')`, String(t.id || ''), u.id))[0];
    if (!r) return loi('Không thấy lịch hẹn này.', 404);
    await kho.run(`UPDATE bookings SET trang_thai='huy', updated_at=? WHERE id=?`, bayGio(), r.id);
    return json({ ok: true });
  }
  if (viec === 'gui' && phuong === 'POST') {
    if (t.website) return json({ ok: true, ma: '' }); // ô bẫy thư rác
    if (t.dong_y !== true) return loi('Cần đồng ý gửi thông tin để đặt lịch.');
    const id = String(t.id || '');
    if (!RE_ID.test(id)) return loi('Đơn không hợp lệ.');
    const cu = (await kho.all('SELECT * FROM bookings WHERE id=?', id))[0];
    if (cu) return json({ ok: true, don: raDon(cu) }); // gửi lại do mạng chập chờn: không tạo đơn trùng
    const hs = locHoSo(t.ho_so), dt = soDT(hs.dien_thoai);
    if (!hs.ho_ten) return loi('Xin ghi họ và tên.');
    if (!/^0\d{9}$/.test(dt)) return loi('Số điện thoại chưa đúng.');
    hs.dien_thoai = dt;
    const ngay = chu(t.ngay, 10), gio = chu(t.khung_gio, 60);
    if (ngay) {
      if (!laNgay(ngay) || ngay < ngayDau() || ngay > ngayVN(XA_NHAT)) return loi(ngay === ngayVN() ? 'Hôm nay đã hết giờ nhận khách. Xin chọn giúp ngày khác.' : `Xin chọn ngày trong ${XA_NHAT} ngày tới.`);
      if (await daDat(kho, ngay) >= KHACH_MOI_NGAY) return loi('Ngày này vừa đủ khách. Xin chọn giúp ngày khác.', 409, { het_cho: true });
    }
    if (await chan()) return loi('Gửi quá nhiều lần. Xin thử lại sau 15 phút, hoặc gọi 0915.472.315.', 429);
    const luc = bayGio(), ma = await maMoi(kho);
    await kho.run('INSERT INTO bookings(id,ma,user_id,ho_ten,dien_thoai,ngay,khung_gio,so_cho,trang_thai,data,created_at,updated_at) VALUES(?,?,?,?,?,?,?,1,?,?,?,?)',
      id, ma, u ? u.id : null, hs.ho_ten, dt, ngay, gio, 'moi', JSON.stringify(hs), luc, luc);
    let da_nho = false;
    if (u && t.nho === true) {
      await kho.run('INSERT INTO health_profiles(user_id,data,dong_y_luc,updated_at) VALUES(?,?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', u.id, JSON.stringify(hs), luc, luc);
      da_nho = true;
    }
    return json({ ok: true, da_nho, don: { id, ma, ngay, khung_gio: gio, trang_thai: 'moi' } }, 201);
  }
  return loi('Không có chức năng này.', 404);
}

// ---- quản trị (worker/index.js đã kiểm đăng nhập; ở đây kiểm quyền Admin) ----
export async function qtDatLich(kho, viec, phuong, t) {
  if (viec === '' && phuong === 'GET') {
    const ds = await kho.all(`SELECT * FROM bookings ORDER BY CASE WHEN trang_thai='moi' THEN 0 ELSE 1 END, ngay DESC, created_at DESC LIMIT 500`);
    return json({ toi_da: KHACH_MOI_NGAY, hom_nay: ngayVN(), ds: ds.map(r => ({ ...r, user_id: undefined, thanh_vien: !!r.user_id, data: JSON.parse(r.data) })) });
  }
  if (viec === 'giu-cho' && phuong === 'POST') { // khách gọi điện/nhắn Zalo, hoặc ngày nghỉ (giữ cả 3 chỗ)
    const ngay = chu(t.ngay, 10), so = Math.max(1, Math.min(KHACH_MOI_NGAY, parseInt(t.so_cho, 10) || 1));
    if (!laNgay(ngay) || ngay < ngayVN()) return loi('Xin chọn ngày từ hôm nay trở đi.');
    const luc = bayGio();
    await kho.run('INSERT INTO bookings(id,ma,ho_ten,dien_thoai,ngay,khung_gio,so_cho,trang_thai,data,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
      crypto.randomUUID(), await maMoi(kho), chu(t.ho_ten, 80) || 'Giữ chỗ', soDT(t.dien_thoai).slice(0, 15), ngay, chu(t.khung_gio, 60), so, 'xac_nhan', '{}', luc, luc);
    return json({ ok: true }, 201);
  }
  const r = (await kho.all('SELECT * FROM bookings WHERE id=?', String(t.id || '')))[0];
  if (phuong !== 'POST' || !['sua', 'xoa'].includes(viec)) return loi('Không có chức năng này.', 404);
  if (!r) return loi('Không thấy đơn này.', 404);
  if (viec === 'xoa') { await kho.run('DELETE FROM bookings WHERE id=?', r.id); return json({ ok: true }); }
  const tt = t.trang_thai ?? r.trang_thai, ngay = t.ngay === undefined ? r.ngay : chu(t.ngay, 10), gio = t.khung_gio === undefined ? r.khung_gio : chu(t.khung_gio, 60);
  if (!TT.includes(tt) || (ngay && !laNgay(ngay))) return loi('Dữ liệu không hợp lệ.');
  if (tt === 'xac_nhan' && !ngay) return loi('Xin chọn ngày trước khi xác nhận.');
  await kho.run('UPDATE bookings SET trang_thai=?, ngay=?, khung_gio=?, updated_at=? WHERE id=?', tt, ngay, gio, bayGio(), r.id);
  return json({ ok: true, qua_so: !!ngay && tt !== 'huy' && await daDat(kho, ngay) > KHACH_MOI_NGAY }); // Admin được nhận quá 3 khách, web chỉ nhắc
}

// ---- xuất và xóa theo tài khoản ----
export async function xuatDatLich(kho, uid) {
  const h = (await kho.all('SELECT data FROM health_profiles WHERE user_id=?', uid))[0];
  const dl = await kho.all('SELECT * FROM bookings WHERE user_id=? ORDER BY created_at', uid);
  return { ho_so_dat_lich: h ? JSON.parse(h.data) : null, dat_lich: dl.map(r => ({ ...raDon(r), noi_dung: JSON.parse(r.data), created_at: r.created_at })) };
}
// Lịch sắp tới giữ lại tên, số điện thoại, ngày giờ để buổi hẹn không bị mất; phần sức khỏe và liên kết tài khoản xóa hết.
export async function xoaDatLich(kho, uid) {
  await kho.run('DELETE FROM health_profiles WHERE user_id=?', uid);
  await kho.run(`DELETE FROM bookings WHERE user_id=? AND NOT (trang_thai IN ('moi','xac_nhan') AND (ngay='' OR ngay>=?))`, uid, ngayVN());
  await kho.run(`UPDATE bookings SET data='{}', user_id=NULL WHERE user_id=?`, uid);
}
