// Thẻ do Học viện cấp: thẻ học viên, thẻ thành viên (Thầy Nhơn giao 02/01/2027, đặc tả SKTT Card Security v1.0). Chạy trong Durable Object ThucHanh.
// - Chủ thẻ:  the/cua-toi, the/thanh-vien, the/chia-se   · luôn lọc theo user_id của phiên.
// KHÓA THÔNG TIN (Thầy Nhơn dặn 02/01/2027): thẻ ra đúng như hồ sơ đăng ký. Chủ thẻ không sửa được gì trên thẻ, kể cả tên và ảnh; chỉ quản trị sửa (sua, anh), có ghi lý do. Chủ thẻ chỉ chọn cho hay không cho người quét mã thấy tên, ảnh (chia-se).
// - Quản trị: qt/the/*                            · mỗi việc một quyền riêng (QUYEN), Admin '*' có đủ.
// - Công khai: the/xac-thuc/<mã>                  · trang HTML, không đăng nhập, tra bằng mã ngẫu nhiên 24 byte, không tra được bằng số thẻ.
// Mỗi lần đổi điều đã ký là một bản mới (the_ban) ký lại bằng Ed25519; bản cũ giữ nguyên, số thẻ không đổi. Trang xác thực luôn đọc bản mới nhất.
// KHÓA: máy chủ tự sinh một lần khi cấp thẻ đầu tiên, giữ ở bảng the_khoa_ky; khóa không bao giờ ra khỏi máy chủ, đừng trả về trình duyệt, đừng ghi log.
// Chạy thử trên máy riêng thì dùng biến THE_KHOA, sinh bằng kiem-thu/the/tao-khoa.mjs (có khóa trong bảng thì bảng thắng).
// ĐƠN VÀ TỰ CẤP (Thầy Nhơn dặn 02/01/2027): người dùng tự do không có thẻ. Ai đăng ký thành viên hoặc học viên thì vào danh sách chờ; Thầy chỉ bấm Cấp thẻ hoặc Không cấp, thẻ tự ra đúng loại, ai đăng ký trước số nhỏ hơn. Học viên có bước hai: xác nhận tốt nghiệp. Xem tuCap.
//   {"hien":"<mã khóa đang dùng>","ma":"<32 byte base64url, mã hóa đường dẫn>","ds":{"<mã khóa>":{"x":"…","d":"…","thu_hoi":false}}}
//   Đổi khóa: thêm khóa mới vào ds, đổi "hien", giữ khóa cũ (bỏ "d" cũng được) để thẻ cũ vẫn xác thực. Lộ khóa: đặt thu_hoi:true rồi bấm "Ký lại" từng thẻ.
//   Mã khóa bắt đầu bằng "thu-" là khóa thử: mọi thẻ và trang xác thực tự ghi MẪU – KHÔNG CÓ GIÁ TRỊ XÁC THỰC.
// Định dạng chữ ký trùng kiem-thu/the/card-security.mjs (tệp tham chiếu Thầy gửi): cùng thứ tự trường, đừng đổi khi còn schema v1.
import { dsNhom, qtChuyenSau, vaiCua, xinVai } from './chuyen-sau.js';
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => (typeof v === 'string' ? v : '').normalize('NFC').replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);
const nayISO = () => new Date().toISOString();
export const ngayVN = (d = new Date()) => new Date(+d + 7 * 36e5).toISOString().slice(0, 10);  // Việt Nam không đổi giờ theo mùa

export const LOAI = { HV: 'STUDENT', CD: 'COMMUNITY', DH: 'COMPANION', HLV: 'COACH' };
const TEN_LOAI = { STUDENT: 'Thẻ học viên', COMMUNITY: 'Thẻ thành viên', COMPANION: 'Thẻ đồng hành', COACH: 'Thẻ giảng viên' };
const MAU_LOAI = { CD: 'COMMUNITY', DH: 'COMPANION', HLV: 'COACH' };   // thẻ học viên lấy màu theo khóa học
// Màu thẻ Thầy Nhơn đã duyệt cho cấp. Duyệt thêm màu nào thì thêm vào đây, làm nền bằng anh-goc/the-hoc-vien/tao_nen.py và khai MAU trong site/assets/the/the-sktt.js.
export const THE_MO = new Set(['YOGA', 'COMMUNITY']);
const QUYEN = { '': 'the_xem', khoa: 'the_cap', cap: 'the_cap', don: '*', 'tot-nghiep': 'the_tot_nghiep', 'bo-tot-nghiep': 'the_tot_nghiep', sua: 'the_ho_so', anh: 'the_ho_so', 'ky-lai': 'the_ho_so', 'thu-hoi': 'the_thu_hoi', 'doi-ma': 'the_thu_hoi' };
// Nhóm học trong app → màu thẻ và tên khóa in trên thẻ khi Thầy chưa chọn khóa nào. rieng: nhóm một mình một màu, nên lấy luôn khóa gần nhất cùng màu.
const NHOM = { ytl: { mau: 'YOGA', ten: 'Yoga trị liệu 100H', rieng: 1 }, yhct: { mau: 'YHCT', ten: 'Xoa bóp ấn huyệt' }, tn: { mau: 'YHCT', ten: 'Chăm sóc sức khỏe tự nhiên' } };
const ANH_TOI_DA = 160000, WEB = 'https://nguyenquynhon.com';

