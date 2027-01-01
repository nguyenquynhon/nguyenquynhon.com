// Quản trị · thẻ Đặt lịch (22/12/2026): đơn khách gửi từ trang Đặt lịch, xác nhận, giữ chỗ, ngày nghỉ. Chỉ tài khoản Admin (có thông tin sức khỏe).
// Đăng nhập dùng chung (quan-tri.js, window.QT). Máy chủ: worker/dat-lich.js.
(function () {
  const o = document.querySelector('[data-dl-qt]');
  if (!o || !window.QT) return;
  const h = window.QT.h, API = '/api/thuc-hanh/qt/dat-lich';
  const THU = ['Chủ nhật', 'Thứ hai', 'Thứ ba', 'Thứ tư', 'Thứ năm', 'Thứ sáu', 'Thứ bảy'];
  const TT = { moi: 'Mới, chờ xác nhận', xac_nhan: 'Đã xác nhận', xong: 'Đã chăm sóc', huy: 'Đã hủy' };
  const NHAN = [['nhu_cau', 'Nhu cầu'], ['mo_ta', 'Tình trạng'], ['bao_lau', 'Xuất hiện bao lâu'], ['chan_doan', 'Đã được chẩn đoán'], ['noi_dieu_tri', 'Nơi đã điều trị'], ['pp_dieu_tri', 'Cách đã điều trị'],
    ['dung_thuoc', 'Đang dùng thuốc'], ['thuoc', 'Tên thuốc'], ['bo_sung', 'Lưu ý thêm'], ['phuong_phap', 'Mong muốn chăm sóc'], ['ky_vong', 'Kỳ vọng'], ['hinh_thuc', 'Hình thức'], ['gioi_tinh', 'Giới tính'], ['dia_chi', 'Địa chỉ']];
  const ngayVN = s => { if (!s) return 'Chưa chọn ngày'; const [y, m, d] = s.split('-'); return `${THU[new Date(+y, m - 1, +d).getDay()]}, ${d}/${m}/${y}`; };
  let loc = 'sap-toi';

  function goi(duong, than) {
    return fetch(API + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
      .then(async r => { const d = await r.json().catch(() => ({})); if (r.status === 401) window.QT.hien('dn'); if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.'); return d; });
  }
  const lam = (duong, than) => goi(duong, than).then(d => { if (d.qua_so) alert('Đã lưu. Ngày này đang có hơn 3 khách.'); return tai(); }).catch(e => alert(e.message));

  function the(r) {
    const ngay = h('input', { type: 'date', value: r.ngay, 'aria-label': 'Ngày hẹn' }), gio = h('input', { value: r.khung_gio, maxlength: 60, placeholder: 'Giờ hẹn, ví dụ 9:00', 'aria-label': 'Giờ hẹn' });
    const mo = r.trang_thai === 'moi' || r.trang_thai === 'xac_nhan';
    const sinh = [r.data.sinh_ngay, r.data.sinh_thang, r.data.sinh_nam].filter(Boolean).join('/');
    const ct = NHAN.filter(([k]) => r.data[k] && r.data[k].length).map(([k, t]) => h('p', {}, h('b', {}, t + ': '), Array.isArray(r.data[k]) ? r.data[k].join(', ') : r.data[k]));
    if (sinh) ct.push(h('p', {}, h('b', {}, 'Ngày sinh: '), sinh));
    const luu = tt => lam('/sua', { id: r.id, ngay: ngay.value, khung_gio: gio.value, ...(tt ? { trang_thai: tt } : {}) });
    return h('li', { class: 'qt-dl__don' + (r.trang_thai === 'moi' ? ' qt-dl__don--moi' : '') + (mo ? '' : ' qt__an') },
      h('p', { class: 'qt__meta' }, h('span', { class: 'nhan' }, TT[r.trang_thai]), ` · ${r.ma}`, r.so_cho > 1 ? ` · giữ ${r.so_cho} chỗ` : ''),
      h('p', { class: 'qt-dl__ngay' }, ngayVN(r.ngay), r.khung_gio ? ` · ${r.khung_gio}` : ''),
      h('p', { class: 'qt-dl__ten' }, h('b', {}, r.ho_ten), r.dien_thoai ? [' ', h('a', { href: 'tel:' + r.dien_thoai }, r.dien_thoai), ' · ', h('a', { href: 'https://zalo.me/' + r.dien_thoai, target: '_blank', rel: 'noopener' }, 'Nhắn Zalo')] : ''),
      ct.length ? h('details', { open: r.trang_thai === 'moi' }, h('summary', {}, 'Tình trạng sức khỏe'), ct) : '',
      mo ? h('div', { class: 'qt-dl__sua' }, ngay, gio) : '',
      h('div', { class: 'qt__nut' },
        mo ? h('button', { class: 'nut', type: 'button', onclick: () => luu('xac_nhan') }, r.trang_thai === 'moi' ? 'Xác nhận lịch' : 'Lưu ngày giờ') : '',
        r.trang_thai === 'xac_nhan' ? h('button', { class: 'nut vien', type: 'button', onclick: () => luu('xong') }, 'Đã chăm sóc') : '',
        mo ? h('button', { class: 'nut vien', type: 'button', onclick: () => confirm(`Hủy lịch của ${r.ho_ten}? Chỗ này sẽ mở lại cho khách khác.`) && luu('huy') }, 'Hủy lịch') : '',
        !mo ? h('button', { class: 'nut vien qt__xoa', type: 'button', onclick: () => confirm(`Xóa hẳn đơn của ${r.ho_ten}? Không lấy lại được.`) && lam('/xoa', { id: r.id }) }, 'Xóa đơn') : ''));
  }

  function soMoi(n) { const b = document.querySelector('[data-qt-tab="dl"]'); if (b) b.textContent = n ? `Đặt lịch (${n} mới)` : 'Đặt lịch'; }
  // Người tra "Sức khỏe lưu tâm" và đã đồng ý được liên hệ (worker/luu-tam.js)
  const lt = h('div', { class: 'the' });
  function taiLT() {
    return fetch('/api/thuc-hanh/qt/luu-tam', { credentials: 'same-origin' }).then(r => (r.ok ? r.json() : { ds: [] })).then(({ ds, gop_y = [] }) => {
      lt.hidden = !ds.length && !gop_y.length;
      const cong = (o) => gop_y.filter(r => Object.keys(o).every(k => r[k] === o[k])).reduce((t, r) => t + r.so, 0);
      const dong = (ten, o) => h('li', {}, h('b', {}, ten), `: ${cong({ ...o, muc: 'dung' })} đúng, ${cong({ ...o, muc: 'mot-phan' })} một phần, ${cong({ ...o, muc: 'chua' })} chưa đúng`);
      lt.replaceChildren(h('details', {}, h('summary', {}, `Muốn được tư vấn, từ trang giải mã sức khỏe (${ds.length})`),
        h('ul', { class: 'qt-dl' }, ds.map(r => h('li', { class: 'qt-dl__don' },
          h('p', { class: 'qt-dl__ten' }, h('b', {}, r.ten), r.phapDanh ? ` · pháp danh ${r.phapDanh}` : ''),
          h('p', {}, `Sinh ${r.d}/${r.m}/${r.y} · ${r.gioi === 'nu' ? 'Nữ' : 'Nam'} · `, h('a', { href: 'tel:' + r.sdt }, r.sdt), ' · ', h('a', { href: 'https://zalo.me/' + r.sdt, target: '_blank', rel: 'noopener' }, 'Nhắn Zalo')),
          h('p', { class: 'qt__meta' }, `Lưu ngày ${new Date(r.luc).toLocaleDateString('vi-VN')}`))))),
        gop_y.length ? h('details', {}, h('summary', {}, `Người xem thấy lời giải mã đúng không (${cong({})} lượt bấm, không ghi tên)`),
          h('ul', {}, [['tienThien', 'Tiên thiên'], ['hauThien', 'Hậu thiên'], ['namNay', 'Năm nay']].flatMap(([phan, ten]) => [...new Set(gop_y.filter(r => r.phan === phan).map(r => r.hanh))].map(hanh => dong(`${ten}, hành ${hanh}`, { phan, hanh }))))) : '');
    }).catch(() => { lt.hidden = true; });
  }
  function tai() {
    return goi('').then(d => {
      soMoi(d.ds.filter(r => r.trang_thai === 'moi').length);
      const mo = r => r.trang_thai === 'moi' || (r.trang_thai === 'xac_nhan' && r.ngay >= d.hom_nay);
      const ds = d.ds.filter(r => (loc === 'sap-toi') === mo(r));
      if (loc === 'sap-toi') ds.sort((a, b) => (a.trang_thai !== 'moi') - (b.trang_thai !== 'moi') || (a.ngay || '9').localeCompare(b.ngay || '9'));
      const f = h('form', { class: 'form the qt-dl__giu', onsubmit: e => { e.preventDefault(); lam('/giu-cho', Object.fromEntries(new FormData(f))); } },
        h('p', {}, h('b', {}, 'Giữ chỗ'), ' cho khách gọi điện, nhắn Zalo, hoặc cho ngày nghỉ. Mỗi ngày tối đa 3 khách.'),
        h('div', { class: 'qt-dl__o' },
          h('label', {}, 'Ngày', h('input', { type: 'date', name: 'ngay', required: true, min: d.hom_nay })),
          h('label', {}, 'Giờ', h('input', { name: 'khung_gio', maxlength: 60 })),
          h('label', {}, 'Tên khách', h('input', { name: 'ho_ten', maxlength: 80 })),
          h('label', {}, 'Số điện thoại', h('input', { name: 'dien_thoai', type: 'tel', maxlength: 15 })),
          h('label', {}, 'Số chỗ', h('select', { name: 'so_cho' }, h('option', { value: 1 }, '1 khách'), h('option', { value: 2 }, '2 khách'), h('option', { value: 3 }, 'Nghỉ cả ngày')))),
        h('button', { class: 'nut vien', type: 'submit' }, 'Giữ chỗ'));
      o.replaceChildren(
        h('div', { class: 'qt__nut qt-dl__loc' }, [['sap-toi', 'Sắp tới'], ['cu', 'Đã qua và đã hủy']].map(([k, t]) => h('button', { type: 'button', class: loc === k ? 'nut' : 'nut vien', 'aria-pressed': String(loc === k), onclick: () => { loc = k; tai(); } }, t))),
        ds.length ? h('ul', { class: 'qt-dl' }, ds.map(the)) : h('p', { class: 'mo' }, loc === 'cu' ? 'Chưa có đơn cũ.' : 'Chưa có lịch hẹn nào sắp tới.'), f, lt);
      taiLT();
    }).catch(e => o.replaceChildren(h('p', { class: 'mo' }, e.message)));
  }
  document.addEventListener('qt:dl', tai);
  document.addEventListener('qt:dl-dem', () => goi('').then(d => soMoi(d.ds.filter(r => r.trang_thai === 'moi').length)).catch(() => {}));
})();
