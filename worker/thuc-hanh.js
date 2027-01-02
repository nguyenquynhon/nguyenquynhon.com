// Practice Engine · máy chủ cho thành viên (tài khoản, đồng bộ nhiều thiết bị, xuất và xóa dữ liệu).
// CHƯA BẬT trên web: chỉ chạy khi Thầy duyệt và cấu hình một trong hai cách (xem PRACTICE-ENGINE.md):
//   A. Durable Object "ThucHanh" (SQLite, cùng kiểu Cộng đồng/Pháp Lành, gói miễn phí): binding THUC_HANH + migration v5.
//   B. Cloudflare D1: binding THUC_HANH_DB + migrations/thuc-hanh/0001_practice_engine.sql.
// Không có binding nào thì /api/thuc-hanh/* trả 503 {mo:false} và trình duyệt tự ghi "Tài khoản sắp mở".
//
// Bảo mật: mật khẩu băm PBKDF2-SHA256 (100.000 vòng, muối riêng); phiên là chuỗi ngẫu nhiên 32 byte, máy chủ chỉ giữ bản băm;
// cookie HttpOnly + Secure + SameSite=Strict, Path=/api/thuc-hanh; mọi yêu cầu ghi phải có đầu "x-pe: 1" (chặn gửi chéo trang);
// mọi truy vấn dữ liệu cá nhân đều lọc theo user_id của phiên: không có đường nào đọc nhật ký người khác.
// Sai mật khẩu 6 lần → khóa 15 phút (theo tên đăng nhập và theo IP).
import { SCHEMA_SQL } from './thuc-hanh-schema.js';
import { vaiCua, nhomKhoa } from './chuyen-sau.js';
import { NGAN_HANG_SQL, onTap, qtNganHang, xuatNganHang, xoaNganHang } from './ngan-hang.js';
import { KHOA_HOC_SQL, khoaHoc, qtKhoaHoc, xuatKhoaHoc, xoaKhoaHoc } from './khoa-hoc.js';
import { datLich, qtDatLich, xuatDatLich, xoaDatLich } from './dat-lich.js';
import { camNhanChung, guiGopY, qtGopY } from './gop-y.js';
import { giaiLuuTam, gopY, luuTam, qtLuuTam, xuatLuuTam, xoaLuuTam } from './luu-tam.js';
import { appTuThan, qtApp, xuatApp, xoaApp } from './app-tu-than.js';
import { nhomApp } from './chuyen-sau.js';
import { THE_SQL, tuCap, thoiGiangVien, qtThe, theCuaToi, xacThuc, xuatThe, xoaThe } from './the.js';

const BANG = { session: 'practice_sessions', journal: 'practice_journals', assessment: 'assessment_results', quiz: 'quiz_attempts', challenge: 'challenge_participants' };
const PHIEN_NGAY = 60, SAI_TOI_DA = 6, KHOA_PHUT = 15, DANG_KY_TOI_DA = 30, VONG = 100000, LO_TOI_DA = 200, DU_LIEU_TOI_DA = 16000;
const RE_UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const RE_ISO = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$/;

const json = (o, s = 200, dau = {}) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...dau } });
const loi = (m, s = 400) => json({ loi: m }, s);
const bayGio = () => new Date().toISOString();
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]/g, '').trim().slice(0, n);

// ---- bộ chuyển cho hai loại kho (cùng giao diện bất đồng bộ) ----
export function khoDO(sql) {
  return {
    all: async (q, ...p) => sql.exec(q, ...p).toArray(),
    run: async (q, ...p) => { sql.exec(q, ...p); },
    exec: async (q) => { for (const c of tachLenh(q)) sql.exec(c); },
  };
}
export function khoD1(db) {
  return {
    all: async (q, ...p) => (await db.prepare(q).bind(...p).all()).results || [],
    run: async (q, ...p) => { await db.prepare(q).bind(...p).run(); },
    exec: async (q) => { for (const c of tachLenh(q)) await db.prepare(c).run(); },
  };
}
export function tachLenh(q) { return q.split(';').map(x => x.trim()).filter(Boolean); }

// ---- mật mã ----
const b64 = (u8) => btoa(String.fromCharCode(...u8));
const tuB64 = (s) => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const hex = (u8) => [...u8].map(x => x.toString(16).padStart(2, '0')).join('');
function ngauNhien(n) { const b = new Uint8Array(n); crypto.getRandomValues(b); return b; }
async function bam(mat_khau, muoi) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(mat_khau), 'PBKDF2', false, ['deriveBits']);
  return b64(new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: tuB64(muoi), iterations: VONG }, k, 256)));
}
async function sha(s) { return hex(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))); }
function bangNhau(a, b) { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
function maKhoiPhuc() { const bc = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; const b = ngauNhien(16); let s = ''; for (let i = 0; i < 16; i++) s += bc[b[i] % 32]; return s.match(/.{4}/g).join('-'); }
function chuanTen(s) { return String(s || '').trim().toLowerCase().replace(/\s+/g, ''); }
function tenHopLe(s) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s) || /^\+?\d{9,15}$/.test(s); }

