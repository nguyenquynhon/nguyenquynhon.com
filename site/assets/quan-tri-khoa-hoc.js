// Quản trị · Khóa học (02/01/2027): duyệt từng bài trên điện thoại, danh mục nội bộ, chấm thực hành, nhập tệp. Chỉ Admin. Máy chủ: qtKhoaHoc trong worker/khoa-hoc.js.
(function () {
  const o = document.querySelector('[data-qt-khoa]'); if (!o) return;
  const API = '/api/thuc-hanh/qt/khoa-hoc', TT = { cho: 'Chờ duyệt', duyet: 'Đã duyệt', sua: 'Cần sửa' }, NG = { chua: 'Chưa xác minh', dang: 'Đang đối chiếu', roi: 'Đã đối chiếu' };
  function h(the, t, ...con) { const e = document.createElement(the); for (const [k, v] of Object.entries(t || {})) { if (v === null || v === undefined || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'class') e.className = v; else e.setAttribute(k, v === true ? '' : v); } for (const c of con.flat(3)) if (c !== null && c !== undefined && c !== false && c !== '') e.append(c.nodeType ? c : String(c)); return e; }
  const goi = async (v, t) => { let r; try { r = await fetch(API + (v ? '/' + v : ''), { method: t ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: t ? JSON.stringify({ ...(k && { khoa: k.ma }), ...t }) : undefined }); } catch (e) { throw new Error('Chưa kết nối được. Xin kiểm tra mạng rồi thử lại.'); } const d = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(d.loi || 'Có lỗi, xin thử lại.'), { ma: r.status, d }); return d; };
  const nut = (t, f, lop = '', them) => h('button', { type: 'button', class: 'ot-nut ' + lop, onclick: f, ...them }, t), bao = (m) => h('p', { class: 'ot-bao', role: 'alert' }, m), ngay = (x) => String(x).split('-').reverse().join('/');
  let k = null, cac = [], ds = [], the = 'duyet', dang = null, lui = [], tb = '', timDM = '';
  const id = (m) => m.loai + '|' + m.d.ma, ve = (...c) => { o.replaceChildren(...c.flat().filter(Boolean)); o.removeAttribute('aria-busy'); }, toi = () => { const e = o.querySelector('.nh-vua') || o.querySelector('.nh-cau'); if (e) e.scrollIntoView({ block: 'start', behavior: 'instant' }); else window.scrollTo(0, 0); };
  const chinh = () => ds.filter((m) => m.loai !== 'dm'), cho = () => chinh().filter((m) => m.tt === 'cho');
  // "Bài 5/24 · Phần 2": số thứ tự Thầy dễ nhắc lại
  const nhan = (m) => { const c = ds.filter((x) => x.loai === m.loai), i = c.indexOf(m) + 1; return m.loai === 'bai' ? `Bài ${i}/${c.length} · Phần ${k.module.findIndex((x) => x.ma === m.d.module) + 1}: ${(k.module.find((x) => x.ma === m.d.module) || {}).ten}` : m.loai === 'pt' ? 'Phần thêm của khóa' : m.loai === 'tc' ? `${m.d.he_so === undefined ? 'Bảng kiểm thực hành' : 'Thang điểm'}, mục ${i}/${c.length}` : m.loai === 'kg' ? 'Khung chung của khóa' : `${m.d.ma} · ảnh ${m.d.anh}, số gốc ${m.d.so_goc}`; };
  const goiTen = (m) => { const i = ds.filter((x) => x.loai === m.loai).indexOf(m) + 1; return m.loai === 'bai' ? `bài ${i}` : m.loai === 'tc' ? `mục bảng kiểm ${i}` : m.loai === 'kg' || m.loai === 'pt' ? `phần “${m.d.ten}”` : m.d.ma; };
  const PT = { ten: 'Tên', nhan: 'Nhãn', diem: 'Điều để tự soi', can_bang: 'Mặt cần cân bằng', goi_y: 'Việc có thể làm', tinh_huong: 'Tình huống', tieu_chi: 'Giảng viên chấm', loi: '' };

  async function tai() {
    try {
      const d = await goi(''); if (!d.khoa.length) { k = null; return man(); }
      cac = d.khoa; if (!k) k = d.khoa[0]; const x = await goi('muc', {}); k = x.khoa; ds = x.muc; man();
    } catch (e) { ve(h('section', { class: 'ot-the' }, h('h1', { class: 'ot-h1' }, 'Khóa học'), h('p', {}, e.ma === 401 ? 'Xin đăng nhập quản trị bằng tài khoản Admin, rồi quay lại trang này.' : e.message), e.ma === 401 ? h('a', { class: 'ot-nut ot-nut--chinh', href: '/quan-tri/' }, 'Tới trang đăng nhập') : nut('Thử lại', tai))); }
  }
  function man() {
    if (!k) return ve(h('h1', { class: 'ot-h1' }, 'Khóa học'), nhap());
    const c = chinh(), d = c.filter((m) => m.tt === 'duyet').length, s = c.filter((m) => m.tt === 'sua').length;
    ve(h('header', { class: 'ot-mo' }, h('h1', { class: 'ot-h1' }, 'Duyệt khóa học'), cac.length > 1 ? h('select', { 'aria-label': 'Chọn khóa', onchange: (e) => { k = { ma: e.target.value }; the = 'duyet'; dang = null; lui = []; tb = ''; tai(); } }, cac.map((x) => h('option', { value: x.ma, selected: x.ma === k.ma }, x.ten))) : h('p', {}, k.ten)),
      h('div', { class: 'ot-the nh-td' }, h('p', {}, h('b', {}, `Đã duyệt ${d}/${c.length} mục`), s ? ` · cần sửa ${s}` : ''), h('progress', { max: c.length, value: d, 'aria-label': 'Số mục đã duyệt' }), h('p', { class: 'ot-nho' }, k.mo ? 'Khóa đang mở cho học viên.' : 'Khóa chưa mở cho học viên.')),
      h('div', { class: 'nh-tab', role: 'group', 'aria-label': 'Việc cần làm' }, [['duyet', 'Duyệt'], ['ds', 'Danh sách'], ...(ds.some((m) => m.loai === 'dm') ? [['dm', 'Danh mục nội bộ']] : []), ['th', 'Thực hành'], ['mo', 'Mở cho học viên'], ['nhap', 'Nhập tệp'], ['nk', 'Nhật ký']].map(([a, t]) => h('button', { type: 'button', 'data-tab': a, 'aria-pressed': String(the === a), onclick: () => { the = a; dang = null; tb = ''; man(); } }, t))),
      { duyet, ds: danhSach, dm: danhMuc, th: thucHanh, mo: caiDat, nhap, nk: nhatKy }[the]());
  }

  /* ---------- Duyệt từng mục ---------- */
  const nd = (t, v) => v && h('div', { class: 'kh-nhan' }, h('b', {}, t), h('p', {}, v));
  function ruot(m) {
    const d = m.d;
    if (m.loai === 'bai') { const p = k.module.find((x) => x.ma === d.module) || { nguon: [] }; return [nd('Mục tiêu', d.muc_tieu), nd('Nội dung', d.noi_dung), nd(d.muc_tieu ? 'Hoạt động tại lớp' : 'Thực hành', d.hoat_dong), d.phut && nd('Thời lượng', d.phut + ' phút'), h('p', { class: 'ot-nho' }, 'Nguồn của cả phần: ', p.nguon.map((x, i) => { const s = k.nguon[x] || {}; return [i ? ' · ' : '', s.url ? h('a', { href: s.url, target: '_blank', rel: 'noopener' }, s.ten) : s.ten || x]; }))]; }
    if (m.loai === 'pt') return [d.loi && h('p', { class: 'kh-doc' }, d.loi), h('ol', { class: d.kieu === 'bang-cap' ? 'kh-pt' : 'kh-so' }, d.ds.map((x) => h('li', {}, x.ten && h('b', {}, x.ten + (x.nhan ? ` · ${x.nhan}` : '')), x.cap && h('ul', { class: 'kh-cap' }, x.cap.map((c) => h('li', {}, c))), ['loi', 'tinh_huong', 'diem', 'can_bang', 'goi_y', 'tieu_chi'].filter((a) => x[a]).map((a) => h('span', { class: 'kh-dong' }, ['loi', 'tinh_huong'].includes(a) ? '' : h('small', {}, PT[a] + ': '), x[a])))))];
    if (m.loai === 'tc' && d.he_so !== undefined) return h('p', {}, d.he_so ? `Chấm từ 0 đến ${d.toi_da} điểm, đóng góp ${String(Math.round(d.toi_da * d.he_so * 10) / 10).replace('.', ',')} trong 100 điểm của khóa.` : h('span', { class: 'kh-ty' }, 'Điều kiện bắt buộc: không giữ được thì chưa đạt, dù điểm cao.'));
    if (m.loai === 'tc') return h('p', {}, d.trong_yeu ? h('span', { class: 'kh-ty' }, 'Mục trọng yếu: phải đạt 2/2 điểm') : 'Mục thường: 0, 1 hoặc 2 điểm.');
    if (m.loai === 'kg') return h('p', { class: 'kh-doc' }, d.ma === 'MUC-DAT' ? `Đạt khi từ ${d.dat}/${d.toi_da} điểm, và ${ds.some((x) => x.d.he_so === 0) ? 'giữ đúng điều kiện bắt buộc' : 'mọi mục trọng yếu đều được 2 điểm'}.` : `${d.gio} giờ: ${d.ly_thuyet} giờ lý thuyết, ${d.thuc_hanh} giờ thực hành${k.luu_y ? '' : ' có giám sát'}. Chưa duyệt thì học viên không thấy số giờ.`);
    return [h('span', { class: 'kh-muc-do kh-muc-do--' + d.muc }, d.muc_ten), nd('Chủ đề ghi trên ảnh', d.chu_de), nd('Lời rà soát', d.ghi_chu), nd('Tác giả', d.tac_gia), d.muc === 'exclude' && h('p', { class: 'ot-nho' }, 'Mục này khóa vĩnh viễn, không bao giờ thành bài thực hành.')];
  }
  function duyet() {
    const q = cho(), m = dang ? ds.find((x) => id(x) === dang) : q[0];
    if (!m) return h('section', { class: 'ot-the' }, h('h2', {}, 'Không còn mục nào chờ duyệt'), h('p', {}, chinh().some((x) => x.tt === 'sua') ? 'Còn mục Thầy ghi cần sửa, xem ở Danh sách.' : 'Thầy có thể mở khóa cho học viên.'), h('div', { class: 'ot-hang' }, hoanTac(), nut('Xem danh sách', () => { the = 'ds'; man(); }, 'ot-nut--chinh')));
    const laDM = m.loai === 'dm', loi = h('div', { role: 'alert' }), ghi = h('textarea', { id: 'kh-ghi', rows: '3', maxlength: '600', placeholder: 'Ví dụ: thêm ý…, bỏ câu…' }); ghi.value = m.ghi || '';
    const oGhi = h('div', { class: 'nh-ghi', hidden: m.tt !== 'sua' }, h('label', { for: 'kh-ghi' }, 'Thầy muốn sửa gì? (nói hoặc gõ đều được)'), ghi, h('div', { class: 'ot-hang' }, nut('Lưu lời ghi', (e) => dat('sua', e.currentTarget), 'ot-nut--chinh'), nut('Tự sửa chữ ngay', () => sua(m))));
    async function dat(kq, b) {
      b.disabled = true; loi.replaceChildren();
      try {
        await goi('duyet', { loai: m.loai, ma: m.d.ma, pb: m.pb, kq, ghi: kq === 'sua' ? ghi.value : '' }); lui.push({ i: id(m), tt: m.tt, ghi: m.ghi }); Object.assign(m, { tt: kq, ghi: kq === 'sua' ? ghi.value.trim() : '' });
        tb = `${kq === 'duyet' ? 'Đã duyệt' : kq === 'sua' ? 'Đã ghi cần sửa' : 'Đã đưa về chờ duyệt'}: ${goiTen(m)}.`; dang = null; the = laDM ? 'dm' : 'duyet'; man(); toi();
      } catch (e) { b.disabled = false; if (e.ma === 401) return tai(); loi.replaceChildren(bao(e.message)); }
    }
    return [(tb || lui.length > 0) && h('div', { class: 'ot-hang nh-vua', role: 'status' }, h('p', {}, tb || 'Việc vừa làm có thể hoàn tác.'), hoanTac()),
      h('article', { class: 'ot-the nh-cau' }, h('p', { class: 'ot-nho' }, nhan(m), m.tt !== 'cho' && ` · ${TT[m.tt]}`), m.nhac && h('div', { class: 'nh-nhac' }, h('b', {}, 'Xin Thầy xem kỹ: '), m.nhac), h('h2', { class: 'ot-cau__hoi' }, m.d.ten), ruot(m), m.ban_truoc > 0 && h('p', { class: 'ot-nho' }, 'Học viên đang xem bản đã duyệt trước đó. Duyệt bản này thì bản mới thay vào.'), laDM && nguon(m), oGhi, loi, m.tt === 'duyet' && nut('Đưa về chờ duyệt', (e) => dat('cho', e.currentTarget), 'ot-nut--nho')),
      !laDM && q.length > 0 && h('p', { class: 'ot-nho ot-giua' }, `Còn ${q.length} mục chờ duyệt. `, q.length > 1 && h('button', { type: 'button', class: 'nh-chu', onclick: () => { dang = id(q[(q.indexOf(m) + 1) % q.length]); tb = ''; man(); toi(); } }, 'Để mục này sau')),
      h('div', { class: 'ot-chan nh-chan' }, nut('Cần sửa', () => { oGhi.hidden = false; ghi.focus(); oGhi.scrollIntoView({ block: 'center' }); }), nut(laDM ? 'Đúng như ảnh gốc' : 'Đúng, duyệt', (e) => dat('duyet', e.currentTarget), 'ot-nut--chinh'))];
  }
  function hoanTac() {
    const x = lui[lui.length - 1]; if (!x) return '';
    return nut('Hoàn tác', async (e) => { const m = ds.find((y) => id(y) === x.i); e.currentTarget.disabled = true; try { await goi('duyet', { loai: m.loai, ma: m.d.ma, pb: m.pb, kq: x.tt, ghi: x.ghi }); lui.pop(); Object.assign(m, { tt: x.tt, ghi: x.ghi }); dang = x.i; the = 'duyet'; tb = `Đã hoàn tác ${goiTen(m)}.`; } catch (er) { tb = er.message; } man(); toi(); }, 'ot-nut--nho');
  }
  function sua(m) {
    const F = { bai: [['ten', 'Tên bài', 2], ['muc_tieu', 'Mục tiêu', 3], ['noi_dung', 'Nội dung', 12], ['hoat_dong', 'Hoạt động tại lớp', 4]], tc: [['ten', 'Tiêu chí', 3]], dm: [['ten', 'Tên phương ghi trên ảnh', 2], ['ghi_chu', 'Lời rà soát', 4]], kg: [], pt: [] }[m.loai], so = m.loai !== 'kg' ? [] : m.d.ma === 'MUC-DAT' ? [['dat', `Điểm đạt (tối đa ${m.d.toi_da})`]] : [['gio', 'Tổng giờ'], ['ly_thuyet', 'Giờ lý thuyết'], ['thuc_hanh', 'Giờ thực hành có giám sát']], loi = h('div', { role: 'alert' });
    // Phần thêm: mỗi dòng chữ một ô, chỉ gửi ô đã đổi; mã và cặp số không sửa ở đây
    const oPT = (d, truoc, nhan1) => Object.keys(PT).filter((a) => typeof d[a] === 'string').map((a) => { const e = h('textarea', { id: 'kh-p-' + (truoc + a).replace(/\./g, '-'), rows: d[a].length > 90 ? 3 : 2, 'data-p': truoc + a }); e.value = d[a]; return [h('label', { for: e.id }, [nhan1, PT[a]].filter(Boolean).join(' · ') || 'Lời dẫn'), e]; });
    const ty = m.loai === 'tc' && m.d.he_so === undefined && h('input', { type: 'checkbox', id: 'kh-ty', checked: m.d.trong_yeu });
    const f = h('form', { class: 'ot-the nh-sua kh-sua' }, h('h2', {}, 'Sửa ' + goiTen(m)), m.loai === 'pt' && [oPT(m.d, '', ''), m.d.ds.map((x, i) => oPT(x, `ds.${i}.`, x.ten || `Dòng ${i + 1}`))].flat(3), F.map(([a, t, n]) => { const e = h('textarea', { id: 'kh-f-' + a, rows: n, 'data-f': a }); e.value = m.d[a] || ''; return [h('label', { for: e.id }, t), e]; }), so.map(([a, t]) => [h('label', { for: 'kh-f-' + a }, t), h('input', { type: 'number', inputmode: 'numeric', min: '0', id: 'kh-f-' + a, 'data-f': a, value: m.d[a] })]), ty && h('label', { class: 'nh-thi', for: 'kh-ty' }, ty, 'Mục trọng yếu'), loi, h('p', { class: 'ot-nho' }, 'Lưu xong mục này về chờ duyệt. Bản cũ vẫn được giữ.'), h('div', { class: 'ot-hang' }, h('button', { class: 'ot-nut ot-nut--chinh' }, 'Lưu bản sửa'), nut('Thôi', () => { dang = id(m); the = 'duyet'; man(); })));
    f.addEventListener('submit', async (e) => { e.preventDefault(); const d = Object.fromEntries([...f.querySelectorAll('[data-f]')].map((x) => [x.dataset.f, x.type === 'number' ? +x.value : x.value])); if (ty) d.trong_yeu = ty.checked; if (m.loai === 'pt') d.chu = Object.fromEntries([...f.querySelectorAll('[data-p]')].map((x) => [x.dataset.p, x.value])); try { await goi('sua', { loai: m.loai, ma: m.d.ma, pb: m.pb, d }); lui = []; dang = id(m); the = 'duyet'; tb = 'Đã lưu bản sửa. Thầy xem lại rồi duyệt.'; await tai(); toi(); } catch (x) { loi.replaceChildren(bao(x.message)); } });
    ve(f); window.scrollTo(0, 0);
  }
  function danhSach() {
    return h('section', { class: 'ot-the' }, h('p', {}, 'Bấm vào một mục để xem, duyệt lại hoặc sửa.'), h('ul', { class: 'nh-ds' }, chinh().map((m) => h('li', {}, h('button', { type: 'button', onclick: () => { dang = id(m); the = 'duyet'; tb = ''; man(); toi(); } }, h('small', {}, nhan(m)), h('span', {}, m.d.ten), h('small', { class: 'nh-tt nh-tt--' + m.tt }, TT[m.tt] + (m.ghi ? ': ' + m.ghi : '')))))));
  }

  /* ---------- Danh mục nội bộ: chỉ tìm theo mã, tên phương; không tìm theo bệnh ---------- */
  function nguon(m) {
    const s = h('select', { id: 'kh-ng' }, Object.entries(NG).map(([a, t]) => h('option', { value: a }, t))), g = h('textarea', { id: 'kh-ngg', rows: '2', maxlength: '600', placeholder: 'Tên sách, ấn bản, quyển, trang' }), loi = h('div', { role: 'status' }); s.value = m.nguon; g.value = m.nguon_ghi;
    return h('details', { class: 'ot-xl' }, h('summary', {}, h('b', {}, 'Đối chiếu sách gốc: ' + NG[m.nguon])), h('div', { class: 'nh-ghi' }, h('label', { for: 'kh-ng' }, 'Tình trạng nguồn'), s, h('label', { for: 'kh-ngg' }, 'Sách đã đối chiếu'), g, loi, nut('Lưu phần nguồn', async () => { try { await goi('nguon', { loai: 'dm', ma: m.d.ma, pb: m.pb, nguon: s.value, nguon_ghi: g.value }); m.nguon = s.value; m.nguon_ghi = g.value.trim(); loi.replaceChildren(h('p', {}, 'Đã lưu.')); } catch (e) { loi.replaceChildren(bao(e.message)); } })));
  }
  function danhMuc() {
    const a = ds.filter((m) => m.loai === 'dm'), ul = h('ul', { class: 'nh-ds' }), tim = h('input', { type: 'search', placeholder: 'Tìm theo mã hoặc tên phương', 'aria-label': 'Tìm theo mã hoặc tên phương' }); tim.value = timDM;
    const loc = () => { timDM = tim.value; const t = timDM.trim().toLowerCase(); ul.replaceChildren(...a.filter((m) => !t || (m.d.ma + ' ' + m.d.ten).toLowerCase().includes(t)).map((m) => h('li', {}, h('button', { type: 'button', onclick: () => { dang = id(m); the = 'duyet'; tb = ''; man(); toi(); } }, h('small', {}, nhan(m)), h('span', {}, m.d.ten), h('span', { class: 'kh-muc-do kh-muc-do--' + m.d.muc }, m.d.muc_ten), h('small', { class: 'nh-tt nh-tt--' + m.tt }, `${m.tt === 'duyet' ? 'Đúng như ảnh gốc' : TT[m.tt]} · nguồn: ${NG[m.nguon].toLowerCase()}${m.nhac ? ' · có lời nhắc' : ''}`))))); }; tim.addEventListener('input', loc); loc();
    return [(tb || lui.length > 0) && h('div', { class: 'ot-hang nh-vua', role: 'status' }, h('p', {}, tb || 'Việc vừa làm có thể hoàn tác.'), hoanTac()), h('section', { class: 'ot-the' }, h('h2', {}, `${a.length} mục từ ảnh tư liệu`), h('p', {}, 'Chỉ Thầy và giảng viên thấy. Học viên không có đường nào xem được. Duyệt ở đây nghĩa là "ghi đúng như ảnh gốc", không phải công nhận bài thuốc.'), tim, ul)];
  }

  /* ---------- Thực hành: hẹn lịch, chấm, ký ---------- */
  function thucHanh() {
    const hop = h('section', { class: 'ot-the' }, h('p', {}, 'Đang mở…')), homNay = new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Ho_Chi_Minh' });
    const taiHV = () => goi('hoc-vien', {}).then((d) => {
      const the1 = (x) => h('details', { class: 'ot-xl' }, h('summary', {}, h('small', {}, `Đã học ${x.xong}/${d.tong} bài`), h('b', {}, x.ten || 'Học viên ' + String(x.sdt).slice(-4))), h('div', { class: 'nh-ghi' },
        x.thuc_hanh.map((b) => h('div', { class: 'ot-hang' }, h('p', {}, `${ngay(b.ngay)}: ${b.tt === 'hen' ? 'đã hẹn thực hành' : `${String(b.tong).replace('.', ',')}/${b.toi_da} điểm, ${b.dat ? 'đạt' : 'cần ôn thêm'}, ${b.boi} ký`}${b.ghi ? '. ' + b.ghi : ''}`), b.tt === 'hen' && nut('Chấm', () => cham(x, d.kiem, b), 'ot-nut--nho', { disabled: !d.kiem }), b.tt === 'hen' && nut('Bỏ hẹn', async () => { try { await goi('bo-hen', { id: b.id }); taiHV(); } catch (e) { hop.prepend(bao(e.message)); } }, 'ot-nut--nho'))),
        h('div', { class: 'ot-hang ot-hang--nut' }, nut('Chấm buổi thực hành', () => cham(x, d.kiem), 'ot-nut--chinh', { disabled: !d.kiem }), nut('Hẹn ngày', () => cham(x, null, null, 1)))));
      hop.replaceChildren(h('h2', {}, 'Học viên'), ...[!d.kiem && h('p', {}, 'Muốn chấm, Thầy cần duyệt đủ các mục bảng kiểm và mức đạt trước.'), ...(d.ds.length ? d.ds.map(the1) : [h('p', {}, 'Chưa có học viên nào được duyệt vào nhóm này.')])].filter(Boolean));
    }).catch((e) => hop.replaceChildren(bao(e.message)));
    function cham(x, kiem, cu, chiHen) {
      const ma = (cu && cu.id) || crypto.randomUUID(), ng = h('input', { type: 'date', id: 'kh-ng-th', required: true, value: (cu && cu.ngay) || homNay }), g = h('textarea', { id: 'kh-nx', rows: '3', maxlength: '600' }), loi = h('div', { role: 'alert' }), ky = h('input', { type: 'checkbox', id: 'kh-ky' }); g.value = (cu && cu.ghi) || '';
      const f = h('form', { class: 'ot-the nh-sua kh-sua kh-cham' }, h('h2', {}, `${chiHen ? 'Hẹn thực hành' : 'Chấm thực hành'}: ${x.ten || 'học viên'}`), h('label', { for: ng.id }, 'Ngày'), ng,
        !chiHen && kiem.tc.map((c, i) => h('fieldset', {}, h('legend', {}, `${i + 1}. ${c.ten} `, c.trong_yeu && h('span', { class: 'kh-ty' }, c.he_so === 0 ? 'Bắt buộc' : 'Trọng yếu')), c.he_so > 0 ? h('div', { class: 'kh-cham__d' }, h('input', { type: 'number', inputmode: 'numeric', name: c.ma, min: '0', max: String(c.toi_da), step: '1', required: true, 'aria-label': `Điểm, tối đa ${c.toi_da}` }), h('span', {}, `/ ${c.toi_da}`)) : h('div', { class: 'kh-cham__n' }, c.he_so === 0 ? [['0', 'Chưa giữ đúng'], ['1', 'Giữ đúng']].map(([v, t]) => h('label', {}, h('input', { type: 'radio', name: c.ma, value: v, required: true }), t)) : [['0', 'Chưa đạt'], ['1', 'Cần hướng dẫn'], ['2', 'Đạt']].map(([v, t]) => h('label', {}, h('input', { type: 'radio', name: c.ma, value: v, required: true }), h('b', {}, v), t))))),
        h('label', { for: g.id }, chiHen ? 'Ghi chú' : 'Nhận xét và phần cần ôn'), g, h('p', { class: 'ot-nho' }, k.luu_y ? 'Xin không ghi điều riêng tư học viên đã kể, không ghi số thật của ai.' : 'Xin không ghi tên hay bệnh sử của người mẫu thực hành.'), !chiHen && h('label', { class: 'nh-thi', for: ky.id }, ky, 'Tôi đã trực tiếp giám sát và ký xác nhận. Ký rồi không sửa được.'), loi, h('div', { class: 'ot-hang' }, h('button', { class: 'ot-nut ot-nut--chinh' }, chiHen ? 'Lưu ngày hẹn' : 'Ký và lưu'), nut('Thôi', () => { man(); })));
      f.addEventListener('submit', async (e) => { e.preventDefault(); const b = f.querySelector('button'); b.disabled = true; try { const r = await goi(chiHen ? 'hen' : 'cham', { id: ma, uid: x.id, ngay: ng.value, ghi: g.value, ...(!chiHen && { ky: ky.checked, diem: Object.fromEntries(kiem.tc.map((c) => [c.ma, f.elements[c.ma].value === '' ? -1 : +f.elements[c.ma].value])) }) }); ve(h('section', { class: 'ot-the' }, h('h2', {}, chiHen ? 'Đã lưu ngày hẹn' : `Đã ký: ${String(r.tong).replace('.', ',')} điểm, ${r.dat ? 'đạt' : 'cần ôn thêm'}`), nut('Về danh sách học viên', man, 'ot-nut--chinh'))); window.scrollTo(0, 0); } catch (er) { b.disabled = false; loi.replaceChildren(bao(er.message)); } });
      ve(f); window.scrollTo(0, 0);
    }
    taiHV(); return hop;
  }

  function caiDat() {
    const d = ds.filter((m) => m.loai === 'bai' && m.tt === 'duyet').length, loi = h('div', { role: 'alert' });
    return h('section', { class: 'ot-the' }, h('h2', {}, 'Mở cho học viên'), h('p', {}, `Học viên chỉ thấy bài Thầy đã duyệt (hiện ${d} bài). Bài chưa duyệt được ẩn hẳn, không hiện tên. Người xem được là học viên của nhóm này, đã được Thầy duyệt vai trò và còn hạn.`), nut(k.mo ? 'Đóng khóa' : `Mở ${d} bài cho học viên`, async () => { try { await goi('mo', { mo: !k.mo }); await tai(); } catch (e) { loi.replaceChildren(bao(e.message)); } }, k.mo ? '' : 'ot-nut--chinh', { disabled: !k.mo && !d }), loi, h('p', {}, 'Câu hỏi của khóa duyệt và mở riêng ở ', h('a', { href: '/quan-tri/ngan-hang/' }, 'Ngân hàng đề'), '.'));
  }
  function nhap() {
    const kq = h('div', { class: 'nh-kq', role: 'status' }), tep = h('input', { type: 'file', id: 'kh-tep', accept: '.json,application/json', class: 'nh-tep' });
    tep.addEventListener('change', async () => {
      const x = tep.files[0]; if (!x) return; kq.replaceChildren(h('p', {}, 'Đang đọc tệp…')); let t; try { t = JSON.parse(await x.text()); } catch (e) { return kq.replaceChildren(bao('Tệp này không đọc được. Xin chọn đúng tệp khóa học (.json).')); }
      try {
        const r = await goi('nhap', { tep: t, xem: true }), q = r.quyet_dinh.duyet + r.quyet_dinh.sua, n = h('input', { type: 'checkbox', id: 'kh-nd' });
        kq.replaceChildren(h('h2', {}, r.ten), h('ul', { class: 'nh-tom' }, h('li', {}, `${r.so.phan} phần, ${r.so.bai} bài, ${r.so.pt ? `${r.so.pt} phần thêm, ` : ''}${r.so.tc} mục bảng kiểm, ${r.so.dm ? `${r.so.dm} mục danh mục nội bộ, ` : ''} ${r.so.cau} câu hỏi.`), h('li', {}, `${r.moi} mục mới, ${r.doi.length} mục đổi, ${r.giu} mục giữ nguyên.`), r.ban_cu.length > 0 && h('li', {}, 'Tệp chứa bản cũ hơn bản đang có, sẽ bỏ qua: ' + r.ban_cu.join(', ')), h('li', {}, 'Nhập tệp không tự duyệt mục nào.')), q > 0 ? h('label', { class: 'nh-thi', for: 'kh-nd' }, n, `Ghi nhận luôn phần đã duyệt trên bản xem thử: ${r.quyet_dinh.duyet} mục đúng, ${r.quyet_dinh.sua} mục cần sửa`) : '',
          nut('Nhập vào web', async (e) => { const b = e.currentTarget; b.disabled = true; try { const z = await goi('nhap', { tep: t, nhan_duyet: n.checked }); k = { ma: z.ma }; the = 'duyet'; dang = null; lui = []; tb = `Đã nhập ${z.moi} mục mới, ${z.doi.length} mục đổi.${z.khong_khop.length ? ` ${z.khong_khop.length} mục không khớp nội dung, xin duyệt lại.` : ''}`; await tai(); window.scrollTo(0, 0); } catch (er) { b.disabled = false; kq.append(bao(er.message)); } }, 'ot-nut--chinh'));
      } catch (e) { if (e.ma === 401) return tai(); kq.replaceChildren(bao(e.message), e.d && e.d.sai ? h('ul', { class: 'nh-tom' }, e.d.sai.map((s) => h('li', {}, s))) : ''); }
    });
    return h('section', { class: 'ot-the' }, h('h2', {}, 'Nhập tệp khóa học'), h('p', {}, 'Chọn tệp, xem trước rồi mới nhập. Nhập lại cùng một tệp không làm mất phần đã duyệt.'), h('label', { for: 'kh-tep' }, 'Tệp khóa học (.json)'), tep, kq);
  }
  function nhatKy() { const ul = h('ul', { class: 'nh-tom' }, h('li', {}, 'Đang tải…')); goi('nhat-ky', {}).then((d) => ul.replaceChildren(...(d.ds.length ? d.ds.map((x) => h('li', {}, h('b', {}, `${new Date(x.luc).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' })} · ${x.viec}`), `${x.ma ? ` ${x.ma}, bản ${x.pb}` : ''}${x.ghi ? '. ' + x.ghi : ''}. ${x.boi || ''}`)) : [h('li', {}, 'Chưa có việc nào.')]))).catch((e) => ul.replaceChildren(h('li', {}, e.message))); return h('section', { class: 'ot-the' }, h('h2', {}, 'Nhật ký quản trị'), ul); }
  tai();
})();
