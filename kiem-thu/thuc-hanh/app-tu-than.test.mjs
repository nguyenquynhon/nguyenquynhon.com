// App Sức khỏe tự thân: đồng bộ hồ sơ và nhật ký giữa hai máy, tách riêng từng người, xuất và xóa
import test from 'node:test';
import assert from 'node:assert/strict';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';

const may = (kho) => {
  let ck = '';
  return async (duong, than = {}) => {
    const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/' + duong, { method: 'POST', body: JSON.stringify(than), headers: { 'content-type': 'application/json', 'x-pe': '1', origin: 'https://t.vn', cookie: ck, 'cf-connecting-ip': '1.1.1.1' } }), kho, { ip: '1.1.1.1' });
    const c = r.headers.get('set-cookie'); if (c) ck = c.split(';')[0];
    return { s: r.status, d: await r.json() };
  };
};
const N = '2027-01-07', lan = (i, b = 'hoi-tho') => ({ i, b, g: '6:30' });
test('app/dong-bo: hai máy một tài khoản, bỏ tích, hồ sơ, người khác không thấy, xuất, xóa', async () => {
  const { kho } = await taoKho(), m1 = may(kho), m2 = may(kho), x = may(kho);
  assert.equal((await m1('app/dong-bo', {})).s, 401, 'chưa đăng nhập thì không vào được');
  const dk = await m1('dang-ky', { ten_dang_nhap: '0912345678', mat_khau: '12345678', dong_y: true, ten_hien_thi: 'An' }); assert.ok(dk.s < 300, JSON.stringify(dk.d));
  await m2('dang-nhap', { ten_dang_nhap: '0912345678', mat_khau: '12345678' });
  await x('dang-ky', { ten_dang_nhap: '0912345679', mat_khau: '12345678', dong_y: true });
  let r = await m1('app/dong-bo', { moc: 0, ngay: { [N]: { s: 10, lam: [lan('a')], ghi: 'Sáng thở', la: 'bỏ' }, 'sai-ngay': { s: 1 } }, ho_so: { s: 10, ten: 'Trần Minh An', sinh: '1972-09-05' } });
  assert.equal(r.s, 200); assert.deepEqual(Object.keys(r.d.ngay), [N]); assert.equal(r.d.ngay[N].la, undefined);
  r = await m2('app/dong-bo', { moc: 0, ngay: { [N]: { s: 20, lam: [lan('b', 'an-uong')] } } });
  assert.deepEqual(r.d.ngay[N].lam.map((y) => y.i).sort(), ['a', 'b'], 'gộp hai máy'); assert.equal(r.d.ho_so.ten, 'Trần Minh An');
  r = await m2('app/dong-bo', { moc: r.d.moc, ngay: { [N]: { s: 30, lam: [lan('b', 'an-uong')], bo: ['a'], ghi: 'Sửa' } } });
  r = await m1('app/dong-bo', { moc: 0 });
  assert.deepEqual(r.d.ngay[N].lam.map((y) => y.i), ['b'], 'bỏ tích ở máy này thì máy kia cũng bỏ'); assert.equal(r.d.ngay[N].ghi, 'Sửa');
  r = await x('app/dong-bo', { moc: 0 }); assert.deepEqual(r.d.ngay, {}); assert.equal(r.d.ho_so, null);
  assert.equal((await m1('app/xoa', {})).s, 400); assert.equal((await m1('app/xoa', { xac_nhan: 'XOA' })).s, 200);
  assert.deepEqual((await m2('app/dong-bo', { moc: 0 })).d.ngay, {});
  await m1('app/dong-bo', { ngay: { [N]: { s: 40, lam: [lan('c')] } } });
  assert.equal((await m1('xoa-tai-khoan', { xac_nhan: 'XOA' })).s, 200);
  assert.equal((await kho.all('SELECT * FROM app_ngay')).length, 0); assert.equal((await kho.all('SELECT * FROM app_ho_so')).length, 0);
});

