/* Đức Nghiêm Trí · nguyenquynhon.com — các tương tác nhỏ của trang */

/* ===== CÀI ĐẶT: sửa ở đây ===== */
const CAI_DAT = {
  email: 'ducnghiemtri@gmail.com',
  zalo: '0915472315',
  // Khi có tài khoản Formspree (miễn phí), dán địa chỉ form vào đây, ví dụ 'https://formspree.io/f/abcdwxyz'.
  // Để trống: biểu mẫu sẽ mở ứng dụng email với nội dung đã điền sẵn.
  formEndpoint: '',
  // Địa chỉ Ứng dụng web Apps Script của bảng Google Sheet "Thành viên" (dạng https://script.google.com/macros/s/.../exec).
  // Có địa chỉ: đơn Đăng ký thành viên ghi thẳng vào bảng. Để trống: gửi qua email như các form khác.
  sheetDangKy: ''
};

/* Menu trên điện thoại */
const nutMenu = document.querySelector('.nut-menu');
const menu = document.querySelector('.menu');
if (nutMenu && menu) {
  nutMenu.addEventListener('click', () => {
    const mo = menu.classList.toggle('mo-ra');
    nutMenu.setAttribute('aria-expanded', mo);
    document.body.classList.toggle('menu-dang-mo', mo);
  });
}

/* Hiện dần khi cuộn tới */
const quanSat = new IntersectionObserver((ds) => {
  ds.forEach((m) => { if (m.isIntersecting) { m.target.classList.add('da-hien'); quanSat.unobserve(m.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.hien-dan').forEach((el) => quanSat.observe(el));

/* Âm thanh riêng (Thầy dặn 06/12/2026): khi thở hay nghe Audio Postcard của pháp, nhạc nền trang tạm dừng
   để chuyển sang nhạc riêng; xong thì nhạc nền phát lại nếu trước đó đang phát. Gọi: amRieng('tho') / amRieng(null). */
const amRieng = (loai) => document.dispatchEvent(new CustomEvent('am-rieng', { detail: { loai } }));

/* Vòng thở: hít vào 4 giây, thở ra 6 giây, 6 nhịp = 1 phút */
function chayVongTho(khung) {
  const vong = khung.querySelector('.vong-tho');
  const loi = khung.querySelector('.loi-tho');
  const dem = khung.querySelector('.dem');
  const nut = khung.querySelector('[data-bat-dau]');
  let nhip = 0, hen = [], dangTho = false;
  /* Hoa thở: hoa đứng yên, ánh sáng thở. --p từ 0.12 (tối dịu) tới 1 (sáng bừng). Đường sin liền mạch suốt cả pha hít 4 giây và thở 6 giây:
     bắt đầu và kết thúc mỗi pha đều chậm lại, đổi chiều không giật. Thở ra lan sóng mờ như mặt hồ. */
  const NGHI = 0.12;
  let pha = null, t0 = 0, raf = 0, pNay = NGHI, pDau = NGHI;
  const datP = (p) => { pNay = p; vong.style.setProperty('--p', p.toFixed(4)); };
  const em = (k) => 0.5 - 0.5 * Math.cos(Math.PI * Math.min(Math.max(k, 0), 1));
  const ve = (bay) => {
    if (!pha) { raf = 0; return; }
    const t = (bay - t0) / 1000;
    datP(pha === 'hit' ? pDau + (1 - pDau) * em(t / 4) : pDau + (NGHI - pDau) * em(t / 6));
    raf = requestAnimationFrame(ve);
  };
  const vaoPha = (ten) => {
    pha = ten; t0 = performance.now(); pDau = pNay;
    if (!raf) raf = requestAnimationFrame(ve);
  };
  const nghi = () => { pha = null; if (raf) cancelAnimationFrame(raf); raf = 0; datP(NGHI); };
  const xoaHen = () => { hen.forEach(clearTimeout); hen = []; vong.classList.remove('hit', 'tha'); nghi(); };
  const dung = () => { xoaHen(); if (dangTho) { dangTho = false; amRieng(null); } };
  const motNhip = () => {
    if (nhip >= 6) {
      vong.classList.remove('hit', 'tha'); nghi();
      dangTho = false; amRieng(null);
      loi.textContent = 'Cảm ơn bạn đã dừng lại.';
      dem.textContent = 'Mang nhịp thở này theo bạn vào phần còn lại của ngày.';
      if (nut) { nut.textContent = 'Thở thêm một phút'; nut.hidden = false; }
      const tiep = khung.querySelector('[data-tiep-soi]'); if (tiep) tiep.hidden = false;
      return;
    }
    nhip++;
    dem.textContent = `Nhịp ${nhip} / 6`;
    vong.classList.remove('tha'); vong.classList.add('hit'); loi.textContent = 'Hít vào…'; vaoPha('hit');
    hen.push(setTimeout(() => { vong.classList.remove('hit'); vong.classList.add('tha'); loi.textContent = 'Thở ra…'; vaoPha('tha'); }, 4000));
    hen.push(setTimeout(motNhip, 10000));
  };
  if (nut) nut.addEventListener('click', () => { const tiep = khung.querySelector('[data-tiep-soi]'); if (tiep) tiep.hidden = true; xoaHen(); nhip = 0; nut.hidden = true; dangTho = true; amRieng('tho'); motNhip(); });
  return dung;
}
document.querySelectorAll('[data-vong-tho]').forEach((k) => chayVongTho(k));

/* Hộp thoại "1 phút tĩnh tâm": video thở 1 phút (Thầy 14/12/2026 bỏ hoa sáng).
   Nhạc nền trang tự tạm dừng khi video phát (bắt sự kiện play ở khối Âm thanh nền). */
const hop = document.getElementById('hop-tho');
if (hop) {
  const vid = hop.querySelector('video');
  const tiepSoi = hop.querySelector('[data-tiep-soi]');
  document.querySelectorAll('[data-mo-tho]').forEach((n) => n.addEventListener('click', (e) => {
    e.preventDefault(); hop.classList.add('mo-ra');
    if (tiepSoi) tiepSoi.hidden = true;
    if (vid) { try { vid.currentTime = 0; } catch {} const p = vid.play(); if (p && p.catch) p.catch(() => {}); }
  }));
  if (vid && tiepSoi) vid.addEventListener('ended', () => { tiepSoi.hidden = false; });
  const dong = () => { if (vid) vid.pause(); hop.classList.remove('mo-ra'); };
  hop.querySelector('.dong').addEventListener('click', dong);
  /* "Tiếp tục: Tự soi tâm": đang ở trang Đèn Minh Tâm thì chỉ đóng hộp và cuộn tới thẻ */
  if (tiepSoi) tiepSoi.addEventListener('click', (e) => {
    if (document.getElementById('tu-soi-tam')) { e.preventDefault(); dong(); document.getElementById('tu-soi-tam').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && hop.classList.contains('mo-ra')) dong(); });
}

/* Tự soi tâm: 5 thẻ câu hỏi + lời nhắn cuối, hiện lần lượt. Không lưu gì, không nhập liệu. */
document.querySelectorAll('[data-tu-soi]').forEach((k) => {
  const the = [...k.querySelectorAll('.tsm__the')];
  const dieu = k.querySelector('.tsm__dieu');
  const lui = k.querySelector('[data-tsm-lui]');
  const toi = k.querySelector('[data-tsm-toi]');
  const cham = [...k.querySelectorAll('[data-tsm-di]')];
  const lai = k.querySelector('[data-tsm-lai]');
  const cuoi = the.length - 1;
  let nay = 0;
  k.classList.add('tsm--js'); dieu.hidden = false; if (lai) lai.hidden = false;
  const den = (i, cuon) => {
    nay = Math.max(0, Math.min(cuoi, i));
    the.forEach((t, j) => { t.classList.toggle('dang', j === nay); t.setAttribute('aria-hidden', j === nay ? 'false' : 'true'); });
    cham.forEach((c, j) => { c.classList.toggle('dang', j === nay); c.classList.toggle('qua', j < nay); c.setAttribute('aria-current', j === nay ? 'step' : 'false'); });
    lui.disabled = nay === 0;
    toi.classList.toggle('an', nay === cuoi); toi.tabIndex = nay === cuoi ? -1 : 0;
    toi.textContent = nay === cuoi - 1 ? 'Lời nhắn cuối' : 'Câu tiếp';
    if (cuon) k.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  };
  toi.addEventListener('click', () => den(nay + 1));
  lui.addEventListener('click', () => den(nay - 1));
  cham.forEach((c) => c.addEventListener('click', () => den(+c.dataset.tsmDi)));
  if (lai) lai.addEventListener('click', () => { den(0, true); toi.focus(); });
  k.addEventListener('keydown', (e) => {
    if (e.target.closest('input,textarea')) return;
    if (e.key === 'ArrowRight') { den(nay + 1); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { den(nay - 1); e.preventDefault(); }
  });
  /* Vuốt ngang trên điện thoại */
  let x0 = null;
  k.querySelector('.tsm__ds').addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  k.querySelector('.tsm__ds').addEventListener('touchend', (e) => {
    if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(d) > 50) den(nay + (d < 0 ? 1 : -1));
  });
  den(0);
});

/* Biểu mẫu đăng ký */
document.querySelectorAll('form[data-dang-ky]').forEach((f) => {
  const bao = f.querySelector('.thong-bao');
  const noiDung = () => {
    const nhom = new Map();
    for (const [k, v] of new FormData(f).entries()) if (v) nhom.set(k, nhom.has(k) ? `${nhom.get(k)}, ${v}` : v);
    return [...nhom].map(([k, v]) => `${k}: ${v}`).join('\n');
  };
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!f.reportValidity()) return;
    const tieuDe = f.dataset.dangKy;
    if (f.dataset.gui === 'sheet' && CAI_DAT.sheetDangKy) {
      const nut = f.querySelector('[type=submit]');
      try {
        nut.disabled = true;
        const du = new URLSearchParams();
        for (const [k, v] of new FormData(f).entries()) du.has(k) ? du.set(k, `${du.get(k)}, ${v}`) : du.append(k, v);
        await fetch(CAI_DAT.sheetDangKy, { method: 'POST', mode: 'no-cors', body: du });
        bao.textContent = 'Cảm ơn bạn đã đăng ký. Quý Nhơn sẽ nhắn Zalo cho bạn trong vài ngày tới.';
        bao.classList.add('hien'); f.reset(); f.querySelectorAll('[data-it-nhat-mot] input')[0]?.dispatchEvent(new Event('change'));
        return;
      } catch { /* lỗi mạng: chuyển sang email */ } finally { nut.disabled = false; }
    }
    if (CAI_DAT.formEndpoint) {
      try {
        const r = await fetch(CAI_DAT.formEndpoint, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } });
        if (!r.ok) throw new Error();
        bao.textContent = 'Đã nhận thông tin của bạn. Quý Nhơn sẽ liên hệ lại sớm.';
        bao.classList.add('hien'); f.reset(); return;
      } catch { /* lỗi mạng: chuyển sang email */ }
    }
    location.href = `mailto:${CAI_DAT.email}?subject=${encodeURIComponent(tieuDe)}&body=${encodeURIComponent(noiDung())}`;
    bao.textContent = 'Ứng dụng email của bạn vừa mở với nội dung đã điền sẵn, bạn chỉ cần bấm Gửi. Hoặc nhắn Zalo 0915.472.315.';
    bao.classList.add('hien');
  });
  const nutZalo = f.querySelector('[data-gui-zalo]');
  if (nutZalo) nutZalo.addEventListener('click', async () => {
    if (!f.reportValidity()) return;
    try { await navigator.clipboard.writeText(`${f.dataset.dangKy}\n${noiDung()}`); } catch {}
    bao.textContent = 'Nội dung đã được chép. Zalo đang mở, bạn dán vào khung chat và gửi nhé.';
    bao.classList.add('hien');
    window.open(`https://zalo.me/${CAI_DAT.zalo}`, '_blank', 'noopener');
  });
});

/* Đăng ký học (22/12/2026): gửi thẳng về trang quản trị, không cần mở email */
document.querySelectorAll('form[data-dang-ky-hoc]').forEach((f) => {
  const bao = f.querySelector('.thong-bao'), nut = f.querySelector('[type=submit]');
  const noi = (t, loi) => { bao.textContent = t; bao.classList.add('hien'); bao.classList.toggle('thong-bao--loi', !!loi); };
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!f.reportValidity()) return;
    const du = Object.fromEntries(new FormData(f)); du.dong_y = f.elements.dong_y.checked;
    nut.disabled = true; noi('Đang gửi…');
    try {
      const r = await fetch('/api/cong-dong/dang-ky-hoc', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(du) });
      const d = await r.json().catch(() => ({}));
      if (!r.ok || !d.ok) throw new Error(d.loi || '');
      const xong = document.createElement('div');
      xong.className = 'dk-xong'; xong.tabIndex = -1; xong.setAttribute('role', 'status');
      xong.innerHTML = `<b>Tôi đã nhận được đăng ký của bạn.</b>Tôi sẽ liên hệ lại qua số điện thoại bạn để lại. Muốn trao đổi sớm hơn, bạn nhắn Zalo cho tôi.
        <div class="nhom-nut"><a class="nut" href="https://zalo.me/${CAI_DAT.zalo}" target="_blank" rel="noopener">Nhắn Zalo</a></div>`;
      f.replaceChildren(xong); xong.focus({ preventScroll: true }); xong.scrollIntoView({ block: 'center' });
    } catch (err) {
      noi((err instanceof TypeError || !err.message ? 'Chưa gửi được, có thể do mạng.' : err.message) + ' Bạn thử lại, hoặc gọi, nhắn Zalo 0915.472.315.', true);
      nut.disabled = false;
    }
  });
});

