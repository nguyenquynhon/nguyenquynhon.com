// Quản trị · thẻ App (01/01/2027): người đăng ký app Đồng hành sức khỏe, câu hỏi gửi Thầy Nhơn, tự đánh giá của người đã đồng ý chia sẻ. Chỉ tài khoản Admin.
// Máy chủ: qtApp trong worker/app-tu-than.js. Đăng nhập dùng chung (quan-tri.js, window.QT).
(function () {
  const o = document.querySelector('[data-app-qt]');
  if (!o || !window.QT) return;
  const h = window.QT.h, API = '/api/thuc-hanh/qt/app';
  const TANG = { 'Hỏa': 'Tâm (tim mạch, giấc ngủ)', 'Mộc': 'Can (gan mật, gân cơ, mắt)', 'Thổ': 'Tỳ (dạ dày, đường ruột)', 'Kim': 'Phế (phổi, mũi họng, da)', 'Thủy': 'Thận (tiết niệu, lưng gối)' };
  const DG = { day: ['Sáng dậy', { khoe: 'khỏe', vua: 'vừa', met: 'mệt' }], ngu: ['ngủ', { ngon: 'ngon', vua: 'tạm', kho: 'khó' }], nguoi: ['cuối ngày', { khoe: 'khỏe', vua: 'vừa', met: 'mệt' }], long: ['trong lòng', { an: 'an', vua: 'vừa', ban: 'bận tâm', lo: 'lo, buồn' }] };
  const CHO = { dau: 'đầu', mat: 'mắt', mui: 'mũi, họng', vaigay: 'cổ, vai, gáy', lung: 'lưng', goi: 'gối, khớp', te: 'tê tay chân', bung: 'bụng', nguc: 'tức ngực, khó thở', khac: 'chỗ khác' };
  const ngay = s => (s || '').slice(0, 10).split('-').reverse().join('/'), luc = t => new Date(t).toLocaleDateString('vi-VN');
  // Vai trò (02/01/2027): máy chủ giữ quyền ở worker/chuyen-sau.js
  let khoaThe = [];  // khóa học in trên thẻ, lấy từ mục Thẻ
  const MAU_NHOM = { ytl: 'YOGA', yhct: 'YHCT', tn: 'YHCT' };
  let nhom = [];  // nhóm học, lấy từ máy chủ
  const tenVai = k => k === 'cong-dong' ? 'Thành viên cộng đồng' : k === 'gv' ? 'Giảng viên (xem mọi nhóm)' : (nhom.find(n => n.ma === k) || { ten: 'Nhóm đã xóa' }).ten;
  const TT = { cho: 'chờ duyệt', duyet: 'đã duyệt', 'tu-choi': 'chưa duyệt', ngung: 'đã thu quyền' };
  const cho = x => x.vai.filter(v => v.tt === 'cho');
  let loc = 'hoi', tim = '', ds = [];

  const goi = (duong, than) => fetch(API + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async r => { const d = await r.json().catch(() => ({})); if (r.status === 401) window.QT.hien('dn'); if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.'); return d; });
  const moi = () => ds.reduce((n, x) => n + x.hoi.filter(q => !q.xong).length, 0), soCho = () => ds.reduce((n, x) => n + cho(x).length, 0);
  const dem = () => { const b = document.querySelector('[data-qt-tab="app"]'); const t = [soCho() && `${soCho()} chờ duyệt`, moi() && `${moi()} câu hỏi`].filter(Boolean); if (b) b.textContent = t.length ? `App (${t.join(', ')})` : 'App'; };
  const ngayVN = t => new Date(t).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' }), coQ = v => v.tt === 'duyet' && v.v !== 'cong-dong', hetQ = v => coQ(v) && v.han && v.han < Date.now(), sapQ = v => coQ(v) && v.han && v.han - Date.now() < 30 * 864e5;
  const han = v => !v.han ? 'xem mãi mãi' : hetQ(v) ? `đã hết hạn ${ngayVN(v.han)}` : `xem đến ${ngayVN(v.han)}`;
  // Ô chọn thời hạn + ghi chú khóa, gói. Gia hạn thì tính nối tiếp từ ngày đang còn.
  function oCap(x, nut, vai, cu) {
    const moc = Math.max(Date.now(), (cu && cu.han) || 0), d = h('input', { type: 'date', 'aria-label': 'Xem đến hết ngày', hidden: '' }), g = h('input', { maxlength: '160', placeholder: 'Khóa hoặc gói, ví dụ: Gói đồng hành 1 năm', 'aria-label': 'Khóa hoặc gói' });
    const s = h('select', { 'aria-label': 'Thời hạn xem', onchange: () => { d.hidden = !s.value || s.value === 'mai'; if (+s.value) { const z = new Date(moc + 7 * 36e5), n = z.getUTCDate(); z.setUTCMonth(z.getUTCMonth() + +s.value); if (z.getUTCDate() !== n) z.setUTCDate(0); d.value = z.toISOString().slice(0, 10); } } }, [['', 'Chọn thời hạn'], ['3', '3 tháng'], ['6', '6 tháng'], ['12', '1 năm'], ['ngay', 'Tới ngày tự chọn'], ['mai', 'Mãi mãi']].map(([k, t]) => h('option', { value: k }, t)));
    // Khóa in trên thẻ học viên: chỉ hiện khi có từ hai khóa cùng màu để chọn
    const kt = h('select', { 'aria-label': 'Khóa in trên thẻ', hidden: '' }), doiKT = () => { const ds = cu ? [] : khoaThe.filter(k => k.mau === MAU_NHOM[typeof vai === 'string' ? vai : vai.value]); kt.hidden = ds.length < 2; kt.replaceChildren(h('option', { value: '' }, 'Khóa in trên thẻ: khóa gần nhất'), ...ds.map(k => h('option', { value: k.ma }, `Thẻ: ${k.ten}${k.bat_dau ? ', ' + ngay(k.bat_dau) : ''}`))); };
    doiKT(); if (typeof vai !== 'string') vai.addEventListener('change', doiKT);
    return h('div', { class: 'qt-cap' }, typeof vai === 'string' ? '' : vai, s, d, kt, g, nutV(nut, () => { const v = typeof vai === 'string' ? vai : vai.value; if (!v) return alert('Xin chọn nhóm.'); if (!s.value || (s.value !== 'mai' && !d.value)) return alert('Xin chọn thời hạn xem.'); dat(x, v, 'duyet', { han: s.value === 'mai' ? 'mai' : d.value, ghi: g.value, ...(kt.value && { khoa: kt.value }) }); }, 1));
  }
  const dat = (x, vai, tt, them) => goi('/vai-tro', { uid: x.uid, vai, tt, ...them }).then(tai).catch(e => alert(e.message));
  const nutV = (t, f, chinh) => h('button', { class: chinh ? 'nut' : 'nut vien', type: 'button', onclick: f }, t);

  function the(x) {
    const so = h('p', {}, `Sinh ${ngay(x.sinh) || 'chưa ghi'} · `, h('a', { href: 'tel:' + x.sdt }, x.sdt), ' · ', h('a', { href: 'https://zalo.me/' + x.sdt, target: '_blank', rel: 'noopener' }, 'Nhắn Zalo'));
    const gm = (x.gm || []).slice().reverse();
    const ct = x.dh ? h('details', {}, h('summary', {}, `Bản đồ sức khỏe và tự đánh giá (có tập ${x.tap} ngày trong 30 ngày)`),
      gm.length ? gm.slice(0, 6).map(g => h('p', {}, h('b', {}, `${luc(g.t)}, ${g.l === 'dy' ? 'Đông y' : 'thần số học'}: `), g.v.length ? g.v.map(k => TANG[k] + (g.d ? `, ${g.d[k]}/8` : '')).join('; ') : 'năm tạng khá đều', g.kham ? h('strong', {}, '. Có đánh dấu dấu hiệu cần đi khám') : '')) : h('p', { class: 'mo' }, 'Chưa giải mã.'),
      (x.ngay || []).length ? h('ul', {}, x.ngay.slice().reverse().map(n => h('li', {}, h('b', {}, ngay(n.k).slice(0, 5) + ': '),
        [...Object.keys(DG).filter(q => n[q]).map(q => `${DG[q][0]} ${DG[q][1][n[q]] || ''}`), ...(n.cho.filter(c => c !== 'khong').length ? ['chưa ổn: ' + n.cho.filter(c => c !== 'khong').map(c => CHO[c] || c).join('; ')] : [])].join(' · '), n.ghi ? h('p', {}, `“${n.ghi}”`) : ''))) : h('p', { class: 'mo' }, 'Chưa có ngày nào tự đánh giá.')) : '';
    const co = x.vai.filter(coQ), con = [...nhom.filter(n => n.ma !== 'chung').map(n => n.ma), 'gv'].filter(k => !co.some(v => v.v === k) && !cho(x).some(v => v.v === k)), ch = h('select', { 'aria-label': 'Nhóm cấp thêm' }, [h('option', { value: '' }, 'Chọn nhóm'), ...con.map(k => h('option', { value: k }, tenVai(k)))]);
    const ls = x.vai.flatMap(v => (v.cap || []).map(c => ({ ...c, v: v.v }))).sort((a, b) => b.luc - a.luc);
    const vt = h('div', {}, cho(x).map(v => h('div', {}, h('p', {}, h('b', {}, 'Xin vai trò: '), tenVai(v.v), v.hoc ? `. Đã học: ${v.hoc}` : ''), oCap(x, 'Duyệt', v.v), h('div', { class: 'qt__nut' }, nutV('Chưa duyệt', () => dat(x, v.v, 'tu-choi'))))),
      co.filter(sapQ).map(v => h('p', {}, h('b', {}, hetQ(v) ? 'Đã hết hạn: ' : 'Sắp hết hạn: '), `${tenVai(v.v)}, ${han(v)}`)),
      h('details', {}, h('summary', {}, 'Quyền xem: ' + (co.map(v => `${tenVai(v.v)}, ${han(v)}`).join('; ') || 'thành viên cộng đồng')),
        co.map(v => h('div', { class: 'qt-quyen' }, h('p', {}, h('b', {}, tenVai(v.v)), `, ${han(v)}${v.cap && v.cap[0] && v.cap[0].ghi ? '. ' + v.cap[0].ghi : ''}`), oCap(x, 'Gia hạn, đổi thời hạn', v.v, v), h('div', { class: 'qt__nut' }, nutV('Thu quyền', () => { if (confirm(`Thu quyền ${tenVai(v.v)} của ${x.ten}? Người này sẽ không mở được tài liệu nữa.`)) dat(x, v.v, 'ngung'); })))),
        con.length ? h('div', { class: 'qt-quyen' }, h('p', {}, h('b', {}, 'Cấp thêm quyền')), oCap(x, 'Cấp quyền', ch)) : '',
        ls.length ? h('p', { class: 'mo' }, 'Lịch sử cấp: ' + ls.slice(0, 12).map(c => `${ngayVN(c.luc)} ${tenVai(c.v)}, ${c.han ? 'đến ' + ngayVN(c.han) : 'mãi mãi'}${c.ghi ? ` (${c.ghi})` : ''}`).join('; ')) : ''));
    return h('li', { class: 'qt-dl__don' + (cho(x).length || x.hoi.some(q => !q.xong) ? ' qt-dl__don--moi' : '') },
      h('p', { class: 'qt-dl__ten' }, h('b', {}, x.ten || '(chưa ghi tên)')), so,
      h('p', {}, [x.diaChi, x.tinh].filter(Boolean).join(', ') || 'Chưa ghi địa chỉ'),
      h('p', { class: 'qt__meta' }, `Đăng ký ${luc(x.luc)}${x.lh ? ' · muốn được báo khi có buổi chia sẻ' : ''}${x.dh ? ' · đang chia sẻ để được tư vấn' : ''}`), vt,
      x.hoi.map(q => h('div', { class: q.xong ? 'qt__an' : '' }, h('p', {}, h('b', {}, `Hỏi ngày ${luc(q.created_at)}${q.chu_de ? `, về ${q.chu_de.toLowerCase()}` : ''}: `), q.noi_dung),
        h('div', { class: 'qt__nut' }, h('button', { class: 'nut vien', type: 'button', onclick: () => goi('/hoi-xong', { id: q.id, xong: !q.xong }).then(tai).catch(e => alert(e.message)) }, q.xong ? 'Mở lại' : 'Đã trả lời')))), ct);
  }
  function csv(xs) {
    const c = v => { const s = String(v ?? '').replace(/"/g, '""'); return `"${/^[=+\-@]/.test(s) ? "'" + s : s}"`; };
    const t = '\ufeff' + [['Họ tên', 'Số điện thoại', 'Địa chỉ', 'Tỉnh thành', 'Ngày sinh', 'Ngày đăng ký', 'Vai trò', 'Muốn được báo'], ...xs.map(x => [x.ten, x.sdt, x.diaChi, x.tinh, ngay(x.sinh), luc(x.luc), x.vai.map(v => `${tenVai(v.v)} (${TT[v.tt]}${coQ(v) ? ', ' + han(v) : ''})`).join('; '), x.lh ? 'Có' : ''])].map(r => r.map(c).join(',')).join('\r\n');
    const a = h('a', { href: URL.createObjectURL(new Blob([t], { type: 'text/csv' })), download: 'nguoi-dung-app.csv' }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  /* ---- Góp ý và đánh giá app (worker/gop-y.js): quản trị đọc; lời nào người viết đồng ý thì cho hiện trong app được ---- */
  let gy = null;
  const goiGY = than => fetch('/api/thuc-hanh/qt/gop-y', { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined }).then(async r => { const d = await r.json().catch(() => ({})); if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.'); return d; });
  const taiGY = () => goiGY().then(d => { gy = d; ve(); }).catch(e => alert(e.message)), lamGY = t => goiGY(t).then(taiGY).catch(e => alert(e.message));
  function gopY() {
    if (!gy) { taiGY(); return h('p', { class: 'mo' }, 'Đang tải…'); }
    const n = gy.dem.reduce((t, x) => t + x.so, 0); if (!n) return h('p', { class: 'mo' }, 'Chưa có góp ý nào.');
    return h('div', {}, h('p', {}, h('b', {}, `Trung bình ${(gy.dem.reduce((t, x) => t + x.so * x.sao, 0) / n).toFixed(1).replace('.', ',')} trên 5 sao`), `, từ ${n} lượt. `, [5, 4, 3, 2, 1].map(s => `${s} sao: ${(gy.dem.find(x => x.sao === s) || { so: 0 }).so}`).join(' · ')),
      h('ul', { class: 'qt-dl' }, gy.ds.map(x => h('li', { class: 'qt-dl__don' + (x.doc ? '' : ' qt-dl__don--moi') }, h('p', { class: 'qt-dl__ten' }, h('b', {}, '★'.repeat(x.sao) + '☆'.repeat(5 - x.sao)), ` · ${luc(x.luc)}`), x.noi_dung ? h('p', { style: 'white-space:pre-line' }, x.noi_dung) : '', x.cho_hien ? h('p', { class: 'mo' }, x.hien ? 'Đang hiện trong app.' : 'Người viết đồng ý cho hiện trong app. Lời khen hay chê đều nên giữ; lời kể khỏi bệnh hoặc có chuyện riêng thì cân nhắc, đừng cho hiện.') : '', x.ten || x.lien_he ? h('p', { class: 'qt__meta' }, [x.ten, x.lien_he].filter(Boolean).join(' · ')) : '',
        h('div', { class: 'qt__nut' }, nutV(x.doc ? 'Đánh dấu chưa đọc' : 'Đã đọc', () => lamGY({ id: x.id, viec: 'doc', doc: !x.doc })), x.cho_hien && x.noi_dung ? nutV(x.hien ? 'Thôi hiện trong app' : 'Cho hiện trong app', () => lamGY({ id: x.id, viec: 'hien', hien: !x.hien })) : '', nutV('Xóa', () => confirm('Xóa góp ý này? Không lấy lại được.') && lamGY({ id: x.id, viec: 'xoa' })))))));
  }
  /* ---- Soạn tài liệu chuyên sâu. Bài nằm trong kho dữ liệu của web, không nằm trong mã nguồn ---- */
  const MAU = { bai: '# Ý chính\nViết đoạn ngắn, mỗi đoạn một ý.\n\n# Các bước\n- Bước thứ nhất\n- Bước thứ hai\n\n! Lời dặn an toàn: đau thì dừng.\n\nhttps://nguyenquynhon.com/thuc-hanh/an-toan/', tn: 'Người tập thấy đau nhói khi xoay cổ, bạn làm gì?\n- Bảo tập tiếp cho quen\n* Dừng lại, hỏi thêm và khuyên đi khám\n- Tăng số lần\n> Đau nhói là dấu hiệu cần dừng.\n\nTrước buổi đầu, điều nào cần hỏi?\n* Bệnh đang điều trị và thuốc đang dùng\n- Số bạn bè trên Facebook' };
  let tl = null, sua = null;
  const taiTL = () => goi('/tai-lieu').then(d => { tl = d; ve(); }).catch(e => alert(e.message));
  function soan() {
    if (!tl) { taiTL(); return h('p', { class: 'mo' }, 'Đang tải…'); }
    const b = sua || { nhom: 'ytl', phan: 0, loai: 'bai', ten: '', noi_dung: '', thu_tu: 0, mo: 0 };
    const chon = (ten, ds, v, f) => { const s = h('select', { name: ten, onchange: f || (() => {}) }, ds.map(([k, t]) => h('option', { value: k }, t))); s.value = String(v); return s; };
    const phan = n => tl.nhom.find(z => z.ma === n).phan.map((p, i) => [p.i, `${i + 1}. ${p.t}`]), sP = chon('phan', phan(b.nhom), b.phan), sN = chon('nhom', tl.nhom.map(n => [n.ma, n.ten]), b.nhom, () => sP.replaceChildren(...phan(sN.value).map(([k, t]) => h('option', { value: k }, t)))), sL = chon('loai', [['bai', 'Bài học'], ['tn', 'Trắc nghiệm']], b.loai, () => cach());
    const ten = h('input', { name: 'ten', maxlength: '120' }), tt = h('input', { name: 'thu_tu', type: 'number', min: '0', max: '999' }), nd = h('textarea', { name: 'noi_dung', rows: '14' }), mo = h('input', { name: 'mo', type: 'checkbox' }), loi = h('p', { role: 'alert' }), dan = h('p', { class: 'mo' });
    ten.value = b.ten; tt.value = b.thu_tu; nd.value = b.noi_dung; mo.checked = !!b.mo;
    const cach = () => { dan.textContent = sL.value === 'tn' ? 'Cách viết: dòng đầu là câu hỏi; đáp án bắt đầu bằng dấu -, đáp án đúng bằng dấu *; lời giải thích bằng dấu >. Cách một dòng trống là sang câu mới.' : 'Cách viết: dòng bắt đầu bằng # là tiêu đề, dấu - là gạch đầu dòng, dấu ! là lời dặn an toàn. Dán đường dẫn video hoặc tài liệu vào một dòng riêng.'; }; cach();
    const o = (t, x) => h('label', { class: 'qt-dl__o' }, t, x);
    const luu = () => goi('/tai-lieu', { id: b.id, nhom: sN.value, phan: +sP.value, loai: sL.value, ten: ten.value, noi_dung: nd.value, thu_tu: +tt.value, mo: mo.checked }).then(() => { sua = { nhom: sN.value, phan: +sP.value, loai: sL.value, ten: '', noi_dung: '', thu_tu: +tt.value + 1, mo: 0 }; taiTL(); }).catch(e => { loi.textContent = e.message; });
    return h('div', { class: 'qt-hoc' }, h('p', { class: 'mo' }, 'Học theo thứ tự từ trên xuống: chưa đạt một trắc nghiệm thì mọi bài đứng sau trong nhóm còn khóa. Trong mỗi phần, để bài học trước, trắc nghiệm sau cùng. Bài chưa mở chỉ giảng viên thấy.'),
      h('div', { class: 'qt-hoc__o' }, h('h3', {}, b.id ? 'Sửa bài' : 'Thêm bài'), o('Nhóm', sN), o('Phần', sP), o('Loại', sL), o('Tên bài', ten), o('Thứ tự trong phần', tt), dan, o('Nội dung', nd), h('label', { class: 'qt-hoc__mo' }, mo, ' Mở cho học viên xem ngay'), loi,
        h('div', { class: 'qt__nut' }, nutV(b.id ? 'Lưu bài đã sửa' : 'Lưu bài', luu, 1), nutV('Chèn mẫu', () => { if (!nd.value.trim() || confirm('Thay nội dung đang viết bằng bài mẫu?')) nd.value = MAU[sL.value]; }), b.id ? nutV('Thôi sửa', () => { sua = null; ve(); }) : '')),
      tl.nhom.map(n => { const bs = tl.ds.filter(x => x.nhom === n.ma); return h('details', { open: bs.length ? '' : null }, h('summary', {}, `${n.ten} (${bs.length} bài)`), h('ol', {}, n.phan.map(p => { const bp = bs.filter(x => x.phan === p.i); return h('li', {}, h('b', {}, p.t), bp.some(x => x.mo) && !bp.some(x => x.mo && x.loai === 'tn') ? h('p', { class: 'mo' }, 'Phần này chưa có trắc nghiệm đang mở, nên phần sau không bị khóa.') : '', h('ul', {}, bp.map(x => h('li', {}, `${x.ten} · ${x.loai === 'tn' ? 'trắc nghiệm' : 'bài học'} · ${x.mo ? 'đang mở' : 'chưa mở'} `,
        h('span', { class: 'qt__nut' }, nutV('Sửa', () => { sua = x; ve(); o0.scrollIntoView(); }), nutV('Xóa', () => { if (confirm(`Xóa hẳn bài "${x.ten}"? Không lấy lại được.`)) goi('/tai-lieu-xoa', { id: x.id }).then(() => { if (sua && sua.id === x.id) sua = null; taiTL(); }).catch(e => alert(e.message)); })))))); }))); }));
  }
  /* ---- Nhóm học: thêm nhóm, đổi tên, thêm bớt và xếp lại các phần ---- */
  let suaN = null;
  function nhomHoc() {
    if (!tl) { taiTL(); return h('p', { class: 'mo' }, 'Đang tải…'); }
    if (!suaN) return h('div', { class: 'qt-hoc' }, h('p', { class: 'mo' }, 'Mỗi nhóm có các phần học theo thứ tự. Nhóm "nhận đăng ký" hiện trong app để học viên tự xin; nhóm không nhận thì chỉ Thầy cấp.'), h('div', { class: 'qt__nut' }, nutV('Thêm nhóm mới', () => { suaN = { ten: '', mo_ta: '', nhan: 1, phan: [{ t: '' }, { t: '' }, { t: '' }] }; ve(); }, 1)),
      tl.nhom.map(n => h('details', {}, h('summary', {}, `${n.ten} (${n.phan.length} phần${n.nhan ? ', nhận đăng ký' : ''})`), h('ol', {}, n.phan.map(p => h('li', {}, p.t))), h('div', { class: 'qt__nut' }, nutV('Sửa nhóm này', () => { suaN = { ...n, phan: n.phan.map(p => ({ ...p })) }; ve(); o0.scrollIntoView(); }), ['chung', 'ytl', 'tn', 'yhct'].includes(n.ma) ? '' : nutV('Xóa nhóm', () => { if (confirm(`Xóa nhóm "${n.ten}"?`)) goi('/nhom-xoa', { ma: n.ma }).then(taiTL).then(tai).catch(e => alert(e.message)); })))));
    const n = suaN, loi = h('p', { role: 'alert' }), o = (t, x) => h('label', { class: 'qt-dl__o' }, t, x), vao = (k, them) => { const i = h('input', { ...them, oninput: () => { n[k] = i.value; } }); i.value = n[k]; return i; };
    const nh = h('input', { type: 'checkbox', onchange: () => { n.nhan = nh.checked ? 1 : 0; } }); nh.checked = !!n.nhan;
    const ol = h('ol', { class: 'qt-phan' }), vePhan = () => ol.replaceChildren(...n.phan.map((p, i) => { const v = h('input', { maxlength: '120', 'aria-label': `Phần ${i + 1}`, oninput: () => { p.t = v.value; } }), doi = k => () => { const [z] = n.phan.splice(i, 1); n.phan.splice(i + k, 0, z); vePhan(); }, b = (t, ten, f, tat) => h('button', { type: 'button', class: 'nut vien', 'aria-label': `${ten} phần ${i + 1}`, title: ten, disabled: tat ? '' : null, onclick: f }, t); v.value = p.t; return h('li', {}, h('div', {}, v, b('↑', 'Đưa lên', doi(-1), i < 1), b('↓', 'Đưa xuống', doi(1), i === n.phan.length - 1), b('✕', 'Bỏ', () => { n.phan.splice(i, 1); vePhan(); }))); })); vePhan();
    return h('div', { class: 'qt-hoc' }, h('div', { class: 'qt-hoc__o' }, h('h3', {}, n.ma ? 'Sửa nhóm' : 'Thêm nhóm mới'), o('Tên nhóm', vao('ten', { name: 'ten_nhom', maxlength: '80' })), o('Dòng giới thiệu ngắn', vao('mo_ta', { maxlength: '120' })), h('b', {}, 'Các phần học, theo thứ tự'), ol, h('div', { class: 'qt__nut' }, nutV('Thêm một phần', () => { n.phan.push({ t: '' }); vePhan(); ol.lastChild.querySelector('input').focus(); })),
      n.ma === 'chung' ? '' : h('label', { class: 'qt-hoc__mo' }, nh, ' Nhận đăng ký trong app'), loi, h('div', { class: 'qt__nut' }, nutV('Lưu nhóm', () => goi('/nhom', n).then(() => { suaN = null; sua = null; return goi('/tai-lieu'); }).then(d => { tl = d; return tai(); }).catch(e => { loi.textContent = e.message; }), 1), nutV('Thôi', () => { suaN = null; ve(); }))));
  }
  const o0 = o;
  const KHO = { cho: ['Chờ duyệt vai trò', x => cho(x).length], hoi: ['Câu hỏi chờ trả lời', x => x.hoi.some(q => !q.xong)], het: ['Hết hạn, sắp hết hạn', x => x.vai.some(sapQ)], dh: ['Đang chia sẻ', x => x.dh], lh: ['Muốn được báo', x => x.lh], tat: ['Tất cả', () => true] };
  const danh = h('div', {});
  function veDS() {
    const bo = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase(), t = bo(tim), xs = ds.filter(KHO[loc][1]).filter(x => !t || bo([x.ten, x.sdt, x.diaChi, x.tinh].join(' ')).includes(t));
    danh.replaceChildren(xs.length ? h('ul', { class: 'qt-dl' }, xs.map(the)) : h('p', { class: 'mo' }, loc === 'hoi' ? 'Không có câu hỏi nào đang chờ.' : loc === 'cho' ? 'Không có ai đang chờ duyệt.' : 'Chưa có ai ở mục này.'), loc !== 'hoi' && xs.length ? h('button', { class: 'nut vien', type: 'button', onclick: () => csv(xs) }, `Tải danh sách (${xs.length} người)`) : '');
  }
  function ve() {
    dem();
    o.replaceChildren(h('p', {}, h('b', {}, `${ds.length} người đã đăng ký app.`), ' Thầy thấy thông tin đăng ký của mọi người. Kết quả giải mã và tự đánh giá chỉ hiện khi người ấy bấm chia sẻ.'),
      h('div', { class: 'qt__nut qt-dl__loc' }, Object.entries(KHO).map(([k, [t, f]]) => h('button', { type: 'button', class: loc === k ? 'nut' : 'nut vien', 'aria-pressed': String(loc === k), onclick: () => { loc = k; ve(); } }, `${t} (${ds.filter(f).length})`)), [['gy', `Góp ý${gy ? ` (${gy.ds.filter(x => !x.doc).length} mới)` : ''}`], ['nhom', 'Nhóm học'], ['tl', 'Tài liệu chuyên sâu']].map(([k, t]) => h('button', { type: 'button', class: loc === k ? 'nut' : 'nut vien', 'aria-pressed': String(loc === k), onclick: () => { loc = k; ve(); } }, t))),
      loc === 'gy' ? gopY() : loc === 'tl' ? soan() : loc === 'nhom' ? nhomHoc() : h('div', { class: 'qt-dl__sua' }, h('input', { type: 'search', value: tim, placeholder: 'Tìm tên, số điện thoại, địa chỉ', 'aria-label': 'Tìm người', oninput: e => { tim = e.target.value; veDS(); } })), KHO[loc] ? danh : '');
    if (KHO[loc]) veDS();
  }
  let dau = 1;
  const tai = () => Promise.all([goi(''), fetch('/api/thuc-hanh/qt/the', { credentials: 'same-origin' }).then(r => r.ok ? r.json() : {}).catch(() => ({}))]).then(([d, t]) => { ds = d.ds; nhom = d.nhom; khoaThe = t.khoa || []; if (dau) { dau = 0; loc = soCho() ? 'cho' : moi() ? 'hoi' : 'tat'; } ve(); }).catch(e => o.replaceChildren(h('p', { class: 'mo' }, e.message)));
  document.addEventListener('qt:app', () => { tai(); });
  document.addEventListener('qt:app-dem', () => goi('').then(d => { ds = d.ds; nhom = d.nhom; dem(); }).catch(() => {}));
})();
