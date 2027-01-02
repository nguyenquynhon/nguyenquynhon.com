// Kiểm thử Sức khỏe lưu tâm: phép tính (worker/luu-tam-tinh.js) và máy chủ (worker/luu-tam.js). Chạy: node --test kiem-thu/thuc-hanh/luu-tam.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { taoKho } from './may-chu-gia.mjs';
import { xuLy } from '../../worker/thuc-hanh.js';
import { QUY_TAC, taoMayTinh, giaiMa } from '../../worker/luu-tam-tinh.js';

const { tinh } = taoMayTinh(QUY_TAC);
const nay = { d: 29, m: 12, y: 2026 }, an = { ten: 'Nguyễn Văn An', d: 20, m: 8, y: 1980, gioi: 'nam' };
const ra = (v) => { const k = tinh(v, nay); return [[...k.chiSo.map(x => x.so)], k.tang.map(x => x.hanh).join(), k.tongBon, k.tang[2].so, k.vung.length]; };

test('ba mẫu thử hư cấu của bản thảo', () => {
  assert.deepEqual(ra(an), [[1, 8, 4, 3], 'Mộc,Kim,Kim', 16, 7, 2]);
  assert.deepEqual(ra({ ...an, phapDanh: 'Minh Tâm' }), [[1, 9, 9, 9], 'Mộc,Hỏa,Mộc', 28, 1, 2]);
  assert.deepEqual(ra({ ten: 'LE THI BINH', d: 3, m: 2, y: 1990, gioi: 'nu' }), [[6, 5, 1, 6], 'Thổ,Thổ,Hỏa', 18, 9, 2]);
  assert.equal(tinh(an, nay).tuoi, 46);
  for (const p of ['Thích Minh Tâm', 'thich nu Minh Tâm', ' THÍCH NỮ  Minh Tâm']) assert.deepEqual(ra({ ...an, phapDanh: p }), ra({ ...an, phapDanh: 'Minh Tâm' }), p);
  assert.deepEqual(ra({ ...an, phapDanh: 'Thích' }), ra(an));
});

test('nội dung có đủ cho mọi con số và mọi hành; không dùng chữ cấm', () => {
  const N = JSON.parse(fs.readFileSync(new URL('../../noi-dung/luu-tam.json', import.meta.url), 'utf8')), H = ['Mộc', 'Hỏa', 'Thổ', 'Kim', 'Thủy'];
  for (const m of ['duongDoi', 'suMenh', 'linhHon', 'nhanCach', 'baiHoc']) for (const s of [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33]) { const n = N.chiSo[m][s]; assert.ok(n.tieuDe && n.tomTat && n.chiTiet.length && n.sucKhoe, m + s); }
  for (const h of H) {
    for (const t of ['tienThien', 'hauThien']) { const n = N[t][h]; assert.ok(n.baiHoc && n.hoi.length > 2 && n.kham.length && n.phan.every(x => x.ten && x.noi), t + h); }
    for (const m of ['anUong', 'baiTap', 'hitTho', 'tamTri', 'loiSong']) { const g = N.goiY[h][m]; assert.ok(g.lam.length > 1, h + m); if (m !== 'hitTho') { assert.equal(g.dau.length, g.lam.length + g.boSung.length, 'hình và tiêu đề ' + h + m); for (const [i] of g.dau) assert.ok(fs.existsSync(new URL(`../../site/assets/img/${i.startsWith('3:') ? `hinh3d/${i.slice(2)}.webp` : `hinh/${i}.svg`}`, import.meta.url)), i); } }
  }
  for (let i = 1; i < 10; i++) assert.ok(N.namNay[i].tieuDe && N.namNay[i].tomTat && N.namNay[i].chuY.length && N.namNay[i].hoi.length, 'năm ' + i);
  assert.ok(N.danhGia.khong && N.danhGia.it && N.danhGia.nhieu);
  assert.doesNotMatch(JSON.stringify(N), /(?<!nghề |sự |công |nông |doanh )nghiệp(?! vụ)|chữa khỏi|chẩn đoán được|—/i);
});

function may(kho, dau = {}) {
  let ck = '', n = 0;
  return async (duong, than) => {
    const r = await xuLy(new Request('https://thu.local/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', headers: { 'x-pe': '1', cookie: ck, ...dau }, body: than ? JSON.stringify(than) : undefined }), kho, { ip: `8.8.8.${n++}` });
    const sc = r.headers.get('set-cookie'); if (sc) ck = sc.split(';')[0];
    return { s: r.status, j: await r.json() };
  };
}
const luu = (o = {}, hs = {}) => ({ dong_y: true, ho_so: { ...an, phapDanh: '', sdt: '+84 912 345 678', la: 'x', ...hs }, ...o });