/* Thẻ sự kiện ở trang chủ: tự ẩn khi sự kiện kết thúc */
document.querySelectorAll('[data-het]').forEach((o) => { if (Date.now() >= Date.parse(o.dataset.het)) o.remove(); });

/* Năm ở chân trang */
document.querySelectorAll('[data-nam]').forEach((el) => { el.textContent = new Date().getFullYear(); });

/* Đom đóm: những đốm sáng vàng trôi chậm trên nền đêm */
document.querySelectorAll('canvas.dom-dom').forEach((cv) => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const ctx = cv.getContext('2d');
  let W = 0, H = 0, dots = [];
  const doCo = () => {
    const r = devicePixelRatio || 1;
    W = cv.clientWidth; H = cv.clientHeight;
    cv.width = W * r; cv.height = H * r; ctx.setTransform(r, 0, 0, r, 0, 0);
    dots = Array.from({ length: Math.round(W * H / 26000) + 12 }, () => ({
      x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.6 + .5,
      vx: (Math.random() - .5) * .18, vy: -Math.random() * .22 - .04, p: Math.random() * 6.28
    }));
  };
  const ve = (t) => {
    if (window.__dungDomDom) { requestAnimationFrame(ve); return; }
    ctx.clearRect(0, 0, W, H);
    for (const d of dots) {
      d.x += d.vx; d.y += d.vy;
      if (d.y < -10) { d.y = H + 10; d.x = Math.random() * W; }
      if (d.x < -10) d.x = W + 10; if (d.x > W + 10) d.x = -10;
      const a = .35 + .45 * Math.sin(t / 900 + d.p);
      ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 3, 0, 6.29);
      ctx.fillStyle = `rgba(243,211,134,${a * .12})`; ctx.fill();
      ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 6.29);
      ctx.fillStyle = `rgba(255,241,193,${a})`; ctx.fill();
    }
    requestAnimationFrame(ve);
  };
  const theoDoi = new ResizeObserver(doCo); theoDoi.observe(cv);
  doCo(); requestAnimationFrame(ve);
});

/* ===== Lời nhắn nhỏ ở cuối màn hình ===== */
const loiNhan = document.querySelector('.loi-nhan');
let henNhan;
function nhan(chu) {
  if (!loiNhan) return;
  loiNhan.textContent = chu; loiNhan.classList.add('hien');
  clearTimeout(henNhan); henNhan = setTimeout(() => loiNhan.classList.remove('hien'), 3800);
}

/* ===== Thắp đèn tâm: giữ 4 giây (một hơi thở vào) ===== */
{
  const vung = document.getElementById('thap-den');
  if (vung && vung.querySelector('[data-thap-den]')) { /* trang Đèn Minh Tâm cũng có #thap-den (bài viết), không có nút thắp */
    const nut = vung.querySelector('[data-thap-den]');
    const vong = vung.querySelector('.tien-do');
    const mt = vung.querySelector('.mat-troi');
    const DAI = parseFloat(vong.getAttribute('stroke-dasharray')) || 87.97, THOI_GIAN = 4000;
    const chuNut = nut.innerHTML;
    let batDau = 0, khung = 0;
    const thap = () => {
      vung.classList.remove('dang-giu'); vung.classList.add('da-thap');
      try { sessionStorage.setItem('da-thap-den', '1'); } catch {}
    };
    const chay = (t) => {
      const p = Math.min(1, (t - batDau) / THOI_GIAN);
      vong.style.strokeDashoffset = DAI * (1 - p);
      mt.style.opacity = .35 + .65 * p;
      mt.style.transform = `scale(${1 + .25 * p})`;
      if (p < 1) khung = requestAnimationFrame(chay); else thap();
    };
    const giu = (e) => {
      if (vung.classList.contains('da-thap')) return;
      e.preventDefault();
      try { if (e.pointerId !== undefined) nut.setPointerCapture(e.pointerId); } catch {}
      vung.classList.add('dang-giu'); nut.textContent = 'Hít vào… giữ nhẹ…';
      batDau = performance.now(); khung = requestAnimationFrame(chay);
    };
    const tha = () => {
      if (vung.classList.contains('da-thap')) return;
      cancelAnimationFrame(khung); vung.classList.remove('dang-giu');
      vong.style.strokeDashoffset = DAI; mt.style.opacity = ''; mt.style.transform = '';
      nut.innerHTML = chuNut;
    };
    nut.addEventListener('pointerdown', giu);
    ['pointerup', 'pointerleave', 'pointercancel'].forEach((ev) => nut.addEventListener(ev, tha));
    nut.addEventListener('keydown', (e) => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) giu(e); });
    nut.addEventListener('keyup', (e) => { if (e.key === ' ' || e.key === 'Enter') tha(); });
    nut.addEventListener('contextmenu', (e) => e.preventDefault());
    let daThap = false;
    try { daThap = sessionStorage.getItem('da-thap-den') === '1'; } catch {}
    if (daThap || matchMedia('(prefers-reduced-motion: reduce)').matches) thap();
  }
}