export const THE_SQL = `
-- Thẻ do Học viện cấp (02/01/2027): số thẻ, từng bản đã ký, nhật ký thay đổi, khóa học, ảnh trên thẻ
CREATE TABLE IF NOT EXISTS the_so (
  loai TEXT PRIMARY KEY,
  so INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS the_khoa (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  mau TEXT NOT NULL,
  bat_dau TEXT,
  luc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS the_the (
  card_id TEXT PRIMARY KEY,
  user_id TEXT,
  loai TEXT NOT NULL,
  khoa TEXT NOT NULL DEFAULT '',
  ban INTEGER NOT NULL,
  ma_bam TEXT NOT NULL UNIQUE,
  ma_kin TEXT NOT NULL,
  thu_hoi INTEGER NOT NULL DEFAULT 0,
  cong_khai INTEGER NOT NULL DEFAULT 0,
  cong_anh INTEGER NOT NULL DEFAULT 0,
  luc TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_the_mot ON the_the(user_id, loai, khoa) WHERE thu_hoi=0;
CREATE TABLE IF NOT EXISTS the_ban (
  card_id TEXT NOT NULL,
  ban INTEGER NOT NULL,
  du_lieu TEXT NOT NULL,
  chu_ky TEXT NOT NULL,
  luc TEXT NOT NULL,
  PRIMARY KEY (card_id, ban)
);
CREATE TABLE IF NOT EXISTS the_nhat_ky (
  id INTEGER PRIMARY KEY,
  card_id TEXT NOT NULL,
  viec TEXT NOT NULL,
  truoc TEXT,
  sau TEXT,
  ly_do TEXT NOT NULL DEFAULT '',
  ai TEXT NOT NULL,
  luc TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_the_nhat_ky ON the_nhat_ky(card_id, id);
CREATE TABLE IF NOT EXISTS the_anh (
  user_id TEXT PRIMARY KEY,
  bam TEXT NOT NULL,
  kieu TEXT NOT NULL,
  du_lieu TEXT NOT NULL,
  luc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS the_khoa_ky (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  du_lieu TEXT NOT NULL,
  luc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS the_don (
  id INTEGER PRIMARY KEY,
  user_id TEXT NOT NULL,
  vai TEXT NOT NULL,
  loai TEXT NOT NULL,
  so INTEGER,
  tt TEXT NOT NULL DEFAULT 'cho',
  luc INTEGER NOT NULL,
  xu_luc INTEGER,
  xu_boi TEXT,
  the TEXT,
  UNIQUE (user_id, vai)
);
`;

// ---- mật mã (Web Crypto, không tự viết thuật toán) ----
const chuB = (s) => new TextEncoder().encode(s), u64 = (b) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const tu64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
const bam = async (b) => hex(await crypto.subtle.digest('SHA-256', typeof b === 'string' ? chuB(b) : b));
const RE_MA = /^[A-Za-z0-9_-]{32}$/;
const TRUONG = ['schemaVersion', 'issuer', 'keyId', 'cardId', 'revision', 'kind', 'theme', 'name', 'programId', 'programName', 'startedOn', 'completedOn', 'validUntil', 'graduation', 'state', 'issuedAt', 'tokenHash', 'avatarDigest'];
const ngayDung = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s) && !Number.isNaN(Date.parse(s)) && new Date(s + 'T00:00:00Z').toISOString().slice(0, 10) === s;

export function kiemThe(c) {  // trả lời lỗi bằng tiếng Việt, '' là đúng
  if (!c || c.schemaVersion !== 1 || c.issuer !== 'SKTT-VIET' || !/^[A-Za-z0-9_-]{1,32}$/.test(c.keyId || '')) return 'Bản ghi thẻ không hợp lệ.';
  const loai = Object.keys(LOAI).find((k) => LOAI[k] === c.kind), hv = c.kind === 'STUDENT';
  if (!loai || !new RegExp(`^SKTT-${loai}-\\d{6,}$`).test(c.cardId || '') || !Number.isSafeInteger(c.revision) || c.revision < 1) return 'Số thẻ không hợp lệ.';
  if (!['YOGA', 'YHCT', 'COMMUNITY', 'COMPANION', 'COACH'].includes(c.theme) || !['ACTIVE', 'REVOKED'].includes(c.state)) return 'Loại thẻ không hợp lệ.';
  if (typeof c.name !== 'string' || !c.name.trim() || c.name.length > 160 || c.name !== c.name.normalize('NFC')) return 'Xin ghi họ tên.';
  for (const k of ['startedOn', 'completedOn', 'validUntil']) if (c[k] !== null && !ngayDung(c[k])) return 'Ngày chưa đúng.';
  if (hv ? !c.programId || !c.programName || !c.startedOn || !['IN_PROGRESS', 'GRADUATED'].includes(c.graduation) : c.graduation !== 'NOT_APPLICABLE') return hv ? 'Thẻ học viên cần khóa học và ngày bắt đầu.' : 'Chỉ thẻ học viên có xác nhận tốt nghiệp.';
  if ((c.graduation === 'GRADUATED') !== (c.completedOn !== null)) return 'Chỉ người đã tốt nghiệp mới có ngày hoàn thành.';
  // Tệp tham chiếu so với ngày UTC nên từ 0 đến 7 giờ sáng sẽ từ chối nhầm; ở đây so theo ngày Việt Nam, đúng đặc tả.
  if (c.completedOn && (c.completedOn < c.startedOn || c.completedOn > ngayVN(new Date(c.issuedAt)))) return 'Ngày hoàn thành phải sau ngày bắt đầu và không quá hôm nay.';
  if (c.validUntil && c.startedOn && c.validUntil < c.startedOn) return 'Ngày hết hạn phải sau ngày bắt đầu.';
  if (c.kind === 'COMPANION' && (!c.startedOn || !c.validUntil)) return 'Thẻ đồng hành cần ngày bắt đầu và ngày hết hạn.';
  if (!/^[0-9a-f]{64}$/.test(c.tokenHash || '') || (c.avatarDigest !== null && !/^[0-9a-f]{64}$/.test(c.avatarDigest || ''))) return 'Bản ghi thẻ không hợp lệ.';
  return '';
}
const goi = (c) => chuB(JSON.stringify(['SKTT-CARD-SIGNATURE-V1', ...TRUONG.map((k) => c[k])]));
export function docKhoa(s) {
  try { const k = typeof s === 'string' ? JSON.parse(s) : s, h = k.ds[k.hien]; return h && h.x && h.d && !h.thu_hoi && tu64(k.ma).length === 32 ? k : null; } catch (e) { return null; }
}
const layKhoa = async (kho, bien) => { const r = (await kho.all('SELECT du_lieu FROM the_khoa_ky WHERE id=1'))[0]; return docKhoa(r ? r.du_lieu : bien); };
async function batKhoa(kho) {   // sinh khóa thật một lần duy nhất; đã có thì giữ nguyên
  const { x, d } = await crypto.subtle.exportKey('jwk', (await crypto.subtle.generateKey({ name: 'Ed25519' }, true, ['sign', 'verify'])).privateKey), hien = 'sktt-' + ngayVN().slice(0, 7);
  await kho.run('INSERT OR IGNORE INTO the_khoa_ky(id,du_lieu,luc) VALUES(1,?,?)', JSON.stringify({ hien, ma: u64(crypto.getRandomValues(new Uint8Array(32))), ds: { [hien]: { x, d } } }), nayISO());
}
// Khóa để cấp thẻ: chưa có thì sinh. Biến THE_KHOA có mà hỏng thì đứng yên, không tự sinh khóa khác.
async function canKhoa(kho, bien) { const k = await layKhoa(kho, bien); if (k || bien) return k; await batKhoa(kho); return layKhoa(kho); }
async function ky(khoa, c) {
  const h = khoa.ds[khoa.hien], k = await crypto.subtle.importKey('jwk', { kty: 'OKP', crv: 'Ed25519', x: h.x, d: h.d }, { name: 'Ed25519' }, false, ['sign']);
  return u64(await crypto.subtle.sign('Ed25519', k, goi(c)));
}
export async function dungChuKy(khoa, c, chuKy) {
  try {
    const h = khoa.ds[c.keyId]; if (!h || h.thu_hoi || !/^[A-Za-z0-9_-]{86}$/.test(chuKy) || kiemThe(c)) return false;
    const k = await crypto.subtle.importKey('jwk', { kty: 'OKP', crv: 'Ed25519', x: h.x }, { name: 'Ed25519' }, false, ['verify']);
    return await crypto.subtle.verify('Ed25519', k, tu64(chuKy), goi(c));
  } catch (e) { return false; }
}
const khoaKin = (khoa) => crypto.subtle.importKey('raw', tu64(khoa.ma), 'AES-GCM', false, ['encrypt', 'decrypt']);
async function maMoi(khoa, the) {
  const ma = u64(crypto.getRandomValues(new Uint8Array(24))), iv = crypto.getRandomValues(new Uint8Array(12));
  return { ma, ma_bam: await bam(ma), ma_kin: u64(iv) + '.' + u64(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: chuB(the) }, await khoaKin(khoa), chuB(ma))) };
}
async function moMa(khoa, r) {
  const [iv, d] = r.ma_kin.split('.'); return new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: tu64(iv), additionalData: chuB(r.card_id) }, await khoaKin(khoa), tu64(d)));
}
const dauAn = async (c) => { const s = await bam(`SKTT-ART-V1:${c.cardId}:${c.revision}:${c.tokenHash}`); return { seed: s, shortCode: s.slice(0, 12).toUpperCase().match(/.{4}/g).join('-') }; };
const trangThai = (c) => (c.state === 'REVOKED' ? 'REVOKED' : c.validUntil && ngayVN() > c.validUntil ? 'EXPIRED' : 'VALID');
const laThu = (c) => c.keyId.startsWith('thu-');

