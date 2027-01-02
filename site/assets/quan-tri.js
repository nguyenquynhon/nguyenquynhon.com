// Trang quản trị chung của web (một đăng nhập, Thầy chốt 05/12/2026). Thẻ Cộng đồng: đăng, sửa, ẩn bài;
// xem danh sách đăng ký tham gia. Thẻ Pháp Lành nằm ở quan-tri-pl.js, dùng window.QT bên dưới.
(function () {
  const API = '/api/cong-dong/qt/';
  const $ = s => document.querySelector(s);
  const fDN = $('[data-qt-dang-nhap]'), oChinh = $('[data-qt-chinh]'), fSua = $('[data-qt-sua]'), oDK = $('[data-qt-dk]');
  const oDS = $('[data-qt-ds]'), oAnh = $('[data-qt-anh]');
  let dangSua = null, anh = [], loai = [];

  function h(the, thuoc, ...con) {
    const el = document.createElement(the);
    for (const [k, v] of Object.entries(thuoc || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
      else if (k === 'class') el.className = v; else el.setAttribute(k, v === true ? '' : v);
    }
    for (const c of con.flat()) if (c !== null && c !== undefined && c !== false) el.append(c.nodeType ? c : String(c));
    return el;
  }
  function goi(duong, tuy = {}) {
    const dau = { 'x-qt': '1', ...(tuy.headers || {}) };
    if (tuy.json !== undefined) { dau['content-type'] = 'application/json'; tuy.body = JSON.stringify(tuy.json); }
    return fetch(API + duong, { method: tuy.method || 'GET', headers: dau, body: tuy.body, credentials: 'same-origin' })
      .then(async r => {
        const d = await r.json().catch(() => ({ loi: 'Có lỗi, xin thử lại.' }));
        if (r.status === 401 && duong !== 'dang-nhap') { hien('dn'); throw new Error(d.loi); }
        if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.');
        return d;
      });
  }
  const oThanh = $('[data-qt-thanh]'), oPL = $('[data-pl-qt]'), oAS = $('[data-as-qt]'), oDL = $('[data-dl-qt]'), oAPP = $('[data-app-qt]'), oTHE = $('[data-the-qt]');
  let nguoi = null;
  function hien(man) {
    fDN.hidden = man !== 'dn'; oChinh.hidden = man !== 'ds'; fSua.hidden = man !== 'sua'; oDK.hidden = man !== 'dk';
    oPL.hidden = man !== 'pl'; oAS.hidden = man !== 'as'; oDL.hidden = man !== 'dl'; oAPP.hidden = man !== 'app'; if (oTHE) oTHE.hidden = man !== 'the'; oThanh.hidden = man === 'dn';
    const tab = ['pl', 'as', 'dl', 'app', 'the'].includes(man) ? man : 'cd';
    document.querySelectorAll('[data-qt-tab]').forEach(b => b.setAttribute('aria-selected', String(b.dataset.qtTab === tab)));
    window.scrollTo(0, 0);
  }
  const coQuyen = q => !!nguoi && (nguoi.quyen.includes('*') || nguoi.quyen.includes(q));
  window.QT = { hien, h, coQuyen, nguoi: () => nguoi };
  document.querySelectorAll('[data-qt-tab]').forEach(b => b.addEventListener('click', () => {
    if (b.dataset.qtTab === 'pl') { hien('pl'); document.dispatchEvent(new Event('qt:pl')); }
    else if (b.dataset.qtTab === 'as') { hien('as'); document.dispatchEvent(new Event('qt:as')); }
    else if (b.dataset.qtTab === 'app') { hien('app'); document.dispatchEvent(new Event('qt:app')); }
    else if (b.dataset.qtTab === 'the') { hien('the'); document.dispatchEvent(new Event('qt:the')); }
    else if (b.dataset.qtTab === 'dl') { hien('dl'); document.dispatchEvent(new Event('qt:dl')); } else taiDS();
  }));
  const ngayVN = s => s ? s.split('-').reverse().join('/') : '';

  // ---------- Đăng nhập ----------
  fDN.addEventListener('submit', e => {
    e.preventDefault();
    const tb = fDN.querySelector('.thong-bao'); tb.textContent = 'Đang đăng nhập…';
    goi('dang-nhap', { method: 'POST', json: Object.fromEntries(new FormData(fDN)) })
      .then(() => { fDN.reset(); tb.textContent = ''; batDau(true); })
      .catch(err => { tb.textContent = err.message; });
  });
  $('[data-qt-thoat]').addEventListener('click', () => goi('dang-xuat', { method: 'POST' }).finally(() => hien('dn')));

  $('[data-qt-xem-mk]').addEventListener('change', e => { fDN.elements.mat_khau.type = e.target.checked ? 'text' : 'password'; });
  fDN.addEventListener('reset', () => { fDN.elements.mat_khau.type = 'password'; });

  function batDau(vuaVao) {
    goi('toi').then(d => {
      loai = d.loai;
      if (!d.nguoi) {
        hien('dn');
        if (vuaVao) fDN.querySelector('.thong-bao').textContent = 'Mật khẩu đúng nhưng trình duyệt này không giữ được phiên đăng nhập. Xin mở trang bằng Safari hoặc Chrome.';
        return;
      }
      nguoi = { ...d.nguoi, quyen: d.nguoi.quyen || [] };
      $('[data-qt-ten]').textContent = d.nguoi.ten;
      $('[data-qt-tab="cd"]').hidden = !coQuyen('cong_dong');
      $('[data-qt-tab="pl"]').hidden = !(coQuyen('pl_soan') || coQuyen('pl_dang'));
      $('[data-qt-tab="as"]').hidden = !coQuyen('asana_soan');
      const sel = fSua.elements.loai;
      sel.replaceChildren(h('option', { value: '' }, 'Chọn loại'), ...loai.map(x => h('option', {}, x)));
      $('[data-qt-tab="dl"]').hidden = $('[data-qt-tab="app"]').hidden = !coQuyen('*');
      if ($('[data-qt-tab="the"]')) $('[data-qt-tab="the"]').hidden = !coQuyen('the_xem');
      if (coQuyen('*')) { document.dispatchEvent(new Event('qt:dl-dem')); document.dispatchEvent(new Event('qt:app-dem')); document.dispatchEvent(new Event('qt:the-dem')); }
      if (location.hash === '#app' && coQuyen('*')) { hien('app'); document.dispatchEvent(new Event('qt:app')); }
      else if (location.hash === '#the' && coQuyen('the_xem')) { hien('the'); document.dispatchEvent(new Event('qt:the')); }
      else if (location.hash === '#dat-lich' && coQuyen('*')) { hien('dl'); document.dispatchEvent(new Event('qt:dl')); }
      else if (location.hash === '#84-asana' && coQuyen('asana_soan')) { hien('as'); document.dispatchEvent(new Event('qt:as')); }
      else if (location.hash === '#phap-lanh' || !coQuyen('cong_dong')) { hien('pl'); document.dispatchEvent(new Event('qt:pl')); }
      else taiDS();
    }).catch(() => hien('dn'));
  }

  // ---------- Danh sách bài ----------
  // Đơn đăng ký học gửi từ trang Công việc → Đăng ký học
  function taiHoc() {
    const o = $('[data-qt-hoc]');
    goi('hoc').then(({ dk }) => {
      const moi = dk.filter(x => !x.da_lien_he).length;
      o.hidden = false;
      o.replaceChildren(h('h2', {}, `Đơn đăng ký học: ${moi} đơn mới`), dk.length ? h('ol', { class: 'qt__dk-ds' }, dk.map(x => h('li', {},
        h('b', {}, x.ho_ten), ' · ', h('a', { href: 'https://zalo.me/' + x.dien_thoai.replace(/\D/g, '').replace(/^84/, '0'), target: '_blank', rel: 'noopener' }, x.dien_thoai),
        ' · ', x.chuong_trinh, x.da_lien_he ? ' · Đã liên hệ ✓' : '', x.ghi_chu ? h('small', {}, x.ghi_chu) : '',
        h('small', {}, new Date(x.luc).toLocaleString('vi-VN')),
        h('button', { type: 'button', class: 'qt__xoa-dk', onclick: () => goi('hoc/' + x.id, { method: 'PUT', json: { da_lien_he: !x.da_lien_he } }).then(taiHoc) }, x.da_lien_he ? 'Đánh dấu chưa liên hệ' : 'Đánh dấu đã liên hệ'),
        h('button', { type: 'button', class: 'qt__xoa-dk', onclick: () => { if (confirm(`Xóa đơn của ${x.ho_ten}?`)) goi('hoc/' + x.id, { method: 'DELETE' }).then(taiHoc); } }, 'Xóa đơn')))) : h('p', { class: 'mo' }, 'Chưa có đơn nào.'));
    }).catch(() => { o.hidden = true; });
  }
  // Đơn dự sự kiện gửi từ trang /su-kien/<slug>/: thống kê để đặt tiệc, gửi thiệp; đổi trạng thái; tải danh sách
  let locLe = '';
  function taiLe() {
    const o = $('[data-qt-le]');
    goi('le').then(({ dk, su_kien, trang_thai }) => {
      o.hidden = !dk.length;
      o.replaceChildren(...Object.entries(su_kien).filter(([k]) => dk.some(x => x.le === k)).flatMap(([k, sk]) => {
        const tat = dk.filter(x => x.le === k), du = tat.filter(x => x.trang_thai !== 'Không tham dự');
        const nguoi = l => l.reduce((s, x) => s + 1 + x.di_cung, 0), co = (x, p) => x.phan.split(',').includes(p);
        const phan = x => Object.entries(sk.hoat_dong).filter(([p]) => co(x, p)).map(([, t]) => t).join(', ');
        const nhom = [...new Set([...sk.doi_tuong, ...tat.map(x => x.vai_tro)])];
        // Bảng thống kê (Thầy 31/12/2026): số thư đã phát, số người dự, từng phần. Đơn "Không tham dự" không tính vào số người.
        const gon = v => (v || '').trim().replace(/\s+/g, ' ').toLocaleLowerCase('vi') || '(chưa ghi)';
        const boDau = v => String(v || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/đ/g, 'd').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
        const so3 = x => String(x.so_thu).padStart(3, '0'), trungVoi = x => tat.filter(y => y !== x && boDau(y.ho_ten) === boDau(x.ho_ten)), soTrung = tat.filter(x => trungVoi(x).length).length;
        const banTruoc = x => { try { return JSON.parse(x.sua_truoc || '[]'); } catch { return []; } };
        const TEN_COT = { ho_ten: 'tên', dien_thoai: 'điện thoại', dia_chi: 'địa chỉ', vai_tro: 'thành phần', don_vi: 'đơn vị', phan: 'hoạt động', di_cung: 'số người', ho_tro: 'cần hỗ trợ', gop_y: 'góp ý', tinh: 'tỉnh', chung_tay: 'chung tay' };
        const cuLa = b => Object.entries(b).filter(([c]) => TEN_COT[c]).map(([c, v]) => `${TEN_COT[c]}: ${c === 'phan' ? phan({ phan: v || '' }) : c === 'di_cung' ? 1 + v : c === 'chung_tay' ? (v ? 'có' : 'không') : v || '(trống)'}`).join('; ');
        const donVi = [...new Set(tat.map(x => gon(x.don_vi)))].sort((a, b) => tat.filter(x => gon(x.don_vi) === b).length - tat.filter(x => gon(x.don_vi) === a).length);
        const bang = (ten, muc, lay) => {
          const dong = (t, l) => { const c = l.filter(x => x.trang_thai !== 'Không tham dự'); return [t, l.length, nguoi(c), ...Object.keys(sk.hoat_dong).map(p => nguoi(c.filter(x => co(x, p))))]; };
          const tenDung = k => (tat.find(x => lay(x) === k && gon(x.don_vi) === k) || {}).don_vi || k;
          return h('div', { class: 'qt__tk' }, h('table', {}, h('thead', {}, h('tr', {}, [ten, 'Thư mời', 'Số người', ...Object.values(sk.hoat_dong)].map(t => h('th', { scope: 'col' }, t)))),
            h('tbody', {}, [...muc.map(k => dong(tenDung(k), tat.filter(x => lay(x) === k))), dong('Tổng cộng', tat)].map(r => h('tr', {}, r.map((v, i) => h(i ? 'td' : 'th', i ? {} : { scope: 'row' }, String(v))))))));
        };
        const ds = tat.filter(x => !locLe || x.vai_tro === locLe || x.trang_thai === locLe);
        const taiVe = () => {
          const o1 = v => { v = String(v ?? ''); if (/^[=+\-@\t]/.test(v)) v = "'" + v; return `"${v.replace(/"/g, '""')}"`; };  // không để ô bảng tính thành công thức
          const dong = [['Số thư', 'Mã', 'Thời gian', 'Sự kiện', 'Họ tên', 'Điện thoại', 'Doanh nghiệp, câu lạc bộ, khóa học', 'Tỉnh', 'Địa chỉ', 'Đối tượng', 'Số người', 'Hoạt động', 'Chung tay bữa tiệc', 'Cần hỗ trợ', 'Góp ý', 'Ghi chú', 'Trạng thái', 'Đã gửi thư mời', 'Trùng tên với thư', 'Sửa lần cuối'],
            ...[...ds].reverse().map(x => [x.so_thu, x.ma, new Date(x.luc).toLocaleString('vi-VN'), sk.ten, x.ho_ten, x.dien_thoai.replace(/^(\d{4})(\d{3})(\d{3})$/, '$1 $2 $3'), x.don_vi, x.tinh, x.dia_chi, x.vai_tro, 1 + x.di_cung, phan(x), x.chung_tay ? 'Có' : '', x.ho_tro, x.gop_y, x.ghi_chu, x.trang_thai, x.da_moi ? 'Rồi' : '', trungVoi(x).map(so3).join(', '), x.sua_luc ? new Date(x.sua_luc).toLocaleString('vi-VN') : ''])];
          const a = h('a', { href: URL.createObjectURL(new Blob(['\ufeff' + dong.map(d => d.map(o1).join(',')).join('\r\n')], { type: 'text/csv' })), download: `${k}.csv` });
          a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
        };
        return [h('h2', {}, `${sk.ten}: đã phát ${tat.length} thư mời, dự kiến ${nguoi(du)} người`),
          h('p', {}, Object.entries(sk.hoat_dong).map(([p, t]) => `${t}: ${nguoi(du.filter(x => co(x, p)))} người`).join(' · ')),
          sk.hoat_dong.tiec ? h('p', {}, h('b', {}, `Dự tiệc: ${nguoi(du.filter(x => co(x, 'tiec')))} người${sk.duoc_moi && sk.duoc_moi.tiec ? ` (${sk.duoc_moi.tiec}: ${nguoi(du.filter(x => co(x, 'tiec') && x.vai_tro === sk.duoc_moi.tiec))}, thành phần khác: ${nguoi(du.filter(x => co(x, 'tiec') && x.vai_tro !== sk.duoc_moi.tiec))})` : ''} · Hoan hỷ chung tay: ${du.filter(x => x.chung_tay).length} đơn`)) : '',
          bang('Thành phần', nhom, x => x.vai_tro),
          bang('Doanh nghiệp, câu lạc bộ, khóa học', donVi, x => gon(x.don_vi)),
          soTrung ? h('p', {}, h('b', {}, `Có ${soTrung} đơn trùng tên, khác số điện thoại.`), ' Khách đã báo là người khác, Thầy xem lại các đơn có dấu Trùng tên.') : '',
          h('p', { class: 'qt__nut' }, h('select', { 'aria-label': 'Lọc đơn', onchange: e => { locLe = e.target.value; taiLe(); } }, h('option', { value: '' }, 'Xem tất cả'), ...[...nhom, ...trang_thai].map(n => h('option', n === locLe ? { value: n, selected: '' } : { value: n }, n))),
            h('button', { class: 'nut vien', type: 'button', onclick: taiVe }, `Tải danh sách (${ds.length} đơn)`)),
          h('ol', { class: 'qt__dk-ds', style: 'list-style:none;padding-left:0' }, ds.map(x => h('li', {}, h('b', {}, `Thư số ${String(x.so_thu).padStart(3, '0')} · ${x.ho_ten}`), ' · ',
            h('a', { href: 'https://zalo.me/' + x.dien_thoai, target: '_blank', rel: 'noopener' }, x.dien_thoai), ` · ${x.vai_tro}${x.don_vi ? ' · ' + x.don_vi : ''}${x.tinh ? ' · ' + x.tinh : ''} · ${1 + x.di_cung} người`,
            trungVoi(x).length ? h('small', { class: 'qt__trung' }, 'Trùng tên với thư số ' + trungVoi(x).map(so3).join(', ')) : '', h('small', {}, phan(x) + (x.chung_tay ? ' · Hoan hỷ chung tay' : '')), x.dia_chi ? h('small', {}, x.dia_chi) : '', x.ho_tro ? h('small', {}, h('b', {}, 'Cần hỗ trợ: '), x.ho_tro) : '', x.gop_y ? h('small', {}, h('b', {}, 'Góp ý: '), x.gop_y) : '', x.ghi_chu ? h('small', {}, x.ghi_chu) : '', h('small', {}, `${x.ma} · ${new Date(x.luc).toLocaleString('vi-VN')}`),
            x.sua_luc ? h('details', {}, h('summary', {}, `Khách đã sửa ${banTruoc(x).length} lần, lần cuối ${new Date(x.sua_luc).toLocaleString('vi-VN')}`), ...[...banTruoc(x)].reverse().map(b => h('small', {}, `Trước lần sửa ${new Date(b.luc).toLocaleString('vi-VN')}, ${cuLa(b)}`))) : '',
            h('select', { 'aria-label': `Trạng thái đơn của ${x.ho_ten}`, onchange: e => goi('le/' + x.id, { method: 'PUT', json: { trang_thai: e.target.value } }).then(taiLe).catch(err => { alert(err.message); taiLe(); }) }, trang_thai.map(t => h('option', t === x.trang_thai ? { selected: '' } : {}, t))),
            h('label', { class: 'qt__da-moi' }, h('input', { type: 'checkbox', ...(x.da_moi ? { checked: '' } : {}), onchange: e => goi('le/' + x.id, { method: 'PUT', json: { da_moi: e.target.checked } }).then(taiLe).catch(err => { alert(err.message); taiLe(); }) }), ' Đã gửi thư mời qua Zalo'),
            h('button', { type: 'button', class: 'qt__xoa-dk', onclick: () => { if (confirm(`Xóa đơn của ${x.ho_ten}?`)) goi('le/' + x.id, { method: 'DELETE' }).then(taiLe); } }, 'Xóa đơn'))))];
      }));
    }).catch(() => { o.hidden = true; });
  }
  function taiDS() {
    hien('ds'); taiHoc(); taiLe();
    oDS.replaceChildren(h('p', { class: 'mo' }, 'Đang tải…'));
    goi('bai').then(d => {
      if (!d.bai.length) return oDS.replaceChildren(h('p', { class: 'mo' }, 'Chưa có bài nào. Bấm "+ Bài mới" để đăng bài đầu tiên.'));
      oDS.replaceChildren(h('ul', { class: 'qt__ds' }, d.bai.map(b => h('li', { class: b.trang_thai === 'an' ? 'qt__an' : '' },
        h('div', {},
          h('p', { class: 'qt__meta' }, h('span', { class: 'nhan' }, b.loai), b.ghim ? ' ✦ Ghim' : '', b.ngay ? ' · ' + ngayVN(b.ngay) : '',
            b.trang_thai === 'an' ? ' · Đang ẩn' : '', b.anh.length ? ` · ${b.anh.length} ảnh` : ' · Chưa có ảnh', ' · ', b.tac_gia),
          h('b', {}, b.tieu_de),
          b.dang_ky ? h('p', { class: 'qt__meta' }, `Đăng ký tham gia: ${b.so_dk.n} đơn, ${b.so_dk.s} người`) : ''),
        h('div', { class: 'qt__nut' },
          h('button', { class: 'nut vien', type: 'button', onclick: () => moSua(b) }, 'Sửa'),
          b.trang_thai === 'dang' ? h('a', { class: 'nut vien', href: `/cong-dong/bai?id=${b.id}`, target: '_blank' }, 'Xem ↗') : '',
          b.dang_ky || b.so_dk.n ? h('button', { class: 'nut vien', type: 'button', onclick: () => moDK(b) }, 'Danh sách đăng ký') : '',
          h('button', { class: 'nut vien qt__xoa', type: 'button', onclick: () => xoa(b) }, 'Xóa'))))));
    }).catch(err => oDS.replaceChildren(h('p', { class: 'mo' }, err.message)));
  }
  function xoa(b) {
    if (!confirm(`Xóa hẳn bài "${b.tieu_de}" cùng ảnh và danh sách đăng ký của bài? Không lấy lại được.\n\nMuốn tạm cất thì bấm Hủy, rồi vào Sửa và bỏ chọn "Hiện trên web".`)) return;
    goi('bai/' + b.id, { method: 'DELETE' }).then(taiDS).catch(err => alert(err.message));
  }

  // ---------- Soạn và sửa bài ----------
  $('[data-qt-moi]').addEventListener('click', () => moSua(null));
  $('[data-qt-huy]').addEventListener('click', taiDS);
  function moSua(b) {
    dangSua = b; fSua.reset();
    $('[data-qt-sua-tieu-de]').textContent = b ? 'Sửa bài' : 'Bài mới';
    const e = fSua.elements;
    if (b) {
      for (const k of ['loai', 'tieu_de', 'ngay', 'gio', 'dia_diem', 'tom_tat', 'noi_dung']) e[k].value = b[k] || '';
      e.ghim.checked = b.ghim; e.dang_ky.checked = b.dang_ky; e.hien.checked = b.trang_thai !== 'an';
    }
    anh = b ? [...b.anh] : [];
    veAnh(); fSua.querySelector('.thong-bao').textContent = '';
    hien('sua');
  }
  function veAnh() {
    oAnh.replaceChildren(...anh.map((id, i) => h('figure', {},
      h('img', { src: id.startsWith('/') ? id : `/api/cong-dong/anh/${id}`, alt: '' }),
      h('figcaption', {}, i === 0 ? h('span', { class: 'nhan' }, 'Ảnh bìa') : h('button', { type: 'button', onclick: () => { anh.unshift(anh.splice(i, 1)[0]); veAnh(); } }, 'Làm ảnh bìa'),
        h('button', { type: 'button', onclick: () => { anh.splice(i, 1); veAnh(); } }, 'Bỏ')))));
  }
  // Thu nhỏ ảnh trong trình duyệt trước khi tải lên (cạnh dài 1600px)
  async function thuNho(file) {
    const bm = await createImageBitmap(file);
    const k = Math.min(1, 1600 / Math.max(bm.width, bm.height));
    const c = document.createElement('canvas'); c.width = Math.round(bm.width * k); c.height = Math.round(bm.height * k);
    c.getContext('2d').drawImage(bm, 0, 0, c.width, c.height);
    let blob = await new Promise(r => c.toBlob(r, 'image/webp', 0.82));
    if (!blob || blob.type !== 'image/webp') blob = await new Promise(r => c.toBlob(r, 'image/jpeg', 0.85));
    return blob;
  }
  $('[data-qt-file]').addEventListener('change', async e => {
    const tb = fSua.querySelector('.thong-bao');
    const files = [...e.target.files].slice(0, 10 - anh.length);
    e.target.value = '';
    for (const [i, f] of files.entries()) {
      tb.textContent = `Đang tải ảnh ${i + 1}/${files.length}…`;
      try {
        const blob = await thuNho(f);
        const d = await goi('anh', { method: 'POST', headers: { 'content-type': blob.type }, body: blob });
        anh.push(d.id); veAnh();
      } catch (err) { tb.textContent = `Ảnh "${f.name}" chưa tải được: ${err.message}`; return; }
    }
    tb.textContent = files.length ? 'Đã tải ảnh. Nhớ bấm "Lưu bài".' : 'Mỗi bài tối đa 10 ảnh.';
  });
  fSua.addEventListener('submit', e => {
    e.preventDefault();
    if (!fSua.reportValidity()) return;
    const el = fSua.elements, tb = fSua.querySelector('.thong-bao');
    const d = { loai: el.loai.value, tieu_de: el.tieu_de.value, ngay: el.ngay.value, gio: el.gio.value, dia_diem: el.dia_diem.value,
      tom_tat: el.tom_tat.value, noi_dung: el.noi_dung.value, anh, ghim: el.ghim.checked, dang_ky: el.dang_ky.checked,
      trang_thai: el.hien.checked ? 'dang' : 'an' };
    tb.textContent = 'Đang lưu…';
    goi(dangSua ? 'bai/' + dangSua.id : 'bai', { method: dangSua ? 'PUT' : 'POST', json: d })
      .then(taiDS).catch(err => { tb.textContent = err.message; });
  });

  // ---------- Danh sách đăng ký tham gia ----------
  function moDK(b) {
    hien('dk');
    oDK.replaceChildren(h('p', { class: 'mo' }, 'Đang tải…'));
    goi('dang-ky/' + b.id).then(d => {
      const tong = d.dk.reduce((s, x) => s + x.so_nguoi, 0);
      const chu = d.dk.map((x, i) => `${i + 1}. ${x.ho_ten} · ${x.dien_thoai} · ${x.so_nguoi} người${x.ghi_chu ? ' · ' + x.ghi_chu : ''}`).join('\n');
      oDK.replaceChildren(
        h('h2', {}, b.tieu_de), h('p', { class: 'mo' }, `${d.dk.length} đơn · ${tong} người`),
        d.dk.length ? h('ol', { class: 'qt__dk-ds' }, d.dk.map(x => h('li', {},
          h('b', {}, x.ho_ten), ' · ', h('a', { href: 'https://zalo.me/' + x.dien_thoai.replace(/\D/g, ''), target: '_blank', rel: 'noopener' }, x.dien_thoai),
          ` · ${x.so_nguoi} người`, x.ghi_chu ? h('small', {}, x.ghi_chu) : '',
          h('small', {}, new Date(x.luc).toLocaleString('vi-VN')),
          h('button', { type: 'button', class: 'qt__xoa-dk', onclick: () => { if (confirm(`Xóa đơn của ${x.ho_ten}?`)) goi('dang-ky/' + x.id, { method: 'DELETE' }).then(() => moDK(b)); } }, 'Xóa đơn')))) : h('p', {}, 'Chưa có ai đăng ký.'),
        h('div', { class: 'nhom-nut' },
          d.dk.length ? h('button', { class: 'nut', type: 'button', onclick: e => navigator.clipboard.writeText(`${b.tieu_de}\n${chu}`).then(() => { e.target.textContent = 'Đã chép ✓'; }) }, 'Chép danh sách') : '',
          h('button', { class: 'nut vien', type: 'button', onclick: taiDS }, '← Danh sách bài')));
    }).catch(err => oDK.replaceChildren(h('p', {}, err.message)));
  }

  batDau();
})();
