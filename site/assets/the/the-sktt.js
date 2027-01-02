// Vẽ thẻ do Học viện cấp (bố cục master v1.4, 1600×1000) thành từng lớp: nền, hình chìm, đường vân, chữ vi mô, logo, chữ, ảnh, tích, mã QR.
// window.SKTT_VE(canvas, d) với d lấy từ máy chủ (worker/the.js, choVe). Không tự nghĩ ra dữ liệu ở đây.
(function () {
  const A = '/assets/the/', W = 1600, H = 1000, NGA = '#FFF5DF', VANG = '#D6AF68', NHAT = '#E6CD98';
  const MAU = { YOGA: { nen: 'nen-yoga', hoc: 'Học viên Yoga trị liệu', chim: 'yoga' }, COMMUNITY: { nen: 'nen-cong-dong', chim: 'cong-dong' },
    YHCT: { nen: 'nen-yhct', hoc: 'Học viên chăm sóc sức khỏe', chim: 'yhct' }, COACH: { nen: 'nen-giang-vien', chim: 'giang-vien' } };   // hai màu dòng này chờ Thầy Nhơn duyệt, máy chủ chưa cho cấp (THE_MO)
  const TEN = { STUDENT: 'THẺ HỌC VIÊN', COMMUNITY: 'THẺ THÀNH VIÊN', COMPANION: 'THẺ ĐỒNG HÀNH', COACH: 'THẺ GIẢNG VIÊN' };
  const nho = new Map(), hinh = (u) => { if (!nho.has(u)) nho.set(u, new Promise((ok, hong) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => { nho.delete(u); hong(new Error('Chưa tải được hình thẻ.')); }; i.src = u; })); return nho.get(u); };
  const P = '"Playfair The",Georgia,serif', L = '"Lora The",Georgia,serif', I = '"Inter The",system-ui,sans-serif';
  const phong = () => Promise.all([`700 90px ${P}`, `700 80px ${L}`, `400 40px ${I}`, `700 50px ${I}`].flatMap((f) => ['Ẻ', 'H'].map((c) => document.fonts.load(f, c))));
  const thang = (s) => `${s.slice(5, 7)}/${s.slice(0, 4)}`, hoa = (s) => String(s || '').toLocaleUpperCase('vi');
  const so = (hex, i) => parseInt(hex.slice(i * 2 % 62, i * 2 % 62 + 2), 16) / 255;   // các số 0–1 lấy từ dấu ấn riêng của thẻ

  function chu(g, t, x, y, f, mau, gian = 0) { g.font = f; g.fillStyle = mau; if ('letterSpacing' in g) g.letterSpacing = gian + 'px'; g.fillText(t, x, y); if ('letterSpacing' in g) g.letterSpacing = '0px'; }
  // Chữ dài: nhỏ dần, rồi mới xuống hai dòng cân nhau; không bao giờ lấn sang ảnh
  function dong(g, t, rong, co, be, kieu, ho, gian = 0) {
    const dai = (s, c) => { g.font = `${kieu} ${c}px ${ho}`; return g.measureText(s).width + gian * s.length; }; let c = co; while (dai(t, c) > rong && c > be) c -= 1;
    if (dai(t, c) <= rong) return { c, ds: [t] };
    const tu = t.split(' '); let hay = [t], m = 1e9; for (let i = 1; i < tu.length; i++) { const a = [tu.slice(0, i).join(' '), tu.slice(i).join(' ')], k = Math.max(dai(a[0], 50), dai(a[1], 50)); if (k < m) { m = k; hay = a; } }
    c = Math.min(co, Math.round(be * 1.12)); while (hay.some((s) => dai(s, c) > rong) && c > 18) c -= 1; return { c, ds: hay };
  }
  const CHIM = {
    // người ngồi thiền giữa các vòng hơi thở
    yoga(g) {
      for (const r of [96, 132, 170, 210]) { g.beginPath(); g.arc(0, -8, r, 0, 7); g.stroke(); }
      const p = (s) => g.stroke(new Path2D(s)); g.lineWidth = 3.4;
      g.beginPath(); g.ellipse(0, -84, 17, 21, 0, 0, 7); g.stroke(); g.beginPath(); g.arc(0, -109, 8, 0, 7); g.stroke();
      p('M-7 -62V-50C-10 -42 -34 -42 -41 -29C-50 -8 -58 14 -76 36M7 -62V-50C10 -42 34 -42 41 -29C50 -8 58 14 76 36');
      p('M-27 -14C-22 10 -24 26 -28 42M27 -14C22 10 24 26 28 42M-30 -6C-38 14 -48 28 -66 42M30 -6C38 14 48 28 66 42');
      p('M-28 42C-58 38 -92 44 -98 58C-96 72 -40 74 4 60M28 42C58 38 92 44 98 58C96 72 40 74 -4 60M-34 69C-14 78 14 78 34 69');
      p('M-112 92C-70 84 -36 88 0 92C36 88 70 84 112 92');
    },
    // lá dược liệu và đường nối huyệt
    yhct(g) {
      g.beginPath(); g.arc(0, -10, 205, 0, 7); g.stroke(); g.lineWidth = 3.2; g.stroke(new Path2D('M0 176C-6 90 6 10 0 -150'));
      for (const [y, d] of [[120, 92], [66, 104], [12, 98], [-42, 80], [-94, 56]]) for (const k of [-1, 1]) { g.stroke(new Path2D(`M0 ${y}C${k * d * .25} ${y - 46} ${k * d * .8} ${y - 58} ${k * d} ${y - 50}C${k * d * .86} ${y - 12} ${k * d * .4} ${y + 8} 0 ${y}M0 ${y}L${k * d * .74} ${y - 36}`)); }
      g.stroke(new Path2D('M0 -150C-18 -172 -12 -192 0 -206C12 -192 18 -172 0 -150')); const h = [[-150, 92], [-176, 20], [-158, -58], [-104, -128], [104, -128], [158, -58], [176, 20], [150, 92]];
      g.lineWidth = 2; g.setLineDash([5, 9]); for (const a of [h.slice(0, 4), h.slice(4)]) { g.beginPath(); a.forEach((q) => g.lineTo(...q)); g.stroke(); } g.setLineDash([]); for (const q of h) { g.beginPath(); g.arc(...q, 7, 0, 7); g.stroke(); }
    },
    // đóa sen cách điệu trong vòng tròn dẫn dắt
    'giang-vien'(g) {
      for (const r of [150, 180, 210]) { g.beginPath(); g.arc(0, -10, r, 0, 7); g.stroke(); } g.lineWidth = 3.2;
      const c = (q, d, w) => { g.save(); g.translate(0, 62); g.rotate(q); g.stroke(new Path2D(`M0 0C${-w} ${-d * .35} ${-w * .8} ${-d * .75} 0 ${-d}C${w * .8} ${-d * .75} ${w} ${-d * .35} 0 0`)); g.restore(); };
      c(0, 150, 44); for (const k of [-1, 1]) { c(k * .42, 142, 40); c(k * .84, 128, 36); c(k * 1.24, 112, 28); } g.stroke(new Path2D('M-96 84C-50 100 50 100 96 84M-62 106C-28 116 28 116 62 106'));
    },
    // vòng tròn kết nối và mầm lá
    'cong-dong'(g) {
      for (let i = 0; i < 8; i++) { const q = i * Math.PI / 4; g.beginPath(); g.arc(Math.cos(q) * 84, Math.sin(q) * 84, 84, 0, 7); g.stroke(); } g.beginPath(); g.arc(0, 0, 168, 0, 7); g.stroke();
      g.lineWidth = 3.4; g.stroke(new Path2D('M0 52V-6M0 12C-44 12 -58 -14 -58 -44C-20 -44 0 -24 0 12M0 -6C0 -44 20 -62 56 -64C56 -28 36 -6 0 -6'));
    },
  };
  function van(g, seed) {   // đường vân đan, mỗi thẻ một dáng riêng theo dấu ấn
    g.save(); g.beginPath(); g.rect(48, 48, W - 96, H - 96); g.clip(); g.lineWidth = .9; g.strokeStyle = VANG;
    for (const [cx, cy, R, mo, d] of [[1330, 800, 250, .17, 0], [150, 905, 190, .15, 11]]) {
      const n = 7 + Math.round(so(seed, d) * 8), a = .16 + so(seed, d + 1) * .2, n2 = 3 + Math.round(so(seed, d + 2) * 5), q0 = so(seed, d + 3) * 6.28; g.globalAlpha = mo;
      for (let k = 0; k < 13; k++) { g.beginPath(); for (let i = 0; i <= 420; i++) { const q = i / 420 * 6.2832, r = R * (.62 + k * .027 + a * Math.sin(n * q + k * .24 + q0) * .62 + .07 * Math.sin(n2 * q - k * .31)); g.lineTo(cx + r * Math.cos(q), cy + r * Math.sin(q)); } g.stroke(); }
    }
    g.restore();
  }
  function viMo(g, the) {
    const s = `SỨC KHỎE TỈNH THỨC VIỆT • SKTT • ${the} • `; g.save(); g.globalAlpha = .5; g.fillStyle = NHAT; g.font = `400 9px ${I}`; if ('letterSpacing' in g) g.letterSpacing = '1px';
    const ve = (x, y, q, dai) => { g.save(); g.translate(x, y); g.rotate(q); g.beginPath(); g.rect(0, -12, dai, 18); g.clip(); g.fillText(s.repeat(Math.ceil(dai / g.measureText(s).width) + 1), 0, 0); g.restore(); };
    ve(126, 50, 0, W - 252); ve(126, 957, 0, W - 252); ve(43, H - 126, -Math.PI / 2, H - 252); ve(W - 43, 126, Math.PI / 2, H - 252); g.restore();
  }
  function qr(g, url, x, y, o) {
    const q = qrcode(0, 'M'); q.addData(url); q.make(); const n = q.getModuleCount(), c = (n + 8) * o; g.fillStyle = '#FFF9EC'; g.fillRect(x, y, c, c); g.fillStyle = '#10251A';
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (q.isDark(i, j)) g.fillRect(x + (j + 4) * o, y + (i + 4) * o, o, o); return c;
  }
  const vangDoc = (g, x, y, r) => { const m = g.createLinearGradient(x - r, y - r, x + r, y + r); [[0, '#F6E3B0'], [.3, '#B98638'], [.55, '#F3DCA3'], [.8, '#A87430'], [1, '#EBCF93']].forEach((c) => m.addColorStop(...c)); return m; };
  function nhan(g, t, x, y, nen, chuMau) { g.font = `700 27px ${I}`; if ('letterSpacing' in g) g.letterSpacing = '1px'; const w = g.measureText(t).width + 44; g.beginPath(); g.roundRect(x, y, w, 50, 10); g.fillStyle = nen; g.fill(); g.fillStyle = chuMau; g.fillText(t, x + 22, y + 35); if ('letterSpacing' in g) g.letterSpacing = '0px'; return w; }

  async function ve(cv, d, { taiVe = false } = {}) {
    const m = MAU[d.theme]; if (!m) throw new Error('Chưa có màu thẻ này.');
    const [nen, logo, anh] = await Promise.all([hinh(`${A}${m.nen}.webp`), hinh(`${A}logo-vang.webp`), hinh(d.anh || `${A}sen.webp`), phong()]);
    const o = document.createElement('canvas'), g = o.getContext('2d'), hv = d.kind === 'STUDENT'; o.width = W; o.height = H; g.textBaseline = 'alphabetic';
    g.drawImage(nen, 0, 0);
    g.strokeStyle = VANG; g.globalAlpha = .55; g.lineWidth = 1.8; g.beginPath(); g.arc(1252, 390, 249, Math.PI * 1.06, Math.PI * 1.5); g.stroke(); g.globalAlpha = 1;
    van(g, d.dau.seed); g.save(); g.translate(846, 770); g.scale(.98, .98); g.globalAlpha = .15; g.strokeStyle = '#F0CF8C'; g.lineWidth = 2; g.lineCap = g.lineJoin = 'round'; CHIM[m.chim](g); g.restore(); viMo(g, d.cardId);
    g.drawImage(logo, 109, 52, 202, 202 * logo.height / logo.width);
    // tiêu đề giữa logo và cành lá
    let c = dong(g, TEN[d.kind], 850, 118, 60, '700', P).c; g.font = `700 ${c}px ${P}`; const mt = g.createLinearGradient(0, 120, 0, 226); mt.addColorStop(0, '#FFF6DC'); mt.addColorStop(1, '#FBE3B2'); g.textAlign = 'center'; chu(g, TEN[d.kind], 812, 216, g.font, mt); g.textAlign = 'left';
    g.fillStyle = VANG; g.globalAlpha = .7; g.fillRect(98, 295, 834, 2); g.globalAlpha = 1;
    const t = dong(g, hoa(d.name), 840, 88, 62, '700', L), y0 = t.ds.length > 1 ? 388 : 428; t.ds.forEach((s, i) => chu(g, s, 98, y0 + i * t.c * 1.2, `700 ${t.c}px ${L}`, NGA));
    const y1 = t.ds.length > 1 ? y0 + t.c * 1.2 + 60 : 498; chu(g, hoa(hv ? m.hoc : d.kind === 'COACH' ? 'Giảng viên Học viện' : 'Thành viên cộng đồng'), 98, y1, `400 40px ${I}`, NHAT, 2);
    const nh = d.tt === 'REVOKED' ? ['ĐÃ THU HỒI', '#8E2F24'] : d.tt === 'EXPIRED' ? ['ĐÃ HẾT HẠN', '#8A5A12'] : d.tt === 'INVALID' ? ['KHÔNG XÁC THỰC ĐƯỢC', '#8E2F24'] : d.mau ? ['MẪU – KHÔNG CÓ GIÁ TRỊ XÁC THỰC', '#8E2F24'] : null; if (nh) { const w = nhan(g, nh[0], 98, 544, nh[1], '#FFF5DF'); if (d.mau && d.tt !== 'VALID') nhan(g, 'THẺ MẪU', 98 + w + 14, 544, '#8E2F24', '#FFF5DF'); }
    g.fillStyle = '#FBE3B2'; g.fillRect(98, 633, 130, 4);
    chu(g, hv ? 'Chương trình đào tạo' : d.kind === 'COACH' ? 'Học viện' : 'Cộng đồng', 98, 692, `400 39px ${I}`, NHAT);
    const k = dong(g, hoa(hv ? d.programName : 'Sức khỏe Tỉnh thức Việt'), 780, 52, 36, '700', I); k.ds.forEach((s, i) => chu(g, s, 98, (k.ds.length > 1 ? 738 : 764) + i * k.c * 1.18, `700 ${k.c}px ${I}`, NGA));
    const tg = hv ? (d.graduation === 'GRADUATED' ? `Thời gian: ${thang(d.startedOn)} – ${thang(d.completedOn)}` : `Bắt đầu: ${thang(d.startedOn)}`) : d.validUntil ? `Hiệu lực: ${thang(d.startedOn)} – ${thang(d.validUntil)}` : `Tham gia từ: ${thang(d.startedOn)}`;
    chu(g, tg, 98, 830, `400 37px ${I}`, NHAT); chu(g, `Mã thẻ: ${d.cardId}`, 98, 894, `400 33px ${I}`, NHAT, 1);
    // ảnh tròn, viền vàng
    const X = 1252, Y = 485; for (const [r, mau] of [[213, vangDoc(g, X, Y, 213)], [208, '#2A1808'], [203, vangDoc(g, X, Y, 203)], [194, '#2A1808'], [190, VANG]]) { g.beginPath(); g.arc(X, Y, r, 0, 7); g.fillStyle = mau; g.fill(); }
    g.save(); g.beginPath(); g.arc(X, Y, 188, 0, 7); g.clip(); const z = Math.min(anh.width, anh.height); g.drawImage(anh, (anh.width - z) / 2, (anh.height - z) / 2, z, z, X - 190, Y - 190, 380, 380); g.restore();
    if (hv) { const a = 1404, b = 622; for (const [r, mau] of [[46, '#F3DCA3'], [43, '#2A1808'], [41, '#F3DCA3'], [37, d.graduation === 'GRADUATED' && ['VALID', 'EXPIRED'].includes(d.tt) ? '#258B4A' : '#8C8A83']]) { g.beginPath(); g.arc(a, b, r, 0, 7); g.fillStyle = mau; g.fill(); } g.strokeStyle = '#FFF'; g.lineWidth = 8; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(a - 19, b + 2); g.lineTo(a - 5, b + 15); g.lineTo(a + 20, b - 14); g.stroke(); }
    // mã QR, góc phải dưới
    const q = qr(g, d.url, 1290, 716, 5); g.textAlign = 'right'; g.shadowColor = '#1A0E05'; g.shadowBlur = 8; chu(g, 'Quét để xác thực', 1270, 868, `400 25px ${I}`, NGA); chu(g, d.dau.shortCode, 1270, 902, `400 21px ${I}`, NHAT, 1);
    if (taiVe) chu(g, `Bản ${d.revision}, hình lưu ${new Date().toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' })}`, 1270, 934, `400 19px ${I}`, NHAT); g.shadowBlur = 0; g.textAlign = 'left';
    cv.width = W; cv.height = H; cv.getContext('2d').drawImage(o, 0, 0);
    cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', `${TEN[d.kind]}. ${d.name}. ${hv ? d.programName + '. ' : ''}${tg}. Mã thẻ ${d.cardId}.${hv ? (d.graduation === 'GRADUATED' ? ' Đã tốt nghiệp.' : ' Đang học.') : ''}${nh ? ' ' + nh[0] : ''}`);
    return q;
  }
  window.SKTT_VE = ve; window.SKTT_QR = (cv, url) => { const o = 12, q = qrcode(0, 'M'); q.addData(url); q.make(); cv.width = cv.height = (q.getModuleCount() + 8) * o; qr(cv.getContext('2d'), url, 0, 0, o); };
  // Ảnh: cắt vuông ở giữa, thu về 480px, nén lại nên bỏ luôn vị trí chụp và thông tin máy ảnh
  window.SKTT_ANH = async function(f) {
    const u = URL.createObjectURL(f); try { const i = new Image(); i.src = u; await i.decode(); const c = document.createElement('canvas'), z = Math.min(i.naturalWidth, i.naturalHeight); c.width = c.height = 480; c.getContext('2d').drawImage(i, (i.naturalWidth - z) / 2, (i.naturalHeight - z) * .35, z, z, 0, 0, 480, 480); let q = .88, s; do { s = c.toDataURL('image/jpeg', q); q -= .1; } while (s.length > 200000 && q > .3); return s; } catch (e) { throw new Error('Không đọc được ảnh này. Xin chọn ảnh khác.'); } finally { URL.revokeObjectURL(u); }
  };
})();
