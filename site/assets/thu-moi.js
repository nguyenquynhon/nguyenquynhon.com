/* Thư mời có tên khách (Thầy giao 31/12/2026): ghép tên, đơn vị, tỉnh, ảnh ngay trên máy của khách; ảnh cá nhân không gửi đi đâu.
   Tọa độ theo mẫu 1024×1536 của Thầy, nền sinh bằng anh-goc/su-kien/tao_thu_moi.py, ảnh ra gấp rưỡi. */
(() => {
  const K = 1.5, PHONG = '"Noto Serif DNT", Georgia, serif', TP = ['Hà Nội', 'Huế', 'Hải Phòng', 'Đà Nẵng', 'TP. Hồ Chí Minh', 'Cần Thơ'];
  const tai = (src) => new Promise((ok, hong) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => hong(new Error('ảnh')); i.src = src; });
  const tinhChu = (t) => (!t || t === 'Nước ngoài' ? '' : t.startsWith('TP.') ? t : (TP.includes(t) ? 'Thành phố ' : 'Tỉnh ') + t);

  async function ve(goc, d, tep) {
    const [nen, sen, mo] = await Promise.all(['nen', 'sen', 'mo'].map((t) => tai(`${goc}-${t}.webp`)));
    const ten = d.ten.normalize('NFC').trim().replace(/\s+/g, ' ').toLocaleUpperCase('vi'), dv = (d.don_vi || '').normalize('NFC').trim().replace(/\s+/g, ' '), tinh = tinhChu(d.tinh);
    await Promise.all([document.fonts.load(`700 40px ${PHONG}`, ten + 'ÂÊÔƯSố 0123456789'), document.fonts.load(`600 28px ${PHONG}`, dv + tinh + 'aâ')]).catch(() => {});
    const c = document.createElement('canvas'); c.width = nen.naturalWidth; c.height = nen.naturalHeight;
    const v = c.getContext('2d'); v.drawImage(nen, 0, 0); v.scale(K, K);
    if (tep) {
      const u = URL.createObjectURL(tep);
      try {
        const a = await tai(u), w = 490, h = 516, t = Math.max(w / a.naturalWidth, h / a.naturalHeight), aw = a.naturalWidth * t, ah = a.naturalHeight * t;
        const p = document.createElement('canvas'); p.width = w * K; p.height = h * K;
        const q = p.getContext('2d'); q.scale(K, K); q.drawImage(a, (w - aw) / 2, (h - ah) * 0.25, aw, ah);  // khuôn mặt thường ở nửa trên
        q.globalCompositeOperation = 'destination-in'; q.drawImage(mo, 0, 0, w, h);
        v.drawImage(p, 11, 634, w, h); v.drawImage(sen, 300, 970, 204, 188);
      } finally { URL.revokeObjectURL(u); }
    }
    const X = 260;
    v.textAlign = 'center'; v.textBaseline = 'alphabetic';
    const vua = (chu, dam, to, rong) => { let s = to; do { v.font = `${dam} ${s}px ${PHONG}`; } while (v.measureText(chu).width > rong && --s > 10); return s; };
    const haiDong = (chu) => { const u = chu.split(' '); let k = 1, it = 1e9; for (let i = 1; i < u.length; i++) { const l = Math.max(u.slice(0, i).join(' ').length, u.slice(i).join(' ').length); if (l < it) { it = l; k = i; } } return [u.slice(0, k).join(' '), u.slice(k).join(' ')]; };
    if (d.so) {  // số thứ tự do máy chủ cấp: góc dưới bên phải, trên mặt trời mọc, hai vạch vàng như các tiêu đề khác của thư (Thầy 01/01/2027)
      const chu = 'Số ' + String(d.so).padStart(3, '0'), x = 861, y = 1366; vua(chu, 700, 28, 130);
      const n = v.measureText(chu).width / 2 + 14; v.lineWidth = 1.6;
      for (const p of [-1, 1]) {
        const g = v.createLinearGradient(x + p * n, 0, x + p * 106, 0); g.addColorStop(0, '#C9922E'); g.addColorStop(1, '#C9922E00');
        v.strokeStyle = g; v.beginPath(); v.moveTo(x + p * n, y - 9); v.lineTo(x + p * 106, y - 9); v.stroke();
      }
      v.fillStyle = '#B80F0F'; v.fillText(chu, x, y);
    }
    // Tên: một dòng nếu còn đủ lớn, dài quá thì hai dòng cân nhau
    v.fillStyle = '#B80F0F';
    const ha = dv || tinh ? 0 : 36;  // chỉ có tên: đặt tên vào giữa khoảng trống
    const co = vua(ten, 700, 50, 400), tu = ten.split(' ');
    if (co >= 31 || tu.length < 2) v.fillText(ten, X, 1236 + ha + co * 0.36);
    else {
      const [a, b] = haiDong(ten), s = Math.min(vua(a, 700, 31, 400), vua(b, 700, 31, 400));
      v.font = `700 ${s}px ${PHONG}`; v.fillText(a, X, 1228 + ha); v.fillText(b, X, 1261 + ha);
    }
    if (dv) {  // thẻ đơn vị màu vàng nhạt
      v.beginPath();
      const [x, y, w, h, r] = [71, 1272, 382, 43, 21.5];
      v.moveTo(x + r, y); v.arcTo(x + w, y, x + w, y + h, r); v.arcTo(x + w, y + h, x, y + h, r); v.arcTo(x, y + h, x, y, r); v.arcTo(x, y, x + w, y, r); v.closePath();
      const g = v.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#FFF6CF'); g.addColorStop(1, '#F6DD8E'); v.fillStyle = g; v.fill(); v.lineWidth = 2; v.strokeStyle = '#C9922E'; v.stroke();
      v.fillStyle = '#12301F'; const s = vua(dv, 600, 26, 352);
      if (s >= 18 || !dv.includes(' ')) v.fillText(dv, X + 2, 1293.5 + s * 0.34);
      else { const [a, b] = haiDong(dv), n = Math.min(vua(a, 600, 17, 350), vua(b, 600, 17, 350)); v.font = `600 ${n}px ${PHONG}`; v.fillText(a, X + 2, 1290); v.fillText(b, X + 2, 1308); }
    }
    if (tinh) {
      const y = dv ? 1344 : 1312; v.fillStyle = '#12301F'; vua(tinh, 600, 25, 300);
      const w = v.measureText(tinh).width, x = X + 14 - w / 2 - 20;
      v.fillText(tinh, X + 14, y);
      v.fillStyle = '#C01818'; v.beginPath(); v.arc(x, y - 13, 10, Math.PI * 0.86, Math.PI * 0.14); v.lineTo(x, y + 6); v.closePath(); v.fill();
      v.fillStyle = '#FBF4E4'; v.beginPath(); v.arc(x, y - 13, 4, 0, 7); v.fill();
    }
    return c;
  }

  const h = (the, thuoc, ...con) => { const e = document.createElement(the); for (const [k, x] of Object.entries(thuoc)) k.startsWith('on') ? e.addEventListener(k.slice(2), x) : e.setAttribute(k, x); e.append(...con); return e; };
  /** Đặt thư mời vào ô `o`; trả về khi đã vẽ xong hoặc đã báo lỗi. */
  window.thuMoi = async (o, goc, d, tep) => {
    let tepAnh = null, lan = 0;
    const cho = h('p', { role: 'status' }, 'Đang làm thư mời…'), khung = h('div', { class: 'skn-tm__anh' }, cho);
    const nhac = h('p', { class: 'skn-tm__giu' }, 'Trên điện thoại, có thể ', h('b', {}, 'nhấn giữ vào thư mời rồi chọn Lưu ảnh'), '.');
    const luu = h('button', { type: 'button', class: 'nut', onclick: async () => {
      if (!tepAnh) return;
      const trongUngDung = /FBAN|FBAV|Zalo|Instagram|Messenger/i.test(navigator.userAgent), chamTay = matchMedia('(pointer:coarse)').matches;
      if (chamTay && navigator.canShare?.({ files: [tepAnh] })) {
        try { await navigator.share({ files: [tepAnh] }); return; } catch (e) { if (e.name === 'AbortError') return; }
      }
      if (trongUngDung) { nhac.classList.add('noi'); nhac.scrollIntoView({ block: 'center' }); return; }  // trình duyệt trong Zalo, Facebook không cho tải: chỉ cách nhấn giữ
      const a = h('a', { href: URL.createObjectURL(tepAnh), download: tepAnh.name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 20000);
    } }, 'Lưu thư mời về máy');
    const chon = h('input', { type: 'file', accept: 'image/jpeg,image/png,image/webp', onchange: () => { if (chon.files[0]) lam(chon.files[0]); } });
    const doi = h('label', { class: 'nut vien skn-tm__chon' }, h('span', {}, tep ? 'Đổi ảnh khác' : 'Thêm ảnh của mình'), chon);
    const lam = async (t) => {
      const nay = ++lan; luu.disabled = true;
      try {
        const c = await ve(goc, d, t), url = c.toDataURL('image/jpeg', 0.9), b = await new Promise((ok) => c.toBlob(ok, 'image/jpeg', 0.9));
        if (nay !== lan) return;
        tepAnh = new File([b], 'thu-moi-le-tot-nghiep.jpg', { type: 'image/jpeg' });
        khung.replaceChildren(h('img', { src: url, alt: `Thư mời Lễ tốt nghiệp của ${d.ten}`, width: c.width, height: c.height })); luu.disabled = false;
        if (t) doi.firstChild.textContent = 'Đổi ảnh khác';
      } catch {
        if (nay !== lan) return;
        if (t) { await lam(null); khung.append(h('p', { role: 'status' }, 'Tấm ảnh này chưa mở được, xin chọn ảnh khác.')); return; }
        khung.replaceChildren(h('p', { role: 'status' }, 'Chưa tải được mẫu thư mời, có thể do mạng. '), h('button', { type: 'button', class: 'nut vien', onclick: () => { khung.replaceChildren(cho); lam(null); } }, 'Thử lại'));
      }
    };
    o.replaceChildren(h('div', { class: 'skn-tm' }, h('h2', {}, 'Thư mời của quý anh chị'), khung,
      h('p', {}, 'Mời quý anh chị lưu thư về máy, đăng lên trang cá nhân để chia niềm vui, và giữ làm thư mời đến dự lễ.'), h('div', { class: 'skn-nut' }, luu, doi), nhac,
      h('p', { class: 'skn-tm__nho' }, 'Ảnh của quý anh chị chỉ được ghép ngay trên máy này, không gửi lên web.')));
    await lam(tep || null);
  };
})();