/* ===== Hành trình lật trang ===== */
document.querySelectorAll('[data-sach]').forEach((sach) => {
  const trang = [...sach.querySelectorAll('.sach__trang')];
  const cham = [...sach.querySelectorAll('[data-den]')];
  let hien = 0;
  const den = (i) => {
    i = (i + trang.length) % trang.length;
    if (i === hien) return;
    const lui = i < hien;
    trang[hien].hidden = true;
    trang[i].hidden = false;
    trang[i].classList.toggle('lui', lui);
    trang[i].style.animation = 'none'; void trang[i].offsetWidth; trang[i].style.animation = '';
    cham.forEach((c, k) => c.setAttribute('aria-current', k === i));
    hien = i;
  };
  sach.querySelectorAll('[data-lat]').forEach((n) => n.addEventListener('click', () => den(hien + Number(n.dataset.lat))));
  cham.forEach((c) => c.addEventListener('click', () => den(Number(c.dataset.den))));
  sach.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') { e.preventDefault(); den(hien + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); den(hien - 1); }
  });
  let x0 = null;
  sach.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  sach.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) den(hien + (dx < 0 ? 1 : -1));
  });
});

/* ===== Bảng tin: mở một lần mỗi phiên ===== */
{
  const bt = document.getElementById('bang-tin');
  if (bt) {
    let daXem = false;
    try { daXem = sessionStorage.getItem('da-xem-bang-tin') === '1'; } catch {}
    const dong = () => { bt.hidden = true; try { sessionStorage.setItem('da-xem-bang-tin', '1'); } catch {} };
    bt.querySelector('.bang-tin__dong').addEventListener('click', dong);
    bt.addEventListener('click', (e) => { if (e.target === bt) dong(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !bt.hidden) dong(); });
    // Hiện sau khi khách đã thắp đèn hoặc sau 8 giây, để không che màn mở đầu
    const mo = () => { if (!daXem && bt.hidden) { bt.hidden = false; bt.querySelector('.bang-tin__dong').focus(); daXem = true; } };
    const vung = document.getElementById('thap-den');
    if (vung && !vung.classList.contains('da-thap')) {
      new MutationObserver((m, o) => { if (vung.classList.contains('da-thap')) { o.disconnect(); setTimeout(mo, 2600); } }).observe(vung, { attributes: true });
      setTimeout(mo, 8000);
    } else setTimeout(mo, document.getElementById('bia') ? 6000 : 1500);
  }
}

/* ===== Âm thanh nền (assets/am-thanh/nen.mp3) =====
   Lệnh tinh giản 13/12/2026: mặc định TẮT, không tự phát. Chỉ phát khi người xem bấm nút loa
   (ghi nhớ trong localStorage 'am-nen-bat'). Đã bật thì sang trang khác nhạc phát tiếp từ chỗ đang nghe. */
{
  const nuts = [...document.querySelectorAll('.nut-am')];
  const AM_TOI_DA = 0.28;
  const doc = (kho, k) => { try { return kho.getItem(k); } catch { return null; } };
  const ghi = (kho, k, v) => { try { kho.setItem(k, v); } catch {} };
  const daTat = () => doc(localStorage, 'am-nen-bat') !== '1';
  let am = null, dangCho = false;
  // Nhạc riêng: Thầy gửi file thì chép vào assets/am-thanh/ và ghi đường dẫn ở đây, ví dụ tho: '/assets/am-thanh/tho.mp3'.
  // Để trống: chỉ tạm dừng nhạc nền. 'nghe' (Audio Postcard, video) không chèn nhạc vì đã có giọng.
  const NHAC_RIENG = { tho: '', phap: '', nghe: '' };
  let rieng = null, dangRieng = false, truocDo = false;
  const hien = (bat) => nuts.forEach((n) => {
    n.setAttribute('aria-pressed', bat ? 'true' : 'false');
    n.setAttribute('aria-label', bat ? 'Tắt âm thanh nền' : 'Mở âm thanh nền');
  });
  const tao = () => {
    if (am || !nuts.length) return am;
    am = new Audio(nuts[0].dataset.am); am.loop = true; am.volume = 0; am.preload = 'auto';
    const t = parseFloat(doc(sessionStorage, 'am-nen-t') || '0');
    if (t > 0) am.addEventListener('loadedmetadata', () => { try { am.currentTime = t % (am.duration || 1e9); } catch {} }, { once: true });
    am.addEventListener('playing', () => hien(true));
    return am;
  };
  const tangDan = () => {
    const bd = performance.now();
    const b = (now) => { if (!am || am.paused) return; am.volume = Math.max(0, Math.min(AM_TOI_DA, AM_TOI_DA * (now - bd) / 3000)); if (am.volume < AM_TOI_DA) requestAnimationFrame(b); };
    requestAnimationFrame(b);
  };
  const phat = async () => { tao(); await am.play(); hien(true); tangDan(); };
  const SU_KIEN = ['pointerup', 'touchend', 'keydown', 'click'];
  const boCho = () => { dangCho = false; SU_KIEN.forEach((k) => removeEventListener(k, cho, true)); };
  function cho(e) {
    if (e.target.closest && e.target.closest('.nut-am')) return; // bấm nút loa thì nút tự lo
    if (daTat()) return boCho();
    if (dangRieng) return; // đang thở / nghe postcard: không bật nhạc nền
    phat().then(boCho).catch(() => {});
  }
  nuts.forEach((nut) => nut.addEventListener('click', async (e) => {
    e.stopPropagation();
    if ((am && !am.paused) || dangCho) { boCho(); if (am) am.pause(); hien(false); ghi(localStorage, 'am-nen-bat', '0'); return; }
    ghi(localStorage, 'am-nen-bat', '1'); boCho();
    try { await phat(); } catch { hien(false); nhan('Chưa mở được âm thanh, bạn chạm lại nút loa nhé.'); }
  }));
  addEventListener('pagehide', () => { if (am && !am.paused) ghi(sessionStorage, 'am-nen-t', String(am.currentTime)); });
  const dungRieng = () => { if (rieng) { rieng.pause(); rieng = null; } };
  document.addEventListener('am-rieng', (e) => {
    const loai = e.detail && e.detail.loai;
    if (loai) {
      if (!dangRieng) { truocDo = !!(am && !am.paused) || dangCho; dangRieng = true; }
      if (am && !am.paused) am.pause();
      dungRieng();
      const f = NHAC_RIENG[loai];
      if (f && !daTat()) { rieng = new Audio(f); rieng.loop = true; rieng.volume = AM_TOI_DA; rieng.play().catch(() => {}); }
    } else if (dangRieng) {
      dangRieng = false; dungRieng();
      if (truocDo && !daTat()) phat().catch(() => {});
    }
  });
  // Mọi audio/video khác trong trang (Audio Postcard của pháp…): phát thì nhạc nền dừng, dừng thì nhạc nền trở lại
  const laMedia = (t) => t !== am && t !== rieng && (t instanceof HTMLAudioElement || t instanceof HTMLVideoElement);
  document.addEventListener('play', (e) => { if (laMedia(e.target)) amRieng('nghe'); }, true);
  ['pause', 'ended'].forEach((k) => document.addEventListener(k, (e) => { if (laMedia(e.target) && !e.target.seeking) amRieng(null); }, true));
  if (nuts.length) {
    hien(!daTat());
    // Chỉ phát tiếp khi chính người xem đã bật nhạc và đang nghe dở từ trang trước (13/12/2026: không tự phát lần đầu).
    const choCham = () => { dangCho = true; SU_KIEN.forEach((k) => addEventListener(k, cho, true)); };
    if (!daTat() && parseFloat(doc(sessionStorage, 'am-nen-t') || '0') > 0) phat().catch(choCham);
  }
}

/* ===== Bản 2: các tương tác theo bố cục mới ===== */

/* Đầu trang có nền khi cuộn xuống */
{
  const dau = document.querySelector('.dau');
  if (dau && !dau.classList.contains('luon-nen')) {
    const kt = () => dau.classList.toggle('da-cuon', scrollY > 40);
    addEventListener('scroll', kt, { passive: true }); kt();
  }
}

/* Vòng sáu cánh: chạm một cánh để xem lời giới thiệu */
document.querySelectorAll('[data-banh-xe]').forEach((bx) => {
  const o = document.querySelector(bx.dataset.banhXe);
  const canh = [...bx.querySelectorAll('.canh')];
  const chon = (c) => {
    canh.forEach((k) => k.setAttribute('aria-pressed', k === c));
    if (!o) return;
    o.querySelector('h3').textContent = c.dataset.ten;
    o.querySelector('p').textContent = c.dataset.mota;
    const a = o.querySelector('a');
    a.href = c.dataset.link; a.textContent = c.dataset.nut;
    o.classList.remove('hien-lai'); void o.offsetWidth; o.classList.add('hien-lai');
  };
  canh.forEach((c) => {
    c.addEventListener('click', (e) => {
      if (c.getAttribute('aria-pressed') !== 'true') { e.preventDefault(); chon(c); }
    });
  });
  if (canh[0]) chon(canh[0]);
});

/* Số đếm dần khi cuộn tới */
{
  const dem = new IntersectionObserver((ds) => ds.forEach((m) => {
    if (!m.isIntersecting) return;
    dem.unobserve(m.target);
    const el = m.target, dich = +el.dataset.dem, duoi = el.dataset.duoi || '';
    const t0 = performance.now();
    const b = (t) => { const p = Math.min(1, (t - t0) / 1400); el.textContent = Math.round(dich * (1 - Math.pow(1 - p, 3))) + duoi; if (p < 1) requestAnimationFrame(b); };
    requestAnimationFrame(b);
  }), { threshold: .4 });
  document.querySelectorAll('[data-dem]').forEach((el) => dem.observe(el));
}

