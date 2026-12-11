// 84 Asana Yoga · Sức khỏe Tỉnh thức (Master Prompt 02, Thầy giao 11/12/2026): kho sửa hồ sơ cho trang quản trị.
// Bản gốc nằm trong noi-dung/84-asana/asana.json (đưa vào kho mã). Ở đây chỉ giữ BẢN ĐÃ SỬA của từng hồ sơ,
// ảnh tải lên, các bản cũ (không xóa) và nhật ký. Trang công khai vẫn là trang tĩnh do build.py sinh:
// sửa xong bấm "Xuất JSON" → thay noi-dung/84-asana/asana.json → chạy build.py → web cập nhật.
// Đăng nhập dùng chung /quan-tri/ (worker/index.js chuyển tài khoản vào đầu "x-tk", "x-quyen").
// Quyền: Quý Nhơn ('*') làm mọi việc, kể cả xác minh và công khai. Trợ lý có 'asana_soan' soạn nháp, gửi chờ thẩm định.
import GOC from '../noi-dung/84-asana/asana.json';

const MIEN = ['THAN', 'TAM', 'TRI'];
const CAP = ['basic', 'advanced'];
const TU_THE = ['dung', 'ngoi', 'nam', 'dao-nguoc', 'thang-bang', 'gap-van'];  // khớp AS_TU_THE trong build.py
const TT_DANG = ['draft', 'pending_review', 'verified', 'published'];
const TT_PHAN_LOAI = ['pending', 'candidate', 'verified'];
const TT_HINH_THAI = ['pending', 'candidate', 'verified'];
const CHI_THAY_TT = ['verified', 'published'];
const LOAI_ANH = ['source_image', 'front', 'side', 'contact_points'];

const json = (o, s = 200, them = {}) => new Response(JSON.stringify(o), {
  status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...them },
});
const loi = (thong_bao, s = 400) => json({ loi: thong_bao }, s);
const bayGio = () => new Date().toISOString();
const MAU = Object.fromEntries(GOC.asana.map(a => [a.id, a]));

// Giữ đúng khung của bản gốc: chỉ nhận các khóa đã có, đúng kiểu, cắt độ dài.
function theoMau(mau, moi) {
  if (Array.isArray(mau)) {
    if (!Array.isArray(moi)) return mau;
    return moi.slice(0, 60).map(x => (x && typeof x === 'object')
      ? Object.fromEntries(Object.entries(x).slice(0, 8).map(([k, v]) => [String(k).slice(0, 40), String(v ?? '').slice(0, 600)]))
      : String(x ?? '').replace(/\r/g, '').trim().slice(0, 2000)).filter(x => x !== '');
  }
  if (mau && typeof mau === 'object') {
    const ra = {};
    for (const k of Object.keys(mau)) ra[k] = theoMau(mau[k], moi && typeof moi === 'object' ? moi[k] : undefined);
    return ra;
  }
  if (typeof mau === 'boolean') return typeof moi === 'boolean' ? moi : mau;
  if (typeof mau === 'number') return mau;
  if (mau === null) return moi === null || moi === undefined || moi === '' ? null : String(moi).slice(0, 40);
  return moi === undefined || moi === null ? mau : String(moi).replace(/\r/g, '').trim().slice(0, 8000);
}

export class Asana {
  constructor(ctx, env) {
    this.ctx = ctx; this.env = env; this.sql = ctx.storage.sql;
    this.sql.exec('CREATE TABLE IF NOT EXISTS as_ho_so (id TEXT PRIMARY KEY, du_lieu TEXT, sua_boi TEXT, sua_luc TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS as_anh (khoa TEXT PRIMARY KEY, id TEXT, loai TEXT, kieu TEXT, du_lieu BLOB, luc TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS as_phien_ban (stt INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT, luc TEXT, tk TEXT, du_lieu TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS as_nhat_ky (stt INTEGER PRIMARY KEY AUTOINCREMENT, luc TEXT, tk TEXT, viec TEXT, id TEXT)');
  }

