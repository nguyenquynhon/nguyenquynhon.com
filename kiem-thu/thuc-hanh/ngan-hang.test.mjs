// Ngân hàng đề: nhập tệp, duyệt từng câu, chọn câu, chấm điểm, giữ kín đáp án. Dùng câu GIẢ, không dùng câu thật (kho mã nguồn công khai).
// Kiểm thêm với tệp thật: NGAN_HANG=/đường/dẫn/tệp.json node --test kiem-thu/thuc-hanh/ngan-hang.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';
import { chonCau, tinhKet, dauCau, docTep } from '../../worker/ngan-hang.js';
import { deGia } from '../ngan-hang/de-gia.mjs';

const tep = process.env.NGAN_HANG ? JSON.parse(fs.readFileSync(process.env.NGAN_HANG, 'utf8')) : deGia(), BO = tep.bank_id, N = tep.questions.length;
const key = new Map(tep.questions.map((q) => [q.id, q.correct_option_id])), sai = (c) => c.lua_chon.find((o) => o.id !== key.get(c.ma)).id;
const goi = (kho) => { let ck = ''; return async (d, than = {}, them = {}) => { const r = await xuLy(new Request('https://t.vn/api/thuc-hanh/' + d, { method: them.get ? 'GET' : 'POST', ...(!them.get && { body: JSON.stringify(than) }), headers: { 'content-type': 'application/json', 'x-pe': '1', cookie: ck, ...(them.q && { 'x-quyen': them.q }) } }), kho, {}); const c = r.headers.get('set-cookie'); if (c) ck = c.split(';')[0]; return { s: r.status, d: await r.json() }; }; };
async function dung({ duyet = N, mo = true } = {}) {
  const { kho } = await taoKho(), q0 = goi(kho), qt = (v, t) => q0('qt/ngan-hang' + (v ? '/' + v : ''), t, { q: '*', get: !v }), a = goi(kho), b = goi(kho);
  for (const [m, s] of [[a, '0912000001'], [b, '0912000002']]) { await m('dang-ky', { ten_dang_nhap: s, mat_khau: '12345678', dong_y: true }); }
  const uid = (await kho.all("SELECT id FROM users WHERE ten_dang_nhap='0912000001'"))[0].id;
  const cap = (u, vai, them) => q0('qt/app/vai-tro', { uid: u, vai, tt: 'duyet', han: 'mai', ...them }, { q: '*' });
  await cap(uid, 'yhct');
  assert.equal((await qt('nhap', { tep })).s, 200);
  for (const c of tep.questions.slice(0, duyet)) assert.equal((await qt('duyet', { bo: BO, ma: c.id, pb: 1, kq: 'duyet', thi: true })).s, 200);
  if (mo) assert.equal((await qt('mo', { bo: BO, mo: 1 })).s, 200);
  const tao = (m, t) => m('on-tap/tao', { bo: BO, id: crypto.randomUUID(), che_do: 'on', so: 20, ...t });
  return { kho, qt, q0, a, b, uid, cap, tao };
}

