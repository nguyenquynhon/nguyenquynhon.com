// Thẻ do Học viện cấp: số thẻ, chữ ký, tốt nghiệp, thu hồi, riêng tư, phân quyền. Mọi tên, số ở đây là dữ liệu thử.
import test from 'node:test';
import assert from 'node:assert/strict';
import { createPublicKey } from 'node:crypto';
import { taoKho } from '../thuc-hanh/may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';
import { THE_MO, ngayVN, kiemThe, traThe, docKhoa } from '../../worker/the.js';
import { taoKhoa } from './tao-khoa.mjs';
import * as MAU from './card-security.mjs';

const K = taoKhoa('thu-1'), nay = ngayVN(), JPG = 'data:image/jpeg;base64,' + Buffer.from([0xff, 0xd8, 0xff, 0xe0, 1, 2, 3, 4, 5]).toString('base64');
let ipSo = 0;
async function dung(khoaThe = JSON.stringify(K)) {
  const { kho } = await taoKho(), moi = { khoaThe };
  const goi = async (duong, than, dau = {}, ip = '1.1.1.1') => { const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', body: than && JSON.stringify(than), headers: { 'content-type': 'application/json', 'x-pe': '1', ...dau } }), kho, { ip, khoaThe: moi.khoaThe }); return r; };
  const nguoi = async (sdt, ten) => { let ck = ''; const f = async (d, than) => { const r = await goi(d, than, { cookie: ck }), c = r.headers.get('set-cookie'); if (c) ck = c.split(';')[0]; return { s: r.status, d: await r.json() }; }; const r = await f('dang-ky', { ten_dang_nhap: sdt, mat_khau: '12345678', dong_y: true, ten_hien_thi: ten }); f.id = r.d.nguoi.id; return f; };
  const qt = async (viec, than, quyen = '*') => { const r = await goi('qt/the' + (viec ? '/' + viec : ''), than, { 'x-quyen': quyen, 'x-ten': 'Admin' }); return { s: r.status, d: await r.json() }; };
  const quet = async (url, ip = '9.9.9.' + (++ipSo % 250)) => { const r = await goi('the/xac-thuc/' + url.split('/').pop(), null, {}, ip); return { s: r.status, h: r.headers, t: await r.text() }; };
  const a = await nguoi('0900000001', 'Nguyễn Minh An'), b = await nguoi('0900000002', 'Lê Thử'), kh = (await qt('khoa', { ten: 'Yoga trị liệu 100H', mau: 'YOGA', bat_dau: '2026-07-01' })).d.ma;
  const cap = (u, them) => qt('cap', { uid: u.id, loai: 'HV', khoa: kh, ...them }), cua = async (u) => (await u('the/cua-toi')).d.the;
  return { kho, moi, goi, nguoi, qt, quet, a, b, kh, cap, cua };
}
const ban = async (kho, the) => { const r = (await kho.all('SELECT b.* FROM the_ban b JOIN the_the t ON t.card_id=b.card_id AND t.ban=b.ban WHERE b.card_id=?', the))[0]; return { c: JSON.parse(r.du_lieu), k: r.chu_ky }; };

test('cấp thẻ: số tăng dần không trùng dù cấp cùng lúc, mở lại không đổi số, không cấp hai thẻ một khóa', async () => {
  const m = await dung(), ds = [m.a, m.b]; for (let i = 3; i < 23; i++) ds.push(await m.nguoi('09000000' + String(i).padStart(2, '0'), 'Người thử ' + i));
  const r = await Promise.all(ds.map((u) => m.cap(u))); assert.ok(r.every((x) => x.s === 200), JSON.stringify(r.find((x) => x.s !== 200))); assert.equal(new Set(r.map((x) => x.d.the)).size, 22);
  assert.deepEqual(r.map((x) => x.d.the).sort()[0], 'SKTT-HV-000001');
  const hai = await Promise.all([m.qt('khoa', { ten: 'Khóa thử', mau: 'YOGA', bat_dau: '2026-09-01' })]), kq = await Promise.all([1, 2, 3].map(() => m.qt('cap', { uid: m.a.id, loai: 'HV', khoa: hai[0].d.ma })));
  assert.equal(kq.filter((x) => x.s === 200).length, 1, 'bấm ba lần cũng chỉ một thẻ'); assert.ok(kq.filter((x) => x.s !== 200).every((x) => x.s === 409));
  assert.equal((await m.cap(m.a)).s, 409); const t1 = (await m.cua(m.b))[0], t2 = (await m.cua(m.b))[0]; assert.equal(t1.cardId, t2.cardId); assert.equal(t1.url, t2.url); assert.equal(t1.revision, 1); assert.equal(t1.mau, true, 'khóa thử thì ghi MẪU');
});

test('chữ ký khớp tệp tham chiếu Thầy gửi; sửa bất cứ điều gì, sai khóa, khóa thu hồi đều bị từ chối', async () => {
  const m = await dung(), { the } = (await m.cap(m.a)).d; await m.qt('tot-nghiep', { the, ngay: '2026-12-26' });
  const { c, k } = await ban(m.kho, the), pem = createPublicKey({ key: { kty: 'OKP', crv: 'Ed25519', x: K.ds['thu-1'].x }, format: 'jwk' }).export({ type: 'spki', format: 'pem' });
  assert.equal(MAU.verifyRecord(c, k, pem), true); const url = (await m.cua(m.a))[0].url, ma = url.split('/').pop(); assert.deepEqual(MAU.checkLookup({ claims: c, signature: k, token: ma, trustedPublicPem: pem, today: nay }), { state: 'VALID', graduation: 'GRADUATED' });
  assert.deepEqual((await m.cua(m.a))[0].dau, MAU.visualMark(c));
  const ghi = (x, y = k) => m.kho.run('UPDATE the_ban SET du_lieu=?, chu_ky=? WHERE card_id=? AND ban=2', JSON.stringify(x), y, the), kh = docKhoa(JSON.stringify(K));
  assert.equal((await traThe(m.kho, kh, ma)).tt, 'VALID');
  for (const s of [{ name: 'Người Khác' }, { programName: 'Khóa khác' }, { completedOn: '2026-12-25' }, { theme: 'YHCT' }, { avatarDigest: 'a'.repeat(64) }, { revision: 3 }, { keyId: 'la' }, { tokenHash: 'b'.repeat(64) }, { state: 'REVOKED' }]) { await ghi({ ...c, ...s }); assert.equal((await traThe(m.kho, kh, ma)).tt, 'INVALID', JSON.stringify(s)); }
  await ghi(c, 'A'.repeat(86)); assert.equal((await traThe(m.kho, kh, ma)).tt, 'INVALID'); await ghi(c);
  assert.equal((await traThe(m.kho, docKhoa(taoKhoa('thu-1')), ma)).tt, 'INVALID', 'khóa khác cùng tên');
  const moi = taoKhoa('thu-2'), xoay = { ...K, hien: 'thu-2', ds: { ...K.ds, ...moi.ds } }; m.moi.khoaThe = JSON.stringify(xoay); assert.match((await m.quet(url)).t, /Thẻ mẫu/, 'đổi khóa thì thẻ cũ vẫn dùng được');
  m.moi.khoaThe = JSON.stringify({ ...xoay, ds: { ...xoay.ds, 'thu-1': { ...K.ds['thu-1'], thu_hoi: true } } }); assert.equal((await m.quet(url)).s, 404, 'khóa bị thu hồi'); assert.equal((await m.qt('ky-lai', { the, ly_do: 'Đổi khóa' })).s, 200); assert.equal((await m.quet(url)).s, 200);
});

test('tốt nghiệp: chỉ quản trị có quyền, chưa xác nhận thì không có ngày hoàn thành; bản cũ giữ nguyên', async () => {
  const m = await dung(), { the } = (await m.cap(m.a)).d; let t = (await m.cua(m.a))[0]; assert.equal(t.graduation, 'IN_PROGRESS'); assert.equal(t.completedOn, null);
  for (const d of ['the/tot-nghiep', 'the/sua', 'the/cap', 'qt/the/tot-nghiep']) assert.ok([403, 404].includes((await m.a(d, { the, ngay: nay, graduation: 'GRADUATED' })).s), d);
  await m.a('the/chia-se', { the, cong_khai: true, graduation: 'GRADUATED', state: 'ACTIVE' }); assert.equal((await m.cua(m.a))[0].graduation, 'IN_PROGRESS');
  for (const q of ['', 'cong_dong', 'the_xem,the_cap,the_ho_so,the_thu_hoi']) assert.equal((await m.qt('tot-nghiep', { the, ngay: nay }, q)).s, 403, q);
  assert.equal((await m.qt('sua', { the, ten: 'An Mới', graduation: 'GRADUATED', completedOn: nay, state: 'REVOKED', ly_do: 'thử' })).s, 200); t = (await m.cua(m.a))[0]; assert.equal(t.graduation, 'IN_PROGRESS'); assert.equal(t.name, 'An Mới'); assert.equal(t.tt, 'VALID');
  const mai = ngayVN(new Date(Date.now() + 864e5)); for (const n of [null, mai, '2026-06-30', '2026-02-31']) assert.equal((await m.qt('tot-nghiep', { the, ngay: n })).s, 400, String(n));
  assert.equal((await m.qt('tot-nghiep', { the, ngay: nay }, 'the_tot_nghiep')).s, 200); t = (await m.cua(m.a))[0]; assert.equal(t.cardId, the); assert.equal(t.revision, 3); assert.equal(t.completedOn, nay);
  assert.equal((await m.qt('bo-tot-nghiep', { the })).s, 400, 'phải có lý do'); assert.equal((await m.qt('bo-tot-nghiep', { the, ly_do: 'Nhầm người' })).s, 200); assert.equal((await m.cua(m.a))[0].completedOn, null);
  assert.equal((await m.kho.all('SELECT COUNT(*) AS n FROM the_ban WHERE card_id=?', the))[0].n, 4); const nk = (await m.qt('xem', { the })).d.nhat_ky; assert.deepEqual(nk.map((x) => x.viec), ['bo-tot-nghiep', 'tot-nghiep', 'sua', 'chia-se', 'cap']); assert.equal(nk[0].ly_do, 'Nhầm người');
});

test('thu hồi, hết hạn, đổi mã: mã QR cũ luôn cho thấy tình trạng mới nhất', async () => {
  const m = await dung(), { the } = (await m.cap(m.a)).d, url = (await m.cua(m.a))[0].url; assert.match((await m.quet(url)).t, /Thẻ mẫu/);
  await m.qt('sua', { the, han: nay, ly_do: 'thử hạn' }); assert.match((await m.quet(url)).t, /Thẻ mẫu/, 'hết ngày mới hết hạn');
  await m.qt('sua', { the, han: ngayVN(new Date(Date.now() - 864e5)), ly_do: 'thử hạn' }); assert.match((await m.quet(url)).t, /Thẻ đã hết hạn/);
  await m.qt('sua', { the, han: null, ly_do: 'bỏ hạn' }); await m.qt('doi-ma', { the, ly_do: 'Lộ hình thẻ' }); assert.equal((await m.quet(url)).s, 404, 'mã cũ hết dùng'); const moi = (await m.cua(m.a))[0].url; assert.notEqual(moi, url); assert.equal((await m.quet(moi)).s, 200);
  assert.equal((await m.qt('thu-hoi', { the, ly_do: 'Cấp nhầm' }, 'the_cap')).s, 403); assert.equal((await m.qt('thu-hoi', { the, ly_do: 'Cấp nhầm' })).s, 200); const r = await m.quet(moi); assert.match(r.t, /ngừng hiệu lực/); assert.ok(!r.t.includes('Cấp nhầm'));
  for (const v of ['sua', 'tot-nghiep', 'doi-ma', 'ky-lai']) assert.equal((await m.qt(v, { the, ten: 'X', ngay: nay, ly_do: 'x' })).s, 400, v); assert.equal((await m.cap(m.a)).d.the, 'SKTT-HV-000002', 'cấp lại thì số mới, không dùng lại số cũ');
});

test('riêng tư: mặc định không lộ tên; rút lại là hết ngay; không xem được thẻ người khác; không lưu mã gốc', async () => {
  const m = await dung(), { the } = (await m.cap(m.a)).d, url = (await m.cua(m.a))[0].url, lo = (t) => [/NGUYỄN MINH AN/i.test(t), /100H/.test(t), /data:image/.test(t)];
  await m.qt('anh', { the, anh: JPG, ly_do: 'thử' }); let r = await m.quet(url); assert.deepEqual(lo(r.t), [false, false, false]); assert.ok(r.t.includes(the)); assert.match(r.t, /MẪU – KHÔNG CÓ GIÁ TRỊ XÁC THỰC/);
  assert.match(r.h.get('cache-control'), /no-store/); assert.equal(r.h.get('referrer-policy'), 'no-referrer'); assert.match(r.h.get('x-robots-tag'), /noindex, nofollow/); assert.ok(!r.t.includes(url.split('/').pop()), 'trang không in lại mã'); assert.ok(!/<script/i.test(r.t));
  await m.a('the/chia-se', { the, cong_khai: true }); assert.deepEqual(lo((await m.quet(url)).t), [true, true, false]); await m.a('the/chia-se', { the, cong_khai: true, cong_anh: true }); assert.deepEqual(lo((await m.quet(url)).t), [true, true, true]);
  await m.a('the/chia-se', { the, cong_khai: false, cong_anh: true }); assert.deepEqual(lo((await m.quet(url)).t), [false, false, false]);
  for (const x of ['0900000001', m.a.id]) { await m.a('the/chia-se', { the, cong_khai: true }); assert.ok(!(await m.quet(url)).t.includes(x)); }
  assert.deepEqual(await m.cua(m.b), []); assert.equal((await m.b('the/chia-se', { the, cong_khai: false })).s, 404); assert.equal((await m.quet('x/' + the)).s, 404, 'không tra được bằng số thẻ');
  assert.ok(!JSON.stringify([await m.kho.all('SELECT * FROM the_the'), await m.kho.all('SELECT * FROM the_ban'), await m.kho.all('SELECT * FROM the_nhat_ky'), (await m.qt('')).d, (await m.a('xuat')).d]).includes(url.split('/').pop()));
  assert.equal((await m.goi('the/cua-toi')).status, 401); assert.equal((await m.qt('', null, 'cong_dong')).s, 403);
});

test('ảnh: quản trị đổi ảnh thì ký lại, giữ số thẻ và mã QR; ảnh giả bị từ chối; tên có mã độc không chạy được', async () => {
  const m = await dung(), { the } = (await m.cap(m.a, { ten: '<img src=x onerror=alert(1)>' })).d, u0 = (await m.cua(m.a))[0].url;
  const doi = (t, q) => m.qt('anh', { the, ly_do: 'thử', ...t }, q); assert.equal((await doi({ anh: JPG, ly_do: '' })).s, 400); assert.equal((await doi({ anh: JPG }, 'the_xem')).s, 403); assert.equal((await doi({ anh: JPG })).s, 200); let t = (await m.cua(m.a))[0]; assert.equal(t.anh, JPG); assert.equal(t.revision, 2); assert.equal(t.cardId, the); assert.equal(t.url, u0); await doi({ anh: JPG }); assert.equal((await m.cua(m.a))[0].revision, 2, 'ảnh y cũ thì không ra bản mới');
  for (const x of ['data:image/svg+xml;base64,PHN2Zz4=', 'data:image/jpeg;base64,PHN2Zz4=', 'https://x.vn/a.jpg', 5, 'data:image/jpeg;base64,/9j/' + 'A'.repeat(240000)]) assert.equal((await doi({ anh: x })).s, 400);
  await m.a('the/chia-se', { the, cong_khai: true, cong_anh: true }); const r = await m.quet(u0); assert.ok(!/<img src=x/i.test(r.t)); assert.match(r.h.get('content-security-policy'), /default-src 'none'/);
  await doi({ bo: true }); assert.equal((await m.cua(m.a))[0].anh, null);
});

test('xóa nhật ký thì thẻ còn; xóa tài khoản thì mất tên, ảnh, mã QR báo ngừng, số không cấp lại', async () => {
  const m = await dung(), { the } = (await m.cap(m.a)).d, url = (await m.cua(m.a))[0].url; await m.qt('anh', { the, anh: JPG, ly_do: 'thử' }); await m.a('the/chia-se', { the, cong_khai: true });
  await m.a('xoa-du-lieu', { xac_nhan: 'XOA' }); assert.equal((await m.cua(m.a)).length, 1); assert.equal((await m.a('xoa-tai-khoan', { xac_nhan: 'XOA' })).s, 200);
  const r = await m.quet(url); assert.match(r.t, /ngừng hiệu lực/); assert.ok(!/MINH AN/i.test(r.t)); const kho = JSON.stringify(await Promise.all(['the_the', 'the_ban', 'the_nhat_ky', 'the_anh'].map((b) => m.kho.all('SELECT * FROM ' + b)))); assert.ok(!kho.includes('Minh An')); assert.ok(!kho.includes(m.a.id)); assert.ok(kho.includes(the));
  assert.equal((await m.cap(m.b)).d.the, 'SKTT-HV-000002'); assert.equal((await m.qt('')).d.ds.length, 1);
});

test('màu chưa duyệt thì chưa cấp; thẻ thành viên không có tốt nghiệp; HLV phải được công nhận; chưa có khóa thì đóng; chống dò mã', async () => {
  const m = await dung(); assert.equal((await m.qt('cap', { uid: m.a.id, loai: 'DH' })).s, 400); assert.equal((await m.qt('khoa', { ten: 'x', mau: 'YHCT' })).s, 400);
  THE_MO.add('COACH'); try {
    const { the } = (await m.qt('cap', { uid: m.a.id, loai: 'CD' })).d; assert.equal(the, 'SKTT-CD-000001'); assert.equal((await m.qt('tot-nghiep', { the, ngay: nay })).s, 400); assert.equal((await m.cua(m.a))[0].graduation, 'NOT_APPLICABLE');
    assert.equal((await m.cap(m.a)).s, 200, 'một người có cả hai loại'); assert.match((await m.qt('cap', { uid: m.a.id, loai: 'HLV' })).d.loi, /chưa được Thầy Nhơn công nhận/);
  } finally { THE_MO.delete('COACH'); }
  const url = (await m.cua(m.a))[0].url; let n = 0; for (let i = 0; i < 45; i++) if ((await m.quet('x/' + 'A'.repeat(32), '7.7.7.7')).s === 429) n++; assert.equal(n, 5); assert.equal((await m.quet(url, '7.7.7.7')).s, 429);
  for (const k of ['{}', '{"hien":"a"}']) { m.moi.khoaThe = k; assert.equal((await m.cap(m.b)).s, 503); assert.equal((await m.quet(url)).s, 503); assert.deepEqual((await m.a('the/cua-toi')).d.the, []); }
});

test('ngày Việt Nam: xác nhận tốt nghiệp lúc 1 giờ sáng vẫn đúng', () => {
  const c = { schemaVersion: 1, issuer: 'SKTT-VIET', keyId: 'k', cardId: 'SKTT-HV-000001', revision: 1, kind: 'STUDENT', theme: 'YOGA', name: 'A', programId: 'p', programName: 'P', startedOn: '2026-07-01', completedOn: '2027-01-03', validUntil: null, graduation: 'GRADUATED', state: 'ACTIVE', issuedAt: '2027-01-02T18:00:00.000Z', tokenHash: 'a'.repeat(64), avatarDigest: null };
  assert.equal(kiemThe(c), ''); assert.notEqual(kiemThe({ ...c, issuedAt: '2027-01-02T16:59:00.000Z' }), '');
});

test('trang quét mã: thẻ thật ghi hợp lệ, thẻ mẫu không bao giờ ghi hợp lệ', async () => {
  const { trangXacThuc: trang } = await import('../../worker/the.js'), d = { tt: 'VALID', the: 'SKTT-HV-000001', loai: 'Thẻ học viên' };
  const lay = async (r) => typeof r === 'string' ? r : r.text();
  assert.match(await lay(trang({ ...d, mau: false })), /Thẻ hợp lệ/); assert.doesNotMatch(await lay(trang({ ...d, mau: true })), /Thẻ hợp lệ/);
});

test('đăng ký thì chờ, Thầy duyệt mới có thẻ; ai đăng ký trước số nhỏ hơn dù duyệt sau; không cấp thì không có thẻ; dùng tự do thì không có đơn', async () => {
  const m = await dung(''), c = await m.nguoi('0900000003', 'Trần Ba'), dk = (u, t) => u('the/thanh-vien', { ten: 'Người Đăng Ký', vai: 'cong-dong', dong_y: true, ...t });
  assert.deepEqual((await m.a('the/cua-toi')).d.the, []); assert.equal((await m.qt('')).d.don.length, 0, 'có tài khoản mà chưa đăng ký thành viên thì không có đơn');
  assert.equal((await dk(m.a, { dong_y: false })).s, 400); assert.equal((await dk(m.a, { ten: '' })).s, 400); assert.equal((await dk(m.a, { vai: 'gv' })).s, 400, 'không tự xin giảng viên');
  for (const u of [m.a, m.b, c]) { assert.equal((await dk(u)).s, 200); await new Promise((r) => setTimeout(r, 3)); } assert.equal((await dk(m.a)).s, 200);
  let d = (await m.qt('')).d; assert.deepEqual(d.don.map((x) => [x.uid, x.so, x.tt]), [[m.a.id, 1, 'cho'], [m.b.id, 2, 'cho'], [c.id, 3, 'cho']], 'gửi hai lần vẫn một đơn');
  assert.deepEqual((await m.cua(m.a)), [], 'chưa duyệt thì chưa có thẻ'); const don = (u) => d.don.find((x) => x.uid === u.id).id;
  assert.equal((await m.qt('don', { don: don(c), cap: true }, 'the_xem,the_cap')).s, 403, 'chỉ Admin duyệt'); assert.equal((await m.a('the/thanh-vien', { ten: 'Xa', vai: 'cong-dong', dong_y: true, don: 1, cap: true })).s, 200); assert.equal((await m.cua(m.a)).length, 0);
  assert.equal((await m.qt('don', { don: don(c), cap: true })).d.the, 'SKTT-CD-000003'); assert.equal((await m.qt('don', { don: don(m.b), cap: false })).s, 200); assert.equal((await m.qt('don', { don: don(m.a), cap: true })).d.the, 'SKTT-CD-000001');
  assert.equal((await m.cua(m.b)).length, 0); assert.equal((await m.qt('don', { don: don(m.a), cap: true })).d.the, 'SKTT-CD-000001', 'bấm hai lần vẫn một thẻ'); assert.equal((await m.qt('don', { don: don(m.a), cap: false })).s, 409);
  await dk(m.b); assert.equal((await m.qt('')).d.don.find((x) => x.uid === m.b.id).tt, 'cho', 'gửi lại thì đơn mở lại'); assert.equal((await m.qt('don', { don: don(m.b), cap: true })).d.the, 'SKTT-CD-000002', 'giữ số cũ');
  const the = (await m.cua(m.a))[0]; assert.equal(the.mau, false); assert.equal((await m.cua(m.a)).length, 1); assert.match((await m.quet(the.url)).t, /Thẻ hợp lệ/);
  await m.qt('thu-hoi', { the: the.cardId, ly_do: 'thử' }); assert.equal((await m.cua(m.a)).length, 1, 'thu hồi rồi thì mở trang không tự cấp lại');
});
test('học viên đăng ký qua app: duyệt ở đâu cũng ra một thẻ, rồi xác nhận tốt nghiệp; giảng viên và màu chưa duyệt thì chờ màu', async () => {
  const m = await dung(''), vai = (u, t) => m.goi('qt/app/vai-tro', { uid: u.id, tt: 'duyet', han: 'mai', ...t }, { 'x-quyen': '*' });
  await m.a('app/dong-bo', { moc: 0, ngay: {}, ho_so: { s: 1, ten: 'Nguyễn Minh An', dy: 1 }, vai_tro: { vai: 'ytl', hoc: 'Khóa K1' } });
  let d = (await m.qt('')).d.don; assert.deepEqual(d.map((x) => [x.loai, x.vai, x.so, x.hoc, x.mau]), [['HV', 'ytl', 1, 'Khóa K1', 'YOGA']]); assert.equal((await m.cua(m.a)).length, 0);
  assert.equal((await m.qt('don', { don: d[0].id, cap: true, han: '2020-01-01' })).s, 400); assert.equal((await m.cua(m.a)).length, 0, 'thời hạn sai thì chưa cấp gì');
  const { the } = (await m.qt('don', { don: d[0].id, cap: true, han: 'mai', ten: 'Nguyễn Minh An' })).d; assert.equal(the, 'SKTT-HV-000001'); let t = (await m.cua(m.a))[0]; assert.equal(t.startedOn, '2026-07-01', 'ngày theo khóa gần nhất'); assert.equal(t.programName, 'Yoga trị liệu 100H');
  assert.equal((await m.kho.all("SELECT tt FROM app_vai_tro WHERE user_id=? AND vai='ytl'", m.a.id))[0].tt, 'duyet', 'duyệt thẻ là duyệt luôn nhóm học');
  await vai(m.a, { vai: 'ytl' }); assert.equal((await m.cua(m.a)).length, 1, 'gia hạn không ra thẻ thứ hai'); assert.equal((await m.qt('tot-nghiep', { the, ngay: nay })).s, 200); assert.equal((await m.cua(m.a))[0].graduation, 'GRADUATED');
  await vai(m.b, { vai: 'ytl' }); assert.equal((await m.cua(m.b))[0].cardId, 'SKTT-HV-000002', 'duyệt ở mục App cũng ra thẻ');
  await vai(m.b, { vai: 'gv' }); await vai(m.b, { vai: 'yhct' }); assert.equal((await m.cua(m.b)).length, 1); assert.deepEqual((await m.b('the/cua-toi')).d.don.map((x) => x.tt), ['duyet', 'duyet']);
  THE_MO.add('COACH').add('YHCT'); try { assert.equal((await m.cua(m.b)).length, 3, 'mở màu thì thẻ tự ra'); assert.equal((await m.cua(m.b)).length, 3); await vai(m.b, { vai: 'gv', tt: 'ngung' }); assert.equal((await m.cua(m.b)).find((x) => x.kind === 'COACH').tt, 'REVOKED', 'thôi vai trò thì thẻ giảng viên ngừng'); } finally { THE_MO.delete('COACH'); THE_MO.delete('YHCT'); }
});
test('người đã đăng ký app từ trước vào hàng chờ theo đúng thứ tự; khóa ký không lộ ra ngoài; xóa tài khoản thì xóa đơn', async () => {
  const m = await dung(''); for (const [u, l] of [[m.b, 1000], [m.a, 2000]]) await m.kho.run("INSERT INTO app_vai_tro(user_id,vai,tt,hoc,xin_luc) VALUES(?,'cong-dong','duyet','',?)", u.id, l);
  const d = (await m.qt('')).d.don; assert.deepEqual(d.map((x) => [x.uid, x.so, x.tt]), [[m.b.id, 1, 'cho'], [m.a.id, 2, 'cho']]); const r = await m.qt('don', { don: d[0].id, cap: true }), bi = JSON.parse((await m.kho.all('SELECT du_lieu FROM the_khoa_ky'))[0].du_lieu);
  const het = JSON.stringify([r, await m.cua(m.b), (await m.qt('')).d, (await m.b('xuat')).d, (await m.quet((await m.cua(m.b))[0].url)).t]); assert.ok(!het.includes(bi.ds[bi.hien].d) && !het.includes(bi.ma));
  const { xoaThe } = await import('../../worker/the.js'); await xoaThe(m.kho, m.b.id); assert.equal((await m.kho.all('SELECT 1 FROM the_don WHERE user_id=?', m.b.id)).length, 0);
});

test('thẻ ra đúng như hồ sơ đăng ký, chủ thẻ không sửa được tên hay ảnh; Thầy bỏ được ảnh trước khi cấp', async () => {
  const m = await dung(''), dk = (u, t) => u('the/thanh-vien', { ten: 'Nguyễn Đúng Hồ Sơ', vai: 'cong-dong', dong_y: true, ...t }), donCua = async (u, vai = 'cong-dong') => (await m.qt('')).d.don.find((x) => x.uid === u.id && x.vai === vai);
  assert.equal((await dk(m.a, { anh: 'data:image/svg+xml;base64,PHN2Zz4=' })).s, 400); assert.equal((await dk(m.a, { anh: JPG })).s, 200);
  const d = await donCua(m.a); assert.equal(d.co_anh, true); assert.equal((await m.qt('xem', { don: d.id })).d.anh, JPG); assert.equal((await m.qt('xem', { don: d.id }, 'cong_dong')).s, 403); await m.qt('don', { don: d.id, cap: true });
  const goc = (await m.cua(m.a))[0]; assert.equal(goc.name, 'Nguyễn Đúng Hồ Sơ'); assert.equal(goc.anh, JPG);
  for (const t of [{ anh: JPG }, { bo: true }, { the: goc.cardId, bo: true, ly_do: 'x' }]) assert.equal((await m.a('the/anh', t)).s, 404); for (const v of ['the/sua', 'the/ten']) assert.equal((await m.a(v, { the: goc.cardId, ten: 'Tên Khác' })).s, 404);
  const KHAC = JPG.slice(0, -4) + 'CQkJ'; await dk(m.a, { ten: 'Tên Khác', anh: KHAC }); await dk(m.a, { ten: 'Tên Khác', anh: KHAC, vai: 'ytl', hoc: 'Yoga K1' });
  const sau = (await m.cua(m.a))[0]; assert.deepEqual([sau.name, sau.anh, sau.revision], [goc.name, goc.anh, 1]);
  await m.kho.run("UPDATE users SET ten_hien_thi='Tên Khác' WHERE id=?", m.a.id); assert.equal((await m.cua(m.a))[0].name, goc.name, 'đổi tên hồ sơ không đổi thẻ');
  const d2 = await donCua(m.a, 'ytl'); assert.equal(d2.ten, goc.name); assert.equal(d2.co_anh, false); assert.equal((await m.qt('don', { don: d2.id, cap: true, han: 'mai' })).s, 200); assert.ok((await m.cua(m.a)).every((x) => x.name === goc.name && x.anh === JPG), 'thẻ thứ hai cùng tên, cùng ảnh');
  await dk(m.b, { anh: JPG }); await m.qt('don', { don: (await donCua(m.b)).id, cap: true, bo_anh: true }); assert.equal((await m.cua(m.b))[0].anh, null);
});
