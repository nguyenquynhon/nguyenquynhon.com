// Thế giới Pháp Lành · P2 (05/12/2026): kho nội dung pháp + quản trị.
// Dữ liệu nằm trong một Durable Object SQLite (gói miễn phí), cùng kiểu với Cộng đồng.
// Đăng nhập dùng chung tài khoản quản trị của Cộng đồng (Thầy chốt GĐ C câu 4):
//   worker/index.js hỏi CongDong ai đang đăng nhập, rồi chuyển tài khoản vào đây qua đầu "x-tk".
// Quyền: Quý Nhơn (master, '*') soạn, đăng, lưu trữ. Trợ lý có 'pl_soan' soạn nháp và gửi duyệt. Chỉ Thầy đăng pháp.
// Không xóa pháp: chỉ chuyển sang "Lưu trữ". Mỗi lần lưu giữ một bản cũ trong pl_phien_ban.
import KHUNG from './pl-khung.json';

export const NHOM = Object.fromEntries(KHUNG.nhom.map(([k, ten, chu, mau]) => [k, { ten, chu, mau }]));
export const LOI = Object.fromEntries(KHUNG.loi.map(([k, ten]) => [k, ten]));
const CHU_NHOM = Object.fromEntries(KHUNG.nhom.map(([k, , chu]) => [chu, k]));
const TRANG_THAI = ['nhap', 'cho_duyet', 'da_dang', 'luu_tru'];
const MUC_DO = ['Nhẹ nhàng', 'Vừa', 'Cần có nền tảng'];
// Các ô chữ của mẫu 17 phần (phần 1 lấy từ thông tin chung; 14–17 web tự làm)
export const O_CHU = {
  ten: 60, phu_de: 200, tu_khoa: 600, muc_do: 40, noi_lam: 200,
  gioi_thieu: 3000, muc_dich: 3000, doi_tuong: 3000, than_trong: 4000, chuan_bi: 3000,
  media: 1000, tieu_chi: 2000, quan_chieu: 2000, trac_nghiem: 6000, bo_tro: 1000, lo_trinh: 1000, nguon: 3000, ghi_chu: 2000,
};

const json = (o, s = 200, them = {}) => new Response(JSON.stringify(o), {
  status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...them },
});
const loi = (thong_bao, s = 400) => json({ loi: thong_bao }, s);
const chu = (v, toi_da) => String(v ?? '').replace(/\r/g, '').trim().slice(0, toi_da);
const so = (v, min, max) => Math.min(Math.max(parseInt(v, 10) || 0, min), max);

