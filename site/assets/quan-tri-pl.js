// Thẻ Pháp Lành trong trang quản trị chung (P2, 05/12/2026).
// Đăng nhập dùng chung với cả web (quan-tri.js, window.QT). Quý Nhơn đăng pháp; trợ lý soạn nháp, gửi duyệt.
// Ô nhập theo "Mẫu điền một Pháp Lành" 17 phần (phần 14–17 web tự làm).
(function () {
  const API = '/api/phap-lanh/qt/';
  const o = document.querySelector('[data-pl-qt]');
  if (!o || !window.QT) return;
  const { h } = window.QT;
  const TT = { nhap: 'Bản nháp', cho_duyet: 'Chờ Thầy duyệt', da_dang: 'Đã đăng', luu_tru: 'Lưu trữ' };
  let K = null, loc = '', ds = [];

  function goi(duong, tuy = {}) {
    const dau = { 'x-qt': '1' };
    if (tuy.json !== undefined) { dau['content-type'] = 'application/json'; tuy.body = JSON.stringify(tuy.json); }
    return fetch(API + duong, { method: tuy.method || 'GET', headers: dau, body: tuy.body, credentials: 'same-origin' })
      .then(async r => {
        const d = await r.json().catch(() => ({ loi: 'Có lỗi, xin thử lại.' }));
        if (r.status === 401) { window.QT.hien('dn'); throw new Error(d.loi || 'Xin đăng nhập lại.'); }
        if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.');
        return d;
      });
  }
  const tenNhom = k => (K.nhom.find(x => x[0] === k) || [, k])[1];
  const ngayGio = s => s ? new Date(s).toLocaleString('vi-VN', { dateStyle: 'short', timeStyle: 'short' }) : '';
  const tenTk = tk => ({ thay: 'Admin', 'tro-ly-1': 'Assistant 1', 'tro-ly-2': 'Assistant 2' }[tk] || tk);

  document.addEventListener('qt:pl', () => {
    if (K) return veDS();
    o.replaceChildren(h('p', { class: 'mo' }, 'Đang tải…'));
    goi('khung').then(d => { K = d; veDS(); }).catch(e => o.replaceChildren(h('p', {}, e.message)));
  });

  // ---------- Danh sách pháp ----------
  function veDS() {
    window.QT.hien('pl');
    o.replaceChildren(h('p', { class: 'mo' }, 'Đang tải…'));
    goi('phap').then(d => { ds = d.phap; veBang(); }).catch(e => o.replaceChildren(h('p', {}, e.message)));
  }
  function veBang() {
    const loc_ds = ds.filter(p => !loc || p.trang_thai === loc);
    const dem = k => ds.filter(p => p.trang_thai === k).length;
    o.replaceChildren(
      h('div', { class: 'qt__thanh' },
        h('span', { class: 'qt__nut' }, ['', 'nhap', 'cho_duyet', 'da_dang', 'luu_tru'].map(k =>
          h('button', { type: 'button', class: 'nut vien' + (loc === k ? ' qt__dang-loc' : ''), onclick: () => { loc = k; veBang(); } },
            k ? `${TT[k]} (${dem(k)})` : `Tất cả (${ds.length})`))),
        h('span', { class: 'qt__nut' },
          h('a', { class: 'nut vien', href: '/thuc-hanh/', target: '_blank' }, 'Xem Pháp Lành ↗'),
          h('button', { class: 'nut', type: 'button', onclick: () => moSua(null) }, '+ Pháp mới'))),
      h('p', { class: 'qt__meta' }, K.la_thay
        ? 'Pháp chỉ hiện trên web khi Thầy bấm "Đăng lên web". Trợ lý gửi bài sang "Chờ Thầy duyệt".'
        : 'Bạn soạn nháp rồi bấm "Gửi Thầy duyệt". Chỉ Quý Nhơn đăng pháp lên web.'),
      loc_ds.length ? h('ul', { class: 'qt__ds' }, loc_ds.map(p => h('li', { class: p.trang_thai === 'luu_tru' ? 'qt__an' : '' },
        h('div', {},
          h('p', { class: 'qt__meta' }, h('span', { class: 'nhan' }, TT[p.trang_thai]), ` · ${tenNhom(p.nhom)}`, p.thoi_luong ? ` · ${p.thoi_luong} phút` : '',
            ` · sửa ${ngayGio(p.sua_luc)} bởi ${tenTk(p.sua_boi)}`),
          h('b', {}, `${p.ma} · ${p.ten || '(chưa có tên)'}`)),
        h('div', { class: 'qt__nut' },
          h('button', { class: 'nut vien', type: 'button', onclick: () => moSua(p.ma) }, 'Sửa'),
          h('a', { class: 'nut vien', href: API + 'xem-thu/' + p.ma, target: '_blank' }, 'Xem thử ↗'),
          p.trang_thai === 'da_dang' ? h('a', { class: 'nut vien', href: `/thuc-hanh/phap/${p.ma}/`, target: '_blank' }, 'Trên web ↗') : ''))))
        : h('p', { class: 'mo' }, ds.length ? 'Không có pháp nào ở mục này.' : 'Chưa có pháp nào. Bấm "+ Pháp mới" để soạn pháp đầu tiên theo mẫu 17 phần.'));
  }

  // ---------- Soạn, sửa một pháp ----------
  const O_DAI = [
    ['gioi_thieu', '2. Giới thiệu ngắn', '2–3 câu, ý nghĩa của pháp.', 3],
    ['muc_dich', '3. Mục đích thực hành', 'Pháp này hỗ trợ điều gì. Không dùng chữ "chữa khỏi".', 3],
    ['doi_tuong', '4. Đối tượng phù hợp', '', 3],
    ['than_trong', '5. Trường hợp cần thận trọng', 'Có thai, cao huyết áp, chấn thương, sau mổ…; khi nào dừng lại. Bắt buộc trước khi đăng.', 5],
    ['chuan_bi', '6. Chuẩn bị', 'Chỗ, giờ, dụng cụ, trang phục.', 3],
  ];
  const O_SAU = [
    ['media', '8. Hình ảnh, video, audio', 'Tạm ghi tên file. Audio giọng Thầy sẽ gắn khi có.', 2],
    ['tieu_chi', '9. Tiêu chí hoàn thành', 'Thế nào là đã làm xong một lượt.', 2],
    ['quan_chieu', '10. Câu hỏi quán chiếu sau thực hành', '1–3 câu, ý Ngộ.', 3],
    ['trac_nghiem', '11. Trắc nghiệm liên quan', 'Mỗi câu: câu hỏi, đáp án, đáp án đúng, giải thích, nguồn. Lưu sẵn, hiện trên web ở bước Trắc nghiệm (P4).', 4],
    ['bo_tro', '12. Pháp bổ trợ', 'Tên hoặc mã pháp nên làm kèm.', 2],
    ['lo_trinh', '13. Lộ trình liên quan', '', 2],
    ['nguon', 'Nguồn tham khảo', 'Sách, tài liệu YHCT, nghiên cứu; hoặc "kinh nghiệm thực hành của tôi".', 3],
  ];
  const vung = ([k, nhan, goi_y, dong]) => h('label', {}, nhan, goi_y ? h('small', {}, ` (${goi_y})`) : '', h('textarea', { name: k, rows: dong }));

  function moSua(ma) {
    o.replaceChildren(h('p', { class: 'mo' }, 'Đang tải…'));
    window.scrollTo(0, 0);
    (ma ? goi('phap/' + ma) : Promise.resolve({ phap: null })).then(d => veForm(d.phap)).catch(e => o.replaceChildren(h('p', {}, e.message)));
  }

  function veForm(p) {
    const moi = !p;
    const khoa = !moi && !K.la_thay && ['da_dang', 'luu_tru'].includes(p.trang_thai);
    const oBuoc = h('ol', { class: 'qt__buoc' });
    const tb = h('p', { class: 'thong-bao', role: 'status' });
    const f = h('form', { class: 'form the qt__sua qt__pl', novalidate: true },
      h('h2', {}, moi ? 'Pháp mới' : `${p.ma} · ${p.ten || '(chưa có tên)'}`),
      !moi ? h('p', { class: 'qt__meta' }, h('span', { class: 'nhan' }, TT[p.trang_thai]), ` · tạo bởi ${tenTk(p.tao_boi)} ${ngayGio(p.tao_luc)}`,
        p.dang_luc ? ` · đăng ${ngayGio(p.dang_luc)}` : '') : '',
      khoa ? h('p', { class: 'pl-canh-bao' }, 'Pháp này đã đăng hoặc đã lưu trữ. Chỉ Quý Nhơn sửa được; nếu cần sửa, xin nhờ Thầy chuyển về bản nháp.') : '',
      h('fieldset', {}, h('legend', {}, 'Thông tin chung'),
        h('div', { class: 'hai' },
          h('label', {}, 'Nhóm chủ quản ', h('em', {}, '*'), h('select', { name: 'nhom', required: true, disabled: !moi },
            h('option', { value: '' }, 'Chọn nhóm'), K.nhom.map(([k, t, c]) => h('option', { value: k }, `${t} (${c})`)))),
          h('label', {}, 'Mã số', h('small', {}, moi ? ' (tự gợi ý mã trống kế tiếp, sửa được)' : ' (không đổi được)'),
            h('input', { name: 'ma', maxlength: 3, readonly: !moi, placeholder: 'T01' }))),
        h('div', { class: 'hai' },
          h('label', {}, 'Tên pháp (4 chữ) ', h('em', {}, '*'), h('input', { name: 'ten', maxlength: 60, placeholder: 'Ví dụ: Thả lỏng vai gáy' })),
          h('label', {}, 'Một dòng phụ đề', h('input', { name: 'phu_de', maxlength: 200, placeholder: 'Một câu nói pháp này giúp gì' }))),
        h('div', { class: 'ba' },
          h('label', {}, 'Thời lượng (phút) ', h('em', {}, '*'), h('input', { name: 'thoi_luong', type: 'number', min: 0, max: 600 })),
          h('label', {}, 'Mức độ', h('select', { name: 'muc_do' }, h('option', { value: '' }, '—'), K.muc_do.map(x => h('option', {}, x)))),
          h('label', {}, 'Nơi làm, dụng cụ', h('input', { name: 'noi_lam', maxlength: 200, placeholder: 'Ngồi ghế, không cần dụng cụ' }))),
        h('label', {}, 'Từ khóa người hay gõ', h('small', {}, ' (cách nhau bằng dấu phẩy; giúp ô tìm kiếm)'), h('input', { name: 'tu_khoa', maxlength: 600, placeholder: 'mỏi cổ, cứng gáy, ngồi máy tính lâu' })),
        h('p', { class: 'qt__nhan-o' }, 'Lối chăm sóc phù hợp'),
        h('div', { class: 'chips' }, K.loi.map(([k, t]) => h('label', { class: 'chip' }, h('input', { type: 'checkbox', name: 'loi', value: k }), h('span', {}, t)))),
        h('p', { class: 'qt__nhan-o' }, 'Nhóm bổ trợ (có thể để trống)'),
        h('div', { class: 'chips' }, K.nhom.map(([k, t]) => h('label', { class: 'chip' }, h('input', { type: 'checkbox', name: 'nhom_bo_tro', value: k }), h('span', {}, t))))),
      h('fieldset', {}, h('legend', {}, 'Nội dung trang pháp (viết như đang nói với một người học, xưng "tôi"; cách một dòng trống để sang đoạn, dòng bắt đầu bằng "- " thành gạch đầu dòng)'),
        O_DAI.map(vung),
        h('p', { class: 'qt__nhan-o' }, '7. Hướng dẫn từng bước ', h('em', {}, '*'), h('small', {}, ' (kèm thiết lập ghi nhận lượt: bước bắt buộc và thời gian tối thiểu)')),
        oBuoc,
        h('button', { type: 'button', class: 'nut vien', onclick: () => themBuoc({}) }, '+ Thêm bước'),
        h('p', { class: 'qt__meta' }, 'Để trống thời gian tối thiểu thì web tính mặc định theo mẫu: mọi bước bắt buộc, tối thiểu bằng một nửa thời lượng pháp.'),
        O_SAU.map(vung)),
      h('fieldset', {}, h('legend', {}, 'Ghi chú nội bộ (không hiện trên web)'), h('textarea', { name: 'ghi_chu', rows: 2 })),
      h('div', { class: 'nhom-nut' }, nutLuu(p, khoa), h('button', { class: 'nut vien', type: 'button', onclick: veDS }, '← Danh sách')),
      tb,
      !moi && p.phien_ban && p.phien_ban.length ? h('details', { class: 'qt__pb' }, h('summary', {}, `Lịch sử lưu (${p.phien_ban.length} lần gần nhất)`),
        h('ul', {}, p.phien_ban.map(v => h('li', {}, `${ngayGio(v.luc)} · ${tenTk(v.tk)} · ${TT[v.trang_thai]}`)))) : '');

    function themBuoc(b) {
      const li = h('li', {},
        h('textarea', { 'data-b': 'noi_dung', rows: 2, placeholder: 'Mô tả bước này' }),
        h('div', { class: 'qt__buoc-so' },
          h('label', {}, 'Thời gian gợi ý (giây)', h('input', { 'data-b': 'giay', type: 'number', min: 0, max: 7200 })),
          h('label', { class: 'chip' }, h('input', { 'data-b': 'bat_buoc', type: 'checkbox', checked: b.bat_buoc !== false }), h('span', {}, 'Bắt buộc')),
          h('label', {}, 'Tối thiểu (giây)', h('input', { 'data-b': 'toi_thieu_giay', type: 'number', min: 0, max: 7200 })),
          h('button', { type: 'button', title: 'Lên', onclick: () => li.previousElementSibling && oBuoc.insertBefore(li, li.previousElementSibling) }, '↑'),
          h('button', { type: 'button', title: 'Bỏ bước', onclick: () => li.remove() }, 'Bỏ')));
      li.querySelector('[data-b=noi_dung]').value = b.noi_dung || '';
      li.querySelector('[data-b=giay]').value = b.giay || '';
      li.querySelector('[data-b=toi_thieu_giay]').value = b.toi_thieu_giay || '';
      oBuoc.append(li);
    }

    // Điền dữ liệu cũ
    const e = f.elements;
    if (p) {
      for (const k of ['nhom', 'ma', 'ten', 'phu_de', 'thoi_luong', 'muc_do', 'noi_lam', 'tu_khoa', 'ghi_chu', ...O_DAI.map(x => x[0]), ...O_SAU.map(x => x[0])]) if (e[k]) e[k].value = p[k] || '';
      f.querySelectorAll('[name=loi]').forEach(c => { c.checked = p.loi.includes(c.value); });
      f.querySelectorAll('[name=nhom_bo_tro]').forEach(c => { c.checked = p.nhom_bo_tro.includes(c.value); });
      p.buoc.forEach(themBuoc);
    } else {
      [1, 2, 3].forEach(() => themBuoc({}));
      e.nhom.addEventListener('change', () => {
        if (!e.nhom.value) return;
        goi('ma-ke?nhom=' + e.nhom.value).then(d => { e.ma.value = d.ma; }).catch(() => {});
      });
    }
    if (khoa) f.querySelectorAll('input,select,textarea').forEach(x => { x.disabled = true; });

    function duLieu(trang_thai) {
      const d = { trang_thai, nhom: e.nhom.value, ma: e.ma.value.trim().toUpperCase() };
      for (const k of ['ten', 'phu_de', 'thoi_luong', 'muc_do', 'noi_lam', 'tu_khoa', 'ghi_chu', ...O_DAI.map(x => x[0]), ...O_SAU.map(x => x[0])]) d[k] = e[k].value;
      d.loi = [...f.querySelectorAll('[name=loi]:checked')].map(c => c.value);
      d.nhom_bo_tro = [...f.querySelectorAll('[name=nhom_bo_tro]:checked')].map(c => c.value);
      d.buoc = [...oBuoc.children].map(li => ({
        noi_dung: li.querySelector('[data-b=noi_dung]').value, giay: li.querySelector('[data-b=giay]').value,
        bat_buoc: li.querySelector('[data-b=bat_buoc]').checked, toi_thieu_giay: li.querySelector('[data-b=toi_thieu_giay]').value }));
      return d;
    }
    f.addEventListener('click', ev => {
      const b = ev.target.closest('[data-luu]');
      if (!b) return;
      const tt = b.dataset.luu;
      if (tt === 'da_dang' && !confirm('Đăng pháp này lên web? Mọi người sẽ đọc được ngay.')) return;
      if (tt === 'luu_tru' && !confirm('Chuyển pháp này vào Lưu trữ? Pháp sẽ không còn hiện trên web (dữ liệu vẫn giữ).')) return;
      if (moi && !e.nhom.value) { tb.textContent = 'Xin chọn nhóm chủ quản.'; return; }
      tb.textContent = 'Đang lưu…';
      goi(moi ? 'phap' : 'phap/' + p.ma, { method: moi ? 'POST' : 'PUT', json: duLieu(tt) })
        .then(d => { tb.textContent = `Đã lưu (${TT[d.trang_thai]}).`; moSua(d.ma); })
        .catch(err => { tb.textContent = err.message; });
    });
    o.replaceChildren(f);
  }

  // Nút lưu theo quyền và trạng thái hiện tại
  function nutLuu(p, khoa) {
    if (khoa) return '';
    const tt = p ? p.trang_thai : 'nhap';
    const n = (k, chu, lop = 'nut') => h('button', { type: 'button', class: lop, 'data-luu': k }, chu);
    if (!K.la_thay) return [n(tt === 'cho_duyet' ? 'cho_duyet' : 'nhap', 'Lưu', 'nut vien'), tt === 'cho_duyet' ? n('nhap', 'Rút về nháp', 'nut vien') : n('cho_duyet', 'Gửi Thầy duyệt')];
    if (tt === 'da_dang') return [n('da_dang', 'Lưu thay đổi (vẫn đăng)'), n('nhap', 'Gỡ khỏi web, về nháp', 'nut vien'), n('luu_tru', 'Lưu trữ', 'nut vien qt__xoa')];
    if (tt === 'luu_tru') return [n('nhap', 'Lấy lại làm bản nháp', 'nut vien')];
    return [n(tt, 'Lưu', 'nut vien'), n('da_dang', 'Đăng lên web'), p ? n('luu_tru', 'Lưu trữ', 'nut vien qt__xoa') : ''];
  }
})();
