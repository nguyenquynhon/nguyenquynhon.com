/* Trang Sức khỏe lưu tâm. Quy tắc: quy-tac.js · phép tính: tinh.js · máy chủ: worker/luu-tam.js.
   Tính ngay trong trình duyệt; chỉ gửi thông tin về máy chủ khi người xem đánh dấu đồng ý và bấm lưu. Điều đánh dấu ở phần câu hỏi không gửi đi đâu. */
(() => {
  const goc = document.querySelector('[data-luu-tam]');
  if (!goc) return;
  const $ = (i) => document.getElementById('lt-' + i), Q = QUY_TAC, { tinh, chuan } = taoMayTinh(Q);
  const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const TEN = ['Hỏa', 'Thổ', 'Kim', 'Thủy', 'Mộc']; // vòng tương sinh, từ đỉnh theo chiều kim đồng hồ
  const diu = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';

  /* ---------- Bông sen: cánh nở là hành của ba tầng. Một tông hồng sen, không dùng năm màu (Thầy chốt 04/12/2026) ---------- */
  const veSen = (tang) => {
    $('sen').innerHTML = TEN.map((h, i) => {
      const co = tang && tang.some((t) => t.hanh === h), s = tang ? (co ? 0.82 : 0.42) : 0.86;
      return `<g transform="translate(250 252) rotate(${i * 72})"><g class="lt-canh" style="transform:scale(${s});opacity:${tang && !co ? 0.3 : 1}"><path d="M0-16C-74-62-60-160-14-176Q0-182 14-176C60-160 74-62 0-16Z" fill="#E393A1"/><path d="M0-16C74-62 60-160 14-176Q7-179 0-179Q16-100 0-16Z" fill="#A85567" opacity=".6"/></g></g>`;
    }).join('') + '<circle cx="250" cy="252" r="27" fill="#E3C47F"/>' + [[0, 0], [0, -14], [13, -4], [8, 11], [-8, 11], [-13, -4]].map(([x, y]) => `<circle cx="${250 + x}" cy="${252 + y}" r="3" fill="#7A5B1C"/>`).join('')
      + TEN.map((h, i) => { const a = (i * 72 - 90) * Math.PI / 180, x = 250 + 206 * Math.cos(a), d = tang ? tang.filter((t) => t.hanh === h).map((t) => t.ten) : [Q.hanh[h].tang.split(',')[0]], y = 252 + 206 * Math.sin(a) + (i ? 2 : -8 - 8 * Math.max(0, d.length - 1));
        return `<text x="${x}" y="${y}">${h}</text>${d.map((c, n) => `<text class="lt-nho" x="${x}" y="${y + 23 + n * 20}">${c}</text>`).join('')}`; }).join('');
  };
  veSen();

  /* ---------- Tra cứu ---------- */
  let cuoi = null, khach = null;
  const g = (i) => $(i).value.trim();
  const doc = () => ({ ten: g('ten'), phapDanh: g('phap'), d: +g('d'), m: +g('m'), y: +g('y'), gioi: goc.querySelector('[name=gioi]:checked')?.value });
  const homNay = () => { const n = new Date(); return { d: n.getDate(), m: n.getMonth() + 1, y: n.getFullYear() }; };
  const kiem = (v) => {
    if (!chuan(v.ten)) return ['ten', 'Xin ghi họ và tên.'];
    const t = new Date(v.y, v.m - 1, v.d), n = homNay();
    if (!(v.y >= 1900 && t.getFullYear() === v.y && t.getMonth() === v.m - 1 && t.getDate() === v.d) || t > new Date()) return ['d', 'Ngày sinh chưa đúng. Xin ghi đủ ngày, tháng và năm có bốn chữ số.'];
    if (!v.gioi) return ['nu', 'Xin chọn giới tính.'];
    if (n.y - v.y - (n.m < v.m || (n.m === v.m && n.d < v.d) ? 1 : 0) < Q.tuoiNhoNhat) return ['y', `Trang chỉ dành cho người từ ${Q.tuoiNhoNhat} tuổi. Trẻ có dấu hiệu lạ thì nên đưa đi khám nhi.`];
    return null;
  };
  const dem = () => { const n = $('vung').querySelectorAll('input:checked').length; $('dem').textContent = n ? `Bạn đánh dấu ${n} điều. Nếu kéo dài trên hai tuần, hãy mang danh sách này đi khám.` : ''; };
  const hien = (v, cuon = true) => {
    const k = tinh(v, homNay()); cuoi = v;
    veSen(k.tang); $('kq').hidden = false;
    $('tieu').textContent = `Bản đồ sức khỏe của ${v.ten}`;
    $('so').innerHTML = k.chiSo.map((x) => `<li><b>${x.so || '–'}</b><strong>${x.ten}</strong><span>${x.nguon}</span></li>`).join('');
    $('vung').innerHTML = k.vung.map((h) => { const o = Q.hanh[h], t = k.tang.filter((x) => x.hanh === h); return `<article class="lt-v"><p class="lt-v__nhan">${t.map((x) => x.ten).join(' · ')} · hành ${h}</p><h3>${o.vung}</h3>
      ${t.map((x) => `<p>${x.y}${x.hoi ? ` <b>${x.hoi}</b>` : ''}</p>`).join('')}
      <p>Tạng phủ: ${o.tang}. Phần cơ thể: ${o.phan}. Cảm xúc đi cùng: ${o.camXuc}.</p>
      <h4>Gần đây bạn có gặp không?</h4>${o.hoi.map((q) => `<label class="lt-tich"><input type="checkbox"><span>${q}</span></label>`).join('')}
      <h4>Nên đi khám khi có</h4><ul>${o.kham.map((x) => `<li>${x}</li>`).join('')}</ul></article>`; }).join('');
    const bh = k.tang[2], obh = Q.hanh[bh.hanh];
    $('bh').innerHTML = `<b class="lt-bh__so">${bh.so}</b><p class="lt-bh__ten">${obh.baiHoc}</p><p>Hành ${bh.hanh}, ứng với ${obh.tang}. Cảm xúc đi cùng: ${obh.camXuc}.</p><p>Ngồi yên một chút và tự hỏi:</p><p class="lt-moi">${obh.tuHoi}</p>`;
    dem();
    const moc = k.mocQua.filter((x) => x.tuoi >= 18).map((x) => `${x.tuoi} tuổi (${x.nam})`).join(', ');
    $('thoi').innerHTML = `<div><h3>Quá khứ</h3><p>Bạn từng có đợt nào kéo dài về ${k.vung.slice(0, 2).map((h) => Q.hanh[h].quaKhu).join('; ')} không? Vào năm nào?</p>${moc ? `<p>Thử nhớ lại quanh các mốc ${moc}.</p>` : ''}</div>
      <div><h3>Hiện tại, ${k.tuoi} tuổi</h3><p>Theo Tố Vấn, giai đoạn này ${k.moc[1]}. Nên để ý: ${k.moc[2]}.</p><p>Trong bảy ngày, mỗi tối ghi lại những điều đã đánh dấu ở trên.</p></div>
      <div><h3>Sắp tới</h3><p>${k.mocToi ? `Mốc kế tiếp là ${k.mocToi.tuoi} tuổi, năm ${k.mocToi.nam}. Nên chuẩn bị: ${k.mocToi.y}.` : 'Bạn đã qua các mốc trong bảng. Giữ nếp sinh hoạt đều và khám định kỳ là quý nhất.'}</p><p>Năm ${k.nam.y} là năm số ${k.nam.so}, hành ${k.nam.hanh}: ${Q.hanh[k.nam.hanh].nam}.</p></div>`;
    $('sltieu').textContent = `Ở tuổi ${k.tuoi}, nên hỏi bác\u00a0sĩ về các mục sàng lọc`;
    $('sl').innerHTML = ['Đo huyết áp', ...k.sangLoc].map((x) => `<li>${x}</li>`).join('');
    $('chu').innerHTML = k.chu.map((x) => `<span class="${x.na ? 'lt-na' : ''}">${x.c}<small>${x.so}</small></span>`).join('');
    $('bang').innerHTML = k.chiSo.map((x) => `<tr><td>${x.ten}</td><td>${x.tho}</td><td>${x.so}</td><td>${x.hanh || 'không có'}</td></tr>`).join('') + `<tr><td>Bài học</td><td>${k.chiSo.map((x) => x.so).join(' + ')} = ${k.tongBon}</td><td>${bh.so}</td><td>${bh.hanh}</td></tr>`;
    veLuu();
    if (cuon) { $('tieu').focus({ preventScroll: true }); $('kq').scrollIntoView({ behavior: diu }); }
  };
  $('f').addEventListener('submit', (e) => {
    e.preventDefault(); const v = doc(), l = kiem(v); $('loi').textContent = l ? l[1] : '';
    if (l) { $('kq').hidden = true; veSen(); $(l[0]).focus(); } else hien(v);
  });
  const dien = (v) => { for (const [i, x] of Object.entries({ ten: v.ten, phap: v.phapDanh, d: v.d, m: v.m, y: v.y })) $(i).value = x; $(v.gioi).checked = true; };
  $('vung').addEventListener('change', dem);
  $('lai').addEventListener('click', () => { $('f').reset(); $('kq').hidden = true; cuoi = null; veSen(); $('f').scrollIntoView({ behavior: diu, block: 'center' }); $('ten').focus({ preventScroll: true }); });

  /* ---------- Tài khoản: chung với Thực hành và Đặt lịch (cookie 60 ngày) ---------- */
  const goi = (duong, than) => fetch('/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', cache: 'no-store', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async (r) => { const d = await r.json().catch(() => null); if (r.ok && d) return d; const e = new Error((d && d.loi) || 'Mạng đang chập chờn, xin thử lại.'); e.tt = r.status; throw e; });
  const tenTK = (v) => (v.includes('@') ? v.trim() : v.replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0'));
  const cung = (a, b) => ['ten', 'phapDanh', 'd', 'm', 'y', 'gioi'].every((k) => (a[k] || '') === (b[k] || ''));
  const chao = $('chao'), da = $('da'), chua = $('chua');
  const gan = (o, s, fn) => { const b = o.querySelector(s); if (b) b.addEventListener('click', () => fn(b)); };
  const ra = () => goi('dang-xuat', {}).then(() => location.reload()).catch((e) => { chao.querySelector('[role=alert]').textContent = e.message; });
  const veChao = () => {
    chao.hidden = false;
    if (khach.dang_nhap) {
      chao.innerHTML = `<p>${khach.ho_so ? `Chào <b>${esc(khach.ho_so.ten)}</b>, bảng của bạn đã mở sẵn ở dưới.` : 'Bạn đang đăng nhập.'} <button type="button" class="dl-lk" data-ra>Đăng xuất</button></p><p class="dl-tk__bao" role="alert"></p>`;
      gan(chao, '[data-ra]', ra); return;
    }
    chao.innerHTML = `<details><summary>Đã lưu bảng lần trước? Đăng nhập để mở lại</summary><form novalidate><label class="dl-o"><span class="dl-o__nhan">Số điện thoại</span><input name="tk" autocomplete="username" inputmode="tel" maxlength="80"></label>
      <label class="dl-o"><span class="dl-o__nhan">Mật khẩu</span><input name="mk" type="password" autocomplete="current-password" maxlength="200"></label><button class="nut">Đăng nhập</button><p class="dl-tk__bao" role="alert"></p>
      <p>Quên mật khẩu thì <a href="/thuc-hanh/so-tay/#tai-khoan">đặt lại bằng mã khôi phục</a>.</p></form></details>`;
    const f = chao.querySelector('form');
    f.addEventListener('submit', (e) => {
      e.preventDefault(); const bao = f.querySelector('[role=alert]'), nut = f.querySelector('button');
      if (!f.tk.value.trim() || !f.mk.value) { bao.textContent = 'Xin ghi số điện thoại và mật khẩu.'; return; }
      nut.disabled = true; bao.textContent = '';
      goi('dang-nhap', { ten_dang_nhap: tenTK(f.tk.value), mat_khau: f.mk.value }).then(() => taiKhach(true)).catch((x) => { bao.textContent = x.message; nut.disabled = false; });
    });
  };
  function veLuu() {
    if (!cuoi || !khach) return;  // máy chủ chưa trả lời: không hiện phần lưu
    $('luu').hidden = false;
    const co = !!(khach.ho_so && cung(khach.ho_so, cuoi));
    da.hidden = !co; chua.hidden = co;
    $('mkhop').hidden = khach.dang_nhap;
    $('nutluu').textContent = khach.ho_so ? 'Lưu bảng này thay bảng cũ' : 'Lưu bảng của tôi';
    if (!co && khach.dang_nhap && !$('sdt').value) $('sdt').value = khach.ho_so ? khach.ho_so.sdt : /^0\d{9}$/.test(khach.ten_dang_nhap) ? khach.ten_dang_nhap : '';
    if (co) $('daghi').textContent = `Số điện thoại ${khach.ho_so.sdt}. ${khach.lien_he ? 'Bạn đã đồng ý để Thầy Nhơn liên hệ tư vấn.' : 'Bạn chưa chọn nhận tư vấn.'}`;
  }
  const taiKhach = (cuon = false) => goi('luu-tam/ho-so').then((d) => {
    khach = d; veChao();
    if (d.ho_so && (cuon || !cuoi)) { dien(d.ho_so); hien(d.ho_so, cuon); } else veLuu();
  });
  $('fl').addEventListener('submit', async (e) => {
    e.preventDefault(); const bao = $('loiluu'), nut = $('nutluu'), sdt = tenTK(g('sdt')), mk = $('mk').value;
    const l = !/^0\d{9}$/.test(sdt) ? 'Số điện thoại chưa đúng, cần đủ 10 số.' : !khach.dang_nhap && mk.length < 8 ? 'Mật khẩu cần ít nhất 8 ký tự.' : !$('dy1').checked ? 'Cần đánh dấu đồng ý thì web mới được lưu.' : '';
    bao.textContent = l; if (l) return;
    nut.disabled = true;
    try {
      if (!khach.dang_nhap) {
        const tk = { ten_dang_nhap: sdt, mat_khau: mk };
        try { const r = await goi('dang-ky', { ...tk, ten_hien_thi: cuoi.ten, dong_y: true }); $('ma').textContent = r.ma_khoi_phuc; $('mahop').hidden = false; }
        catch (x) {
          if (x.tt !== 409) throw x;
          try { await goi('dang-nhap', tk); } catch (y) { throw y.tt === 401 ? new Error('Số này đã có tài khoản, mật khẩu chưa đúng. Bạn ghi lại mật khẩu cũ.') : y; }
        }
        khach = { ...khach, dang_nhap: true, ten_dang_nhap: sdt }; $('mk').value = '';
      }
      const r = await goi('luu-tam/luu', { dong_y: true, lien_he: $('dy2').checked, ho_so: { ...cuoi, sdt } });
      khach = { ...khach, ho_so: r.ho_so, lien_he: r.lien_he }; $('fl').reset(); veChao(); veLuu();
    } catch (x) { bao.textContent = x.message; veLuu(); } finally { nut.disabled = false; }
  });
  gan(goc, '#lt-sua', () => { $('sdt').value = khach.ho_so.sdt; $('dy2').checked = khach.lien_he; da.hidden = true; chua.hidden = false; $('sdt').focus(); });
  gan(goc, '#lt-xoa', (b) => {
    if (!b.dataset.chac) { b.dataset.chac = '1'; const cu = b.textContent; b.textContent = 'Bấm lần nữa để xóa'; setTimeout(() => { delete b.dataset.chac; b.textContent = cu; }, 5000); return; }
    goi('luu-tam/xoa', {}).then(() => { khach.ho_so = null; khach.lien_he = false; $('mahop').hidden = true; veChao(); veLuu(); }).catch((x) => { $('daghi').textContent = x.message; });
  });
  taiKhach().catch(() => {});
})();