export class PhapLanh {
  constructor(ctx, env) {
    this.ctx = ctx; this.env = env; this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS pl_phap (
      ma TEXT PRIMARY KEY, nhom TEXT, ten TEXT DEFAULT '', phu_de TEXT DEFAULT '', nhom_bo_tro TEXT DEFAULT '[]',
      tu_khoa TEXT DEFAULT '', thoi_luong INTEGER DEFAULT 0, muc_do TEXT DEFAULT '', noi_lam TEXT DEFAULT '',
      gioi_thieu TEXT DEFAULT '', muc_dich TEXT DEFAULT '', doi_tuong TEXT DEFAULT '', than_trong TEXT DEFAULT '',
      chuan_bi TEXT DEFAULT '', media TEXT DEFAULT '', tieu_chi TEXT DEFAULT '', quan_chieu TEXT DEFAULT '',
      trac_nghiem TEXT DEFAULT '', bo_tro TEXT DEFAULT '', lo_trinh TEXT DEFAULT '', nguon TEXT DEFAULT '', ghi_chu TEXT DEFAULT '',
      toi_thieu_giay INTEGER DEFAULT 0, trang_thai TEXT DEFAULT 'nhap',
      tao_boi TEXT, tao_luc TEXT, sua_boi TEXT, sua_luc TEXT, dang_boi TEXT DEFAULT '', dang_luc TEXT DEFAULT '')`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS pl_buoc (ma TEXT, thu_tu INTEGER, noi_dung TEXT, giay INTEGER DEFAULT 0,
      bat_buoc INTEGER DEFAULT 1, toi_thieu_giay INTEGER DEFAULT 0, PRIMARY KEY (ma, thu_tu))`);
    this.sql.exec('CREATE TABLE IF NOT EXISTS pl_phap_loi (ma TEXT, loi TEXT, PRIMARY KEY (ma, loi))');
    this.sql.exec('CREATE TABLE IF NOT EXISTS pl_phien_ban (id INTEGER PRIMARY KEY AUTOINCREMENT, ma TEXT, luc TEXT, tk TEXT, trang_thai TEXT, du_lieu TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS pl_nhat_ky_qt (id INTEGER PRIMARY KEY AUTOINCREMENT, luc TEXT, tk TEXT, viec TEXT, ma TEXT)');
  }

  doc(ma, day_du = true) {
    const r = this.sql.exec('SELECT * FROM pl_phap WHERE ma=?', ma).toArray()[0];
    if (!r) return null;
    r.nhom_bo_tro = JSON.parse(r.nhom_bo_tro || '[]');
    r.loi = this.sql.exec('SELECT loi FROM pl_phap_loi WHERE ma=? ORDER BY loi', ma).toArray().map(x => x.loi);
    if (day_du) r.buoc = this.sql.exec('SELECT noi_dung, giay, bat_buoc, toi_thieu_giay FROM pl_buoc WHERE ma=? ORDER BY thu_tu', ma).toArray()
      .map(b => ({ ...b, bat_buoc: !!b.bat_buoc }));
    return r;
  }

  tomTat(r) {
    return { ma: r.ma, ten: r.ten, phu_de: r.phu_de, nhom: r.nhom, loi: r.loi, thoi_luong: r.thoi_luong, muc_do: r.muc_do, tu_khoa: r.tu_khoa };
  }

  // Bản công khai: chỉ phần người đọc cần, không có ghi chú nội bộ, người soạn
  congKhai(r) {
    const o = { ...r };
    for (const k of ['ghi_chu', 'tao_boi', 'sua_boi', 'dang_boi', 'tao_luc', 'sua_luc', 'trang_thai', 'trac_nghiem']) delete o[k];
    return o;
  }

  maKe(nhom) {
    const chu_cai = NHOM[nhom].chu;
    const da = new Set(this.sql.exec('SELECT ma FROM pl_phap WHERE nhom=?', nhom).toArray().map(x => x.ma));
    for (let i = 1; i <= 99; i++) { const m = chu_cai + String(i).padStart(2, '0'); if (!da.has(m)) return m; }
    return '';
  }

  ghi(tk, viec, ma) { this.sql.exec('INSERT INTO pl_nhat_ky_qt (luc, tk, viec, ma) VALUES (?,?,?,?)', new Date().toISOString(), tk, viec, ma || ''); }

  // Kiểm trước khi đăng: những phần tối thiểu để người đọc thực hành an toàn
  thieuDeDang(p) {
    const thieu = [];
    if (!p.ten) thieu.push('tên pháp');
    if (!p.gioi_thieu) thieu.push('giới thiệu ngắn');
    if (!p.than_trong) thieu.push('trường hợp cần thận trọng');
    if (!p.buoc.length) thieu.push('các bước thực hành');
    if (!p.thoi_luong) thieu.push('thời lượng');
    return thieu;
  }

  async fetch(req) {
    const url = new URL(req.url);
    const duong = url.pathname.replace(/^\/api\/phap-lanh\//, '').split('/').filter(Boolean);
    const m = req.method;
    try {
      // ---------- Công khai: chỉ pháp đã đăng ----------
      if (duong[0] === 'phap' && m === 'GET') {
        if (duong[1]) {
          const r = this.doc(duong[1].toUpperCase());
          if (!r || r.trang_thai !== 'da_dang') return loi('Không tìm thấy pháp.', 404);
          return json({ phap: this.congKhai(r) });
        }
        const ds = this.sql.exec("SELECT ma FROM pl_phap WHERE trang_thai='da_dang' ORDER BY dang_luc DESC").toArray()
          .map(x => this.tomTat(this.doc(x.ma, false)));
        return json({ phap: ds }, 200, { 'cache-control': 'public, max-age=60' });
      }

      // ---------- Quản trị ----------
      if (duong[0] !== 'qt') return loi('Không có đường này.', 404);
      if (m !== 'GET' && req.headers.get('x-qt') !== '1') return loi('Yêu cầu không hợp lệ.', 403);
      const tk = req.headers.get('x-tk') || '';
      if (!tk) return loi('Xin đăng nhập lại.', 401);
      // Quyền lấy từ hệ đăng nhập chung (worker/cong-dong.js TAI_KHOAN): '*' = Quý Nhơn, master
      const quyen = (req.headers.get('x-quyen') || '').split(',');
      const la_thay = quyen.includes('*') || quyen.includes('pl_dang');
      if (!la_thay && !quyen.includes('pl_soan')) return loi('Tài khoản này chưa được giao việc Pháp Lành.', 403);
      const ten_tk = decodeURIComponent(req.headers.get('x-ten') || tk);

      if (duong[1] === 'khung' && m === 'GET') return json({ nhom: KHUNG.nhom, loi: KHUNG.loi, muc_do: MUC_DO, la_thay, ten: ten_tk });

      if (duong[1] === 'phap' && !duong[2] && m === 'GET') {
        const ds = this.sql.exec('SELECT ma FROM pl_phap ORDER BY ma').toArray().map(x => {
          const r = this.doc(x.ma, false);
          return { ...this.tomTat(r), trang_thai: r.trang_thai, sua_boi: r.sua_boi, sua_luc: r.sua_luc };
        });
        return json({ phap: ds });
      }
      if (duong[1] === 'ma-ke' && m === 'GET') {
        const nhom = url.searchParams.get('nhom');
        if (!NHOM[nhom]) return loi('Chưa chọn nhóm.');
        return json({ ma: this.maKe(nhom) });
      }
      if (duong[1] === 'phap' && duong[2] && m === 'GET') {
        const r = this.doc(duong[2].toUpperCase());
        if (!r) return loi('Không tìm thấy pháp.', 404);
        r.phien_ban = this.sql.exec('SELECT id, luc, tk, trang_thai FROM pl_phien_ban WHERE ma=? ORDER BY id DESC LIMIT 20', r.ma).toArray();
        return json({ phap: r });
      }
      if (duong[1] === 'phap' && (m === 'POST' || m === 'PUT')) {
        const d = await req.json().catch(() => ({}));
        const luc = new Date().toISOString();
        let ma, cu = null;
        if (m === 'POST') {
          if (!NHOM[d.nhom]) return loi('Xin chọn nhóm chủ quản.');
          ma = chu(d.ma, 3).toUpperCase() || this.maKe(d.nhom);
          if (!/^[A-Z]\d{2}$/.test(ma) || CHU_NHOM[ma[0]] !== d.nhom) return loi(`Mã phải là chữ ${NHOM[d.nhom].chu} của ${NHOM[d.nhom].ten} và hai chữ số, ví dụ ${NHOM[d.nhom].chu}01.`);
          if (this.doc(ma, false)) return loi(`Mã ${ma} đã có. Mã kế tiếp còn trống: ${this.maKe(d.nhom)}.`);
        } else {
          ma = String(duong[2] || '').toUpperCase();
          cu = this.doc(ma);
          if (!cu) return loi('Không tìm thấy pháp.', 404);
          if (!la_thay && (cu.trang_thai === 'da_dang' || cu.trang_thai === 'luu_tru'))
            return loi('Pháp đã đăng hoặc đã lưu trữ chỉ Quý Nhơn sửa được. Xin nhờ Thầy chuyển về bản nháp.', 403);
        }
        // Trạng thái mới: trợ lý chỉ được nháp hoặc gửi duyệt
        let tt = TRANG_THAI.includes(d.trang_thai) ? d.trang_thai : (cu ? cu.trang_thai : 'nhap');
        if (!la_thay && !['nhap', 'cho_duyet'].includes(tt)) return loi('Chỉ Quý Nhơn được đăng hoặc lưu trữ pháp.', 403);

        const p = { nhom: cu ? cu.nhom : d.nhom };
        for (const [k, n] of Object.entries(O_CHU)) p[k] = chu(d[k], n);
        if (p.muc_do && !MUC_DO.includes(p.muc_do)) p.muc_do = '';
        p.thoi_luong = so(d.thoi_luong, 0, 600);
        p.nhom_bo_tro = (Array.isArray(d.nhom_bo_tro) ? d.nhom_bo_tro : []).filter(k => NHOM[k] && k !== p.nhom).slice(0, 4);
        p.loi = [...new Set((Array.isArray(d.loi) ? d.loi : []).filter(k => LOI[k]))];
        p.buoc = (Array.isArray(d.buoc) ? d.buoc : []).slice(0, 30).map(b => ({
          noi_dung: chu(b && b.noi_dung, 1500), giay: so(b && b.giay, 0, 7200),
          bat_buoc: !(b && b.bat_buoc === false), toi_thieu_giay: so(b && b.toi_thieu_giay, 0, 7200),
        })).filter(b => b.noi_dung);
        if (!p.ten && tt !== 'nhap') return loi('Xin ghi tên pháp.');
        if (tt === 'da_dang') {
          const thieu = this.thieuDeDang(p);
          if (thieu.length) return loi('Chưa đăng được, còn thiếu: ' + thieu.join(', ') + '.');
        }
        // Thời gian tối thiểu của cả pháp (để ghi nhận lượt ở P3). Thầy để trống thì
        // mặc định theo mẫu: mọi bước bắt buộc, tối thiểu bằng một nửa thời lượng.
        const tong_buoc = p.buoc.filter(b => b.bat_buoc).reduce((s, b) => s + b.toi_thieu_giay, 0);
        p.toi_thieu_giay = tong_buoc || Math.round(p.thoi_luong * 30);

        const dang_luc = tt === 'da_dang' ? ((cu && cu.trang_thai === 'da_dang' && cu.dang_luc) || luc) : (cu ? cu.dang_luc : '');
        const dang_boi = tt === 'da_dang' ? ((cu && cu.trang_thai === 'da_dang' && cu.dang_boi) || tk) : (cu ? cu.dang_boi : '');
        const cot = ['ten', 'phu_de', 'tu_khoa', 'muc_do', 'noi_lam', 'gioi_thieu', 'muc_dich', 'doi_tuong', 'than_trong', 'chuan_bi', 'media',
          'tieu_chi', 'quan_chieu', 'trac_nghiem', 'bo_tro', 'lo_trinh', 'nguon', 'ghi_chu'];
        this.ctx.storage.transactionSync(() => {
          if (!cu) {
            this.sql.exec('INSERT INTO pl_phap (ma, nhom, tao_boi, tao_luc) VALUES (?,?,?,?)', ma, p.nhom, tk, luc);
          }
          this.sql.exec(`UPDATE pl_phap SET ${cot.map(c => c + '=?').join(', ')}, nhom_bo_tro=?, thoi_luong=?, toi_thieu_giay=?,
            trang_thai=?, sua_boi=?, sua_luc=?, dang_boi=?, dang_luc=? WHERE ma=?`,
            ...cot.map(c => p[c]), JSON.stringify(p.nhom_bo_tro), p.thoi_luong, p.toi_thieu_giay, tt, tk, luc, dang_boi || '', dang_luc || '', ma);
          this.sql.exec('DELETE FROM pl_buoc WHERE ma=?', ma);
          p.buoc.forEach((b, i) => this.sql.exec('INSERT INTO pl_buoc VALUES (?,?,?,?,?,?)', ma, i + 1, b.noi_dung, b.giay, b.bat_buoc ? 1 : 0, b.toi_thieu_giay));
          this.sql.exec('DELETE FROM pl_phap_loi WHERE ma=?', ma);
          p.loi.forEach(k => this.sql.exec('INSERT INTO pl_phap_loi VALUES (?,?)', ma, k));
          this.sql.exec('INSERT INTO pl_phien_ban (ma, luc, tk, trang_thai, du_lieu) VALUES (?,?,?,?,?)', ma, luc, tk, tt, JSON.stringify({ ...p, ma }));
          const viec = !cu ? 'tạo' : (cu.trang_thai !== tt ? `${cu.trang_thai} → ${tt}` : 'sửa');
          this.ghi(tk, viec, ma);
        });
        return json({ ok: true, ma, trang_thai: tt });
      }
      if (duong[1] === 'phien-ban' && duong[2] && m === 'GET') {
        const r = this.sql.exec('SELECT * FROM pl_phien_ban WHERE id=?', parseInt(duong[2], 10)).toArray()[0];
        return r ? json({ phien_ban: { ...r, du_lieu: JSON.parse(r.du_lieu) } }) : loi('Không tìm thấy bản cũ.', 404);
      }
      if (duong[1] === 'nhat-ky' && m === 'GET') {
        return json({ nhat_ky: this.sql.exec('SELECT * FROM pl_nhat_ky_qt ORDER BY id DESC LIMIT 100').toArray() });
      }
      return loi('Không có đường này.', 404);
    } catch (e) {
      return loi('Có lỗi, xin thử lại.', 500);
    }
  }
}