  doc(id) {
    const r = this.sql.exec('SELECT du_lieu, sua_boi, sua_luc FROM as_ho_so WHERE id=?', id).toArray()[0];
    if (!r) return { ho_so: MAU[id], sua_boi: '', sua_luc: '' };
    return { ho_so: JSON.parse(r.du_lieu), sua_boi: r.sua_boi, sua_luc: r.sua_luc };
  }

  ghiNhatKy(tk, viec, id) { this.sql.exec('INSERT INTO as_nhat_ky (luc, tk, viec, id) VALUES (?,?,?,?)', bayGio(), tk, viec, id); }

  // Kiểm tra giá trị liệt kê; trợ lý không tự xác minh hay công khai
  kiem(moi, cu, la_thay) {
    if (!TT_DANG.includes(moi.publication_status)) return 'Trạng thái công khai không hợp lệ.';
    if (!TT_DANG.includes(moi.professional_status)) return 'Trạng thái nội dung chuyên môn không hợp lệ.';
    if (!TT_PHAN_LOAI.includes(moi.classification_status)) return 'Trạng thái phân loại không hợp lệ.';
    if (!TT_HINH_THAI.includes(moi.reconstruction_status)) return 'Trạng thái hình thái không hợp lệ.';
    if (moi.primary_domain !== null && !MIEN.includes(moi.primary_domain)) return 'Nhóm chính không hợp lệ.';
    moi.secondary_domains = [...new Set(moi.secondary_domains.filter(x => MIEN.includes(x) && x !== moi.primary_domain))];
    if (moi.secondary_domains.length > 2) return 'Tối đa hai nhóm phụ.';
    moi.levels = [...new Set(moi.levels.filter(x => CAP.includes(x)))];
    moi.posture_types = [...new Set(moi.posture_types.filter(x => TU_THE.includes(x)))];
    if (!la_thay) {
      for (const k of ['publication_status', 'professional_status']) if (CHI_THAY_TT.includes(moi[k]) && moi[k] !== cu[k]) moi[k] = cu[k];
      for (const k of ['classification_status', 'reconstruction_status']) if (moi[k] === 'verified' && cu[k] !== 'verified') moi[k] = cu[k];
      moi.review = cu.review;
      moi.verification.b9_bien_tap_duyet = cu.verification.b9_bien_tap_duyet;
      moi.source_name = cu.source_name;
    }
    if (!/^[a-z0-9-]{2,80}$/.test(moi.slug)) return 'Slug chỉ gồm chữ thường không dấu, số và gạch nối.';
    if (JSON.stringify(moi).length > 120000) return 'Hồ sơ quá dài.';
    return '';
  }

