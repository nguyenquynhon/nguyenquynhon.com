/* Đặt lịch chăm sóc sức khỏe (Thầy gửi đặc tả 11/12/2026; lưu đơn và nhớ thông tin khách 22/12/2026)
   - Bấm gửi: đơn lưu trên máy chủ (worker/dat-lich.js), Thầy xem ở /quan-tri/#dat-lich. Mỗi ngày tối đa 3 khách.
   - Khách đã đăng nhập: tên và tình trạng sức khỏe được nhớ, lần sau tự điền sẵn. Không lưu gì vào localStorage.
   - Máy chủ không trả lời: chép cả nội dung và mở Zalo như cách cũ.
   - Đường dẫn Zalo đọc từ /assets/dat-lich-cau-hinh.json (đổi ở đó, không cần sửa mã này).
   - Không báo "đặt lịch thành công": lịch chỉ chính thức khi Thầy nhắn xác nhận. */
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
      if (cho && ngay.value && con(ngay.value) === 0) return baoLoi('Ngày này đã đủ khách. Xin chọn giúp ngày khác.', ngay), false;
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
        <li>Bấm nút <b>Mở Zalo</b> bên dưới. Vào khung chat với tôi (${CH.so_hien_thi}).</li>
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

  /* ---------- Đăng nhập một lần, lần sau tự điền sẵn (22/12/2026) ----------
     Tài khoản dùng chung /api/thuc-hanh/ (cookie 60 ngày, tự gia hạn). Máy chủ: worker/dat-lich.js.
     Máy chủ không trả lời thì khách vẫn đặt được như trước: chép nội dung và gửi qua Zalo. */
  const API = '/api/thuc-hanh/';
  const goi = (duong, than) => fetch(API + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', cache: 'no-store',
    headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async (r) => {
      const d = await r.json().catch(() => null);
      if (r.ok && d) return d;
      const e = new Error((d && d.loi) || 'Mạng đang chập chờn, xin thử lại.'); e.tt = d ? r.status : 0; e.d = d || {}; throw e;
    });
  const esc = (v) => String(v ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const O_CHU = ['ho_ten', 'dien_thoai', 'sinh_ngay', 'sinh_thang', 'sinh_nam', 'dia_chi', 'mo_ta', 'chan_doan', 'noi_dieu_tri', 'pp_dieu_tri', 'thuoc', 'bo_sung', 'ky_vong'];
  const O_MOT = ['gioi_tinh', 'hinh_thuc', 'bao_lau', 'dung_thuoc'], O_NHIEU = ['nhu_cau', 'phuong_phap'];
  const hopTK = f.querySelector('[data-dl-tk]'), hopNho = f.querySelector('[data-dl-nho]'), oMK = f.querySelector('[data-dl-mk]');
  const nho = f.elements.nho;
  let khach = null, maDon = crypto.randomUUID ? crypto.randomUUID() : '', daGui = false;
  if (!maDon) { const b = crypto.getRandomValues(new Uint8Array(16)); b[6] = b[6] & 15 | 64; b[8] = b[8] & 63 | 128; maDon = [...b].map((x, i) => ([4, 6, 8, 10].includes(i) ? '-' : '') + x.toString(16).padStart(2, '0')).join(''); }

  const layHoSo = () => {
    const d = {};
    O_CHU.forEach((k) => { if (g(k)) d[k] = g(k); });
    if (chon('dung_thuoc') !== 'Có') delete d.thuoc;
    O_MOT.forEach((k) => { if (chon(k)) d[k] = chon(k); });
    O_NHIEU.forEach((k) => { const v = [...f.querySelectorAll(`[name="${k}"]:checked`)].map((i) => i.value); if (v.length) d[k] = v; });
    return d;
  };
  /* Chỉ điền ô khách chưa ghi gì */
  const dien = (d) => {
    O_CHU.forEach((k) => { if (d[k] && f.elements[k] && !g(k)) f.elements[k].value = d[k]; });
    [...O_MOT, ...O_NHIEU].forEach((k) => {
      if (!d[k] || chon(k)) return;
      const v = [].concat(d[k]);
      f.querySelectorAll(`[name="${k}"]`).forEach((i) => { if (v.includes(i.value)) { i.checked = true; i.dispatchEvent(new Event('change', { bubbles: true })); } });
    });
  };
  const TT_DON = { moi: 'chờ xác nhận', xac_nhan: 'đã xác nhận' };
  const veTK = () => {
    const vao = !!(khach && khach.dang_nhap);
    hopTK.hidden = false;
    oMK.hidden = vao || !nho.checked;
    if (!vao) {
      hopTK.innerHTML = `<details><summary>Bạn đã từng đặt lịch? Đăng nhập để khỏi điền lại</summary>
        <div class="dl-hai"><label class="dl-o"><span class="dl-o__nhan">Số điện thoại</span><input data-tk-ten autocomplete="username" inputmode="tel" maxlength="80"></label>
        <label class="dl-o"><span class="dl-o__nhan">Mật khẩu</span><input data-tk-mk type="password" autocomplete="current-password" maxlength="200"></label></div>
        <button type="button" class="nut" data-tk-vao>Đăng nhập</button><p class="dl-tk__bao" data-tk-bao role="alert"></p>
        <p>Lần đầu đặt lịch thì bạn cứ điền bên dưới, không cần tài khoản. Quên mật khẩu, bạn vẫn đặt lịch bình thường hoặc <a href="/thuc-hanh/so-tay/#tai-khoan">đặt lại bằng mã khôi phục</a>.</p></details>`;
      const bao = hopTK.querySelector('[data-tk-bao]'), nut = hopTK.querySelector('[data-tk-vao]');
      const vaoTK = () => {
        const t = hopTK.querySelector('[data-tk-ten]').value.trim(), mk = hopTK.querySelector('[data-tk-mk]').value;
        if (!t || !mk) { bao.textContent = 'Xin ghi số điện thoại và mật khẩu.'; return; }
        nut.disabled = true; bao.textContent = '';
        goi('dang-nhap', { ten_dang_nhap: tenTK(t), mat_khau: mk }).then(() => taiKhach()).catch((e) => { bao.textContent = e.message; }).finally(() => { nut.disabled = false; });
      };
      nut.addEventListener('click', vaoTK);
      hopTK.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); e.stopPropagation(); vaoTK(); } });
      return;
    }
    const ten = (khach.ho_so && khach.ho_so.ho_ten) || khach.ten || khach.ten_dang_nhap;
    hopTK.innerHTML = `<p>Chào <b>${esc(ten)}</b>. ${khach.ho_so ? 'Tên và tình trạng sức khỏe lần trước đã được điền sẵn. Có gì thay đổi thì bạn sửa lại.' : 'Bạn đang đăng nhập.'}</p>
      ${khach.don.length ? `<ul class="dl-tk__don">${khach.don.map((d) => `<li>Lịch hẹn ${esc(d.ngay ? ngayVN(d.ngay) : 'chưa chọn ngày')}${d.khung_gio ? `, ${esc(d.khung_gio)}` : ''}: <b>${TT_DON[d.trang_thai]}</b> <button type="button" class="dl-lk" data-tk-huy="${esc(d.id)}">Hủy lịch này</button></li>`).join('')}</ul>` : ''}
      <div class="dl-tk__nut">${khach.ho_so ? '<button type="button" class="dl-lk" data-tk-ngay>Chọn ngày giờ luôn</button>' : ''}<button type="button" class="dl-lk" data-tk-ra>Đăng xuất</button>${khach.ho_so ? '<button type="button" class="dl-lk" data-tk-xoa>Xóa thông tin đã nhớ</button>' : ''}</div><p class="dl-tk__bao" data-tk-bao role="alert"></p>`;
    const bao = (e) => { hopTK.querySelector('[data-tk-bao]').textContent = e.message; };
    const gan = (s, fn) => hopTK.querySelectorAll(s).forEach((b) => b.addEventListener('click', () => fn(b)));
    /* Việc khó lấy lại thì bấm hai lần */
    const haiLan = (b, fn) => { if (b.dataset.chac) return fn(); b.dataset.chac = '1'; const cu = b.textContent; b.textContent = 'Bấm lần nữa để chắc chắn'; setTimeout(() => { delete b.dataset.chac; b.textContent = cu; }, 5000); };
    gan('[data-tk-ngay]', () => den(2));
    gan('[data-tk-ra]', () => goi('dang-xuat', {}).then(() => { f.reset(); location.reload(); }).catch(bao));
    gan('[data-tk-xoa]', (b) => haiLan(b, () => goi('dat-lich/xoa-ho-so', {}).then(() => { f.reset(); nho.checked = false; return taiKhach(); }).catch(bao)));
    gan('[data-tk-huy]', (b) => haiLan(b, () => goi('dat-lich/huy', { id: b.dataset.tkHuy }).then(() => Promise.all([taiKhach(), taiCho()])).catch(bao)));
  };
  const tenTK = (v) => (v.includes('@') ? v : soDT(v).replace(/^\+?84(?=\d{9}$)/, '0'));
  const taiKhach = () => goi('dat-lich/ho-so').then((d) => { khach = d; if (d.ho_so) { dien(d.ho_so); nho.checked = true; } hopNho.hidden = false; veTK(); if (nay === TONG) veXem(); });
  nho.addEventListener('change', () => { oMK.hidden = !nho.checked || !!(khach && khach.dang_nhap); });

  /* ---------- Ngày còn chỗ: mỗi ngày tối đa 3 khách ---------- */
  const dsNgay = f.querySelector('[data-dl-ngay-ds]'), baoNgay = f.querySelector('[data-dl-ngay-bao]');
  let cho = null;
  const con = (n) => (cho ? Math.max(0, cho.toi_da - (cho.da_dat[n] || 0)) : null);
  const veNgay = () => {
    if (!cho) return;
    const v = ngay.value;
    dsNgay.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.ngay === v)));
    const c = v ? con(v) : null;
    baoNgay.textContent = !v ? '' : c === 0 ? `${ngayVN(v)} đã đủ ${cho.toi_da} khách. Xin chọn giúp ngày khác.` : `${ngayVN(v)} còn ${c} chỗ.`;
  };
  const taiCho = () => goi('dat-lich/cho').then((d) => {
    cho = d; ngay.min = d.tu; ngay.max = d.den;
    const [y, m, dd] = d.tu.split('-').map(Number);
    dsNgay.replaceChildren(...Array.from({ length: 10 }, (_, i) => {
      const t = new Date(Date.UTC(y, m - 1, dd + i)), n = t.toISOString().slice(0, 10), c = con(n), b = document.createElement('button');
      b.type = 'button'; b.dataset.ngay = n; b.disabled = c === 0;
      b.innerHTML = `<span>${n === d.hom_nay ? 'Hôm nay' : thu[t.getUTCDay()]}</span><b>${n.slice(8)}/${n.slice(5, 7)}</b><small>${c === 0 ? 'Đã kín' : `Còn ${c} chỗ`}</small>`;
      b.addEventListener('click', () => { ngay.value = ngay.value === n ? '' : n; baoLoi(''); veNgay(); });
      return b;
    }));
    dsNgay.hidden = false; veNgay();
  });
  ngay.addEventListener('change', veNgay);
  taiKhach().catch(() => {}); taiCho().catch(() => {});

  let maKhoiPhuc = '';
  const tinNgan = (d) => `Chào Thầy Nhơn, tôi là ${g('ho_ten')}. Tôi vừa đặt lịch trên web, mã ${d.ma}, ${d.ngay ? ngayVN(d.ngay) : 'chưa chọn ngày'}${d.khung_gio ? `, ${d.khung_gio}` : ''}. Nhờ Thầy xác nhận giúp.`;
  const xongDon = (d, ma, ghi) => {
    sau.innerHTML = `
      <p class="dl-sau__dau">Đơn đặt lịch đã được lưu. Mã đơn: ${esc(d.ma)}</p>
      <p>${d.ngay ? `${esc(ngayVN(d.ngay))}${d.khung_gio ? `, ${esc(d.khung_gio)}` : ''}. ` : ''}Lịch hẹn <b>chưa chính thức</b> cho tới khi tôi nhắn hoặc gọi lại xác nhận.</p>
      ${ma ? `<p><b>Tài khoản của bạn đã có.</b> Tên đăng nhập là số điện thoại. Xin chụp màn hình giữ lại mã khôi phục, dùng khi quên mật khẩu:<span class="dl-sau__ma">${esc(ma)}</span></p>` : ''}
      ${ghi ? `<p>${esc(ghi)}</p>` : ''}
      <p>Để được xác nhận sớm, bạn nhắn tôi một câu qua Zalo. Bấm nút dưới, câu nhắn được chép sẵn, bạn dán vào khung chat rồi bấm Gửi.</p>
      <div class="dl-sau__nut"><a class="nut dl-gui dl-gui--nho" href="${CH.zalo}" target="_blank" rel="noopener" data-dl-bao><span class="dl-zalo" aria-hidden="true">Zalo</span>Chép câu nhắn và mở Zalo</a></div>`;
    sau.hidden = false;
    sau.querySelector('[data-dl-bao]').addEventListener('click', () => { chep(tinNgan(d)); });
    sau.focus({ preventScroll: true }); sau.scrollIntoView({ block: 'center', behavior: 'smooth' });
  };

  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (daGui) return;
    if (nay !== TONG) { if (kiemBuoc(nay)) den(nay + 1); return; }
    for (let i = 1; i < TONG; i++) if (!kiemBuoc(i)) { const t = loi.textContent; den(i); return baoLoi(t); }
    const dy = f.elements.dong_y;
    if (!dy.checked) return baoLoi('Xin đánh dấu ô đồng ý trước khi gửi.', dy);
    const vao = !!(khach && khach.dang_nhap), mk = f.elements.mat_khau_moi;
    if (nho.checked && !vao && mk.value.length < 8) return baoLoi('Mật khẩu cần ít nhất 8 ký tự. Không muốn tạo thì bạn bỏ dấu ở ô "Nhớ thông tin".', mk);
    baoLoi('');
    const nut = f.querySelector('.dl-gui[type=submit]'); nut.disabled = true;
    try {
      let ma = '';
      if (nho.checked && !vao) {
        const tk = { ten_dang_nhap: tenTK(g('dien_thoai')), mat_khau: mk.value };
        try { ma = (await goi('dang-ky', { ...tk, ten_hien_thi: g('ho_ten'), dong_y: true })).ma_khoi_phuc; }
        catch (x) {
          if (x.tt !== 409) throw x;
          /* Số này đã có tài khoản: đúng mật khẩu thì vào luôn */
          try { await goi('dang-nhap', tk); } catch (x2) { x2.message = x2.tt === 401 ? 'Số điện thoại này đã có tài khoản, mật khẩu chưa đúng. Bạn ghi lại mật khẩu cũ, hoặc bỏ dấu ở ô "Nhớ thông tin" để đặt lịch luôn.' : x2.message; throw x2; }
        }
        khach = { dang_nhap: true, ten: g('ho_ten'), don: [], ho_so: null };
        mk.value = '';
        if (ma) maKhoiPhuc = ma;
      }
      const d = await goi('dat-lich/gui', { id: maDon, dong_y: true, nho: nho.checked, website: f.elements.website.value, ngay: g('ngay'), khung_gio: chon('khung_gio'), ho_so: layHoSo() });
      daGui = true; nut.hidden = true; f.querySelector('.dl-dieu-huong').hidden = true;
      xongDon(d.don, maKhoiPhuc, d.da_nho ? 'Lần sau bạn mở trang này trên máy này là thông tin đã điền sẵn.' : '');
      taiKhach().catch(() => {}); taiCho().catch(() => {});
    } catch (x) {
      nut.disabled = false;
      if (x.d && x.d.het_cho) { await taiCho().catch(() => {}); den(2); baoLoi(x.message, ngay); return; }
      if (x.tt && x.tt < 500) { veTK(); return baoLoi(x.message); }
      /* Máy chủ không trả lời: quay về cách cũ, chép cả nội dung để gửi Zalo */
      baoLoi('Web chưa lưu được đơn lúc này. Bạn gửi giúp qua Zalo theo ba bước dưới đây, hoặc bấm gửi lại sau.');
      chep(noiDung()).then((ok) => huongDan(ok));
    }
  });
  den(1, false);
})();