export async function taoBang(kho) { await kho.exec(SCHEMA_SQL); await kho.exec(NGAN_HANG_SQL); await kho.exec(THE_SQL); await kho.exec(KHOA_HOC_SQL); }

// ---- xử lý yêu cầu ----
// Cấp thẻ hỏng thì việc chính (đăng ký, duyệt) vẫn xong; lần sau mở trang thẻ sẽ tự cấp tiếp
const the = async (f) => { try { return await f(); } catch (e) { console.error('the', e && e.message); } };
export async function xuLy(req, kho, { ip = '', khoaThe } = {}) {
  const url = new URL(req.url);
  const duong = url.pathname.replace(/^\/api\/thuc-hanh\//, '').replace(/\/$/, '');
  if (duong === 'trang-thai') return json({ mo: true, phien_ban: 1 });
  if (req.method === 'POST') {
    if (req.headers.get('x-pe') !== '1') return loi('Yêu cầu không hợp lệ.', 403);
    const nguon = req.headers.get('origin');
    if (nguon && new URL(nguon).host !== url.host) return loi('Yêu cầu không hợp lệ.', 403);
  }
  let than = {};
  if (req.method === 'POST') { try { than = await req.json(); } catch (e) { return loi('Dữ liệu gửi lên không đọc được.'); } if (!than || typeof than !== 'object') than = {}; }
  try {
    // Duyệt bài: danh sách công khai; ghi chỉ khi worker/index.js đã xác nhận đăng nhập quản trị của Quý Nhơn (đầu x-quyen do worker đặt)
    if (duong === 'duyet' && req.method === 'GET') return json({ ds: await kho.all('SELECT practice_id, slug, review_status, reviewed_by, reviewed_at FROM content_reviews') });
    if (duong === 'qt/duyet' && req.method === 'POST') {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin được duyệt bài.', 403);
      const id = String(than.practice_id || ''), slug = String(than.slug || ''), tt = than.review_status;
      if (!/^[A-Z]{2,4}-[A-Za-z0-9-]{1,60}$/.test(id) || !/^[a-z0-9-]{1,120}$/.test(slug) || !['da_duyet', 'cho_duyet'].includes(tt)) return loi('Dữ liệu duyệt không hợp lệ.');
      const ai = decodeURIComponent(req.headers.get('x-ten') || 'Admin').slice(0, 60), luc = bayGio();
      await kho.run('INSERT INTO content_reviews(practice_id,slug,review_status,reviewed_by,reviewed_at) VALUES(?,?,?,?,?) ON CONFLICT(practice_id) DO UPDATE SET slug=excluded.slug, review_status=excluded.review_status, reviewed_by=excluded.reviewed_by, reviewed_at=excluded.reviewed_at', id, slug, tt, ai, luc);
      return json({ ok: true, practice_id: id, review_status: tt, reviewed_by: ai, reviewed_at: luc });
    }
    // Đơn đặt lịch có thông tin sức khỏe: chỉ tài khoản Admin (quyền '*') xem và sửa
    if (duong === 'qt/dat-lich' || duong.startsWith('qt/dat-lich/')) {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin xem được đơn đặt lịch.', 403);
      return await qtDatLich(kho, duong.slice('qt/dat-lich/'.length), req.method, than);
    }
    if (duong === 'qt/luu-tam') {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin xem được danh sách này.', 403);
      return await qtLuuTam(kho, req.method);
    }
    if (duong === 'qt/gop-y') {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin xem được góp ý.', 403);
      return await qtGopY(kho, req.method, than);
    }
    if (duong === 'qt/app' || duong.startsWith('qt/app/')) {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin xem được danh sách này.', 403);
      const ai = decodeURIComponent(req.headers.get('x-ten') || 'Admin').slice(0, 60), r = await qtApp(kho, duong.slice(7), req.method, than, ai);
      if (duong === 'qt/app/vai-tro' && r.ok) await the(() => { const u = String(than.uid); if (than.tt !== 'ngung') return tuCap(kho, khoaThe, u, { vai: than.vai, tt: than.tt === 'duyet' ? 'duyet' : 'khong', khoa: than.khoa, ai }); if (than.vai === 'gv') return thoiGiangVien(kho, khoaThe, u, ai); });   // duyệt vai trò xong thì có thẻ
      return r;
    }
    // Ngân hàng đề (02/01/2027): nhập tệp, duyệt từng câu, mở cho học viên. Có đáp án nên chỉ Admin.
    if (duong === 'qt/ngan-hang' || duong.startsWith('qt/ngan-hang/')) {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin mở được ngân hàng đề.', 403);
      return await qtNganHang(kho, duong.slice(13), req.method, than, decodeURIComponent(req.headers.get('x-ten') || 'Admin').slice(0, 60));
    }
    // Thẻ do Học viện cấp (02/01/2027): quyền từng việc kiểm trong qtThe; trang xác thực thì ai cũng xem được bằng mã trong QR
    if (duong === 'qt/the' || duong.startsWith('qt/the/')) return await qtThe(kho, duong.slice(7), req.method, than, { khoaThe, quyen: (req.headers.get('x-quyen') || '').split(','), ai: decodeURIComponent(req.headers.get('x-ten') || 'Admin').slice(0, 60) });
    if (duong.startsWith('the/xac-thuc/') && req.method === 'GET') return await xacThuc(kho, duong.slice(13), { khoaThe, ip });
    // Khóa học có duyệt từng bài (02/01/2027): nhập tệp, duyệt bài, danh mục nội bộ, chấm thực hành. Chỉ Admin.
    if (duong === 'qt/khoa-hoc' || duong.startsWith('qt/khoa-hoc/')) {
      if (!(req.headers.get('x-quyen') || '').split(',').includes('*')) return loi('Chỉ tài khoản Admin mở được phần khóa học.', 403);
      return await qtKhoaHoc(kho, duong.slice(12), req.method, than, decodeURIComponent(req.headers.get('x-ten') || 'Admin').slice(0, 60), (n, mo) => nhomKhoa(kho, n, mo));
    }
    if (duong === 'app-nhom' && req.method === 'POST') return json({ nhom: await nhomApp(kho) });  // tên các nhóm học, cho màn đăng ký của app
    if (duong === 'dang-ky' && req.method === 'POST') return await dangKy(kho, than, ip);
    if (duong === 'dang-nhap' && req.method === 'POST') return await dangNhap(kho, than, ip);
    if (duong === 'khoi-phuc' && req.method === 'POST') return await khoiPhuc(kho, than, ip);
    if (duong === 'luu-tam/giai-ma' && req.method === 'POST') return giaiLuuTam(than, ip);  // tính xong trả ngay, không lưu
    if (duong === 'luu-tam/gop-y' && req.method === 'POST') return await gopY(kho, than, ip);  // chỉ cộng vào tổng số, không biết ai
    if (duong === 'gop-y' && req.method === 'GET') return await camNhanChung(kho);
    if (duong === 'gop-y' && req.method === 'POST') return await guiGopY(kho, than, async () => { if (!ip) return false; if (await biKhoa(kho, 'gy:' + ip)) return true; await ghiSai(kho, 'gy:' + ip); return false; });
    const nguoi = await nguoiDung(kho, req);
    if (duong.startsWith('dat-lich/')) {
      const chan = async () => { if (!ip) return false; if (await biKhoa(kho, 'dl:' + ip)) return true; await ghiSai(kho, 'dl:' + ip); return false; }; // 6 đơn mỗi lượt từ một IP
      const r = await datLich(kho, nguoi, duong.slice(9), req.method, than, chan);
      // "Đăng nhập một lần": mỗi lần mở trang Đặt lịch thì gia hạn phiên thêm 60 ngày
      if (nguoi && duong === 'dat-lich/ho-so') r.headers.set('set-cookie', await giaHan(kho, req, nguoi));
      return r;
    }
    if (duong.startsWith('luu-tam/')) {
      const r = await luuTam(kho, nguoi, duong.slice(8), req.method, than);
      if (nguoi && duong === 'luu-tam/ho-so') r.headers.set('set-cookie', await giaHan(kho, req, nguoi));
      return r;
    }
    if (!nguoi && duong === 'bai-luu' && req.method === 'GET') return json({ dang_nhap: false, ds: [] });  // khách: không báo lỗi đỏ
    if (!nguoi) return loi('Xin đăng nhập.', 401);
    if (duong === 'toi' && req.method === 'GET') return json({ nguoi: congKhai(nguoi) });
    if (duong === 'dang-xuat' && req.method === 'POST') { await kho.run('DELETE FROM auth_sessions WHERE token_hash=?', nguoi._phien); return json({ ok: true }, 200, { 'set-cookie': cookie('', 0) }); }
    if (duong === 'dong-bo' && req.method === 'POST') return await dongBo(kho, nguoi, than);
    if (duong.startsWith('app/')) { const r = await appTuThan(kho, nguoi, duong.slice(4), req.method, than); if (duong === 'app/dong-bo' && than.vai_tro && r.ok) await the(() => tuCap(kho, khoaThe, nguoi.id)); r.headers.set('set-cookie', await giaHan(kho, req, nguoi)); return r; }
    if (duong.startsWith('on-tap/')) { const r = await onTap(kho, nguoi, duong.slice(7), req.method, than, await vaiCua(kho, nguoi.id)); if (duong === 'on-tap/mo') r.headers.set('set-cookie', await giaHan(kho, req, nguoi)); return r; }
    if (duong.startsWith('the/')) { const r = await theCuaToi(kho, nguoi, duong.slice(4), req.method, than, { khoaThe }); r.headers.set('set-cookie', await giaHan(kho, req, nguoi)); return r; }
    if (duong.startsWith('khoa-hoc/')) { const r = await khoaHoc(kho, nguoi, duong.slice(9), req.method, than, await vaiCua(kho, nguoi.id)); if (duong === 'khoa-hoc/mo') r.headers.set('set-cookie', await giaHan(kho, req, nguoi)); return r; }
    if (duong === 'khach' && req.method === 'POST') return await ghiKhach(kho, nguoi, than);
    if (duong === 'xuat' && req.method === 'GET') return await xuat(kho, nguoi);
    if (duong === 'cai-dat' && req.method === 'GET') { const r = (await kho.all('SELECT data FROM user_settings WHERE user_id=?', nguoi.id))[0]; return json({ cai_dat: r ? JSON.parse(r.data) : {} }); }
    if (duong === 'cai-dat' && req.method === 'POST') {
      const s = JSON.stringify(than.cai_dat || {}); if (s.length > 4000) return loi('Cài đặt quá dài.');
      await kho.run('INSERT INTO user_settings(user_id,data,updated_at) VALUES(?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at', nguoi.id, s, bayGio());
      return json({ ok: true });
    }
    if (duong === 'bai-luu') return await baiLuu(kho, nguoi, req.method, than);
    if (duong === 'xoa-du-lieu' && req.method === 'POST') { if (than.xac_nhan !== 'XOA') return loi('Thiếu xác nhận.'); return json({ da_xoa: await xoaDuLieu(kho, nguoi.id) }); }
    if (duong === 'xoa-tai-khoan' && req.method === 'POST') {
      if (than.xac_nhan !== 'XOA') return loi('Thiếu xác nhận.');
      await xoaDuLieu(kho, nguoi.id);
      await xoaThe(kho, nguoi.id);
      for (const b of ['auth_sessions', 'guest_profiles', 'user_settings']) await kho.run(`DELETE FROM ${b} WHERE user_id=?`, nguoi.id);
      await kho.run('DELETE FROM users WHERE id=?', nguoi.id);
      return json({ ok: true }, 200, { 'set-cookie': cookie('', 0) });
    }
    return loi('Không có chức năng này.', 404);
  } catch (e) {
    return loi('Máy chủ gặp lỗi, xin thử lại sau.', 500);
  }
}

function congKhai(u) { return { id: u.id, ten_dang_nhap: u.ten_dang_nhap, ten_hien_thi: u.ten_hien_thi, created_at: u.created_at }; }
function cookie(gt, tuoi) { return `pe_tk=${gt}; HttpOnly; Secure; SameSite=Strict; Path=/api/thuc-hanh; Max-Age=${tuoi}`; }
async function moPhien(kho, uid) {
  const tk = hex(ngauNhien(32)), t = new Date();
  await kho.run('DELETE FROM auth_sessions WHERE user_id=? AND expires_at<?', uid, t.toISOString());
  await kho.run('INSERT INTO auth_sessions(token_hash,user_id,created_at,expires_at) VALUES(?,?,?,?)', await sha(tk), uid, t.toISOString(), new Date(+t + PHIEN_NGAY * 864e5).toISOString());
  return cookie(tk, PHIEN_NGAY * 86400);
}
async function nguoiDung(kho, req) {
  const m = (req.headers.get('cookie') || '').match(/(?:^|;\s*)pe_tk=([0-9a-f]{64})/);
  if (!m) return null;
  const h = await sha(m[1]);
  const r = (await kho.all('SELECT u.*, s.expires_at FROM auth_sessions s JOIN users u ON u.id=s.user_id WHERE s.token_hash=?', h))[0];
  if (!r || r.expires_at < bayGio()) return null;
  r._phien = h; return r;
}
async function giaHan(kho, req, u) {
  await kho.run('UPDATE auth_sessions SET expires_at=? WHERE token_hash=?', new Date(Date.now() + PHIEN_NGAY * 864e5).toISOString(), u._phien);
  return cookie(req.headers.get('cookie').match(/(?:^|;\s*)pe_tk=([0-9a-f]{64})/)[1], PHIEN_NGAY * 86400);
}
async function biKhoa(kho, khoa) { const r = (await kho.all('SELECT so,khoa_den FROM login_attempts WHERE khoa=?', khoa))[0]; return r && r.khoa_den > Date.now(); }
async function ghiSai(kho, khoa, toiDa = SAI_TOI_DA) {
  const r = (await kho.all('SELECT so FROM login_attempts WHERE khoa=?', khoa))[0];
  const so = (r ? r.so : 0) + 1;
  await kho.run('INSERT INTO login_attempts(khoa,so,khoa_den) VALUES(?,?,?) ON CONFLICT(khoa) DO UPDATE SET so=excluded.so, khoa_den=excluded.khoa_den', khoa, so >= toiDa ? 0 : so, so >= toiDa ? Date.now() + KHOA_PHUT * 60000 : 0);
}
async function xoaSai(kho, khoa) { await kho.run('DELETE FROM login_attempts WHERE khoa=?', khoa); }

async function dangKy(kho, t, ip) {
  const ten = chuanTen(t.ten_dang_nhap), mk = String(t.mat_khau || '');
  if (!tenHopLe(ten)) return loi('Tên đăng nhập là email hoặc số điện thoại.');
  if (mk.length < 8 || mk.length > 200) return loi('Mật khẩu cần từ 8 ký tự.');
  if (t.dong_y !== true) return loi('Cần đồng ý lưu dữ liệu để tạo tài khoản.');
  if (ip && await biKhoa(kho, 'dk:' + ip)) return loi('Tạo tài khoản quá nhiều lần, xin thử lại sau.', 429);
  if ((await kho.all('SELECT 1 FROM users WHERE ten_dang_nhap=?', ten)).length) return loi('Tên đăng nhập này đã có tài khoản. Xin đăng nhập.', 409);
  const id = crypto.randomUUID(), muoi = b64(ngauNhien(16)), muoi2 = b64(ngauNhien(16)), ma = maKhoiPhuc(), t0 = bayGio();
  await kho.run('INSERT INTO users(id,ten_dang_nhap,ten_hien_thi,mat_khau_hash,mat_khau_salt,khoi_phuc_hash,khoi_phuc_salt,dong_y_luc,seq,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,0,?,?)',
    id, ten, chu(t.ten_hien_thi, 60), await bam(mk, muoi), muoi, await bam(ma, muoi2), muoi2, t0, t0, t0);
  if (ip) await ghiSai(kho, 'dk:' + ip, DANG_KY_TOI_DA); // đếm số lần tạo tài khoản từ một IP (chống tạo hàng loạt)
  const u = (await kho.all('SELECT * FROM users WHERE id=?', id))[0];
  return json({ nguoi: congKhai(u), ma_khoi_phuc: ma }, 201, { 'set-cookie': await moPhien(kho, id) });
}
async function dangNhap(kho, t, ip) {
  const ten = chuanTen(t.ten_dang_nhap);
  if (await biKhoa(kho, 'dn:' + ten) || (ip && await biKhoa(kho, 'ip:' + ip))) return loi(`Sai quá nhiều lần. Xin thử lại sau ${KHOA_PHUT} phút.`, 429);
  const u = (await kho.all('SELECT * FROM users WHERE ten_dang_nhap=?', ten))[0];
  const ok = u && bangNhau(await bam(String(t.mat_khau || ''), u.mat_khau_salt), u.mat_khau_hash);
  if (!ok) { await ghiSai(kho, 'dn:' + ten); if (ip) await ghiSai(kho, 'ip:' + ip); return loi('Tên đăng nhập hoặc mật khẩu chưa đúng.', 401); }
  await xoaSai(kho, 'dn:' + ten);
  return json({ nguoi: congKhai(u) }, 200, { 'set-cookie': await moPhien(kho, u.id) });
}
async function khoiPhuc(kho, t, ip) {
  const ten = chuanTen(t.ten_dang_nhap), mk = String(t.mat_khau_moi || '');
  if (await biKhoa(kho, 'kp:' + ten) || (ip && await biKhoa(kho, 'ip:' + ip))) return loi(`Sai quá nhiều lần. Xin thử lại sau ${KHOA_PHUT} phút.`, 429);
  if (mk.length < 8) return loi('Mật khẩu mới cần từ 8 ký tự.');
  const u = (await kho.all('SELECT * FROM users WHERE ten_dang_nhap=?', ten))[0];
  const ma = String(t.ma_khoi_phuc || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/(.{4})(?=.)/g, '$1-');
  const ok = u && bangNhau(await bam(ma, u.khoi_phuc_salt), u.khoi_phuc_hash);
  if (!ok) { await ghiSai(kho, 'kp:' + ten); if (ip) await ghiSai(kho, 'ip:' + ip); return loi('Mã khôi phục chưa đúng.', 401); }
  const muoi = b64(ngauNhien(16)), ma_moi = maKhoiPhuc(), muoi2 = b64(ngauNhien(16));
  await kho.run('UPDATE users SET mat_khau_hash=?, mat_khau_salt=?, khoi_phuc_hash=?, khoi_phuc_salt=?, updated_at=? WHERE id=?', await bam(mk, muoi), muoi, await bam(ma_moi, muoi2), muoi2, bayGio(), u.id);
  await kho.run('DELETE FROM auth_sessions WHERE user_id=?', u.id); // đăng xuất mọi thiết bị cũ
  await xoaSai(kho, 'kp:' + ten);
  return json({ nguoi: congKhai(u), ma_khoi_phuc: ma_moi }, 200, { 'set-cookie': await moPhien(kho, u.id) });
}

async function soMoi(kho, uid) {
  await kho.run('UPDATE users SET seq=seq+1 WHERE id=?', uid);
  return (await kho.all('SELECT seq FROM users WHERE id=?', uid))[0].seq;
}
function raNgoai(kind, r) {
  return { id: r.id, kind, practice_id: r.practice_id, data: JSON.parse(r.data), created_at: r.created_at, updated_at: r.updated_at, deleted_at: r.deleted_at, schema_version: r.schema_version, seq: r.seq };
}
function hopLe(r) {
  if (!r || typeof r !== 'object' || !RE_UUID.test(r.id || '') || !BANG[r.kind]) return false;
  if (!RE_ISO.test(r.updated_at || '') || !RE_ISO.test(r.created_at || '')) return false;
  if (r.deleted_at != null && !RE_ISO.test(r.deleted_at)) return false;
  if (!r.data || typeof r.data !== 'object' || Array.isArray(r.data)) return false;
  if (r.practice_id != null && !/^[A-Z]{2,4}-[A-Za-z0-9-]{1,60}$/.test(r.practice_id)) return false;
  return JSON.stringify(r.data).length <= DU_LIEU_TOI_DA;
}
// Thử thách: gộp các ngày đã hoàn thành của hai bên (không để thiết bị này xóa mất ngày đã làm ở thiết bị kia)
function gopThuThach(a, b) {
  const d = { ...a, ...b, days: { ...(a.days || {}) } };
  for (const [k, v] of Object.entries(b.days || {})) if (!d.days[k] || (v.done_at || '') > (d.days[k].done_at || '')) d.days[k] = v;
  if (!d.completed_at && (a.completed_at || b.completed_at)) d.completed_at = a.completed_at || b.completed_at;
  return d;
}
async function nhatKy(kho, uid, r, viec, cu) { await kho.run('INSERT INTO sync_logs(user_id,record_id,kind,viec,du_lieu_cu,luc) VALUES(?,?,?,?,?,?)', uid, r.id, r.kind, viec, cu, bayGio()); }

async function dongBo(kho, u, t) {
  const ds = Array.isArray(t.ban_ghi) ? t.ban_ghi : [];
  if (ds.length > LO_TOI_DA) return loi(`Mỗi lần gửi tối đa ${LO_TOI_DA} bản ghi.`, 413);
  const ket_qua = [];
  for (const r of ds) {
    if (!hopLe(r)) { ket_qua.push({ id: r && r.id, tt: 'tu_choi', ly_do: 'sai_dinh_dang' }); continue; }
    const bang = BANG[r.kind];
    const ex = (await kho.all(`SELECT * FROM ${bang} WHERE id=?`, r.id))[0];
    const khac = !ex && (await Promise.all(Object.values(BANG).filter(x => x !== bang).map(x => kho.all(`SELECT user_id FROM ${x} WHERE id=?`, r.id)))).flat()[0];
    if ((ex && ex.user_id !== u.id) || khac) { ket_qua.push({ id: r.id, tt: 'tu_choi', ly_do: 'trung_ma' }); continue; }
    const du_lieu = r.deleted_at ? JSON.stringify({ practice_id: r.practice_id || null }) : JSON.stringify(r.data);
    if (!ex) {
      await kho.run(`INSERT INTO ${bang}(id,user_id,practice_id,data,created_at,updated_at,deleted_at,schema_version,seq) VALUES(?,?,?,?,?,?,?,?,?)`,
        r.id, u.id, r.practice_id || null, du_lieu, r.created_at, r.updated_at, r.deleted_at || null, r.schema_version || 1, await soMoi(kho, u.id));
      ket_qua.push({ id: r.id, tt: 'ok' }); continue;
    }
    if (r.updated_at === ex.updated_at) { ket_qua.push({ id: r.id, tt: 'ok' }); continue; } // gửi lại lần nữa: không tạo trùng
    if (r.updated_at > ex.updated_at) {
      let moi = du_lieu;
      if (r.kind === 'challenge' && !r.deleted_at && !ex.deleted_at) moi = JSON.stringify(gopThuThach(JSON.parse(ex.data), r.data));
      await nhatKy(kho, u.id, r, 'ghi_de', ex.data); // giữ bản cũ, không mất lịch sử
      await kho.run(`UPDATE ${bang} SET practice_id=?, data=?, updated_at=?, deleted_at=?, schema_version=?, seq=? WHERE id=? AND user_id=?`,
        r.practice_id || null, moi, r.updated_at, r.deleted_at || null, r.schema_version || 1, await soMoi(kho, u.id), r.id, u.id);
      const sau = (await kho.all(`SELECT * FROM ${bang} WHERE id=?`, r.id))[0];
      ket_qua.push(moi === du_lieu ? { id: r.id, tt: 'ok' } : { id: r.id, tt: 'xung_dot', ban_ghi: raNgoai(r.kind, sau) });
      continue;
    }
    // Bản gửi lên cũ hơn bản trên máy chủ: giữ bản máy chủ, lưu bản gửi lên vào sync_logs để không mất
    await nhatKy(kho, u.id, r, 'xung_dot_giu_may_chu', du_lieu);
    if (r.kind === 'challenge' && !r.deleted_at && !ex.deleted_at) {
      const gop = JSON.stringify(gopThuThach(r.data, JSON.parse(ex.data)));
      if (gop !== ex.data) await kho.run(`UPDATE ${bang} SET data=?, updated_at=?, seq=? WHERE id=? AND user_id=?`, gop, bayGio(), await soMoi(kho, u.id), r.id, u.id);
    }
    ket_qua.push({ id: r.id, tt: 'xung_dot', ban_ghi: raNgoai(r.kind, (await kho.all(`SELECT * FROM ${bang} WHERE id=?`, r.id))[0]) });
  }
  if (ds.length) await tinhTienTrinh(kho, u.id);
  const con_tro = Math.max(0, parseInt(t.con_tro, 10) || 0);
  const moi = [];
  for (const [kind, bang] of Object.entries(BANG)) for (const r of await kho.all(`SELECT * FROM ${bang} WHERE user_id=? AND seq>? ORDER BY seq LIMIT 1000`, u.id, con_tro)) moi.push(raNgoai(kind, r));
  moi.sort((a, b) => a.seq - b.seq);
  const cuoi = (await kho.all('SELECT seq FROM users WHERE id=?', u.id))[0].seq;
  return json({ ket_qua, moi, con_tro: moi.length >= 1000 ? moi[moi.length - 1].seq : cuoi });
}
async function tinhTienTrinh(kho, uid) {
  await kho.run('DELETE FROM progress_records WHERE user_id=?', uid);
  await kho.run(`INSERT INTO progress_records(user_id,ngay,giay,so_buoi)
    SELECT ?, ngay, SUM(giay), COUNT(*) FROM (
      SELECT json_extract(data,'$.ngay') AS ngay, json_extract(data,'$.actual_sec') AS giay FROM practice_sessions WHERE user_id=? AND deleted_at IS NULL AND json_extract(data,'$.actual_sec')>=30
      UNION ALL
      SELECT json_extract(data,'$.ngay'), COALESCE(json_extract(data,'$.phut'),0)*60 FROM practice_journals WHERE user_id=? AND deleted_at IS NULL AND json_extract(data,'$.session_id') IS NULL AND COALESCE(json_extract(data,'$.hoan_thanh'),'tron')<>'chua'
    ) WHERE ngay IS NOT NULL GROUP BY ngay`, uid, uid, uid);
}
async function ghiKhach(kho, u, t) {
  const g = chu(t.guest_id, 60);
  if (!/^guest-[0-9a-f-]{36}$/i.test(g)) return loi('Mã khách không hợp lệ.');
  const ex = (await kho.all('SELECT user_id FROM guest_profiles WHERE guest_id=?', g))[0];
  if (ex && ex.user_id !== u.id) return loi('Mã khách đã gắn với tài khoản khác.', 409);
  await kho.run('INSERT INTO guest_profiles(guest_id,user_id,so_ban_ghi,migrated_at) VALUES(?,?,?,?) ON CONFLICT(guest_id) DO UPDATE SET so_ban_ghi=excluded.so_ban_ghi, migrated_at=excluded.migrated_at',
    g, u.id, Math.max(0, parseInt(t.so_ban_ghi, 10) || 0), bayGio());
  return json({ ok: true });
}
async function xuat(kho, u) {
  const ban_ghi = [];
  for (const [kind, bang] of Object.entries(BANG)) for (const r of await kho.all(`SELECT * FROM ${bang} WHERE user_id=? AND deleted_at IS NULL ORDER BY created_at`, u.id)) ban_ghi.push(raNgoai(kind, r));
  const cd = (await kho.all('SELECT data FROM user_settings WHERE user_id=?', u.id))[0];
  const bai_da_luu = await kho.all('SELECT url, title, saved_at FROM saved_articles WHERE user_id=? ORDER BY saved_at DESC', u.id);
  return json({ dinh_dang: 'duc-nghiem-tri-thuc-hanh', schema_version: 1, xuat_luc: bayGio(), nguoi: congKhai(u), cai_dat: cd ? JSON.parse(cd.data) : {}, ban_ghi, bai_da_luu, ...await xuatDatLich(kho, u.id), ...await xuatLuuTam(kho, u.id), ...await xuatApp(kho, u.id), ...await xuatNganHang(kho, u.id), ...await xuatThe(kho, u.id), ...await xuatKhoaHoc(kho, u.id) });
}
async function xoaDuLieu(kho, uid) {
  let n = 0;
  for (const bang of Object.values(BANG)) { n += (await kho.all(`SELECT COUNT(*) AS n FROM ${bang} WHERE user_id=?`, uid))[0].n; await kho.run(`DELETE FROM ${bang} WHERE user_id=?`, uid); }
  for (const b of ['progress_records', 'achievements', 'sync_logs', 'saved_articles']) await kho.run(`DELETE FROM ${b} WHERE user_id=?`, uid);
  await xoaDatLich(kho, uid);
  await xoaLuuTam(kho, uid);
  await xoaApp(kho, uid);
  await xoaNganHang(kho, uid);
  await xoaKhoaHoc(kho, uid);
  return n;
}

// ---- Bài đã lưu (nút "Lưu" cuối mỗi bài viết) ----
// GET: danh sách. POST {them:[{u,t,l}], bo:[u]}: thêm/bỏ, trả danh sách mới. Chỉ giữ địa chỉ trong web + tên bài.
const BAI_LUU_TOI_DA = 300;
const RE_DUONG_BAI = /^\/[A-Za-z0-9\-._~\/%]*(\?id=\d{1,9})?$/;
async function baiLuu(kho, u, phuong, than) {
  if (phuong === 'POST') {
    const them = Array.isArray(than.them) ? than.them.slice(0, BAI_LUU_TOI_DA) : [];
    const bo = Array.isArray(than.bo) ? than.bo.slice(0, BAI_LUU_TOI_DA) : [];
    for (const x of bo) { const d = chu(x, 300); if (RE_DUONG_BAI.test(d)) await kho.run('DELETE FROM saved_articles WHERE user_id=? AND url=?', u.id, d); }
    for (const x of them) {
      const d = chu(x && x.u, 300), t = chu(x && x.t, 160) || d;
      const l = RE_ISO.test(String(x && x.l || '')) ? x.l : bayGio();
      if (!RE_DUONG_BAI.test(d)) continue;
      await kho.run('INSERT INTO saved_articles(user_id,url,title,saved_at) VALUES(?,?,?,?) ON CONFLICT(user_id,url) DO UPDATE SET title=excluded.title', u.id, d, t, l);
    }
    const n = (await kho.all('SELECT COUNT(*) AS n FROM saved_articles WHERE user_id=?', u.id))[0].n;
    if (n > BAI_LUU_TOI_DA) await kho.run('DELETE FROM saved_articles WHERE user_id=? AND url IN (SELECT url FROM saved_articles WHERE user_id=? ORDER BY saved_at ASC LIMIT ?)', u.id, u.id, n - BAI_LUU_TOI_DA);
  } else if (phuong !== 'GET') return loi('Không có chức năng này.', 404);
  const ds = await kho.all('SELECT url AS u, title AS t, saved_at AS l FROM saved_articles WHERE user_id=? ORDER BY saved_at DESC', u.id);
  return json({ ds });
}

// ---- Durable Object (cách A) ----
export class ThucHanh {
  constructor(ctx, env) {
    this.env = env;
    this.kho = khoDO(ctx.storage.sql);
    ctx.blockConcurrencyWhile(() => taoBang(this.kho));
  }
  async fetch(req) { return xuLy(req, this.kho, { ip: req.headers.get('x-ip') || '', khoaThe: this.env && this.env.THE_KHOA }); }
}

// ---- điểm vào từ worker/index.js ----
export async function apiThucHanh(req, env) {
  const ip = req.headers.get('cf-connecting-ip') || '';
  if (env.THUC_HANH) {
    const dau = new Headers(req.headers); dau.set('x-ip', ip);
    return env.THUC_HANH.get(env.THUC_HANH.idFromName('thuc-hanh')).fetch(new Request(req, { headers: dau }));
  }
  if (env.THUC_HANH_DB) return xuLy(req, khoD1(env.THUC_HANH_DB), { ip, khoaThe: env.THE_KHOA });
  return json({ mo: false, loi: 'Tài khoản thành viên chưa mở.' }, 503);
}