// ---- đọc, ghi ----
const CHON = 'SELECT t.*, b.du_lieu, b.chu_ky FROM the_the t JOIN the_ban b ON b.card_id=t.card_id AND b.ban=t.ban';
const mot = async (kho, dk, ...p) => { const r = (await kho.all(`${CHON} WHERE ${dk}`, ...p))[0]; return r && { ...r, c: JSON.parse(r.du_lieu) }; };
const nhatKy = (kho, the, viec, truoc, sau, lyDo, ai) => kho.run('INSERT INTO the_nhat_ky(card_id,viec,truoc,sau,ly_do,ai,luc) VALUES(?,?,?,?,?,?,?)', the, viec, truoc && JSON.stringify(truoc), sau && JSON.stringify(sau), lyDo || '', ai, nayISO());
// Ghi một bản mới đã ký. Hai người cùng sửa một lúc: bản sau trùng số bản nên bị từ chối, không đè lên nhau.
async function banMoi(kho, khoa, r, doi, viec, lyDo, ai, ma) {
  const c = { ...r.c, ...doi, keyId: khoa.hien, revision: r.ban + 1, issuedAt: nayISO() }, sai = kiemThe(c); if (sai) return loi(sai);
  const k = await ky(khoa, c);
  if ((await kho.all('SELECT ban FROM the_the WHERE card_id=?', r.card_id))[0]?.ban !== r.ban) return loi('Thẻ vừa được sửa ở nơi khác. Xin tải lại rồi làm lại.', 409);
  await kho.run('INSERT INTO the_ban(card_id,ban,du_lieu,chu_ky,luc) VALUES(?,?,?,?,?)', r.card_id, c.revision, JSON.stringify(c), k, c.issuedAt);
  await kho.run('UPDATE the_the SET ban=?, thu_hoi=?, ma_bam=?, ma_kin=? WHERE card_id=?', c.revision, c.state === 'REVOKED' ? 1 : 0, ma ? ma.ma_bam : r.ma_bam, ma ? ma.ma_kin : r.ma_kin, r.card_id);
  const truoc = Object.fromEntries(Object.keys(doi).map((x) => [x, r.c[x]]));
  await nhatKy(kho, r.card_id, viec, truoc, doi, lyDo, ai);
  return json({ ok: true, the: r.card_id, ban: c.revision });
}
const anhCua = async (kho, uid) => (await kho.all('SELECT bam,kieu,du_lieu FROM the_anh WHERE user_id=?', uid))[0];
// Kiểm và giữ ảnh; trả về dấu băm, null là ảnh không dùng được
async function giuAnh(kho, uid, s) {
  const m = /^data:image\/(jpeg|webp);base64,([A-Za-z0-9+/]+={0,2})$/.exec(typeof s === 'string' && s.length < ANH_TOI_DA * 1.4 ? s : ''); if (!m) return null;
  let b; try { b = Uint8Array.from(atob(m[2]), (c) => c.charCodeAt(0)); } catch (e) { return null; }
  const dung = m[1] === 'jpeg' ? b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff : String.fromCharCode(...b.slice(0, 4), ...b.slice(8, 12)) === 'RIFFWEBP'; if (!dung || b.length > ANH_TOI_DA) return null;
  const k = await bam(b); await kho.run('INSERT INTO the_anh(user_id,bam,kieu,du_lieu,luc) VALUES(?,?,?,?,?) ON CONFLICT(user_id) DO UPDATE SET bam=excluded.bam, kieu=excluded.kieu, du_lieu=excluded.du_lieu, luc=excluded.luc', uid, k, 'image/' + m[1], m[2], nayISO()); return k;
}
const LOI_ANH = 'Ảnh chưa đúng hoặc quá lớn. Xin chọn ảnh khác.';
const theDangCo = async (kho, uid) => (await kho.all(`${CHON} WHERE t.user_id=? AND t.thu_hoi=0 ORDER BY t.luc`, uid)).map((r) => ({ ...r, c: JSON.parse(r.du_lieu) }));
const anhURL = (a, c) => (a && c.avatarDigest === a.bam ? `data:${a.kieu};base64,${a.du_lieu}` : null);
// Điều cần để vẽ thẻ. Chỉ trả cho chủ thẻ và người quản trị.
async function choVe(khoa, r, anh) {
  const ok = await dungChuKy(khoa, r.c, r.chu_ky), c = r.c;
  return { cardId: c.cardId, revision: c.revision, kind: c.kind, theme: c.theme, name: c.name, programName: c.programName, startedOn: c.startedOn, completedOn: c.completedOn, validUntil: c.validUntil, graduation: c.graduation, issuedAt: c.issuedAt,
    tt: ok ? trangThai(c) : 'INVALID', mau: laThu(c), dau: await dauAn(c), url: `${WEB}/the/xac-thuc/${await moMa(khoa, r)}`, anh: anhURL(anh, c), cong_khai: r.cong_khai, cong_anh: r.cong_anh };
}

