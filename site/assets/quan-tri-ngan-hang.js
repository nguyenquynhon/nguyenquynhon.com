// Quản trị · Ngân hàng đề (02/01/2027): nhập tệp, duyệt từng câu, mở cho học viên. Chỉ Admin. Máy chủ: qtNganHang trong worker/ngan-hang.js.
// Thầy Nhơn duyệt trên điện thoại: mỗi màn một câu, hai nút lớn "Cần sửa" và "Đúng, duyệt", câu an toàn đi trước.
(function () {
  const o = document.querySelector('[data-ngan-hang]'); if (!o) return;
  const API = '/api/thuc-hanh/qt/ngan-hang', CHU = 'ABCD', TT = { cho: 'Chờ duyệt', duyet: 'Đã duyệt', sua: 'Cần sửa' };
  function h(the, t, ...con) { const e = document.createElement(the); for (const [k, v] of Object.entries(t || {})) { if (v === null || v === undefined || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'class') e.className = v; else e.setAttribute(k, v === true ? '' : v); } for (const c of con.flat(3)) if (c !== null && c !== undefined && c !== false && c !== '') e.append(c.nodeType ? c : String(c)); return e; }
  const goi = async (v, t) => { let r; try { r = await fetch(API + (v ? '/' + v : ''), { method: t ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: t ? JSON.stringify(t) : undefined }); } catch (e) { throw new Error('Chưa kết nối được. Xin kiểm tra mạng rồi thử lại.'); } const d = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(d.loi || 'Có lỗi, xin thử lại.'), { ma: r.status, d }); return d; };
  const nut = (t, f, lop = '', them) => h('button', { type: 'button', class: 'ot-nut ' + lop, onclick: f, ...them }, t), bao = (m) => h('p', { class: 'ot-bao', role: 'alert' }, m), luc = (t) => (t ? new Date(t).toLocaleString('vi-VN', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Ho_Chi_Minh' }) : '');
  let bo = null, ds = [], the = 'duyet', dang = null, loc = { cd: '', tt: '', tr: '', at: false, tim: '' }, lui = [], tb = '';
  const ve = (...c) => { o.replaceChildren(...c.flat().filter(Boolean)); o.removeAttribute('aria-busy'); }, len = () => window.scrollTo({ top: 0, behavior: 'instant' });
  // Sang câu khác thì đưa thẳng tới câu, khỏi phải kéo qua phần đầu trang
  const toiCau = () => { const e = o.querySelector('.nh-vua') || o.querySelector('.nh-cau'); if (e) e.scrollIntoView({ block: 'start', behavior: 'instant' }); else len(); };
  const tenCD = (id) => (bo.categories.find((c) => c.id === id) || {}).name || id;
  // Câu an toàn trước, rồi tới các câu còn lại, theo số câu
  const hang = () => [...ds.filter((c) => c.tt === 'cho' && c.safety_critical), ...ds.filter((c) => c.tt === 'cho' && !c.safety_critical)];

  async function tai(ma) {
    try {
      const d = await goi(''); if (!d.bo.length) { bo = null; the = 'nhap'; return man(); }
      const m = d.bo.find((b) => b.ma === (ma || (bo && bo.ma))) || d.bo[0], x = await goi('cau', { bo: m.ma }); bo = { ...x.bo, tat: d.bo }; ds = x.cau; man();
    } catch (e) {
      ve(h('section', { class: 'ot-the' }, h('h1', { class: 'ot-h1' }, 'Ngân hàng đề'), h('p', {}, e.ma === 401 ? 'Xin đăng nhập quản trị bằng tài khoản Admin, rồi quay lại trang này.' : e.message), e.ma === 401 ? h('a', { class: 'ot-nut ot-nut--chinh', href: '/quan-tri/' }, 'Tới trang đăng nhập') : nut('Thử lại', () => tai())));
    }
  }
  function man() {
    if (!bo) return ve(h('h1', { class: 'ot-h1' }, 'Ngân hàng đề'), nhap());
    const n = ds.length, d = ds.filter((c) => c.tt === 'duyet').length, at = ds.filter((c) => c.safety_critical), s = ds.filter((c) => c.tt === 'sua').length;
    ve(h('header', { class: 'ot-mo' }, h('h1', { class: 'ot-h1' }, 'Ngân hàng đề'), bo.tat.length > 1 ? (() => { const e = h('select', { 'aria-label': 'Chọn ngân hàng', onchange: () => { dang = null; tai(e.value); } }, bo.tat.map((b) => h('option', { value: b.ma }, b.ten))); e.value = bo.ma; return e; })() : h('p', {}, bo.ten)),
      h('div', { class: 'ot-the nh-td' }, h('p', {}, h('b', {}, `Đã duyệt ${d}/${n} câu`), `${at.length ? ` · an toàn ${at.filter((c) => c.tt === 'duyet').length}/${at.length}` : ''}${s ? ` · cần sửa ${s}` : ''}`), h('progress', { max: n, value: d, 'aria-label': 'Số câu đã duyệt' }), h('p', { class: 'ot-nho' }, bo.mo ? 'Đang mở cho học viên.' : 'Chưa mở cho học viên.')),
      h('div', { class: 'nh-tab', role: 'group', 'aria-label': 'Việc cần làm' }, [['duyet', 'Duyệt'], ['ds', 'Danh sách'], ['mo', 'Mở cho học viên'], ['nhap', 'Nhập tệp'], ['nk', 'Nhật ký']].map(([k, t]) => h('button', { type: 'button', 'aria-pressed': String(the === k), onclick: () => { the = k; dang = null; tb = ''; man(); } }, t))),
      { duyet: () => duyet(), ds: danhSach, mo: caiDat, nhap, nk: nhatKy }[the]());
  }

  /* ---------- Duyệt từng câu ---------- */
  function duyet() {
    const q = hang(), c = dang ? ds.find((x) => x.id === dang) : q[0];
    if (!c) return h('section', { class: 'ot-the' }, h('h2', {}, 'Không còn câu nào chờ duyệt'), h('p', {}, ds.some((x) => x.tt === 'sua') ? 'Còn câu Thầy đánh dấu cần sửa, xem ở Danh sách.' : 'Thầy có thể mở cho học viên.'), h('div', { class: 'ot-hang' }, hoanTac(), nut('Mở cho học viên', () => { the = 'mo'; man(); }, 'ot-nut--chinh')));
    const loi = h('div', { role: 'alert' }), thi = h('input', { type: 'checkbox', id: 'nh-thi', checked: !!c.thi }), ghi = h('textarea', { id: 'nh-ghi', rows: '3', maxlength: '600', placeholder: 'Ví dụ: đáp án B chưa rõ, sửa lại là…' }); ghi.value = c.ghi || '';
    const oGhi = h('div', { class: 'nh-ghi', hidden: c.tt !== 'sua' }, h('label', { for: 'nh-ghi' }, 'Thầy muốn sửa gì? (nói hoặc gõ đều được)'), ghi, h('div', { class: 'ot-hang' }, nut('Lưu lời ghi, sang câu sau', (e) => dat('sua', e.currentTarget), 'ot-nut--chinh'), nut('Tự sửa chữ ngay', () => sua(c))));
    async function dat(kq, b) {
      b.disabled = true; loi.replaceChildren();
      try {
        await goi('duyet', { bo: bo.ma, ma: c.id, pb: c.pb, kq, thi: thi.checked, ghi: kq === 'sua' ? ghi.value : '' }); lui.push({ ma: c.id, tt: c.tt, thi: c.thi, ghi: c.ghi });
        const tu = dang; Object.assign(c, { tt: kq, on_tap: kq === 'duyet' ? 1 : 0, thi: kq === 'duyet' && thi.checked ? 1 : 0, ghi: kq === 'sua' ? ghi.value.trim() : '', duyet_luc: Date.now() }); tb = `${kq === 'duyet' ? 'Đã duyệt' : 'Đã ghi cần sửa'} câu ${c.original_number}.`; dang = null; if (tu) the = 'duyet'; man(); toiCau();
      } catch (e) { b.disabled = false; if (e.ma === 401) return tai(); loi.replaceChildren(bao(e.message)); }
    }
    const sau = () => { const i = q.indexOf(c), x = q[(i + 1) % q.length]; dang = x ? x.id : null; tb = ''; man(); toiCau(); }, conAT = q.filter((x) => x.safety_critical).length;
    return [(tb || lui.length > 0) && h('div', { class: 'ot-hang nh-vua', role: 'status' }, h('p', {}, tb), hoanTac()),
      h('article', { class: 'ot-the nh-cau' }, h('p', { class: 'ot-nho' }, h('b', {}, `Câu ${c.original_number}`), `${c.source_page ? ` · trang ${c.source_page}` : ''} · ${tenCD(c.category_id)}${c.tt !== 'cho' ? ` · ${TT[c.tt]}` : ''}`), c.nhac && h('div', { class: 'nh-nhac' }, h('b', {}, 'Xin Thầy xem kỹ: '), c.nhac),
        h('h2', { class: 'ot-cau__hoi' }, c.stem), h('ol', { class: 'nh-lc' }, c.options.map((x, i) => h('li', { class: x.id === c.correct_option_id ? 'nh-dung' : '' }, h('span', { class: 'ot-lc__chu' }, CHU[i]), h('span', {}, x.text, x.id === c.correct_option_id && h('b', {}, ' · Đáp án đúng'))))),
        h('div', { class: 'nh-gt' }, h('p', {}, h('b', {}, 'Giải thích: '), c.explanation), h('p', { class: 'ot-nho' }, 'Người biên tập ghi: ', c.editorial_note || 'không có'), h('p', { class: 'ot-nho' }, 'Nguồn: ', c.source_ids.map((k, i) => { const s = bo.sources[k] || {}; return [i ? ' · ' : '', s.url ? h('a', { href: s.url, target: '_blank', rel: 'noopener' }, s.title) : s.title || k]; }))),
        h('label', { class: 'nh-thi', for: 'nh-thi' }, thi, 'Dùng cả trong bài thi chính thức'), oGhi, loi, c.tt !== 'duyet' ? '' : nut('Đưa về chờ duyệt', (e) => dat('cho', e.currentTarget), 'ot-nut--nho')),
      h('p', { class: 'ot-nho ot-giua' }, q.length ? `Còn ${q.length} câu chờ duyệt${conAT ? `, trong đó ${conAT} câu an toàn đi trước` : ''}.` : '', q.length > 1 && ' ', q.length > 1 && h('button', { type: 'button', class: 'nh-chu', onclick: sau }, 'Để câu này sau')),
      h('div', { class: 'ot-chan nh-chan' }, nut('Cần sửa', () => { oGhi.hidden = false; ghi.focus(); oGhi.scrollIntoView({ block: 'center' }); }), nut('Đúng, duyệt', (e) => dat('duyet', e.currentTarget), 'ot-nut--chinh'))];
  }
  function hoanTac() {
    const x = lui[lui.length - 1]; if (!x) return '';
    return nut('Hoàn tác', async (e) => { const c = ds.find((y) => y.id === x.ma); e.currentTarget.disabled = true; try { await goi('duyet', { bo: bo.ma, ma: c.id, pb: c.pb, kq: x.tt, thi: x.thi, ghi: x.ghi }); lui.pop(); Object.assign(c, { tt: x.tt, thi: x.thi, ghi: x.ghi, on_tap: x.tt === 'duyet' ? 1 : 0 }); dang = c.id; tb = `Đã hoàn tác câu ${c.original_number}.`; the = 'duyet'; man(); toiCau(); } catch (er) { tb = er.message; man(); } }, 'ot-nut--nho');
  }
  function sua(c) {
    const v = (id, t, gt, dong) => { const e = h('textarea', { id, rows: dong, maxlength: '1500' }); e.value = gt; return [h('label', { for: id }, t), e]; }, loi = h('div', { role: 'alert' }), cd = h('select', { id: 'nh-cd' }, bo.categories.map((x) => h('option', { value: x.id }, x.name))), at = h('input', { type: 'checkbox', id: 'nh-at', checked: c.safety_critical }); cd.value = c.category_id;
    const f = h('form', { class: 'ot-the nh-sua' }, h('h2', {}, `Sửa câu ${c.original_number}`), v('nh-hoi', 'Câu hỏi', c.stem, 3), h('fieldset', {}, h('legend', {}, 'Bốn lựa chọn. Chấm tròn là đáp án đúng.'), c.options.map((x, i) => { const e = h('textarea', { rows: '2', maxlength: '400', 'aria-label': `Lựa chọn ${CHU[i]}`, 'data-o': x.id }); e.value = x.text; return h('div', { class: 'nh-o' }, h('input', { type: 'radio', name: 'dung', value: x.id, checked: x.id === c.correct_option_id, 'aria-label': `${CHU[i]} là đáp án đúng` }), e); })), v('nh-giai', 'Giải thích', c.explanation, 4), h('label', { for: 'nh-cd' }, 'Chủ đề'), cd, h('label', { class: 'nh-thi', for: 'nh-at' }, at, 'Đây là câu an toàn'), v('nh-bt', 'Ghi chú biên tập (học viên không thấy)', c.editorial_note, 2), loi, h('p', { class: 'ot-nho' }, 'Lưu xong câu về trạng thái chờ duyệt. Bản cũ vẫn được giữ.'), h('div', { class: 'ot-hang' }, h('button', { class: 'ot-nut ot-nut--chinh' }, 'Lưu bản sửa'), nut('Thôi', () => { dang = c.id; man(); })));
    f.addEventListener('submit', async (e) => { e.preventDefault(); const g = { stem: f.querySelector('#nh-hoi').value, explanation: f.querySelector('#nh-giai').value, editorial_note: f.querySelector('#nh-bt').value, category_id: cd.value, safety_critical: at.checked, correct_option_id: (f.querySelector('[name=dung]:checked') || {}).value, options: [...f.querySelectorAll('[data-o]')].map((x) => ({ id: x.dataset.o, text: x.value })) }; try { await goi('sua', { bo: bo.ma, ma: c.id, pb: c.pb, cau: g }); lui = []; dang = c.id; the = 'duyet'; tb = 'Đã lưu bản sửa. Thầy xem lại rồi duyệt.'; await tai(); len(); } catch (x) { loi.replaceChildren(bao(x.message)); } });
    ve(f); len();
  }

  /* ---------- Danh sách ---------- */
  function danhSach() {
    const ul = h('ul', { class: 'nh-ds' }), dem = h('p', { class: 'ot-nho', role: 'status' });
    const loc1 = () => { const t = loc.tim.toLowerCase(), r = ds.filter((c) => (!loc.cd || c.category_id === loc.cd) && (!loc.tt || (loc.tt === 'nhac' ? c.nhac : loc.tt === 'thi' ? c.thi : c.tt === loc.tt)) && (!loc.tr || c.source_page === +loc.tr) && (!loc.at || c.safety_critical) && (!t || (c.id + ' ' + c.stem).toLowerCase().includes(t))); dem.textContent = `${r.length} câu`; ul.replaceChildren(...r.map((c) => h('li', {}, h('button', { type: 'button', onclick: () => { dang = c.id; the = 'duyet'; tb = ''; man(); len(); } }, h('small', {}, `Câu ${c.original_number} · trang ${c.source_page}${c.safety_critical ? ' · an toàn' : ''}`), h('span', {}, c.stem), h('small', { class: 'nh-tt nh-tt--' + c.tt }, TT[c.tt] + (c.thi ? ', dùng cho bài thi' : '') + (c.ghi ? `: ${c.ghi}` : '')))))); };
    const ch = (k, ten, xs) => { const e = h('select', { 'aria-label': ten, onchange: () => { loc[k] = e.value; loc1(); } }, [['', ten], ...xs].map(([a, b]) => h('option', { value: a }, b))); e.value = loc[k]; return e; }, tim = h('input', { type: 'search', placeholder: 'Tìm trong câu hỏi', 'aria-label': 'Tìm trong câu hỏi', oninput: () => { loc.tim = tim.value; loc1(); } }), at = h('input', { type: 'checkbox', id: 'nh-lat', checked: loc.at, onchange: () => { loc.at = at.checked; loc1(); } }); tim.value = loc.tim; loc1();
    return h('section', { class: 'ot-the' }, h('div', { class: 'nh-loc' }, tim, ch('tt', 'Mọi trạng thái', [['cho', 'Chờ duyệt'], ['duyet', 'Đã duyệt'], ['sua', 'Cần sửa'], ['nhac', 'Có lời nhắc xem kỹ'], ['thi', 'Dùng cho bài thi']]), ch('cd', 'Mọi chủ đề', bo.categories.map((c) => [c.id, c.name])), ch('tr', 'Mọi trang', [...new Set(ds.map((c) => c.source_page))].sort((a, b) => a - b).map((p) => [String(p), 'Trang ' + p]))), h('label', { class: 'nh-thi', for: 'nh-lat' }, at, 'Chỉ câu an toàn'), dem, ul);
  }

  /* ---------- Mở cho học viên ---------- */
  function caiDat() {
    const d = ds.filter((c) => c.tt === 'duyet').length, loi = h('div', { role: 'alert' }), f = bo.config.formal_exam, dt = ds.filter((c) => c.thi).length;
    const dat = async (x) => { try { await goi('mo', { bo: bo.ma, mo: bo.mo, thi: bo.thi, xem_lai: bo.xem_lai, nhom: bo.nhom, ...x }); await tai(); } catch (e) { loi.replaceChildren(bao(e.message)); } };
    return h('section', { class: 'ot-the' }, h('h2', {}, 'Ôn tập và tự đánh giá'), h('p', {}, `Học viên chỉ thấy ${d} câu Thầy đã duyệt. Người xem được là kỹ thuật viên theo y học cổ truyền đã được Thầy duyệt vai trò và còn hạn, cùng giảng viên.`), nut(bo.mo ? 'Đóng lại' : `Mở ${d} câu cho học viên`, () => dat({ mo: !bo.mo, ...(bo.mo && { thi: 0 }) }), bo.mo ? '' : 'ot-nut--chinh', { disabled: !bo.mo && !d }),
      h('hr', {}), h('h2', {}, 'Bài thi chính thức'), h('p', {}, `Đang ${bo.thi ? 'mở' : 'tắt'}. Bài thi ${f.default_size} câu, mức đạt đề xuất ${f.pass}% toàn bài và ${f.safety_pass}% nhóm an toàn. Đã có ${dt} câu được cho vào đề thi.`), h('div', { class: 'ot-hang ot-hang--nut' }, nut(bo.thi ? 'Tắt bài thi' : 'Mở bài thi', () => dat({ thi: !bo.thi, mo: bo.mo || 1 }), '', { disabled: !bo.thi && (dt < f.default_size || !bo.mo) })), h('label', { class: 'nh-thi', for: 'nh-xl' }, h('input', { type: 'checkbox', id: 'nh-xl', checked: !!bo.xem_lai, onchange: (e) => dat({ xem_lai: e.target.checked }) }), 'Nộp bài thi xong thì cho xem đáp án'), loi);
  }

  /* ---------- Nhập tệp ---------- */
  function nhap() {
    const kq = h('div', { class: 'nh-kq', role: 'status' }), tep = h('input', { type: 'file', id: 'nh-tep', accept: '.json,application/json', class: 'nh-tep' });
    tep.addEventListener('change', async () => {
      const x = tep.files[0]; if (!x) return; kq.replaceChildren(h('p', {}, 'Đang đọc tệp…'));
      let t; try { t = JSON.parse(await x.text()); } catch (e) { return kq.replaceChildren(bao('Tệp này không đọc được. Xin chọn đúng tệp ngân hàng câu hỏi (.json).')); }
      try {
        const r = await goi('nhap', { tep: t, xem: true }), q = r.quyet_dinh.duyet + r.quyet_dinh.sua, nd = h('input', { type: 'checkbox', id: 'nh-nd' });
        kq.replaceChildren(h('h2', {}, r.ten), h('ul', { class: 'nh-tom' }, h('li', {}, `${r.tong} câu, ${r.an_toan} câu an toàn: ${r.chu_de.map((c) => `${c.ten} ${c.so}`).join('; ')}.`), h('li', {}, `${r.moi} câu mới, ${r.doi.length} câu có nội dung khác, ${r.giu} câu giữ nguyên.`), r.doi.length > 0 && h('li', {}, 'Câu có nội dung khác sẽ thành bản mới và phải duyệt lại: ' + r.doi.join(', ')), r.ban_cu.length > 0 && h('li', {}, 'Tệp chứa bản cũ hơn bản đang có, sẽ bỏ qua: ' + r.ban_cu.join(', ')), r.vang.length > 0 && h('li', {}, 'Câu đang có nhưng vắng trong tệp vẫn được giữ: ' + r.vang.join(', ')), h('li', {}, 'Nhập tệp không tự duyệt câu nào.')),
          q > 0 ? h('label', { class: 'nh-thi', for: 'nh-nd' }, nd, `Ghi nhận luôn phần đã duyệt trên bản xem thử: ${r.quyet_dinh.duyet} câu đúng, ${r.quyet_dinh.sua} câu cần sửa`) : '',
          nut('Nhập vào ngân hàng', async (e) => { e.currentTarget.disabled = true; try { const z = await goi('nhap', { tep: t, nhan_duyet: nd.checked }); the = 'duyet'; dang = null; lui = []; tb = `Đã nhập ${z.moi} câu mới, ${z.doi.length} câu đổi.${nd.checked ? ` Ghi nhận ${z.da_ghi_nhan} câu Thầy đã xem.${z.khong_khop.length ? ` ${z.khong_khop.length} câu không khớp nội dung, xin duyệt lại.` : ''}` : ''}`; await tai(z.ma); len(); } catch (er) { kq.append(bao(er.message)); } }, 'ot-nut--chinh'));
      } catch (e) { if (e.ma === 401) return tai(); kq.replaceChildren(bao(e.message), e.d && e.d.sai ? h('ul', { class: 'nh-tom' }, e.d.sai.map((s) => h('li', {}, s))) : ''); }
    });
    return h('section', { class: 'ot-the' }, h('h2', {}, 'Nhập tệp câu hỏi'), h('p', {}, 'Chọn tệp, xem trước rồi mới nhập. Nhập lại cùng một tệp không làm mất phần đã duyệt.'), h('label', { for: 'nh-tep' }, 'Tệp ngân hàng câu hỏi (.json)'), tep, kq);
  }
  function nhatKy() { const ul = h('ul', { class: 'nh-tom' }, h('li', {}, 'Đang tải…')); goi('nhat-ky', { bo: bo.ma }).then((d) => ul.replaceChildren(...(d.ds.length ? d.ds.map((x) => h('li', {}, h('b', {}, `${luc(x.luc)} · ${x.viec}`), `${x.ma ? ` ${x.ma}, bản ${x.pb}` : ''}${x.ghi ? `. ${x.ghi}` : ''}. ${x.boi || ''}`)) : [h('li', {}, 'Chưa có việc nào.')]))).catch((e) => ul.replaceChildren(h('li', {}, e.message))); return h('section', { class: 'ot-the' }, h('h2', {}, 'Nhật ký quản trị'), h('p', { class: 'ot-nho' }, '200 việc gần nhất.'), ul); }
  tai();
})();
