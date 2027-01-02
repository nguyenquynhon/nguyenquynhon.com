// App Sức khỏe tự thân · vai trò và tài liệu chuyên sâu (Thầy Nhơn giao 02/01/2027).
// Thành viên cộng đồng vào ngay, không thấy tài liệu. Vai trò chuyên môn chờ Thầy Nhơn duyệt; duyệt rồi chỉ mở được phần nền chung và nhóm của mình.
// 'gv' (giảng viên) chỉ Admin cấp: xem mọi nhóm, cả bài chưa mở. Quyền kiểm ở đây, mỗi lần mở bài; trình duyệt không tự mở được.
// KHO MÃ NGUỒN LÀ CÔNG KHAI: không đưa nội dung bài học vào kho. Bài nằm trong bảng app_tai_lieu, soạn ở /quan-tri/#app.
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').slice(0, n).trim();

export const VAI = ['cong-dong', 'ytl', 'tn', 'yhct'], NHOM = ['chung', 'ytl', 'tn', 'yhct'];
// Khung các phần học: bản đề xuất, chờ Thầy Nhơn duyệt. Chỉ thêm phần vào cuối, đừng đổi thứ tự khi đã có bài (bài nhớ số thứ tự phần).
export const KHUNG = {
  chung: ['Đạo đức và giới hạn nghề', 'An toàn, khi nào mời đi khám', 'Hỏi thăm và quan sát trước khi chăm sóc', 'Ghi chép và giữ kín thông tin'],
  ytl: ['Giải phẫu chức năng', 'Quan sát tư thế và vận động', 'Yoga cho cổ, vai, gáy', 'Yoga cho lưng và hông', 'Yoga cho gối và các khớp', 'Hơi thở và thư giãn', 'Y học cổ truyền trong Yoga', 'Soạn lộ trình cho một người và cả lớp'],
  tn: ['Nguyên lý chăm sóc tự nhiên', 'Ăn uống lành mạnh', 'Vận động và nghỉ ngơi', 'Hơi thở và thư giãn', 'Hiểu tạng thể mỗi người', 'Chăm sóc tại nhà', 'Đồng hành thay đổi thói quen'],
  yhct: ['Âm dương, ngũ hành', 'Tạng phủ và kinh lạc', 'Nhận diện thể trạng', 'Kỹ thuật xoa bóp', 'Huyệt thường dùng và cách ấn', 'Chăm sóc theo từng vùng', 'Dưỡng sinh hằng ngày', 'Một buổi chăm sóc trọn vẹn'],
};
const DAT = 80;  // phần trăm câu đúng để ghi là đạt

// Trắc nghiệm viết bằng chữ thường: dòng đầu là câu hỏi, "- " là đáp án, "* " là đáp án đúng, "> " là lời giải thích; cách một dòng trống là câu mới
export function docTN(s) {
  const ra = [];
  for (const k of String(s || '').replace(/\r/g, '').split(/\n\s*\n/)) {
    const c = { h: '', ds: [], d: -1, vi: '' };
    for (const x of k.split('\n').map((z) => z.trim()).filter(Boolean)) {
      if (/^[-*]\s/.test(x)) { if (x[0] === '*') c.d = c.d < 0 ? c.ds.length : -2; c.ds.push(x.slice(1).trim()); } else if (x[0] === '>') c.vi += (c.vi ? ' ' : '') + x.slice(1).trim(); else c.h += (c.h ? ' ' : '') + x;
    }
    if (c.h || c.ds.length) ra.push(c);
  }
  return ra;
}
export const saiTN = (cau) => { if (!cau.length) return 'Chưa có câu hỏi nào.'; const i = cau.findIndex((c) => !c.h || c.ds.length < 2 || c.d < 0); return i < 0 ? '' : `Câu ${i + 1} cần có câu hỏi, từ hai đáp án, và đúng một đáp án bắt đầu bằng dấu *.`; };

