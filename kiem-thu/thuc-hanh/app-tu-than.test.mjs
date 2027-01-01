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
