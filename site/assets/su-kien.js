/* Trang sự kiện /su-kien/<slug>/ (30/12/2026): đếm ngược, tự đổi trước / trong / sau, đơn xác nhận, chia sẻ. */
(() => {
  const o = document.querySelector('[data-su-kien]'); if (!o) return;
  const BD = Date.parse(o.dataset.batDau), KT = Date.parse(o.dataset.ketThuc), HAN = Date.parse(o.dataset.han + 'T23:59:59+07:00');
  const $ = (s) => o.querySelector(s), $$ = (s) => o.querySelectorAll(s);
  const don = $('[data-sk-don]'), het = $('[data-sk-het]');
  const so = Object.fromEntries([...$$('[data-sk-so]')].map((x) => [x.dataset.skSo, x]));
  let cu = '';
  const nhip = () => {
    const nay = Date.now(), khi = nay < BD ? 'truoc' : nay < KT ? 'trong' : 'sau', khoa = khi + (nay > HAN);
    if (khoa !== cu) {
      cu = khoa;
      $$('[data-khi]').forEach((x) => { x.hidden = !x.dataset.khi.split(' ').includes(khi); });
      if (nay > HAN) { if (don && don.isConnected) don.hidden = true; if (het) het.hidden = false; $$('[data-sk-cta]').forEach((x) => { x.textContent = 'Liên hệ tham dự'; }); }
    }
    if (khi !== 'truoc') return khi === 'sau';
    if (!so.ngay) return false;
    const s = Math.max(0, Math.floor((BD - nay) / 1000));
    for (const [k, v] of [['ngay', Math.floor(s / 86400)], ['gio', Math.floor(s / 3600) % 24], ['phut', Math.floor(s / 60) % 60], ['giay', s % 60]]) so[k].textContent = String(v).padStart(2, '0');
    return false;
  };
  if (!nhip()) { const t = setInterval(() => { if (nhip()) clearInterval(t); }, 1000); }

  if (!don) return;  // từ đây chỉ dùng ở trang đăng ký
  // Thư mời (thu-moi.js): nhớ trên máy này để mở lại
  const THU = don.dataset.thuMoi, KHOA = 'sk-thu-moi-' + don.elements.le.value;
  const moThu = (o, d, tep) => (THU && window.thuMoi ? window.thuMoi(o, THU, d, tep) : null);
  let daCo = null; try { daCo = JSON.parse(localStorage.getItem(KHOA)); } catch { /* máy chặn lưu */ }
  if (THU && daCo && daCo.ten) {
    const n = document.createElement('div'), b = document.createElement('button');
    n.className = 'skn-nut skn-mo-lai'; b.type = 'button'; b.className = 'nut vien'; b.textContent = 'Mở lại thư mời đã đăng ký';
    b.addEventListener('click', () => moThu(n, daCo)); n.append(b); (don.closest('[data-khi]') || don).before(n);
  }

  // Phần tiệc theo thành phần (Thầy 31/12/2026): học viên tốt nghiệp được Ban tổ chức mời; thành phần khác mới thấy lời hoan hỷ đóng góp
  const theoVai = () => {
    const vai = don.elements.vai_tro.value;
    $$('.skn-phan__o').forEach((n) => {
      const moi = n.querySelector('[data-sk-moi]'), gop = n.querySelector('[data-sk-gop]'), duoc = !!moi && moi.dataset.skMoi === vai;
      if (moi) moi.hidden = !duoc;
      if (!gop) return;
      gop.hidden = !vai || duoc;
      if (gop.hidden) gop.querySelector('input').checked = false;
    });
  };
  don.addEventListener('change', theoVai); addEventListener('pageshow', theoVai); theoVai();

  const tenTep = $('[data-sk-tep]');
  if (tenTep) don.elements.anh.addEventListener('change', (e) => { tenTep.textContent = e.target.files[0] ? e.target.files[0].name : 'Chưa chọn ảnh'; });

  const bao = $('.skn-bao'), nut = don.querySelector('[type=submit]');
  const noi = (t, loi) => { bao.textContent = t; bao.classList.toggle('skn-bao--loi', !!loi); };
  don.addEventListener('submit', async (e) => {
    e.preventDefault();
    const du = Object.fromEntries(new FormData(don)), tep = don.elements.anh && don.elements.anh.files[0];
    delete du.anh;  // ảnh cá nhân ở lại trên máy khách
    if (/^\s*\d{1,3}\s*$/.test(du.don_vi)) du.don_vi = 'Khóa ' + du.don_vi.trim();  // chỉ gõ số thì hiểu là khóa học số mấy
    const thu = { ten: du.ho_ten, don_vi: du.don_vi, tinh: du.tinh };
    du.dong_y = don.elements.dong_y.checked;
    du.chung_tay = !!(don.elements.chung_tay && don.elements.chung_tay.checked);
    du.phan = [...don.querySelectorAll('[name=phan]:checked')].map((x) => x.value);
    if (!du.phan.length) return noi('Xin chọn ít nhất một hoạt động.', true);
    nut.disabled = true; noi('Đang gửi…');
    try {
      const r = await fetch('/api/cong-dong/dang-ky-su-kien', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(du) });
      const d = await r.json().catch(() => ({}));
      if (r.status === 409) {  // đã xác nhận trước đó: vẫn làm thư mời cho khách, đơn cũ giữ nguyên
        noi(d.loi); nut.disabled = false; thu.so = d.so;
        if (THU) { const o = document.createElement('div'); don.after(o); const cuO = o.nextElementSibling; if (cuO && cuO.dataset.thu) cuO.remove(); o.dataset.thu = 1; moThu(o, thu, tep); o.scrollIntoView({ block: 'start' }); }
        return;
      }
      if (!r.ok || !d.ok || !d.ma) throw new Error(d.loi || '');  // chỉ báo thành công khi máy chủ đã lưu và trả mã đăng ký
      thu.so = d.so;
      const x = document.createElement('div'), p = document.createElement('p'), m = document.createElement('p'), b = document.createElement('b');
      x.className = 'skn-xong'; x.tabIndex = -1; x.setAttribute('role', 'status');
      p.textContent = don.dataset.camOn; b.textContent = d.ma; m.append('Mã đăng ký: ', b); x.append(p, m);
      don.parentNode.classList.add('skn-roi'); don.replaceWith(x); const cu1 = $('.skn-mo-lai'), nhan = $('#chuan-bi'); if (cu1) cu1.remove(); if (nhan) x.parentNode.append(nhan);  // phần chuẩn bị xuống dưới thư mời
      const o = document.createElement('div'); x.after(o); moThu(o, thu, tep);
      try { if (THU) localStorage.setItem(KHOA, JSON.stringify(thu)); } catch { /* máy chặn lưu */ }
      x.focus({ preventScroll: true }); x.scrollIntoView({ block: 'start' });
    } catch (err) {
      noi((err instanceof TypeError || !err.message ? 'Chưa gửi được, có thể do mạng. Xin thử lại.' : err.message) + ' Cần giúp, xin gọi 0915.472.315.', true);
      nut.disabled = false;
    }
  });

  const baoChia = $('[data-sk-chia-bao]'), url = location.origin + o.dataset.chia;  // địa chỉ ngắn để gửi đi, có ảnh chia sẻ mới
  const chep = async (t) => { try { await navigator.clipboard.writeText(url); baoChia.textContent = t; } catch { baoChia.textContent = url; } };
  $$('[data-sk-chia]').forEach((n) => n.addEventListener('click', () => {
    const k = n.dataset.skChia;
    if (k === 'facebook') window.open('https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(url), '_blank', 'noopener,width=620,height=560');
    else if (k === 'chep') chep('Đã chép liên kết.');
    else if (navigator.share) navigator.share({ title: o.dataset.ten, url }).catch(() => {});  // điện thoại: bảng chia sẻ của máy, chọn Zalo
    else { chep('Đã chép liên kết. Mở Zalo và dán vào cuộc trò chuyện để gửi.'); window.open('https://chat.zalo.me/', '_blank', 'noopener'); }
  }));
})();