/* Nút tạm dừng chuyển động ở màn đầu */
document.querySelectorAll('[data-dung-chuyen-dong]').forEach((n) => n.addEventListener('click', () => {
  const dung = document.documentElement.classList.toggle('khong-chuyen-dong');
  window.__dungDomDom = dung;
  n.setAttribute('aria-pressed', dung);
  n.textContent = dung ? '▶' : 'II';
  n.setAttribute('aria-label', dung ? 'Tiếp tục chuyển động' : 'Tạm dừng chuyển động');
}));

/* ===== Tám nhánh Yoga ở màn đầu ===== */
{
  const vung = document.getElementById('thap-den');
  const ds = vung ? [...vung.querySelectorAll('.nhanh')] : [];
  if (ds.length) {
    const nut = [...vung.querySelectorAll('.tam-chi [data-chi]')];
    const mo = vung.querySelector('.tam-chi__mo');
    const chon = (i) => {
      ds.forEach((n, k) => n.classList.toggle('chon', k === i));
      nut.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
      mo.textContent = i < 0 ? mo.dataset.macDinh : `${i + 1}. ${nut[i].querySelector('b').textContent} · ${nut[i].querySelector('small').textContent}: ${nut[i].dataset.mo}`;
      mo.classList.remove('hien-lai'); void mo.offsetWidth; mo.classList.add('hien-lai');
    };
    nut.forEach((b, i) => b.addEventListener('click', () => chon(i)));
    ds.forEach((n, i) => {
      n.addEventListener('click', () => chon(i));
      n.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); chon(i); } });
    });
    // Khi giữ nút thắp đèn: tám nhánh sáng dần theo hơi thở
    const mt = vung.querySelector('.mat-troi');
    const capNhat = () => {
      const p = vung.classList.contains('da-thap') ? 1 : Math.min(1, Math.max(0, (parseFloat(mt.style.opacity) || .35) - .35) / .65);
      ds.forEach((n, k) => n.classList.toggle('sang', p >= (k + 1) / 8 - .001));
      requestAnimationFrame(capNhat);
    };
    requestAnimationFrame(capNhat);
  }
}