export const vaiCua = async (kho, uid) => (await kho.all('SELECT vai AS v, tt FROM app_vai_tro WHERE user_id=?', uid));
// Người dùng tự chọn: cộng đồng thì ghi luôn, chuyên môn thì chờ duyệt. Đã duyệt thì giữ nguyên.
export async function xinVai(kho, uid, x) {
  if (!x || !VAI.includes(x.vai)) return;
  const cu = (await kho.all('SELECT tt FROM app_vai_tro WHERE user_id=? AND vai=?', uid, x.vai))[0]; if (cu && ['cho', 'duyet'].includes(cu.tt)) return;
  await kho.run('INSERT INTO app_vai_tro(user_id,vai,tt,hoc,xin_luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,vai) DO UPDATE SET tt=excluded.tt, hoc=excluded.hoc, xin_luc=excluded.xin_luc, duyet_luc=NULL, duyet_boi=NULL', uid, x.vai, x.vai === 'cong-dong' ? 'duyet' : 'cho', chu(x.hoc, 160), Date.now());
}
async function quyen(kho, uid) {
  const d = (await vaiCua(kho, uid)).filter((x) => x.tt === 'duyet').map((x) => x.v), gv = d.includes('gv'), n = gv ? NHOM.slice(1) : d.filter((v) => v !== 'cong-dong' && NHOM.includes(v));
  return { gv, nhom: n.length ? ['chung', ...n] : [] };
}
export async function chuyenSau(kho, u, viec, t) {
  const q = await quyen(kho, u.id);
  if (!q.nhom.length) return loi('Phần này dành cho vai trò chuyên môn đã được Thầy Nhơn duyệt.', 403);
  if (viec === 'hoc') {
    const ds = (await kho.all('SELECT id,nhom,phan,loai,ten,mo FROM app_tai_lieu ORDER BY nhom,phan,thu_tu,updated_at')).filter((b) => q.nhom.includes(b.nhom) && (b.mo || q.gv));
    return json({ gv: q.gv, nhom: q.nhom.map((n) => ({ n, phan: KHUNG[n].map((ten, i) => ({ ten, bai: ds.filter((b) => b.nhom === n && b.phan === i).map(({ id, loai, ten, mo }) => ({ id, loai, ten, mo })) })).filter((p) => q.gv || p.bai.length) })),
      xong: Object.fromEntries((await kho.all('SELECT bai,diem,tong FROM app_hoc WHERE user_id=?', u.id)).map((r) => [r.bai, r.tong ? [r.diem, r.tong] : 1])) });
  }
  const b = (await kho.all('SELECT * FROM app_tai_lieu WHERE id=?', String(t.id || '')))[0];
  if (!b || !q.nhom.includes(b.nhom) || !(b.mo || q.gv)) return loi('Không tìm thấy bài này, hoặc bạn chưa có quyền xem.', 404);
  const cau = b.loai === 'tn' ? docTN(b.noi_dung) : null, ghi = (d, n) => kho.run('INSERT INTO app_hoc(user_id,bai,diem,tong,luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,bai) DO UPDATE SET diem=MAX(excluded.diem,COALESCE(app_hoc.diem,0)), tong=excluded.tong, luc=excluded.luc', u.id, b.id, d, n, Date.now());
  if (viec === 'hoc-bai') return json({ id: b.id, nhom: b.nhom, loai: b.loai, ten: b.ten, phan: KHUNG[b.nhom][b.phan], ...(cau ? { cau: cau.map((c) => ({ h: c.h, ds: c.ds })) } : { noi_dung: b.noi_dung }) });
  if (viec === 'hoc-xong' && !cau) { await ghi(null, null); return json({ ok: true }); }
  if (viec === 'hoc-cham' && cau) {
    const tl = Array.isArray(t.tl) ? t.tl : [], dung = cau.filter((c, i) => tl[i] === c.d).length;
    await ghi(dung, cau.length); return json({ dung, tong: cau.length, dat: dung * 100 >= DAT * cau.length, cau: cau.map((c) => ({ d: c.d, vi: c.vi })) });
  }
  return loi('Không có chức năng này.', 404);
}
// Quản trị (chỉ Admin, đã kiểm ở thuc-hanh.js)
export async function qtChuyenSau(kho, viec, phuong, t, ai) {
  if (viec === 'vai-tro' && phuong === 'POST') {
    if (![...VAI, 'gv'].includes(t.vai) || !['duyet', 'tu-choi', 'ngung'].includes(t.tt)) return loi('Dữ liệu chưa đúng.');
    if (!(await kho.all('SELECT 1 FROM users WHERE id=?', String(t.uid || ''))).length) return loi('Không tìm thấy người này.', 404);
    await kho.run('INSERT INTO app_vai_tro(user_id,vai,tt,hoc,xin_luc,duyet_luc,duyet_boi) VALUES(?,?,?,?,?,?,?) ON CONFLICT(user_id,vai) DO UPDATE SET tt=excluded.tt, duyet_luc=excluded.duyet_luc, duyet_boi=excluded.duyet_boi', t.uid, t.vai, t.tt, '', Date.now(), Date.now(), ai);
    return json({ ok: true });
  }
  if (viec === 'tai-lieu' && phuong === 'GET') return json({ khung: KHUNG, ds: await kho.all('SELECT * FROM app_tai_lieu ORDER BY nhom,phan,thu_tu,updated_at') });
  if (viec === 'tai-lieu' && phuong === 'POST') {
    const b = { nhom: t.nhom, phan: +t.phan, loai: t.loai, ten: chu(t.ten, 120), nd: chu(t.noi_dung, 60000), tt: Math.max(0, Math.min(999, Math.floor(+t.thu_tu) || 0)) };
    if (!NHOM.includes(b.nhom) || !KHUNG[b.nhom][b.phan] || !['bai', 'tn'].includes(b.loai)) return loi('Xin chọn nhóm, phần và loại bài.');
    if (!b.ten || !b.nd) return loi('Xin ghi tên bài và nội dung.');
    const sai = b.loai === 'tn' ? saiTN(docTN(b.nd)) : ''; if (sai) return loi(sai);
    const id = t.id && (await kho.all('SELECT 1 FROM app_tai_lieu WHERE id=?', String(t.id))).length ? String(t.id) : crypto.randomUUID();
    await kho.run('INSERT INTO app_tai_lieu(id,nhom,phan,loai,ten,noi_dung,thu_tu,mo,updated_at) VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET nhom=excluded.nhom, phan=excluded.phan, loai=excluded.loai, ten=excluded.ten, noi_dung=excluded.noi_dung, thu_tu=excluded.thu_tu, mo=excluded.mo, updated_at=excluded.updated_at', id, b.nhom, b.phan, b.loai, b.ten, b.nd, b.tt, t.mo ? 1 : 0, Date.now());
    return json({ ok: true, id });
  }
  if (viec === 'tai-lieu-xoa' && phuong === 'POST') { await kho.run('DELETE FROM app_hoc WHERE bai=?', String(t.id || '')); await kho.run('DELETE FROM app_tai_lieu WHERE id=?', String(t.id || '')); return json({ ok: true }); }
  return null;
}
