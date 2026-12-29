// Sức khỏe lưu tâm (Thầy giao 29/12/2026): nhớ họ tên, pháp danh, ngày sinh, giới tính, số điện thoại để lần sau tự ra bảng.
// Chạy trong Durable Object ThucHanh, dùng chung tài khoản /api/thuc-hanh/. Đường dẫn: luu-tam/* và qt/luu-tam.
// Máy chủ KHÔNG lưu kết quả tra cứu hay điều người xem đánh dấu. Quản trị chỉ thấy người đã chọn "muốn được tư vấn".
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]/g, '').trim().slice(0, n);
const TUOI_NHO_NHAT = 18;

function loc(h) {
  h = h && typeof h === 'object' ? h : {};
  const r = { ten: chu(h.ten, 80), phapDanh: chu(h.phapDanh, 60), d: Number(h.d), m: Number(h.m), y: Number(h.y), gioi: h.gioi };
  if (!r.ten) return [null, 'Xin ghi họ và tên.'];
  const t = new Date(Date.UTC(r.y, r.m - 1, r.d)), nay = new Date(Date.now() + 7 * 36e5);
  if (![r.d, r.m, r.y].every(Number.isInteger) || r.y < 1900 || t.getUTCFullYear() !== r.y || t.getUTCMonth() !== r.m - 1 || t.getUTCDate() !== r.d || t > nay) return [null, 'Ngày sinh chưa đúng.'];
  if (Date.UTC(r.y + TUOI_NHO_NHAT, r.m - 1, r.d) > +nay) return [null, `Trang chỉ dành cho người từ ${TUOI_NHO_NHAT} tuổi.`];
  if (!['nu', 'nam'].includes(r.gioi)) return [null, 'Xin chọn giới tính.'];
  const dt = chu(h.sdt, 30).replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0');
  if (!/^0\d{9}$/.test(dt)) return [null, 'Số điện thoại chưa đúng.'];
  r.sdt = dt;
  return [r];
}

export async function luuTam(kho, u, viec, phuong, t) {
  if (viec === 'ho-so' && phuong === 'GET') {
    if (!u) return json({ dang_nhap: false });
    const r = (await kho.all('SELECT data, lien_he FROM luu_tam_profiles WHERE user_id=?', u.id))[0];
    return json({ dang_nhap: true, ten_dang_nhap: u.ten_dang_nhap, ho_so: r ? JSON.parse(r.data) : null, lien_he: !!(r && r.lien_he) });
  }
  if (phuong !== 'POST' || !['luu', 'xoa'].includes(viec)) return loi('Không có chức năng này.', 404);
  if (!u) return loi('Xin đăng nhập.', 401);
  if (viec === 'xoa') { await xoaLuuTam(kho, u.id); return json({ ok: true }); }
  if (t.dong_y !== true) return loi('Cần đánh dấu đồng ý thì web mới được lưu.');
  const [h, sai] = loc(t.ho_so);
  if (sai) return loi(sai);
  const luc = new Date().toISOString();
  await kho.run('INSERT INTO luu_tam_profiles(user_id,data,lien_he,dong_y_luc,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, lien_he=excluded.lien_he, dong_y_luc=excluded.dong_y_luc, updated_at=excluded.updated_at',
    u.id, JSON.stringify(h), t.lien_he === true ? 1 : 0, luc, luc);
  return json({ ok: true, ho_so: h, lien_he: t.lien_he === true });
}

// Quản trị (thuc-hanh.js đã kiểm quyền Admin): chỉ người đã đồng ý được liên hệ
export async function qtLuuTam(kho, phuong) {
  if (phuong !== 'GET') return loi('Không có chức năng này.', 404);
  const ds = await kho.all('SELECT data, updated_at FROM luu_tam_profiles WHERE lien_he=1 ORDER BY updated_at DESC LIMIT 500');
  return json({ ds: ds.map(r => ({ ...JSON.parse(r.data), luc: r.updated_at })) });
}

export async function xuatLuuTam(kho, uid) {
  const r = (await kho.all('SELECT data, lien_he, dong_y_luc FROM luu_tam_profiles WHERE user_id=?', uid))[0];
  return { suc_khoe_luu_tam: r ? { ...JSON.parse(r.data), muon_tu_van: !!r.lien_he, dong_y_luc: r.dong_y_luc } : null };
}
export async function xoaLuuTam(kho, uid) { await kho.run('DELETE FROM luu_tam_profiles WHERE user_id=?', uid); }