/* ===== Về nhà: đảo nhỏ 8 cánh cổng, kéo để xoay ===== */
{
  const san = document.querySelector('[data-dao]');
  const dl = document.getElementById('du-lieu-cong');
  if (san && dl) {
    const CONG = JSON.parse(dl.textContent);
    const svg = san.querySelector('.dao__svg');
    const lop = san.querySelector('.dao__ghim');
    const W = 1000, H = 660, CX = 500, CY = 392, S = 270, T = 44;
    let goc = 0.5, chonI = -1;
    const hep = matchMedia('(max-width:640px)');
    hep.addEventListener('change', () => ve());
    const NS = 'http://www.w3.org/2000/svg';
    const f = (n) => n.toFixed(1);
    // cụm lá cố định
    let hat = 7; const ngau = () => { hat = (hat * 9301 + 49297) % 233280; return hat / 233280; };
    const la = Array.from({ length: 70 }, (_, k) => {
      const lp = k < 34 ? 0 : k < 58 ? 1 : 2;
      const a = ngau() * 6.283, rr = Math.sqrt(ngau());
      return { x: Math.cos(a) * rr * (125 - lp * 25) + lp * 14, y: -185 + Math.sin(a) * rr * (58 - lp * 10) - lp * 8,
        r: [22, 16, 9][lp] + ngau() * [16, 12, 6][lp], c: [['#14322A', '#183A2E', '#1C4232'], ['#24503A', '#2C5D40', '#33664A'], ['#5F8F5A', '#7FA86A', '#A9C86E']][lp][Math.floor(ngau() * 3)] };
    });
    const tanLa = la.map((l) => `<circle cx="${f(l.x)}" cy="${f(l.y)}" r="${f(l.r)}" fill="${l.c}"/>`).join('');
    const ho = Array.from({ length: 28 }, (_, k) => { const a = k / 28 * 6.283; const r = .4 * (1 + .09 * Math.sin(3 * a) + .05 * Math.cos(5 * a)); return [.45 + Math.cos(a) * r, -.33 + Math.sin(a) * r]; });
    const senHo = [[.3, -.25], [.62, -.45], [.52, -.08], [.25, -.55], [.72, -.22]];
    const bui = [[.86, -.86], [-.88, -.86], [.88, .3], [-.9, .9], [.1, -.88]];

    const P = (x, z, y = 0) => {
      const c = Math.cos(goc), s = Math.sin(goc);
      const xr = x * c - z * s, zr = x * s + z * c;
      return { x: CX + xr * S, y: CY + zr * S * .5 - y, d: zr };
    };
    const da = (pts) => 'M' + pts.map((p) => `${f(p.x)},${f(p.y)}`).join(' L') + 'Z';

    const CAY = `<g filter="url(#dLa)">${tanLa}</g>`;
    const veCay = (p) => `<g transform="translate(${f(p.x)} ${f(p.y)})">
      <ellipse rx="70" ry="14" fill="#000" opacity=".3"/>
      <path d="M-20,2 C-40,8 -60,10 -78,18 M18,2 C40,8 58,12 74,20 M-6,4 C-10,12 -14,20 -22,28" stroke="#3A2414" stroke-width="7" stroke-linecap="round" fill="none"/>
      <path d="M-26,2 C-20,-40 -16,-90 -12,-140 C-30,-160 -55,-168 -80,-170 L-78,-178 C-50,-176 -26,-166 -10,-150 C-8,-172 -12,-196 -18,-216 L-8,-218 C2,-196 6,-172 4,-148 C20,-170 50,-182 84,-186 L86,-176 C56,-172 28,-158 14,-136 C16,-90 20,-40 30,2Z" fill="url(#dThan)"/>
      <path d="M8,-130 C10,-90 14,-40 22,0" stroke="#D9AE76" stroke-opacity=".35" stroke-width="2" fill="none"/>
      ${CAY}
      <circle cx="0" cy="-268" r="30" fill="url(#dHao)"/><circle cx="0" cy="-268" r="12" fill="url(#dMT)"/></g>`;
    const veNguoi = (p) => `<g transform="translate(${f(p.x)} ${f(p.y)})">
      <ellipse rx="46" ry="9" fill="#000" opacity=".3"/>
      <path d="M14,-108 A52,52 0 1,1 -14,-108" fill="none" stroke="#F4EDDF" stroke-opacity=".9" stroke-width="7" stroke-linecap="round" class="dao__vong"/>
      <g transform="translate(0 -4) scale(1.45) translate(-60 -95)"><defs><linearGradient id="dSen0" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#C98F98"/><stop offset="1" stop-color="#F3D3D6"/></linearGradient><linearGradient id="dSen1" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#C98F98"/><stop offset="1" stop-color="#F3D3D6"/></linearGradient><linearGradient id="dSen2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#B9707E"/><stop offset="1" stop-color="#EBB3BC"/></linearGradient><linearGradient id="dSen3" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#B9707E"/><stop offset="1" stop-color="#EBB3BC"/></linearGradient><linearGradient id="dSen4" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#A85567"/><stop offset="1" stop-color="#E393A1"/></linearGradient></defs><path d="M57.50,94.00 C50.14,96.42 39.10,93.03 32.77,86.77 C27.94,81.04 32.90,73.12 40.16,74.95 C48.56,77.89 56.45,86.33 57.50,94.00Z" fill="url(#dSen0)"/><path d="M62.50,94.00 C63.55,86.33 71.44,77.89 79.84,74.95 C87.10,73.12 92.06,81.04 87.23,86.77 C80.90,93.03 69.86,96.42 62.50,94.00Z" fill="url(#dSen1)"/><path d="M58.50,94.50 C50.27,92.66 41.41,83.16 38.47,73.59 C36.69,65.37 45.35,60.57 51.38,66.43 C57.94,74.00 61.30,86.55 58.50,94.50Z" fill="url(#dSen2)"/><path d="M61.50,94.50 C58.70,86.55 62.06,74.00 68.62,66.43 C74.65,60.57 83.31,65.37 81.53,73.59 C78.59,83.16 69.73,92.66 61.50,94.50Z" fill="url(#dSen3)"/><path d="M60.00,95.00 C52.65,88.60 48.98,74.20 51.39,63.00 C54.23,53.80 65.78,53.80 68.61,63.00 C71.03,74.20 67.35,88.60 60.00,95.00Z" fill="url(#dSen4)"/></g>
      <path d="M-36,-2 C-34,-20 -21,-27 0,-27 C21,-27 34,-20 36,-2 C26,4 -26,4 -36,-2Z" fill="url(#dAo)"/>
      <path d="M-17,-25 C-21,-46 -19,-62 -11,-72 C-5,-77 5,-77 11,-72 C19,-62 21,-46 17,-25Z" fill="url(#dAo)"/>
      <path d="M0,-72 L0,-26" stroke="#2A140C" stroke-opacity=".45" stroke-width="1.5"/>
      <rect x="-5" y="-84" width="10" height="12" rx="4" fill="#8E5A3B"/>
      <ellipse cx="-11" cy="-93" rx="2.5" ry="4.5" fill="#9C6A47"/><ellipse cx="11" cy="-93" rx="2.5" ry="4.5" fill="#B98058"/>
      <ellipse cx="0" cy="-95" rx="12" ry="14" fill="url(#dDau)"/></g>`;
    const veCong = (p, i) => `<g class="cong3d${i === chonI ? ' chon' : ''}" data-i="${i}" transform="translate(${f(p.x)} ${f(p.y)})">
      <ellipse rx="24" ry="5" fill="#000" opacity=".3"/>
      <rect class="cong3d__anh" x="-11" y="-42" width="22" height="42" rx="2"/>
      <rect x="-17" y="-44" width="6" height="44" fill="#7A4630"/><rect x="11" y="-44" width="6" height="44" fill="#5E321F"/>
      <rect x="-22" y="-49" width="44" height="5" fill="#4A2A18"/>
      <path d="M-30,-49 Q0,-60 30,-49 L26,-56 Q0,-68 -26,-56Z" fill="#1F4A35" stroke="#E1B65B" stroke-opacity=".8"/>
      <line x1="0" y1="-64" x2="0" y2="-96" stroke="#F3D386" stroke-opacity=".7"/><circle cx="0" cy="-64" r="2.5" fill="#F3D386"/></g>`;
    const veBui = (p) => `<g transform="translate(${f(p.x)} ${f(p.y)})"><ellipse rx="22" ry="5" fill="#000" opacity=".3"/><circle cx="-8" cy="-14" r="14" fill="#1C4232"/><circle cx="8" cy="-16" r="13" fill="#24503A"/><circle cx="2" cy="-26" r="11" fill="#3F6E43"/></g>`;

    const DEFS = `<defs>
      <linearGradient id="dThan" x1="0" x2="1"><stop offset="0" stop-color="#22150C"/><stop offset=".6" stop-color="#4A2F1C"/><stop offset="1" stop-color="#9A7048"/></linearGradient>
      <linearGradient id="dCo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2C5D40"/><stop offset="1" stop-color="#1A3D30"/></linearGradient>
      <linearGradient id="dNuoc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3E6B66"/><stop offset=".6" stop-color="#1F4A47"/><stop offset="1" stop-color="#C9A465" stop-opacity=".8"/></linearGradient>
      <linearGradient id="dAo" x1="0" x2="1"><stop offset="0" stop-color="#3B1E13"/><stop offset=".6" stop-color="#5E321F"/><stop offset="1" stop-color="#9A5A37"/></linearGradient>
      <radialGradient id="dDau" cx=".7" cy=".35" r=".8"><stop offset="0" stop-color="#E9B98C"/><stop offset=".6" stop-color="#A8714C"/><stop offset="1" stop-color="#6E4329"/></radialGradient>
      <radialGradient id="dMT" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF1C1"/><stop offset=".55" stop-color="#E1B65B"/><stop offset="1" stop-color="#9A6F22"/></radialGradient>
      <radialGradient id="dHao"><stop offset="0" stop-color="#F3D386" stop-opacity=".7"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient>
      <filter id="dLa" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
    </defs>`;

    const ve = () => {
      const g = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
      const tren = g.map(([x, z]) => P(x, z));
      let out = DEFS + `<ellipse cx="${CX}" cy="${CY + T + 40}" rx="${S * 1.5}" ry="${S * .42}" fill="#000" opacity=".4"/>`;
      // mặt bên đá
      g.forEach(([x, z], k) => {
        const [x2, z2] = g[(k + 1) % 4];
        const nx = (z2 - z) / 2, nz = -(x2 - x) / 2; // pháp tuyến ra ngoài
        const c = Math.cos(goc), s = Math.sin(goc);
        if (nx * s + nz * c <= 0) return;
        const a = P(x, z), b = P(x2, z2);
        const sang = nx * c - nz * s > 0;
        out += `<path d="${da([a, b, { x: b.x, y: b.y + T }, { x: a.x, y: a.y + T }])}" fill="${sang ? '#CDB98C' : '#8A7550'}"/>`;
        out += `<path d="M${f(a.x)},${f(a.y + T)} L${f(b.x)},${f(b.y + T)}" stroke="#E1B65B" stroke-opacity=".5"/>`;
      });
      out += `<path d="${da(tren)}" fill="#E9DDBF" stroke="#E1B65B" stroke-opacity=".8"/>`;
      out += `<path d="${da(g.map(([x, z]) => P(x * .93, z * .93)))}" fill="url(#dCo)"/>`;
      out += `<path d="${da(ho.map(([x, z]) => P(x, z)))}" fill="url(#dNuoc)" stroke="#9FC1B4" stroke-opacity=".5"/>`;
      senHo.forEach(([x, z]) => { const p = P(x, z); out += `<ellipse cx="${f(p.x)}" cy="${f(p.y)}" rx="9" ry="3.5" fill="#4E7F4A"/><circle cx="${f(p.x + 2)}" cy="${f(p.y - 3)}" r="2.6" fill="#F0B8AE"/>`; });
      // đá lát nối các cổng và dẫn vào người ngồi
      const duong = CONG.map((c) => [c.x, c.z]).concat([[-.22, -.12]]);
      for (let k = 0; k < duong.length - 1; k++) for (const t of [.33, .66]) {
        const p = P(duong[k][0] + (duong[k + 1][0] - duong[k][0]) * t, duong[k][1] + (duong[k + 1][1] - duong[k][1]) * t);
        out += `<ellipse cx="${f(p.x)}" cy="${f(p.y)}" rx="8" ry="3.5" fill="#EFE3C4" opacity=".85"/>`;
      }
      // vật đứng: xếp xa trước gần sau
      const vat = [];
      vat.push({ p: P(-.42, -.55), v: (p) => veCay(p) });
      vat.push({ p: P(-.22, -.18), v: (p) => veNguoi(p) });
      bui.forEach(([x, z]) => vat.push({ p: P(x, z), v: veBui }));
      CONG.forEach((c, i) => vat.push({ p: P(c.x, c.z), v: (p) => veCong(p, i) }));
      vat.sort((a, b) => a.p.d - b.p.d).forEach((o) => { out += o.v(o.p); });
      const VB = hep.matches ? [90, 10, 820, 640] : [0, 0, W, H];
      svg.setAttribute('viewBox', VB.join(' '));
      san.style.aspectRatio = `${VB[2]}/${VB[3]}`;
      svg.innerHTML = out;
      // ghim số vàng (HTML)
      CONG.forEach((c, i) => {
        const p = P(c.x, c.z, 112);
        const n = lop.children[i];
        n.style.left = ((p.x - VB[0]) / VB[2] * 100) + '%'; n.style.top = ((p.y - VB[1]) / VB[3] * 100) + '%';
        n.style.zIndex = Math.round(p.d * 100) + 200;
      });
    };
    lop.innerHTML = CONG.map((c, i) => `<button type="button" class="ghim" data-cong="${i}" aria-label="Cánh cổng ${i + 1}: ${c.ten}">${String(i + 1).padStart(2, '0')}</button>`).join('');

    const bienTen = document.querySelector('[data-bien-ten]'), bienNhan = document.querySelector('[data-bien-nhan]');
    const menuCong = [...document.querySelectorAll('.dao__menu [data-cong]')];
    const chon = (i) => {
      chonI = i;
      bienTen.textContent = `Cổng ${i + 1} · ${CONG[i].ten}`;
      bienNhan.textContent = CONG[i].nhan;
      document.querySelectorAll('[data-vao-cong]').forEach((a) => { a.href = `#cong-${i + 1}`; });
      menuCong.forEach((a, k) => a.setAttribute('aria-current', k === i));
      [...lop.children].forEach((b, k) => b.classList.toggle('chon', k === i));
      document.querySelectorAll('.the-cong').forEach((t, k) => t.classList.toggle('chon', k === i));
      ve();
    };
    lop.addEventListener('click', (e) => { const b = e.target.closest('[data-cong]'); if (b) chon(+b.dataset.cong); });
    menuCong.forEach((a, i) => a.addEventListener('click', (e) => {
      if (chonI !== i) { e.preventDefault(); chon(i); }
    }));
    svg.addEventListener('click', (e) => { const g = e.target.closest('.cong3d'); if (g) chon(+g.dataset.i); });

    // kéo để xoay
    let x0 = null, keo = 0;
    san.addEventListener('pointerdown', (e) => { if (e.target.closest('.ghim')) return; x0 = e.clientX; keo = 0; try { san.setPointerCapture(e.pointerId); } catch {} });
    san.addEventListener('pointermove', (e) => {
      if (x0 === null) return;
      const dx = e.clientX - x0; x0 = e.clientX; keo += Math.abs(dx);
      goc -= dx * .006; ve();
    });
    ['pointerup', 'pointercancel'].forEach((ev) => san.addEventListener(ev, () => { x0 = null; }));
    san.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') { goc += .15; ve(); e.preventDefault(); }
      if (e.key === 'ArrowRight') { goc -= .15; ve(); e.preventDefault(); }
    });
    ve();
    // mở thẳng một cổng khi địa chỉ có #cong-N
    const m = location.hash.match(/^#cong-(\d)$/);
    if (m) chon(+m[1] - 1);
  }
}