test('lưu, mở lại, xóa; người khác không đọc được; quản trị chỉ thấy người muốn tư vấn', async () => {
  const { kho } = await taoKho(), a = may(kho), b = may(kho), ql = may(kho, { 'x-quyen': '*' }), tl = may(kho, { 'x-quyen': 'cong_dong' });
  assert.equal((await a('luu-tam/ho-so')).j.dang_nhap, false);
  assert.equal((await a('luu-tam/luu', luu())).s, 401);
  await a('dang-ky', { ten_dang_nhap: '0912345678', mat_khau: 'matkhau-1', dong_y: true });
  await b('dang-ky', { ten_dang_nhap: '0912345679', mat_khau: 'matkhau-1', dong_y: true });
  for (const x of [luu({ dong_y: false }), luu({}, { ten: '' }), luu({}, { d: 31, m: 2 }), luu({}, { y: 2015 }), luu({}, { gioi: 'x' }), luu({}, { sdt: '12' })]) assert.equal((await a('luu-tam/luu', x)).s, 400);
  assert.equal((await a('luu-tam/luu', luu())).s, 200);
  const h = (await a('luu-tam/ho-so')).j; assert.equal(h.ho_so.sdt, '0912345678'); assert.equal(h.ho_so.la, undefined); assert.equal(h.lien_he, false);
  assert.equal((await b('luu-tam/ho-so')).j.ho_so, null);
  assert.equal((await a('qt/luu-tam')).s, 403); assert.equal((await tl('qt/luu-tam')).s, 403);
  assert.equal((await ql('qt/luu-tam')).j.ds.length, 0);
  await a('luu-tam/luu', luu({ lien_he: true })); assert.equal((await ql('qt/luu-tam')).j.ds[0].ten, an.ten);
  assert.equal((await a('xuat')).j.suc_khoe_luu_tam.muon_tu_van, true);
  await a('luu-tam/xoa', {}); assert.equal((await a('luu-tam/ho-so')).j.ho_so, null);
  await a('luu-tam/luu', luu()); await a('xoa-tai-khoan', { xac_nhan: 'XOA' });
  assert.equal((await kho.all('SELECT * FROM luu_tam_profiles')).length, 0);
});

test('giải mã trên máy chủ: đúng kết quả, không lưu, không lộ cách tính', async () => {
  const { kho } = await taoKho(), a = may(kho), r = await a('luu-tam/giai-ma', { ...an, phapDanh: 'Minh Tâm' });
  assert.equal(r.s, 200);
  assert.deepEqual(['duongDoi', 'linhHon', 'nhanCach', 'suMenh', 'baiHoc'].map(m => r.j.nam5[m].so), [1, 9, 9, 9, 1]);
  assert.deepEqual(Object.keys(r.j.goiY), ['Mộc', 'Hỏa']);
  assert.doesNotMatch(JSON.stringify(r.j), /"(tho|chu|tongBon|chuCai|soRaHanh)":/);
  assert.equal((await kho.all('SELECT * FROM luu_tam_profiles')).length, 0);
  for (const x of [{ ...an, ten: '' }, { ...an, ten: '123' }, { ...an, y: 2015 }, { ...an, d: 31, m: 2 }, { ...an, gioi: '' }]) assert.equal((await a('luu-tam/giai-ma', x)).s, 400);
  assert.deepEqual(giaiMa(an, nay).nam.map(n => [n.y, n.so]), [[2026, 2], [2027, 3]]);
  assert.equal(giaiMa(an, { ...nay, m: 11 }).nam.length, 1);
  const mot = () => xuLy(new Request('https://thu.local/api/thuc-hanh/luu-tam/giai-ma', { method: 'POST', headers: { 'x-pe': '1' }, body: JSON.stringify(an) }), kho, { ip: '9.9.9.9' });
  let cuoi; for (let i = 0; i < 121; i++) cuoi = await mot(); assert.equal(cuoi.status, 429);
});

test('thư mục site/ không chứa bảng số hay phép tính', () => {
  assert.equal(fs.existsSync(new URL('../../site/assets/luu-tam/', import.meta.url)), false); // trang web cũ đã gỡ, phần giải mã nằm trong app
  for (const t of ['app.js', 'du-lieu.js', 'index.html']) { const u = new URL('../../site/app/' + t, import.meta.url); if (fs.existsSync(u)) assert.doesNotMatch(fs.readFileSync(u, 'utf8'), /AJS|soRaHanh|nguyenAm/); }
});

test('"Đúng với bạn không?": chỉ cộng tổng số, đổi ý thì chuyển phiếu, chỉ Admin xem', async () => {
  const { kho } = await taoKho(), a = may(kho), ql = may(kho, { 'x-quyen': '*' }), p = { phan: 'hauThien', hanh: 'Kim' };
  for (const x of [{ ...p, muc: 'x' }, { ...p, hanh: 'x', muc: 'dung' }, { phan: 'x', hanh: 'Kim', muc: 'dung' }]) assert.equal((await a('luu-tam/gop-y', x)).s, 400);
  await a('luu-tam/gop-y', { ...p, muc: 'dung' }); await a('luu-tam/gop-y', { ...p, muc: 'dung' });
  await a('luu-tam/gop-y', { ...p, muc: 'chua', cu: 'dung' });
  assert.deepEqual((await ql('qt/luu-tam')).j.gop_y.map((r) => [r.muc, r.so]).sort(), [['chua', 1], ['dung', 1]]);
  assert.equal((await a('qt/luu-tam')).s, 403);
  assert.deepEqual(Object.keys((await kho.all('SELECT * FROM luu_tam_phan_hoi'))[0]), ['phan', 'hanh', 'muc', 'so']);
});
test('việc hôm nay có cho cả năm hành và lấy nguyên từ gợi ý đã duyệt', () => {
  const N = JSON.parse(fs.readFileSync(new URL('../../noi-dung/luu-tam.json', import.meta.url), 'utf8'));
  for (const h of ['Mộc', 'Hỏa', 'Thổ', 'Kim', 'Thủy']) assert.ok(Object.values(N.goiY[h]).some((g) => g.lam.includes(N.viecHomNay[h])), h);
});