  async fetch(req) {
    const url = new URL(req.url), m = req.method;
    const anh = url.pathname.match(/^\/api\/asana\/anh\/([a-z0-9]{20})$/);
    if (anh && m === 'GET') {
      const r = this.sql.exec('SELECT kieu, du_lieu FROM as_anh WHERE khoa=?', anh[1]).toArray()[0];
      if (!r) return new Response('Không có ảnh.', { status: 404 });
      return new Response(r.du_lieu, { headers: { 'content-type': r.kieu, 'cache-control': 'public, max-age=31536000, immutable' } });
    }
    const duong = url.pathname.match(/^\/api\/asana\/qt\/([a-z-]+)(?:\/(JP-\d{3}))?$/);
    if (!duong) return loi('Không tìm thấy.', 404);
    const tk = req.headers.get('x-tk') || '';
    const quyen = (req.headers.get('x-quyen') || '').split(',').filter(Boolean);
    if (!tk) return loi('Xin đăng nhập lại.', 401);
    const la_thay = quyen.includes('*');
    if (!la_thay && !quyen.includes('asana_soan')) return loi('Tài khoản này chưa được giao việc 84 Asana.', 403);
    if (m !== 'GET' && req.headers.get('x-qt') !== '1') return loi('Yêu cầu không hợp lệ.', 403);
    const [, viec, id] = duong;
    if (id && !MAU[id]) return loi('Không có mã này.', 404);

    if (viec === 'khung' && m === 'GET') return json({ la_thay, library: GOC.library, nguon: GOC.nguon, mien: MIEN, cap: CAP, tu_the: TU_THE });

    if (viec === 'ds' && m === 'GET') {
      const sua = Object.fromEntries(this.sql.exec('SELECT id, du_lieu, sua_luc FROM as_ho_so').toArray().map(r => [r.id, r]));
      const ds = GOC.asana.map(g => {
        const a = sua[g.id] ? JSON.parse(sua[g.id].du_lieu) : g;
        return { ho_so: a, sua_luc: sua[g.id] ? sua[g.id].sua_luc : '' };
      });
      return json({ ds });
    }

    if (viec === 'ho-so' && id && m === 'GET') {
      const d = this.doc(id);
      d.phien_ban = this.sql.exec('SELECT stt, luc, tk FROM as_phien_ban WHERE id=? ORDER BY stt DESC LIMIT 20', id).toArray();
      return json(d);
    }

    if (viec === 'ho-so' && id && m === 'PUT') {
      const vao = await req.json().catch(() => null);
      if (!vao || typeof vao !== 'object') return loi('Dữ liệu không đọc được.');
      const cu = this.doc(id).ho_so;
      const moi = theoMau(MAU[id], vao);
      moi.id = id; moi.source_number = MAU[id].source_number;
      const sai = this.kiem(moi, cu, la_thay);
      if (sai) return loi(sai);
      this.sql.exec('INSERT INTO as_phien_ban (id, luc, tk, du_lieu) VALUES (?,?,?,?)', id, bayGio(), tk, JSON.stringify(cu));
      this.sql.exec('INSERT OR REPLACE INTO as_ho_so (id, du_lieu, sua_boi, sua_luc) VALUES (?,?,?,?)', id, JSON.stringify(moi), tk, bayGio());
      this.ghiNhatKy(tk, `Lưu hồ sơ (công khai: ${moi.publication_status})`, id);
      return json({ ok: true, ho_so: moi });
    }

    if (viec === 'phien-ban' && id && m === 'GET') {
      const stt = parseInt(url.searchParams.get('stt') || '', 10);
      const r = this.sql.exec('SELECT * FROM as_phien_ban WHERE id=? AND stt=?', id, stt).toArray()[0];
      return r ? json({ ho_so: JSON.parse(r.du_lieu), luc: r.luc, tk: r.tk }) : loi('Không tìm thấy bản cũ.', 404);
    }

    if (viec === 'anh' && id && m === 'POST') {
      const loai = url.searchParams.get('loai');
      if (!LOAI_ANH.includes(loai)) return loi('Loại ảnh không hợp lệ.');
      const kieu = (req.headers.get('content-type') || '').split(';')[0];
      if (!['image/webp', 'image/jpeg', 'image/png'].includes(kieu)) return loi('Chỉ nhận ảnh WebP, JPEG hoặc PNG.');
      const du_lieu = await req.arrayBuffer();
      if (du_lieu.byteLength > 1800000) return loi('Ảnh lớn quá 1,8 MB, xin thu nhỏ rồi tải lại.');
      const khoa = [...crypto.getRandomValues(new Uint8Array(10))].map(b => b.toString(16).padStart(2, '0')).join('');
      this.sql.exec('INSERT INTO as_anh (khoa, id, loai, kieu, du_lieu, luc) VALUES (?,?,?,?,?,?)', khoa, id, loai, kieu, du_lieu, bayGio());
      this.ghiNhatKy(tk, `Tải ảnh ${loai}`, id);
      return json({ duong: `/api/asana/anh/${khoa}` });
    }

    if (viec === 'xuat' && m === 'GET') {
      const sua = Object.fromEntries(this.sql.exec('SELECT id, du_lieu FROM as_ho_so').toArray().map(r => [r.id, JSON.parse(r.du_lieu)]));
      const ra = { ...GOC, asana: GOC.asana.map(g => sua[g.id] || g) };
      this.ghiNhatKy(tk, 'Xuất JSON', '');
      return new Response(JSON.stringify(ra, null, 1), { headers: {
        'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store',
        'content-disposition': `attachment; filename="asana-${bayGio().slice(0, 10)}.json"` } });
    }

    if (viec === 'nhat-ky' && m === 'GET') return json({ nhat_ky: this.sql.exec('SELECT * FROM as_nhat_ky ORDER BY stt DESC LIMIT 100').toArray() });

    return loi('Không tìm thấy.', 404);
  }
}