/* ===== Về nhà (bản ảnh): 8 vòng sáng trên cây đồng bộ với 8 nút vàng ===== */
{
  const canh = document.querySelector('[data-canh-cong]');
  const dl = document.getElementById('du-lieu-cong');
  if (canh && dl) {
    const CONG = JSON.parse(dl.textContent);
    const nutAnh = [...canh.querySelectorAll('.vn-nut')];
    const menuCong = [...document.querySelectorAll('.dao__menu [data-cong]')];
    const bienTen = document.querySelector('[data-bien-ten]'), bienHop = document.querySelector('[data-bien-hop]');
    const bienTom = document.querySelector('[data-bien-tom]');
    let chonI = -1;
    const chon = (i) => {
      chonI = i;
      bienTen.textContent = `Cánh cổng ${i + 1} · ${CONG[i].nhan} (${CONG[i].ten})`;
      bienTom.textContent = CONG[i].tom;
      bienHop.hidden = false;
      document.querySelectorAll('[data-vao-cong]').forEach((a) => { a.href = `#cong-${i + 1}`; });
      menuCong.forEach((a, k) => a.setAttribute('aria-current', k === i));
      nutAnh.forEach((b, k) => { b.classList.toggle('chon', k === i); b.setAttribute('aria-pressed', k === i); });
      canh.classList.add('co-chon');
      document.querySelectorAll('.the-cong').forEach((t, k) => t.classList.toggle('chon', k === i));
    };
    const moThe = (i) => {
      const the = document.getElementById(`cong-${i + 1}`);
      const d = the && the.querySelector('details'); if (d) d.open = true;
    };
    nutAnh.forEach((b, i) => {
      b.addEventListener('click', () => chon(i));
      b.addEventListener('mouseenter', () => menuCong[i] && menuCong[i].classList.add('sang'));
      b.addEventListener('mouseleave', () => menuCong[i] && menuCong[i].classList.remove('sang'));
    });
    menuCong.forEach((a, i) => {
      a.addEventListener('click', (e) => { if (chonI !== i) { e.preventDefault(); chon(i); } else moThe(i); });
      a.addEventListener('mouseenter', () => nutAnh[i].classList.add('sang'));
      a.addEventListener('mouseleave', () => nutAnh[i].classList.remove('sang'));
    });
    document.querySelectorAll('[data-vao-cong]').forEach((a) => a.addEventListener('click', () => { if (chonI >= 0) moThe(chonI); }));
    const m = location.hash.match(/^#cong-(\d)$/);
    if (m) { chon(+m[1] - 1); moThe(+m[1] - 1); }
  }
}

// Màn chuyển chương: chữ hiện dần khi tới, trôi nhẹ và mờ dần khi cuộn qua
document.querySelectorAll('[data-chuong]').forEach((ch) => {
  new IntersectionObserver((ds, o) => ds.forEach((m) => { if (m.isIntersecting) { ch.classList.add('mo'); o.disconnect(); } }), { threshold: 0.35 }).observe(ch);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let cho = false;
  const tinh = () => {
    cho = false;
    const r = ch.getBoundingClientRect();
    const t = Math.min(1, Math.max(0, -r.top / (r.height * 0.8)));
    ch.style.setProperty('--troi', t.toFixed(3));
  };
  addEventListener('scroll', () => { if (!cho) { cho = true; requestAnimationFrame(tinh); } }, { passive: true });
  tinh();
});

// Thư viện tỉnh thức: lọc theo góc và tìm theo chữ (không cần máy chủ)
document.querySelectorAll('[data-thu-vien]').forEach((tv) => {
  const bai = [...tv.querySelectorAll('.tv-bai')];
  const tim = tv.querySelector('[data-tv-tim]');
  const trong = tv.querySelector('[data-tv-trong]');
  const bo = (x) => x.replace(/\u00a0/g, ' ').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').toLowerCase();
  let goc = '';
  const loc = () => {
    const q = bo(tim.value.trim());
    const gon = tv.hasAttribute('data-tv-gon') && !q && !goc;  // Thư viện chung: chưa tìm, chưa chọn góc thì không hiện danh sách
    let con = 0;
    bai.forEach((b) => {
      const hien = !gon && (!goc || b.dataset.goc === goc) && (!q || bo(b.textContent).includes(q));
      b.hidden = !hien; if (hien) { con++; b.classList.add('da-hien'); }
    });
    trong.hidden = gon || con > 0;
  };
  tv.querySelectorAll('[data-tv-goc]').forEach((n) => n.addEventListener('click', () => {
    goc = tv.hasAttribute('data-tv-gon') && goc === n.dataset.tvGoc ? '' : n.dataset.tvGoc;  // bấm lại thì bỏ chọn
    if (!goc) { tv.querySelectorAll('[data-tv-goc]').forEach((m) => m.setAttribute('aria-pressed', 'false')); loc(); return; }
    tv.querySelectorAll('[data-tv-goc]').forEach((m) => m.setAttribute('aria-pressed', String(m === n)));
    loc();
  }));
  tim.addEventListener('input', loc);
});

// Thanh chuyên mục Tỉnh Thức: cuộn sẵn tới mục đang xem (điện thoại)
document.querySelectorAll('.tt-nav [aria-current=page]').forEach((a) => {
  const k = a.parentElement; k.scrollLeft = a.offsetLeft - (k.clientWidth - a.offsetWidth) / 2;
});

// Đào tạo: bấm "Đăng ký quan tâm" thì chọn sẵn chương trình trong biểu mẫu
document.querySelectorAll('[data-chon-ct]').forEach((a) => a.addEventListener('click', () => {
  const o = document.querySelector('#dang-ky select[name="Chương trình"]');
  if (o) o.value = a.dataset.chonCt;
}));

// Thành viên · thẻ danh xưng (Thầy 11/12/2026): kiểu flashcard. Bấm nút mở thẻ; bấm lại thì đóng; bấm nút khác thì thẻ cũ đóng;
// cuộn ra khỏi thẻ hoặc rời trang thì tự đóng. Ô trên tranh và liên kết #so-duyen… từ trang chủ cũng mở đúng thẻ.
{
  const nuts = [...document.querySelectorAll('[data-dx]')];
  const thes = [...document.querySelectorAll('[data-dx-the]')];
  if (thes.length) {
    let dangMo = null, daThay = false;
    const dong = () => {
      thes.forEach((t) => { t.hidden = true; t.classList.remove('mo'); });
      nuts.forEach((n) => { n.setAttribute('aria-expanded', 'false'); n.classList.remove('dang'); });
      dangMo = null; daThay = false;
    };
    const mo = (id, cuon) => {
      const t = document.getElementById(id); if (!t) return;
      if (dangMo === id) return dong();
      dong(); dangMo = id;
      const n = nuts.find((x) => x.dataset.dx === id);
      if (n) { n.after(t); n.setAttribute('aria-expanded', 'true'); n.classList.add('dang'); } // thẻ mở ngay dưới hàng nút vừa bấm
      t.hidden = false; requestAnimationFrame(() => t.classList.add('mo'));
      if (cuon) setTimeout(() => t.scrollIntoView({ block: 'center', behavior: 'smooth' }), 30);
    };
    dong();
    nuts.forEach((n) => n.addEventListener('click', () => mo(n.dataset.dx, matchMedia('(max-width:760px)').matches)));
    document.querySelectorAll('[data-dx-dong]').forEach((b) => b.addEventListener('click', () => { const n = nuts.find((x) => x.dataset.dx === dangMo); dong(); if (n) n.focus(); }));
    const theoHash = () => { const id = decodeURIComponent(location.hash.slice(1)); if (thes.some((t) => t.id === id) && dangMo !== id) mo(id, true); };
    theoHash(); window.addEventListener('hashchange', theoHash);
    document.querySelectorAll('.bia-tranh__o[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
      const id = a.getAttribute('href').slice(1); if (!thes.some((t) => t.id === id)) return;
      e.preventDefault(); if (dangMo !== id) mo(id, true); else document.getElementById(id).scrollIntoView({ block: 'center', behavior: 'smooth' });
    }));
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((ds) => ds.forEach((d) => {
        if (d.target.id !== dangMo) return;
        if (d.isIntersecting) daThay = true; else if (daThay) dong();
      }));
      thes.forEach((t) => io.observe(t));
    }
    window.addEventListener('pagehide', dong);
  }
  document.querySelectorAll('[data-chon-dx]').forEach((a) => a.addEventListener('click', () => {
    const o = document.querySelector(`#form-dang-ky input[name="Danh xưng mong muốn"][value="${a.dataset.chonDx}"]`);
    if (o) o.checked = true;
  }));
}

/* Logo chìm trôi ở Lời mở: đã gỡ (Thầy 08/12/2026, lướt thấy nhức đầu). Logo nay đứng yên. */

/* ===== Tỉnh Thức · chuỗi 7 ngày (chỉ lưu trên máy khách) ===== */
document.querySelectorAll('[data-chuoi-7]').forEach((k) => {
  const KHOA = 'chuoi-7-ngay';
  const homNay = () => new Date().toISOString().slice(0, 10);
  const doc = () => { try { return JSON.parse(localStorage.getItem(KHOA) || '[]'); } catch { return []; } };
  const ghi = (d) => { try { localStorage.setItem(KHOA, JSON.stringify(d)); } catch {} };
  const o = [...k.querySelectorAll('li')], nut = k.querySelector('[data-danh-dau]'), loi = k.querySelector('.chuoi-7__loi');
  const ve = () => {
    const d = doc();
    o.forEach((li, i) => li.classList.toggle('xong', i < d.length));
    const xong = d.includes(homNay());
    nut.disabled = xong;
    loi.textContent = d.length >= 7 ? 'Bạn đã đi trọn bảy ngày. Cứ nhẹ nhàng đi tiếp nhé.' : xong ? `Hôm nay đã xong. Hẹn bạn ngày mai (${d.length}/7).` : '';
  };
  nut.addEventListener('click', () => {
    let d = doc(); if (d.length >= 7) d = [];
    if (!d.includes(homNay())) d.push(homNay());
    ghi(d); ve();
  });
  ve();
});

