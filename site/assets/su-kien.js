/* Trang sự kiện /su-kien/<slug>/ (30/12/2026): đếm ngược, tự đổi trước / trong / sau, đơn xác nhận, chia sẻ. */
(() => {
  const o = document.querySelector('[data-su-kien]'); if (!o) return;
  const BD = Date.parse(o.dataset.batDau), KT = Date.parse(o.dataset.ketThuc), HAN = Date.parse(o.dataset.han + 'T23:59:59+07:00');
  const $ = (s) => o.querySelector(s), $$ = (s) => o.querySelectorAll(s);
  const don = $('[data-sk-don]'), het = $('[data-sk-het]');
  let cu = '';
  const nhip = () => {
    const nay = Date.now(), khi = nay < BD ? 'truoc' : nay < KT ? 'trong' : 'sau', khoa = khi + (nay > HAN);
    if (khoa !== cu) {
      cu = khoa;
      $$('[data-khi]').forEach((x) => { x.hidden = !x.dataset.khi.split(' ').includes(khi); });
      if (nay > HAN) { if (don.isConnected) don.hidden = true; het.hidden = false; $$('[data-sk-cta]').forEach((x) => { x.textContent = 'Liên hệ tham dự'; }); }
    }
    if (khi !== 'truoc') return khi === 'sau';
    const s = Math.max(0, Math.floor((BD - nay) / 1000));
    for (const [k, v] of [['ngay', Math.floor(s / 86400)], ['gio', Math.floor(s / 3600) % 24], ['phut', Math.floor(s / 60) % 60], ['giay', s % 60]]) $(`[data-sk-so="${k}"]`).textContent = String(v).padStart(2, '0');
    return false;
  };
  if (!nhip()) { const t = setInterval(() => { if (nhip()) clearInterval(t); }, 1000); }

  // Thanh nút đáy điện thoại: hiện khi nút lớn ở đầu trang đã khuất, ẩn khi đang điền đơn
  const day = $('.skn-day'), thay = new Map();
  const nhin = new IntersectionObserver((ds) => { ds.forEach((d) => thay.set(d.target, d.isIntersecting)); day.classList.toggle('hien', ![...thay.values()].some(Boolean)); });
  nhin.observe($('.skn-mo .skn-nut')); nhin.observe($('#xac-nhan'));

  const bao = $('.skn-bao'), nut = don.querySelector('[type=submit]');
  const noi = (t, loi) => { bao.textContent = t; bao.classList.toggle('skn-bao--loi', !!loi); };
  don.addEventListener('submit', async (e) => {
    e.preventDefault();
    const du = Object.fromEntries(new FormData(don));
    du.dong_y = don.elements.dong_y.checked;
    du.phan = [...don.querySelectorAll('[name=phan]:checked')].map((x) => x.value);
    if (!du.phan.length) return noi('Xin chọn ít nhất một hoạt động.', true);
    nut.disabled = true; noi('Đang gửi…');
    try {
      const r = await fetch('/api/cong-dong/dang-ky-su-kien', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(du) });
      const d = await r.json().catch(() => ({}));
      if (!r.ok || !d.ok || !d.ma) throw new Error(d.loi || '');  // chỉ báo thành công khi máy chủ đã lưu và trả mã đăng ký
      const x = document.createElement('div'), p = document.createElement('p'), m = document.createElement('p'), b = document.createElement('b');
      x.className = 'skn-xong'; x.tabIndex = -1; x.setAttribute('role', 'status');
      p.textContent = don.dataset.camOn; b.textContent = d.ma; m.append('Mã đăng ký: ', b); x.append(p, m);
      don.replaceWith(x); x.focus({ preventScroll: true }); x.scrollIntoView({ block: 'center' });
    } catch (err) {
      noi((err instanceof TypeError || !err.message ? 'Chưa gửi được, có thể do mạng. Xin thử lại.' : err.message) + ' Cần giúp, xin gọi 0915.472.315.', true);
      nut.disabled = false;
    }
  });

  const baoChia = $('[data-sk-chia-bao]'), url = location.origin + location.pathname;
  const chep = async (t) => { try { await navigator.clipboard.writeText(url); baoChia.textContent = t; } catch { baoChia.textContent = url; } };
  $$('[data-sk-chia]').forEach((n) => n.addEventListener('click', () => {
    const k = n.dataset.skChia;
    if (k === 'facebook') window.open('https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(url), '_blank', 'noopener,width=620,height=560');
    else if (k === 'chep') chep('Đã chép liên kết.');
    else if (navigator.share) navigator.share({ title: document.title, url }).catch(() => {});  // điện thoại: bảng chia sẻ của máy, chọn Zalo
    else { chep('Đã chép liên kết. Mở Zalo và dán vào cuộc trò chuyện để gửi.'); window.open('https://chat.zalo.me/', '_blank', 'noopener'); }
  }));
})();