test('app: hồ sơ đăng ký, lịch sử giải mã, buổi sáng; quản trị chỉ thấy tự đánh giá của người đã chia sẻ', async () => {
  const { kho } = await taoKho(), a = may(kho), b = may(kho), nay = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10);
  const qt = async (quyen, duong = '', than) => { const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/qt/app' + duong, { method: than ? 'POST' : 'GET', body: than && JSON.stringify(than), headers: { 'x-pe': '1', 'content-type': 'application/json', ...(quyen && { 'x-quyen': quyen }) } }), kho, { ip: '2.2.2.2' }); return { s: r.status, d: await r.json() }; };
  for (const [m, n] of [[a, '0912000001'], [b, '0912000002']]) await m('dang-ky', { ten_dang_nhap: n, mat_khau: '12345678', dong_y: true });
  const hs = { ten: 'Lê An', sdt: '0912000001', diaChi: '5 Lê Lợi, P. Cẩm Thành', tinh: 'Quảng Ngãi', sinh: '1970-02-03', dy: 1 };
  await a('app/dong-bo', { ho_so: { ...hs, s: 10, gm: [{ t: 5, l: 'dy', v: ['Mộc', 'lạ'], d: { 'Mộc': 99 } }] }, ngay: { [nay]: { s: 1, day: 'met', cho: ['vaigay', '<x>'], ghi: 'riêng tư' } } });
  await a('app/dong-bo', { ho_so: { s: 11, loi: 'Chậm thôi', gm: [{ t: 6, l: 'so', v: ['Kim'] }] } });  // máy khác, bản cũ: không gửi địa chỉ
  let r = (await a('app/dong-bo', { moc: 0 })).d;
  assert.equal(r.ho_so.diaChi, hs.diaChi); assert.equal(r.ho_so.dy, 1); assert.deepEqual(r.ho_so.gm.map((x) => x.v), [['Mộc'], ['Kim']]); assert.equal(r.ho_so.gm[0].d['Mộc'], 8);
  assert.deepEqual(r.ngay[nay].cho, ['vaigay']); assert.equal(r.ngay[nay].day, 'met');
  assert.equal((await qt('')).s, 403); assert.equal((await qt('cong_dong')).s, 403);
  let d = (await qt('*')).d.ds; assert.equal(d.length, 1); assert.equal(d[0].diaChi, hs.diaChi); assert.equal(d[0].ngay, undefined); assert.equal(d[0].gm, undefined); assert.ok(!JSON.stringify(d).includes('riêng tư'));
  await a('app/dong-bo', { ho_so: { s: 12, dh: 1 } }); d = (await qt('*')).d.ds[0]; assert.equal(d.ngay[0].day, 'met'); assert.ok(!JSON.stringify(d).includes('riêng tư'), 'chữ viết tay cần đồng ý riêng');
  await a('app/dong-bo', { ho_so: { s: 13, dg: 1 } }); assert.equal((await qt('*')).d.ds[0].ngay[0].ghi, 'riêng tư');
  await a('app/dong-bo', { ho_so: { s: 14, dh: 0, dg: 0 } }); assert.equal((await qt('*')).d.ds[0].ngay, undefined, 'ngừng chia sẻ là thôi thấy');
  assert.equal((await a('app/hoi', { noi_dung: ' ' })).s, 400);
  for (let i = 0; i < 5; i++) assert.equal((await a('app/hoi', { chu_de: 'Giấc ngủ', noi_dung: 'Hỏi ' + i })).s, 200);
  assert.equal((await a('app/hoi', { noi_dung: 'nữa' })).s, 429);
  d = (await qt('*')).d.ds[0]; assert.equal(d.hoi.length, 5); await qt('*', '/hoi-xong', { id: d.hoi[0].id, xong: true }); assert.equal((await qt('*')).d.ds[0].hoi.filter((q) => q.xong).length, 1);
  assert.equal((await qt('', '/hoi-xong', { id: d.hoi[1].id, xong: true })).s, 403);
  await a('app/xoa', { xac_nhan: 'XOA' }); assert.deepEqual((await a('app/dong-bo', { moc: 0 })).d.ho_so.gm, []);
  await a('xoa-tai-khoan', { xac_nhan: 'XOA' }); assert.equal((await kho.all('SELECT * FROM app_hoi')).length, 0); assert.equal((await qt('*')).d.ds.length, 0);
});