test('nhập tệp: xem trước, nhập lặp lại, không tự duyệt, tệp hỏng thì không nhập', async () => {
  const { kho } = await taoKho(), q = goi(kho), qt = (v, t, quyen = '*') => q('qt/ngan-hang/' + v, t, { q: quyen });
  assert.equal((await qt('nhap', { tep }, '')).s, 403); assert.equal((await qt('cau', { bo: BO }, 'cong_dong,pl_soan')).s, 403, 'trợ lý không xem được đáp án');
  let r = await qt('nhap', { tep, xem: true }); assert.equal(r.d.moi, N); assert.equal((await kho.all('SELECT * FROM nh_cau')).length, 0, 'xem trước thì chưa ghi');
  const lua = structuredClone(tep); lua.questions.forEach((c) => { c.approved_for_practice = c.approved_for_exam = true; c.review_status = 'approved'; });
  r = await qt('nhap', { tep: lua }); assert.equal(r.d.moi, N); assert.equal(r.d.bo_co_duyet, N);
  let d = (await qt('cau', { bo: BO })).d; assert.equal(d.cau.length, N); assert.ok(d.cau.every((c) => c.tt === 'cho' && !c.on_tap && !c.thi), 'cờ duyệt trong tệp bị bỏ qua');
  assert.equal(d.cau.reduce((n, c) => n + c.options.length, 0), 4 * N); assert.ok(d.cau.every((c) => key.get(c.id) === c.correct_option_id));
  await qt('duyet', { bo: BO, ma: tep.questions[0].id, pb: 1, kq: 'duyet' });
  r = await qt('nhap', { tep }); assert.deepEqual([r.d.moi, r.d.doi.length, r.d.giu], [0, 0, N]); assert.equal((await qt('cau', { bo: BO })).d.cau[0].tt, 'duyet', 'nhập lại không mất phần đã duyệt');
  const t2 = structuredClone(tep); t2.questions[0].stem += ' (mới)'; r = await qt('nhap', { tep: t2 }); assert.equal(r.d.doi.length, 1);
  d = (await qt('cau', { bo: BO })).d.cau[0]; assert.deepEqual([d.pb, d.tt, d.on_tap], [2, 'cho', 0], 'câu đổi thì phải duyệt lại');
  r = await qt('nhap', { tep }); assert.equal(r.d.ban_cu.length, 1); assert.equal((await qt('cau', { bo: BO })).d.cau[0].pb, 2, 'tệp cũ không đè bản mới');
  for (const pha of [(x) => { x.questions[1].id = x.questions[0].id; }, (x) => { x.questions[0].options.pop(); }, (x) => { x.questions[0].correct_option_id = 'X'; }, (x) => { x.questions.pop(); }, (x) => { x.questions[0].options[1].text = x.questions[0].options[0].text; }, (x) => { x.questions[0].category_id = 'ZZ'; }]) { const x = structuredClone(tep); x.bank_id = 'KHAC'; pha(x); r = await qt('nhap', { tep: x }); assert.equal(r.s, 422); assert.ok(r.d.sai.length); }
  assert.equal((await kho.all("SELECT * FROM nh_bo WHERE ma='KHAC'")).length, 0);
});

test('phần Thầy duyệt trên bản xem thử: chỉ nhận khi đồng ý, và chỉ với câu đúng y nội dung', async () => {
  const { kho } = await taoKho(), q = goi(kho), qt = (v, t) => q('qt/ngan-hang/' + v, t, { q: '*' }), [c0, c1, c2] = tep.questions;
  const x = { ...tep, review_flags: { [c0.id]: 'Xem kỹ' }, quyet_dinh: { ds: [{ ma: c0.id, kq: 'duyet', dau: await dauCau(c0) }, { ma: c1.id, kq: 'sua', ghi: 'viết lại', dau: await dauCau(c1) }, { ma: c2.id, kq: 'duyet', dau: 'khac' }] } };
  let r = await qt('nhap', { tep: x }); assert.equal(r.d.da_ghi_nhan, 0); let d = (await qt('cau', { bo: BO })).d.cau; assert.ok(d.every((c) => c.tt === 'cho')); assert.equal(d[0].nhac, 'Xem kỹ');
  r = await qt('nhap', { tep: x, nhan_duyet: true }); assert.equal(r.d.da_ghi_nhan, 2); assert.deepEqual(r.d.khong_khop, [c2.id]);
  d = (await qt('cau', { bo: BO })).d.cau; assert.deepEqual(d.slice(0, 3).map((c) => c.tt), ['duyet', 'sua', 'cho']); assert.equal((await qt('nhat-ky', { bo: BO })).d.ds.filter((l) => l.ma).length, 2, 'ghi log từng câu');
});