// ---------- Trang một pháp (worker điền nội dung vào khuôn /thuc-hanh/phap/) ----------
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// Đoạn cách nhau một dòng trống; dòng bắt đầu bằng "- " thành danh sách
export function doanVan(s) {
  return String(s || '').split(/\n\s*\n/).map(d => d.trim()).filter(Boolean).map(d => {
    const dong = d.split('\n');
    if (dong.every(x => /^\s*[-•]\s+/.test(x))) return '<ul>' + dong.map(x => `<li>${esc(x.replace(/^\s*[-•]\s+/, ''))}</li>`).join('') + '</ul>';
    return `<p>${dong.map(esc).join('<br>')}</p>`;
  }).join('');
}
const thoiGian = g => g >= 60 ? `${Math.floor(g / 60)} phút${g % 60 ? ' ' + (g % 60) + ' giây' : ''}` : `${g} giây`;

export function veTrangPhap(p) {
  const n = NHOM[p.nhom] || { ten: '', mau: '#B98A33' };
  const phan = (id, tieu, noi_dung, lop = '') => `<section class="pl-ph__phan${lop}" id="${id}"><h2>${tieu}</h2>${noi_dung
    ? doanVan(noi_dung) : '<p><span class="nhan-bs">Đang biên soạn</span></p>'}</section>`;
  const buoc = p.buoc.map((b, i) => `<li><span class="pl-ph__so">${i + 1}</span><div>${doanVan(b.noi_dung)}${b.giay
    ? `<small>${thoiGian(b.giay)}</small>` : ''}</div></li>`).join('');
  const loi = p.loi.map(k => `<a class="pl-chip" href="/thuc-hanh/loi/${k}/">${esc(LOI[k])}</a>`).join('');
  const bo_tro = (p.nhom_bo_tro || []).map(k => `<a class="pl-chip" href="/thuc-hanh/nhom/${k}/">${esc(NHOM[k].ten)}</a>`).join('');
  const du_lieu = { ma: p.ma, ten: p.ten, thoi_luong: p.thoi_luong, toi_thieu_giay: p.toi_thieu_giay,
    buoc: p.buoc.map(b => ({ noi_dung: b.noi_dung, giay: b.giay, bat_buoc: b.bat_buoc, toi_thieu_giay: b.toi_thieu_giay })) };
  return `
<article class="pl-ph" style="--m:${n.mau}">
  <header class="pl-ph__dau">
    <p class="pl-ph__nhom"><a href="/thuc-hanh/nhom/${p.nhom}/">${esc(n.ten)}</a> · <span>${esc(p.ma)}</span></p>
    <h1>${esc(p.ten)}</h1>
    ${p.phu_de ? `<p class="pl-ph__phu">${esc(p.phu_de)}</p>` : ''}
    <ul class="pl-ph__meta">
      ${p.thoi_luong ? `<li><b>Thời lượng</b>${p.thoi_luong} phút</li>` : ''}
      ${p.muc_do ? `<li><b>Mức độ</b>${esc(p.muc_do)}</li>` : ''}
      ${p.noi_lam ? `<li><b>Nơi làm, dụng cụ</b>${esc(p.noi_lam)}</li>` : ''}
    </ul>
    <a class="pl-nut pl-nut--vang" href="#thuc-hanh">Bắt đầu thực hành <span aria-hidden="true">↓</span></a>
  </header>
  ${phan('gioi-thieu', 'Giới thiệu', p.gioi_thieu)}
  ${phan('muc-dich', 'Mục đích thực hành', p.muc_dich)}
  ${phan('doi-tuong', 'Phù hợp với ai', p.doi_tuong)}
  ${phan('than-trong', 'Khi nào cần thận trọng', p.than_trong, ' pl-ph__phan--luu-y')}
  ${phan('chuan-bi', 'Chuẩn bị', p.chuan_bi)}
  <section class="pl-ph__phan" id="cac-buoc"><h2>Hướng dẫn từng bước</h2><ol class="pl-ph__buoc">${buoc}</ol></section>
  ${p.media ? phan('nghe-xem', 'Hình ảnh, âm thanh', p.media) : ''}
  <section class="pl-ph__phan pl-ph__tap" id="thuc-hanh" data-pl-tap>
    <h2>Thực hành cùng trang</h2>
    <p>Trang sẽ dẫn bạn đi từng bước, có đồng hồ cho bước cần thời gian. Bạn có thể dừng bất cứ lúc nào thấy không ổn.</p>
    <button class="pl-nut pl-nut--vang" type="button" data-pl-bat-dau>Bắt đầu</button>
    <div data-pl-khung-tap hidden></div>
    <p class="pl-ghi">Ghi nhận số lượt thực hành sẽ mở cùng tài khoản thành viên.</p>
  </section>
  ${phan('hoan-thanh', 'Thế nào là đã làm xong một lượt', p.tieu_chi)}
  ${phan('quan-chieu', 'Câu hỏi quán chiếu', p.quan_chieu)}
  ${p.bo_tro ? phan('bo-tro', 'Pháp nên làm kèm', p.bo_tro) : ''}
  ${p.lo_trinh ? phan('lo-trinh', 'Lộ trình liên quan', p.lo_trinh) : ''}
  ${loi || bo_tro ? `<section class="pl-ph__phan"><h2>Thuộc về</h2><div class="pl-chips">${loi}${bo_tro}</div></section>` : ''}
  ${p.nguon ? phan('nguon', 'Nguồn tham khảo', p.nguon, ' pl-ph__phan--nho') : ''}
  <p class="pl-ph__chan">Pháp Lành hỗ trợ tự chăm sóc, không thay thế chẩn đoán và điều trị y khoa. Nếu đau tăng, chóng mặt, khó thở hay thấy bất thường, hãy dừng lại và hỏi thầy thuốc. <a href="/thuc-hanh/an-toan/">An toàn khi thực hành →</a></p>
</article>
<script type="application/json" id="pl-phap-du-lieu">${JSON.stringify(du_lieu).replace(/</g, '\\u003c')}</script>`;
}
