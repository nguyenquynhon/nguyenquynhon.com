/* Đặt lịch sức khỏe · Đức Nghiêm Trí (Thầy gửi đặc tả 11/12/2026)
   - Một kênh duy nhất: Zalo. Website KHÔNG lưu dữ liệu: không gửi về máy chủ, không localStorage,
     không công cụ phân tích. Nội dung chỉ được chép vào bộ nhớ tạm của máy khách và mở Zalo.
   - Đường dẫn Zalo đọc từ /assets/dat-lich-cau-hinh.json (đổi ở đó, không cần sửa mã này).
   - Không báo "đặt lịch thành công": lịch chỉ chính thức khi Quý Nhơn nhắn xác nhận. */
(() => {
  const f = document.querySelector('form[data-dat-lich]');
  if (!f) return;

  /* ---------- Cấu hình ---------- */
  const CH = { zalo: 'https://zalo.me/0915472315', so_hien_thi: '0915.472.315', tieu_de: 'ĐĂNG KÝ CHĂM SÓC SỨC KHỎE – ĐỨC NGHIÊM TRÍ' };
  fetch('/assets/dat-lich-cau-hinh.json', { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : {}))
    .then((c) => { for (const k of Object.keys(CH)) if (typeof c[k] === 'string' && c[k].trim()) CH[k] = c[k].trim(); veXem(); })
    .catch(() => {});

  /* ---------- Các bước ---------- */
  const buoc = [...f.querySelectorAll('[data-buoc]')];
  const TONG = buoc.length;
  const moc = [...f.querySelectorAll('[data-dl-moc]')];
  const thanh = f.querySelector('[data-dl-thanh]');
  const chu = f.querySelector('[data-dl-chu]');
  const lui = f.querySelector('[data-dl-lui]');
  const toiNav = f.querySelector('.dl-dieu-huong [data-dl-toi]');
  const loi = f.querySelector('[data-dl-loi]');
  const sau = f.querySelector('[data-dl-sau]');
  let nay = 1, xaNhat = 1;

  const baoLoi = (t, o) => {
    loi.textContent = t; loi.hidden = !t;
    if (o) { o.focus(); o.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
  };

  const den = (n, cuon = true) => {
    nay = Math.max(1, Math.min(TONG, n)); xaNhat = Math.max(xaNhat, nay);
    buoc.forEach((b) => { b.hidden = +b.dataset.buoc !== nay; });
    moc.forEach((m) => { const i = +m.dataset.dlMoc; m.classList.toggle('dang', i === nay); m.classList.toggle('xong', i < nay || i <= xaNhat && i !== nay); });
    thanh.style.width = `${((nay - 1) / (TONG - 1)) * 100}%`;
    chu.textContent = `Bước ${nay} / ${TONG} · ${buoc[nay - 1].querySelector('.dl-buoc__ten').textContent.slice(1)}`;
    lui.hidden = nay === 1;
    toiNav.hidden = nay === TONG;
    baoLoi('');
    if (nay === TONG) { veXem(); sau.hidden = true; }
    if (cuon) {
      const h = buoc[nay - 1].querySelector('.dl-buoc__ten');
      f.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      setTimeout(() => h.focus({ preventScroll: true }), 300);
    }
  };

  /* Số điện thoại Việt Nam: 0xxxxxxxxx (10 số) hoặc +84/84 + 9 số; cho phép dấu cách, dấu chấm */
  const soDT = (v) => v.replace(/[\s.\-()]/g, '');
  const dtHopLe = (v) => /^(0\d{9}|(\+?84)\d{9})$/.test(soDT(v));

  const kiemBuoc = (n) => {
    if (n === 1 && !f.querySelector('[name="nhu_cau"]:checked')) {
      return baoLoi('Xin chọn ít nhất một nhu cầu. Chưa rõ thì chọn “Chưa rõ, cần tư vấn”.', f.querySelector('[name="nhu_cau"]')), false;
    }
    if (n === 2) {  // bước 2 có họ tên + điện thoại (17/12/2026: 3 bước)
      const ten = f.elements.ho_ten, dt = f.elements.dien_thoai;
      if (!ten.value.trim()) return baoLoi('Xin ghi họ và tên.', ten), false;
      if (!dt.value.trim()) return baoLoi('Xin ghi số điện thoại để tôi nhắn lại.', dt), false;
      if (!dtHopLe(dt.value)) return baoLoi('Số điện thoại chưa đúng. Ví dụ: 0915 472 315.', dt), false;
    }
    return true;
  };

  f.querySelectorAll('[data-dl-toi]').forEach((b) => b.addEventListener('click', () => { if (kiemBuoc(nay)) den(nay + 1); }));
  lui.addEventListener('click', () => den(nay - 1));
  moc.forEach((m) => m.addEventListener('click', () => {
    const i = +m.dataset.dlMoc;
    if (i <= xaNhat || (i === nay + 1 && kiemBuoc(nay))) { if (i > 1 && !kiemBuoc(1)) return; if (i > 2 && !kiemBuoc(2)) return den(2); den(i); }
  }));
  /* Enter trong ô nhập = Tiếp tục (không gửi form giữa chừng) */
  f.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.matches('input:not([type=checkbox]):not([type=radio])') && nay < TONG) {
      e.preventDefault(); if (kiemBuoc(nay)) den(nay + 1);
    }
  });

  /* Ô "tên thuốc" chỉ hiện khi chọn "Có" */
  f.querySelectorAll('[data-dl-hien]').forEach((o) => {
    const [ten, gt] = o.dataset.dlHien.split('=');
    const doi = () => { const c = f.querySelector(`[name="${ten}"]:checked`); o.hidden = !(c && c.value === gt); };
    f.querySelectorAll(`[name="${ten}"]`).forEach((r) => r.addEventListener('change', doi)); doi();
  });

  /* Ngày mong muốn: không chọn ngày đã qua */
  const ngay = f.querySelector('[data-dl-ngay]');
  if (ngay) { const d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); ngay.min = d.toISOString().slice(0, 10); }

  /* ---------- Soạn tin nhắn theo mẫu của Thầy ---------- */
  const g = (ten) => ((f.elements[ten] && f.elements[ten].value) || '').trim();
  const chon = (ten) => [...f.querySelectorAll(`[name="${ten}"]:checked`)].map((i) => i.value).join(', ');
  const o = (v) => v || '—';
  const thu = ['Chủ nhật', 'Thứ hai', 'Thứ ba', 'Thứ tư', 'Thứ năm', 'Thứ sáu', 'Thứ bảy'];
  const ngayVN = (v) => { if (!v) return ''; const [y, m, d] = v.split('-'); return `${thu[new Date(+y, m - 1, +d).getDay()]}, ${d}/${m}/${y}`; };
  const ngaySinh = () => { const d = g('sinh_ngay'), m = g('sinh_thang'), y = g('sinh_nam'); return (d || m || y) ? [d || '..', m || '..', y || '....'].join('/') : ''; };
  const thuoc = () => { const c = chon('dung_thuoc'); return c === 'Có' && g('thuoc') ? `Có: ${g('thuoc')}` : c; };
  const noiPP = () => [g('noi_dieu_tri'), g('pp_dieu_tri')].filter(Boolean).join(' · ');

  const noiDung = () => [
    CH.tieu_de,
    '',
    '1. THÔNG TIN KHÁCH HÀNG',
    `Họ tên: ${o(g('ho_ten'))}`,
    `Ngày sinh: ${o(ngaySinh())}`,
    `Giới tính: ${o(chon('gioi_tinh'))}`,
    `Số điện thoại: ${o(g('dien_thoai'))}`,
    `Địa chỉ: ${o(g('dia_chi'))}`,
    '',
    '2. TÌNH TRẠNG SỨC KHỎE',
    `Nhu cầu: ${o(chon('nhu_cau'))}`,
    `Mô tả triệu chứng: ${o(g('mo_ta'))}`,
    `Thời gian mắc: ${o(chon('bao_lau'))}`,
    `Bệnh lý đã được chẩn đoán: ${o(g('chan_doan'))}`,
    `Nơi và phương pháp điều trị trước đây: ${o(noiPP())}`,
    `Thuốc đang sử dụng: ${o(thuoc())}`,
    ...(g('bo_sung') ? [`Thông tin bổ sung: ${g('bo_sung')}`] : []),
    '',
    '3. MONG MUỐN CHĂM SÓC',
    `Phương pháp mong muốn: ${o(chon('phuong_phap'))}`,
    `Kỳ vọng: ${o(g('ky_vong'))}`,
    '',
    '4. LỊCH HẸN',
    `Ngày mong muốn: ${o(ngayVN(g('ngay')))}`,
    `Khung giờ: ${o(chon('khung_gio'))}`,
    `Hình thức: ${o(chon('hinh_thuc'))}`,
  ].join('\n');

  const xem = f.querySelector('[data-dl-xem]');
  function veXem() { if (xem) xem.textContent = noiDung(); }
  f.addEventListener('input', () => { if (!loi.hidden) baoLoi(''); if (nay === TONG) veXem(); });
  f.addEventListener('change', () => { if (nay === TONG) veXem(); });

  /* ---------- Chép vào bộ nhớ tạm ---------- */
  const chepCu = (t) => {
    const ta = document.createElement('textarea');
    ta.value = t; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;top:0;left:-9999px;opacity:0';
    document.body.append(ta); ta.select(); ta.setSelectionRange(0, t.length);
    let ok = false; try { ok = document.execCommand('copy'); } catch { ok = false; }
    ta.remove(); return ok;
  };
  const chep = (t) => {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t).then(() => true, () => chepCu(t));
    return Promise.resolve(chepCu(t));
  };

  /* ---------- Gửi qua Zalo ---------- */
  const huongDan = (daChep) => {
    const zalo = `<a class="nut dl-gui dl-gui--nho" href="${CH.zalo}" target="_blank" rel="noopener"><span class="dl-zalo" aria-hidden="true">Zalo</span>Mở Zalo ${CH.so_hien_thi}</a>`;
    sau.innerHTML = `
      <p class="dl-sau__dau">${daChep ? 'Nội dung đã được chép.' : 'Máy chưa cho chép tự động.'} </p>
      <p class="dl-sau__dan"><b>Đăng ký chưa được gửi.</b> Bạn cần <b>dán vào Zalo rồi bấm Gửi</b>.</p>
      <ol class="dl-sau__ds">
        <li>Zalo đang mở ở thẻ mới hoặc ứng dụng Zalo (không thấy thì bấm nút Mở Zalo bên dưới). Vào khung chat với tôi (${CH.so_hien_thi}).</li>
        <li>${daChep ? '<b>Dán</b> nội dung: nhấn giữ vào ô nhập tin (điện thoại) hoặc bấm Ctrl + V (máy tính).' : 'Chép nội dung trong khung bên dưới (nhấn giữ → Chọn tất cả → Sao chép), rồi dán vào Zalo.'}</li>
        <li>Bấm <b>Gửi</b> trong Zalo.</li>
      </ol>
      ${daChep ? '' : `<textarea class="dl-sau__chep" readonly rows="8">${noiDung().replace(/</g, '&lt;')}</textarea>`}
      <div class="dl-sau__nut">${zalo}<button type="button" class="nut vien" data-dl-chep-lai>Chép lại nội dung</button></div>
      <p class="dl-sau__luu">Lịch hẹn <b>chưa được xác nhận</b> cho tới khi tôi nhắn lại qua Zalo. Nếu Zalo không mở, bạn có thể tìm số ${CH.so_hien_thi} trong Zalo và gửi nội dung trên.</p>`;
    sau.hidden = false;
    sau.focus({ preventScroll: true });
    sau.scrollIntoView({ block: 'center', behavior: 'smooth' });
    sau.querySelector('[data-dl-chep-lai]').addEventListener('click', (e) => {
      chep(noiDung()).then((ok) => { e.target.textContent = ok ? 'Đã chép lại ✓' : 'Chưa chép được, xin chép trong khung'; });
    });
  };

  f.addEventListener('submit', (e) => {
    e.preventDefault();
    if (nay !== TONG) { if (kiemBuoc(nay)) den(nay + 1); return; }
    if (!f.querySelector('[name="nhu_cau"]:checked')) { den(1); kiemBuoc(1); return; }
    if (!kiemBuoc(2)) return den(2);
    const dy = f.elements.dong_y;
    if (!dy.checked) return baoLoi('Xin đánh dấu ô đồng ý trước khi gửi.', dy);
    baoLoi('');
    const t = noiDung();
    const hua = chep(t);                       // gọi chép trước khi rời trang để trình duyệt còn cho phép
    window.open(CH.zalo, '_blank', 'noopener'); // mở Zalo ngay trong cú bấm (tránh bị chặn cửa sổ)
    hua.then((ok) => huongDan(ok));
  });

  den(1, false);
})();
