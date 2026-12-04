/* Tìm kiếm toàn web (04/12/2026): đọc chỉ mục /tim-kiem/chi-muc.json do build.py sinh ra,
   tìm ngay trên trình duyệt, không cần máy chủ. Gõ có dấu hay không dấu đều được. */
(() => {
  const o = document.getElementById('tk-o'), kq = document.querySelector('[data-tk-kq]'), dem = document.querySelector('.tk__dem');
  if (!o || !kq) return;
  const bo = (x) => (x || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
  const thoat = (x) => x.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let ds = [];
  const doan = (chu, tu) => {
    const b = bo(chu), i = b.indexOf(tu);
    if (i < 0) return '';
    const dau = Math.max(0, i - 70), cuoi = Math.min(chu.length, i + tu.length + 110);
    return (dau ? '… ' : '') + thoat(chu.slice(dau, i)) + '<mark>' + thoat(chu.slice(i, i + tu.length)) + '</mark>' + thoat(chu.slice(i + tu.length, cuoi)) + (cuoi < chu.length ? ' …' : '');
  };
  const tim = () => {
    const q = o.value.trim();
    history.replaceState(null, '', q ? '?q=' + encodeURIComponent(q) : location.pathname);
    kq.innerHTML = '';
    if (!q) { dem.textContent = ''; return; }
    const tu = bo(q).split(/\s+/).filter(Boolean);
    const diem = ds.map((t) => {
      let d = 0;
      for (const x of tu) {
        const a = (t._t.includes(x) ? 6 : 0) + (t._h.includes(x) ? 3 : 0) + (t._m.includes(x) ? 2 : 0) + (t._c.includes(x) ? 1 : 0);
        if (!a) return [t, 0];
        d += a;
      }
      const cum = tu.join(' ');
      if (tu.length > 1 && (t._t + ' ' + t._h + ' ' + t._c).includes(cum)) d += 12;
      return [t, d];
    }).filter(([, d]) => d > 0).sort((a, b) => b[1] - a[1]);
    dem.textContent = diem.length ? `${diem.length} trang có “${q}”.` : `Chưa thấy trang nào có “${q}”. Bạn thử từ khác ngắn hơn, hoặc hỏi qua Zalo 0915.472.315.`;
    const nhom = {};
    diem.forEach(([t]) => (nhom[t.k] = nhom[t.k] || []).push(t));
    for (const [k, cac] of Object.entries(nhom)) {
      const h = document.createElement('section'); h.className = 'tk__nhom';
      h.innerHTML = `<h2>${thoat(k)}</h2>` + cac.map((t) => `<a class="tk__the" href="${t.u}"><b>${thoat(t.t)}</b><span>${(doan(t.c, tu.join(' ')) || doan(t.c, tu[0])) || thoat(t.m)}</span><small>${t.u}</small></a>`).join('');
      kq.appendChild(h);
    }
  };
  let hen;
  o.addEventListener('input', () => { clearTimeout(hen); hen = setTimeout(tim, 160); });
  o.form.addEventListener('submit', (e) => { e.preventDefault(); tim(); });
  fetch('/tim-kiem/chi-muc.json').then((r) => r.json()).then((d) => {
    ds = d.map((t) => Object.assign(t, { _t: bo(t.t), _h: bo(t.h.join(' ')), _m: bo(t.m), _c: bo(t.c) }));
    const q = new URLSearchParams(location.search).get('q');
    if (q) { o.value = q; tim(); }
    o.focus();
  }).catch(() => { dem.textContent = 'Chưa tải được chỉ mục tìm kiếm. Bạn tải lại trang giúp tôi.'; });
})();
