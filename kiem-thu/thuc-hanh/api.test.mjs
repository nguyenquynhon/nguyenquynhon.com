// Kiểm thử máy chủ Practice Engine (worker/thuc-hanh.js) trên SQLite cục bộ. Chạy: node --test kiem-thu/thuc-hanh/
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy, apiThucHanh } from '../../worker/thuc-hanh.js';
import { SCHEMA_SQL } from '../../worker/thuc-hanh-schema.js';
import { NGAN_HANG_SQL } from '../../worker/ngan-hang.js';
import { THE_SQL } from '../../worker/the.js';
import { KHOA_HOC_SQL } from '../../worker/khoa-hoc.js';

const GOC = 'https://thu.local/api/thuc-hanh/';
function may(kho) {
  let cookie = '';
  const goi = async (duong, than, { dau = {}, ip = '1.1.1.1', phuong_thuc } = {}) => {
    const h = { 'content-type': 'application/json', 'x-pe': '1', cookie, ...dau };
    const r = await xuLy(new Request(GOC + duong, { method: phuong_thuc || (than ? 'POST' : 'GET'), headers: h, body: than ? JSON.stringify(than) : undefined }), kho, { ip });
    const sc = r.headers.get('set-cookie'); if (sc) cookie = sc.split(';')[0].replace(/^pe_tk=$/, '');
    return { s: r.status, j: await r.json(), sc };
  };
  return { goi, quen: () => { cookie = ''; }, get cookie() { return cookie; } };
}
const iso = (ms = 0) => new Date(Date.UTC(2026, 11, 12, 8) + ms).toISOString();
const rec = (o = {}) => ({ id: crypto.randomUUID(), kind: 'journal', practice_id: 'PL-001', data: { ngay: '2026-12-12', phut: 5, hoan_thanh: 'tron' }, created_at: iso(), updated_at: iso(), deleted_at: null, schema_version: 1, ...o });

test('migration .sql trùng với lược đồ trong mã', () => {
  // các file migration nối theo thứ tự (0001, 0002…) phải đúng bằng lược đồ trong mã (bỏ qua dòng chú thích)
  const thuMuc = new URL('../../migrations/thuc-hanh/', import.meta.url);
  const boChu = (x) => x.split('\n').filter(d => !d.trim().startsWith('--')).join('\n').trim();
  const f = fs.readdirSync(thuMuc).filter(x => x.endsWith('.sql')).sort().map(x => boChu(fs.readFileSync(new URL(x, thuMuc), 'utf8'))).join('\n');
  assert.equal(f, boChu(SCHEMA_SQL) + '\n' + boChu(NGAN_HANG_SQL) + '\n' + boChu(THE_SQL) + '\n' + boChu(KHOA_HOC_SQL));   // bảng ngân hàng đề ở worker/ngan-hang.js, bảng thẻ ở worker/the.js
  for (const b of ['users', 'guest_profiles', 'practice_contents', 'practice_categories', 'practice_steps', 'practice_media', 'assessment_questions', 'assessment_results', 'quiz_questions', 'quiz_attempts',
    'practice_challenges', 'challenge_days', 'challenge_participants', 'practice_sessions', 'practice_journals', 'progress_records', 'achievements', 'user_settings', 'sync_logs', 'saved_articles'])
    assert.match(SCHEMA_SQL, new RegExp(`CREATE TABLE IF NOT EXISTS ${b} \\(`), `thiếu bảng ${b}`);
});

test('chưa có binding máy chủ → 503 {mo:false}', async () => {
  const r = await apiThucHanh(new Request(GOC + 'trang-thai'), {});
  assert.equal(r.status, 503); assert.equal((await r.json()).mo, false);
});

