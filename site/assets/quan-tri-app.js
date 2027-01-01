// Quản trị · thẻ App (01/01/2027): người đăng ký app Sức khỏe tự thân, câu hỏi gửi Thầy Nhơn, tự đánh giá của người đã đồng ý chia sẻ. Chỉ tài khoản Admin.
// Máy chủ: qtApp trong worker/app-tu-than.js. Đăng nhập dùng chung (quan-tri.js, window.QT).
(function () {
  const o = document.querySelector('[data-app-qt]');
  if (!o || !window.QT) return;
  const h = window.QT.h, API = '/api/thuc-hanh/qt/app';
  const TANG = { 'Hỏa': 'Tâm (tim mạch, giấc ngủ)', 'Mộc': 'Can (gan mật, gân cơ, mắt)', 'Thổ': 'Tỳ (dạ dày, đường ruột)', 'Kim': 'Phế (phổi, mũi họng, da)', 'Thủy': 'Thận (tiết niệu, lưng gối)' };
  const DG = { day: ['Sáng dậy', { khoe: 'khỏe', vua: 'vừa', met: 'mệt' }], ngu: ['ngủ', { ngon: 'ngon', vua: 'tạm', kho: 'khó' }], nguoi: ['cuối ngày', { khoe: 'khỏe', vua: 'vừa', met: 'mệt' }], long: ['trong lòng', { an: 'an', vua: 'vừa', lo: 'lo, buồn' }] };
  const CHO = { dau: 'đầu', mat: 'mắt', mui: 'mũi, họng', vaigay: 'cổ, vai, gáy', lung: 'lưng', goi: 'gối, khớp', te: 'tê tay chân', bung: 'bụng', nguc: 'tức ngực, khó thở', khac: 'chỗ khác' };
  const ngay = s => (s || '').slice(0, 10).split('-').reverse().join('/'), luc = t => new Date(t).toLocaleDateString('vi-VN');
  let loc = 'hoi', tim = '', ds = [];

  const goi = (duong, than) => fetch(API + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async r => { const d = await r.json().catch(() => ({})); if (r.status === 401) window.QT.hien('dn'); if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.'); return d; });
  const moi = () => ds.reduce((n, x) => n + x.hoi.filter(q => !q.xong).length, 0);
  const dem = () => { const b = document.querySelector('[data-qt-tab="app"]'); if (b) b.textContent = moi() ? `App (${moi()} câu hỏi)` : 'App'; };

  function the(x) {
    const so = h('p', {}, `Sinh ${ngay(x.sinh) || 'chưa ghi'} · `, h('a', { href: 'tel:' + x.sdt }, x.sdt), ' · ', h('a', { href: 'https://zalo.me/' + x.sdt, target: '_blank', rel: 'noopener' }, 'Nhắn Zalo'));
    const gm = (x.gm || []).slice().reverse();
    const ct = x.dh ? h('details', {}, h('summary', {}, `Bản đồ sức khỏe và tự đánh giá (có tập ${x.tap} ngày trong 30 ngày)`),
      gm.length ? gm.slice(0, 6).map(g => h('p', {}, h('b', {}, `${luc(g.t)}, ${g.l === 'dy' ? 'Đông y' : 'thần số học'}: `), g.v.length ? g.v.map(k => TANG[k] + (g.d ? `, ${g.d[k]}/8` : '')).join('; ') : 'năm tạng khá đều', g.kham ? h('strong', {}, '. Có đánh dấu dấu hiệu cần đi khám') : '')) : h('p', { class: 'mo' }, 'Chưa giải mã.'),
      (x.ngay || []).length ? h('ul', {}, x.ngay.slice().reverse().map(n => h('li', {}, h('b', {}, ngay(n.k).slice(0, 5) + ': '),
        [...Object.keys(DG).filter(q => n[q]).map(q => `${DG[q][0]} ${DG[q][1][n[q]] || ''}`), ...(n.cho.filter(c => c !== 'khong').length ? ['chưa ổn: ' + n.cho.filter(c => c !== 'khong').map(c => CHO[c] || c).join('; ')] : [])].join(' · '), n.ghi ? h('p', {}, `“${n.ghi}”`) : ''))) : h('p', { class: 'mo' }, 'Chưa có ngày nào tự đánh giá.')) : '';
    return h('li', { class: 'qt-dl__don' + (x.hoi.some(q => !q.xong) ? ' qt-dl__don--moi' : '') },
      h('p', { class: 'qt-dl__ten' }, h('b', {}, x.ten || '(chưa ghi tên)')), so,
      h('p', {}, [x.diaChi, x.tinh].filter(Boolean).join(', ') || 'Chưa ghi địa chỉ'),
      h('p', { class: 'qt__meta' }, `Đăng ký ${luc(x.luc)}${x.lh ? ' · muốn được báo khi có buổi chia sẻ' : ''}${x.dh ? ' · đang chia sẻ để được tư vấn' : ''}`),
      x.hoi.map(q => h('div', { class: q.xong ? 'qt__an' : '' }, h('p', {}, h('b', {}, `Hỏi ngày ${luc(q.created_at)}${q.chu_de ? `, về ${q.chu_de.toLowerCase()}` : ''}: `), q.noi_dung),
        h('div', { class: 'qt__nut' }, h('button', { class: 'nut vien', type: 'button', onclick: () => goi('/hoi-xong', { id: q.id, xong: !q.xong }).then(tai).catch(e => alert(e.message)) }, q.xong ? 'Mở lại' : 'Đã trả lời')))), ct);
  }
  function csv(xs) {
    const c = v => { const s = String(v ?? '').replace(/"/g, '""'); return `"${/^[=+\-@]/.test(s) ? "'" + s : s}"`; };
    const t = '\ufeff' + [['Họ tên', 'Số điện thoại', 'Địa chỉ', 'Tỉnh thành', 'Ngày sinh', 'Ngày đăng ký', 'Muốn được báo'], ...xs.map(x => [x.ten, x.sdt, x.diaChi, x.tinh, ngay(x.sinh), luc(x.luc), x.lh ? 'Có' : ''])].map(r => r.map(c).join(',')).join('\r\n');
    const a = h('a', { href: URL.createObjectURL(new Blob([t], { type: 'text/csv' })), download: 'nguoi-dung-app.csv' }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  const KHO = { hoi: ['Câu hỏi chờ trả lời', x => x.hoi.some(q => !q.xong)], dh: ['Đang chia sẻ', x => x.dh], lh: ['Muốn được báo', x => x.lh], tat: ['Tất cả', () => true] };
  const danh = h('div', {});
  function veDS() {
    const bo = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase(), t = bo(tim), xs = ds.filter(KHO[loc][1]).filter(x => !t || bo([x.ten, x.sdt, x.diaChi, x.tinh].join(' ')).includes(t));
    danh.replaceChildren(xs.length ? h('ul', { class: 'qt-dl' }, xs.map(the)) : h('p', { class: 'mo' }, loc === 'hoi' ? 'Không có câu hỏi nào đang chờ.' : 'Chưa có ai ở mục này.'), loc !== 'hoi' && xs.length ? h('button', { class: 'nut vien', type: 'button', onclick: () => csv(xs) }, `Tải danh sách (${xs.length} người)`) : '');
  }
  function ve() {
    dem();
    o.replaceChildren(h('p', {}, h('b', {}, `${ds.length} người đã đăng ký app.`), ' Thầy thấy thông tin đăng ký của mọi người. Kết quả giải mã và tự đánh giá chỉ hiện khi người ấy bấm chia sẻ.'),
      h('div', { class: 'qt__nut qt-dl__loc' }, Object.entries(KHO).map(([k, [t, f]]) => h('button', { type: 'button', class: loc === k ? 'nut' : 'nut vien', 'aria-pressed': String(loc === k), onclick: () => { loc = k; ve(); } }, `${t} (${ds.filter(f).length})`))),
      h('div', { class: 'qt-dl__sua' }, h('input', { type: 'search', value: tim, placeholder: 'Tìm tên, số điện thoại, địa chỉ', 'aria-label': 'Tìm người', oninput: e => { tim = e.target.value; veDS(); } })), danh);
    veDS();
  }
  const tai = () => goi('').then(d => { ds = d.ds; ve(); }).catch(e => o.replaceChildren(h('p', { class: 'mo' }, e.message)));
  document.addEventListener('qt:app', () => { tai(); });
  document.addEventListener('qt:app-dem', () => goi('').then(d => { ds = d.ds; dem(); if (loc === 'hoi' && !moi()) loc = 'tat'; }).catch(() => {}));
})();
