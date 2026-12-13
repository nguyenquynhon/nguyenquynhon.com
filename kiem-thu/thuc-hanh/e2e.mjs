// Kiểm thử thực tế Practice Engine trên trình duyệt thật (Chromium/Playwright) + máy chủ giả lập cục bộ.
// Chạy: node --no-warnings kiem-thu/thuc-hanh/e2e.mjs   → in bảng PASS/FAIL và ghi kiem-thu/thuc-hanh/ket-qua-e2e.json
// Ảnh chụp: /tmp/pe-anh/
import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { chay } from './may-chu-gia.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');

const KHO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const ANH = '/tmp/pe-anh'; fs.mkdirSync(ANH, { recursive: true });
const BAI = '/thuc-hanh/bai-thuc-hanh/van-dong-deu-dan-moi-ngay/', SO_TAY = '/thuc-hanh/so-tay/';
const KQ = [];
async function kiem(so, ten, fn) {
  try { const bc = await fn(); KQ.push({ so, ten, ket_qua: 'PASS', bang_chung: bc }); console.log(`PASS ${so} ${ten} — ${bc}`); }
  catch (e) { KQ.push({ so, ten, ket_qua: 'FAIL', bang_chung: String(e && e.message || e).slice(0, 400) }); console.log(`FAIL ${so} ${ten} — ${e && e.message}`); }
}
function dung(dk, m) { if (!dk) throw new Error(m); }
async function vao(p, url) { await p.goto(url); await p.waitForSelector('html[data-pe-san-sang]'); }
async function tab(p, t) { await p.click(`[data-pe-tab="${t}"]`); await p.waitForTimeout(80); }
async function soBanGhi(p) { return p.evaluate(() => PE.kho.tatCa().then(d => d.filter(r => !r.deleted_at).map(r => ({ id: r.id, kind: r.kind, s: r.sync_status, o: r.owner_type })))); }
async function lamTuDanhGia(p, pha) {
  await tab(p, 'tu-danh-gia');
  await p.evaluate((pha) => { const f = document.querySelector('#tu-danh-gia form'); f.querySelector(`input[name=phase][value=${pha}]`).checked = true; f.querySelectorAll('.pe-cau:not(.pe-cau--pha)').forEach((fs, i) => { const r = fs.querySelectorAll('input'); r[i % r.length].checked = true; }); }, pha);
  await p.click('#tu-danh-gia button[type=submit]');
  return (await p.waitForSelector('#tu-danh-gia .pe-ket-qua h3')).textContent();
}
async function ghiNhatKy(p, phut, ghi) {
  await tab(p, 'nhat-ky');
  const f = p.locator('#nhat-ky form');
  await f.locator('input[name=phut]').fill(String(phut));
  await p.evaluate(() => { const f = document.querySelector('#nhat-ky form'); f.querySelector('input[name=truoc][value="Mệt"]').checked = true; f.querySelector('input[name=sau][value="Nhẹ nhõm"]').checked = true; f.querySelector('input[name=nang_luong][value="4"]').checked = true; });
  await f.locator('textarea[name=ghi_chu]').fill(ghi);
  await f.locator('button[type=submit]').click();
  await p.waitForFunction((g) => [...document.querySelectorAll('#nhat-ky .pe-nk__ghi')].some(x => x.textContent.includes(g)), ghi);
}
async function lamKienThuc(p) {
  await tab(p, 'kien-thuc');
  await p.evaluate(() => {
    const f = document.querySelector('#kien-thuc form');
    PE_BAI.quiz.questions.forEach(q => {
      if (q.type === 'match') q.pairs.forEach((c, k) => { f.elements[q.id + '-' + k].value = c[1]; });
      else if (q.type === 'truefalse') f.querySelector(`input[name=${q.id}][value="${q.answer ? 1 : 0}"]`).checked = true;
      else f.querySelector(`input[name=${q.id}][value="${q.answer}"]`).checked = true;
    });
  });
  await p.click('#kien-thuc button[type=submit]');
  return (await p.waitForSelector('#kien-thuc .pe-bao--ok')).textContent();
}
async function xongNgay(p, n, ghi) {
  await tab(p, 'thu-thach');
  const bd = p.locator('#thu-thach [data-bd]'); if (await bd.count()) { await bd.click(); await p.waitForSelector('#thu-thach .pe-tt-form'); }
  const f = p.locator(`#thu-thach form[data-ngay="${n}"]`);
  await f.locator('textarea').fill(ghi); await f.locator('button[type=submit]').click();
  await p.waitForFunction((n) => document.querySelector('#thu-thach .pe-tt-dem b').textContent.startsWith(n + '/'), n);
}
async function taiVe(p, bam) { const [d] = await Promise.all([p.waitForEvent('download'), bam()]); const f = path.join(ANH, d.suggestedFilename()); await d.saveAs(f); return f; }
// waitForFunction không đợi Promise: tự hỏi lại mỗi 200ms cho tới khi hàm bất đồng bộ trả true
async function cho(p, fn, arg, han = 15000) { const t = Date.now(); while (Date.now() - t < han) { if (await p.evaluate(fn, arg)) return; await p.waitForTimeout(200); } throw new Error('quá thời gian chờ: ' + fn.toString().slice(0, 90)); }
async function tran(p) { return p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); }

