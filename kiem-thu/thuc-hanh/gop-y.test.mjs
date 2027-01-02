// Kiểm thử góp ý và đánh giá app (worker/gop-y.js). Chạy: node --test kiem-thu/thuc-hanh/gop-y.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';

function may(kho, dau = {}) {
  let ck = '', n = 0;
  return async (duong, than) => {
    const r = await xuLy(new Request('https://thu.local/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', headers: { 'x-pe': '1', cookie: ck, ...dau }, body: than ? JSON.stringify(than) : undefined }), kho, { ip: `8.8.8.${n++}` });
    const sc = r.headers.get('set-cookie'); if (sc) ck = sc.split(';')[0];
    return { s: r.status, j: await r.json() };
  };
}

test('góp ý: nhận 1 đến 5 sao, chỉ Admin đọc, chặn gửi dồn', async () => {
  const { kho } = await taoKho(), a = may(kho), ql = may(kho, { 'x-quyen': '*' }), tl = may(kho, { 'x-quyen': 'bai' });
  for (const sao of [0, 6, 2.5, '5', null]) assert.equal((await a('gop-y', { sao })).s, 400);
  assert.equal((await a('gop-y', { sao: 4, y: 'Chữ nhỏ hơn\nvà thoáng hơn', ten: 'Hoa', lien_he: { x: 1 } })).s, 200);
  assert.equal((await a('qt/gop-y')).s, 403); assert.equal((await tl('qt/gop-y')).s, 403);
  const d = (await ql('qt/gop-y')).j; assert.equal(d.ds.length, 1); assert.equal(d.ds[0].noi_dung, 'Chữ nhỏ hơn\nvà thoáng hơn'); assert.equal(d.ds[0].lien_he, ''); assert.deepEqual(d.dem.map((x) => [x.sao, x.so]), [[4, 1]]);
  await ql('qt/gop-y', { id: d.ds[0].id, viec: 'doc', doc: true }); assert.equal((await ql('qt/gop-y')).j.ds[0].doc, 1);
  await ql('qt/gop-y', { id: d.ds[0].id, viec: 'xoa' }); assert.equal((await ql('qt/gop-y')).j.ds.length, 0);
  const gui = async () => (await xuLy(new Request('https://x.vn/api/thuc-hanh/gop-y', { method: 'POST', headers: { 'x-pe': '1' }, body: '{"sao":5}' }), kho, { ip: '1.2.3.4' })).status;
  const kq = []; for (let i = 0; i < 12; i++) kq.push(await gui()); assert.equal(kq[0], 200); assert.equal(kq.at(-1), 429);
  assert.deepEqual(Object.keys((await kho.all('SELECT * FROM app_gop_y'))[0]), ['id', 'sao', 'noi_dung', 'ten', 'lien_he', 'doc', 'luc', 'cho_hien', 'hien']);
});

test('cảm nhận trong app: phải có đồng ý của người viết và Admin cho hiện, không lộ liên hệ', async () => {
  const { kho } = await taoKho(), a = may(kho), ql = may(kho, { 'x-quyen': '*' });
  await a('gop-y', { sao: 2, y: 'Chữ còn rối', ten: 'Lan', lien_he: '0900000000', cho_hien: true });
  await a('gop-y', { sao: 5, y: 'Chỉ gửi riêng' }); await a('gop-y', { sao: 5, y: 'Giả dạng', cho_hien: 'true' });
  assert.deepEqual((await a('gop-y')).j.ds, []);
  const ds = (await ql('qt/gop-y')).j.ds; for (const x of ds) await ql('qt/gop-y', { id: x.id, viec: 'hien', hien: true });
  const c = (await a('gop-y')).j.ds; assert.equal(c.length, 1); assert.deepEqual(Object.keys(c[0]), ['sao', 'y', 'ten', 'ngay']); assert.equal(c[0].sao, 2);
  await ql('qt/gop-y', { id: ds.find((x) => x.sao === 2).id, viec: 'hien', hien: false }); assert.equal((await a('gop-y')).j.ds.length, 0);
});
