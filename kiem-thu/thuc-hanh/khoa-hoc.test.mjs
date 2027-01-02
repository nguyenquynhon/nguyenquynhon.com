// Khóa học có duyệt từng bài: nhập tệp, duyệt, phiên bản, giữ kín nội dung chưa duyệt và danh mục nội bộ, chấm thực hành.
// Kiểm thêm với tệp thật: KHOA_HOC=/đường/dẫn/tệp.json node --test kiem-thu/thuc-hanh/khoa-hoc.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';
import { coLieu, docKhoa, dauMuc } from '../../worker/khoa-hoc.js';
import { khoaGia } from '../khoa-hoc/khoa-gia.mjs';
import { khoaLinhSoGia } from '../khoa-hoc/khoa-linh-so-gia.mjs';

const KHOA = 'SKTT-KTV-YHCT', DE = KHOA + '-PD';
const goi = (kho) => { let ck = ''; return async (d, than = {}, them = {}) => { const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/' + d, { method: them.get ? 'GET' : 'POST', ...(!them.get && { body: JSON.stringify(than) }), headers: { 'content-type': 'application/json', 'x-pe': '1', cookie: ck, ...(them.q && { 'x-quyen': them.q, 'x-ten': encodeURIComponent('Thầy Nhơn') }) } }), kho, {}); const c = r.headers.get('set-cookie'); if (c) ck = c.split(';')[0]; return { s: r.status, d: await r.json() }; }; };
async function dung(tep = khoaGia()) {
  const { kho } = await taoKho(), q0 = goi(kho), qt = (v, t, q = '*') => q0('qt/khoa-hoc' + (v ? '/' + v : ''), { khoa: KHOA, ...t }, { q, get: !v }), ng = {};
  for (const [n, s, vai] of [['a', '0912000001', 'yhct'], ['b', '0912000002', 'yhct'], ['ytl', '0912000003', 'ytl'], ['gv', '0912000004', 'gv'], ['ngoai', '0912000005', '']]) {
    const g = goi(kho); await g('dang-ky', { ten_dang_nhap: s, mat_khau: '12345678', dong_y: true }); g.uid = (await kho.all('SELECT id FROM users WHERE ten_dang_nhap=?', s))[0].id; ng[n] = g;
    if (vai) assert.equal((await q0('qt/app/vai-tro', { uid: g.uid, vai, tt: 'duyet', han: 'mai' }, { q: '*' })).s, 200);
  }
  assert.equal((await qt('nhap', { tep })).s, 200);
  const muc = async () => (await qt('muc')).d.muc, d = (loai, ma, kq = 'duyet', pb = 1) => qt('duyet', { loai, ma, pb, kq });
  return { kho, qt, q0, muc, d, tep, h: (g, v, t) => g('khoa-hoc/' + v, { khoa: KHOA, ...t }), ...ng };
}
const B = (t, i) => t.modules.flatMap((m) => m.lessons)[i].id;

test('nhập tệp: quyền, xem trước, lặp lại, không tự duyệt, tệp sai thì không nhập gì', async () => {
  const { kho } = await taoKho(), q = goi(kho), qt = (v, t, quyen = '*') => q('qt/khoa-hoc/' + v, { khoa: KHOA, ...t }, { q: quyen }), tep = khoaGia(), dem = async () => (await kho.all('SELECT COUNT(*) AS n FROM kh_muc'))[0].n;
  assert.equal((await qt('nhap', { tep }, '')).s, 403); assert.equal((await qt('muc', {}, 'cong_dong,pl_soan')).s, 403);
  let r = await qt('nhap', { tep, xem: true }); assert.deepEqual(r.d.so, { phan: 2, bai: 6, tc: 4, dm: 4, cau: 3 }); assert.equal(await dem(), 0);
  tep.modules[0].lessons[0].approved_for_student = true; tep.supplementary_quiz[0].approved_for_practice = true;
  r = await qt('nhap', { tep }); assert.equal(r.d.bo_co_duyet, 2); assert.equal(await dem(), 16); assert.equal((await kho.all("SELECT * FROM kh_muc WHERE tt<>'cho'")).length, 0); assert.equal((await kho.all("SELECT * FROM nh_cau WHERE on_tap=1 OR tt<>'cho'")).length, 0);
  await qt('duyet', { loai: 'bai', ma: B(tep, 0), pb: 1, kq: 'duyet' });
  r = await qt('nhap', { tep }); assert.deepEqual([r.d.moi, r.d.doi.length, r.d.giu], [0, 0, 16]); assert.equal(await dem(), 16); assert.equal((await qt('muc')).d.muc[0].tt, 'duyet');
  for (const pha of [(x) => { x.modules[0].lessons.pop(); }, (x) => { x.formula_catalog[0].original_number = '31'; }, (x) => { x.formula_catalog[0].recipe_available = true; }, (x) => { x.supplementary_quiz[0].correct_option_id = 'X'; }, (x) => { x.modules[0].lessons[0].reading = 'Dùng 12 g mỗi lần.'; }, (x) => { x.formula_catalog[1].editorial_note = 'sắc với ba bát nước'; }, (x) => { x.modules[1].lessons[0].id = x.modules[0].lessons[0].id; }, (x) => { x.image_index[0].count = 9; }, (x) => { x.proposed_curriculum.hours = 50; }, (x) => { delete x.counts; }]) {
    const x = khoaGia(); pha(x); r = await qt('nhap', { tep: x }); assert.equal(r.s, 422, pha.toString()); assert.ok(r.d.sai.length); }
  assert.equal(await dem(), 16);
});

test('chặn liều lượng, cách dùng nhưng không chặn nhầm lời thường', () => {
  for (const x of ['lấy 12g', 'mỗi vị 9 gam', '3 thìa', 'ngày uống hai lần', 'chia 3 lần', 'sắc với nước', 'sắc còn một bát', 'uống 2 lần', '200 ml', '2 chỉ']) assert.ok(coLieu(x), x);
  for (const x of ['3 giờ lý thuyết', 'không đưa liều, cách sắc, chế biến', 'tối đa 2 điểm', 'mục 30 của ảnh 8', '2 bài tập', '5 người', 'không chép cách sắc với rượu', 'tình huống 30%']) assert.ok(!coLieu(x), x);
});

test('học viên: khóa đóng hoặc bài chưa duyệt thì không lộ gì; danh mục nội bộ chỉ giảng viên', async () => {
  const t = await dung(), { a, gv, ytl, ngoai, h, qt, d, tep } = t;
  assert.equal((await goi(t.kho)('khoa-hoc/mo', { khoa: KHOA })).s, 401); assert.equal((await h(ytl, 'mo')).s, 403); assert.equal((await h(ngoai, 'mo')).s, 403);
  assert.deepEqual((await h(a, 'mo')).d, { cho: true, gv: false }); assert.equal((await qt('mo', { mo: 1 })).s, 409, 'chưa duyệt bài nào thì không mở được');
  await d('bai', B(tep, 0)); assert.equal((await h(a, 'bai', { ma: B(tep, 0) })).s, 404, 'khóa chưa mở'); assert.equal((await qt('mo', { mo: 1 })).s, 200);
  const m = (await h(a, 'mo')).d, s = JSON.stringify(m); assert.equal(m.phan.length, 1); assert.equal(m.phan[0].bai.length, 1); assert.ok(!s.includes('Bài thử 1.2') && !/KIN/.test(s)); assert.ok(!m.gio, 'số giờ chưa duyệt thì không hiện'); assert.equal(m.kiem, null); assert.deepEqual(m.de, []);
  assert.equal((await h(a, 'bai', { ma: B(tep, 1) })).s, 404); assert.equal((await h(a, 'xong', { ma: B(tep, 1), pb: 1 })).s, 404);
  assert.equal((await h(a, 'danh-muc')).s, 403); const g = await h(gv, 'danh-muc'); assert.equal(g.d.ds.length, 4); assert.ok(g.d.ds.some((x) => x.ma === 'PD-030A') && g.d.ds.some((x) => x.ma === 'PD-030B'));
  for (const x of tep.formula_catalog) { await d('dm', x.id); assert.equal((await h(a, 'bai', { ma: x.id })).s, 404); } assert.ok(!/KIN/.test(JSON.stringify((await h(a, 'mo')).d)), 'duyệt danh mục cũng không đưa tới học viên');
  const app = (await a('app/hoc')).d.nhom.find((n) => n.n === 'yhct'); assert.match(app.khoa[0].duong, /^\/hoc-vien\/khoa-hoc\//); assert.ok(!(await ytl('app/hoc')).d.nhom.some((n) => n.khoa));
  // hết hạn quyền thì khóa ngay
  await t.kho.run('UPDATE app_cap_quyen SET han=? WHERE user_id=?', Date.now() - 1000, a.uid); assert.equal((await h(a, 'bai', { ma: B(tep, 0) })).s, 403);
});

test('phiên bản: sửa thì chờ duyệt, học viên vẫn đọc bản duyệt trước; rút duyệt thì ẩn hẳn; tiến độ giữ nguyên', async () => {
  const { a, b, h, qt, d, tep, muc } = await dung(), ma = B(tep, 0); await d('bai', ma); await qt('mo', { mo: 1 });
  assert.equal((await h(a, 'xong', { ma, pb: 1, xong: true })).s, 200);
  let r = await qt('sua', { loai: 'bai', ma, pb: 1, d: { noi_dung: 'Nội dung MỚI' } }); assert.equal(r.d.pb, 2); assert.equal((await qt('sua', { loai: 'bai', ma, pb: 1, d: { noi_dung: 'x' } })).s, 409);
  assert.equal((await qt('sua', { loai: 'bai', ma, pb: 2, d: { noi_dung: 'uống 2 lần' } })).s, 400);
  assert.ok(!(await h(a, 'bai', { ma })).d.noi_dung.includes('MỚI')); assert.equal((await muc())[0].ban_truoc, 1);
  await d('bai', ma, 'duyet', 2); assert.ok((await h(a, 'bai', { ma })).d.noi_dung.includes('MỚI')); let x = (await h(a, 'mo')).d.phan[0].bai[0]; assert.deepEqual([x.xong, x.moi], [1, 1]);
  assert.equal((await h(a, 'xong', { ma, pb: 1, xong: true })).s, 409); assert.equal((await h(b, 'mo')).d.phan[0].bai[0].xong, 0, 'tiến độ riêng từng người');
  await d('bai', ma, 'sua', 2); assert.equal((await h(a, 'bai', { ma })).s, 404, 'bản cũ không được trồi lên lại');
  r = await qt('nhap', { tep }); assert.deepEqual(r.d.ban_cu, [ma]); assert.equal((await muc())[0].pb, 2); assert.ok((await qt('nhat-ky')).d.ds.some((l) => l.viec === 'Ghi cần sửa' && l.boi === 'Thầy Nhơn'));
});

test('danh mục: mức nguy cơ không sửa được, nguồn tách khỏi duyệt', async () => {
  const { qt, muc } = await dung(), m = async () => (await muc()).find((x) => x.d.ma === 'PD-031');
  await qt('sua', { loai: 'dm', ma: 'PD-031', pb: 1, d: { ghi_chu: 'rõ hơn', muc: 'review', so_goc: '99' } }); let x = await m(); assert.deepEqual([x.pb, x.d.muc, x.d.so_goc, x.d.ghi_chu], [2, 'exclude', '31', 'rõ hơn']);
  assert.equal((await qt('nguon', { loai: 'dm', ma: 'PD-031', pb: 2, nguon: 'roi', nguon_ghi: '' })).s, 400); assert.equal((await qt('nguon', { loai: 'dm', ma: 'PD-031', pb: 2, nguon: 'roi', nguon_ghi: 'Sách thử, quyển 1, trang 20' })).s, 200);
  x = await m(); assert.deepEqual([x.nguon, x.tt], ['roi', 'cho']);
});

test('câu hỏi của khóa: dùng chung ngân hàng đề, không lộ tên tác giả chưa xác minh', async () => {
  const { a, h, qt, q0, d, tep } = await dung(), nh = (v, t) => q0('qt/ngan-hang/' + v, { bo: DE, ...t }, { q: '*' }); await d('bai', B(tep, 0)); await qt('mo', { mo: 1 });
  for (const c of tep.supplementary_quiz) assert.equal((await nh('duyet', { ma: c.id, pb: 1, kq: 'duyet' })).s, 200); await nh('mo', { mo: 1 });
  assert.deepEqual((await h(a, 'mo')).d.de.map((x) => [x.ma, x.so]), [[DE, 3]]);
  const l = (await a('on-tap/tao', { bo: DE, id: crypto.randomUUID(), che_do: 'on', so: 3 })).d; assert.ok(!/GIAI-THICH-KIN|correct/.test(JSON.stringify(l)));
  const r = await a('on-tap/tra-loi', { id: l.id, ma: l.cau[0].ma, chon: l.cau[0].ma + '-B' }); assert.ok(r.d.tl.dung); assert.ok(!JSON.stringify(r.d).includes('TAC-GIA-KIN')); await a('on-tap/xong', { id: l.id }); assert.equal((await h(a, 'mo')).d.luot.length, 1);
});

test('thực hành: cần duyệt đủ bảng kiểm, mục trọng yếu phải 2 điểm, ký rồi không đổi, người khác không thấy', async () => {
  const { a, b, ytl, h, qt, d, tep, kho } = await dung(), id = crypto.randomUUID(), C = (x, them) => qt('cham', { id, uid: a.uid, ngay: '2027-01-20', ky: true, diem: { 'TC-01': 2, 'TC-02': 2, 'TC-03': 1, 'TC-04': 1, ...x }, ...them });
  await d('bai', B(tep, 0)); await qt('mo', { mo: 1 }); assert.equal((await C()).s, 409); for (const x of tep.practical_assessment.items) await d('tc', x.id); assert.equal((await C()).s, 409, 'mức đạt chưa duyệt'); await d('kg', 'MUC-DAT');
  assert.equal((await qt('hen', { id, uid: a.uid, ngay: '2027-01-20' })).s, 200); assert.equal((await C({ 'TC-03': 3 })).s, 400); assert.equal((await C({}, { ky: false })).s, 400); assert.equal((await C({}, { uid: ytl.uid })).s, 404);
  assert.deepEqual((await C()).d, { ok: true, tong: 6, dat: 1 }); assert.equal((await C({ 'TC-01': 0 })).d.da_ky, true); assert.equal((await qt('hen', { id, uid: a.uid, ngay: '2027-02-01' })).s, 409);
  const C2 = (x) => qt('cham', { id: crypto.randomUUID(), uid: a.uid, ngay: '2027-01-21', ky: true, diem: x }); assert.equal((await C2({ 'TC-01': 1, 'TC-02': 2, 'TC-03': 2, 'TC-04': 2 })).d.dat, 0, '7/8 điểm nhưng mục trọng yếu chưa đủ'); assert.equal((await C2({ 'TC-01': 0, 'TC-02': 0, 'TC-03': 0, 'TC-04': 0 })).d.tong, 0); assert.equal((await C2({ 'TC-01': 2, 'TC-02': 2, 'TC-03': 2, 'TC-04': 2 })).d.tong, 8);
  // đổi mức đạt về sau không đổi điểm đã ký
  await qt('sua', { loai: 'kg', ma: 'MUC-DAT', pb: 1, d: { dat: 8 } }); await d('kg', 'MUC-DAT', 'duyet', 2); const th = (await h(a, 'mo')).d.thuc_hanh; assert.equal(th.length, 4); assert.equal(th.find((x) => x.id === id).dat, 1); assert.equal((await h(b, 'mo')).d.thuc_hanh.length, 0);
  assert.equal((await qt('hoc-vien')).d.ds.length, 2); assert.equal((await a('xuat', {}, { get: true })).d.thuc_hanh_lop.length, 4);
  await a('xoa-du-lieu', { xac_nhan: 'XOA' }); assert.equal((await kho.all('SELECT * FROM kh_thuc_hanh')).length, 0);
});

test('ghi nhận phần duyệt từ bản xem thử: chỉ khi Admin đồng ý và nội dung khớp', async () => {
  const { kho } = await taoKho(), q = goi(kho), tep = khoaGia(), m = docKhoa(tep).muc.bai; tep.quyet_dinh = { ds: [{ loai: 'bai', ma: m[0].ma, kq: 'duyet', dau: await dauMuc('bai', m[0]) }, { loai: 'bai', ma: m[1].ma, kq: 'duyet', dau: 'sai' }] };
  const N = (x) => q('qt/khoa-hoc/nhap', { tep, ...x }, { q: '*' }); await N(); assert.equal((await kho.all("SELECT * FROM kh_muc WHERE tt='duyet'")).length, 0);
  const r = await N({ nhan_duyet: true }); assert.equal(r.d.da_ghi_nhan, 1); assert.deepEqual(r.d.khong_khop, [m[1].ma]);
});

if (process.env.KHOA_HOC) test('tệp thật: đủ số lượng, nhập được, không mục nào tự duyệt', async () => {
  const { kho } = await taoKho(), r = await goi(kho)('qt/khoa-hoc/nhap', { tep: JSON.parse(fs.readFileSync(process.env.KHOA_HOC, 'utf8')) }, { q: '*' });
  assert.equal(r.s, 200, JSON.stringify(r.d)); assert.deepEqual(r.d.so, { phan: 8, bai: 24, tc: 10, dm: 67, cau: 12 }); assert.equal((await kho.all("SELECT * FROM kh_muc WHERE tt<>'cho'")).length, 0); assert.equal((await kho.all("SELECT ma FROM kh_muc WHERE ma LIKE 'PD-030%'")).length, 2);
});

test('khóa có phần thêm: nhóm riêng, bảng cặp, nhật ký, tình huống, thang điểm hệ số; không đụng khóa khác', async () => {
  const { kho } = await taoKho(), K = 'SKTT-NLHH-01', q = goi(kho), tep = khoaLinhSoGia(), A = { q: '*' }, qt = (v, t) => q('qt/khoa-hoc/' + v, { khoa: K, ...t }, A), ng = {};
  await q('qt/khoa-hoc/nhap', { tep: khoaGia() }, A); let r = await qt('nhap', { tep }); assert.equal(r.s, 200, JSON.stringify(r.d)); assert.equal(r.d.so.pt, 5); assert.equal((await qt('nhap', { tep })).d.moi, 0);
  const nhom = async () => (await kho.all("SELECT nhan FROM app_nhom WHERE ma='nlhh'"))[0].nhan; assert.equal(await nhom(), 0, 'chưa mở khóa thì chưa nhận đăng ký'); assert.ok((await kho.all('SELECT * FROM app_nhom')).length >= 5, 'nhóm gốc vẫn còn');
  for (const [n, s, vai] of [['a', '0912000001', 'nlhh'], ['y', '0912000002', 'yhct'], ['gv', '0912000003', 'gv']]) { const g = goi(kho); await g('dang-ky', { ten_dang_nhap: s, mat_khau: '12345678', dong_y: true }); g.uid = (await kho.all('SELECT id FROM users WHERE ten_dang_nhap=?', s))[0].id; assert.equal((await q('qt/app/vai-tro', { uid: g.uid, vai, tt: 'duyet', han: 'mai' }, A)).s, 200); ng[n] = g; }
  const h = (g, v, t) => g('khoa-hoc/' + v, { khoa: K, ...t }), D = (loai, ma, pb = 1) => qt('duyet', { loai, ma, pb, kq: 'duyet' });
  await D('bai', B(tep, 0)); await qt('mo', { mo: 1 }); assert.equal(await nhom(), 1);
  let m = (await h(ng.a, 'mo')).d; assert.deepEqual(m.pt, {}, 'phần thêm chưa duyệt thì không gửi'); assert.equal(m.phan[0].bai[0].phut, 80); assert.equal((await h(ng.a, 'xong', { ma: 'NK-01' })).s, 404); assert.equal((await h(ng.y, 'mo')).s, 403); assert.equal((await ng.a('khoa-hoc/mo', { khoa: KHOA })).s, 403);
  for (const x of ['GT', 'BC', 'NK', 'TH', 'DA']) assert.equal((await D('pt', x)).s, 200);
  m = (await h(ng.a, 'mo')).d; assert.equal(m.pt['bang-cap'].ds.flatMap((x) => x.cap).length, 64); assert.ok(!JSON.stringify(m).includes('TIEU-CHI-KIN')); assert.ok(JSON.stringify((await h(ng.gv, 'mo')).d).includes('TIEU-CHI-KIN')); assert.ok(m.nhan && m.luu_y);
  assert.match((await ng.a('app/hoc')).d.nhom.find((n) => n.n === 'nlhh').khoa[0].duong, /nang-luong/);
  for (const ma of ['NK-01', 'NK-01', 'NK-21']) assert.equal((await h(ng.a, 'xong', { ma })).s, 200); for (const ma of ['NK-00', 'NK-22', 'NK-1']) assert.equal((await h(ng.a, 'xong', { ma })).s, 404);
  await h(ng.a, 'xong', { ma: 'NK-21', xong: false }); assert.deepEqual((await h(ng.a, 'mo')).d.nk, [1]); assert.equal((await qt('hoc-vien')).d.ds[0].xong, 0, 'nhật ký không hiện ở quản trị');
  // sửa chữ của bảng: cặp số và mã giữ nguyên
  r = await qt('sua', { loai: 'pt', ma: 'BC', pb: 1, d: { chu: { 'ds.0.goi_y': 'Gợi ý mới', 'ds.0.cap': 'x', 'ds.0.ma': 'x', 'ds.99.ten': 'x', __proto__: 'x' } } }); assert.equal(r.d.pb, 2); const bc = (await qt('muc')).d.muc.find((x) => x.d.ma === 'BC').d; assert.equal(bc.ds[0].goi_y, 'Gợi ý mới'); assert.equal(bc.ds[0].ma, 'N1'); assert.equal(bc.ds[0].cap.length, 8);
  for (const x of tep.practical_assessment.items) await D('tc', x.id); await D('kg', 'MUC-DAT'); const C = (diem) => qt('cham', { id: crypto.randomUUID(), uid: ng.a.uid, ngay: '2027-01-20', ky: true, diem });
  assert.deepEqual((await C({ TN: 20, TH: 20, DA: 75, AT: 1 })).d, { ok: true, tong: 75, dat: 1 }); assert.equal((await C({ TN: 24, TH: 30, DA: 100, AT: 0 })).d.dat, 0, '100 điểm nhưng không giữ giới hạn an toàn'); assert.equal((await C({ TN: 25, TH: 20, DA: 75, AT: 1 })).s, 400); assert.equal((await C({ TN: 20, TH: 2.5, DA: 75, AT: 1 })).s, 400);
  assert.equal((await kho.all("SELECT nhom FROM nh_bo WHERE ma='SKTT-NLHH-01-OT'"))[0].nhom, 'nlhh'); assert.equal((await kho.all("SELECT nhom FROM kh_khoa WHERE ma=?", KHOA))[0].nhom, 'yhct');
  for (const pha of [(x) => { x.extra_sections[1].items[0].cap[0] = '12'; }, (x) => { x.extra_sections[1].items[0].cap[0] = 'ab'; }, (x) => { x.extra_sections[3].items[0].module = 'LA'; }, (x) => { x.extra_sections[2].items[0].loi = 'uống 2 lần'; }, (x) => { x.learner_group.id = 'chung'; }, (x) => { x.practical_assessment.items[0].weight = 9999; }]) { const x = khoaLinhSoGia(); pha(x); assert.equal((await qt('nhap', { tep: x })).s, 422, pha.toString()); }
});