(async () => {
  const dong = await chay(8791, { dong: true });     // giống web hiện tại: máy chủ thành viên chưa bật
  const mo = await chay(8790);                        // máy chủ thành viên chạy đúng mã worker/thuc-hanh.js
  const b = await chromium.launch();
  const loiJs = [];
  const theo = (p) => { p.on('pageerror', e => loiJs.push(e.message)); return p; };
  const D = 'http://localhost:8791', M = 'http://localhost:8790';

  // ===== 1, 2. Khách không đăng nhập: thực hành, lưu, đóng mở trình duyệt =====
  const thuMuc = fs.mkdtempSync(path.join(os.tmpdir(), 'pe-khach-'));
  let ctx = await b.browserType().launchPersistentContext(thuMuc, { viewport: { width: 390, height: 844 }, acceptDownloads: true });
  let p = theo(ctx.pages()[0] || await ctx.newPage());
  await p.clock.install();
  await vao(p, D + BAI);
  await kiem('1a', 'Khách làm Tự đánh giá (trước thực hành)', async () => { const t = await lamTuDanhGia(p, 'truoc'); const r = await soBanGhi(p); dung(r.some(x => x.kind === 'assessment' && x.o === 'guest'), 'không thấy bản ghi'); return `kết quả “${t}”, đã lưu 1 bản ghi assessment chủ sở hữu guest`; });
  await kiem('1b', 'Khách dùng Đồng hồ 3 phút (bắt đầu, tạm dừng, tiếp tục, hoàn thành)', async () => {
    await tab(p, 'dong-ho'); await p.click('#dong-ho [data-p="3"]'); await p.click('#dong-ho [data-bat]');
    await p.clock.runFor(60000); await p.click('#dong-ho [data-bat]');
    dung((await p.textContent('#dong-ho [data-bat]')) === 'Tiếp tục', 'không tạm dừng được');
    await p.clock.runFor(30000); dung((await p.textContent('.pe-dh__so')) === '02:00', 'đồng hồ vẫn chạy khi tạm dừng: ' + await p.textContent('.pe-dh__so'));
    await p.click('#dong-ho [data-bat]'); await p.clock.runFor(121000);
    await p.waitForFunction(() => document.querySelector('.pe-dh__trang').textContent.startsWith('Hoàn thành'));
    const s = await p.evaluate(() => PE.docLoai('session').then(d => d[0].data));
    dung(s.actual_sec === 180 && s.completed, 'phiên ghi sai: ' + JSON.stringify(s));
    return 'phiên ghi actual_sec=180, completed=true; tạm dừng giữ nguyên 02:00';
  });
  await kiem('1c', 'Khách ghi nhật ký từ buổi đồng hồ', async () => {
    await p.click('#dong-ho [data-ghi]'); await p.waitForSelector('#nhat-ky form');
    dung(await p.inputValue('#nhat-ky input[name=phut]') === '3', 'không điền sẵn thời lượng');
    await ghiNhatKy(p, 3, 'Vai nhẹ hơn');
    const j = await p.evaluate(() => PE.docLoai('journal').then(d => d[0].data));
    dung(j.session_id && j.truoc === 'Mệt' && j.sau === 'Nhẹ nhõm' && j.nang_luong === 4, 'nhật ký thiếu trường');
    return 'nhật ký có session_id, trước/sau, năng lượng 4/5';
  });
  await kiem('1d', 'Khách làm Kiến thức (trắc nghiệm, đúng/sai, tình huống, ghép cặp)', async () => { const t = await lamKienThuc(p); dung(t.includes('5/5'), t); return t; });
  await kiem('1e', 'Khách tham gia Thử thách 7 ngày, xong ngày 1 và 2', async () => {
    await xongNgay(p, 1, 'Cổ hơi cứng'); await xongNgay(p, 2, 'Khớp nhẹ');
    dung(await p.locator('#thu-thach .pe-tt-khoa').count() === 4, 'ngày 4–7 phải còn khóa');
    return '2/7 ngày, ngày 4–7 khóa, ngày 3 mở';
  });
  await p.screenshot({ path: `${ANH}/khach-thu-thach-390.png`, fullPage: false });
  const truocKhiDong = (await soBanGhi(p)).length;
  await ctx.close();
  ctx = await b.browserType().launchPersistentContext(thuMuc, { viewport: { width: 390, height: 844 }, acceptDownloads: true });
  p = theo(ctx.pages()[0] || await ctx.newPage());
  await kiem('2', 'Dữ liệu còn sau khi đóng và mở lại trình duyệt', async () => {
    await vao(p, D + SO_TAY);
    const sau = (await soBanGhi(p)).length;
    dung(sau === truocKhiDong && sau === 5, `trước ${truocKhiDong}, sau ${sau}`);
    await p.click('[data-pe-tab="tien-trinh"]');
    const so = await p.$$eval('#tien-trinh .pe-so-lieu b', x => x.map(y => y.textContent));
    dung(so[0] === '1' && so[1] === '3' && so[2] === '1', 'số liệu tiến trình: ' + so);
    await p.click('[data-pe-tab="thu-thach"]');
    dung((await p.textContent('#thu-thach .pe-tt-tom')).includes('2/7'), 'thử thách mất tiến độ');
    return `${sau} bản ghi giữ nguyên; tiến trình 1 ngày · 3 phút · 1 buổi (đúng dữ liệu thật); thử thách 2/7`;
  });
  await p.screenshot({ path: `${ANH}/so-tay-tien-trinh-390.png` });

  // ===== 6. Xuất và phục hồi (khách) =====
  let fileXuat;
  await kiem('6a', 'Xuất toàn bộ (JSON) và nhật ký (CSV)', async () => {
    await p.click('[data-pe-tab="du-lieu"]');
    fileXuat = await taiVe(p, () => p.click('[data-xuat]'));
    const j = JSON.parse(fs.readFileSync(fileXuat, 'utf8'));
    const csv = fs.readFileSync(await taiVe(p, () => p.click('[data-csv]')), 'utf8');
    dung(j.ban_ghi.length === 5 && j.dinh_dang === 'duc-nghiem-tri-thuc-hanh', 'file JSON sai');
    dung(csv.includes('Vai nhẹ hơn') && csv.split('\r\n').length === 2, 'CSV sai');
    return `JSON ${j.ban_ghi.length} bản ghi; CSV 1 dòng nhật ký + tiêu đề`;
  });
  await kiem('6b', 'Xóa toàn bộ trên máy rồi phục hồi từ file, phục hồi lần 2 không tạo trùng', async () => {
    await p.click('[data-xoa-het]'); await p.click('[data-xoa-het]');
    await p.waitForFunction(() => document.querySelector('[data-bao-dl]').textContent.includes('Đã xóa'));
    dung((await soBanGhi(p)).length === 0, 'chưa xóa hết');
    await p.setInputFiles('[data-nhap]', fileXuat);
    await p.waitForFunction(() => document.querySelector('[data-bao-dl]').textContent.includes('thêm 5'));
    await p.setInputFiles('[data-nhap]', fileXuat);
    await p.waitForFunction(() => document.querySelector('[data-bao-dl]').textContent.includes('giữ nguyên 5'));
    dung((await soBanGhi(p)).length === 5, 'số bản ghi sau phục hồi sai');
    await p.setInputFiles('[data-nhap]', { name: 'xau.json', mimeType: 'application/json', buffer: Buffer.from('{"a":1}') });
    await p.waitForFunction(() => document.querySelector('[data-bao-dl]').textContent.includes('Không đọc được'));
    return 'xóa → 0; phục hồi → thêm 5; phục hồi lần 2 → giữ nguyên 5 (không trùng); file lạ bị từ chối';
  });
  await kiem('7b', 'File phục hồi chứa mã độc (XSS) không chạy được trên trang', async () => {
    const doc = '<img src=x onerror="window.__xss=1">';
    const goi = { dinh_dang: 'duc-nghiem-tri-thuc-hanh', schema_version: 1, ban_ghi: [{ id: '00000000-0000-4000-8000-000000000001', kind: 'journal', practice_id: 'PL-001', created_at: '2026-12-10T01:00:00.000Z', updated_at: '2026-12-10T01:00:00.000Z',
      data: { ngay: doc, chu_de: doc, phut: doc, nang_luong: doc, truoc: doc, sau: doc, ghi_chu: doc, hoan_thanh: doc } },
      { id: '00000000-0000-4000-8000-000000000002', kind: 'challenge', practice_id: 'PL-001', created_at: '2026-12-10T01:00:00.000Z', updated_at: '2026-12-10T01:00:00.000Z', data: { title: doc, total: doc, days: { 1: { ngay: doc, done_at: doc } }, completed_at: doc } }] };
    await p.setInputFiles('[data-nhap]', { name: 'doc.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(goi)) });
    await p.waitForFunction(() => document.querySelector('[data-bao-dl]').textContent.includes('Đã phục hồi'));
    for (const t of ['nhat-ky', 'tien-trinh', 'thu-thach']) { await p.click(`[data-pe-tab="${t}"]`); await p.waitForTimeout(400); }
    await vao(p, D + BAI); for (const t of ['nhat-ky', 'tien-trinh']) { await tab(p, t); await p.waitForTimeout(300); }
    const xss = await p.evaluate(() => window.__xss), anh = await p.$$eval('img[src="x"]', x => x.length);
    dung(!xss && anh === 0, `__xss=${xss}, img=${anh}`);
    await vao(p, D + SO_TAY); await p.click('[data-pe-tab="du-lieu"]');
    await p.evaluate(() => Promise.all(['00000000-0000-4000-8000-000000000001', '00000000-0000-4000-8000-000000000002'].map(id => PE.kho.boHan(id))));
    return 'nạp bản ghi có <img onerror> ở mọi ô, mở Nhật ký, Tiến trình, Thử thách: không chạy, không chèn thẻ';
  });
  await kiem('10a', 'Web hiện tại (máy chủ chưa bật): Tài khoản ghi rõ “chưa mở”, không giả vờ đăng ký', async () => {
    await p.click('[data-pe-tab="tai-khoan"]');
    const t = await p.textContent('#tai-khoan'); dung(t.includes('chưa mở') && !(await p.$('#tai-khoan form')), t.slice(0, 80));
    return '“Tài khoản thành viên đang được chuẩn bị, chưa mở.” — không có ô đăng ký';
  });
  await kiem('10b', 'Nhắc nhở: lưu cài đặt + file lịch .ics đúng chuẩn, mặc định tắt', async () => {
    await p.click('[data-pe-tab="nhac-nho"]');
    dung(!(await p.isChecked('#nhac-nho input[name=on]')), 'nhắc nhở không được bật sẵn');
    await p.check('#nhac-nho input[name=on]');
    await p.evaluate(() => ['MO', 'WE'].forEach(v => { document.querySelector(`#nhac-nho input[name=days][value=${v}]`).checked = true; }));
    await p.fill('#nhac-nho input[name=time]', '06:30'); await p.click('#nhac-nho button[type=submit]');
    await p.waitForFunction(() => document.querySelector('#nhac-nho .pe-bao').textContent.includes('Đã lưu'));
    const ics = fs.readFileSync(await taiVe(p, () => p.click('#nhac-nho [data-ics]')), 'utf8');
    dung(/RRULE:FREQ=WEEKLY;BYDAY=MO,WE/.test(ics) && /T063000/.test(ics) && /BEGIN:VALARM/.test(ics), ics);
    return 'mặc định tắt; lưu T2, T4 lúc 06:30; .ics có RRULE WEEKLY MO,WE + VALARM';
  });
  await ctx.close();

  // ===== 3, 4, 5, 7. Tài khoản + đồng bộ trên máy chủ giả lập =====
  const c1 = await b.newContext({ viewport: { width: 390, height: 844 }, acceptDownloads: true });
  const p1 = theo(await c1.newPage());
  await vao(p1, M + BAI);
  await lamTuDanhGia(p1, 'truoc'); await ghiNhatKy(p1, 10, 'Đi bộ quanh vườn'); await lamKienThuc(p1); await xongNgay(p1, 1, 'Ổn');
  const khach = await soBanGhi(p1);
  let ma;
  await kiem('3', 'Đăng ký tài khoản chuyển đúng dữ liệu khách (xem trước, xác nhận, đối chiếu)', async () => {
    await vao(p1, M + SO_TAY + '#tai-khoan');
    const f = p1.locator('[data-dk]');
    await f.locator('input[name=ten_dang_nhap]').fill('hoc.vien@example.com'); await f.locator('input[name=mat_khau]').fill('matkhau-an-toan');
    await f.locator('input[name=dong_y]').check(); await f.locator('button[type=submit]').click();
    ma = await (await p1.waitForSelector('.pe-ma')).textContent();
    const xem = await (await p1.waitForSelector('[data-chuyen]')).textContent();
    dung(/Nhật ký: 1/.test(xem) && /Tự đánh giá: 1/.test(xem) && /Kiến thức: 1/.test(xem) && /Thử thách: 1/.test(xem), 'danh sách xem trước sai: ' + xem);
    const truoc = (await mo.kho.all('SELECT COUNT(*) n FROM practice_journals'))[0].n;
    dung(truoc === 0, 'chưa xác nhận mà đã gửi dữ liệu');
    await p1.click('[data-xac-nhan]');
    await p1.waitForFunction(() => /Đã chuyển và kiểm tra/.test(document.querySelector('[data-bao-tk]').textContent));
    const t = await p1.textContent('[data-bao-tk]');
    dung(t.includes('4/4'), t);
    const r = await soBanGhi(p1);
    dung(r.length === 4 && r.every(x => x.o === 'user' && x.s === 'synced'), 'bản sao trên máy chưa đánh dấu đã đồng bộ');
    const g = await mo.kho.all('SELECT so_ban_ghi FROM guest_profiles'); dung(g.length === 1 && g[0].so_ban_ghi === 4, 'guest_profiles');
    return `xem trước 4 bản ghi → chờ xác nhận (máy chủ 0) → “${t.trim()}”; bản trên máy giữ lại, trạng thái synced; mã khôi phục ${ma.length} ký tự`;
  });
  const c2 = await b.newContext({ viewport: { width: 1280, height: 900 }, acceptDownloads: true });
  const p2 = theo(await c2.newPage());
  await kiem('4a', 'Đăng nhập thiết bị 2 và kéo dữ liệu về', async () => {
    await vao(p2, M + SO_TAY + '#tai-khoan');
    const f = p2.locator('[data-dn]');
    await f.locator('input[name=ten_dang_nhap]').fill('HOC.VIEN@example.com'); await f.locator('input[name=mat_khau]').fill('matkhau-an-toan'); await f.locator('button[type=submit]').click();
    await cho(p2, () => PE.kho.tatCa().then(d => d.length === 4), null, 15000);
    await p2.click('[data-pe-tab="nhat-ky"]');
    await p2.waitForFunction(() => document.querySelector('#nhat-ky').textContent.includes('Đi bộ quanh vườn'), null, { timeout: 5000 });
    return 'thiết bị 2 (1280px) nhận đủ 4 bản ghi, thấy nhật ký “Đi bộ quanh vườn”';
  });
  await kiem('4b', 'Sửa trên thiết bị 2 → thiết bị 1 nhận bản mới', async () => {
    await p2.click('#nhat-ky [data-sua]'); await p2.fill('#nhat-ky textarea[name=ghi_chu]', 'Sửa từ máy tính'); await p2.click('#nhat-ky form button[type=submit]');
    await p2.waitForFunction(() => document.querySelector('#nhat-ky').textContent.includes('Sửa từ máy tính'));
    for (let i = 0; i < 40 && !(await mo.kho.all("SELECT 1 FROM practice_journals WHERE data LIKE '%Sửa từ máy tính%'")).length; i++) await p2.waitForTimeout(250);
    await p1.evaluate(() => PE.dong.chay());
    await vao(p1, M + SO_TAY + '#nhat-ky');
    dung((await p1.textContent('#nhat-ky')).includes('Sửa từ máy tính'), 'thiết bị 1 chưa nhận');
    const lg = await mo.kho.all("SELECT viec FROM sync_logs"); dung(lg.some(x => x.viec === 'ghi_de'), 'bản cũ không được lưu vào sync_logs');
    return 'thiết bị 1 thấy “Sửa từ máy tính”; bản cũ lưu trong sync_logs (ghi_de)';
  });
  await kiem('4c', 'Mất mạng: lưu trên máy, có mạng lại tự gửi', async () => {
    await vao(p1, M + BAI);
    await c1.setOffline(true);
    await ghiNhatKy(p1, 5, 'Ghi lúc mất mạng');
    await p1.waitForTimeout(2500);
    const choGui = (await soBanGhi(p1)).filter(x => x.s === 'pending').length;
    dung(choGui === 1, 'phải có 1 bản ghi chờ, thấy ' + choGui);
    dung((await mo.kho.all('SELECT COUNT(*) n FROM practice_journals WHERE deleted_at IS NULL'))[0].n === 1, 'máy chủ nhận khi đang mất mạng?');
    await c1.setOffline(false);
    await cho(p1, () => PE.kho.tatCa().then(d => d.every(r => r.sync_status === 'synced')), null, 15000);
    const n = (await mo.kho.all('SELECT COUNT(*) n FROM practice_journals WHERE deleted_at IS NULL'))[0].n;
    if (n !== 2) console.log('DEBUG', JSON.stringify(await soBanGhi(p1)), JSON.stringify(await mo.kho.all('SELECT id,user_id,deleted_at,substr(data,1,80) d FROM practice_journals')), JSON.stringify(await p1.evaluate(() => localStorage.getItem('pe-cai-dat'))));
    dung(n === 2, 'máy chủ có ' + n);
    return 'mất mạng: 1 bản ghi pending, máy chủ chưa có; có mạng lại: tự gửi, máy chủ 2 nhật ký';
  });
  await kiem('5', 'Không phát sinh dữ liệu trùng (đồng bộ nhiều lần, gửi lại, phục hồi trùng)', async () => {
    for (let i = 0; i < 3; i++) { await p1.evaluate(() => PE.dong.chay()); await p2.evaluate(() => PE.dong.chay()); }
    await p1.evaluate(() => PE.kho.tatCa().then(d => Promise.all(d.map(r => { r.sync_status = 'pending'; return PE.kho.ghi(r); })))); // ép gửi lại tất cả
    await p1.evaluate(() => PE.dong.chay());
    const dem = {}; for (const bg of ['practice_journals', 'practice_sessions', 'assessment_results', 'quiz_attempts', 'challenge_participants']) dem[bg] = (await mo.kho.all(`SELECT COUNT(*) n, COUNT(DISTINCT id) d FROM ${bg}`))[0];
    dung(Object.values(dem).every(x => x.n === x.d), 'có id trùng');
    dung(dem.practice_journals.n === 2 && dem.assessment_results.n === 1 && dem.quiz_attempts.n === 1 && dem.challenge_participants.n === 1, JSON.stringify(dem));
    const l1 = (await soBanGhi(p1)).length, l2 = (await soBanGhi(p2)).length;
    dung(l1 === 5 && l2 === 5, `máy 1: ${l1}, máy 2: ${l2}`);
    return `sau 6 lần đồng bộ + ép gửi lại toàn bộ: máy chủ ${JSON.stringify(Object.fromEntries(Object.entries(dem).map(([k, v]) => [k, v.n])))}, mỗi thiết bị 5 bản ghi`;
  });
  await kiem('4d', 'Xóa trên thiết bị 1 → thiết bị 2 cũng mất bản ghi đó', async () => {
    await vao(p1, M + SO_TAY + '#nhat-ky');
    const li = p1.locator('#nhat-ky .pe-nk', { hasText: 'Ghi lúc mất mạng' });
    await li.locator('[data-xoa]').click(); await li.locator('[data-xoa]').click();
    await cho(p1, () => PE.kho.tatCa().then(d => d.every(r => r.sync_status === 'synced') && d.some(r => r.deleted_at)), null, 8000);
    await p2.evaluate(() => PE.dong.chay()); await vao(p2, M + SO_TAY + '#nhat-ky');
    dung(!(await p2.textContent('#nhat-ky')).includes('Ghi lúc mất mạng'), 'thiết bị 2 vẫn còn');
    const r = (await mo.kho.all("SELECT data FROM practice_journals WHERE deleted_at IS NOT NULL"))[0];
    dung(r && !r.data.includes('mất mạng'), 'máy chủ còn giữ nội dung bản đã xóa');
    return 'thiết bị 2 không còn bản ghi; máy chủ chỉ giữ dấu xóa, nội dung đã dọn';
  });
  const c3 = await b.newContext({ viewport: { width: 390, height: 844 } });
  const p3 = theo(await c3.newPage());
  await kiem('7', 'Bảo mật và riêng tư: người khác không đọc được dữ liệu, không có mật khẩu gốc, cookie an toàn', async () => {
    await vao(p3, M + SO_TAY + '#tai-khoan');
    const f = p3.locator('[data-dk]');
    await f.locator('input[name=ten_dang_nhap]').fill('0905123456'); await f.locator('input[name=mat_khau]').fill('khac-nguoi-1'); await f.locator('input[name=dong_y]').check(); await f.locator('button[type=submit]').click();
    await p3.waitForSelector('.pe-ma');
    const x = await p3.evaluate(() => fetch('/api/thuc-hanh/xuat', { credentials: 'same-origin' }).then(r => r.json()));
    dung(x.ban_ghi.length === 0, 'đọc được dữ liệu người khác');
    const id = (await soBanGhi(p1))[0].id;
    const chiem = await p3.evaluate((id) => fetch('/api/thuc-hanh/dong-bo', { method: 'POST', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify({ ban_ghi: [{ id, kind: 'journal', practice_id: 'PL-001', data: { x: 1 }, created_at: new Date().toISOString(), updated_at: '2099-01-01T00:00:00.000Z' }] }) }).then(r => r.json()), id);
    dung(chiem.ket_qua[0].tt === 'tu_choi', 'ghi đè được bản ghi người khác');
    const ck = (await c3.cookies()).find(c => c.name === 'pe_tk');
    dung(ck.httpOnly && ck.secure && ck.sameSite === 'Strict' && ck.path === '/api/thuc-hanh', JSON.stringify(ck));
    dung(!(await p3.evaluate(() => document.cookie)).includes('pe_tk'), 'JS đọc được cookie');
    const khongXpe = await p3.evaluate(() => fetch('/api/thuc-hanh/xoa-du-lieu', { method: 'POST', body: '{"xac_nhan":"XOA"}' }).then(r => r.status));
    dung(khongXpe === 403, 'thiếu x-pe vẫn được ' + khongXpe);
    const u = JSON.stringify(await mo.kho.all('SELECT * FROM users'));
    dung(!u.includes('matkhau-an-toan') && !u.includes('khac-nguoi-1'), 'lộ mật khẩu');
    const ls = await p1.evaluate(() => localStorage.getItem('pe-cai-dat'));
    dung(!/matkhau|mat_khau/.test(ls), 'localStorage có mật khẩu');
    return 'người thứ 2 xuất ra 0 bản ghi, ghi đè bị từ chối; cookie HttpOnly+Secure+SameSite=Strict, JS không đọc được; thiếu x-pe → 403; CSDL chỉ có bản băm';
  });
  await kiem('6c', 'Thành viên: tải dữ liệu từ máy chủ, xóa dữ liệu máy chủ, xóa tài khoản', async () => {
    await vao(p1, M + SO_TAY + '#tai-khoan');
    const f = await taiVe(p1, () => p1.click('[data-xuat-mc]')); const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    dung(j.ban_ghi.length === 4, 'xuất máy chủ ' + j.ban_ghi.length);
    await p1.click('[data-xoa-tk]'); await p1.click('[data-xoa-tk]');
    await p1.waitForSelector('[data-dk]');
    const n = (await mo.kho.all("SELECT COUNT(*) n FROM users WHERE ten_dang_nhap='hoc.vien@example.com'"))[0].n;
    const nk = (await mo.kho.all('SELECT COUNT(*) n FROM practice_journals'))[0].n;
    dung(n === 0 && nk === 0, `users ${n}, journals ${nk}`);
    dung((await soBanGhi(p1)).length === 4, 'xóa tài khoản không được xóa bản trên máy');
    return `xuất máy chủ ${j.ban_ghi.length} bản ghi; xóa tài khoản → máy chủ 0 tài khoản, 0 nhật ký; bản trên máy vẫn còn`;
  });

  // ===== 8, 9. Dùng chung engine; quản trị thêm bài mới không sửa mã giao diện =====
  const tam = fs.mkdtempSync(path.join(os.tmpdir(), 'pe-bai-'));
  let con;
  await kiem('9', 'Quản trị soạn bài mới PL-002 trên trang Soạn bài → file JSON → build → trang mới chạy', async () => {
    const c = await b.newContext({ acceptDownloads: true }); const q = theo(await c.newPage());
    await q.goto(M + '/quan-tri/bai-thuc-hanh/'); await q.waitForSelector('[data-pe-soan] form');
    await q.fill('input[name=id]', 'PL-002'); await q.fill('input[name=slug]', 'tho-cham-mot-phut'); await q.fill('input[name=title]', 'Thở chậm một phút (bài thử)');
    for (const t of ['assessment', 'quiz', 'challenge']) await q.uncheck(`input[name=tool_${t}]`);
    const f = await taiVe(q, () => q.click('.pe-soan button[type=submit]'));
    await c.close();
    const bai = JSON.parse(fs.readFileSync(f, 'utf8'));
    dung(bai.id === 'PL-002' && !bai.tools.quiz && bai.tools.timer, 'JSON sai');
    fs.mkdirSync(path.join(tam, 'nd')); fs.copyFileSync(path.join(KHO, 'noi-dung/thuc-hanh/TH-001.json'), path.join(tam, 'nd/TH-001.json')); fs.copyFileSync(f, path.join(tam, 'nd/PL-002.json'));
    fs.cpSync(path.join(KHO, 'site'), path.join(tam, 'site'), { recursive: true });
    execFileSync('python3', ['build.py'], { cwd: KHO, env: { ...process.env, NQN_PE_DIR: path.join(tam, 'nd'), NQN_SITE: path.join(tam, 'site') }, stdio: 'ignore' });
    dung(fs.existsSync(path.join(tam, 'site/thuc-hanh/bai-thuc-hanh/tho-cham-mot-phut/index.html')), 'không sinh trang');
    con = spawn(process.execPath, ['--no-warnings', path.join(KHO, 'kiem-thu/thuc-hanh/may-chu-gia.mjs'), '8792'], { env: { ...process.env, PE_SITE: path.join(tam, 'site') }, stdio: 'ignore' });
    await new Promise(r => setTimeout(r, 900));
    return 'trang Soạn bài tạo PL-002.json (tắt 3 công cụ); chỉ thêm file vào noi-dung/thuc-hanh/ + build.py → trang /thuc-hanh/bai-thuc-hanh/tho-cham-mot-phut/';
  });
  await kiem('8', 'Hai bài dùng chung một Practice Engine, mỗi bài chỉ hiện công cụ được bật', async () => {
    const c = await b.newContext(); const q = theo(await c.newPage());
    await vao(q, 'http://localhost:8792/thuc-hanh/bai-thuc-hanh/tho-cham-mot-phut/');
    const tabs2 = await q.$$eval('[data-pe-tab]', x => x.map(y => y.getAttribute('data-pe-tab')));
    const js2 = await q.$$eval('script[src]', x => x.map(y => y.getAttribute('src')).filter(s => s.includes('thuc-hanh')));
    await vao(q, 'http://localhost:8792/thuc-hanh/bai-thuc-hanh/van-dong-deu-dan-moi-ngay/');
    const tabs1 = await q.$$eval('[data-pe-tab]', x => x.map(y => y.getAttribute('data-pe-tab')));
    const js1 = await q.$$eval('script[src]', x => x.map(y => y.getAttribute('src')).filter(s => s.includes('thuc-hanh')));
    dung(JSON.stringify(js1) === JSON.stringify(js2) && js1.length === 1, 'không cùng engine');
    dung(tabs1.length === 8 && JSON.stringify(tabs2) === JSON.stringify(['gioi-thieu', 'huong-dan', 'dong-ho', 'nhat-ky', 'tien-trinh']), tabs2.join(','));
    await vao(q, 'http://localhost:8792/thuc-hanh/bai-thuc-hanh/tho-cham-mot-phut/');
    await ghiNhatKy(q, 1, 'Bài thử');
    const r = await q.evaluate(() => PE.docLoai('journal').then(d => d[0].practice_id));
    dung(r === 'PL-002', 'ghi sai bài');
    await vao(q, 'http://localhost:8792/thuc-hanh/bai-thuc-hanh/');
    dung(await q.locator('.pe-bai-the').count() === 2, 'trang danh sách không có 2 bài');
    await c.close();
    return `cả hai bài chỉ nạp ${js1[0]}; PL-001: 8 phần; PL-002: ${tabs2.join(', ')}; nhật ký PL-002 gắn đúng practice_id`;
  });

  // ===== 16, 17. Giao diện điện thoại và máy tính =====
  await kiem('16-17', 'Giao diện 390px và 1280px không tràn ngang, không lỗi JS', async () => {
    const ds = [];
    for (const [w, h] of [[390, 844], [1280, 900]]) {
      const c = await b.newContext({ viewport: { width: w, height: h } }); const q = theo(await c.newPage());
      for (const [ten, u] of [['danh-sach', '/thuc-hanh/bai-thuc-hanh/'], ['bai', BAI], ['so-tay', SO_TAY], ['soan', '/quan-tri/bai-thuc-hanh/']]) {
        await q.goto(D + u); await q.waitForTimeout(400);
        const t = await tran(q); dung(t <= 1, `${ten} ${w}px tràn ${t}px`);
        await q.screenshot({ path: `${ANH}/${ten}-${w}.png`, fullPage: ten !== 'soan' });
        ds.push(`${ten}@${w}`);
      }
      await vao(q, D + BAI);
      for (const t of ['tu-danh-gia', 'huong-dan', 'dong-ho', 'thu-thach', 'kien-thuc', 'nhat-ky', 'tien-trinh']) { await tab(q, t); const tr = await tran(q); dung(tr <= 1, `tab ${t} ${w}px tràn`); await q.screenshot({ path: `${ANH}/bai-${t}-${w}.png` }); }
      const nut = await q.$$eval('#dong-ho .pe-nut, #dong-ho .pe-dh__chon button', x => Math.min(...x.filter(y => y.offsetParent).map(y => y.getBoundingClientRect().height)));
      dung(nut >= 44, 'nút nhỏ hơn 44px: ' + nut);
      await c.close();
    }
    dung(loiJs.length === 0, 'lỗi JS: ' + loiJs.join(' | '));
    return `${ds.length} trang × 2 khổ + 7 tab, không tràn ngang; nút đồng hồ ≥ 44px; 0 lỗi JavaScript trong toàn bộ kiểm thử`;
  });

  await b.close(); if (con) con.kill(); dong.sv.close(); mo.sv.close();
  fs.writeFileSync(path.join(KHO, 'kiem-thu/thuc-hanh/ket-qua-e2e.json'), JSON.stringify({ chay_luc: new Date().toISOString(), ket_qua: KQ }, null, 1) + '\n');
  const sai = KQ.filter(x => x.ket_qua === 'FAIL').length;
  console.log(`\nTỔNG: ${KQ.length - sai} PASS, ${sai} FAIL`);
  process.exit(sai ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