// ---- quản trị ----
export async function qtThe(kho, viec, phuong, t, { khoaThe, quyen = [], ai = 'Admin' } = {}) {
  const co = (q) => quyen.includes('*') || quyen.includes(q);
  if (!Object.hasOwn(QUYEN, viec) || phuong !== (viec ? 'POST' : 'GET')) return viec === 'xem' && phuong === 'POST' ? (co('the_xem') ? xemThe(kho, await layKhoa(kho, khoaThe), t) : loi('Tài khoản này chưa được giao việc xem thẻ.', 403)) : loi('Không có chức năng này.', 404);
  if (!co(QUYEN[viec])) return loi('Tài khoản này chưa được giao việc ấy.', 403);
  const khoa = await canKhoa(kho, khoaThe);
  if (!viec) {
    await nhanDon(kho);
    const ds = (await kho.all(`${CHON} WHERE t.user_id IS NOT NULL ORDER BY t.luc DESC, t.card_id DESC LIMIT 2000`)).map((r) => { const c = JSON.parse(r.du_lieu); return { the: r.card_id, uid: r.user_id, loai: r.loai, khoa: r.khoa, ten: c.name, ten_khoa: c.programName, bat_dau: c.startedOn, xong: c.completedOn, han: c.validUntil, tn: c.graduation, tt: trangThai(c), ban: r.ban, khoa_ky: c.keyId }; });
    return json({ mo: !!khoa, thu: !!khoa && khoa.hien.startsWith('thu-'), mau: [...THE_MO], quyen: Object.values(QUYEN).filter((q, i, a) => a.indexOf(q) === i && co(q)), khoa: await kho.all('SELECT ma,ten,mau,bat_dau FROM the_khoa ORDER BY luc DESC'), ds,
      don: (await kho.all("SELECT d.id,d.user_id AS uid,d.vai,d.loai,d.so,d.tt,d.luc,u.ten_hien_thi AS ten,u.ten_dang_nhap AS dn,v.hoc,a.user_id IS NOT NULL AS co_anh FROM the_don d JOIN users u ON u.id=d.user_id LEFT JOIN app_vai_tro v ON v.user_id=d.user_id AND v.vai=d.vai LEFT JOIN the_anh a ON a.user_id=d.user_id WHERE d.the IS NULL ORDER BY d.luc,d.id LIMIT 2000")).map((d) => [d, ds.find((x) => x.uid === d.uid && x.tt !== 'REVOKED')]).map(([d, co]) => ({ ...d, ten: co ? co.ten : d.ten, co_anh: !co && !!d.co_anh, mau: d.loai === 'HV' ? NHOM[d.vai].mau : MAU_LOAI[d.loai] })), nhom: Object.fromEntries((await dsNhom(kho)).map((n) => [n.ma, n.ten])),
      nguoi: await kho.all("SELECT id AS uid, ten_hien_thi AS ten, ten_dang_nhap AS dn FROM users ORDER BY created_at DESC LIMIT 3000") });
  }
  if (viec === 'khoa') {
    const ten = chu(t.ten, 80); if (!ten) return loi('Xin ghi tên khóa học.');
    if (!['YOGA', 'YHCT'].includes(t.mau) || !THE_MO.has(t.mau)) return loi('Màu thẻ này Thầy Nhơn chưa duyệt.');
    if (t.bat_dau && !ngayDung(t.bat_dau)) return loi('Ngày bắt đầu chưa đúng.');
    if ((await kho.all('SELECT 1 FROM the_khoa WHERE ten=? AND COALESCE(bat_dau,\'\')=?', ten, t.bat_dau || '')).length) return loi('Đã có khóa này rồi.', 409);
    const ma = 'kh-' + crypto.randomUUID().slice(0, 8);
    await kho.run('INSERT INTO the_khoa(ma,ten,mau,bat_dau,luc) VALUES(?,?,?,?,?)', ma, ten, t.mau, t.bat_dau || null, nayISO()); return json({ ok: true, ma });
  }
  if (!khoa) return loi('Chưa đặt khóa ký thẻ trên máy chủ nên chưa cấp được.', 503);
  if (viec === 'cap') return capThe(kho, khoa, { ...t, so: 0 }, ai);
  if (viec === 'don') return xuDon(kho, khoaThe, t, ai);
  const r = await mot(kho, 't.card_id=?', String(t.the || '')); if (!r || !r.user_id) return loi('Không tìm thấy thẻ này.', 404);
  const lyDo = chu(t.ly_do, 200);
  if (r.c.state === 'REVOKED') return loi('Thẻ đã thu hồi, không sửa được nữa. Xin cấp thẻ mới.');
  if (!await dungChuKy(khoa, r.c, r.chu_ky) && viec !== 'ky-lai') return loi('Chữ ký của thẻ này không còn đúng. Xin kiểm tra lại trước khi sửa.', 409);
  if (viec === 'tot-nghiep') { if (r.c.kind !== 'STUDENT') return loi('Chỉ thẻ học viên có xác nhận tốt nghiệp.'); if (r.c.graduation === 'GRADUATED') return loi('Học viên này đã được xác nhận rồi.'); return banMoi(kho, khoa, r, { graduation: 'GRADUATED', completedOn: t.ngay || null }, viec, lyDo, ai); }
  if (!lyDo) return loi('Xin ghi lý do, để sau này còn đối chiếu.');
  if (viec === 'bo-tot-nghiep') return r.c.graduation === 'GRADUATED' ? banMoi(kho, khoa, r, { graduation: 'IN_PROGRESS', completedOn: null }, viec, lyDo, ai) : loi('Thẻ này chưa xác nhận tốt nghiệp.');
  if (viec === 'thu-hoi') return banMoi(kho, khoa, r, { state: 'REVOKED' }, viec, lyDo, ai);
  if (viec === 'doi-ma') { const m = await maMoi(khoa, r.card_id); return banMoi(kho, khoa, r, { tokenHash: m.ma_bam }, viec, lyDo, ai, m); }
  if (viec === 'ky-lai') return banMoi(kho, khoa, r, {}, viec, lyDo, ai);
  if (viec === 'anh') {   // một người một ảnh: đổi thì mọi thẻ đang dùng của người ấy ra bản mới, số thẻ giữ nguyên
    let b = null; if (t.bo === true) await kho.run('DELETE FROM the_anh WHERE user_id=?', r.user_id); else if (!(b = await giuAnh(kho, r.user_id, t.anh))) return loi(LOI_ANH);
    for (const x of await theDangCo(kho, r.user_id)) { if (x.c.avatarDigest === b || !await dungChuKy(khoa, x.c, x.chu_ky)) continue; const k = await banMoi(kho, khoa, x, { avatarDigest: b }, viec, lyDo, ai); if (!k.ok) return k; }
    return json({ ok: true, the: r.card_id });
  }
  const doi = {};   // sửa: chỉ ba ô này, không đụng tới tốt nghiệp hay trạng thái
  if ('ten' in t) doi.name = chu(t.ten, 160); if ('bat_dau' in t) doi.startedOn = t.bat_dau || null; if ('han' in t) doi.validUntil = t.han || null;
  for (const k of Object.keys(doi)) if (doi[k] === r.c[k]) delete doi[k];
  return Object.keys(doi).length ? banMoi(kho, khoa, r, doi, viec, lyDo, ai) : loi('Chưa có gì thay đổi.');
}
async function xemThe(kho, khoa, t) {
  if (t.don) { const d = (await kho.all('SELECT user_id FROM the_don WHERE id=?', +t.don || 0))[0], a = d && await anhCua(kho, d.user_id); return json({ anh: a ? `data:${a.kieu};base64,${a.du_lieu}` : null }); }   // ảnh người đăng ký gửi, để Thầy xem trước khi duyệt
  const r = khoa && await mot(kho, 't.card_id=?', String(t.the || '')); if (!r || !r.user_id) return loi('Không tìm thấy thẻ này.', 404);
  return json({ the: await choVe(khoa, r, await anhCua(kho, r.user_id)), nhat_ky: await kho.all('SELECT viec,truoc,sau,ly_do,ai,luc FROM the_nhat_ky WHERE card_id=? ORDER BY id DESC LIMIT 100', r.card_id) });
}
const laySo = async (kho, loai) => (await kho.all('INSERT INTO the_so(loai,so) VALUES(?,1) ON CONFLICT(loai) DO UPDATE SET so=so+1 RETURNING so', loai))[0].so;   // một lệnh duy nhất nên không bao giờ trùng
// t.so chỉ do theoDon đặt; đường gọi từ trình duyệt đã bỏ ô này
async function capThe(kho, khoa, t, ai) {
  const loai = Object.hasOwn(LOAI, t.loai) ? t.loai : ''; if (!loai) return loi('Xin chọn loại thẻ.');
  const u = (await kho.all('SELECT id,ten_hien_thi FROM users WHERE id=?', String(t.uid || '')))[0]; if (!u) return loi('Không tìm thấy người này.', 404);
  const kh = loai === 'HV' ? (await kho.all('SELECT * FROM the_khoa WHERE ma=?', String(t.khoa || '')))[0] : null; if (loai === 'HV' && !kh) return loi('Xin chọn khóa học.');
  const mau = kh ? kh.mau : MAU_LOAI[loai]; if (!THE_MO.has(mau)) return loi('Màu thẻ này Thầy Nhơn chưa duyệt nên chưa cấp được.');
  if (loai === 'HLV' && !(await vaiCua(kho, u.id)).some((v) => v.tt === 'duyet' && v.v === 'gv' && (!v.han || v.han > Date.now()))) return loi('Người này chưa được Thầy Nhơn công nhận vai trò giảng viên.');
  const trung = async () => (await kho.all('SELECT card_id FROM the_the WHERE user_id=? AND loai=? AND khoa=? AND thu_hoi=0', u.id, loai, kh ? kh.ma : ''))[0];
  const cu = await trung(); if (cu) return loi(`Người này đã có thẻ ${cu.card_id}.`, 409);
  const anh = await anhCua(kho, u.id), c = { schemaVersion: 1, issuer: 'SKTT-VIET', keyId: khoa.hien, cardId: `SKTT-${loai}-000000`, revision: 1, kind: LOAI[loai], theme: mau, name: chu(t.ten, 160) || (await theDangCo(kho, u.id))[0]?.c.name || chu(u.ten_hien_thi, 160), programId: kh ? kh.ma : null, programName: kh ? kh.ten : null,
    startedOn: t.bat_dau || (kh && kh.bat_dau) || (loai === 'HV' ? null : ngayVN()), completedOn: null, validUntil: t.han || null, graduation: loai === 'HV' ? 'IN_PROGRESS' : 'NOT_APPLICABLE', state: 'ACTIVE', issuedAt: nayISO(), tokenHash: '0'.repeat(64), avatarDigest: anh ? anh.bam : null };
  const sai = kiemThe(c); if (sai) return loi(sai);   // kiểm trước khi lấy số, để không bỏ phí số thẻ
  const so = t.so || await laySo(kho, loai);
  c.cardId = `SKTT-${loai}-${String(so).padStart(6, '0')}`; const m = await maMoi(khoa, c.cardId); c.tokenHash = m.ma_bam; const k = await ky(khoa, c);
  if (await trung()) return loi('Người này vừa được cấp thẻ rồi.', 409);
  await kho.run('INSERT INTO the_the(card_id,user_id,loai,khoa,ban,ma_bam,ma_kin,luc) VALUES(?,?,?,?,1,?,?,?)', c.cardId, u.id, loai, kh ? kh.ma : '', m.ma_bam, m.ma_kin, c.issuedAt);
  await kho.run('INSERT INTO the_ban(card_id,ban,du_lieu,chu_ky,luc) VALUES(?,1,?,?,?)', c.cardId, JSON.stringify(c), k, c.issuedAt);
  await nhatKy(kho, c.cardId, 'cap', null, { name: c.name, programName: c.programName, startedOn: c.startedOn }, chu(t.ly_do, 200), ai);
  return json({ ok: true, the: c.cardId, ban: 1 });
}

