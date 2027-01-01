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
