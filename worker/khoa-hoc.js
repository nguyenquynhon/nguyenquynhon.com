// Khóa học có duyệt từng bài (Thầy Nhơn giao 02/01/2027). Lần này: Kỹ thuật viên chăm sóc sức khỏe theo y học cổ truyền.
// KHO MÃ NGUỒN CÔNG KHAI: bài học, danh mục phương dược, bảng kiểm KHÔNG nằm trong kho. Admin nhập tệp ở /quan-tri/khoa-hoc/, dữ liệu ở Durable Object ThucHanh.
// Nguyên tắc:
//  - Nhập tệp không tự duyệt gì. Học viên chỉ thấy bài Admin đã duyệt, khi khóa đã mở. Bài chưa duyệt thì máy chủ không trả, kể cả tên bài.
//  - Mỗi mục bất biến: sửa là thêm phiên bản (pb), chờ duyệt. Bản đã duyệt trước đó vẫn phục vụ học viên tới khi bản mới được duyệt.
//  - Danh mục phương dược: chỉ Admin và giảng viên đọc. KHÔNG có đường nào đưa tới học viên, không tìm theo bệnh. Mục "exclude" khóa thực hành mãi, không sửa được mức nguy cơ.
//  - Chặn liều lượng, cách dùng ngay khi nhập và khi sửa. "Đối chiếu nguồn" tách khỏi "duyệt".
//  - Thực hành do người giám sát chấm và ký; không tự chấm từ trắc nghiệm, không tự cấp chứng nhận.
// Câu hỏi của khóa dùng chung worker/ngan-hang.js.
import { qtNganHang } from './ngan-hang.js';
export const KHOA_HOC_SQL = `
CREATE TABLE IF NOT EXISTS kh_khoa (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  nhom TEXT NOT NULL DEFAULT 'yhct',
  mo INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS kh_muc (
  khoa TEXT NOT NULL,
  loai TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  hien_tai INTEGER NOT NULL DEFAULT 1,
  stt INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'cho',
  nguon TEXT NOT NULL DEFAULT 'chua',
  nguon_ghi TEXT NOT NULL DEFAULT '',
  ghi TEXT NOT NULL DEFAULT '',
  duyet_boi TEXT,
  duyet_luc INTEGER,
  tao_boi TEXT,
  tao_luc INTEGER NOT NULL,
  PRIMARY KEY (khoa, loai, ma, pb)
);
CREATE INDEX IF NOT EXISTS idx_kh_muc_ht ON kh_muc(khoa, loai, hien_tai);
CREATE TABLE IF NOT EXISTS kh_log (
  id INTEGER PRIMARY KEY,
  khoa TEXT NOT NULL,
  ma TEXT NOT NULL DEFAULT '',
  pb INTEGER,
  viec TEXT NOT NULL,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_kh_log_khoa ON kh_log(khoa, id);
CREATE TABLE IF NOT EXISTS kh_hoc (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  khoa TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  luc INTEGER NOT NULL,
  PRIMARY KEY (user_id, khoa, ma)
);
CREATE TABLE IF NOT EXISTS kh_thuc_hanh (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  khoa TEXT NOT NULL,
  ngay TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'hen',
  diem TEXT,
  tong INTEGER,
  toi_da INTEGER,
  dat INTEGER,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_kh_th_user ON kh_thuc_hanh(user_id, khoa, ngay);
`;
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400, them = {}) => json({ loi: m, ...them }, s);
const chu = (v, n) => String(v ?? '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').slice(0, n).trim();
const ds = (v) => (Array.isArray(v) ? v : []);
const RE_ID = /^[A-Za-z0-9-]{1,60}$/, RE_UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i, RE_NGAY = /^20\d{2}-\d{2}-\d{2}$/, RE_NK = /^NK-\d{2}$/;
const LOAI = ['bai', 'pt', 'tc', 'kg', 'dm'], NGUON = ['chua', 'dang', 'roi'];  // bài học, phần thêm của khóa, tiêu chí thực hành, khung chung (thời lượng, mức đạt), danh mục nội bộ
// Phần thêm (tệp có extra_sections thì mới có): 'gioi-thieu' chuẩn đầu ra · 'bang-cap' bảng tra cặp số, kèm phần tập tách cặp · 'nhat-ky' gợi ý từng ngày, học viên chỉ đánh dấu, không gửi lời viết · 'tinh-huong' · 'du-an'
const KIEU = ['gioi-thieu', 'bang-cap', 'nhat-ky', 'tinh-huong', 'du-an'], CHU_PT = ['loi', 'ten', 'nhan', 'diem', 'can_bang', 'goi_y', 'tinh_huong', 'tieu_chi'];
const le1 = (x) => Math.round(x * 10) / 10, toiDa = (t) => t.toi_da ?? 2, heSo = (t) => t.he_so ?? 1;  // tiêu chí thường: 0–2 điểm, hệ số 1

// Liều lượng, cách dùng: số đi với đơn vị cân đong, hoặc lời dặn uống, sắc, chia lần
const LIEU = [/\d+(?:[.,]\d+)?\s*(?:g|gr|gam|gram|mg|ml|cc|chỉ|đồng cân|lạng|thìa|muỗng|chén|bát|viên)(?![\p{L}\d])/iu, /(?:ngày|mỗi ngày)\s+(?:uống|dùng|sắc)(?![\p{L}])/iu, /(?<!\p{L})uống\s+(?:ngày\s+)?\d/iu, /chia\s+(?:làm\s+|uống\s+)?\d+\s+lần/iu, /sắc\s+(?:với|cùng|còn|lấy)\s+(?:\d|một|hai|ba|bốn|năm|sáu|bảy|tám|nước)(?![\p{L}])/iu];
export const coLieu = (s) => LIEU.some((r) => r.test(String(s || '').normalize('NFC')));