/* Nút "← Trở lại": về đúng trang vừa xem nếu đến từ trong web */
document.querySelectorAll('[data-tro-lai]').forEach((a) => a.addEventListener('click', (e) => {
  try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch {}
}));

/* Đếm lượt truy cập: mỗi phiên xem web đếm một lần, số lấy từ máy chủ Cloudflare */
{
  const o = document.querySelector('[data-luot-xem]');
  if (o && location.protocol.startsWith('http')) {
    let moi = false;
    try { moi = !sessionStorage.getItem('da-dem'); sessionStorage.setItem('da-dem', '1'); } catch {}
    fetch('/api/luot-xem', { method: moi ? 'POST' : 'GET', cache: 'no-store' })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d) => { if (typeof d.so === 'number' && d.so > 0) { o.querySelector('b').textContent = d.so.toLocaleString('vi-VN'); o.hidden = false; } })
      .catch(() => { try { if (moi) sessionStorage.removeItem('da-dem'); } catch {} });
  }
}

/* Đăng ký thành viên: "Mối quan tâm" phải chọn ít nhất một ô */
document.querySelectorAll('[data-it-nhat-mot]').forEach((nhom) => {
  const o = [...nhom.querySelectorAll('input[type=checkbox]')];
  const kt = () => o[0].setCustomValidity(o.some((x) => x.checked) ? '' : 'Bạn chọn ít nhất một mối quan tâm nhé.');
  o.forEach((x) => x.addEventListener('change', kt)); kt();
});

/* Nút "Chép số" (số tài khoản Đèn Minh Tâm) */
document.addEventListener('click', function (e) {
  var n = e.target.closest && e.target.closest('[data-chep]');
  if (!n) return;
  var g = n.getAttribute('data-chep'), cu = n.textContent;
  function xong(ok) { n.textContent = ok ? 'Đã chép' : 'Chép tay giúp'; setTimeout(function () { n.textContent = cu; }, 1800); }
  try { navigator.clipboard.writeText(g).then(function () { xong(true); }, function () { xong(false); }); } catch (_) { xong(false); }
});

/* Về nhà (tranh Yogi): mở #cong-N thì sáng thẻ cổng và mở phần Tìm hiểu sâu hơn */
(function () {
  if (document.querySelector('[data-canh-cong]') || !document.querySelector('.ds-cong')) return;
  function mo() {
    var m = location.hash.match(/^#cong-(\d)$/); if (!m) return;
    var t = document.getElementById('cong-' + m[1]); if (!t) return;
    document.querySelectorAll('.the-cong.chon').forEach(function (x) { x.classList.remove('chon'); });
    t.classList.add('chon'); var d = t.querySelector('details'); if (d) d.open = true;
  }
  window.addEventListener('hashchange', mo); mo();
})();

/* Hoa hướng dương bay khắp web: đã gỡ (Thầy 08/12/2026, lướt thấy nhức đầu). */

/* ===== Sơ đồ trực quan (06/12/2026): rê chuột / chạm vào nút thì dòng mô tả hiện ở tâm hoa ===== */
document.querySelectorAll('[data-so-do]').forEach((sd) => {
  const mo = sd.querySelector('.so-do__mo');
  if (!mo) return;
  const goc = mo.textContent;
  sd.querySelectorAll('[data-mo]').forEach((a) => {
    const hien = () => { mo.textContent = a.dataset.mo; sd.querySelectorAll('.dang').forEach((x) => x.classList.remove('dang')); a.classList.add('dang'); };
    const tra = () => { mo.textContent = goc; a.classList.remove('dang'); };
    a.addEventListener('mouseenter', hien); a.addEventListener('focus', hien);
    a.addEventListener('mouseleave', tra); a.addEventListener('blur', tra);
    if (a.tagName === 'BUTTON') a.addEventListener('click', hien);
  });
});

/* Thanh chuỗi hạt chỉ tới mục trong trang: hạt của mục đang xem chuyển vàng */
document.querySelectorAll('.hat-nav').forEach((nav) => {
  const ds = [...nav.querySelectorAll('a[href^="#"]')].map((a) => [a, document.querySelector(a.getAttribute('href'))]).filter((x) => x[1]);
  if (!ds.length || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    ds.forEach(([a, m]) => a.classList.toggle('dang', m === e.target));
  }), { rootMargin: '-35% 0px -55% 0px' });
  ds.forEach((x) => io.observe(x[1]));
});

/* ===== Đọc toàn văn (08/12/2026): đi tới một mục nằm trong phần văn cất kín thì tự mở ra ===== */
{
  const moTheoNeo = () => {
    const id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
    const t = document.getElementById(id); if (!t) return;
    const d = t.closest('details') || t.querySelector(':scope > details.doc-them, :scope > .doc-them');
    if (d && !d.open) { d.open = true; requestAnimationFrame(() => t.scrollIntoView()); }
  };
  addEventListener('hashchange', moTheoNeo); moTheoNeo();
}

// Thông tin mới trang chủ (11/12/2026): thẻ Cộng đồng lấy bài mới nhất (không ghim) từ /api/cong-dong/bai. Lỗi thì giữ thẻ Nhật ký sẵn có.
{
  const the = document.querySelector('[data-tin-cd]');
  if (the) fetch('/api/cong-dong/bai').then(r => r.json()).then(d => {
    const b = (d.bai || []).filter(x => !x.ghim).sort((a, c) => (c.ngay || '').localeCompare(a.ngay || '') || c.id - a.id)[0];
    if (!b) return;
    const ngay = b.ngay ? b.ngay.split('-').reverse().join('/') : '';
    the.href = '/cong-dong/bai?id=' + encodeURIComponent(b.id);
    const chu = the.querySelector('.tin-moi__chu');
    chu.querySelector('small').innerHTML = '<b>Cộng đồng</b>' + (ngay ? ' · ' + ngay : '');
    chu.querySelector('strong').textContent = b.tieu_de || '';
    chu.querySelector('span').textContent = b.tom_tat || '';
    const a = (b.anh || [])[0];
    if (a) { const img = the.querySelector('.tin-moi__anh'); img.innerHTML = ''; const i = new Image(); i.alt = ''; i.loading = 'lazy'; i.src = a.startsWith('/') ? a : '/api/cong-dong/anh/' + a; img.append(i); }
  }).catch(() => {});
}


/* Ghi chép riêng cuối bài Năm nhóm suy ngẫm (12/12/2026): chỉ lưu trong máy người đọc (localStorage), không gửi đi đâu. */
(() => {
  document.querySelectorAll('[data-ghi-rieng]').forEach((k) => {
    const khoa = 'ghi-' + k.dataset.ghiRieng, o = k.querySelector('textarea'), xoa = k.querySelector('[data-ghi-xoa]');
    try { o.value = localStorage.getItem(khoa) || ''; } catch (e) {}
    let hen;
    o.addEventListener('input', () => { clearTimeout(hen); hen = setTimeout(() => { try { o.value ? localStorage.setItem(khoa, o.value) : localStorage.removeItem(khoa); } catch (e) {} }, 400); });
    if (xoa) xoa.addEventListener('click', () => { o.value = ''; try { localStorage.removeItem(khoa); } catch (e) {} });
  });
})();

// Nút nổi "Liên hệ" trên điện thoại (17/12/2026): bấm để hiện Zalo và Gọi, bấm chỗ khác thì thu lại
document.querySelectorAll('.noi__mo').forEach((b) => {
  const noi = b.closest('.noi');
  b.addEventListener('click', (e) => { e.stopPropagation(); const mo = noi.classList.toggle('mo'); b.setAttribute('aria-expanded', String(mo)); });
  document.addEventListener('click', (e) => { if (!noi.contains(e.target)) { noi.classList.remove('mo'); b.setAttribute('aria-expanded', 'false'); } });
});

// Trang chủ tổng quan (23/12/2026): bấm một hình thì hiện chi tiết ngay dưới, bấm lại thì đóng
document.querySelectorAll('[data-tg]').forEach((khoi) => {
  const nut = [...khoi.querySelectorAll('[aria-controls]')];
  nut.forEach((b) => b.addEventListener('click', () => {
    const mo = b.getAttribute('aria-expanded') !== 'true';
    nut.forEach((x) => { const bat = x === b && mo; x.setAttribute('aria-expanded', String(bat)); document.getElementById(x.getAttribute('aria-controls')).hidden = !bat; });
    if (mo) document.getElementById(b.getAttribute('aria-controls')).scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }));
});

