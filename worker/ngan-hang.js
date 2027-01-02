// Ngân hàng đề của Học viện (Thầy Nhơn giao 02/01/2027). Lần này dùng cho Ôn tập Xoa bóp Bấm huyệt; ngân hàng khác chỉ cần nhập thêm tệp, không viết lại mã.
// KHO MÃ NGUỒN CÔNG KHAI: câu hỏi, đáp án, giải thích KHÔNG nằm trong kho. Admin nhập tệp ở /quan-tri/ngan-hang/, dữ liệu ở Durable Object ThucHanh.
// Nguyên tắc:
//  - Nhập tệp không bao giờ tự duyệt câu nào. Câu chỉ tới học viên khi Admin duyệt từng câu VÀ bấm mở ngân hàng.
//  - Câu đã lưu thì bất biến: sửa là thêm phiên bản mới (pb), phải duyệt lại. Lượt làm giữ phiên bản câu lúc bắt đầu.
//  - Chấm bằng mã đáp án (option id), không bằng A/B/C/D. Máy chủ chấm, trình duyệt không gửi điểm.
//  - Chưa trả lời thì không trả đáp án, giải thích. Bài thi thì chỉ trả kết quả sau khi nộp. Ghi chú biên tập chỉ Admin thấy.
// Tệp này không import gì để gói được vào bản xem thử (kiem-thu/ngan-hang/dong-goi.mjs).
export const NGAN_HANG_SQL = `
CREATE TABLE IF NOT EXISTS nh_bo (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  nhom TEXT NOT NULL DEFAULT 'yhct',
  mo INTEGER NOT NULL DEFAULT 0,
  thi INTEGER NOT NULL DEFAULT 0,
  xem_lai INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS nh_cau (
  bo TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  hien_tai INTEGER NOT NULL DEFAULT 1,
  data TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'cho',
  on_tap INTEGER NOT NULL DEFAULT 0,
  thi INTEGER NOT NULL DEFAULT 0,
  ghi TEXT NOT NULL DEFAULT '',
  duyet_boi TEXT,
  duyet_luc INTEGER,
  tao_boi TEXT,
  tao_luc INTEGER NOT NULL,
  PRIMARY KEY (bo, ma, pb)
);
CREATE INDEX IF NOT EXISTS idx_nh_cau_ht ON nh_cau(bo, hien_tai);
CREATE TABLE IF NOT EXISTS nh_log (
  id INTEGER PRIMARY KEY,
  bo TEXT NOT NULL,
  ma TEXT NOT NULL DEFAULT '',
  pb INTEGER,
  viec TEXT NOT NULL,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_nh_log_bo ON nh_log(bo, id);
CREATE TABLE IF NOT EXISTS nh_luot (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bo TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  che_do TEXT NOT NULL,
  cau TEXT NOT NULL,
  trang INTEGER NOT NULL DEFAULT 1,
  tt TEXT NOT NULL DEFAULT 'dang',
  tong INTEGER NOT NULL,
  dung INTEGER NOT NULL DEFAULT 0,
  ket TEXT,
  bat_dau INTEGER NOT NULL,
  xong_luc INTEGER
);
CREATE INDEX IF NOT EXISTS idx_nh_luot_user ON nh_luot(user_id, bo, bat_dau);
CREATE TABLE IF NOT EXISTS nh_tra_loi (
  luot TEXT NOT NULL REFERENCES nh_luot(id) ON DELETE CASCADE,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  chon TEXT NOT NULL,
  dung INTEGER NOT NULL,
  luc INTEGER NOT NULL,
  PRIMARY KEY (luot, ma)
);
`;
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400, them = {}) => json({ loi: m, ...them }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').slice(0, n).trim();
const ds = (v) => (Array.isArray(v) ? v : []);
const RE_ID = /^[A-Za-z0-9-]{1,60}$/, RE_UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const LUOT_MOI_NGAY = 60, CHE_DO = { on: 'practice', 'danh-gia': 'self_assessment', thi: 'formal_exam' };

// ---- ngẫu nhiên (bộ sinh số của máy chủ, không lệch) ----
function soNgau(n) { const t = new Uint32Array(1), tran = Math.floor(2 ** 32 / n) * n; do crypto.getRandomValues(t); while (t[0] >= tran); return t[0] % n; }
export function xao(a, r = soNgau) { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = r(i + 1); [b[i], b[j]] = [b[j], b[i]]; } return b; }
// Chọn không hoàn lại. Lượt ngắn: mỗi chủ đề ít nhất một câu, còn lại chia theo tỷ lệ, và tránh hai câu cùng nhóm gần nghĩa khi còn câu khác.
export function chonCau(kho, so, r = soNgau) {
  if (so >= kho.length) return xao(kho, r);
  const nhom = new Map(); for (const c of xao(kho, r)) { if (!nhom.has(c.category_id)) nhom.set(c.category_id, []); nhom.get(c.category_id).push(c); }
  const ten = xao([...nhom.keys()], r), han = new Map(ten.map((k) => [k, 0])); let con = so;
  for (const k of ten) if (con > 0) { han.set(k, 1); con--; }
  const phan = ten.map((k) => ({ k, x: Math.max(0, (nhom.get(k).length / kho.length) * so - han.get(k)) })), tong = phan.reduce((n, p) => n + p.x, 0) || 1, cho = con;
  for (const p of phan) { const d = Math.min(Math.floor((p.x / tong) * cho), nhom.get(p.k).length - han.get(p.k), con); han.set(p.k, han.get(p.k) + d); con -= d; p.du = (p.x / tong) * cho - d; }
  for (const p of phan.sort((a, b) => b.du - a.du)) if (con > 0 && han.get(p.k) < nhom.get(p.k).length) { han.set(p.k, han.get(p.k) + 1); con--; }
  const ra = [], co = new Set(), gan = new Set(), lay = (c) => { ra.push(c); co.add(c.id); for (const g of c.related_group_ids) gan.add(g); }, rieng = (c) => !c.related_group_ids.some((g) => gan.has(g));
  for (const k of ten) { let n = han.get(k); for (const c of nhom.get(k)) if (n > 0 && rieng(c)) { lay(c); n--; } }
  for (const de of [true, false]) for (const c of xao(kho, r)) if (ra.length < so && !co.has(c.id) && (!de || rieng(c))) lay(c);
  return xao(ra, r);
}