// ---- đơn đăng ký và tự cấp ----
// Đơn lấy từ vai trò trong app (app_vai_tro). Vào trước giữ số trước: số thẻ giữ ngay lúc nhận đơn, xếp theo giờ đăng ký, không dùng lại.
// Cộng đồng và học viên: chờ Thầy bấm. Giảng viên và học viên Thầy đã duyệt ở mục App: coi như duyệt rồi. Gọi bao nhiêu lần cũng không ra đơn hay thẻ thứ hai.
async function nhanDon(kho, uid = '') {
  for (const v of await kho.all("SELECT v.user_id,v.vai,v.tt,v.xin_luc,v.duyet_luc FROM app_vai_tro v LEFT JOIN the_don d ON d.user_id=v.user_id AND d.vai=v.vai WHERE d.id IS NULL AND v.tt IN ('cho','duyet') AND (?='' OR v.user_id=?) ORDER BY v.xin_luc, v.rowid", uid, uid)) {
    const loai = v.vai === 'cong-dong' ? 'CD' : v.vai === 'gv' ? 'HLV' : Object.hasOwn(NHOM, v.vai) ? 'HV' : ''; if (!loai) continue;
    const moi = await kho.all('INSERT OR IGNORE INTO the_don(user_id,vai,loai,tt,luc) VALUES(?,?,?,?,?) RETURNING id', v.user_id, v.vai, loai, v.vai !== 'cong-dong' && v.tt === 'duyet' ? 'duyet' : 'cho', v.xin_luc || v.duyet_luc || Date.now());
    if (moi.length) await kho.run('UPDATE the_don SET so=? WHERE id=?', await laySo(kho, loai), moi[0].id);
  }
  // Từng không được cấp nay đăng ký lại ở app: đơn mở lại, giữ số cũ
  await kho.run("UPDATE the_don SET tt='cho' WHERE tt='khong' AND (?='' OR user_id=?) AND EXISTS(SELECT 1 FROM app_vai_tro v WHERE v.user_id=the_don.user_id AND v.vai=the_don.vai AND v.tt='cho' AND v.xin_luc>COALESCE(the_don.xu_luc,0))", uid, uid);
}
// Ra thẻ cho một đơn đã duyệt. Màu chưa được Thầy duyệt thì đơn nằm đó, mở màu rồi chủ thẻ vào trang thẻ là có.
async function theoDon(kho, khoaThe, d, { ten = '', khoa = '', lai = false, ai = 'tự động' } = {}) {
  const n = d.loai === 'HV' ? NHOM[d.vai] : null; if (!THE_MO.has(n ? n.mau : MAU_LOAI[d.loai])) return { cho_mau: true };
  const cu = d.the && (await kho.all('SELECT card_id,thu_hoi FROM the_the WHERE card_id=?', d.the))[0]; if (cu && (!cu.thu_hoi || !lai)) return { the: cu.card_id };
  const ngayDK = ngayVN(new Date(d.luc)), t = { uid: d.user_id, loai: d.loai, bat_dau: ngayDK, ten, so: cu ? 0 : d.so };
  if (n) {
    let kh = khoa ? (await kho.all('SELECT * FROM the_khoa WHERE ma=? AND mau=?', String(khoa), n.mau))[0] : n.rieng ? (await kho.all("SELECT * FROM the_khoa WHERE mau=? ORDER BY COALESCE(bat_dau,'') DESC, luc DESC LIMIT 1", n.mau))[0] : null;
    if (!kh) { await kho.run('INSERT OR IGNORE INTO the_khoa(ma,ten,mau,bat_dau,luc) VALUES(?,?,?,NULL,?)', 'kh-' + d.vai, n.ten, n.mau, nayISO()); kh = { ma: 'kh-' + d.vai }; }
    t.khoa = kh.ma; t.bat_dau = kh.bat_dau || ngayDK;
  }
  const k = await canKhoa(kho, khoaThe); if (!k) return { loi: 'Chưa cấp được thẻ lúc này.' };
  // đã có thẻ cùng loại cấp bằng tay từ trước thì nhận luôn thẻ ấy, không cấp thêm
  const san = (await kho.all('SELECT card_id FROM the_the WHERE user_id=? AND loai=? AND khoa=? AND thu_hoi=0', d.user_id, d.loai, t.khoa || ''))[0], k2 = san ? { ok: true, the: san.card_id } : await (await capThe(kho, k, t, ai)).json();
  if (k2.ok) await kho.run('UPDATE the_don SET the=? WHERE id=?', k2.the, d.id); return k2;
}
// Gọi sau khi đăng ký, sau khi Thầy duyệt vai trò ở mục App, và khi chủ tài khoản mở trang thẻ
export async function tuCap(kho, khoaThe, uid, { vai = '', tt = '', khoa = '', ai } = {}) {
  await nhanDon(kho, uid); if (vai && tt) await kho.run('UPDATE the_don SET tt=?, xu_luc=?, xu_boi=? WHERE user_id=? AND vai=?', tt, Date.now(), ai || '', uid, vai);
  for (const d of await kho.all("SELECT * FROM the_don WHERE user_id=? AND tt='duyet' AND (?='' OR vai=?) ORDER BY id", uid, vai, vai)) await theoDon(kho, khoaThe, d, { khoa, lai: !!tt, ai });
}
// Thầy bấm "Cấp thẻ" hoặc "Không cấp". Học viên: duyệt luôn quyền xem tài liệu của nhóm tới ngày đã chọn, khỏi duyệt hai nơi.
async function xuDon(kho, khoaThe, t, ai) {
  const d = (await kho.all('SELECT * FROM the_don WHERE id=?', +t.don || 0))[0]; if (!d) return loi('Không tìm thấy đơn này.', 404);
  const vaiTro = (x) => qtChuyenSau(kho, 'vai-tro', 'POST', { uid: d.user_id, vai: d.vai, ...x }, ai);
  if (t.cap !== true) {
    if ((await kho.all('SELECT 1 FROM the_the WHERE card_id=? AND thu_hoi=0', d.the || '')).length) return loi('Người này đã có thẻ. Muốn ngừng thẻ, xin dùng nút Thu hồi.', 409);
    if (d.loai === 'HV') await vaiTro({ tt: 'tu-choi' });
    await kho.run("UPDATE the_don SET tt='khong', xu_luc=?, xu_boi=? WHERE id=?", Date.now(), ai, d.id); return json({ ok: true });
  }
  const ten = chu(t.ten, 160) || (await theDangCo(kho, d.user_id))[0]?.c.name || chu((await kho.all('SELECT ten_hien_thi FROM users WHERE id=?', d.user_id))[0]?.ten_hien_thi, 160); if (!ten) return loi('Xin ghi họ tên in trên thẻ.');
  if (d.loai === 'HV') { const r = await vaiTro({ tt: 'duyet', han: t.han, ghi: 'Duyệt cùng lúc cấp thẻ' }); if (!r.ok) return r; }
  await kho.run("UPDATE the_don SET tt='duyet', xu_luc=?, xu_boi=? WHERE id=?", Date.now(), ai, d.id);
  if (t.bo_anh === true && !(await theDangCo(kho, d.user_id)).length) await kho.run('DELETE FROM the_anh WHERE user_id=?', d.user_id);
  const r = await theoDon(kho, khoaThe, d, { ten, khoa: t.khoa, lai: true, ai }); return r.loi ? loi(r.loi) : json({ ok: true, ...r });
}
// Thôi vai trò giảng viên thì thẻ giảng viên ngừng theo. Thẻ học viên ghi việc đã học nên giữ, cần thì Thầy thu hồi riêng.
export async function thoiGiangVien(kho, khoaThe, uid, ai) {
  const khoa = await layKhoa(kho, khoaThe); if (!khoa) return;
  for (const r of await kho.all(`${CHON} WHERE t.user_id=? AND t.loai='HLV' AND t.thu_hoi=0`, uid)) await banMoi(kho, khoa, { ...r, c: JSON.parse(r.du_lieu) }, { state: 'REVOKED' }, 'thu-hoi', 'Thôi vai trò giảng viên', ai);
}

