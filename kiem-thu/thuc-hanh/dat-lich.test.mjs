// Kiểm thử Đặt lịch (worker/dat-lich.js). Chạy: node --test kiem-thu/thuc-hanh/dat-lich.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';
import { ngayVN } from '../../worker/dat-lich.js';

function may(kho, dau = {}) {
  let ck = '', n = 0;
  return async (duong, than, ip = `9.9.${Math.random()}.${n++}`) => {
    const r = await xuLy(new Request('https://thu.local/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', headers: { 'x-pe': '1', cookie: ck, ...dau }, body: than ? JSON.stringify(than) : undefined }), kho, { ip });
    const sc = r.headers.get('set-cookie'); if (sc) ck = sc.split(';')[0];
    return { s: r.status, j: await r.json(), sc };
  };
}
const don = (o = {}, hs = {}) => ({ id: crypto.randomUUID(), dong_y: true, ngay: ngayVN(2), khung_gio: 'Sáng', ho_so: { ho_ten: 'An', dien_thoai: '+84 912 345 678', mo_ta: 'mỏi vai', nhu_cau: ['Đau cổ vai gáy'], la: 'x', ...hs }, ...o });

test('khách đặt lịch, tối đa 3 khách mỗi ngày, gửi lại không trùng', async () => {
  const { kho } = await taoKho(), a = may(kho), d = don();
  assert.equal((await a('dat-lich/gui', d)).s, 201);
  assert.equal((await a('dat-lich/gui', d)).s, 200);
  assert.equal((await kho.all('SELECT * FROM bookings')).length, 1);
  assert.equal((await kho.all('SELECT dien_thoai FROM bookings'))[0].dien_thoai, '0912345678');
  assert.equal((await a('dat-lich/gui', don())).s, 201); assert.equal((await a('dat-lich/gui', don())).s, 201);
  const h = await a('dat-lich/gui', don()); assert.equal(h.s, 409); assert.equal(h.j.het_cho, true);
  assert.deepEqual((await a('dat-lich/cho')).j.da_dat, { [ngayVN(2)]: 3 });
  assert.equal((await a('dat-lich/gui', don({ ngay: ngayVN(-1) }))).s, 400);
  assert.equal((await a('dat-lich/gui', don({ ngay: '2027-02-31' }))).s, 400);
  assert.equal((await a('dat-lich/gui', don({ dong_y: false }))).s, 400);
  assert.equal((await a('dat-lich/gui', don({}, { dien_thoai: '123' }))).s, 400);
  assert.equal((await a('dat-lich/gui', don({ ngay: '' }))).s, 201);
});

test('đăng nhập một lần thì nhớ hồ sơ; người khác không đọc, không hủy được', async () => {
  const { kho } = await taoKho(), a = may(kho), b = may(kho);
  await a('dang-ky', { ten_dang_nhap: '0912345678', mat_khau: 'matkhau-1', dong_y: true });
  await b('dang-ky', { ten_dang_nhap: '0912345679', mat_khau: 'matkhau-1', dong_y: true });
  const k = await a('dat-lich/gui', don()); assert.equal(k.j.da_nho, false);
  assert.equal((await a('dat-lich/ho-so')).j.ho_so, null, 'không chọn nhớ thì không lưu hồ sơ');
  await a('dat-lich/gui', don({ nho: true }));
  const h = await a('dat-lich/ho-so');
  assert.equal(h.j.ho_so.mo_ta, 'mỏi vai'); assert.equal(h.j.ho_so.la, undefined); assert.equal(h.j.don.length, 2); assert.match(h.sc, /Max-Age=5184000/);
  assert.equal((await a('dat-lich/ho-so')).j.dang_nhap, true, 'gia hạn xong vẫn đăng nhập');
  assert.equal((await b('dat-lich/ho-so')).j.ho_so, null);
  assert.equal((await b('dat-lich/huy', { id: k.j.don.id })).s, 404);
  assert.equal((await a('dat-lich/huy', { id: k.j.don.id })).s, 200);
  assert.deepEqual((await a('dat-lich/cho')).j.da_dat, { [ngayVN(2)]: 1 });
  assert.equal((await a('xuat')).j.ho_so_dat_lich.ho_ten, 'An');
  assert.equal((await a('xoa-tai-khoan', { xac_nhan: 'XOA' })).s, 200);
  assert.equal((await kho.all('SELECT * FROM health_profiles')).length, 0);
  const con = await kho.all('SELECT * FROM bookings'); assert.equal(con.length, 1); assert.equal(con[0].data, '{}'); assert.equal(con[0].user_id, null);
});

test('quản trị: chỉ Admin; xác nhận, giữ chỗ, xóa', async () => {
  const { kho } = await taoKho(), k = may(kho), ql = may(kho, { 'x-quyen': '*' }), tl = may(kho, { 'x-quyen': 'cong_dong,pl_soan' });
  const d = (await k('dat-lich/gui', don({ ngay: '' }))).j.don;
  assert.equal((await k('qt/dat-lich')).s, 403); assert.equal((await tl('qt/dat-lich')).s, 403); assert.equal((await tl('qt/dat-lich/xoa', { id: d.id })).s, 403);
  assert.equal((await ql('qt/dat-lich')).j.ds[0].data.mo_ta, 'mỏi vai');
  assert.equal((await ql('qt/dat-lich/sua', { id: d.id, trang_thai: 'xac_nhan' })).s, 400);
  assert.equal((await ql('qt/dat-lich/sua', { id: d.id, trang_thai: 'xac_nhan', ngay: ngayVN(1) })).s, 200);
  assert.equal((await ql('qt/dat-lich/giu-cho', { ngay: ngayVN(3), so_cho: 3 })).s, 201);
  assert.equal((await k('dat-lich/gui', don({ ngay: ngayVN(3) }))).s, 409);
  assert.equal((await ql('qt/dat-lich/xoa', { id: d.id })).s, 200);
});

test('chặn gửi hàng loạt từ một IP', async () => {
  const { kho } = await taoKho(), a = may(kho); let s = 0;
  for (let i = 0; i < 8; i++) s = (await a('dat-lich/gui', don({ ngay: ngayVN(5 + i) }), '7.7.7.7')).s;
  assert.equal(s, 429);
});
