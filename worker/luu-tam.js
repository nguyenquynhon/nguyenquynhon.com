// Sức khỏe lưu tâm (Thầy giao 29/12/2026): nhớ họ tên, pháp danh, ngày sinh, giới tính, số điện thoại để lần sau tự ra bảng.
// Chạy trong Durable Object ThucHanh, dùng chung tài khoản /api/thuc-hanh/. Đường dẫn: luu-tam/* và qt/luu-tam.
// Máy chủ KHÔNG lưu kết quả tra cứu hay điều người xem đánh dấu. Quản trị chỉ thấy người đã chọn "muốn được tư vấn".
import { giaiMa } from './luu-tam-tinh.js';
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]/g, '').trim().slice(0, n);
const TUOI_NHO_NHAT = 18;

function loc(h, canSdt = true) {
  h = h && typeof h === 'object' ? h : {};
  const r = { ten: chu(h.ten, 80), phapDanh: chu(h.phapDanh, 60), d: Number(h.d), m: Number(h.m), y: Number(h.y), gioi: h.gioi };
  if (!r.ten) return [null, 'Xin ghi họ và tên.'];
  const t = new Date(Date.UTC(r.y, r.m - 1, r.d)), nay = new Date(Date.now() + 7 * 36e5);
  if (![r.d, r.m, r.y].every(Number.isInteger) || r.y < 1900 || t.getUTCFullYear() !== r.y || t.getUTCMonth() !== r.m - 1 || t.getUTCDate() !== r.d || t > nay) return [null, 'Ngày sinh chưa đúng.'];
  if (Date.UTC(r.y + TUOI_NHO_NHAT, r.m - 1, r.d) > +nay) return [null, `Trang chỉ dành cho người từ ${TUOI_NHO_NHAT} tuổi.`];
  if (!['nu', 'nam'].includes(r.gioi)) return [null, 'Xin chọn giới tính.'];
  if (!canSdt) return [r];
  const dt = chu(h.sdt, 30).replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0');
  if (!/^0\d{9}$/.test(dt)) return [null, 'Số điện thoại chưa đúng.'];
  r.sdt = dt;
  return [r];
}

// Chặn máy dò hàng loạt: mỗi IP tối đa 120 lần giải mã một giờ. Chỉ đếm trong bộ nhớ, không ghi lại.
const dem = new Map(); let gio = 0;
function quaNhieu(ip) {
  const g = Math.floor(Date.now() / 36e5); if (g !== gio) { gio = g; dem.clear(); }
  if (!ip) return false; const n = (dem.get(ip) || 0) + 1; dem.set(ip, n); return n > 120;
}
// Giải mã: tính trên máy chủ rồi trả kết quả ngay, KHÔNG lưu họ tên, ngày sinh.
export function giaiLuuTam(t, ip) {
  if (quaNhieu(ip)) return loi('Bạn đã giải mã nhiều lần liền nhau. Xin nghỉ một lúc rồi thử lại.', 429);
  const [h, sai] = loc(t, false); if (sai) return loi(sai);
  const n = new Date(Date.now() + 7 * 36e5), k = giaiMa(h, { d: n.getUTCDate(), m: n.getUTCMonth() + 1, y: n.getUTCFullYear() });
  return k ? json(k) : loi('Xin ghi họ và tên bằng chữ cái.');
}

// "Đúng với bạn không?": chỉ cộng vào tổng số của từng phần, từng hành. Không ghi tên, tài khoản, IP hay giờ bấm.
const PHAN = ['tienThien', 'hauThien', 'namNay'], HANH = ['Mộc', 'Hỏa', 'Thổ', 'Kim', 'Thủy'], MUC = ['dung', 'mot-phan', 'chua'];
export async function gopY(kho, t, ip) {
  if (!PHAN.includes(t.phan) || !HANH.includes(t.hanh) || !MUC.includes(t.muc)) return loi('Góp ý chưa đúng.');
  if (quaNhieu(ip && 'gy:' + ip)) return loi('Xin nghỉ một lúc rồi thử lại.', 429);
  if (t.cu === t.muc) return json({ ok: true });
  await kho.run('INSERT INTO luu_tam_phan_hoi(phan,hanh,muc,so) VALUES(?,?,?,1) ON CONFLICT(phan,hanh,muc) DO UPDATE SET so=so+1', t.phan, t.hanh, t.muc);
  if (MUC.includes(t.cu)) await kho.run('UPDATE luu_tam_phan_hoi SET so=MAX(so-1,0) WHERE phan=? AND hanh=? AND muc=?', t.phan, t.hanh, t.cu);
  return json({ ok: true });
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
  return json({ ds: ds.map(r => ({ ...JSON.parse(r.data), luc: r.updated_at })), gop_y: await kho.all('SELECT phan, hanh, muc, so FROM luu_tam_phan_hoi WHERE so>0') });
}

export async function xuatLuuTam(kho, uid) {
  const r = (await kho.all('SELECT data, lien_he, dong_y_luc FROM luu_tam_profiles WHERE user_id=?', uid))[0];
  return { suc_khoe_luu_tam: r ? { ...JSON.parse(r.data), muon_tu_van: !!r.lien_he, dong_y_luc: r.dong_y_luc } : null };
}
export async function xoaLuuTam(kho, uid) { await kho.run('DELETE FROM luu_tam_profiles WHERE user_id=?', uid); }