test('đăng ký, đăng nhập, sai mật khẩu, khóa 15 phút, khôi phục', async () => {
  const { kho } = await taoKho();
  const a = may(kho);
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'abc', mat_khau: '12345678', dong_y: true })).s, 400, 'tên không phải email/điện thoại');
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'a@b.vn', mat_khau: '123', dong_y: true })).s, 400, 'mật khẩu ngắn');
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'a@b.vn', mat_khau: '12345678' })).s, 400, 'thiếu đồng ý');
  const dk = await a.goi('dang-ky', { ten_dang_nhap: ' A@B.vn ', mat_khau: 'matkhau-1', dong_y: true, ten_hien_thi: 'An' });
  assert.equal(dk.s, 201); assert.match(dk.j.ma_khoi_phuc, /^[A-Z2-9]{4}(-[A-Z2-9]{4}){3}$/); assert.match(dk.sc, /HttpOnly; Secure; SameSite=Strict; Path=\/api\/thuc-hanh/);
  assert.equal((await a.goi('toi')).j.nguoi.ten_dang_nhap, 'a@b.vn');
  const u = (await kho.all('SELECT * FROM users'))[0];
  assert.ok(!JSON.stringify(u).includes('matkhau-1'), 'không lưu mật khẩu gốc');
  assert.equal((await kho.all('SELECT token_hash FROM auth_sessions'))[0].token_hash.length, 64);
  assert.ok(!a.cookie.includes((await kho.all('SELECT token_hash FROM auth_sessions'))[0].token_hash), 'máy chủ chỉ giữ bản băm phiên');
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'a@b.vn', mat_khau: 'matkhau-1', dong_y: true })).s, 409, 'trùng tên');
  const b = may(kho);
  for (let i = 0; i < 5; i++) assert.equal((await b.goi('dang-nhap', { ten_dang_nhap: 'a@b.vn', mat_khau: 'sai' }, { ip: '2.2.2.' + i })).s, 401);
  assert.equal((await b.goi('dang-nhap', { ten_dang_nhap: 'a@b.vn', mat_khau: 'sai' }, { ip: '2.2.3.1' })).s, 401);
  assert.equal((await b.goi('dang-nhap', { ten_dang_nhap: 'a@b.vn', mat_khau: 'matkhau-1' }, { ip: '2.2.3.2' })).s, 429, 'sai 6 lần thì khóa');
  await kho.run('DELETE FROM login_attempts');
  assert.equal((await b.goi('dang-nhap', { ten_dang_nhap: 'a@b.vn', mat_khau: 'matkhau-1' })).s, 200);
  assert.equal((await b.goi('khoi-phuc', { ten_dang_nhap: 'a@b.vn', ma_khoi_phuc: 'AAAA-BBBB-CCCC-DDDD', mat_khau_moi: 'moimoimoi' })).s, 401);
  const kp = await b.goi('khoi-phuc', { ten_dang_nhap: 'a@b.vn', ma_khoi_phuc: dk.j.ma_khoi_phuc.toLowerCase(), mat_khau_moi: 'moimoimoi' });
  assert.equal(kp.s, 200); assert.notEqual(kp.j.ma_khoi_phuc, dk.j.ma_khoi_phuc, 'mã khôi phục dùng một lần, cấp mã mới');
  assert.equal((await a.goi('toi')).s, 401, 'đổi mật khẩu → phiên thiết bị cũ hết hạn');
  assert.equal((await b.goi('dang-xuat', {})).s, 200); assert.equal((await b.goi('toi')).s, 401);
});

test('chặn gửi chéo trang: thiếu x-pe hoặc khác nguồn', async () => {
  const { kho } = await taoKho();
  const a = may(kho);
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'x@y.vn', mat_khau: '12345678', dong_y: true }, { dau: { 'x-pe': '' } })).s, 403);
  assert.equal((await a.goi('dang-ky', { ten_dang_nhap: 'x@y.vn', mat_khau: '12345678', dong_y: true }, { dau: { origin: 'https://ke-xau.vn' } })).s, 403);
});