test('quyền xem và giữ kín đáp án', async () => {
  const { kho, qt, a, b, uid, cap, tao } = await dung({ duyet: N - 1, mo: false }), la = goi(kho);
  assert.equal((await la('on-tap/mo', { bo: BO })).s, 401); assert.equal((await b('on-tap/mo', { bo: BO })).s, 403, 'chưa được duyệt vai trò');
  assert.equal((await a('on-tap/mo', { bo: BO })).d.cho, true, 'chưa mở'); assert.equal((await tao(a)).s, 404);
  await qt('mo', { bo: BO, mo: 1 }); const m = (await a('on-tap/mo', { bo: BO })).d; assert.equal(m.tong, N - 1); assert.equal(m.chu_de.reduce((n, c) => n + c.so, 0), N - 1);
  const r = await tao(a, { so: 20 }); assert.equal(r.s, 201);
  const kin = JSON.stringify(r.d); for (const k of ['correct', 'dap_an', 'giai_thich', 'explanation', 'editorial', 'safety', 'letter', '"dung"']) assert.ok(!kin.includes(k), 'lộ ' + k);
  for (const c of r.d.cau) { const g = tep.questions.find((q) => q.id === c.ma); assert.ok(!kin.includes(JSON.stringify(g.explanation).slice(1, -1))); if (g.editorial_note.length > 8) assert.ok(!kin.includes(JSON.stringify(g.editorial_note).slice(1, -1))); }
  assert.ok(!r.d.cau.some((c) => c.ma === tep.questions[N - 1].id), 'câu chưa duyệt không ra');
  const c = r.d.cau[0], t = await a('on-tap/tra-loi', { id: r.d.id, ma: c.ma, chon: key.get(c.ma) }); assert.equal(t.d.tl.dung, true); assert.equal(t.d.tl.dap_an, key.get(c.ma)); assert.ok(!JSON.stringify(t.d).includes('editorial'));
  const l = (await a('on-tap/luot', { id: r.d.id })).d; assert.deepEqual(l.cau.map((x) => [x.ma, x.lua_chon.map((o) => o.id)]), r.d.cau.map((x) => [x.ma, x.lua_chon.map((o) => o.id)]), 'mở lại vẫn đúng thứ tự'); assert.equal(l.cau.filter((x) => x.tl).length, 1);
  await cap((await kho.all("SELECT id FROM users WHERE ten_dang_nhap='0912000002'"))[0].id, 'yhct');
  for (const v of ['luot', 'xong']) assert.equal((await b('on-tap/' + v, { id: r.d.id })).s, 404, 'người khác không mở được'); assert.equal((await b('on-tap/tra-loi', { id: r.d.id, ma: c.ma, chon: c.lua_chon[0].id })).s, 404);
  assert.equal((await b('on-tap/tao', { bo: BO, id: r.d.id, che_do: 'on', so: 20 })).s, 409);
  await kho.run('UPDATE app_cap_quyen SET han=? WHERE user_id=?', Date.now() - 1, uid); assert.equal((await a('on-tap/luot', { id: r.d.id })).s, 403, 'hết hạn thì khóa');
});

test('chọn câu: đủ số, không lặp, phủ chủ đề, tránh câu gần nghĩa, trộn đáp án giữ đúng khóa', async () => {
  const { a, tao } = await dung(), q = docTep(tep).cau, vt = {};
  for (const so of [10, 20, 50, 100]) for (let i = 0; i < 60; i++) { const r = chonCau(q, so); assert.equal(r.length, Math.min(so, N)); assert.equal(new Set(r.map((c) => c.id)).size, r.length); if (so < N) assert.equal(new Set(r.map((c) => c.category_id)).size, 5); if (so <= 20) { const g = r.flatMap((c) => c.related_group_ids); assert.equal(new Set(g).size, g.length); } }
  for (const so of [10, 20, 50, 100]) { const r = await tao(a, { so }); assert.equal(r.d.cau.length, so); assert.equal(new Set(r.d.cau.map((c) => c.ma)).size, so);
    for (const c of r.d.cau) { const g = tep.questions.find((x) => x.id === c.ma); assert.deepEqual([...c.lua_chon].sort((x, y) => (x.id < y.id ? -1 : 1)), g.options); const i = c.lua_chon.findIndex((o) => o.id === key.get(c.ma)); vt[i] = (vt[i] || 0) + 1; } }
  for (let i = 0; i < 4; i++) assert.ok(vt[i] > 15, 'đáp án đúng nằm đều bốn vị trí');
  const it = tep.categories.map((c) => ({ id: c.id, n: q.filter((x) => x.category_id === c.id).length })).sort((x, y) => x.n - y.n)[0];
  let r = await tao(a, { so: 20, chu_de: [it.id] }); assert.equal(r.s, 409); assert.equal(r.d.co, it.n); r = await tao(a, { so: 20, chu_de: [it.id], nhan_co: it.n }); assert.equal(r.d.tong, it.n);
  assert.equal((await tao(a, { so: 20, chu_de: ['KHONG'] })).d.co, 0); assert.equal((await tao(a, { so: 7 })).s, 400); assert.equal((await tao(a, { che_do: 'danh-gia', so: 10 })).s, 400);
});