test('app: vai trò chuyên môn chờ duyệt, mỗi nhóm chỉ mở bài của mình, thu quyền là khóa ngay', async () => {
  const { kho } = await taoKho(), m = { cd: may(kho), y: may(kho), k: may(kho), gv: may(kho) };
  const qt = async (duong, than, quyen = '*') => { const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/qt/app' + duong, { method: than ? 'POST' : 'GET', body: than && JSON.stringify(than), headers: { 'x-pe': '1', 'content-type': 'application/json', 'x-quyen': quyen } }), kho, { ip: '2.2.2.2' }); return { s: r.status, d: await r.json() }; };
  let i = 0; for (const [k, v] of [['cd', 'cong-dong'], ['y', 'ytl'], ['k', 'yhct'], ['gv', 'gv']]) { await m[k]('dang-ky', { ten_dang_nhap: '091300000' + i++, mat_khau: '12345678', dong_y: true }); await m[k]('app/dong-bo', { ho_so: { ten: k, s: 1 }, vai_tro: { vai: v, hoc: 'K01', tt: 'duyet' } }); }
  const vai = async (k) => (await m[k]('app/dong-bo', {})).d.vai;
  assert.deepEqual(await vai('cd'), [{ v: 'cong-dong', tt: 'duyet' }]); assert.deepEqual(await vai('y'), [{ v: 'ytl', tt: 'cho' }], 'không tự duyệt được'); assert.deepEqual(await vai('gv'), [], 'không tự xin quyền giảng viên được');
  const tao = async (nhom, loai, noi_dung, mo = 1) => (await qt('/tai-lieu', { nhom, phan: 0, loai, ten: nhom + loai, noi_dung, mo })).d.id;
  const TN = 'Một cộng một?\n- Ba\n* Hai\n> Đếm ngón tay.\n\nTrời màu gì?\n* Xanh\n- Đỏ';
  const a = await tao('ytl', 'bai', 'Bài Yoga'), b = await tao('yhct', 'tn', TN), c = await tao('chung', 'bai', 'Nền chung'), n = await tao('ytl', 'bai', 'Nháp', 0);
  assert.equal((await qt('/tai-lieu', { nhom: 'ytl', phan: 0, loai: 'tn', ten: 'x', noi_dung: 'Hỏi?\n- a\n- b' })).s, 400); assert.equal((await qt('/tai-lieu', undefined, 'cong_dong')).s, 403);
  for (const k of ['cd', 'y', 'gv']) { assert.equal((await m[k]('app/hoc')).s, 403, k); assert.equal((await m[k]('app/hoc-bai', { id: a })).s, 403); }
  const uid = Object.fromEntries((await qt('')).d.ds.map((x) => [x.ten, x.uid]));
  const duyet = (k, v, tt = 'duyet') => qt('/vai-tro', { uid: uid[k], vai: v, tt }); await duyet('y', 'ytl'); await duyet('k', 'yhct'); await duyet('gv', 'gv');
  let r = (await m.y('app/hoc')).d; assert.deepEqual(r.nhom.map((x) => x.n), ['chung', 'ytl']); assert.ok(!JSON.stringify(r).includes(n), 'bài chưa mở thì không thấy');
  assert.equal((await m.y('app/hoc-bai', { id: a })).d.noi_dung, 'Bài Yoga'); assert.equal((await m.y('app/hoc-bai', { id: c })).s, 200);
  for (const v of ['hoc-bai', 'hoc-cham']) assert.equal((await m.y('app/' + v, { id: b, tl: [1, 0] })).s, 404, 'Yoga không mở được bài y học cổ truyền'); assert.equal((await m.y('app/hoc-bai', { id: n })).s, 404);
  r = (await m.k('app/hoc-bai', { id: b })).d; assert.equal(r.cau.length, 2); assert.ok(!JSON.stringify(r).includes('ngón tay') && r.cau[0].d === undefined, 'đáp án không lộ trước khi chấm');
  r = (await m.k('app/hoc-cham', { id: b, tl: [1, 1] })).d; assert.deepEqual([r.dung, r.tong, r.dat, r.cau[0].d], [1, 2, false, 1]); assert.equal((await m.k('app/hoc-cham', { id: b, tl: [1, 0] })).d.dat, true);
  await m.k('app/hoc-cham', { id: b, tl: [] }); assert.deepEqual((await m.k('app/hoc')).d.xong[b], [2, 2], 'giữ lần cao nhất');
  r = (await m.gv('app/hoc')).d; assert.equal(r.nhom.length, 4); assert.ok(JSON.stringify(r).includes(n)); assert.ok(r.gv);
  await m.y('app/hoc-xong', { id: a }); assert.equal((await m.y('app/hoc')).d.xong[a], 1);
  await duyet('y', 'ytl', 'ngung'); assert.equal((await m.y('app/hoc-bai', { id: a })).s, 403); await m.y('app/dong-bo', { vai_tro: { vai: 'ytl' } }); assert.equal((await vai('y'))[0].tt, 'cho');
  await m.k('xoa-tai-khoan', { xac_nhan: 'XOA' }); assert.equal((await kho.all('SELECT * FROM app_vai_tro WHERE user_id=?', uid.k)).length + (await kho.all('SELECT * FROM app_hoc WHERE user_id=?', uid.k)).length, 0);
});