// ---- chủ thẻ ----
export async function theCuaToi(kho, u, viec, phuong, t, { khoaThe } = {}) {
  if (viec === 'thanh-vien' && phuong === 'POST') {   // đăng ký cộng đồng hoặc học viên, chờ Thầy duyệt
    const ten = chu(t.ten, 60); if (ten.length < 2) return loi('Xin ghi họ tên in trên thẻ.'); if (t.dong_y !== true) return loi('Xin đánh dấu đồng ý trước khi đăng ký.');
    if (!['cong-dong', ...Object.keys(NHOM)].includes(t.vai)) return loi('Xin chọn cộng đồng hoặc học viên.'); if (t.vai !== 'cong-dong' && chu(t.hoc, 160).length < 3) return loi('Xin ghi khóa bạn đang học hoặc đã học.');
    // Tên và ảnh chỉ nhận khi chưa có gì được duyệt. Đã duyệt hoặc đã có thẻ thì khóa, gửi lên cũng bỏ qua.
    if (!(await kho.all("SELECT 1 FROM the_the WHERE user_id=? AND thu_hoi=0 UNION ALL SELECT 1 FROM the_don WHERE user_id=? AND tt='duyet' AND the IS NULL", u.id, u.id)).length) {
      if (t.anh && !await giuAnh(kho, u.id, t.anh)) return loi(LOI_ANH);
      await kho.run('UPDATE users SET ten_hien_thi=? WHERE id=?', ten, u.id);
    }
    await xinVai(kho, u.id, { vai: t.vai, hoc: t.hoc }); await tuCap(kho, khoaThe, u.id); if (t.vai === 'cong-dong') await kho.run("UPDATE the_don SET tt='cho' WHERE user_id=? AND vai='cong-dong' AND tt='khong'", u.id);
    return json({ ok: true });
  }
  if (viec === 'cua-toi' && phuong === 'GET') await tuCap(kho, khoaThe, u.id);
  const khoa = await layKhoa(kho, khoaThe);
  if (viec === 'cua-toi' && phuong === 'GET') {
    const nhom = (await dsNhom(kho)).filter((n) => Object.hasOwn(NHOM, n.ma)).map((n) => ({ ma: n.ma, ten: n.ten })), them = { ten: u.ten_hien_thi || '', nhom, don: await kho.all('SELECT vai,loai,tt FROM the_don WHERE user_id=? AND the IS NULL ORDER BY id', u.id) };
    if (!khoa) return json({ mo: false, the: [], ...them });
    const anh = await anhCua(kho, u.id), ds = [];
    for (const r of await kho.all(`${CHON} WHERE t.user_id=? ORDER BY t.thu_hoi, t.luc DESC`, u.id)) ds.push(await choVe(khoa, { ...r, c: JSON.parse(r.du_lieu) }, anh));
    return json({ mo: true, co_anh: !!anh, the: ds, ...them });
  }
  if (!khoa) return loi('Chưa có thẻ nào.', 404);
  if (phuong !== 'POST') return loi('Không có chức năng này.', 404);
  if (viec === 'chia-se') {
    const r = await mot(kho, 't.card_id=? AND t.user_id=?', String(t.the || ''), u.id); if (!r) return loi('Không tìm thấy thẻ này.', 404);
    const k = t.cong_khai ? 1 : 0, a = k && t.cong_anh ? 1 : 0; await kho.run('UPDATE the_the SET cong_khai=?, cong_anh=? WHERE card_id=? AND user_id=?', k, a, r.card_id, u.id);
    await nhatKy(kho, r.card_id, 'chia-se', { cong_khai: r.cong_khai, cong_anh: r.cong_anh }, { cong_khai: k, cong_anh: a }, '', 'chủ thẻ'); return json({ ok: true, cong_khai: k, cong_anh: a });
  }
  return loi('Không có chức năng này.', 404);
}
export const xuatThe = async (kho, uid) => ({ the_hoc_vien: (await kho.all(`${CHON} WHERE t.user_id=?`, uid)).map((r) => { const { tokenHash, ...c } = JSON.parse(r.du_lieu); return { ...c, cong_khai: r.cong_khai, cong_anh: r.cong_anh }; }) });
// Xóa tài khoản: bỏ tên, ảnh, mọi bản ghi của thẻ; chỉ giữ số thẻ để không bao giờ cấp lại, mã QR cũ báo đã ngừng.
export async function xoaThe(kho, uid) {
  for (const r of await kho.all('SELECT card_id FROM the_the WHERE user_id=?', uid)) { await kho.run('DELETE FROM the_ban WHERE card_id=?', r.card_id); await kho.run("UPDATE the_nhat_ky SET truoc=NULL, sau=NULL, ly_do='' WHERE card_id=?", r.card_id); await nhatKy(kho, r.card_id, 'xoa-tai-khoan', null, null, '', 'chủ thẻ'); }
  await kho.run("UPDATE the_the SET user_id=NULL, thu_hoi=1, ma_kin='', cong_khai=0, cong_anh=0 WHERE user_id=?", uid);
  await kho.run('DELETE FROM the_anh WHERE user_id=?', uid); await kho.run('DELETE FROM the_don WHERE user_id=?', uid);
}