test('chấm: lần đầu được tính, gửi lặp không cộng hai lần, bỏ qua tính 0, nộp lặp không đổi; luyện lại câu sai', async () => {
  const { kho, qt, a, tao } = await dung(), id = crypto.randomUUID(), r = (await tao(a, { id })).d; assert.equal((await tao(a, { id })).d.id, id); assert.equal((await kho.all('SELECT * FROM nh_luot')).length, 1, 'bấm hai lần vẫn một lượt');
  const tl = (c, chon) => a('on-tap/tra-loi', { id, ma: c.ma, chon });
  const [c0, c1] = r.cau, s0 = sai(c0); let t = await tl(c0, s0); assert.deepEqual([t.d.tl.dung, t.d.diem, t.d.da], [false, 0, 1]);
  t = await tl(c0, key.get(c0.ma)); assert.deepEqual([t.d.tl.chon, t.d.tl.dung, t.d.diem], [s0, false, 0], 'đổi sau khi xác nhận không đổi điểm');
  await Promise.all([1, 2, 3, 4].map(() => tl(c1, key.get(c1.ma)))); t = await tl(c1, key.get(c1.ma)); assert.deepEqual([t.d.diem, t.d.da], [1, 2]);
  assert.equal((await tl(c0, 'khong-co')).s, 400); assert.equal((await a('on-tap/tra-loi', { id, ma: 'la', chon: s0 })).s, 400);
  await qt('sua', { bo: BO, ma: r.cau[2].ma, pb: 1, cau: { ...tep.questions.find((q) => q.id === r.cau[2].ma), stem: 'Câu đã sửa giữa chừng' } });
  assert.equal((await a('on-tap/luot', { id })).d.cau[2].hoi, r.cau[2].hoi, 'câu sửa giữa chừng không đổi lượt đang làm');
  for (const c of r.cau.slice(2, 17)) await tl(c, key.get(c.ma));
  const k = (await a('on-tap/xong', { id, diem: 20 })).d; assert.deepEqual([k.tt, k.ket.dung, k.ket.tong, k.ket.tra_loi, k.ket.phan_tram, k.ket.diem10], ['xong', 16, 20, 17, 80, 8]); assert.equal(k.ket.chu_de.reduce((n, c) => n + c.tong, 0), 20);
  assert.ok(!k.cau[18].tl, 'câu bỏ qua không lộ đáp án'); assert.deepEqual((await a('on-tap/xong', { id })).d, k); assert.equal((await tl(r.cau[19], key.get(r.cau[19].ma))).s, 409);
  const m = (await a('on-tap/mo', { bo: BO })).d; assert.equal(m.sai, 1); assert.equal(m.lich_su[0].dung, 16); assert.equal(m.dang.length, 0);
  let l = (await tao(a, { tu_luot: id })).d; assert.deepEqual(l.cau.map((c) => c.ma).sort(), [c0, ...r.cau.slice(17)].map((c) => c.ma).sort(), 'câu sai và câu bỏ qua');
  l = (await tao(a, { cau_sai: true })).d; assert.deepEqual(l.cau.map((c) => c.ma), [c0.ma]); await a('on-tap/tra-loi', { id: l.id, ma: c0.ma, chon: key.get(c0.ma) }); assert.equal((await a('on-tap/mo', { bo: BO })).d.sai, 0); assert.equal((await tao(a, { cau_sai: true })).s, 409);
  const x = await (async () => { const r2 = await a('xuat', {}, { get: true }); return r2.d; })(); assert.ok(x.on_tap.length >= 3);
  await a('xoa-tai-khoan', { xac_nhan: 'XOA' }); assert.equal((await kho.all('SELECT * FROM nh_luot')).length + (await kho.all('SELECT * FROM nh_tra_loi')).length, 0);
});

test('tính điểm: 0/20, 20/20, 16/20, 2/3; điểm an toàn; bài thiếu câu an toàn thì không đạt', () => {
  const bo = { data: docTep(tep).data }, c = (i, at) => ({ id: 'c' + i, category_id: bo.data.categories[i % 5].id, safety_critical: at }), k = (n, d, at = () => true, che_do = 'thi') => tinhKet(Array.from({ length: n }, (_, i) => c(i, at(i))), new Set(Array.from({ length: d }, (_, i) => 'c' + i)), n, bo, { bat_dau: 0, che_do }, 61000);
  assert.deepEqual([k(20, 0).phan_tram, k(20, 20).phan_tram, k(20, 16).phan_tram], [0, 100, 80]); assert.equal(k(20, 16).dat, true); assert.equal(k(20, 15).dat, false); assert.equal(k(3, 2).phan_tram.toFixed(1), '66.7'); assert.equal(k(3, 2).diem10.toFixed(1), '6.7'); assert.equal(k(20, 1).giay, 61);
  assert.equal(k(20, 20, () => false).dat, false, 'không có câu an toàn'); assert.equal(k(20, 16, (i) => i > 14).dat, false, 'an toàn 1/5'); assert.equal(k(1000, 799).dat, false, 'so bằng số gốc, không làm tròn'); assert.equal(k(20, 20, undefined, 'on').dat, undefined);
});

