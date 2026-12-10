/* 108 Huyệt Đại Đạo (09/12/2026): tra cứu, thẻ nhớ, tiến độ, trang huyệt tám cửa.
   Dữ liệu: window.HDD do build.py chèn vào trang (chỉ huyệt đã xuất bản mới có nội dung thẻ).
   Tiến độ lưu trên thiết bị: localStorage 'hdd-v1' = {hoc:{slug:thời điểm}, nho:{slug:1|0}, ls:[[thời điểm, slug, việc]], cuoi:slug}.
   Không cần đăng nhập, không gửi đi đâu. Lỗi localStorage (chế độ riêng tư) thì vẫn học được, chỉ không nhớ. */
(() => {
  const D = window.HDD;
  if (!D) return;
  const KHOA = 'hdd-v1';
  const docTD = () => {
    try { const o = JSON.parse(localStorage.getItem(KHOA) || '{}'); return { hoc: o.hoc || {}, nho: o.nho || {}, ls: o.ls || [], cuoi: o.cuoi || '' }; }
    catch { return { hoc: {}, nho: {}, ls: [], cuoi: '' }; }
  };
  const ghiTD = (t) => { try { localStorage.setItem(KHOA, JSON.stringify(t)); } catch {} };
  const ghiViec = (slug, viec) => {
    const t = docTD();
    if (viec === 'hoc') t.hoc[slug] = Date.now();
    if (viec === 'nho') t.nho[slug] = 1;
    if (viec === 'chua') t.nho[slug] = 0;
    if (viec === 'hoc' || viec === 'xem') t.cuoi = slug;
    if (viec !== 'xem') { t.ls.unshift([Date.now(), slug, viec]); t.ls = t.ls.slice(0, 60); }
    ghiTD(t);
    return t;
  };
  const H = D.huyet;
  const theoSlug = Object.fromEntries(H.map((h) => [h.s, h]));
  const tenDao = Object.fromEntries(D.dao.map(([k, t]) => [k, t]));
  const $ = (s, g = document) => g.querySelector(s);
  const $$ = (s, g = document) => [...g.querySelectorAll(s)];
  const thoat = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const bo = (s) => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'd').toLowerCase();
  const gon = (s) => bo(s).replace(/[^a-z0-9]/g, '');

  /* ---- Số liệu tiến độ (tổng quan, trang đạo, trang tiến độ) ---- */
  const veTienDo = () => {
    const t = docTD();
    const daHoc = Object.keys(t.hoc).filter((s) => theoSlug[s]);
    const canOn = Object.keys(t.nho).filter((s) => t.nho[s] === 0 && theoSlug[s]);
    const daNho = Object.keys(t.nho).filter((s) => t.nho[s] === 1 && theoSlug[s]);
    $$('[data-hdd-so-hoc]').forEach((e) => { e.textContent = daHoc.length; });
    $$('[data-hdd-so-on]').forEach((e) => { e.textContent = canOn.length; });
    $$('[data-hdd-so-nho]').forEach((e) => { e.textContent = daNho.length; });
    $$('[data-hdd-vach]').forEach((e) => { e.style.width = (daHoc.length / 108 * 100).toFixed(1) + '%'; });
    D.dao.forEach(([k]) => {
      const n = daHoc.filter((s) => theoSlug[s].d === k).length;
      $$(`[data-hdd-dem="${k}"]`).forEach((e) => { e.textContent = n; });
      $$(`[data-hdd-vach-dao="${k}"]`).forEach((e) => { e.style.width = (n / 12 * 100).toFixed(1) + '%'; });
    });
    $$('[data-hdd-h]').forEach((a) => a.classList.toggle('da-hoc', !!t.hoc[a.dataset.hddH]));
    const tong = $('[data-hdd-tong]');
    if (tong && (daHoc.length || canOn.length)) tong.hidden = false;
    const tiep = $('[data-hdd-tiep]');
    if (tiep && t.cuoi && theoSlug[t.cuoi] && theoSlug[t.cuoi].u) {
      // Tiếp tục: huyệt kế tiếp chưa học trong cùng đạo, nếu không có thì huyệt vừa học
      const cung = H.filter((h) => h.d === theoSlug[t.cuoi].d && h.u);
      const ke = cung.find((h) => !t.hoc[h.s]) || theoSlug[t.cuoi];
      tiep.href = ke.u; tiep.textContent = 'Tiếp tục: ' + ke.n;
    }
    const ls = $('[data-hdd-ls]');
    if (ls && t.ls.length) {
      const chu = { hoc: 'Đã học', nho: 'Đã nhớ', chua: 'Cần ôn' };
      ls.innerHTML = t.ls.slice(0, 30).filter((x) => theoSlug[x[1]]).map(([luc, s, v]) => {
        const h = theoSlug[s];
        const ngay = new Date(luc).toLocaleString('vi-VN', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' });
        return `<li><time>${thoat(ngay)}</time> ${h.u ? `<a href="${thoat(h.u)}">${thoat(h.n)}</a>` : thoat(h.n)} <small>${thoat(chu[v] || '')}</small></li>`;
      }).join('') || '<li class="pl-ghi">Chưa có.</li>';
    }
  };
  const xoa = $('[data-hdd-xoa]');
  if (xoa) {
    let hoi = false;
    xoa.addEventListener('click', () => {
      if (!hoi) { hoi = true; xoa.textContent = 'Bấm lần nữa để xóa hẳn'; return; }
      try { localStorage.removeItem(KHOA); } catch {}
      xoa.textContent = 'Đã xóa'; hoi = false; veTienDo();
    });
  }

  /* ---- Danh sách huyệt: tìm theo tên (có/không dấu), mã, lọc theo đạo ---- */
  const kq = $('[data-hdd-kq]');
  if (kq) {
    const q = $('[data-hdd-q]');
    let loc = new URLSearchParams(location.search).get('dao') || '';
    const ve = () => {
      const t = docTD();
      const tu = bo(q.value.trim()); const ma = gon(q.value);
      const ds = H.filter((h) => (!loc || h.d === loc) && (!tu || bo(h.n).includes(tu) || (ma && (gon(h.m).includes(ma) || gon(h.w).includes(ma))) || bo(h.h || '').includes(tu)));
      $('[data-hdd-dem-kq]').textContent = `${ds.length} huyệt` + (loc ? ` · Đạo ${tenDao[loc]}` : '');
      kq.innerHTML = ds.map((h) => {
        const noi = `<span class="hdd-huyet__so">${String(h.so).padStart(2, '0')}</span><b>${thoat(h.n)}</b><small>${thoat(h.m)} · ${thoat(tenDao[h.d])}</small>`;
        return h.u ? `<li><a class="hdd-huyet${t.hoc[h.s] ? ' da-hoc' : ''}" href="${thoat(h.u)}">${noi}<i class="hdd-dau" aria-hidden="true"></i></a></li>`
          : `<li><div class="hdd-huyet hdd-huyet--cho">${noi}<em>Đang biên soạn</em></div></li>`;
      }).join('') || '<li class="pl-ghi">Không thấy huyệt nào. Thử gõ tên không dấu hoặc mã như GV20.</li>';
      $$('[data-hdd-loc]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.hddLoc === loc)));
    };
    q.addEventListener('input', ve);
    $$('[data-hdd-loc]').forEach((b) => b.addEventListener('click', () => { loc = b.dataset.hddLoc; ve(); }));
    ve();
  }

  /* ---- Thẻ nhớ ---- */
  const tn = $('[data-hdd-tn]');
  if (tn) {
    const p = new URLSearchParams(location.search);
    const chonDao = $('[data-hdd-tn-dao]');
    chonDao.value = p.get('dao') || '';
    let che = p.get('che') || 'tuan-tu';
    let bo_the = []; let i = 0; let diem = { nho: 0, chua: 0 };
    const the = $('[data-hdd-the]'); const lat = $('[data-hdd-lat]');
    const tron = (a) => { for (let k = a.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [a[k], a[j]] = [a[j], a[k]]; } return a; };
    const tao = () => {
      const t = docTD();
      bo_the = H.filter((h) => h.u && (!chonDao.value || h.d === chonDao.value));
      if (che === 'on-lai') bo_the = bo_the.filter((h) => t.nho[h.s] === 0);
      if (che === 'ngau-nhien' || che === 'kiem-tra') bo_the = tron(bo_the.slice());
      i = 0; diem = { nho: 0, chua: 0 };
      $$('[data-hdd-che]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.hddChe === che)));
      ve();
    };
    const mat = (h) => h.i ? `<img src="${thoat(h.i)}" alt="" loading="lazy">` : '<span class="hdd-the__hinh" aria-hidden="true">穴</span>';
    const ve = () => {
      const co = bo_the.length > 0;
      the.hidden = !co; $('[data-hdd-tn-nut]').hidden = !co; $('[data-hdd-tn-trong]').hidden = co;
      $('[data-hdd-tn-trong] p').textContent = che === 'on-lai' ? 'Không còn huyệt nào cần ôn. Lành lắm.' : 'Chưa có thẻ nào ở đây. Các huyệt đang được biên soạn và thẩm định trước khi đăng.';
      if (!co) { $('[data-hdd-tn-vi]').textContent = ''; return; }
      if (i >= bo_the.length) {
        the.hidden = true; $('[data-hdd-tn-nut]').hidden = true;
        $('[data-hdd-tn-vi]').innerHTML = `Xong một lượt ${bo_the.length} thẻ · nhớ ${diem.nho} · cần ôn ${diem.chua}. <button class="pl-chip" type="button" data-hdd-lai>Học lại</button>`;
        $('[data-hdd-lai]').addEventListener('click', tao);
        return;
      }
      const h = bo_the[i]; const t = docTD();
      const anTen = che === 'kiem-tra';
      $('[data-hdd-truoc]').innerHTML = `${mat(h)}<b>${anTen ? '· · ·' : thoat(h.n)}</b><small>${thoat(h.m)}${h.k ? ' · ' + thoat(h.k) : ''}</small>`
        + `<span class="hdd-the__hoi">${thoat(h.q || (anTen ? 'Huyệt có mã này tên là gì?' : ''))}</span>${h.at ? `<em class="hdd-the__at">${thoat(h.at)}</em>` : ''}<i class="hdd-the__go">Chạm để lật</i>`;
      $('[data-hdd-sau]').innerHTML = `<b>${thoat(h.n)}${h.h ? ` <span lang="zh">${thoat(h.h)}</span>` : ''}</b>`
        + (h.a ? `<p>${thoat(h.a)}</p>` : '') + (h.y ? `<p><span>Ý nghĩa tên</span>${thoat(h.y)}</p>` : '') + (h.t ? `<p><span>Thực hành cốt lõi</span>${thoat(h.t)}</p>` : '')
        + `<a href="${thoat(h.u)}">Đọc tám cửa →</a>`;
      the.classList.remove('lat');
      lat.setAttribute('aria-label', 'Lật thẻ ' + (anTen ? '' : h.n));
      $('[data-hdd-tn-vi]').textContent = `Thẻ ${i + 1}/${bo_the.length}` + (t.nho[h.s] === 1 ? ' · đã nhớ' : t.nho[h.s] === 0 ? ' · cần ôn' : '');
    };
    lat.addEventListener('click', (e) => { if (e.target.closest('a')) return; the.classList.toggle('lat'); });
    const chuyen = (b) => { i = Math.max(0, Math.min(bo_the.length, i + b)); ve(); };
    $('[data-hdd-truoc-the]').addEventListener('click', () => chuyen(-1));
    $('[data-hdd-sau-the]').addEventListener('click', () => chuyen(1));
    $('[data-hdd-nho]').addEventListener('click', () => { ghiViec(bo_the[i].s, 'nho'); diem.nho++; chuyen(1); });
    $('[data-hdd-chua]').addEventListener('click', () => { ghiViec(bo_the[i].s, 'chua'); diem.chua++; chuyen(1); });
    chonDao.addEventListener('change', tao);
    $$('[data-hdd-che]').forEach((b) => b.addEventListener('click', () => { che = b.dataset.hddChe; tao(); }));
    document.addEventListener('keydown', (e) => {
      if (e.target.closest('input,select,textarea') || the.hidden) return;
      if (e.key === 'ArrowRight') chuyen(1);
      else if (e.key === 'ArrowLeft') chuyen(-1);
      else if (e.key === ' ' && !e.target.closest('button')) { e.preventDefault(); the.classList.toggle('lat'); }
    });
    tao();
  }

  /* ---- Trang huyệt: xem từng cửa một (điện thoại đỡ phải kéo dài), ghi đã học ---- */
  const trang = $('[data-hdd-trang]');
  if (trang) {
    const slug = trang.dataset.hddTrang;
    ghiViec(slug, 'xem');
    const cua = $$('[data-hdd-cua]', trang); const chips = $$('[data-hdd-chip]');
    const di = $('[data-hdd-cua-di]'); let dang = 0;
    const mo = (k, cuon) => {
      dang = Math.max(0, cua.findIndex((c) => c.id === k));
      cua.forEach((c, j) => { c.hidden = j !== dang; });
      chips.forEach((a, j) => a.classList.toggle('dang', j === dang));
      $('[data-hdd-lui]').disabled = dang === 0; $('[data-hdd-toi]').disabled = dang === cua.length - 1;
      if (cuon) $('.hdd-chips').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    };
    if (cua.length) {
      di.hidden = false;
      chips.forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); history.replaceState(null, '', '#' + a.dataset.hddChip); mo(a.dataset.hddChip, true); }));
      $('[data-hdd-lui]').addEventListener('click', () => { mo(cua[dang - 1].id, true); history.replaceState(null, '', '#' + cua[dang].id); });
      $('[data-hdd-toi]').addEventListener('click', () => { mo(cua[dang + 1].id, true); history.replaceState(null, '', '#' + cua[dang].id); });
      mo(location.hash.slice(1) || cua[0].id, false);
      addEventListener('hashchange', () => { if (cua.some((c) => c.id === location.hash.slice(1))) mo(location.hash.slice(1), true); });
    }
    const xong = $('[data-hdd-xong]');
    const daXong = () => { xong.textContent = 'Đã học xong ✓'; xong.classList.add('vien'); $('[data-hdd-da-xong]').hidden = false; };
    if (docTD().hoc[slug]) daXong();
    xong.addEventListener('click', () => { ghiViec(slug, 'hoc'); daXong(); veTienDo(); });
  }

  veTienDo();
})();
