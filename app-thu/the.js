  /* ---- THẺ CỦA TÔI: ba chất liệu tự vẽ bằng mã, không dùng hình mượn. Mỗi hàm vẽ một tấm thẻ vào khung W×H, góc ngoài thẻ để trống ---- */
  const THE = [['son-mai', 'Sơn mài', 1600, 1000, '#17362A', '#E9E4D8'], ['giay-do', 'Giấy dó', 1600, 1000, '#F1E7D5', '#DCE3DA'], ['men-ngoc', 'Men ngọc', 1120, 1500, '#A9C3B0', '#F3EEE3']];
  const theNao = () => THE.find((x) => x[0] === kho.the) || THE[0];
  const veThe = (() => {
    const S = 'LoraK,Georgia,serif', V = 'BeVN,system-ui,sans-serif', P = 'PhatK,LoraK,serif';
    const ngau = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const bo = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    const ghi = (g, t, x, y, f, k, can = 'left') => { g.font = f; g.fillStyle = k; g.textAlign = can; g.fillText(t, x, y); };
    /* tên: tự nhỏ lại, dài quá thì xuống hai dòng cân nhau */
    const ghiTen = (g, t, x, y, w, co, ho, k, can, kieu = '600', san = .66) => {
      const ds = t.trim().split(/\s+/), do_ = (s, c) => { g.font = `${kieu} ${c}px ${ho}`; return g.measureText(s).width; }; let c = co, r = [ds.join(' ')];
      while (do_(r[0], c) > w && c > co * san) c -= 2;
      if (do_(r[0], c) > w && ds.length > 1) { let tot = 1e9; for (let i = 1; i < ds.length; i++) { const a = [ds.slice(0, i).join(' '), ds.slice(i).join(' ')], m = Math.max(do_(a[0], 99), do_(a[1], 99)); if (m < tot) { tot = m; r = a; } } c = co * .8; }
      while (Math.max(...r.map((s) => do_(s, c))) > w && c > 26) c -= 2;
      const h = c * 1.24; r.forEach((s, i) => ghi(g, s, x, y + (i - (r.length - 1) / 2) * h, `${kieu} ${c}px ${ho}`, k, can)); return y + (r.length - 1) / 2 * h;
    };
    const anhTron = (g, d, x, y, r, nen, chu) => {
      g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = nen; g.fill(); g.clip();
      if (d.anh) g.drawImage(d.anh, x - r, y - r, 2 * r, 2 * r);
      else if (d.ten) { g.textBaseline = 'middle'; ghi(g, (d.ten.trim().split(/\s+/).reverse().join('').match(/\p{L}/u) || d.ten.trim())[0].toUpperCase(), x, y + r * .06, `600 ${r * .95}px ${S}`, chu, 'center'); g.textBaseline = 'alphabetic'; }
      else { g.strokeStyle = chu; g.lineWidth = r * .05; sen(g, x, y + r * .42, r * .85, () => nen); }
      g.restore();
    };
    /* một cánh sen mọc từ (x,y), nghiêng góc q */
    const canh = (g, x, y, q, dai, rong) => { g.save(); g.translate(x, y); g.rotate(q); g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-rong, -dai * .28, -rong * .95, -dai * .68, 0, -dai); g.bezierCurveTo(rong * .95, -dai * .68, rong, -dai * .28, 0, 0); g.closePath(); g.fill(); g.stroke(); g.restore(); };
    const sen = (g, x, y, r, mau) => { [[1.28, .86, .17], [.98, .93, .2], [.66, .98, .22], [.33, 1, .23]].forEach(([q, l, w], i) => [-1, 1].forEach((d) => { g.fillStyle = mau(i); canh(g, x, y, d * q, r * l, r * w); })); g.fillStyle = mau(4); canh(g, x, y, 0, r, r * .25); [[.95, .6, .19], [.5, .66, .21]].forEach(([q, l, w]) => [-1, 1].forEach((d) => { g.fillStyle = mau(5); canh(g, x, y, d * q, r * l, r * w); })); g.fillStyle = mau(6); canh(g, x, y, 0, r * .66, r * .22); };
    const dongHanh = (d) => chuV(`Đồng hành từ tháng ${+d.tu.slice(5, 7)} năm ${d.tu.slice(0, 4)}`), MOI = chuV('Tên của bạn');
    const trieng = (g, d, x, y, c) => { if (d.an) g.drawImage(d.an, x, y, c, c); };

    const sonMai = (g, d) => {
      const W = 1600, H = 1000, n = ngau(77); g.save(); bo(g, 0, 0, W, H, 62); g.clip();
      let m = g.createRadialGradient(1180, 380, 60, 900, 480, 1250); m.addColorStop(0, '#2C5846'); m.addColorStop(.45, '#1B3D30'); m.addColorStop(1, '#0D231B'); g.fillStyle = m; g.fillRect(0, 0, W, H);
      /* vân mài: lớp màu chìm */
      for (let i = 0; i < 70; i++) { const x = n() * W, y = n() * H, r = 60 + n() * 190; m = g.createRadialGradient(x, y, 0, x, y, r); m.addColorStop(0, n() > .5 ? '#4D7A5E1c' : '#07181222'); m.addColorStop(1, '#0000'); g.fillStyle = m; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
      /* vầng trăng cẩn vỏ trứng */
      const X = 1190, Y = 400, R = 262, b = 21; g.save(); g.beginPath(); g.arc(X, Y, R, 0, 7); g.clip(); g.fillStyle = '#7E7A62'; g.fillRect(X - R, Y - R, 2 * R, 2 * R);
      const N = Math.ceil(2 * R / b) + 2, o = Array.from({ length: N + 1 }, (_, j) => Array.from({ length: N + 1 }, (_, i) => [X - R + (i - 1 + (n() - .5) * .85) * b, Y - R + (j - 1 + (n() - .5) * .85) * b]));
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const q = [o[j][i], o[j][i + 1], o[j + 1][i + 1], o[j + 1][i]], cx = q.reduce((t, z) => t + z[0], 0) / 4, cy = q.reduce((t, z) => t + z[1], 0) / 4; for (const ba of n() > .55 ? [[0, 1, 2], [0, 2, 3]] : [[0, 1, 2, 3]]) { const k = n(); g.fillStyle = k > .8 ? '#FBF5E4' : k > .45 ? '#F2E9D2' : k > .15 ? '#E9DEC2' : '#DACCA8'; g.beginPath(); ba.forEach((z) => g.lineTo(cx + (q[z][0] - cx) * .93, cy + (q[z][1] - cy) * .93)); g.fill(); } }
      m = g.createLinearGradient(0, Y - R, 0, Y + R); m.addColorStop(0, '#FFF6DC22'); m.addColorStop(.55, '#C9A25E18'); m.addColorStop(1, '#1B3D30d8'); g.fillStyle = m; g.fillRect(X - R, Y - R, 2 * R, 2 * R); g.restore();
      /* sóng nước nét vàng */
      g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const y = 650 + i * 27 + i * i * .8, l = 400 - i * 22; g.strokeStyle = `rgba(214,178,106,${.62 - i * .055})`; g.lineWidth = 2.6; for (let k = 0; k < 3; k++) { const a = X - l + k * l * .68 + n() * 40, w = l * (.3 + n() * .26); g.beginPath(); g.moveTo(a, y); g.bezierCurveTo(a + w * .3, y - 9, a + w * .7, y + 9, a + w, y); g.stroke(); } }
      /* sen thếp vàng */
      const vang = g.createLinearGradient(X - 200, 380, X + 200, 680); vang.addColorStop(0, '#F3DDA4'); vang.addColorStop(.5, '#CDA159'); vang.addColorStop(1, '#EBCF8E');
      const la = (x, y, w) => { g.save(); g.translate(x, y); g.scale(1, .3); g.beginPath(); g.arc(0, 0, w, 0, 7); g.fillStyle = '#173A2D'; g.fill(); g.restore(); g.strokeStyle = vang; g.lineWidth = 2.6; g.stroke(); g.save(); g.translate(x, y); g.scale(1, .3); for (let i = 0; i < 12; i++) { const q = i * Math.PI / 6; g.beginPath(); g.moveTo(Math.cos(q) * w * .12, Math.sin(q) * w * .12); g.lineTo(Math.cos(q) * w * .86, Math.sin(q) * w * .86); g.lineWidth = 2; g.stroke(); } g.restore(); };
      la(X - 215, 690, 116); la(X + 225, 716, 92); g.strokeStyle = vang; g.lineWidth = 3.6; g.lineJoin = 'round';
      sen(g, X, 668, 232, (i) => { const q = g.createLinearGradient(0, -232, 0, 0); q.addColorStop(0, ['#2F5D49', '#2F5D49', '#35664F', '#3B6E56', '#437A5F', '#35664F', '#437A5F'][i]); q.addColorStop(1, '#122C22'); return q; });
      /* bụi vàng */
      for (let i = 0; i < 260; i++) { const x = n() * W, y = n() * H; g.fillStyle = `rgba(232,202,138,${.08 + n() * .3})`; g.beginPath(); g.arc(x, y, .8 + n() * 2.1, 0, 7); g.fill(); }
      m = g.createLinearGradient(0, 0, 900, 0); m.addColorStop(0, '#0D231Bd0'); m.addColorStop(.7, '#0D231B70'); m.addColorStop(1, '#0D231B00'); g.fillStyle = m; g.fillRect(0, 0, 900, H);
      m = g.createLinearGradient(0, 0, W, H); m.addColorStop(.28, '#FFF0'); m.addColorStop(.4, '#FFFFFF12'); m.addColorStop(.47, '#FFF0'); g.fillStyle = m; g.fillRect(0, 0, W, H); g.restore();
      g.strokeStyle = '#D2AA63'; g.lineWidth = 4; bo(g, 26, 26, W - 52, H - 52, 42); g.stroke(); g.lineWidth = 1.5; g.globalAlpha = .6; bo(g, 38, 38, W - 76, H - 76, 32); g.stroke(); g.globalAlpha = 1;
      g.beginPath(); g.arc(214, 226, 112, 0, 7); g.strokeStyle = '#D2AA63'; g.lineWidth = 4; g.stroke(); anhTron(g, d, 214, 226, 100, '#EFE6D0', '#203C30');
      ghi(g, chuV('Thẻ đồng hành'), 366, 214, `600 56px ${S}`, '#EBCF8E'); ghi(g, 'Sức khỏe Tỉnh thức Việt', 366, 278, `400 42px ${V}`, '#E3E6D8');
      const y = ghiTen(g, d.ten || MOI, 102, d.phap ? 540 : 570, 790, 118, S, d.ten ? '#FFF8E6' : '#FFF8E699', 'left'); if (d.phap) ghiTen(g, chuV(`Pháp danh ${d.phap}`), 104, y + 98, 760, 52, V, '#EBCF8E', 'left', '400');
      g.fillStyle = '#D2AA63'; g.fillRect(104, 800, 96, 4); ghi(g, dongHanh(d), 104, 880, `400 46px ${V}`, '#F1ECDA'); trieng(g, d, 1390, 790, 122);
    };

    const giayDo = (g, d) => {
      const W = 1600, H = 1000, n = ngau(4242); g.save();
      /* mép giấy xé tay */
      const mep = () => { const q = ngau(9), r = []; const di = (x0, y0, x1, y1, k) => { for (let i = 0; i < k; i++) { const t = i / k, l = 9 + (q() - .5) * 13; r.push([x0 + (x1 - x0) * t + (y1 === y0 ? 0 : x0 < W / 2 ? l : -l), y0 + (y1 - y0) * t + (x1 === x0 ? 0 : y0 < H / 2 ? l : -l)]); } }; di(14, 0, W - 14, 0, 110); di(W, 14, W, H - 14, 70); di(W - 14, H, 14, H, 110); di(0, H - 14, 0, 14, 70); g.beginPath(); r.forEach((p) => g.lineTo(...p)); g.closePath(); };
      mep(); g.clip(); let m = g.createRadialGradient(800, 380, 100, 800, 500, 1000); m.addColorStop(0, '#FBF5E8'); m.addColorStop(.7, '#F3E9D6'); m.addColorStop(1, '#E6D6BA'); g.fillStyle = m; g.fillRect(0, 0, W, H);
      /* mặt trời nhạt và núi mực loang, từ xa tới gần */
      m = g.createRadialGradient(1385, 566, 0, 1385, 566, 74); m.addColorStop(0, '#C4633Fb0'); m.addColorStop(.86, '#C4633F88'); m.addColorStop(1, '#C4633F00'); g.fillStyle = m; g.beginPath(); g.arc(1385, 566, 74, 0, 7); g.fill();
      [[700, 110, '#8FA79A', .34, 1.1, 2], [775, 96, '#6E8C7E', .42, 1.7, 5], [848, 76, '#48695B', .5, 2.3, 1], [915, 48, '#2C4A3D', .62, 3.1, 4]].forEach(([y, a, k, mo, f, p]) => { const h = (x) => y - a * (.5 * Math.sin(x / W * 6.28 * f + p) + .32 * Math.sin(x / W * 6.28 * f * 2.3 + p * 2) + .12 * Math.sin(x / W * 6.28 * f * 6.1 + p) + .05 * Math.sin(x / W * 6.28 * f * 15)) - a * .55 * Math.abs(x - 800) / 800; g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W; x += 6) g.lineTo(x, h(x)); g.lineTo(W, H); g.closePath(); m = g.createLinearGradient(0, y - a, 0, y + 150); m.addColorStop(0, k); m.addColorStop(.35, `${k}90`); m.addColorStop(1, `${k}00`); g.globalAlpha = mo; g.fillStyle = m; g.fill(); g.globalAlpha = 1; });
      /* thuyền nhỏ, chim */
      g.fillStyle = '#26392F'; g.beginPath(); g.moveTo(330, 842); g.quadraticCurveTo(392, 872, 462, 838); g.quadraticCurveTo(440, 874, 392, 876); g.quadraticCurveTo(350, 876, 330, 842); g.fill(); g.beginPath(); g.arc(404, 822, 7, 0, 7); g.fill(); g.beginPath(); g.moveTo(392, 856); g.quadraticCurveTo(394, 830, 404, 828); g.quadraticCurveTo(416, 832, 416, 856); g.fill(); g.strokeStyle = '#26392F'; g.lineCap = 'round'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(398, 802); g.lineTo(432, 888); g.stroke(); g.beginPath(); g.moveTo(388, 820); g.lineTo(404, 808); g.lineTo(421, 820); g.closePath(); g.fill();
      [[1290, 372, 1], [1348, 340, .8], [1236, 336, .66]].forEach(([x, y, k]) => { g.lineWidth = 3.2 * k; g.beginPath(); g.moveTo(x - 26 * k, y - 9 * k); g.quadraticCurveTo(x - 10 * k, y - 15 * k, x, y); g.quadraticCurveTo(x + 10 * k, y - 15 * k, x + 26 * k, y - 9 * k); g.stroke(); });
      /* sợi dó */
      for (let i = 0; i < 420; i++) { const x = n() * W, y = n() * H, q = n() * 6.28, l = 12 + n() * 58; g.strokeStyle = n() > .5 ? `rgba(150,118,72,${.07 + n() * .17})` : `rgba(255,253,244,${.2 + n() * .4})`; g.lineWidth = .8 + n() * 1.3; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(q) * l * .5 + (n() - .5) * 26, y + Math.sin(q) * l * .5 + (n() - .5) * 26, x + Math.cos(q) * l, y + Math.sin(q) * l); g.stroke(); }
      mep(); g.strokeStyle = '#CDB88E80'; g.lineWidth = 7; g.stroke(); g.restore();
      /* vòng mực quanh ảnh */
      const X = 800, Y = 176; g.lineCap = 'round'; for (let i = 0; i < 26; i++) { const r = 112 + (i - 13) * .95, a = -1.1 + n() * .28, e = a + 5.5 + n() * .5; g.strokeStyle = `rgba(38,57,47,${.2 + n() * .42})`; g.lineWidth = 1 + n() * 2.6; g.beginPath(); g.ellipse(X + 1, Y - 1, r * 1.01, r * .985, .3, a, e); g.stroke(); }
      anhTron(g, d, X, Y, 90, '#E3E6D6', '#26392F');
      const y = ghiTen(g, d.ten || MOI, 800, d.phap ? 430 : 466, 1060, 124, P, d.ten ? '#22372D' : '#22372D99', 'center', '700'); if (d.phap) ghiTen(g, chuV(`Pháp danh ${d.phap}`), 800, y + 92, 900, 50, V, '#5A4630', 'center', '400');
      ghi(g, dongHanh(d), 800, y + (d.phap ? 162 : 104), `400 46px ${V}`, '#3C4A40', 'center');
      ghi(g, chuV('Thẻ đồng hành'), 84, 122, `600 52px ${S}`, '#3A4C41'); ghi(g, 'Sức khỏe Tỉnh thức Việt', 84, 180, `400 38px ${V}`, '#56645A'); trieng(g, d, 1396, 72, 116);
    };

    const menNgoc = (g, d) => {
      const W = 1120, H = 1500, T = 150, n = ngau(31), B = (e) => { const x = 20 + e, y = T + e, w = W - 40 - 2 * e, h = H - T - 20 - 2 * e, r = Math.max(74 - e * .25, 20); g.beginPath(); g.moveTo(x + r, y); g.lineTo(x + w * .36, y); g.quadraticCurveTo(x + w * .42, y, x + w * .44, y - 34 + e * .3); g.quadraticCurveTo(x + w * .5, y - 92 + e * .5, x + w * .56, y - 34 + e * .3); g.quadraticCurveTo(x + w * .58, y, x + w * .64, y); g.lineTo(x + w - r, y); g.arc(x + w, y, r, Math.PI, Math.PI / 2, true); g.lineTo(x + w, y + h - r); g.arc(x + w, y + h, r, -Math.PI / 2, Math.PI, true); g.lineTo(x + r, y + h); g.arc(x, y + h, r, 0, -Math.PI / 2, true); g.lineTo(x, y + r); g.arc(x, y, r, Math.PI / 2, 0, true); g.closePath(); };
      g.save(); B(0); g.fillStyle = '#9DB9A6'; g.fill(); g.clip();
      let m = g.createLinearGradient(0, T, W, H); m.addColorStop(0, '#D3E1D2'); m.addColorStop(.4, '#B4CCB9'); m.addColorStop(1, '#8BAA97'); g.fillStyle = m; g.fillRect(0, 0, W, H);
      for (let i = 0; i < 40; i++) { const x = n() * W, y = n() * H, r = 90 + n() * 200; m = g.createRadialGradient(x, y, 0, x, y, r); m.addColorStop(0, n() > .5 ? '#E6F0E21f' : '#6F957F1c'); m.addColorStop(1, '#0000'); g.fillStyle = m; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
      /* men rạn */
      g.lineWidth = 1.3; for (let i = 0; i < 62; i++) { let x = n() * W, y = T + n() * (H - T), q = n() * 6.28; g.strokeStyle = `rgba(74,104,86,${.1 + n() * .12})`; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 7; k++) { q += (n() - .5) * 1.3; x += Math.cos(q) * 44; y += Math.sin(q) * 44; g.lineTo(x, y); } g.stroke(); }
      /* nét khắc chìm: nét tối lệch một nét sáng */
      const khac = (ve, w = 3) => { g.lineWidth = w; g.save(); g.translate(1.6, 2.4); g.strokeStyle = '#F2F8EDb8'; ve(); g.stroke(); g.restore(); g.strokeStyle = '#57796699'; ve(); g.stroke(); };
      /* dải cánh sen ở chân thẻ, lối chân đế sen cổ */
      const day = H - 62; [[0, 9, 176], [.5, 9, 128]].forEach(([le, k, cao]) => { const w = (W - 120) / k; for (let i = -1; i <= k; i++) { const x = 60 + (i + le) * w + w / 2; for (const [t, h] of [[1, cao], [.66, cao * .7]]) { const ve = () => { g.beginPath(); g.moveTo(x - w * .5 * t, day); g.bezierCurveTo(x - w * .56 * t, day - h * .62, x - w * .2 * t, day - h * .8, x, day - h); g.bezierCurveTo(x + w * .2 * t, day - h * .8, x + w * .56 * t, day - h * .62, x + w * .5 * t, day); g.closePath(); }; if (t === 1) { const c = g.createLinearGradient(0, day - h, 0, day); c.addColorStop(0, '#CFDFCF'); c.addColorStop(1, '#8FAE9B'); ve(); g.fillStyle = c; g.fill(); } khac(ve, 2.6); } } });
      g.restore(); g.save(); B(0); g.clip(); khac(() => B(26), 3.4); khac(() => B(40), 1.8);
      m = g.createLinearGradient(0, T, W * .9, H * .8); m.addColorStop(.2, '#FFF0'); m.addColorStop(.33, '#FFFFFF2e'); m.addColorStop(.42, '#FFF0'); g.fillStyle = m; g.fillRect(0, 0, W, H); B(0); g.strokeStyle = '#EAF3E6'; g.lineWidth = 9; g.stroke(); g.restore(); B(0); g.strokeStyle = '#6E8F7C'; g.lineWidth = 2; g.stroke();
      /* lỗ xỏ dây và dây son */
      const X = W / 2, L = T + 8; g.beginPath(); g.arc(X, L, 17, 0, 7); g.fillStyle = '#4E6E5C'; g.fill(); g.strokeStyle = '#E3C88F'; g.lineWidth = 5; g.stroke(); g.lineCap = 'round'; for (const [k, w] of [['#6F2217', 11], ['#A63A2B', 7]]) { g.strokeStyle = k; g.lineWidth = w; g.beginPath(); g.moveTo(X, L); g.bezierCurveTo(X - 74, L - 62, X - 56, 8, X, 12); g.bezierCurveTo(X + 56, 8, X + 74, L - 62, X, L); g.stroke(); }
      /* vành cánh sen quanh ảnh */
      const Y = 462; for (const [q0, r, w] of [[Math.PI / 16, 246, 35], [0, 226, 38]]) for (let i = 0; i < 16; i++) { const q = q0 + i * Math.PI / 8, c = g.createLinearGradient(0, -r, 0, -150); c.addColorStop(0, '#DDE9DA'); c.addColorStop(1, '#93B29F'); g.fillStyle = c; g.strokeStyle = '#5F826F99'; g.lineWidth = 2.4; canh(g, X, Y, q, r, w); }
      g.beginPath(); g.arc(X, Y, 158, 0, 7); g.fillStyle = '#E3C88F'; g.fill(); anhTron(g, d, X, Y, 150, '#F3EEDF', '#24483A');
      const sang = (f) => { g.save(); g.shadowColor = '#F4FAF0'; g.shadowOffsetY = 3; g.shadowBlur = 1; const r = f(); g.restore(); return r; };
      sang(() => ghi(g, chuV('Thẻ đồng hành'), X, 778, `600 48px ${S}`, '#35594A', 'center')); const y = sang(() => ghiTen(g, d.ten || MOI, X, d.phap ? 910 : 930, 880, 108, S, d.ten ? '#173528' : '#17352899', 'center')); if (d.phap) sang(() => ghiTen(g, chuV(`Pháp danh ${d.phap}`), X, y + 80, 840, 46, V, '#274A3B', 'center', '400')); sang(() => ghi(g, dongHanh(d), X, y + (d.phap ? 146 : 88), `400 42px ${V}`, '#274A3B', 'center'));
      trieng(g, d, X - 46, 1150, 92);
    };
    return { 'son-mai': sonMai, 'giay-do': giayDo, 'men-ngoc': menNgoc };
  })();
  const layAnh = (u) => new Promise((r) => { if (!u) return r(null); const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = u; });
  const duLieuThe = async () => { const [anh, an] = await Promise.all([layAnh(kho.anh), layAnh('/assets/an-tam-tai-240.webp'), ...['600 64px LoraK', '400 34px BeVN', '700 64px PhatK'].flatMap((f) => ['ệ', 'a'].map((t) => document.fonts.load(f, t)))]); return { anh, an, ten: tenThe(), phap: (kho.phapDanh || '').trim(), tu: kho.tu || coNgay()[0] || ma() }; };
  const tenThe = () => (((kho.goi && kho.goi.t) || tenGoi()) || '').trim();
  let theLan = 0;
  const veTheVao = async (c) => { const l = ++theLan, d = await duLieuThe(), [id, , w, h] = theNao(); if (l !== theLan || !c.isConnected) return null; c.width = w; c.height = h; const g = c.getContext('2d'); veThe[id](g, d); c.setAttribute('aria-label', `Thẻ đồng hành${d.ten ? ` của ${d.ten}` : ''}, từ tháng ${+d.tu.slice(5, 7)} năm ${d.tu.slice(0, 4)}`); return d; };
  /* hình gửi đi: thẻ đặt trên nền êm, có bóng và địa chỉ web ở dưới */
  const hinhThe = async (c) => { const d = await veTheVao(c); if (!d || !d.ten) return; const [id, , w, h, , nen] = theNao(), o = document.createElement('canvas'), g = o.getContext('2d'), le = 100; o.width = w + 2 * le; o.height = h + 2 * le + 70; g.fillStyle = nen; g.fillRect(0, 0, o.width, o.height); g.save(); g.shadowColor = '#1B2F2652'; g.shadowBlur = 56; g.shadowOffsetY = 24; g.drawImage(c, le, le); g.restore(); g.font = '400 34px BeVN,system-ui,sans-serif'; g.fillStyle = '#3C5146'; g.textAlign = 'center'; g.fillText('nguyenquynhon.com/app', o.width / 2, o.height - 62); const k = theLan; o.toBlob((b) => { if (b && k === theLan) hinh = new File([b], `the-${id}.jpg`, { type: 'image/jpeg' }); }, 'image/jpeg', .92); };
  const theMan = () => { const t = theNao(), co = tenThe(); return dau('Thẻ của tôi', 'ho-so') + `<div class="ruot"><div class="thetoi thetoi--${t[0]}"><canvas width="${t[2]}" height="${t[3]}" role="img" aria-label="Thẻ đồng hành" data-thetoi></canvas></div>
    ${co ? `<div class="haiNut"><button class="nut nut--chia" data-guihinh>${nv('chia', 20)}Chia sẻ</button><button class="nut vien" data-luuhinh>${nv('tai', 20)}Lưu thẻ</button></div>` : '<a class="nut" href="#ten-goi">Điền tên trong hồ sơ</a>'}<p class="nho giua">Thẻ lấy theo hồ sơ của bạn, không sửa trên thẻ. Mẫu thẻ thuộc bản quyền của Thầy Nhơn.</p><p class="nho giua">Thẻ để giữ làm kỷ niệm, không có thông tin sức khỏe, không phải giấy chứng nhận.</p></div>`; };
  const oKieuThe = () => `<fieldset class="chonthe"><legend>Kiểu thẻ</legend>${THE.map(([id, n, , , m]) => `<label><input type="radio" name="the" value="${id}"${id === theNao()[0] ? ' checked' : ''}><span><i style="background:${m}"></i>${n}</span></label>`).join('')}</fieldset>`;