test('đồng bộ: thêm, gửi lại không trùng, xung đột, xóa, gộp thử thách, kéo về thiết bị khác', async () => {
  const { kho } = await taoKho();
  const m1 = may(kho);
  await m1.goi('dang-ky', { ten_dang_nhap: '0915000000', mat_khau: '12345678', dong_y: true });
  const r1 = rec(), r2 = rec({ kind: 'session', data: { ngay: '2026-12-12', actual_sec: 300, completed: true } });
  let k = await m1.goi('dong-bo', { ban_ghi: [r1, r2], con_tro: 0 });
  assert.deepEqual(k.j.ket_qua.map(x => x.tt), ['ok', 'ok']); assert.equal(k.j.moi.length, 2);
  const ct = k.j.con_tro;
  k = await m1.goi('dong-bo', { ban_ghi: [r1, r1, r2], con_tro: ct });
  assert.deepEqual(k.j.ket_qua.map(x => x.tt), ['ok', 'ok', 'ok']);
  assert.equal((await kho.all('SELECT COUNT(*) n FROM practice_journals'))[0].n, 1, 'gửi trùng không tạo bản ghi trùng');
  assert.equal(k.j.moi.length, 0);
  // thiết bị 2 đăng nhập, kéo về
  const m2 = may(kho); await m2.goi('dang-nhap', { ten_dang_nhap: '0915000000', mat_khau: '12345678' });
  k = await m2.goi('dong-bo', { ban_ghi: [], con_tro: 0 });
  assert.deepEqual(k.j.moi.map(x => x.id).sort(), [r1.id, r2.id].sort());
  // thiết bị 2 sửa mới hơn → thắng; bản cũ vào sync_logs
  const r1b = { ...r1, data: { ...r1.data, ghi_chu: 'từ máy 2' }, updated_at: iso(60000) };
  assert.equal((await m2.goi('dong-bo', { ban_ghi: [r1b], con_tro: k.j.con_tro })).j.ket_qua[0].tt, 'ok');
  // thiết bị 1 gửi bản sửa cũ hơn → xung đột, nhận bản máy chủ, bản của máy 1 được lưu lại
  const r1c = { ...r1, data: { ...r1.data, ghi_chu: 'từ máy 1' }, updated_at: iso(30000) };
  k = await m1.goi('dong-bo', { ban_ghi: [r1c], con_tro: ct });
  assert.equal(k.j.ket_qua[0].tt, 'xung_dot'); assert.equal(k.j.ket_qua[0].ban_ghi.data.ghi_chu, 'từ máy 2');
  const log = await kho.all('SELECT viec, du_lieu_cu FROM sync_logs ORDER BY id');
  assert.deepEqual(log.map(x => x.viec), ['ghi_de', 'xung_dot_giu_may_chu']);
  assert.match(log[1].du_lieu_cu, /từ máy 1/, 'không mất bản bị thua');
  // xóa đồng bộ (bản ghi xóa mềm, dữ liệu được dọn)
  k = await m2.goi('dong-bo', { ban_ghi: [{ ...r1b, deleted_at: iso(90000), updated_at: iso(90000) }], con_tro: 0 });
  const xoa = (await kho.all('SELECT data, deleted_at FROM practice_journals WHERE id=?', r1.id))[0];
  assert.ok(xoa.deleted_at); assert.ok(!xoa.data.includes('máy 2'));
  k = await m1.goi('dong-bo', { ban_ghi: [], con_tro: ct });
  assert.ok(k.j.moi.some(x => x.id === r1.id && x.deleted_at), 'thiết bị kia nhận được lệnh xóa');
  // thử thách: hai máy hoàn thành hai ngày khác nhau → máy chủ gộp, không mất ngày nào
  const tt = rec({ kind: 'challenge', data: { challenge_id: 'TT-PL001-7', total: 7, days: {} } });
  await m1.goi('dong-bo', { ban_ghi: [tt], con_tro: 0 });
  const t1 = { ...tt, data: { ...tt.data, days: { 1: { done_at: iso(1000), ngay: '2026-12-12' } } }, updated_at: iso(1000) };
  const t2 = { ...tt, data: { ...tt.data, days: { 2: { done_at: iso(2000), ngay: '2026-12-13' } } }, updated_at: iso(2000) };
  await m2.goi('dong-bo', { ban_ghi: [t2], con_tro: 0 });
  k = await m1.goi('dong-bo', { ban_ghi: [t1], con_tro: 0 });
  assert.equal(k.j.ket_qua[0].tt, 'xung_dot');
  assert.deepEqual(Object.keys(k.j.ket_qua[0].ban_ghi.data.days).sort(), ['1', '2']);
  // tiến trình theo ngày trên máy chủ từ dữ liệu thật
  const pr = await kho.all('SELECT * FROM progress_records');
  assert.deepEqual(pr.map(x => [x.ngay, x.giay]), [['2026-12-12', 300]]);
});

