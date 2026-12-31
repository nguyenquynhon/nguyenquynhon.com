/* Trang sự kiện /su-kien/<slug>/ (30/12/2026): đếm ngược, tự đổi trước / trong / sau, đơn xác nhận, chia sẻ. */
(() => {
  const o = document.querySelector('[data-su-kien]'); if (!o) return;
  const BD = Date.parse(o.dataset.batDau), KT = Date.parse(o.dataset.ketThuc), HAN = Date.parse(o.dataset.han + 'T23:59:59+07:00');
  const $ = (s) => o.querySelector(s), $$ = (s) => o.querySelectorAll(s);
  const don = $('[data-sk-don]'), het = $('[data-sk-het]');
  const so = Object.fromEntries([...$$('[data-sk-so]')].map((x) => [x.dataset.skSo, x]));
  let cu = '';
  // Tiến trình theo giờ Việt Nam: data-lich = "07:30|09:00|tên;…"
  const LICH = (o.dataset.lich || '').split(';').filter(Boolean).map((x) => { const [a, b, ten] = x.split('|'), luc = (g) => Date.parse(o.dataset.batDau.slice(0, 11) + g + ':00+07:00'); return { tu: luc(a), den: luc(b), gio: a, ten }; });
  let phanCu = -2;
  const tien = (nay) => {
    const i = LICH.findIndex((x) => nay >= x.tu && nay < x.den), pt = Math.min(100, Math.max(0, Math.floor((nay - BD) / (KT - BD) * 100)));
    $$('[data-tt-so]').forEach((x) => { x.textContent = pt + '%'; });
    $$('[data-tt-vach]').forEach((x) => { x.setAttribute('aria-valuenow', pt); x.firstElementChild.style.width = pt + '%'; });
    if (i === phanCu) return;
    phanCu = i;
    $$('[data-tt-nay]').forEach((x) => { x.textContent = LICH[i] ? LICH[i].ten : ''; });
    $$('[data-tt-ke]').forEach((x) => { const k = LICH[i + 1]; x.textContent = i < 0 ? '' : k ? `Tiếp theo, ${k.gio}: ${k.ten}` : 'Phần cuối của buổi lễ'; });
    $$('[data-tt-phan]').forEach((x, n) => {
      const xong = nay >= LICH[n].den, dang = n === i, t = x.querySelector('[data-tt-nhan]');
      const gio = $$('.skn-lt__chon label')[n]; if (gio) gio.classList.toggle('xong', xong);
      x.classList.toggle('dang', dang); t.hidden = !xong && !dang; t.classList.toggle('dang', dang); t.textContent = dang ? 'Đang diễn ra' : '✓ Đã xong';
    });
    const chon = $$('[name=skn-gio]')[i]; if (chon) chon.checked = true;  // điện thoại: mở sẵn phần đang diễn ra
  };
  let thuCu = null; try { thuCu = JSON.parse(localStorage.getItem('sk-thu-moi-' + o.dataset.ma)); } catch { /* máy chặn lưu */ }
  const nhip = () => {
    const nay = Date.now(), khi = nay < BD ? 'truoc' : nay < KT ? 'trong' : 'sau', khoa = khi + (nay > HAN);
    if (khoa !== cu) {
      cu = khoa;
      if (nay > HAN) $$('[data-sk-cta]').forEach((x) => {  // hết hạn: nút thành lời báo; ai đã đăng ký trên máy này thì mở lại thư mời
        if (thuCu && thuCu.ten) { x.textContent = 'Mở thư mời của tôi'; if (!x.classList.contains('skb__nut')) x.dataset.khi = 'truoc trong'; }
        else { x.textContent = 'Đã hết hạn đăng ký'; x.removeAttribute('href'); x.classList.add('skn-khoa'); }
      });
      $$('[data-khi]').forEach((x) => { x.hidden = !x.dataset.khi.split(' ').includes(khi); });
      if (nay > HAN && don && don.isConnected) {
        don.hidden = true; don.querySelectorAll('input,select,textarea,button').forEach((x) => { x.disabled = true; });
        het.hidden = false; $$('[data-sk-con-han]').forEach((x) => { x.hidden = true; });
        const cb = $('#chuan-bi'); if (cb) $('.skn-chia').before(cb);  // lời báo đứng trên, phần chuẩn bị xuống dưới
        $('[data-sk-tieu]').textContent = khi === 'sau' ? 'Buổi lễ đã khép lại' : 'Đăng ký đã đóng';
        $('[data-sk-tieu]').previousElementSibling.textContent = khi === 'sau' ? 'Cảm ơn quý anh chị' : 'Hẹn gặp quý anh chị';
      }
    }
    if (khi === 'trong') tien(nay);
    if (khi === 'sau') $$('[data-tt-nhan]').forEach((x) => { x.hidden = true; }), $$('.skn-lt__chon .xong').forEach((x) => x.classList.remove('xong'));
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
  const tao = (the, lop, chu) => { const e = document.createElement(the); if (lop) e.className = lop; if (chu) e.textContent = chu; if (the === 'button') e.type = 'button'; return e; };
  const soThu = (x) => 'số ' + String(x).padStart(3, '0');
  if (daCo && daCo.ten) {
    const n = tao('div', 'skn-mo-lai'), hang = tao('div', 'skn-nut'), cho = tao('div'), mo = tao('button', 'nut vien', 'Mở lại thư mời'), sua = tao('button', 'nut vien', 'Sửa thông tin thiệp');
    n.append(tao('p', '', `Máy này đã đăng ký: ${daCo.ten}${daCo.so ? ', thư ' + soThu(daCo.so) : ''}.`));
    n.dataset.khi = 'truoc trong'; n.hidden = Date.now() >= KT;  // thư mời mở lại được tới hết buổi lễ
    sua.dataset.skConHan = ''; sua.hidden = Date.now() > HAN;  // hết hạn đăng ký thì cũng không sửa được nữa
    mo.addEventListener('click', () => moThu(cho, daCo)); sua.addEventListener('click', () => moSua({ ten: daCo.ten, dt: daCo.dt, so: daCo.so, don: daCo.don }));
    if (THU) hang.append(mo); hang.append(sua); n.append(hang, cho); ($('#chuan-bi') || don.closest('[data-khi]') || don).before(n);  // đặt lên đầu trang để người đã đăng ký thấy ngay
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

  const bao = $('.skn-bao'), nut = don.querySelector('[type=submit]'), hoi = $('[data-sk-hoi]'), oSua = $('[data-sk-sua]'), E = don.elements;
  const noi = (t, loi) => { bao.textContent = t; bao.classList.toggle('skn-bao--loi', !!loi); };
  // Sửa đơn đã gửi (Thầy 31/12/2026): giữ số thư cũ, không thêm đơn. dangSua = { du: đơn điền sẵn đủ trên máy này }
  let dangSua = null;
  function moSua({ ten = '', dt = '', so = 0, don: cu = null, giuO = false }) {
    if (!giuO) { don.reset(); if (tenTep) tenTep.textContent = 'Chưa chọn ảnh'; theoVai(); }
    dangSua = { du: !!cu }; hoi.hidden = true; noi('');
    oSua.hidden = false; E.cu_ten.value = ten; E.cu_dt.value = dt;
    for (const x of [E.cu_ten, E.cu_dt]) { x.required = true; x.closest('label').hidden = !!(ten && dt); }
    $('[data-sk-sua-loi]').textContent = (ten && dt ? `Đang sửa thư${so ? ' ' + soThu(so) : ''} của ${ten}. ` : 'Xin ghi đúng tên và số điện thoại đã đăng ký. ') + 'Số thư giữ nguyên.' + (cu ? '' : ' Bên dưới chỉ điền chỗ cần đổi, ô để trống thì giữ như cũ.');
    for (const x of [E.ho_ten, E.dien_thoai, ...don.querySelectorAll('[name=vai_tro]')]) x.required = !!cu;
    if (cu) {
      for (const [k, v] of Object.entries(cu)) if (E[k] && typeof v === 'string') E[k].value = v;
      don.querySelectorAll('[name=phan]').forEach((x) => { x.checked = (cu.phan || []).includes(x.value); });
      theoVai(); if (E.chung_tay) E.chung_tay.checked = !!cu.chung_tay;
    } else {
      if (!E.so_nguoi.querySelector('[value=""]')) E.so_nguoi.prepend(new Option('Giữ như cũ', ''));
      if (!giuO) { E.so_nguoi.value = ''; E.ho_ten.placeholder = 'Tên mới, nếu cần đổi'; E.dien_thoai.placeholder = 'Số mới, nếu cần đổi'; }
    }
    nut.textContent = 'Cập nhật và xuất lại thiệp';
    oSua.scrollIntoView({ block: 'start' }); if (!(ten && dt)) (ten ? E.cu_dt : E.cu_ten).focus({ preventScroll: true });
  }
  const moNut = $('[data-sk-mo-sua]');
  if (daCo && daCo.ten) moNut.textContent = 'Sửa thiệp của người khác';
  moNut.addEventListener('click', () => moSua({}));
  $('[data-sk-thoi-sua]').addEventListener('click', () => { don.reset(); location.replace(location.pathname); });
  if (location.hash === '#sua') { if (daCo && daCo.ten) moSua({ ten: daCo.ten, dt: daCo.dt, so: daCo.so, don: daCo.don }); else moSua({}); }

  // Chỉ trùng tên hoặc chỉ trùng số điện thoại: có thể là hai người, hỏi khách rồi mới cấp thiệp riêng
  const hoiLai = (ma, du) => {
    const cungTen = ma === 'trung_ten', roi = tao('button', 'nut', 'Sửa đơn đã đăng ký'), khac = tao('button', 'nut vien', 'Tôi là người khác');
    roi.addEventListener('click', () => moSua(cungTen ? { ten: du.ho_ten, giuO: true } : { dt: du.dien_thoai, giuO: true }));
    khac.addEventListener('click', () => { hoi.hidden = true; gui(true); });
    hoi.replaceChildren(tao('p', '', cungTen ? `Tên ${du.ho_ten} đã có trong danh sách. Quý anh chị đã đăng ký trước đó chưa?` : 'Số điện thoại này đã đăng ký với một tên khác. Quý anh chị đã đăng ký trước đó chưa?'), roi, khac);
    hoi.hidden = false; noi(''); hoi.scrollIntoView({ block: 'center' });
  };
  don.addEventListener('submit', (e) => { e.preventDefault(); gui(false); });
  async function gui(khacNguoi) {
    const du = Object.fromEntries(new FormData(don)), tep = E.anh && E.anh.files[0], sua = dangSua;
    delete du.anh;  // ảnh cá nhân ở lại trên máy khách
    if (/^\s*\d{1,3}\s*$/.test(du.don_vi)) du.don_vi = 'Khóa ' + du.don_vi.trim();  // chỉ gõ số thì hiểu là khóa học số mấy
    const { cu_ten, cu_dt } = du; delete du.cu_ten; delete du.cu_dt;
    du.dong_y = E.dong_y.checked;
    du.chung_tay = !!(E.chung_tay && E.chung_tay.checked);
    du.phan = [...don.querySelectorAll('[name=phan]:checked')].map((x) => x.value);
    if (!du.phan.length && !(sua && !sua.du)) return noi('Xin chọn ít nhất một hoạt động.', true);
    const goi = { ...du, khac_nguoi: khacNguoi, ...(sua ? { cu: { ho_ten: cu_ten, dien_thoai: cu_dt }, day_du: sua.du } : {}) };
    nut.disabled = true; hoi.hidden = true; noi('Đang gửi…');
    try {
      const r = await fetch('/api/cong-dong/dang-ky-su-kien', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(goi) });
      const d = await r.json().catch(() => ({}));
      if (r.status === 409 && d.ma) { nut.disabled = false; return hoiLai(d.ma, du); }
      if (d.ma === 'khong_khop') for (const x of [E.cu_ten, E.cu_dt]) x.closest('label').hidden = false;
      if (!r.ok || !d.ok || !d.ma) throw new Error(d.loi || '');  // chỉ báo thành công khi máy chủ đã lưu và trả mã đăng ký
      const thu = { ...d.thiep, so: d.so, dt: du.dien_thoai || cu_dt };
      if (!d.da_sua || (sua && sua.du)) { const { le, website, dong_y, ...nho } = du; thu.don = nho; }  // chỉ nhớ đơn khi biết đủ mọi ô, để lần sửa sau điền sẵn
      const x = tao('div', 'skn-xong'), m = tao('p', '', 'Mã đăng ký: '), nutSua = tao('button', 'nut vien', 'Sửa thông tin thiệp');
      x.tabIndex = -1; x.setAttribute('role', 'status'); m.append(tao('b', '', d.ma));
      x.append(tao('p', '', d.da_sua ? `Đã cập nhật thông tin. Thư mời mới ở ngay bên dưới, vẫn giữ ${soThu(d.so)}.` : don.dataset.camOn), m);
      const trongSua = $('.skn-mo-lai'), nhan = $('#chuan-bi'); don.parentNode.classList.add('skn-roi'); don.replaceWith(x); if (trongSua) trongSua.remove(); if (nhan) x.parentNode.append(nhan);  // phần chuẩn bị xuống dưới thư mời
      const o = tao('div'), hang = tao('div', 'skn-nut'); x.after(o, hang); moThu(o, thu, tep);
      let nho = false; try { localStorage.setItem(KHOA, JSON.stringify(thu)); nho = true; } catch { /* máy chặn lưu */ }
      if (nho) { nutSua.dataset.skConHan = ''; nutSua.addEventListener('click', () => { location.hash = 'sua'; location.reload(); }); hang.append(nutSua); }
      x.focus({ preventScroll: true }); x.scrollIntoView({ block: 'start' });
    } catch (err) {
      noi((err instanceof TypeError || !err.message ? 'Chưa gửi được, có thể do mạng. Xin thử lại.' : err.message) + ' Cần giúp, xin gọi 0915.472.315.', true);
      nut.disabled = false;
    }
  }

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
