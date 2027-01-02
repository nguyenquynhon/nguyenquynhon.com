// Quản trị · thẻ "Thẻ" (02/01/2027): cấp thẻ học viên, thẻ thành viên; xác nhận tốt nghiệp; sửa; đổi mã QR; thu hồi; xem lịch sử.
// Máy chủ: qtThe trong worker/the.js, tự kiểm quyền từng việc. Đăng nhập dùng chung (quan-tri.js, window.QT). Vẽ thẻ: the/the-sktt.js.
(function () {
  const o = document.querySelector('[data-the-qt]');
  if (!o || !window.QT) return;
  const h = window.QT.h, API = '/api/thuc-hanh/qt/the', ngay = s => s ? s.split('-').reverse().join('/') : '', thang = s => s ? `${s.slice(5, 7)}/${s.slice(0, 4)}` : '';
  const goi = (d, than) => fetch(API + d, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than && JSON.stringify(than) })
    .then(async r => { const j = await r.json().catch(() => ({})); if (r.status === 401) window.QT.hien('dn'); if (!r.ok) throw new Error(j.loi || 'Có lỗi, xin thử lại.'); return j; });
  const VIEC = { cap: 'Cấp thẻ', 'tot-nghiep': 'Xác nhận tốt nghiệp', 'bo-tot-nghiep': 'Bỏ xác nhận tốt nghiệp', sua: 'Sửa thông tin', 'thu-hoi': 'Thu hồi', 'doi-ma': 'Đổi mã QR', 'ky-lai': 'Ký lại', anh: 'Đổi ảnh', 'chia-se': 'Đổi quyền riêng tư' };
  const LOC = [['cho', 'Chờ duyệt'], ['hoc', 'Đang học'], ['tn', 'Đã tốt nghiệp'], ['cd', 'Thành viên'], ['ngung', 'Đã ngừng'], ['khong', 'Không cấp'], ['nguoi', 'Cấp thêm thẻ']];
  let d = null, loc = 'cho', tim = '', mo = '';   // mo: thẻ đang mở
  const tenThe = x => x.ten_khoa || (x.loai === 'HLV' ? 'Thẻ giảng viên' : 'Thẻ thành viên');
  const khong = s => (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
  const co = q => d.quyen.includes(q), homNay = () => new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10);
  const nut = (t, f, chinh) => h('button', { class: chinh ? 'nut' : 'nut vien', type: 'button', onclick: f }, t);
  const oNhap = (nhan, a) => { const i = h('input', a); return [h('label', { class: 'qt-the__nhan' }, nhan, i), i]; };
  const lam = (duong, than, noi) => goi(duong, than).then(r => { if (r.the) mo = r.the; return tai(); }).catch(e => { noi.textContent = e.message; noi.hidden = false; });

  function oViec(x) {   // các việc với một thẻ, mỗi việc một khung mở ra, có ô lý do
    const noi = h('p', { class: 'thong-bao', role: 'alert', hidden: '' }), khung = (ten, ...ruot) => h('details', {}, h('summary', {}, ten), h('div', { class: 'qt-the__form' }, ...ruot));
    const lyDo = () => oNhap('Lý do', { maxlength: '200', required: '' }), ra = [];
    if (x.tt === 'REVOKED') return ra;
    if (x.loai === 'HV' && x.tn === 'IN_PROGRESS' && co('the_tot_nghiep')) { const [l, i] = oNhap('Ngày hoàn thành khóa học', { type: 'date', value: homNay(), max: homNay(), min: x.bat_dau }); ra.push(khung('Xác nhận tốt nghiệp', l, nut('Xác nhận, thẻ hiện tích xanh', () => lam('/tot-nghiep', { the: x.the, ngay: i.value }, noi), 1))); }
    if (co('the_ho_so')) { const [a, ten] = oNhap('Họ tên trên thẻ', { value: x.ten, maxlength: '160' }), [b, bd] = oNhap(x.loai === 'HV' ? 'Ngày bắt đầu học' : 'Ngày tham gia', { type: 'date', value: x.bat_dau || '' }), [c, han] = oNhap('Ngày hết hạn (để trống nếu không có)', { type: 'date', value: x.han || '' }), [e, l] = lyDo(); ra.push(khung('Sửa thông tin', a, b, c, e, nut('Lưu', () => lam('/sua', { the: x.the, ten: ten.value, bat_dau: bd.value, han: han.value, ly_do: l.value }, noi), 1))); }
    if (co('the_ho_so')) { const [a, tep] = oNhap('Ảnh mới', { type: 'file', accept: 'image/*' }), [e, l] = lyDo(), gui = async than => { try { await lam('/anh', { the: x.the, ly_do: l.value, ...(than || { anh: tep.files[0] ? await window.SKTT_ANH(tep.files[0]) : '' }) }, noi); } catch (k) { noi.textContent = k.message; noi.hidden = false; } }; ra.push(khung('Đổi ảnh trên thẻ', a, e, nut('Lưu ảnh', () => gui(), 1), nut('Bỏ ảnh, dùng hoa sen', () => gui({ bo: true })))); }
    if (x.tn === 'GRADUATED' && co('the_tot_nghiep')) { const [e, l] = lyDo(); ra.push(khung('Bỏ xác nhận tốt nghiệp', e, nut('Đưa về đang học', () => lam('/bo-tot-nghiep', { the: x.the, ly_do: l.value }, noi), 1))); }
    if (co('the_thu_hoi')) { const [e, l] = lyDo(); ra.push(khung('Đổi mã QR', h('p', {}, 'Dùng khi muốn hình thẻ cũ không còn quét được. Số thẻ giữ nguyên, người học tải lại hình thẻ mới.'), e, nut('Đổi mã', () => lam('/doi-ma', { the: x.the, ly_do: l.value }, noi), 1)));
      const [e2, l2] = lyDo(); ra.push(khung('Thu hồi thẻ', h('p', {}, 'Ai quét mã sẽ thấy thẻ đã ngừng hiệu lực. Việc này không hoàn lại được; cần thì cấp thẻ mới, số khác.'), e2, nut('Thu hồi', () => { if (confirm(`Thu hồi thẻ ${x.the} của ${x.ten}?`)) lam('/thu-hoi', { the: x.the, ly_do: l2.value }, noi); }, 1))); }
    return [...ra, noi];
  }
  function dongThe(x) {
    const ct = h('div', {}), dt = h('details', {}, h('summary', {}, 'Xem thẻ và các việc khác'), ct);
    const moRa = () => { if (!dt.open || ct.firstChild) return; const cv = h('canvas', { width: '1600', height: '1000', class: 'qt-the__hinh' }), ls = h('p', { class: 'mo' }, 'Đang mở…'); ct.append(cv, ...oViec(x), ls);
      goi('/xem', { the: x.the }).then(r => { window.SKTT_VE(cv, r.the).catch(e => { ls.textContent = e.message; }); ls.replaceWith(h('div', {}, h('p', {}, h('a', { href: new URL(r.the.url).pathname, target: '_blank', rel: 'noopener noreferrer' }, 'Mở trang xác thực của thẻ này')), h('details', {}, h('summary', {}, 'Lịch sử'), h('ul', {}, r.nhat_ky.map(n => h('li', {}, `${new Date(n.luc).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', dateStyle: 'short', timeStyle: 'short' })} · ${VIEC[n.viec] || n.viec} · ${n.ai}${n.ly_do ? ` · ${n.ly_do}` : ''}`)))))); }).catch(e => { ls.textContent = e.message; }); };
    dt.addEventListener('toggle', moRa); if (mo === x.the) { dt.open = true; moRa(); }
    const tt = x.tt === 'REVOKED' ? 'đã thu hồi' : x.tt === 'EXPIRED' ? `hết hạn ${ngay(x.han)}` : x.loai === 'HV' ? (x.tn === 'GRADUATED' ? `đã tốt nghiệp, ${thang(x.bat_dau)} đến ${thang(x.xong)}` : `đang học từ ${thang(x.bat_dau)}`) : `tham gia từ ${thang(x.bat_dau)}`;
    return h('li', { class: 'qt-dl__don' }, h('p', { class: 'qt-dl__ten' }, h('b', {}, x.ten)), h('p', {}, tenThe(x), ' · ', tt), h('p', { class: 'qt__meta' }, x.the), dt);
  }
  function oCap(u) {
    const noi = h('p', { class: 'thong-bao', role: 'alert', hidden: '' }), cua = d.ds.filter(x => x.uid === u.uid && x.tt !== 'REVOKED'), moCD = d.mau.includes('COMMUNITY'), con = d.khoa.filter(k => !cua.some(x => x.khoa === k.ma));
    const loai = h('select', {}, [con.length ? h('option', { value: 'HV' }, 'Thẻ học viên') : '', moCD && !cua.some(x => x.loai === 'CD') ? h('option', { value: 'CD' }, 'Thẻ thành viên') : ''].filter(Boolean));
    const kh = h('select', {}, con.map(k => h('option', { value: k.ma }, k.ten + (k.bat_dau ? ` (${thang(k.bat_dau)})` : '')))), [a, ten] = oNhap('Họ tên in trên thẻ, đủ dấu', { value: u.ten || '', maxlength: '160' }), [b, bd] = oNhap('Ngày bắt đầu', { type: 'date' });
    const oKh = h('label', { class: 'qt-the__nhan' }, 'Khóa học', kh), doi = () => { oKh.hidden = loai.value !== 'HV'; const k = con.find(x => x.ma === kh.value); bd.value = loai.value === 'HV' ? (k && k.bat_dau) || '' : homNay(); }; loai.addEventListener('change', doi); kh.addEventListener('change', doi); doi();
    return h('li', { class: 'qt-dl__don' }, h('p', { class: 'qt-dl__ten' }, h('b', {}, u.ten || '(chưa ghi tên)')), h('p', {}, u.dn), cua.length ? h('p', { class: 'qt__meta' }, 'Đang có: ' + cua.map(x => `${tenThe(x)} (${x.the})`).join('; ')) : '',
      !co('the_cap') || !d.mo ? '' : loai.options.length ? h('details', {}, h('summary', {}, 'Cấp thẻ'), h('div', { class: 'qt-the__form' }, h('label', { class: 'qt-the__nhan' }, 'Loại thẻ', loai), oKh, a, b, nut('Cấp thẻ', e => { const n = e.currentTarget; n.disabled = true; noi.hidden = true; goi('/cap', { uid: u.uid, loai: loai.value, khoa: kh.value, ten: ten.value, bat_dau: bd.value }).then(r => { mo = r.the; loc = loai.value === 'HV' ? 'hoc' : 'cd'; tim = ''; return tai(); }).catch(x => { n.disabled = false; noi.textContent = x.message; noi.hidden = false; }); }, 1), noi)) : h('p', { class: 'mo' }, d.khoa.length ? 'Đã có đủ thẻ của các khóa đang mở.' : 'Chưa có khóa học nào. Xin thêm ở khung Khóa học phía dưới.'));
  }
  // Một người đang chờ: hai nút, mọi ô khác đã điền sẵn
  const LOAI = { CD: 'Thẻ thành viên', HV: 'Thẻ học viên', HLV: 'Thẻ giảng viên' }, choMau = () => d.don.filter(x => x.tt === 'duyet');
  function oDon(x) {
    const noi = h('p', { class: 'thong-bao', role: 'alert', hidden: '' }), hv = x.loai === 'HV', [a, ten] = oNhap('Họ tên in trên thẻ', { value: x.ten || '', maxlength: '160' }), kh = d.khoa.filter(k => k.mau === x.mau);
    const sk = h('select', {}, [h('option', { value: '' }, kh.length ? 'Khóa gần nhất' : 'Theo nhóm học'), ...kh.map(k => h('option', { value: k.ma }, k.ten + (k.bat_dau ? ` (${thang(k.bat_dau)})` : '')))]), sh = h('select', {}, [['12', '1 năm'], ['6', '6 tháng'], ['3', '3 tháng'], ['mai', 'Mãi mãi']].map(([v, t]) => h('option', { value: v }, t)));
    const han = () => { if (sh.value === 'mai') return 'mai'; const z = new Date(Date.now() + 7 * 36e5), n = z.getUTCDate(); z.setUTCMonth(z.getUTCMonth() + +sh.value); if (z.getUTCDate() !== n) z.setUTCDate(0); return z.toISOString().slice(0, 10); };
    const gui = (cap, e) => { const ns = e.currentTarget.parentNode.querySelectorAll('button'); ns.forEach(b => { b.disabled = true; }); noi.hidden = true; goi('/don', { don: x.id, cap, ten: ten.value, bo_anh: bo.checked, ...(hv && { khoa: sk.value, han: han() }) }).then(tai).catch(l => { ns.forEach(b => { b.disabled = false; }); noi.textContent = l.message; noi.hidden = false; }); };
    const bo = h('input', { type: 'checkbox' }), hinh = h('img', { class: 'qt-the__anh', width: '96', height: '96', alt: 'Ảnh người đăng ký gửi' }); if (x.co_anh) goi('/xem', { don: x.id }).then(r => { if (r.anh) hinh.src = r.anh; }).catch(() => {});
    return h('li', { class: 'qt-dl__don qt-dl__don--moi' }, x.co_anh ? hinh : '', h('p', { class: 'qt-dl__ten' }, h('b', {}, x.ten || '(chưa ghi tên)')), h('p', {}, LOAI[x.loai] + (hv ? `: ${d.nhom[x.vai] || ''}` : '')), hv && x.hoc ? h('p', {}, `Khóa người này ghi: ${x.hoc}`) : '', h('p', { class: 'qt__meta' }, `${x.dn} · đăng ký ${new Date(x.luc).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' })} · số giữ sẵn SKTT-${x.loai}-${String(x.so).padStart(6, '0')}`), !d.mau.includes(x.mau) ? h('p', { class: 'mo' }, 'Màu thẻ nhóm này chưa được duyệt. Thầy vẫn bấm Cấp thẻ được, thẻ sẽ tự ra sau khi duyệt màu.') : '',
      h('div', { class: 'qt__nut' }, nut('Cấp thẻ', e => gui(true, e), 1), x.tt === 'cho' ? nut('Không cấp', e => gui(false, e)) : ''), noi, x.co_anh ? h('label', { class: 'qt-the__bo' }, bo, ' Không dùng ảnh này, để hình hoa sen') : '', h('details', {}, h('summary', {}, hv ? 'Sửa tên, khóa, thời hạn xem tài liệu' : 'Sửa tên trước khi cấp'), h('div', { class: 'qt-the__form' }, a, hv ? [h('label', { class: 'qt-the__nhan' }, 'Khóa in trên thẻ', sk), h('label', { class: 'qt-the__nhan' }, 'Được xem tài liệu của nhóm', sh)] : '')));
  }
  const dem = () => { const b = document.querySelector('[data-qt-tab="the"]'), n = d ? d.don.filter(x => x.tt === 'cho').length : 0; if (b) b.textContent = n ? `Thẻ (${n} chờ duyệt)` : 'Thẻ'; };
  function oKhoa() {
    const noi = h('p', { class: 'thong-bao', role: 'alert', hidden: '' }), [a, ten] = oNhap('Tên khóa in trên thẻ', { maxlength: '80', placeholder: 'Ví dụ: Yoga trị liệu 100H' }), [b, bd] = oNhap('Ngày khai giảng', { type: 'date' });
    return h('details', { class: 'qt-the__khoa' }, h('summary', {}, `Khóa học (${d.khoa.length})`), h('ul', {}, d.khoa.map(k => h('li', {}, k.ten + (k.bat_dau ? `, khai giảng ${ngay(k.bat_dau)}` : '')))), co('the_cap') ? h('div', { class: 'qt-the__form' }, a, b, nut('Thêm khóa', () => lam('/khoa', { ten: ten.value, bat_dau: bd.value, mau: 'YOGA' }, noi), 1), noi, h('p', { class: 'mo' }, 'Hiện có màu thẻ Yoga. Khóa thuộc màu khác thêm được khi Thầy Nhơn duyệt màu.')) : '');
  }
  const LD = { cho: x => x.tt === 'cho', khong: x => x.tt === 'khong' };
  const LA = { hoc: x => x.loai === 'HV' && x.tn === 'IN_PROGRESS' && x.tt !== 'REVOKED', tn: x => x.tn === 'GRADUATED' && x.tt !== 'REVOKED', cd: x => x.loai !== 'HV' && x.tt !== 'REVOKED', ngung: x => x.tt === 'REVOKED' };
  function ds() {
    const t = khong(tim), ngu = LD[loc] ? d.don.filter(LD[loc]).filter(x => khong(x.ten + ' ' + x.dn).includes(t)) : loc === 'nguoi' ? d.nguoi.filter(u => khong(u.ten + ' ' + u.dn).includes(t)) : d.ds.filter(LA[loc]).filter(x => khong(x.ten + ' ' + x.the + ' ' + x.ten_khoa).includes(t)), dau = ngu.slice(0, 30);
    return [h('ul', { class: 'qt-dl' }, dau.map(LD[loc] ? oDon : loc === 'nguoi' ? oCap : dongThe)), !ngu.length ? h('p', { class: 'mo' }, t ? 'Không tìm thấy.' : loc === 'cho' ? 'Không có ai đang chờ.' : 'Chưa có ai ở mục này.') : ngu.length > 30 ? h('p', { class: 'mo' }, `Còn ${ngu.length - 30} người nữa. Xin gõ tên hoặc số điện thoại để tìm.`) : ''].filter(Boolean);
  }
  function ve() {
    const vung = h('div', {}), i = h('input', { type: 'search', value: tim, placeholder: 'Tìm tên, số điện thoại, mã thẻ', 'aria-label': 'Tìm', oninput: () => { tim = i.value; vung.replaceChildren(...ds()); } }); vung.append(...ds());
    o.replaceChildren(h('h2', {}, 'Thẻ do Học viện cấp'), d.mo ? '' : h('p', { class: 'qt-the__bao' }, 'Chưa cấp được thẻ lúc này. Xin thử lại sau.'), h('p', { class: 'mo' }, 'Thầy chỉ bấm Cấp thẻ hoặc Không cấp. Loại thẻ, số thẻ, ngày tháng hệ thống tự ghi; ai đăng ký trước số nhỏ hơn. Học viên học xong thì mở thẻ, bấm Xác nhận tốt nghiệp.'), choMau().length ? h('p', { class: 'mo' }, `${choMau().length} người đã duyệt, thẻ tự ra khi Thầy duyệt màu thẻ: ${choMau().map(x => x.ten).join(', ')}.`) : '', d.thu ? h('p', { class: 'qt-the__bao' }, 'Đang chạy thử. Mọi thẻ cấp lúc này đều ghi MẪU, không có giá trị xác thực.') : '',
      h('div', { class: 'qt-the__loc', role: 'group', 'aria-label': 'Lọc' }, LOC.map(([k, t]) => h('button', { class: loc === k ? 'nut' : 'nut vien', type: 'button', 'aria-pressed': String(loc === k), onclick: () => { loc = k; mo = ''; ve(); } }, k === 'nguoi' ? t : `${t} (${(LD[k] ? d.don.filter(LD[k]) : d.ds.filter(LA[k])).length})`))), h('div', { class: 'qt-the__tim' }, i), vung, oKhoa());
  }
  const tai = () => goi('').then(x => { d = x; ve(); dem(); }).catch(e => o.replaceChildren(h('p', { class: 'mo' }, e.message)));
  document.addEventListener('qt:the', tai);
  document.addEventListener('qt:the-dem', () => goi('').then(x => { d = x; dem(); }).catch(() => {}));
})();
