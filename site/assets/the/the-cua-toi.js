// "Thẻ của tôi": thẻ do Học viện cấp cho người đang đăng nhập. SKTT_THE.gan(phần_tử, {dangNhap}) gắn được vào trang /the/ và vào app.
// Cần nạp trước: the.css, qrcode.js, the-sktt.js. Mọi dữ liệu lấy từ /api/thuc-hanh/the/*.
(function () {
  const API = '/api/thuc-hanh/';
  const h = (t, a = {}, ...c) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (v === true) e.setAttribute(k, ''); else if (v !== false && v != null) e.setAttribute(k, v); e.append(...c.flat().filter((x) => x !== '' && x != null)); return e; };
  const goi = async (d, than) => { const r = await fetch(API + d, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than && JSON.stringify(than) }), j = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(j.loi || 'Chưa làm được, xin thử lại.'), { s: r.status }); return j; };
  const taiXuong = (b, ten) => { const a = h('a', { href: URL.createObjectURL(b), download: ten }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 9000); };
  // Ảnh: cắt vuông ở giữa, thu về 480px, nén lại nên bỏ luôn vị trí chụp và thông tin máy ảnh
  async function gonAnh(f) {
    const u = URL.createObjectURL(f); try { const i = new Image(); i.src = u; await i.decode(); const c = document.createElement('canvas'), z = Math.min(i.naturalWidth, i.naturalHeight); c.width = c.height = 480; c.getContext('2d').drawImage(i, (i.naturalWidth - z) / 2, (i.naturalHeight - z) * .35, z, z, 0, 0, 480, 480); let q = .88, s; do { s = c.toDataURL('image/jpeg', q); q -= .1; } while (s.length > 200000 && q > .3); return s; } catch (e) { throw new Error('Không đọc được ảnh này. Xin chọn ảnh khác.'); } finally { URL.revokeObjectURL(u); }
  }
  function oThe(d, lai) {
    const cv = h('canvas', { width: 1600, height: 1000 }), bao = h('p', { class: 'bao', role: 'status' }), con = d.tt === 'VALID', noi = (t) => { bao.textContent = t; };
    const xuat = async () => { const c = document.createElement('canvas'); await SKTT_VE(c, d, { taiVe: true }); return new Promise((ok) => c.toBlob(ok, 'image/png')); }, ten = `${d.cardId}-ban-${d.revision}.png`;
    const lam = (f) => async (e) => { const b = e.currentTarget; b.disabled = true; noi(''); try { await f(); } catch (x) { if (x.name !== 'AbortError') noi(x.message); } b.disabled = false; };
    const chia = lam(async () => { const b = await xuat(), f = new File([b], ten, { type: 'image/png' }); if (navigator.canShare && navigator.canShare({ files: [f] })) await navigator.share({ files: [f], title: 'Thẻ của tôi' }); else { taiXuong(b, ten); noi('Máy này không mở được bảng chia sẻ, nên hình thẻ đã được lưu về máy.'); } });
    const hop = h('dialog', { 'aria-label': 'Mã xác thực thẻ' }), moQR = () => { const q = h('canvas', { role: 'img', 'aria-label': 'Mã QR xác thực' }); SKTT_QR(q, d.url); hop.replaceChildren(q, h('p', {}, 'Đưa mã này cho người cần kiểm tra thẻ quét bằng máy ảnh điện thoại.'), h('button', { type: 'button', class: 'chinh', onclick: () => window.open(new URL(d.url).pathname, '_blank', 'noopener') }, 'Mở trang xác thực'), h('button', { type: 'button', onclick: () => hop.close() }, 'Đóng')); hop.showModal(); };
    const k = h('input', { type: 'checkbox', checked: !!d.cong_khai }), a = h('input', { type: 'checkbox', checked: !!d.cong_anh, disabled: !d.cong_khai });
    const luu = async () => { if (!k.checked) a.checked = false; a.disabled = !k.checked; try { const r = await goi('the/chia-se', { the: d.cardId, cong_khai: k.checked, cong_anh: a.checked }); d.cong_khai = r.cong_khai; d.cong_anh = r.cong_anh; noi('Đã lưu. Trang xác thực đổi theo ngay.'); } catch (x) { k.checked = !!d.cong_khai; a.checked = !!d.cong_anh; a.disabled = !d.cong_khai; noi(x.message); } };
    k.addEventListener('change', luu); a.addEventListener('change', luu);
    const tep = h('input', { type: 'file', accept: 'image/*', onchange: async () => { const f = tep.files[0]; if (!f) return; noi('Đang đổi ảnh…'); try { await goi('the/anh', { anh: await gonAnh(f) }); await lai('Đã đổi ảnh trên thẻ. Số thẻ giữ nguyên.'); } catch (x) { noi(x.message); } } });
    SKTT_VE(cv, d).catch((x) => noi(x.message));
    return h('section', { class: 'tsk__o' }, cv,
      con || d.tt === 'EXPIRED' ? [h('div', { class: 'tsk__nut' }, h('button', { type: 'button', class: 'chinh', onclick: chia }, 'Chia sẻ'), h('button', { type: 'button', onclick: lam(async () => taiXuong(await xuat(), ten)) }, 'Tải thẻ'), h('button', { type: 'button', onclick: moQR }, 'Xác thực')),
        h('details', {}, h('summary', {}, 'Ảnh và quyền riêng tư'), h('div', {}, h('div', { class: 'tsk__nut', style: 'grid-template-columns:repeat(2,minmax(0,1fr));margin-top:0' }, h('label', { class: 'tsk__tep' }, 'Đổi ảnh', tep), h('button', { type: 'button', disabled: !d.anh, onclick: lam(async () => { await goi('the/anh', { bo: true }); await lai('Đã dùng lại hình hoa sen.'); }) }, 'Dùng hoa sen')),
          h('p', {}, 'Người quét mã luôn thấy thẻ còn hiệu lực hay không và mã thẻ. Bạn chọn cho họ xem thêm:'), h('label', { class: 'tsk__ck' }, k, h('span', {}, 'Họ tên, khóa học và thời gian học')), h('label', { class: 'tsk__ck' }, a, h('span', {}, 'Ảnh trên thẻ')), h('p', { class: 'tsk__nho' }, 'Hình thẻ bạn gửi cho ai thì người ấy đọc được tên và khóa học in trên đó. Số điện thoại, ngày sinh, địa chỉ và thông tin sức khỏe không có trên thẻ.')))]
        : h('p', {}, d.tt === 'REVOKED' ? 'Thẻ này đã được thu hồi. Nếu có điều chưa rõ, xin nhắn Thầy Nhơn.' : 'Thẻ này chưa xác thực được. Xin nhắn Thầy Nhơn để kiểm tra.'), bao, hop);
  }
  function cua(lai) {
    const bao = h('p', { class: 'bao', role: 'alert' }), f = h('form', { onsubmit: async (e) => { e.preventDefault(); const d = Object.fromEntries(new FormData(f)); bao.textContent = ''; try { await goi('dang-nhap', d); await lai(''); } catch (x) { bao.textContent = x.message; } } },
      h('label', {}, 'Số điện thoại hoặc email', h('input', { name: 'ten_dang_nhap', required: true, autocomplete: 'username', autocapitalize: 'none' })), h('label', {}, 'Mật khẩu', h('input', { name: 'mat_khau', type: 'password', required: true, autocomplete: 'current-password' })), h('button', { class: 'chinh' }, 'Đăng nhập'), bao);
    return [h('h2', {}, 'Đăng nhập để xem thẻ'), h('p', {}, 'Dùng tài khoản bạn đã có ở Thực hành, Đặt lịch hoặc app.'), f];
  }
  async function gan(o, { dangNhap = true } = {}) {
    o.classList.add('tsk');
    const lai = async (loiNhan) => { try { const r = await goi('the/cua-toi'); o.replaceChildren(...(r.the.length ? r.the.map((d) => oThe(d, lai)) : [h('h2', {}, 'Bạn chưa có thẻ'), h('p', {}, 'Thẻ thành viên và thẻ học viên do Học viện cấp cho từng người. Khi Thầy Nhơn cấp, thẻ tự hiện ở đây.')])); if (loiNhan) { const b = o.querySelector('.bao'); if (b) b.textContent = loiNhan; } return r.the.length; }
      catch (x) { o.replaceChildren(...(x.s === 401 ? (dangNhap ? cua(lai) : []) : [h('p', {}, 'Chưa mở được thẻ lúc này. Xin thử lại sau.'), h('button', { type: 'button', onclick: () => lai('') }, 'Thử lại')])); return 0; } };
    o.setAttribute('aria-busy', 'true'); const n = await lai(''); o.removeAttribute('aria-busy'); return n;
  }
  window.SKTT_THE = { gan }; document.querySelectorAll('[data-the-cua-toi]').forEach((o) => gan(o));
})();