// ---- trang xác thực công khai ----
const LUOT = new Map();   // chống dò: mỗi IP 40 lần mỗi phút, chỉ nằm trong bộ nhớ, không ghi IP xuống kho
function quaNhieu(ip) {
  const nay = Date.now(); if (LUOT.size > 5000) LUOT.clear();
  const x = LUOT.get(ip); if (!x || nay - x[1] > 60000) { LUOT.set(ip, [1, nay]); return false; } return ++x[0] > 40;
}
export async function traThe(kho, khoa, ma) {
  if (!RE_MA.test(ma)) return { tt: 'INVALID' };
  const r0 = (await kho.all('SELECT * FROM the_the WHERE ma_bam=?', await bam(ma)))[0]; if (!r0) return { tt: 'INVALID' };
  if (!r0.user_id) return { tt: 'REVOKED' };   // chủ thẻ đã xóa tài khoản
  const r = await mot(kho, 't.card_id=?', r0.card_id);
  if (!r || r.c.cardId !== r.card_id || r.c.revision !== r.ban || r.c.tokenHash !== r.ma_bam || !await dungChuKy(khoa, r.c, r.chu_ky)) return { tt: 'INVALID' };
  const c = r.c, tt = trangThai(c), ra = { tt, mau: laThu(c), the: c.cardId, loai: TEN_LOAI[c.kind] };
  if (tt !== 'REVOKED' && r.cong_khai) Object.assign(ra, { ten: c.name, khoa: c.programName, bat_dau: c.startedOn, xong: c.completedOn, han: c.validUntil, tn: c.graduation, ...(r.cong_anh && { anh: anhURL(await anhCua(kho, r.user_id), c) }) });
  return ra;
}
const an = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`), thang = (s) => `${s.slice(5, 7)}/${s.slice(0, 4)}`, ngay = (s) => s.split('-').reverse().join('/');
const TT = { VALID: ['Thẻ hợp lệ', 'Thẻ này do Học viện Sức khỏe Tỉnh thức Việt cấp và đang có hiệu lực.', '#1F6B3C', '✓'], EXPIRED: ['Thẻ đã hết hạn', 'Thẻ do Học viện cấp, nhưng nay đã qua ngày hiệu lực.', '#8A5A12', '!'], REVOKED: ['Thẻ đã ngừng hiệu lực', 'Học viện không còn công nhận thẻ này.', '#8E2F24', '×'], INVALID: ['Không xác thực được', 'Không tìm thấy thẻ nào khớp với mã này. Xin quét lại, hoặc hỏi trực tiếp Thầy Nhơn.', '#8E2F24', '×'], DONG: ['Chưa xác thực được lúc này', 'Hệ thống đang tạm nghỉ. Xin thử lại sau ít phút.', '#5B5B52', '…'], NHIEU: ['Xin chậm lại một chút', 'Có quá nhiều lượt tra liên tiếp từ mạng này. Xin thử lại sau một phút.', '#5B5B52', '…'] };
export function trangXacThuc(d) {
  const [ten, loiGiai, mau, dau] = d.mau && d.tt === 'VALID' ? ['Thẻ mẫu', '', '#8A5A12', '!'] : TT[d.tt], co = ['VALID', 'EXPIRED'].includes(d.tt);
  const dong = [['Mã thẻ', d.the], ['Loại thẻ', d.loai], ['Họ tên', d.ten && d.ten.toLocaleUpperCase('vi')], ['Khóa học', d.khoa], [d.xong ? 'Thời gian học' : 'Bắt đầu', d.bat_dau && (d.xong ? `${thang(d.bat_dau)} – ${thang(d.xong)}` : thang(d.bat_dau))], ['Kết quả', d.ten && d.tn === 'GRADUATED' ? 'Đã tốt nghiệp, Học viện xác nhận' : d.ten && d.tn === 'IN_PROGRESS' ? 'Đang học' : ''], ['Hiệu lực đến', d.han && ngay(d.han)], ['Nơi cấp', d.the && 'Học viện Sức khỏe Tỉnh thức Việt']].filter((x) => x[1]);
  return `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><meta name="referrer" content="no-referrer"><title>${ten} · Xác thực thẻ</title><link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/the/the.css?v=3"></head><body class="txt"><main>