test('bài thi: tắt mặc định, không lộ đáp án trước và sau khi nộp, đổi được tới khi nộp', async () => {
  const { qt, a, tao } = await dung(); assert.equal((await tao(a, { che_do: 'thi' })).s, 403); assert.equal((await a('on-tap/mo', { bo: BO })).d.thi, undefined);
  assert.equal((await qt('mo', { bo: BO, mo: 1, thi: 1 })).s, 200); const r = (await tao(a, { che_do: 'thi' })).d; assert.equal(r.tong, 50);
  const c = r.cau[0]; let t = await a('on-tap/tra-loi', { id: r.id, ma: c.ma, chon: sai(c) }); assert.deepEqual(Object.keys(t.d).sort(), ['da', 'da_luu']); await a('on-tap/tra-loi', { id: r.id, ma: c.ma, chon: key.get(c.ma) });
  for (const x of r.cau.slice(1, 41)) await a('on-tap/tra-loi', { id: r.id, ma: x.ma, chon: key.get(x.ma) });
  const k = (await a('on-tap/xong', { id: r.id })).d; assert.equal(k.ket.dung, 41); assert.equal(typeof k.ket.dat, 'boolean'); assert.ok(k.cau.every((x) => !x.tl)); t = await a('on-tap/tra-loi', { id: r.id, ma: c.ma, chon: sai(c) }); assert.equal(t.s, 409); assert.equal((await tao(a, { tu_luot: r.id })).s, 404);
  await qt('mo', { bo: BO, mo: 1, thi: 1, xem_lai: 1 }); assert.ok((await a('on-tap/luot', { id: r.id })).d.cau[0].tl);
  const e = await dung({ duyet: 5 }); assert.equal((await e.qt('mo', { bo: BO, mo: 1, thi: 1 })).s, 409, 'chưa đủ câu thì không mở thi được');
});

test('sửa và duyệt: bản cũ giữ nguyên, sửa xong phải duyệt lại, số phiên bản lệch thì báo', async () => {
  const { kho, qt, q0 } = await dung({ duyet: 1 }), c = tep.questions[0], g = (await qt('cau', { bo: BO })).d.cau[0]; assert.equal(g.tt, 'duyet');
  assert.equal((await qt('sua', { bo: BO, ma: c.id, pb: 1, cau: { ...g, explanation: '' } })).s, 400); assert.equal((await qt('sua', { bo: BO, ma: c.id, pb: 1, cau: g })).d.khong_doi, true);
  assert.equal((await qt('sua', { bo: BO, ma: c.id, pb: 1, cau: { ...g, explanation: 'Mới' } })).d.pb, 2); const d = (await qt('cau', { bo: BO })).d.cau[0]; assert.deepEqual([d.explanation, d.tt, d.on_tap, d.thi], ['Mới', 'cho', 0, 0]);
  assert.equal(JSON.parse((await kho.all('SELECT data FROM nh_cau WHERE ma=? AND pb=1', c.id))[0].data).explanation, c.explanation); assert.equal((await qt('duyet', { bo: BO, ma: c.id, pb: 1, kq: 'duyet' })).s, 409);
  await qt('duyet', { bo: BO, ma: c.id, pb: 2, kq: 'sua', ghi: 'Xem lại' }); assert.equal((await qt('cau', { bo: BO })).d.cau[0].ghi, 'Xem lại'); assert.equal((await qt('mo', { bo: BO, mo: 1 })).s, 409, 'không còn câu duyệt thì không mở');
  assert.equal((await q0('qt/ngan-hang/duyet', { bo: BO, ma: c.id, pb: 2, kq: 'duyet' }, { q: '' })).s, 403); assert.ok((await qt('nhat-ky', { bo: BO })).d.ds.length >= 3);
});
