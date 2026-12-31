/* Tự khám phá tạng thể Âm Dương (Thầy Nhơn giao 31/12/2026). Tính ngay trên máy người xem, không gửi đi đâu.
   Bên nào nhiều hơn từ 3 câu thì nghiêng về bên đó; chênh ít hơn 3: cả hai bên đều từ 4 câu là "cả hai", còn lại là "cân bằng".
   Ăn uống theo riêng bốn câu nóng lạnh (data-lanh), chênh từ 2 câu. */
(() => {
  const g = document.querySelector('[data-tta]');
  if (!g) return;
  const KHO = 'tta-am-duong';
  const mat = [...g.querySelectorAll('.tta-mat')], cau = [...g.querySelectorAll('.tta-cau')];
  let chon = [], sua = false, cho = 0;
  try { chon = JSON.parse(sessionStorage.getItem(KHO)) || []; } catch { /* không lưu được thì thôi */ }
  if (!Array.isArray(chon)) chon = [];
  const xong = () => cau.every((_, i) => chon[i]);
  const TEN = { am: 'Âm', duong: 'Dương', giua: 'Ở giữa' };

  const tinh = () => {
    const dem = (ben, ds) => ds.filter((i) => chon[i] === ben).length;
    const het = cau.map((_, i) => i), lanh = het.filter((i) => 'lanh' in cau[i].dataset);
    const a = dem('am', het), d = dem('duong', het), la = dem('am', lanh), ld = dem('duong', lanh);
    const kq = a - d >= 3 ? 'am' : d - a >= 3 ? 'duong' : a >= 4 && d >= 4 ? 'ca-hai' : 'can-bang';
    const an = la - ld >= 2 ? 'am' : ld - la >= 2 ? 'duong' : 'can-bang';
    g.querySelectorAll('[data-kq]').forEach((x) => { x.hidden = x.dataset.kq !== kq; });
    g.querySelectorAll('[data-an]').forEach((x) => { x.hidden = x.dataset.an !== an; });
    const so = { am: a, giua: cau.length - a - d, duong: d };
    g.querySelectorAll('[data-so-net]').forEach((x) => { x.textContent = so[x.dataset.soNet]; });
    g.querySelectorAll('[data-thanh]').forEach((x) => { x.style.flexGrow = so[x.dataset.thanh]; });
    g.querySelectorAll('[data-net]').forEach((x) => { const b = chon[x.dataset.net]; x.dataset.la = b; x.querySelector('b').textContent = TEN[b]; });
  };

  const hien = (id, chuyen) => {
    clearTimeout(cho);
    const i = cau.findIndex((c) => c.id === id);
    if (!mat.some((m) => m.id === id)) id = 'bat-dau';
    else if (i > 0 && !chon[i - 1]) id = 'bat-dau';           // mở thẳng giữa chừng mà chưa trả lời câu trước
    else if (i < 0 && id !== 'bat-dau' && !xong()) id = 'bat-dau';
    if (i < 0) sua = false;
    if (i < 0 && xong()) tinh();
    mat.forEach((m) => { m.hidden = m.id !== id; });
    const m = document.getElementById(id);
    g.dataset.mat = id;
    m.querySelectorAll('[data-ben]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.ben === chon[i])));
    if (chuyen) {
      scrollTo(0, 0);
      [...m.querySelectorAll('[tabindex="-1"]')].find((x) => x.offsetParent)?.focus({ preventScroll: true });
    }
  };
  const toi = (id) => { history.pushState(null, '', `#${id}`); hien(id, true); };
  const luu = () => { try { sessionStorage.setItem(KHO, JSON.stringify(chon)); } catch { /* như trên */ } };

  g.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    const i = cau.findIndex((c) => c.contains(b));
    if (b.dataset.ben) {
      chon[i] = b.dataset.ben; luu();
      b.parentNode.querySelectorAll('[data-ben]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      clearTimeout(cho);
      const ke = sua ? 'tung-net' : i + 1 < cau.length ? cau[i + 1].id : 'ket-qua';
      cho = setTimeout(() => toi(ke), 260);                    // kịp thấy ô vừa chọn sáng lên
    } else if ('lui' in b.dataset) toi(sua ? 'tung-net' : i ? cau[i - 1].id : 'bat-dau');
    else if (b.dataset.net) { toi(cau[b.dataset.net].id); sua = true; }
    else if ('lamLai' in b.dataset) { chon = []; luu(); toi('cau-1'); }
    else if (b.dataset.toi) toi(b.dataset.toi);
  });
  addEventListener('popstate', () => hien(location.hash.slice(1) || 'bat-dau', true));
  hien(location.hash.slice(1) || 'bat-dau', false);
})();