<img class="txt__logo" src="/assets/logo-sktt-dia-192.webp" width="88" height="88" alt="Sức khỏe Tỉnh thức Việt">
${d.mau ? '<p class="txt__mau">MẪU – KHÔNG CÓ GIÁ TRỊ XÁC THỰC</p>' : ''}<section class="txt__the" style="--m:${mau}"><p class="txt__dau" aria-hidden="true">${dau}</p><h1>${ten}</h1><p>${d.mau ? 'Đây là thẻ chạy thử của Học viện, không có giá trị.' : loiGiai}</p>${d.anh ? `<img class="txt__anh" src="${d.anh}" width="132" height="132" alt="Ảnh chủ thẻ">` : ''}
${dong.length ? `<dl>${dong.map(([a, b]) => `<div><dt>${a}</dt><dd>${an(b)}</dd></div>`).join('')}</dl>` : ''}${co && !d.ten ? '<p class="txt__nho">Chủ thẻ chưa chọn cho xem họ tên và khóa học.</p>' : ''}${co && d.ten && d.loai === TEN_LOAI.COMMUNITY ? '<p class="txt__nho">Họ tên trên thẻ thành viên do người đăng ký tự ghi.</p>' : ''}</section>
${co ? '<p class="txt__doi"><b>Xin đối chiếu</b> thông tin trên thẻ với trang này. Hình thẻ có thể bị chỉnh sửa hoặc chép lại; chỉ trang này cho biết thông tin đúng. Khi cần, xin xem thêm giấy tờ của người cầm thẻ.</p>' : ''}
${d.tn === 'GRADUATED' ? '<p class="txt__nho">Dấu tốt nghiệp là xác nhận của Học viện về khóa học. Đây không phải giấy phép hành nghề hay chứng chỉ do cơ quan nhà nước cấp.</p>' : ''}
<p class="txt__nho">Hỏi về thẻ: Thầy Nhơn, <a href="tel:0915472315">0915.472.315</a><br><a href="/">nguyenquynhon.com</a></p></main></body></html>`;
}
export async function xacThuc(kho, ma, { khoaThe, ip = '' } = {}) {
  const khoa = await layKhoa(kho, khoaThe), d = quaNhieu(ip) ? { tt: 'NHIEU' } : khoa ? await traThe(kho, khoa, ma) : { tt: 'DONG' };
  return new Response(trangXacThuc(d), { status: { INVALID: 404, DONG: 503, NHIEU: 429 }[d.tt] || 200, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer', 'x-robots-tag': 'noindex, nofollow, noarchive', 'x-frame-options': 'DENY', 'x-content-type-options': 'nosniff', 'strict-transport-security': 'max-age=31536000',
    'content-security-policy': "default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'" } });
}