test('từ chối dữ liệu sai, quá lớn, và mã bản ghi của người khác', async () => {
  const { kho } = await taoKho();
  const a = may(kho), b = may(kho);
  await a.goi('dang-ky', { ten_dang_nhap: 'a@a.vn', mat_khau: '12345678', dong_y: true });
  await b.goi('dang-ky', { ten_dang_nhap: 'b@b.vn', mat_khau: '12345678', dong_y: true });
  const r = rec();
  await a.goi('dong-bo', { ban_ghi: [r], con_tro: 0 });
  let k = await b.goi('dong-bo', { ban_ghi: [{ ...r, updated_at: iso(99999), data: { chiem: 1 } }], con_tro: 0 });
  assert.equal(k.j.ket_qua[0].tt, 'tu_choi', 'không ghi đè bản ghi người khác');
  assert.equal(k.j.moi.length, 0, 'không đọc được nhật ký người khác');
  assert.ok(!JSON.stringify((await b.goi('xuat')).j).includes(r.id), 'xuất dữ liệu chỉ có của mình');
  k = await b.goi('dong-bo', { ban_ghi: [{ ...rec(), kind: 'lạ' }, { ...rec(), id: '1 OR 1=1' }, { ...rec(), data: { x: 'a'.repeat(20000) } }, { ...rec(), practice_id: "x'; DROP TABLE users;--" }], con_tro: 0 });
  assert.deepEqual(k.j.ket_qua.map(x => x.tt), ['tu_choi', 'tu_choi', 'tu_choi', 'tu_choi']);
  assert.equal((await kho.all('SELECT COUNT(*) n FROM users'))[0].n, 2);
  assert.equal((await b.goi('dong-bo', { ban_ghi: Array.from({ length: 201 }, () => rec()) })).s, 413);
  const c = may(kho); assert.equal((await c.goi('xuat')).s, 401, 'chưa đăng nhập không xuất được');
  assert.equal((await c.goi('dong-bo', { ban_ghi: [] }, { dau: { cookie: 'pe_tk=' + 'f'.repeat(64) } })).s, 401, 'phiên giả bị từ chối');
});

test('xuất, xóa dữ liệu, xóa tài khoản, gắn mã khách', async () => {
  const { kho } = await taoKho();
  const a = may(kho);
  await a.goi('dang-ky', { ten_dang_nhap: 'c@c.vn', mat_khau: '12345678', dong_y: true });
  const g = 'guest-' + crypto.randomUUID();
  assert.equal((await a.goi('khach', { guest_id: g, so_ban_ghi: 3 })).s, 200);
  assert.equal((await a.goi('khach', { guest_id: 'xau' })).s, 400);
  await a.goi('dong-bo', { ban_ghi: [rec(), rec({ kind: 'quiz', data: { score: 4, total: 5 } }), rec({ kind: 'assessment', data: { score: 8, max: 16, phase: 'truoc' } })], con_tro: 0 });
  await a.goi('cai-dat', { cai_dat: { nhac: { on: true } } });
  const x = await a.goi('xuat');
  assert.equal(x.j.ban_ghi.length, 3); assert.equal(x.j.cai_dat.nhac.on, true); assert.equal(x.j.dinh_dang, 'duc-nghiem-tri-thuc-hanh');
  assert.equal((await a.goi('xoa-du-lieu', {})).s, 400, 'cần xác nhận');
  assert.equal((await a.goi('xoa-du-lieu', { xac_nhan: 'XOA' })).j.da_xoa, 3);
  assert.equal((await a.goi('xuat')).j.ban_ghi.length, 0);
  assert.equal((await a.goi('xoa-tai-khoan', { xac_nhan: 'XOA' })).s, 200);
  for (const b of ['users', 'auth_sessions', 'guest_profiles', 'user_settings', 'sync_logs', 'practice_journals']) assert.equal((await kho.all(`SELECT COUNT(*) n FROM ${b}`))[0].n, 0, `còn sót ${b}`);
  assert.equal((await a.goi('toi')).s, 401);
});