// Thẻ chọn (23/12/2026): bấm thẻ nào hiện nội dung thẻ đó; vào bằng #địa-chỉ thì mở đúng thẻ và đúng mục gập
document.querySelectorAll('[data-the]').forEach((khoi) => {
  const nut = [...khoi.querySelectorAll(':scope > .the-tab__nut > [role=tab]')];
  const mo = (b) => nut.forEach((x) => {
    const bat = x === b;
    x.setAttribute('aria-selected', String(bat));
    x.tabIndex = bat ? 0 : -1;
    document.getElementById(x.getAttribute('aria-controls')).hidden = !bat;
  });
  nut.forEach((b, i) => {
    b.addEventListener('click', () => mo(b));
    b.addEventListener('keydown', (e) => {
      const di = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!di) return;
      e.preventDefault();
      const k = nut[(i + di + nut.length) % nut.length];
      mo(k); k.focus();
    });
  });
  khoi.moThe = (o) => mo(nut.find((b) => b.getAttribute('aria-controls') === o.id));
});
function moTheoDiaChi() {
  let dich = null;
  try { dich = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) { return; }
  if (!dich) return;
  let doi = false;
  for (let n = dich; n; n = n.parentElement) {
    if (n.classList.contains('the-tab__o') && n.hidden) { n.closest('[data-the]').moThe(n); doi = true; }
    if (n.matches('details.mo-them:not([open])')) { n.open = true; doi = true; }
  }
  if (doi) requestAnimationFrame(() => dich.scrollIntoView({ block: 'start' }));
}
moTheoDiaChi();
window.addEventListener('hashchange', moTheoDiaChi);

/* Trang chủ · Hình nổi: các lớp (núi xa, vườn, cổng, chân dung, cành tre gần) lệch nhau theo chuột hoặc theo ngón tay lướt.
   Tắt bằng nút data-noi (nhớ trong localStorage 'hinh-noi-tat'); máy đặt giảm chuyển động thì mặc định tắt. */
(() => {
  const vuon = document.querySelector('.vuon');
  if (!vuon) return;
  const nuts = [...document.querySelectorAll('[data-noi]')];
  const it = matchMedia('(prefers-reduced-motion:reduce)');
  if (it.matches) { nuts.forEach(n => { n.hidden = true; }); return; }
  const nen = vuon.querySelector('.vuon__nen');
  let bat = true, lop = null, x = 0, y = 0, tx = 0, ty = 0, khung = 0;
  try { bat = localStorage.getItem('hinh-noi-tat') !== '1'; } catch (e) { /* bỏ qua */ }
  const dat = () => {
    const k = Math.min(1.5, Math.max(.45, innerWidth / 1440));
    lop.forEach(([el, d]) => { el.style.transform = x || y ? `translate3d(${(-x * d * k).toFixed(2)}px,${(-y * d * k * .45).toFixed(2)}px,0)` : ''; });
  };
  const buoc = () => {
    x += (tx - x) * .07; y += (ty - y) * .07;
    const xong = Math.abs(tx - x) < .002 && Math.abs(ty - y) < .002;
    if (xong) { x = tx; y = ty; }
    dat();
    khung = xong ? 0 : requestAnimationFrame(buoc);
  };
  const toi = (a, b) => { if (!bat || !lop) return; tx = a; ty = b; if (!khung) khung = requestAnimationFrame(buoc); };
  const theo = p => toi(Math.max(-1, Math.min(1, p.clientX / innerWidth * 2 - 1)), Math.max(-1, Math.min(1, p.clientY / innerHeight * 2 - 1)));
  const hien = () => {
    nuts.forEach(n => { n.setAttribute('aria-pressed', bat); n.querySelector('b').textContent = bat ? 'Bật' : 'Tắt'; });
    if (bat && !lop) {
      const gan = nen.cloneNode(true);
      gan.classList.add('vuon__nen--gan');
      gan.querySelector('img').removeAttribute('fetchpriority');
      nen.after(gan);
      lop = [[nen, 4], [gan, 10], [vuon.querySelector('.vuon__cua'), 18], [vuon.querySelector('.vuon__thay'), 18], [vuon.querySelector('.vuon__la'), 46]];
    }
    vuon.classList.toggle('vuon--noi', bat);
    if (!bat && lop) { cancelAnimationFrame(khung); khung = x = y = tx = ty = 0; dat(); }
  };
  nuts.forEach(n => n.addEventListener('click', () => {
    bat = !bat;
    try { localStorage.setItem('hinh-noi-tat', bat ? '0' : '1'); } catch (e) { /* bỏ qua */ }
    hien();
  }));
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') theo(e); }, { passive: true });
  document.documentElement.addEventListener('mouseleave', () => toi(0, 0));
  addEventListener('touchmove', e => theo(e.touches[0]), { passive: true });
  addEventListener('touchend', () => toi(0, 0), { passive: true });
  const mo = () => setTimeout(hien, 600);
  if (document.readyState === 'complete') mo(); else addEventListener('load', mo);
})();

/* Trang chủ · Ba tin nổi: hiện khi khách mở nguyenquynhon.com, tự chạy lần lượt, chạm vào thì dừng.
   Khách đang xem trang khác trong web rồi về trang chủ (hoặc bấm nút lùi) thì không hiện lại. */
(() => {
  const k = document.querySelector('[data-tin-noi]');
  if (!k || !k.showModal) return;
  const tu = performance.getEntriesByType('navigation')[0];
  if (document.referrer.startsWith(location.origin + '/') || (tu && tu.type === 'back_forward')) return;
  const o = [...k.querySelectorAll('.tin-noi__o')], cham = k.querySelector('.tin-noi__cham');
  let i = 0, dong = 0, x0 = null;
  const mo = (n) => {
    i = (n + o.length) % o.length;
    o.forEach((e, j) => e.classList.toggle('tin-noi__o--mo', j === i));
    [...cham.children].forEach((b, j) => b.setAttribute('aria-current', String(j === i)));
  };
  const dung = () => clearInterval(dong);
  o.forEach((e, j) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', `Tin ${j + 1}: ${e.querySelector('h2').textContent}`);
    b.addEventListener('click', () => mo(j));
    cham.append(b);
  });
  mo(0);
  k.addEventListener('pointerdown', (e) => { dung(); x0 = e.clientX; });
  k.addEventListener('keydown', (e) => { dung(); const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) mo(i + d); });
  k.addEventListener('pointerup', (e) => { if (x0 !== null && Math.abs(e.clientX - x0) > 45) mo(i + (e.clientX < x0 ? 1 : -1)); x0 = null; });
  k.addEventListener('dragstart', (e) => e.preventDefault());
  k.addEventListener('click', (e) => { if (e.target === k || e.target.closest('[data-tin-dong]')) k.close(); });
  k.addEventListener('close', dung);
  k.showModal();
  if (!matchMedia('(prefers-reduced-motion:reduce)').matches) dong = setInterval(() => mo(i + 1), 5000);
})();

/* Sức khỏe tự thân · Bánh xe năm trụ cột: chọn trụ cột nào thì bánh xe quay đưa trụ cột ấy lên đỉnh. Tắt JavaScript thì hiện đủ năm khung. */
document.querySelectorAll('[data-bx]').forEach((bx) => {
  const nut = [...bx.querySelectorAll('[role=tab]')], quay = bx.querySelector('.bx__quay');
  let nay = 0, goc = 0;
  const mo = (i) => {
    const di = ((i - nay + 7) % 5) - 2; // đi đường gần nhất
    goc -= di * 72; nay = i;
    quay.style.setProperty('--g', `${goc}deg`);
    nut.forEach((b, k) => {
      b.setAttribute('aria-selected', String(k === i));
      b.tabIndex = k === i ? 0 : -1;
      document.getElementById(b.getAttribute('aria-controls')).classList.toggle('bx__o--tat', k !== i);
    });
  };
  bx.classList.add('bx--chay');
  nut.forEach((b, i) => {
    b.addEventListener('click', () => {
      mo(i);
      document.getElementById(b.getAttribute('aria-controls')).scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    });
    b.addEventListener('keydown', (e) => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const k = (i + d + 5) % 5;
      mo(k); nut[k].focus({ preventScroll: true });
    });
  });
  const theo = () => { const k = nut.findIndex((b) => '#' + b.getAttribute('aria-controls') === location.hash); mo(k < 0 ? nay : k); };
  theo();
  addEventListener('hashchange', theo);
});

/* Trang trụ cột · Đi vào ba lớp: mỗi bước mở một lớp vỏ Thân, Tâm, Trí. Không lưu lại điều người đọc chọn. */
document.querySelectorAll('[data-lop]').forEach((k) => {
  const nut = [...k.querySelectorAll('[role=tab]')];
  const toiKhung = () => k.querySelector('.lop__khung').scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
  const mo = (i, keo) => {
    k.dataset.b = i;
    nut.forEach((b, j) => {
      b.setAttribute('aria-selected', String(i === j));
      b.tabIndex = i === j ? 0 : -1;
      document.getElementById(b.getAttribute('aria-controls')).classList.toggle('lop__o--tat', i !== j);
    });
    if (keo && k.matches('.cdt')) toiKhung();  // chín động tác: lưới hình cao, nên đưa thẳng tới phần hướng dẫn
    else if (keo) { nut[i].focus({ preventScroll: true }); k.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }
  };
  k.classList.add('lop--chay');
  mo(0);
  nut.forEach((b, i) => {
    b.addEventListener('click', () => { mo(i); if (k.matches('.cdt')) toiKhung(); });
    b.addEventListener('keydown', (e) => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const j = (i + d + nut.length) % nut.length;
      mo(j); nut[j].focus({ preventScroll: true });
    });
  });
  k.querySelectorAll('[data-lop-toi]').forEach((b, i) => b.addEventListener('click', () => mo(i + 1, true)));
});