// ---- chuẩn hóa từng loại mục. Trường nào học viên, giảng viên không cần thì không giữ ----
const SACH = {
  bai: (b, m) => ({ ma: chu(b.id, 60), module: m, ten: chu(b.title, 160), muc_tieu: chu(b.objective, 600), noi_dung: chu(b.reading, 20000), hoat_dong: chu(b.activity, 1500), ...(+b.minutes > 0 && { phut: Math.min(600, Math.round(+b.minutes)) }) }),
  pt: (p) => ({ ma: chu(p.id, 60), kieu: chu(p.kind, 20), ten: chu(p.title, 160), loi: chu(p.intro, 1500), ds: ds(p.items).slice(0, 200).map((x) => ({ ...(x.id && { ma: chu(x.id, 40) }), ...(x.module && { phan: chu(x.module, 40) }), ...Object.fromEntries(CHU_PT.filter((k) => typeof x[k] === 'string').map((k) => [k, chu(x[k], 600)])), ...(Array.isArray(x.cap) && { cap: x.cap.slice(0, 100).map((c) => chu(c, 2)) }) })) }),
  tc: (t) => ({ ma: chu(t.id, 60), ten: chu(t.criterion, 300), trong_yeu: !!t.critical, ...(t.weight !== undefined && { toi_da: +t.score_max, he_so: +t.weight }) }),
  dm: (d) => ({ ma: chu(d.id, 60), so_goc: chu(d.original_number, 10), anh: +d.source_image_position || 0, nhom: chu(d.category, 80), chu_de: chu(d.source_topic_label, 200), ten: chu(d.source_formula_label, 300), muc: chu(d.source_risk_class, 20), muc_ten: chu(d.risk_label, 160), the: ds(d.safety_tags).map((x) => chu(x, 60)), ghi_chu: chu(d.editorial_note, 600), nguon: ds(d.source_ids).map((x) => chu(x, 30)), tac_gia: chu(d.attribution, 200) }),
};
const MUC = ['review', 'high', 'urgent', 'exclude'];
function saiMuc(loai, d) {
  if (!RE_ID.test(d.ma)) return 'mã không hợp lệ';
  if (loai === 'bai' && (!d.ten || (!d.muc_tieu && !d.phut) || !d.noi_dung)) return 'thiếu tên bài, mục tiêu hoặc nội dung';
  if (loai === 'tc' && !d.ten) return 'thiếu tiêu chí';
  if (loai === 'tc' && d.he_so !== undefined && !(Number.isInteger(d.toi_da) && d.toi_da > 0 && d.toi_da <= 100 && d.he_so >= 0 && d.he_so <= 100)) return 'điểm tối đa hoặc hệ số không hợp lệ';
  if (loai === 'pt') {
    if (!KIEU.includes(d.kieu) || !d.ten || !d.ds.length) return 'thiếu kiểu, tên hoặc nội dung';
    const can = { 'bang-cap': ['ma', 'ten', 'diem', 'can_bang', 'goi_y'], 'tinh-huong': ['ma', 'tinh_huong', 'tieu_chi'] }[d.kieu] || ['loi']; if (d.ds.some((x) => can.some((k) => !x[k]))) return 'có dòng bị thiếu chữ';
    if (d.kieu === 'bang-cap') { const c = d.ds.flatMap((x) => x.cap || []); if (d.ds.some((x) => !x.cap || !x.cap.length) || c.some((x) => !/^\d\d$/.test(x)) || new Set(c).size !== c.length || new Set(d.ds.map((x) => x.ma)).size !== d.ds.length) return 'cặp số sai hoặc bị trùng'; }
    if (d.ds.some((x) => Object.values(x).some((v) => typeof v === 'string' && coLieu(v)))) return 'có liều lượng hoặc cách dùng, không được đưa vào khóa này';
  }
  if (loai === 'dm' && (!d.ten || !d.so_goc || !d.anh || !MUC.includes(d.muc))) return 'thiếu tên, số gốc, vị trí ảnh hoặc mức nguy cơ';
  if (loai === 'kg' && d.ma === 'MUC-DAT' && !(Number.isInteger(d.dat) && d.dat > 0 && d.dat <= d.toi_da)) return 'mức đạt phải là số nguyên, không quá điểm tối đa';
  if (Object.values(d).some((v) => typeof v === 'string' && coLieu(v))) return 'có liều lượng hoặc cách dùng, không được đưa vào khóa này';
  return '';
}
export function docKhoa(t) {
  if (!t || typeof t !== 'object' || !Array.isArray(t.modules) || !t.course_id) return { sai: ['Tệp không đúng dạng khóa học.'] };
  const sai = [], ma = chu(t.course_id, 60), ten = chu(t.title, 200), dem = t.counts || {}, kg = t.proposed_curriculum || {}, pa = t.practical_assessment || {};
  if (!RE_ID.test(ma)) sai.push('Thiếu mã khóa.'); if (!ten) sai.push('Thiếu tên khóa.');
  const nguon = Object.fromEntries(Object.entries(t.sources || {}).slice(0, 60).map(([k, v]) => [chu(k, 30), { ten: chu(v && v.title, 200), url: /^https:\/\//.test((v && v.url) || '') ? chu(v.url, 400) : '' }]));
  const module = t.modules.map((m) => ({ ma: chu(m.id, 40), ten: chu(m.title, 160), gio: +m.proposed_hours || 0, nguon: ds(m.source_ids).map((x) => chu(x, 30)) }));
  const muc = { bai: t.modules.flatMap((m) => ds(m.lessons).map((b) => SACH.bai(b, chu(m.id, 40)))), pt: ds(t.extra_sections).map(SACH.pt), tc: ds(pa.items).map(SACH.tc), dm: ds(t.formula_catalog).map(SACH.dm) };
  muc.kg = [{ ma: 'THOI-LUONG', ten: 'Thời lượng khóa học', gio: +kg.hours || 0, ly_thuyet: +kg.theory || 0, thuc_hanh: +kg.supervised_practice || 0 }, ...(muc.tc.length ? [{ ma: 'MUC-DAT', ten: 'Mức đạt phần thực hành', toi_da: le1(muc.tc.reduce((n, x) => n + toiDa(x) * heSo(x), 0)), dat: +pa.proposed_pass_score || 0 }] : [])];
  for (const m of module) if (m.nguon.some((x) => !nguon[x])) sai.push(`${m.ma}: nguồn không có trong tệp.`);
  if (new Set(module.map((m) => m.ma)).size !== module.length) sai.push('Mã phần bị trùng.');
  const gio = (k) => t.modules.reduce((n, m) => n + (+m[k] || 0), 0);
  if (gio('proposed_hours') !== (+kg.hours || 0) || gio('theory_hours') !== (+kg.theory || 0) || gio('supervised_practice_hours') !== (+kg.supervised_practice || 0)) sai.push('Tổng số giờ các phần không khớp khung giờ của khóa.');
  for (const l of LOAI) { const co = new Set(); for (const d of muc[l]) { const s = saiMuc(l, d) || (co.has(d.ma) ? 'mã bị trùng' : ''); co.add(d.ma); if (s) sai.push(`${d.ma || l}: ${s}.`); } }
  for (const [k, n, v] of [['modules', module.length, 'phần'], ['lessons', muc.bai.length, 'bài'], ['formula_catalog', muc.dm.length, 'mục danh mục'], ['new_quiz', ds(t.supplementary_quiz).length, 'câu hỏi']]) if (+dem[k] !== n) sai.push(`Tệp ghi ${dem[k] ?? 'thiếu số'} ${v} nhưng có ${n}.`);
  // Hai mục chung một số gốc chỉ được phép khi mã có đuôi chữ (030A, 030B): cố ý giữ riêng
  const so = new Map(); for (const d of muc.dm) { if (!so.has(d.so_goc)) so.set(d.so_goc, []); so.get(d.so_goc).push(d.ma); }
  for (const [s, m] of so) if (m.length > 1 && !m.every((x) => /[A-Z]$/.test(x))) sai.push(`Số gốc ${s} bị trùng ngoài chủ đích: ${m.join(', ')}.`);
  for (const a of ds(t.image_index)) if (muc.dm.filter((d) => d.anh === +a.position).length !== +a.count) sai.push(`Ảnh số ${a.position}: số mục không khớp.`);
  for (const d of ds(t.formula_catalog)) if (d.recipe_available || d.clinical_instruction_allowed) sai.push(`${d.id}: danh mục không được mang công thức hay chỉ dẫn điều trị.`);
  const nhac = Object.fromEntries(Object.entries(t.review_flags || {}).slice(0, 300).map(([k, v]) => [chu(k, 60), chu(v, 600)]));
  const g = t.learner_group || null, nhom = g && { ma: chu(g.id, 20), ten: chu(g.name, 80), mo_ta: chu(g.note, 120) };
  if (nhom && (!RE_ID.test(nhom.ma) || ['chung', 'gv', 'cong-dong'].includes(nhom.ma) || !nhom.ten)) sai.push('Nhóm học của khóa không hợp lệ.');
  for (const k of KIEU) if (muc.pt.filter((x) => x.kieu === k).length > 1) sai.push(`Khóa có hai phần cùng kiểu ${k}.`);
  for (const x of muc.pt.flatMap((p) => p.ds)) if (x.phan && !module.some((m) => m.ma === x.phan)) sai.push(`${x.ma}: phần học không có trong tệp.`);
  return { sai, ma, ten, nhom, phien_ban: chu(t.version, 40), muc, data: { module, nguon, nhac, ...(t.badge && { nhan: chu(t.badge, 80) }), ...(t.notice && { luu_y: chu(t.notice, 400) }) }, trong_tep: [...t.modules.flatMap((m) => ds(m.lessons)), ...ds(t.formula_catalog), ...ds(t.supplementary_quiz)].filter((x) => x && (x.approved_for_student || x.approved_for_practice || x.approved_for_exam)).length };
}
// Câu hỏi mới trong tệp khóa học, chuyển sang khuôn ngân hàng đề chung. Nguồn ảnh chưa rõ tác giả thì không nêu tên tác giả cho học viên.
export function deCuaKhoa(t) {
  const q = ds(t.supplementary_quiz); if (!q.length) return null;
  const n = q.length, cd = 'VB', cu = ds(t.supplementary_quiz_edited), b = t.quiz_bank || null;  // quiz_bank: khóa tự khai đuôi mã, tên và chủ đề
  return { bank_id: chu(t.course_id, 50) + '-' + (b ? chu(b.suffix, 8) : 'PD'), version: chu(t.version, 40), title: `Ngân hàng ${n} câu: ${b ? chu(b.title, 120) : 'Nhận biết nguồn và an toàn phương dược'}`, total: n, ...(t.learner_group && { nhom: chu(t.learner_group.id, 20) }), categories: b ? ds(b.categories).map((c) => ({ id: c.id, name: c.name, count: q.filter((x) => x.category_id === c.id).length })) : [{ id: cd, name: 'Nhận biết nguồn và an toàn phương dược', count: n }],
    sources: Object.fromEntries(Object.entries(t.sources || {}).map(([k, v]) => [k, v && v.status === 'unverified_attribution' && !b ? { title: 'Tài liệu ảnh nội bộ, chưa xác minh tác giả' } : v])), review_flags: t.review_flags || {},
    config: { practice: { sizes: [...new Set([5, 10, n].filter((x) => x <= n))], default_size: n >= 10 ? 10 : n }, self_assessment: { sizes: [n], default_size: n }, formal_exam: { default_size: n, score_pass_percent_proposed: 80, safety_pass_percent_proposed: 80 } },
    questions: q.map((c, i) => ({ ...c, ...(cu.find((x) => x && x.id === c.id) || {}), id: c.id, original_number: i + 1, source_page: 0, category_id: b ? c.category_id : cd, related_group_ids: [], editorial_note: '', approved_for_practice: false, approved_for_exam: false })) };
}
export async function dauMuc(loai, d) { const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(loai + JSON.stringify(d)))); return [...h.slice(0, 8)].map((x) => x.toString(16).padStart(2, '0')).join(''); }

// ---- đọc kho ----
const layKhoa = async (kho, ma) => { const r = (await kho.all('SELECT * FROM kh_khoa WHERE ma=?', String(ma || '')))[0]; return r && { ...r, data: JSON.parse(r.data) }; };
const ghiLog = (kho, k, ma, pb, viec, ghi, ai) => kho.run('INSERT INTO kh_log(khoa,ma,pb,viec,ghi,boi,luc) VALUES(?,?,?,?,?,?,?)', k, ma, pb, viec, chu(ghi, 600), ai, Date.now());
// Bản đang dùng: mỗi mục có nhiều nhất một phiên bản đã duyệt
const daDuyet = async (kho, k, loai) => (await kho.all("SELECT ma,pb,data FROM kh_muc WHERE khoa=? AND loai=? AND tt='duyet' ORDER BY stt", k, loai)).map((r) => ({ ...JSON.parse(r.data), pb: r.pb }));
// Bảng kiểm chỉ dùng được khi mọi tiêu chí và mức đạt đều đã duyệt
async function bangKiem(kho, k) {
  const tc = await daDuyet(kho, k, 'tc'), tong = (await kho.all("SELECT COUNT(*) AS n FROM kh_muc WHERE khoa=? AND loai='tc' AND hien_tai=1", k))[0].n, m = (await daDuyet(kho, k, 'kg')).find((x) => x.ma === 'MUC-DAT');
  return m && tc.length && tc.length === tong ? { tc, dat: m.dat, toi_da: le1(tc.reduce((n, x) => n + toiDa(x) * heSo(x), 0)) } : null;
}
const quyen = (k, vai) => { const d = ds(vai).filter((x) => x.tt === 'duyet' && (x.v === k.nhom || x.v === 'gv')), c = d.filter((x) => !x.han || x.han > Date.now()); return { ok: c.length > 0, gv: c.some((x) => x.v === 'gv'), het: d.length > 0 }; };
const thucHanhCua = async (kho, uid, k) => (await kho.all('SELECT id,ngay,tt,diem,tong,toi_da,dat,ghi,boi,luc FROM kh_thuc_hanh WHERE user_id=? AND khoa=? ORDER BY ngay DESC, luc DESC LIMIT 60', uid, k)).map((r) => ({ ...r, diem: r.diem ? JSON.parse(r.diem) : null }));
// Khóa đang mở của một nhóm, cho mục Tài liệu chuyên sâu trong app. Địa chỉ trang khai cùng KH_BO trong build.py
const DUONG_KHOA = { 'SKTT-KTV-YHCT': '/hoc-vien/khoa-hoc/ktv-cham-soc-suc-khoe-yhct/', 'SKTT-NLHH-01': '/hoc-vien/khoa-hoc/nang-luong-huyen-hoc-ung-dung/' };
export const khoaCuaNhom = async (kho, nhom) => (await kho.all('SELECT ma,ten,nhom FROM kh_khoa WHERE mo=1')).filter((k) => k.nhom === nhom && DUONG_KHOA[k.ma]).map(({ ma, ten }) => ({ ten, duong: DUONG_KHOA[ma] }));

// ================= HỌC VIÊN =================
export async function khoaHoc(kho, u, viec, phuong, t, vai) {
  if (phuong !== 'POST') return loi('Không có chức năng này.', 404);
  const k = await layKhoa(kho, t.khoa); if (!k) return ds(vai).some((x) => x.tt === 'duyet' && x.v !== 'cong-dong') ? json({ cho: true }) : loi('Khóa học dành cho học viên đã được Thầy Nhơn duyệt.', 403);
  const q = quyen(k, vai); if (!q.ok) return loi(q.het ? 'Quyền học của bạn đã hết hạn. Xin nhắn Thầy Nhơn để được gia hạn.' : 'Khóa học dành cho học viên đã được Thầy Nhơn duyệt.', 403);
  if (viec === 'danh-muc') {  // nội bộ: giảng viên đối chiếu nguồn. Học viên gọi thẳng cũng không được.
    if (!q.gv) return loi('Phần này chỉ dành cho giảng viên.', 403);
    return json({ ds: (await kho.all("SELECT data,tt,nguon,nguon_ghi FROM kh_muc WHERE khoa=? AND loai='dm' AND hien_tai=1 ORDER BY stt", k.ma)).map((r) => ({ ...JSON.parse(r.data), tt: r.tt, nguon_tt: r.nguon, nguon_ghi: r.nguon_ghi })) });
  }
  const bai = k.mo ? await daDuyet(kho, k.ma, 'bai') : [];
  if (viec === 'mo') {
    if (!k.mo || !bai.length) return json({ cho: true, gv: q.gv });
    const hoc = new Map((await kho.all('SELECT ma,pb,luc FROM kh_hoc WHERE user_id=? AND khoa=?', u.id, k.ma)).map((r) => [r.ma, r])), g = (await daDuyet(kho, k.ma, 'kg')).find((x) => x.ma === 'THOI-LUONG'), b = await bangKiem(kho, k.ma);
    // Tiêu chí chấm tình huống chỉ giảng viên thấy. Nhật ký: chỉ biết ngày nào đã đánh dấu, học viên tự viết ở sổ riêng.
    const pt = Object.fromEntries((await daDuyet(kho, k.ma, 'pt')).map(({ kieu, ten, loi: l, ds: d }) => [kieu, { ten, loi: l, ds: kieu === 'tinh-huong' && !q.gv ? d.map(({ ma, phan, tinh_huong }) => ({ ma, phan, tinh_huong })) : d }]));
    return json({ ma: k.ma, ten: k.ten, gv: q.gv, ...(k.data.nhan && { nhan: k.data.nhan }), ...(k.data.luu_y && { luu_y: k.data.luu_y }), pt, ...(pt['nhat-ky'] && { nk: [...hoc.keys()].filter((x) => RE_NK.test(x)).map((x) => +x.slice(3)) }), ...(g && { gio: { tong: g.gio, ly_thuyet: g.ly_thuyet, thuc_hanh: g.thuc_hanh } }),
      phan: k.data.module.map((m) => ({ ten: m.ten, bai: bai.filter((x) => x.module === m.ma).map((x) => { const h = hoc.get(x.ma); return { ma: x.ma, ten: x.ten, xong: h ? 1 : 0, ...(x.phut && { phut: x.phut }), ...(h && h.pb < x.pb && { moi: 1 }) }; }) })).filter((m) => m.bai.length),
      de: (await kho.all("SELECT ma,ten,(SELECT COUNT(*) FROM nh_cau c WHERE c.bo=nh_bo.ma AND c.hien_tai=1 AND c.on_tap=1) AS so FROM nh_bo WHERE mo=1 AND nhom=? ORDER BY ma DESC", k.nhom)).filter((x) => x.so),
      luot: await kho.all("SELECT l.bo,l.dung,l.tong,l.xong_luc AS luc FROM nh_luot l JOIN nh_bo b ON b.ma=l.bo WHERE l.user_id=? AND l.tt='xong' AND b.nhom=? ORDER BY l.xong_luc DESC LIMIT 5", u.id, k.nhom),
      kiem: b && { tc: b.tc.map(({ ma, ten, trong_yeu, toi_da, he_so }) => ({ ma, ten, trong_yeu, toi_da, he_so })), dat: b.dat, toi_da: b.toi_da }, thuc_hanh: await thucHanhCua(kho, u.id, k.ma) });
  }
  if (viec === 'xong' && RE_NK.test(t.ma || '')) {
    const n = (k.mo ? await daDuyet(kho, k.ma, 'pt') : []).find((x) => x.kieu === 'nhat-ky'); if (!n || +t.ma.slice(3) < 1 || +t.ma.slice(3) > n.ds.length) return loi('Không tìm thấy ngày này.', 404);
    if (t.xong === false) await kho.run('DELETE FROM kh_hoc WHERE user_id=? AND khoa=? AND ma=?', u.id, k.ma, t.ma); else await kho.run('INSERT INTO kh_hoc(user_id,khoa,ma,pb,luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,khoa,ma) DO NOTHING', u.id, k.ma, t.ma, n.pb, Date.now());
    return json({ ok: true });
  }
  const b = bai.find((x) => x.ma === String(t.ma || '')); if (['bai', 'xong'].includes(viec) && !b) return loi('Không tìm thấy bài này.', 404);
  if (viec === 'bai') { const m = k.data.module.find((x) => x.ma === b.module) || { nguon: [] }; return json({ ma: b.ma, pb: b.pb, phan: m.ten, ten: b.ten, muc_tieu: b.muc_tieu, noi_dung: b.noi_dung, hoat_dong: b.hoat_dong, ...(b.phut && { phut: b.phut }), nguon: m.nguon.map((x) => k.data.nguon[x]).filter((x) => x && x.ten) }); }
  if (viec === 'xong') {
    if (t.xong === false) await kho.run('DELETE FROM kh_hoc WHERE user_id=? AND khoa=? AND ma=?', u.id, k.ma, b.ma);
    else { if (+t.pb !== b.pb) return loi('Bài này vừa được cập nhật. Xin đọc lại bản mới.', 409); await kho.run('INSERT INTO kh_hoc(user_id,khoa,ma,pb,luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id,khoa,ma) DO UPDATE SET pb=excluded.pb, luc=excluded.luc', u.id, k.ma, b.ma, b.pb, Date.now()); }
    return json({ ok: true });
  }
  return loi('Không có chức năng này.', 404);
}
export const xuatKhoaHoc = async (kho, uid) => ({ khoa_hoc: await kho.all('SELECT khoa,ma,pb,luc FROM kh_hoc WHERE user_id=? ORDER BY luc', uid), thuc_hanh_lop: (await kho.all('SELECT khoa,ngay,tt,diem,tong,toi_da,dat,ghi,boi FROM kh_thuc_hanh WHERE user_id=? ORDER BY ngay', uid)).map((r) => ({ ...r, diem: r.diem ? JSON.parse(r.diem) : null })) });
export async function xoaKhoaHoc(kho, uid) { for (const b of ['kh_hoc', 'kh_thuc_hanh']) await kho.run(`DELETE FROM ${b} WHERE user_id=?`, uid); }

// ================= QUẢN TRỊ (chỉ Admin, đã kiểm ở thuc-hanh.js) =================
// nhomHoc(nhóm, mở): nhóm học riêng của khóa, làm ở chuyen-sau.js
export async function qtKhoaHoc(kho, viec, phuong, t, ai, nhomHoc = async () => {}) {
  if (!viec && phuong === 'GET') return json({ khoa: await kho.all('SELECT ma,ten,phien_ban,nhom,mo FROM kh_khoa ORDER BY updated_at DESC') });
  if (phuong !== 'POST') return loi('Không có chức năng này.', 404);
  if (viec === 'nhap') return await nhapKhoa(kho, t, ai, nhomHoc);
  const k = await layKhoa(kho, t.khoa); if (!k) return loi('Không tìm thấy khóa này.', 404);
  if (viec === 'muc') return json({ khoa: { ma: k.ma, ten: k.ten, phien_ban: k.phien_ban, nhom: k.nhom, mo: k.mo, module: k.data.module, nguon: k.data.nguon, nhan: k.data.nhan, luu_y: k.data.luu_y },
    muc: (await kho.all("SELECT loai,ma,pb,data,tt,nguon,nguon_ghi,ghi,duyet_boi,duyet_luc,(SELECT COUNT(*) FROM kh_muc x WHERE x.khoa=kh_muc.khoa AND x.loai=kh_muc.loai AND x.ma=kh_muc.ma AND x.tt='duyet' AND x.pb<kh_muc.pb) AS ban_truoc FROM kh_muc WHERE khoa=? AND hien_tai=1 ORDER BY CASE loai WHEN 'bai' THEN 0 WHEN 'pt' THEN 1 WHEN 'tc' THEN 2 WHEN 'kg' THEN 3 ELSE 4 END, stt", k.ma)).map((r) => ({ loai: r.loai, d: JSON.parse(r.data), pb: r.pb, tt: r.tt, nguon: r.nguon, nguon_ghi: r.nguon_ghi, ghi: r.ghi, duyet_boi: r.duyet_boi, duyet_luc: r.duyet_luc, ban_truoc: r.ban_truoc, nhac: k.data.nhac[r.ma] || '' })) });
  if (viec === 'nhat-ky') return json({ ds: await kho.all('SELECT ma,pb,viec,ghi,boi,luc FROM kh_log WHERE khoa=? ORDER BY id DESC LIMIT 200', k.ma) });
  if (['duyet', 'sua', 'nguon'].includes(viec)) {
    const r = (await kho.all('SELECT * FROM kh_muc WHERE khoa=? AND loai=? AND ma=? AND hien_tai=1', k.ma, String(t.loai || ''), String(t.ma || '')))[0]; if (!r) return loi('Không tìm thấy mục này.', 404);
    if (+t.pb !== r.pb) return loi('Mục này vừa được sửa ở nơi khác. Xin tải lại trang.', 409);
    if (viec === 'duyet') { if (!['duyet', 'sua', 'cho'].includes(t.kq)) return loi('Dữ liệu chưa đúng.'); const s = t.kq === 'duyet' ? saiMuc(r.loai, JSON.parse(r.data)) : ''; if (s) return loi(`Chưa duyệt được: ${s}.`); await datDuyet(kho, r, t.kq, t.ghi, ai); return json({ ok: true }); }
    if (viec === 'nguon') {
      if (r.loai !== 'dm' || !NGUON.includes(t.nguon)) return loi('Dữ liệu chưa đúng.'); const g = chu(t.nguon_ghi, 600);
      if (t.nguon === 'roi' && g.length < 8) return loi('Xin ghi tên sách, ấn bản, quyển và trang đã đối chiếu.'); if (coLieu(g)) return loi('Ô nguồn chỉ ghi tên sách và trang, không ghi liều lượng hay cách dùng.');
      await kho.run('UPDATE kh_muc SET nguon=?, nguon_ghi=? WHERE khoa=? AND loai=? AND ma=? AND pb=?', t.nguon, g, r.khoa, r.loai, r.ma, r.pb); await ghiLog(kho, k.ma, r.ma, r.pb, { chua: 'Nguồn: chưa xác minh', dang: 'Nguồn: đang đối chiếu', roi: 'Nguồn: đã đối chiếu' }[t.nguon], g, ai); return json({ ok: true });
    }
    const g = t.d || {}, cu = JSON.parse(r.data), c = (x, n) => (g[x] === undefined ? cu[x] : chu(g[x], n));
    // Mức nguy cơ, số gốc, vị trí ảnh, chủ đề gốc của danh mục không sửa được: đó là bản ghi nguồn
    const m = { ...cu, ...(r.loai === 'bai' ? { ten: c('ten', 160), muc_tieu: c('muc_tieu', 600), noi_dung: c('noi_dung', 20000), hoat_dong: c('hoat_dong', 1500) } : r.loai === 'tc' ? { ten: c('ten', 300), trong_yeu: g.trong_yeu === undefined ? cu.trong_yeu : !!g.trong_yeu } : r.loai === 'pt' ? suaPT(cu, g.chu) : r.loai === 'dm' ? { ten: c('ten', 300), ghi_chu: c('ghi_chu', 600) } : cu.ma === 'MUC-DAT' ? { dat: g.dat === undefined ? cu.dat : +g.dat } : ['gio', 'ly_thuyet', 'thuc_hanh'].reduce((o, x) => ({ ...o, [x]: g[x] === undefined ? cu[x] : Math.max(0, Math.min(2000, +g[x] || 0)) }), {})) };
    if (cu.ma === 'THOI-LUONG' && m.gio !== m.ly_thuyet + m.thuc_hanh) return loi('Tổng giờ phải bằng giờ lý thuyết cộng giờ thực hành.');
    const s = saiMuc(r.loai, m); if (s) return loi('Chưa lưu được: ' + s + '.');
    if (JSON.stringify(m) === r.data) return json({ ok: true, pb: r.pb, khong_doi: true });
    return json({ ok: true, pb: await themBan(kho, k.ma, r.loai, m, r, 'Sửa nội dung', t.ghi, ai) });
  }
  if (viec === 'mo') {
    if (t.mo && !(await daDuyet(kho, k.ma, 'bai')).length) return loi('Chưa có bài nào được duyệt nên chưa mở được.', 409);
    await kho.run('UPDATE kh_khoa SET mo=?, updated_at=? WHERE ma=?', t.mo ? 1 : 0, Date.now(), k.ma); if (t.mo) await nhomHoc({ ma: k.nhom }, 1); await ghiLog(kho, k.ma, '', null, t.mo ? 'Mở khóa cho học viên' : 'Đóng khóa', '', ai); return json({ ok: true });
  }
  if (viec === 'hoc-vien') {
    const b = await bangKiem(kho, k.ma), tong = (await daDuyet(kho, k.ma, 'bai')).length, r = await kho.all("SELECT u.id, COALESCE((SELECT json_extract(h.data,'$.ten') FROM app_ho_so h WHERE h.user_id=u.id), u.ten_hien_thi) AS ten, u.ten_dang_nhap AS sdt FROM app_vai_tro v JOIN users u ON u.id=v.user_id WHERE v.vai=? AND v.tt='duyet' ORDER BY u.created_at DESC LIMIT 500", k.nhom);
    const xong = new Map((await kho.all("SELECT user_id, COUNT(*) AS n FROM kh_hoc WHERE khoa=? AND ma IN (SELECT ma FROM kh_muc WHERE khoa=? AND loai='bai' AND tt='duyet') GROUP BY user_id", k.ma, k.ma)).map((x) => [x.user_id, x.n]));
    return json({ kiem: b, tong, ds: await Promise.all(r.map(async (x) => ({ ...x, xong: xong.get(x.id) || 0, thuc_hanh: await thucHanhCua(kho, x.id, k.ma) }))) });
  }
  if (viec === 'hen' || viec === 'cham') {
    const id = String(t.id || ''), cu = (await kho.all('SELECT * FROM kh_thuc_hanh WHERE id=?', id))[0];
    if (!RE_UUID.test(id) || !RE_NGAY.test(t.ngay || '') || !Number.isFinite(Date.parse(t.ngay))) return loi('Xin chọn ngày thực hành.');
    if (!(await kho.all("SELECT 1 FROM app_vai_tro WHERE user_id=? AND vai=? AND tt='duyet'", String(t.uid || ''), k.nhom)).length) return loi('Không tìm thấy học viên này.', 404);
    if (cu && (cu.user_id !== t.uid || cu.khoa !== k.ma)) return loi('Mã buổi bị trùng, xin thử lại.', 409);
    if (cu && cu.tt === 'ky') return viec === 'cham' ? json({ ok: true, tong: cu.tong, dat: cu.dat, da_ky: true }) : loi('Buổi này đã ký, không đổi được.', 409);  // đã ký thì giữ nguyên; muốn đánh giá lại thì thêm buổi mới
    const ghi = chu(t.ghi, 600);
    if (viec === 'hen') { await kho.run("INSERT INTO kh_thuc_hanh(id,user_id,khoa,ngay,tt,ghi,boi,luc) VALUES(?,?,?,?,'hen',?,?,?) ON CONFLICT(id) DO UPDATE SET ngay=excluded.ngay, ghi=excluded.ghi, boi=excluded.boi, luc=excluded.luc", id, t.uid, k.ma, t.ngay, ghi, ai, Date.now()); return json({ ok: true }); }
    const b = await bangKiem(kho, k.ma); if (!b) return loi('Bảng kiểm thực hành chưa được duyệt đủ nên chưa chấm được.', 409);
    const d = t.diem || {}; if (b.tc.some((x) => !Number.isInteger(d[x.ma]) || d[x.ma] < 0 || d[x.ma] > toiDa(x))) return loi('Xin chấm đủ các tiêu chí, mỗi tiêu chí là số nguyên, không quá điểm tối đa.');
    if (t.ky !== true) return loi('Xin đánh dấu xác nhận đã trực tiếp giám sát.');
    const diem = b.tc.map((x) => ({ ten: x.ten, ty: x.trong_yeu, d: d[x.ma], ...(x.he_so !== undefined && { m: x.toi_da }) })), tong = le1(b.tc.reduce((n, x) => n + d[x.ma] * heSo(x), 0)), dat = tong >= b.dat && b.tc.every((x) => !x.trong_yeu || d[x.ma] === toiDa(x)) ? 1 : 0;
    await kho.run("INSERT INTO kh_thuc_hanh(id,user_id,khoa,ngay,tt,diem,tong,toi_da,dat,ghi,boi,luc) VALUES(?,?,?,?,'ky',?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET ngay=excluded.ngay, tt='ky', diem=excluded.diem, tong=excluded.tong, toi_da=excluded.toi_da, dat=excluded.dat, ghi=excluded.ghi, boi=excluded.boi, luc=excluded.luc", id, t.uid, k.ma, t.ngay, JSON.stringify(diem), tong, b.toi_da, dat, ghi, ai, Date.now());
    return json({ ok: true, tong, dat });
  }
  if (viec === 'bo-hen') { await kho.run("DELETE FROM kh_thuc_hanh WHERE id=? AND khoa=? AND tt='hen'", String(t.id || ''), k.ma); return json({ ok: true }); }
  return loi('Không có chức năng này.', 404);
}
// Sửa chữ của phần thêm: chỉ thay những ô chữ đang có ("loi", "ds.3.goi_y"); mã, cặp số giữ nguyên
function suaPT(cu, chuMoi) {
  const m = JSON.parse(JSON.stringify(cu)); for (const [k, v] of Object.entries(chuMoi || {})) { const p = k.match(/^(?:ds\.(\d+)\.)?([a-z_]+)$/); if (!p) continue; const o = p[1] === undefined ? m : m.ds[+p[1]]; if (o && CHU_PT.includes(p[2]) && typeof o[p[2]] === 'string') o[p[2]] = chu(v, p[1] === undefined ? 1500 : 600); }
  return m;
}
async function datDuyet(kho, r, kq, ghi, ai) {
  if (kq === 'duyet') await kho.run("UPDATE kh_muc SET tt='cu' WHERE khoa=? AND loai=? AND ma=? AND pb<? AND tt='duyet'", r.khoa, r.loai, r.ma, r.pb);  // bản duyệt trước nghỉ, chỉ một bản được dùng
  await kho.run('UPDATE kh_muc SET tt=?, ghi=?, duyet_boi=?, duyet_luc=? WHERE khoa=? AND loai=? AND ma=? AND pb=?', kq, chu(ghi, 600), kq === 'cho' ? null : ai, kq === 'cho' ? null : Date.now(), r.khoa, r.loai, r.ma, r.pb);
  await ghiLog(kho, r.khoa, r.ma, r.pb, { duyet: 'Duyệt', sua: 'Ghi cần sửa', cho: 'Đưa về chờ duyệt' }[kq], ghi, ai);
}
async function themBan(kho, k, loai, d, cu, viec, ghi, ai, stt) {
  const pb = ((await kho.all('SELECT MAX(pb) AS m FROM kh_muc WHERE khoa=? AND loai=? AND ma=?', k, loai, d.ma))[0].m || 0) + 1;
  if (cu) await kho.run('UPDATE kh_muc SET hien_tai=0 WHERE khoa=? AND loai=? AND ma=?', k, loai, d.ma);
  await kho.run("INSERT INTO kh_muc(khoa,loai,ma,pb,hien_tai,stt,data,tt,nguon,nguon_ghi,tao_boi,tao_luc) VALUES(?,?,?,?,1,?,?,'cho',?,?,?,?)", k, loai, d.ma, pb, stt ?? cu.stt, JSON.stringify(d), cu ? cu.nguon : 'chua', cu ? cu.nguon_ghi : '', ai, Date.now());
  if (cu) await ghiLog(kho, k, d.ma, pb, viec, ghi, ai);
  return pb;
}
// Nhập lại bao nhiêu lần cũng ra một kết quả: mục y hệt thì giữ cả phần đã duyệt, mục khác thì thêm bản mới chờ duyệt, tệp cũ không đè bản Thầy đã sửa.
// "quyet_dinh" (Thầy duyệt trên bản xem thử) chỉ ghi nhận khi Admin đánh dấu đồng ý, và chỉ với mục đúng y nội dung Thầy đã xem.
async function nhapKhoa(kho, t, ai, nhomHoc) {
  const d = docKhoa(t.tep), de = d.sai.length ? null : deCuaKhoa(t.tep); if (d.sai.length) return loi('Tệp chưa đúng, chưa nhập mục nào.', 422, { sai: d.sai.slice(0, 50), so_sai: d.sai.length });
  let cauHoi = null; if (de) { const r = await qtNganHang(kho, 'nhap', 'POST', { tep: de, xem: true }, ai), x = await r.json(); if (!r.ok) return loi('Phần câu hỏi trong tệp chưa đúng, chưa nhập mục nào.', 422, { sai: x.sai || [x.loi] }); cauHoi = { moi: x.moi, doi: x.doi.length, giu: x.giu }; }
  const co = new Map(); for (const r of await kho.all('SELECT * FROM kh_muc WHERE khoa=?', d.ma)) { const i = r.loai + '|' + r.ma; if (!co.has(i)) co.set(i, []); co.get(i).push(r); }
  const moi = [], doi = [], cu = []; let giu = 0;
  for (const l of LOAI) d.muc[l].forEach((x, i) => { const b = co.get(l + '|' + x.ma), s = JSON.stringify(x), ht = b && b.find((y) => y.hien_tai); if (!b) moi.push([l, x, null, i]); else if (ht.data === s) giu++; else if (b.some((y) => y.data === s)) cu.push(x.ma); else doi.push([l, x, ht, i]); });
  const qd = ds(t.tep.quyet_dinh && t.tep.quyet_dinh.ds).slice(0, 2000).filter((x) => x && LOAI.includes(x.loai) && (['duyet', 'sua'].includes(x.kq) || NGUON.includes(x.nguon)));
  const ra = { ma: d.ma, ten: d.ten, phien_ban: d.phien_ban, so: { phan: d.data.module.length, bai: d.muc.bai.length, tc: d.muc.tc.length, dm: d.muc.dm.length, ...(d.muc.pt.length && { pt: d.muc.pt.length }), cau: de ? de.questions.length : 0 }, moi: moi.length, doi: doi.map((x) => x[1].ma), giu, ban_cu: cu, bo_co_duyet: d.trong_tep, cau_hoi: cauHoi, quyet_dinh: { duyet: qd.filter((x) => x.kq === 'duyet').length, sua: qd.filter((x) => x.kq === 'sua').length } };
  if (t.xem) return json(ra);
  await kho.run('INSERT INTO kh_khoa(ma,ten,phien_ban,data,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(ma) DO UPDATE SET ten=excluded.ten, phien_ban=excluded.phien_ban, data=excluded.data, updated_at=excluded.updated_at', d.ma, d.ten, d.phien_ban, JSON.stringify(d.data), Date.now());
  if (d.nhom) { await kho.run('UPDATE kh_khoa SET nhom=? WHERE ma=?', d.nhom.ma, d.ma); await nhomHoc(d.nhom); }
  for (const [l, x, c, i] of [...moi, ...doi]) await themBan(kho, d.ma, l, x, c, 'Nhập bản mới từ tệp', '', ai, i);
  if (moi.length || doi.length) await ghiLog(kho, d.ma, '', null, 'Nhập tệp', `Bản ${d.phien_ban}: ${moi.length} mục mới, ${doi.length} mục đổi, ${giu} mục giữ nguyên`, ai);
  if (de) await qtNganHang(kho, 'nhap', 'POST', { tep: { ...de, quyet_dinh: t.tep.quyet_dinh_cau }, nhan_duyet: !!t.nhan_duyet }, ai);
  ra.da_ghi_nhan = 0; ra.khong_khop = [];
  if (t.nhan_duyet) for (const x of qd) {
    const r = (await kho.all('SELECT * FROM kh_muc WHERE khoa=? AND loai=? AND ma=? AND hien_tai=1', d.ma, x.loai, String(x.ma || '')))[0];
    if (!r || (await dauMuc(r.loai, JSON.parse(r.data))) !== x.dau) { ra.khong_khop.push(String(x.ma || '')); continue; }
    if (r.tt !== 'cho') continue;
    if (['duyet', 'sua'].includes(x.kq)) { await datDuyet(kho, r, x.kq, x.ghi, ai); ra.da_ghi_nhan++; }
    if (r.loai === 'dm' && NGUON.includes(x.nguon) && !coLieu(x.nguon_ghi)) await kho.run('UPDATE kh_muc SET nguon=?, nguon_ghi=? WHERE khoa=? AND loai=? AND ma=? AND pb=?', x.nguon, chu(x.nguon_ghi, 600), d.ma, r.loai, r.ma, r.pb);
  }
  return json(ra);
}