// ---- kiểm tệp và chuẩn hóa câu ----
const sachCau = (c) => ({
  id: chu(c.id, 60), original_number: +c.original_number || 0, source_page: +c.source_page || 0, category_id: chu(c.category_id, 20), stem: chu(c.stem, 600),
  options: ds(c.options).map((o) => ({ id: chu(o && o.id, 60), text: chu(o && o.text, 400) })), correct_option_id: chu(c.correct_option_id, 60), original_answer_letter: chu(c.original_answer_letter, 2),
  explanation: chu(c.explanation, 1500), points: c.points === undefined ? 1 : +c.points, safety_critical: !!c.safety_critical, related_group_ids: ds(c.related_group_ids).map((x) => chu(x, 20)), source_ids: ds(c.source_ids).map((x) => chu(x, 30)), editorial_note: chu(c.editorial_note, 1000) });
export function saiCau(c, chuDe, nguon) {
  if (!RE_ID.test(c.id)) return 'mã câu không hợp lệ';
  if (!c.stem) return 'thiếu câu hỏi';
  if (c.options.length !== 4) return 'cần đúng 4 lựa chọn';
  if (c.options.some((o) => !RE_ID.test(o.id) || !o.text)) return 'lựa chọn thiếu mã hoặc thiếu chữ';
  if (new Set(c.options.map((o) => o.id)).size !== 4) return 'mã lựa chọn bị trùng';
  if (new Set(c.options.map((o) => o.text.toLowerCase())).size !== 4) return 'hai lựa chọn giống nhau';
  if (!c.options.some((o) => o.id === c.correct_option_id)) return 'đáp án đúng không nằm trong các lựa chọn';
  if (!c.explanation) return 'thiếu giải thích';
  if (!chuDe.has(c.category_id)) return 'chủ đề không có trong tệp';
  if (c.points !== 1) return 'mỗi câu tính 1 điểm';
  if (c.source_ids.some((x) => !nguon.has(x))) return 'nguồn không có trong tệp';
  return '';
}
export function docTep(t) {
  if (!t || typeof t !== 'object' || !Array.isArray(t.questions)) return { sai: ['Tệp không đúng dạng ngân hàng câu hỏi.'] };
  const sai = [], ma = chu(t.bank_id, 60), cd = ds(t.categories).map((c) => ({ id: chu(c.id, 20), name: chu(c.name, 120) })), nguon = Object.fromEntries(Object.entries(t.sources || {}).slice(0, 60).map(([k, v]) => [chu(k, 30), { title: chu(v && v.title, 200), url: /^https:\/\//.test((v && v.url) || '') ? chu(v.url, 400) : '' }]));
  if (!RE_ID.test(ma)) sai.push('Thiếu mã ngân hàng.');
  if (!chu(t.title, 160)) sai.push('Thiếu tên ngân hàng.');
  if (!cd.length) sai.push('Thiếu danh sách chủ đề.');
  const cau = t.questions.slice(0, 2000).map(sachCau), co = new Set(), chuDe = new Set(cd.map((c) => c.id)), nk = new Set(Object.keys(nguon));
  cau.forEach((c, i) => { const s = saiCau(c, chuDe, nk) || (co.has(c.id) ? 'mã câu bị trùng' : ''); co.add(c.id); if (s) sai.push(`${c.id || 'Câu thứ ' + (i + 1)}: ${s}.`); });
  if (t.total !== undefined && +t.total !== cau.length) sai.push(`Tệp ghi ${t.total} câu nhưng có ${cau.length} câu.`);
  for (const c of ds(t.categories)) { const n = cau.filter((x) => x.category_id === c.id).length; if (c.count !== undefined && +c.count !== n) sai.push(`Chủ đề ${c.name}: tệp ghi ${c.count} câu nhưng có ${n} câu.`); }
  const nhac = Object.fromEntries(Object.entries(t.review_flags || {}).filter(([k]) => co.has(k)).map(([k, v]) => [k, chu(v, 600)]));
  return { sai, ma, ten: chu(t.title, 160), phien_ban: chu(t.version, 40), cau, data: { categories: cd, sources: nguon, config: cauHinh(t.config), nhac }, trong_tep: t.questions.filter((q) => q.approved_for_practice || q.approved_for_exam).length };
}
function cauHinh(c = {}) {
  const co = (x, md) => { const s = [...new Set(ds(x && x.sizes).map(Number).filter((n) => Number.isInteger(n) && n > 0 && n <= 500))]; return { sizes: s.length ? s : md, default_size: s.includes(+(x && x.default_size)) ? +x.default_size : (s[0] || md[0]) }; }, f = c.formal_exam || {}, pt = (v) => (v > 0 && v <= 100 ? +v : 80);
  return { practice: co(c.practice, [10, 20, 50, 100]), self_assessment: co(c.self_assessment, [20, 50, 100]), formal_exam: { default_size: f.default_size > 0 ? Math.min(500, Math.floor(f.default_size)) : 50, pass: pt(f.score_pass_percent_proposed), safety_pass: pt(f.safety_pass_percent_proposed) } };
}
export async function dauCau(c) { const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(JSON.stringify(sachCau(c))))); return [...h.slice(0, 8)].map((x) => x.toString(16).padStart(2, '0')).join(''); }

// ---- đọc kho ----
const layBo = async (kho, ma) => { const r = (await kho.all('SELECT * FROM nh_bo WHERE ma=?', String(ma || '')))[0]; return r ? { ...r, data: JSON.parse(r.data) } : null; };
const raCau = (r) => ({ ...JSON.parse(r.data), pb: r.pb });
const khoCau = async (kho, bo, cot) => (await kho.all(`SELECT pb,data FROM nh_cau WHERE bo=? AND hien_tai=1 AND tt='duyet' AND ${cot === 'thi' ? 'thi' : 'on_tap'}=1 ORDER BY ma`, bo)).map(raCau);
const ghiLog = (kho, bo, ma, pb, viec, ghi, ai) => kho.run('INSERT INTO nh_log(bo,ma,pb,viec,ghi,boi,luc) VALUES(?,?,?,?,?,?,?)', bo, ma, pb, viec, chu(ghi, 600), ai, Date.now());

// ================= HỌC VIÊN =================
// vai: danh sách vai trò của người này, lấy từ vaiCua() của chuyen-sau.js. Giảng viên (gv) vào được mọi ngân hàng đã mở.
const coQuyen = (bo, vai) => { const d = ds(vai).filter((x) => x.tt === 'duyet' && (x.v === bo.nhom || x.v === 'gv')); return { ok: d.some((x) => !x.han || x.han > Date.now()), het: d.length > 0 }; };

export async function onTap(kho, u, viec, phuong, t, vai) {
  if (phuong !== 'POST') return loi('Không có chức năng này.', 404);
  const luot = ['luot', 'tra-loi', 'xong'].includes(viec) ? (await kho.all('SELECT * FROM nh_luot WHERE id=? AND user_id=?', String(t.id || ''), u.id))[0] : null;
  if (['luot', 'tra-loi', 'xong'].includes(viec) && !luot) return loi('Không tìm thấy lượt làm này.', 404);
  const bo = await layBo(kho, luot ? luot.bo : t.bo);
  const q = bo ? coQuyen(bo, vai) : { ok: false };
  if (bo && !q.ok) return loi(q.het ? 'Quyền học của bạn đã hết hạn. Xin nhắn Thầy Nhơn để được gia hạn.' : 'Phần ôn tập dành cho học viên lớp Kỹ thuật viên đã được Thầy Nhơn duyệt.', 403);
  if (viec === 'mo') return await moDau(kho, u, bo);
  if (!bo || !bo.mo) return loi('Phần ôn tập này đang được chuẩn bị.', 404);
  if (viec === 'tao') return await taoLuot(kho, u, bo, t);
  if (viec === 'luot') return json(await veLuot(kho, bo, luot));
  if (viec === 'tra-loi') return await traLoi(kho, bo, luot, t);
  if (viec === 'xong') return await nopBai(kho, bo, luot);
  return loi('Không có chức năng này.', 404);
}
async function moDau(kho, u, bo) {
  if (!bo || !bo.mo) return json({ cho: true });
  const cau = await khoCau(kho, bo.ma, 'on_tap'), c = bo.data.config;
  const l = await kho.all('SELECT id,che_do,tt,tong,dung,ket,bat_dau,xong_luc,(SELECT COUNT(*) FROM nh_tra_loi r WHERE r.luot=nh_luot.id) AS da FROM nh_luot WHERE user_id=? AND bo=? ORDER BY bat_dau DESC LIMIT 60', u.id, bo.ma);
  return json({ ma: bo.ma, ten: bo.ten, tong: cau.length, chu_de: bo.data.categories.map((x) => ({ id: x.id, ten: x.name, so: cau.filter((y) => y.category_id === x.id).length })), on: c.practice, danh_gia: c.self_assessment,
    ...(bo.thi && { thi: { so: c.formal_exam.default_size, dat: c.formal_exam.pass, an_toan: c.formal_exam.safety_pass } }), sai: (await cauSai(kho, u.id, bo.ma, cau)).length,
    dang: l.filter((x) => x.tt === 'dang').slice(0, 3).map((x) => ({ id: x.id, che_do: x.che_do, tong: x.tong, da: x.da, luc: x.bat_dau })),
    lich_su: l.filter((x) => x.tt === 'xong').slice(0, 20).map((x) => ({ id: x.id, che_do: x.che_do, tong: x.tong, dung: x.dung, luc: x.xong_luc })) });
}
// Câu mà lần trả lời gần nhất còn sai (không tính bài thi)
async function cauSai(kho, uid, bo, cau) {
  const m = new Map((await kho.all("SELECT r.ma, r.dung FROM nh_tra_loi r JOIN nh_luot l ON l.id=r.luot WHERE l.user_id=? AND l.bo=? AND l.che_do<>'thi' ORDER BY r.luc", uid, bo)).map((r) => [r.ma, r.dung]));
  return cau.filter((c) => m.get(c.id) === 0);
}
async function taoLuot(kho, u, bo, t) {
  const id = String(t.id || ''), cd = CHE_DO[t.che_do] ? t.che_do : ''; if (!RE_UUID.test(id) || !cd) return loi('Dữ liệu gửi lên chưa đúng.');
  const cu = (await kho.all('SELECT * FROM nh_luot WHERE id=?', id))[0];
  if (cu) return cu.user_id === u.id ? json(await veLuot(kho, bo, cu)) : loi('Mã lượt làm bị trùng, xin thử lại.', 409);  // bấm hai lần hoặc mạng gửi lại: vẫn một lượt
  if (cd === 'thi' && !bo.thi) return loi('Bài thi chưa mở.', 403);
  if ((await kho.all('SELECT COUNT(*) AS n FROM nh_luot WHERE user_id=? AND bat_dau>?', u.id, Date.now() - 864e5))[0].n >= LUOT_MOI_NGAY) return loi('Hôm nay bạn đã mở rất nhiều lượt. Xin nghỉ một chút rồi học tiếp vào ngày mai.', 429);
  const cf = bo.data.config[CHE_DO[cd]]; let nguon = await khoCau(kho, bo.ma, cd === 'thi' ? 'thi' : 'on_tap'), so;
  if (cd === 'thi') {
    so = cf.default_size; if (nguon.length < so || !nguon.some((c) => c.safety_critical)) return loi('Chưa đủ câu đã duyệt cho bài thi.', 409);
  } else if (t.tu_luot || t.cau_sai) {  // luyện lại: câu sai của một lượt (kể cả câu bỏ qua), hoặc mọi câu lần gần nhất còn sai
    if (cd !== 'on') return loi('Dữ liệu gửi lên chưa đúng.');
    if (t.tu_luot) {
      const l = (await kho.all("SELECT * FROM nh_luot WHERE id=? AND user_id=? AND bo=? AND tt='xong' AND che_do<>'thi'", String(t.tu_luot), u.id, bo.ma))[0]; if (!l) return loi('Không tìm thấy lượt làm này.', 404);
      const dung = new Set((await kho.all('SELECT ma FROM nh_tra_loi WHERE luot=? AND dung=1', l.id)).map((r) => r.ma)), can = new Set(JSON.parse(l.cau).map((c) => c[0]).filter((m) => !dung.has(m))); nguon = nguon.filter((c) => can.has(c.id));
    } else nguon = await cauSai(kho, u.id, bo.ma, nguon);
    if (!nguon.length) return loi('Không còn câu sai nào để luyện lại.', 409);
    so = nguon.length;
  } else {
    const loc = ds(t.chu_de).map(String); if (loc.length) nguon = nguon.filter((c) => loc.includes(c.category_id));
    so = +t.so; if (!cf.sizes.includes(so)) return loi('Xin chọn lại số câu.');
    if (!nguon.length) return loi('Chưa có câu nào sẵn sàng trong phần bạn chọn.', 409, { co: 0 });
    if (nguon.length < so) { if (+t.nhan_co !== nguon.length) return loi(`Phần bạn chọn hiện có ${nguon.length} câu, ít hơn ${so} câu.`, 409, { co: nguon.length }); so = nguon.length; }
  }
  const chon = cd === 'thi' ? chonThi(nguon, so) : chonCau(nguon, so), cau = chon.map((c) => [c.id, c.pb, xao(c.options.map((o) => o.id))]);
  await kho.run('INSERT INTO nh_luot(id,user_id,bo,phien_ban,che_do,cau,trang,tt,tong,bat_dau) VALUES(?,?,?,?,?,?,?,?,?,?)', id, u.id, bo.ma, bo.phien_ban, cd, JSON.stringify(cau), +t.trang === 2 ? 2 : 1, 'dang', cau.length, Date.now());
  return json(await veLuot(kho, bo, (await kho.all('SELECT * FROM nh_luot WHERE id=?', id))[0]), 201);
}
function chonThi(nguon, so) { const a = chonCau(nguon, so); if (!a.some((c) => c.safety_critical)) a[soNgau(a.length)] = xao(nguon.filter((c) => c.safety_critical))[0]; return a; }
// Câu theo đúng phiên bản và thứ tự đã chốt lúc bắt đầu
async function cauCua(kho, l) {
  const m = new Map((await kho.all('SELECT ma,pb,data FROM nh_cau WHERE bo=? AND ma IN (SELECT json_extract(value,\'$[0]\') FROM json_each(?))', l.bo, l.cau)).map((r) => [r.ma + '|' + r.pb, raCau(r)]));
  return JSON.parse(l.cau).map(([ma, pb, tt]) => { const c = m.get(ma + '|' + pb); return { ...c, options: tt.map((i) => c.options.find((o) => o.id === i)) }; });
}
const phanHoi = (bo, c, chon) => ({ chon: chon || null, dung: chon === c.correct_option_id, dap_an: c.correct_option_id, giai_thich: c.explanation, trang: c.source_page, so_goc: c.original_number, nguon: c.source_ids.map((k) => bo.data.sources[k]).filter((x) => x && x.title).map((x) => ({ ten: x.title, url: x.url })), ...(/YHCT|cổ truyền/i.test((bo.data.categories.find((x) => x.id === c.category_id) || {}).name || '') && { yhct: 1 }) });
async function veLuot(kho, bo, l) {
  const tl = new Map((await kho.all('SELECT ma,chon FROM nh_tra_loi WHERE luot=?', l.id)).map((r) => [r.ma, r.chon])), thi = l.che_do === 'thi', lo = !thi || (l.tt === 'xong' && bo.xem_lai), ten = new Map(bo.data.categories.map((c) => [c.id, c.name]));
  return { id: l.id, che_do: l.che_do, tt: l.tt, tong: l.tong, trang: l.trang, bat_dau: l.bat_dau, ...(l.ket && { ket: JSON.parse(l.ket) }),
    cau: (await cauCua(kho, l)).map((c) => ({ ma: c.id, chu_de: ten.get(c.category_id), hoi: c.stem, lua_chon: c.options, ...(tl.has(c.id) && (lo ? { tl: phanHoi(bo, c, tl.get(c.id)) } : { da_luu: tl.get(c.id) })) })) };
}
async function traLoi(kho, bo, l, t) {
  const o = JSON.parse(l.cau).find((c) => c[0] === t.ma); if (!o || !o[2].includes(t.chon)) return loi('Lựa chọn này không thuộc câu hỏi.');
  const thi = l.che_do === 'thi', c = raCau((await kho.all('SELECT pb,data FROM nh_cau WHERE bo=? AND ma=? AND pb=?', l.bo, o[0], o[1]))[0]), da = (await kho.all('SELECT chon FROM nh_tra_loi WHERE luot=? AND ma=?', l.id, c.id))[0];
  if (l.tt === 'xong' && !(da && !thi)) return loi('Lượt làm này đã kết thúc.', 409);
  // Học: lần xác nhận đầu tiên là lần được tính, gửi lại bao nhiêu lần cũng vậy. Thi: được đổi tới khi nộp.
  if (!da || thi) await kho.run(`INSERT INTO nh_tra_loi(luot,ma,pb,chon,dung,luc) VALUES(?,?,?,?,?,?) ON CONFLICT(luot,ma) DO ${thi ? 'UPDATE SET chon=excluded.chon, dung=excluded.dung, luc=excluded.luc' : 'NOTHING'}`, l.id, c.id, c.pb, t.chon, t.chon === c.correct_option_id ? 1 : 0, Date.now());
  const s = { chon: (await kho.all('SELECT chon FROM nh_tra_loi WHERE luot=? AND ma=?', l.id, c.id))[0].chon, ...(await kho.all('SELECT COUNT(*) AS da, SUM(dung) AS dung FROM nh_tra_loi WHERE luot=?', l.id))[0] };
  return json(thi ? { da_luu: s.chon, da: s.da } : { tl: phanHoi(bo, c, s.chon), da: s.da, diem: s.dung });
}
export function tinhKet(cau, dungMa, traLoi, bo, l, luc) {
  const dem = (f) => { const a = cau.filter(f); return { dung: a.filter((c) => dungMa.has(c.id)).length, tong: a.length }; }, tat = dem(() => true), at = dem((c) => c.safety_critical), f = bo.data.config.formal_exam, qua = (x, n) => x.dung * 100 >= n * x.tong;
  return { ...tat, tra_loi: traLoi, phan_tram: (100 * tat.dung) / tat.tong, diem10: (10 * tat.dung) / tat.tong, an_toan: at, chu_de: bo.data.categories.map((x) => ({ ten: x.name, ...dem((c) => c.category_id === x.id) })).filter((x) => x.tong), giay: Math.max(0, Math.round((luc - l.bat_dau) / 1000)),
    ...(l.che_do === 'thi' && { dat: at.tong > 0 && qua(tat, f.pass) && qua(at, f.safety_pass), can: f.pass, can_an_toan: f.safety_pass }) };
}
async function nopBai(kho, bo, l) {
  if (l.tt !== 'xong') {
    const r = await kho.all('SELECT ma,dung FROM nh_tra_loi WHERE luot=?', l.id), luc = Date.now(), k = tinhKet(await cauCua(kho, l), new Set(r.filter((x) => x.dung).map((x) => x.ma)), r.length, bo, l, luc);
    await kho.run("UPDATE nh_luot SET tt='xong', dung=?, ket=?, xong_luc=? WHERE id=? AND tt='dang'", k.dung, JSON.stringify(k), luc, l.id);
    l = (await kho.all('SELECT * FROM nh_luot WHERE id=?', l.id))[0];
  }
  return json(await veLuot(kho, bo, l));
}
export const xuatNganHang = async (kho, uid) => ({ on_tap: await kho.all('SELECT l.id,l.bo,l.che_do,l.tt,l.tong,l.dung,l.bat_dau,l.xong_luc,(SELECT COUNT(*) FROM nh_tra_loi r WHERE r.luot=l.id) AS da_tra_loi FROM nh_luot l WHERE l.user_id=? ORDER BY l.bat_dau', uid) });
export async function xoaNganHang(kho, uid) { await kho.run('DELETE FROM nh_tra_loi WHERE luot IN (SELECT id FROM nh_luot WHERE user_id=?)', uid); await kho.run('DELETE FROM nh_luot WHERE user_id=?', uid); }

// ================= QUẢN TRỊ (chỉ Admin, đã kiểm ở thuc-hanh.js) =================
export async function qtNganHang(kho, viec, phuong, t, ai) {
  if (!viec && phuong === 'GET') {
    const dem = await kho.all("SELECT bo, COUNT(*) AS tong, SUM(tt='duyet') AS duyet, SUM(tt='sua') AS sua, SUM(thi) AS thi FROM nh_cau WHERE hien_tai=1 GROUP BY bo");
    return json({ bo: (await kho.all('SELECT ma,ten,phien_ban,nhom,mo,thi,xem_lai FROM nh_bo ORDER BY updated_at DESC')).map((b) => ({ ...b, dem: dem.find((d) => d.bo === b.ma) || { tong: 0, duyet: 0, sua: 0, thi: 0 } })) });
  }
  if (phuong !== 'POST') return loi('Không có chức năng này.', 404);
  if (viec === 'nhap') return await nhapTep(kho, t, ai);
  const bo = await layBo(kho, t.bo); if (!bo) return loi('Không tìm thấy ngân hàng này.', 404);
  if (viec === 'cau') {
    const r = await kho.all('SELECT ma,pb,data,tt,on_tap,thi,ghi,duyet_boi,duyet_luc FROM nh_cau WHERE bo=? AND hien_tai=1 ORDER BY ma', bo.ma);
    return json({ bo: { ma: bo.ma, ten: bo.ten, phien_ban: bo.phien_ban, nhom: bo.nhom, mo: bo.mo, thi: bo.thi, xem_lai: bo.xem_lai, ...bo.data }, cau: r.map((x) => ({ ...JSON.parse(x.data), pb: x.pb, tt: x.tt, on_tap: x.on_tap, thi: x.thi, ghi: x.ghi, duyet_boi: x.duyet_boi, duyet_luc: x.duyet_luc, nhac: bo.data.nhac[x.ma] || '' })) });
  }
  if (viec === 'nhat-ky') return json({ ds: await kho.all('SELECT ma,pb,viec,ghi,boi,luc FROM nh_log WHERE bo=? ORDER BY id DESC LIMIT 200', bo.ma) });
  if (viec === 'duyet' || viec === 'sua') {
    const r = (await kho.all('SELECT * FROM nh_cau WHERE bo=? AND ma=? AND hien_tai=1', bo.ma, String(t.ma || '')))[0]; if (!r) return loi('Không tìm thấy câu này.', 404);
    if (+t.pb !== r.pb) return loi('Câu này vừa được sửa ở nơi khác. Xin tải lại trang.', 409);
    if (viec === 'duyet') { if (!['duyet', 'sua', 'cho'].includes(t.kq)) return loi('Dữ liệu chưa đúng.'); await datDuyet(kho, r, t.kq, t.thi, t.ghi, ai); return json({ ok: true }); }
    const g = t.cau || {}, cu = JSON.parse(r.data), m = sachCau({ ...cu, stem: g.stem, explanation: g.explanation, category_id: g.category_id, correct_option_id: g.correct_option_id, safety_critical: g.safety_critical, editorial_note: g.editorial_note, options: cu.options.map((o) => ({ id: o.id, text: (ds(g.options).find((x) => x && x.id === o.id) || {}).text })) });
    const s = saiCau(m, new Set(bo.data.categories.map((c) => c.id)), new Set(Object.keys(bo.data.sources))); if (s) return loi('Chưa lưu được: ' + s + '.');
    if (JSON.stringify(m) === r.data) return json({ ok: true, pb: r.pb, khong_doi: true });
    return json({ ok: true, pb: await themBan(kho, bo.ma, m, r.pb, 'Sửa câu', t.ghi, ai) });
  }
  if (viec === 'mo') {
    const d = { mo: t.mo ? 1 : 0, thi: t.thi ? 1 : 0, xem_lai: t.xem_lai ? 1 : 0, nhom: RE_ID.test(t.nhom || '') ? t.nhom : bo.nhom };
    if (d.mo && !(await khoCau(kho, bo.ma, 'on_tap')).length) return loi('Chưa có câu nào được duyệt nên chưa mở được.', 409);
    if (d.thi) { const c = await khoCau(kho, bo.ma, 'thi'), n = bo.data.config.formal_exam.default_size; if (c.length < n || !c.some((x) => x.safety_critical)) return loi(`Bài thi cần ít nhất ${n} câu đã cho vào đề thi, trong đó có câu an toàn. Hiện có ${c.length} câu.`, 409); }
    await kho.run('UPDATE nh_bo SET mo=?, thi=?, xem_lai=?, nhom=?, updated_at=? WHERE ma=?', d.mo, d.thi, d.xem_lai, d.nhom, Date.now(), bo.ma);
    await ghiLog(kho, bo.ma, '', null, 'Đổi cài đặt', `${d.mo ? 'Mở' : 'Đóng'} ôn tập, ${d.thi ? 'mở' : 'đóng'} bài thi, ${d.xem_lai ? 'có' : 'không'} cho xem lại đáp án bài thi, nhóm ${d.nhom}`, ai);
    return json({ ok: true });
  }
  return loi('Không có chức năng này.', 404);
}
async function datDuyet(kho, r, kq, thi, ghi, ai) {
  const ok = kq === 'duyet' ? 1 : 0, th = ok && thi ? 1 : 0;
  await kho.run('UPDATE nh_cau SET tt=?, on_tap=?, thi=?, ghi=?, duyet_boi=?, duyet_luc=? WHERE bo=? AND ma=? AND pb=?', kq, ok, th, chu(ghi, 600), kq === 'cho' ? null : ai, kq === 'cho' ? null : Date.now(), r.bo, r.ma, r.pb);
  await ghiLog(kho, r.bo, r.ma, r.pb, { duyet: th ? 'Duyệt, cho vào đề thi' : 'Duyệt cho ôn tập', sua: 'Ghi cần sửa', cho: 'Đưa về chờ duyệt' }[kq], ghi, ai);
}
async function themBan(kho, bo, c, pbCu, viec, ghi, ai) {
  const pb = ((await kho.all('SELECT MAX(pb) AS m FROM nh_cau WHERE bo=? AND ma=?', bo, c.id))[0].m || 0) + 1;
  if (pbCu) await kho.run('UPDATE nh_cau SET hien_tai=0 WHERE bo=? AND ma=?', bo, c.id);
  await kho.run("INSERT INTO nh_cau(bo,ma,pb,hien_tai,data,tt,tao_boi,tao_luc) VALUES(?,?,?,1,?,'cho',?,?)", bo, c.id, pb, JSON.stringify(c), ai, Date.now());
  if (pbCu) await ghiLog(kho, bo, c.id, pb, viec, ghi, ai);
  return pb;
}
// Nhập nhiều lần vẫn ra một kết quả: câu y hệt thì giữ nguyên (cả phần đã duyệt), câu khác thì thêm phiên bản mới chờ duyệt,
// câu trùng một phiên bản CŨ thì bỏ qua để tệp cũ không đè lên bản Thầy đã sửa. Cờ duyệt ghi trong từng câu của tệp luôn bị bỏ qua.
// Tệp có phần "quyet_dinh" (Thầy duyệt trên bản xem thử) thì chỉ ghi nhận khi Admin đánh dấu đồng ý, từng câu một, và chỉ với câu đúng y nội dung Thầy đã xem.
async function nhapTep(kho, t, ai) {
  const d = docTep(t.tep); if (d.sai.length) return loi('Tệp chưa đúng, chưa nhập câu nào.', 422, { sai: d.sai.slice(0, 50), so_sai: d.sai.length });
  const co = new Map(); for (const r of await kho.all('SELECT ma,pb,hien_tai,data FROM nh_cau WHERE bo=?', d.ma)) { if (!co.has(r.ma)) co.set(r.ma, []); co.get(r.ma).push(r); }
  const moi = [], doi = [], cu = []; let giu = 0;
  for (const c of d.cau) { const b = co.get(c.id), s = JSON.stringify(c), ht = b && b.find((x) => x.hien_tai); if (!b) moi.push(c); else if (ht.data === s) giu++; else if (b.some((x) => x.data === s)) cu.push(c); else doi.push([c, ht.pb]); }
  const qd = t.tep.quyet_dinh && Array.isArray(t.tep.quyet_dinh.ds) ? t.tep.quyet_dinh.ds.slice(0, 2000).filter((x) => x && ['duyet', 'sua'].includes(x.kq)) : [], trong = new Set(d.cau.map((c) => c.id));
  const ra = { ma: d.ma, ten: d.ten, phien_ban: d.phien_ban, tong: d.cau.length, an_toan: d.cau.filter((c) => c.safety_critical).length, chu_de: d.data.categories.map((x) => ({ ten: x.name, so: d.cau.filter((c) => c.category_id === x.id).length })), moi: moi.length, doi: doi.map(([c]) => c.id), giu, ban_cu: cu.map((c) => c.id), vang: [...co.keys()].filter((k) => !trong.has(k)), bo_co_duyet: d.trong_tep, quyet_dinh: { duyet: qd.filter((x) => x.kq === 'duyet').length, sua: qd.filter((x) => x.kq === 'sua').length } };
  if (t.xem) return json(ra);
  const bo = await layBo(kho, d.ma);
  if (!bo || moi.length || doi.length || bo.phien_ban !== d.phien_ban || JSON.stringify(bo.data) !== JSON.stringify(d.data)) await kho.run('INSERT INTO nh_bo(ma,ten,phien_ban,data,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(ma) DO UPDATE SET ten=excluded.ten, phien_ban=excluded.phien_ban, data=excluded.data, updated_at=excluded.updated_at', d.ma, d.ten, d.phien_ban, JSON.stringify(d.data), Date.now());
  if (!bo && RE_ID.test(t.tep.nhom || '')) await kho.run('UPDATE nh_bo SET nhom=? WHERE ma=?', t.tep.nhom, d.ma);
  for (const c of moi) await themBan(kho, d.ma, c, 0, '', '', ai);
  for (const [c, pb] of doi) await themBan(kho, d.ma, c, pb, 'Nhập bản mới từ tệp', '', ai);
  if (moi.length || doi.length) await ghiLog(kho, d.ma, '', null, 'Nhập tệp', `Bản ${d.phien_ban}: ${moi.length} câu mới, ${doi.length} câu đổi, ${giu} câu giữ nguyên`, ai);
  ra.da_ghi_nhan = 0; ra.khong_khop = [];
  if (t.nhan_duyet) for (const x of qd) {
    const r = (await kho.all('SELECT * FROM nh_cau WHERE bo=? AND ma=? AND hien_tai=1', d.ma, String(x.ma || '')))[0];
    if (!r || (await dauCau(JSON.parse(r.data))) !== x.dau) { ra.khong_khop.push(String(x.ma || '')); continue; }
    if (r.tt !== 'cho') continue;
    await datDuyet(kho, r, x.kq, x.thi, x.ghi, ai); ra.da_ghi_nhan++;
  }
  return json(ra);
}
