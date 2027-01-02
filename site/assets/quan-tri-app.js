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
  // Vai trò (02/01/2027): máy chủ giữ quyền ở worker/chuyen-sau.js
  const VAI = { 'cong-dong': 'Thành viên cộng đồng', ytl: 'Huấn luyện viên Yoga trị liệu', tn: 'Kỹ thuật viên chăm sóc sức khỏe tự nhiên', yhct: 'Kỹ thuật viên chăm sóc sức khỏe theo y học cổ truyền', gv: 'Giảng viên (xem mọi nhóm)' };
  const TT = { cho: 'chờ duyệt', duyet: 'đã duyệt', 'tu-choi': 'chưa duyệt', ngung: 'đã thu quyền' };
  const cho = x => x.vai.filter(v => v.tt === 'cho');
  let loc = 'hoi', tim = '', ds = [];

  const goi = (duong, than) => fetch(API + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async r => { const d = await r.json().catch(() => ({})); if (r.status === 401) window.QT.hien('dn'); if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.'); return d; });
  const moi = () => ds.reduce((n, x) => n + x.hoi.filter(q => !q.xong).length, 0), soCho = () => ds.reduce((n, x) => n + cho(x).length, 0);
  const dem = () => { const b = document.querySelector('[data-qt-tab="app"]'); const t = [soCho() && `${soCho()} chờ duyệt`, moi() && `${moi()} câu hỏi`].filter(Boolean); if (b) b.textContent = t.length ? `App (${t.join(', ')})` : 'App'; };
  const dat = (x, vai, tt) => goi('/vai-tro', { uid: x.uid, vai, tt }).then(tai).catch(e => alert(e.message));
  const nutV = (t, f, chinh) => h('button', { class: chinh ? 'nut' : 'nut vien', type: 'button', onclick: f }, t);

  function the(x) {
    const so = h('p', {}, `Sinh ${ngay(x.sinh) || 'chưa ghi'} · `, h('a', { href: 'tel:' + x.sdt }, x.sdt), ' · ', h('a', { href: 'https://zalo.me/' + x.sdt, target: '_blank', rel: 'noopener' }, 'Nhắn Zalo'));
    const gm = (x.gm || []).slice().reverse();
    const ct = x.dh ? h('details', {}, h('summary', {}, `Bản đồ sức khỏe và tự đánh giá (có tập ${x.tap} ngày trong 30 ngày)`),
      gm.length ? gm.slice(0, 6).map(g => h('p', {}, h('b', {}, `${luc(g.t)}, ${g.l === 'dy' ? 'Đông y' : 'thần số học'}: `), g.v.length ? g.v.map(k => TANG[k] + (g.d ? `, ${g.d[k]}/8` : '')).join('; ') : 'năm tạng khá đều', g.kham ? h('strong', {}, '. Có đánh dấu dấu hiệu cần đi khám') : '')) : h('p', { class: 'mo' }, 'Chưa giải mã.'),
      (x.ngay || []).length ? h('ul', {}, x.ngay.slice().reverse().map(n => h('li', {}, h('b', {}, ngay(n.k).slice(0, 5) + ': '),
        [...Object.keys(DG).filter(q => n[q]).map(q => `${DG[q][0]} ${DG[q][1][n[q]] || ''}`), ...(n.cho.filter(c => c !== 'khong').length ? ['chưa ổn: ' + n.cho.filter(c => c !== 'khong').map(c => CHO[c] || c).join('; ')] : [])].join(' · '), n.ghi ? h('p', {}, `“${n.ghi}”`) : ''))) : h('p', { class: 'mo' }, 'Chưa có ngày nào tự đánh giá.')) : '';
    const vt = h('div', {}, cho(x).map(v => h('div', {}, h('p', {}, h('b', {}, 'Xin vai trò: '), VAI[v.v], v.hoc ? `. Đã học: ${v.hoc}` : ''), h('div', { class: 'qt__nut' }, nutV('Duyệt', () => dat(x, v.v, 'duyet'), 1), nutV('Chưa duyệt', () => dat(x, v.v, 'tu-choi'))))),
      h('details', {}, h('summary', {}, 'Vai trò: ' + (x.vai.filter(v => v.tt === 'duyet' && v.v !== 'cong-dong').map(v => VAI[v.v]).join(', ') || VAI['cong-dong'])),
        Object.keys(VAI).filter(k => k !== 'cong-dong').map(k => { const v = x.vai.find(z => z.v === k), co = v && v.tt === 'duyet'; return h('div', { class: 'qt__nut' }, nutV(co ? `Thu quyền ${VAI[k]}` : `Cấp quyền ${VAI[k]}`, () => { if (!co || confirm(`Thu quyền ${VAI[k]} của ${x.ten}? Người này sẽ không mở được tài liệu nữa.`)) dat(x, k, co ? 'ngung' : 'duyet'); }), v && !co ? h('span', { class: 'mo' }, TT[v.tt]) : ''); })));
    return h('li', { class: 'qt-dl__don' + (cho(x).length || x.hoi.some(q => !q.xong) ? ' qt-dl__don--moi' : '') },
      h('p', { class: 'qt-dl__ten' }, h('b', {}, x.ten || '(chưa ghi tên)')), so,
      h('p', {}, [x.diaChi, x.tinh].filter(Boolean).join(', ') || 'Chưa ghi địa chỉ'),
      h('p', { class: 'qt__meta' }, `Đăng ký ${luc(x.luc)}${x.lh ? ' · muốn được báo khi có buổi chia sẻ' : ''}${x.dh ? ' · đang chia sẻ để được tư vấn' : ''}`), vt,
      x.hoi.map(q => h('div', { class: q.xong ? 'qt__an' : '' }, h('p', {}, h('b', {}, `Hỏi ngày ${luc(q.created_at)}${q.chu_de ? `, về ${q.chu_de.toLowerCase()}` : ''}: `), q.noi_dung),
        h('div', { class: 'qt__nut' }, h('button', { class: 'nut vien', type: 'button', onclick: () => goi('/hoi-xong', { id: q.id, xong: !q.xong }).then(tai).catch(e => alert(e.message)) }, q.xong ? 'Mở lại' : 'Đã trả lời')))), ct);
  }
  function csv(xs) {
    const c = v => { const s = String(v ?? '').replace(/"/g, '""'); return `"${/^[=+\-@]/.test(s) ? "'" + s : s}"`; };
    const t = '\ufeff' + [['Họ tên', 'Số điện thoại', 'Địa chỉ', 'Tỉnh thành', 'Ngày sinh', 'Ngày đăng ký', 'Vai trò', 'Muốn được báo'], ...xs.map(x => [x.ten, x.sdt, x.diaChi, x.tinh, ngay(x.sinh), luc(x.luc), x.vai.map(v => `${VAI[v.v]} (${TT[v.tt]})`).join('; '), x.lh ? 'Có' : ''])].map(r => r.map(c).join(',')).join('\r\n');
    const a = h('a', { href: URL.createObjectURL(new Blob([t], { type: 'text/csv' })), download: 'nguoi-dung-app.csv' }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  /* ---- Soạn tài liệu chuyên sâu. Bài nằm trong kho dữ liệu của web, không nằm trong mã nguồn ---- */
  const NHOM = { chung: 'Nền chung (mọi vai trò chuyên môn)', ytl: VAI.ytl, tn: VAI.tn, yhct: VAI.yhct };
  const MAU = { bai: '# Ý chính\nViết đoạn ngắn, mỗi đoạn một ý.\n\n# Các bước\n- Bước thứ nhất\n- Bước thứ hai\n\n! Lời dặn an toàn: đau thì dừng.\n\nhttps://nguyenquynhon.com/thuc-hanh/an-toan/', tn: 'Người tập thấy đau nhói khi xoay cổ, bạn làm gì?\n- Bảo tập tiếp cho quen\n* Dừng lại, hỏi thêm và khuyên đi khám\n- Tăng số lần\n> Đau nhói là dấu hiệu cần dừng.\n\nTrước buổi đầu, điều nào cần hỏi?\n* Bệnh đang điều trị và thuốc đang dùng\n- Số bạn bè trên Facebook' };
  let tl = null, sua = null;
  const taiTL = () => goi('/tai-lieu').then(d => { tl = d; ve(); }).catch(e => alert(e.message));
  function soan() {
    if (!tl) { taiTL(); return h('p', { class: 'mo' }, 'Đang tải…'); }
    const b = sua || { nhom: 'ytl', phan: 0, loai: 'bai', ten: '', noi_dung: '', thu_tu: 0, mo: 0 };
    const chon = (ten, ds, v, f) => { const s = h('select', { name: ten, onchange: f || (() => {}) }, ds.map(([k, t]) => h('option', { value: k }, t))); s.value = String(v); return s; };
    const phan = n => tl.khung[n].map((t, i) => [i, `${i + 1}. ${t}`]), sP = chon('phan', phan(b.nhom), b.phan), sN = chon('nhom', Object.entries(NHOM), b.nhom, () => sP.replaceChildren(...phan(sN.value).map(([k, t]) => h('option', { value: k }, t)))), sL = chon('loai', [['bai', 'Bài học'], ['tn', 'Trắc nghiệm']], b.loai, () => cach());
    const ten = h('input', { name: 'ten', maxlength: '120' }), tt = h('input', { name: 'thu_tu', type: 'number', min: '0', max: '999' }), nd = h('textarea', { name: 'noi_dung', rows: '14' }), mo = h('input', { name: 'mo', type: 'checkbox' }), loi = h('p', { role: 'alert' }), dan = h('p', { class: 'mo' });
    ten.value = b.ten; tt.value = b.thu_tu; nd.value = b.noi_dung; mo.checked = !!b.mo;
    const cach = () => { dan.textContent = sL.value === 'tn' ? 'Cách viết: dòng đầu là câu hỏi; đáp án bắt đầu bằng dấu -, đáp án đúng bằng dấu *; lời giải thích bằng dấu >. Cách một dòng trống là sang câu mới.' : 'Cách viết: dòng bắt đầu bằng # là tiêu đề, dấu - là gạch đầu dòng, dấu ! là lời dặn an toàn. Dán đường dẫn video hoặc tài liệu vào một dòng riêng.'; }; cach();
    const o = (t, x) => h('label', { class: 'qt-dl__o' }, t, x);
    const luu = () => goi('/tai-lieu', { id: b.id, nhom: sN.value, phan: +sP.value, loai: sL.value, ten: ten.value, noi_dung: nd.value, thu_tu: +tt.value, mo: mo.checked }).then(() => { sua = { nhom: sN.value, phan: +sP.value, loai: sL.value, ten: '', noi_dung: '', thu_tu: +tt.value + 1, mo: 0 }; taiTL(); }).catch(e => { loi.textContent = e.message; });
    return h('div', { class: 'qt-hoc' }, h('p', { class: 'mo' }, 'Bài đã mở chỉ hiện với người được duyệt đúng nhóm. Bài chưa mở chỉ giảng viên thấy.'),
      h('div', { class: 'qt-hoc__o' }, h('h3', {}, b.id ? 'Sửa bài' : 'Thêm bài'), o('Nhóm', sN), o('Phần', sP), o('Loại', sL), o('Tên bài', ten), o('Thứ tự trong phần', tt), dan, o('Nội dung', nd), h('label', { class: 'qt-hoc__mo' }, mo, ' Mở cho học viên xem ngay'), loi,
        h('div', { class: 'qt__nut' }, nutV(b.id ? 'Lưu bài đã sửa' : 'Lưu bài', luu, 1), nutV('Chèn mẫu', () => { if (!nd.value.trim() || confirm('Thay nội dung đang viết bằng bài mẫu?')) nd.value = MAU[sL.value]; }), b.id ? nutV('Thôi sửa', () => { sua = null; ve(); }) : '')),
      Object.entries(NHOM).map(([n, t]) => { const bs = tl.ds.filter(x => x.nhom === n); return h('details', { open: bs.length ? '' : null }, h('summary', {}, `${t} (${bs.length} bài)`), h('ol', {}, tl.khung[n].map((p, i) => h('li', {}, h('b', {}, p), h('ul', {}, bs.filter(x => x.phan === i).map(x => h('li', {}, `${x.ten} · ${x.loai === 'tn' ? 'trắc nghiệm' : 'bài học'} · ${x.mo ? 'đang mở' : 'chưa mở'} `,
        h('span', { class: 'qt__nut' }, nutV('Sửa', () => { sua = x; ve(); o0.scrollIntoView(); }), nutV('Xóa', () => { if (confirm(`Xóa hẳn bài "${x.ten}"? Không lấy lại được.`)) goi('/tai-lieu-xoa', { id: x.id }).then(() => { if (sua && sua.id === x.id) sua = null; taiTL(); }).catch(e => alert(e.message)); }))))))))); }));
  }
  const o0 = o;
  const KHO = { cho: ['Chờ duyệt vai trò', x => cho(x).length], hoi: ['Câu hỏi chờ trả lời', x => x.hoi.some(q => !q.xong)], dh: ['Đang chia sẻ', x => x.dh], lh: ['Muốn được báo', x => x.lh], tat: ['Tất cả', () => true] };
  const danh = h('div', {});
  function veDS() {
    const bo = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase(), t = bo(tim), xs = ds.filter(KHO[loc][1]).filter(x => !t || bo([x.ten, x.sdt, x.diaChi, x.tinh].join(' ')).includes(t));
    danh.replaceChildren(xs.length ? h('ul', { class: 'qt-dl' }, xs.map(the)) : h('p', { class: 'mo' }, loc === 'hoi' ? 'Không có câu hỏi nào đang chờ.' : loc === 'cho' ? 'Không có ai đang chờ duyệt.' : 'Chưa có ai ở mục này.'), loc !== 'hoi' && xs.length ? h('button', { class: 'nut vien', type: 'button', onclick: () => csv(xs) }, `Tải danh sách (${xs.length} người)`) : '');
  }
  function ve() {
    dem();
    o.replaceChildren(h('p', {}, h('b', {}, `${ds.length} người đã đăng ký app.`), ' Thầy thấy thông tin đăng ký của mọi người. Kết quả giải mã và tự đánh giá chỉ hiện khi người ấy bấm chia sẻ.'),
      h('div', { class: 'qt__nut qt-dl__loc' }, Object.entries(KHO).map(([k, [t, f]]) => h('button', { type: 'button', class: loc === k ? 'nut' : 'nut vien', 'aria-pressed': String(loc === k), onclick: () => { loc = k; ve(); } }, `${t} (${ds.filter(f).length})`)), h('button', { type: 'button', class: loc === 'tl' ? 'nut' : 'nut vien', 'aria-pressed': String(loc === 'tl'), onclick: () => { loc = 'tl'; ve(); } }, 'Tài liệu chuyên sâu')),
      loc === 'tl' ? soan() : h('div', { class: 'qt-dl__sua' }, h('input', { type: 'search', value: tim, placeholder: 'Tìm tên, số điện thoại, địa chỉ', 'aria-label': 'Tìm người', oninput: e => { tim = e.target.value; veDS(); } })), loc === 'tl' ? '' : danh);
    if (loc !== 'tl') veDS();
  }
  let dau = 1;
  const tai = () => goi('').then(d => { ds = d.ds; if (dau) { dau = 0; loc = soCho() ? 'cho' : moi() ? 'hoi' : 'tat'; } ve(); }).catch(e => o.replaceChildren(h('p', { class: 'mo' }, e.message)));
  document.addEventListener('qt:app', () => { tai(); });
  document.addEventListener('qt:app-dem', () => goi('').then(d => { ds = d.ds; dem(); }).catch(() => {}));
})();
