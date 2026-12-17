/* Sổ tay hôm nay (17/12/2026): ghi nhanh một dòng sau khi tập, lưu trên máy (localStorage 'dnt-so-tay-nhanh').
   Mỗi mục: { id, title, date, note }. Không gửi đi đâu.
   - form[data-luu-nhanh] (trang bài thực hành, widget Thực hành hôm nay): lưu một mục
   - [data-so-tay-nhanh] (Sổ tay): hiện danh sách, xóa từng mục
   - [data-th-hom-nay] (trang chủ): chọn cảm giác → thở theo vòng SVG → ghi một dòng */
(function () {
  'use strict';
  var KHOA = 'dnt-so-tay-nhanh';
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  function doc() { try { var d = JSON.parse(localStorage.getItem(KHOA) || '[]'); return Array.isArray(d) ? d : []; } catch (e) { return []; } }
  function ghi(ds) { try { localStorage.setItem(KHOA, JSON.stringify(ds.slice(0, 365))); return true; } catch (e) { return false; } }
  function homNay() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function luu(id, title, note) {
    var ds = doc();
    ds.unshift({ id: String(id || ''), title: String(title || ''), date: homNay(), note: String(note || '').slice(0, 200) });
    return ghi(ds);
  }
  window.DNT_SO_TAY = { doc: doc, luu: luu };

  document.querySelectorAll('form[data-luu-nhanh]').forEach(function (f) {
    var bao = f.querySelector('[data-luu-bao]');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var o = f.querySelector('[name="note"]');
      var ok = luu(f.getAttribute('data-id'), f.getAttribute('data-title'), o ? o.value.trim() : '');
      if (bao) bao.innerHTML = ok ? 'Đã lưu vào Sổ tay hôm nay. <a href="/thuc-hanh/so-tay/#so-tay-nhanh">Xem Sổ tay →</a>' : 'Trình duyệt đang chặn lưu trên máy (chế độ ẩn danh?). Bạn vẫn có thể tiếp tục thực hành.';
      if (ok && o) o.value = '';
    });
  });

  var ngayDep = function (s) { var p = String(s).split('-'); return p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : s; };
  document.querySelectorAll('[data-so-tay-nhanh]').forEach(function (o) {
    function ve() {
      var ds = doc();
      o.innerHTML = ds.length ? '<ul class="stn-ds">' + ds.map(function (x, i) {
        return '<li><span class="stn-ngay">' + esc(ngayDep(x.date)) + '</span><b>' + esc(x.title) + '</b>' + (x.note ? '<span>' + esc(x.note) + '</span>' : '') +
          '<button type="button" class="stn-xoa" data-i="' + i + '" aria-label="Xóa ghi chép ngày ' + esc(ngayDep(x.date)) + '">Xóa</button></li>';
      }).join('') + '</ul>' : '<p class="pe-ghi">Chưa có ghi chép nào. Sau mỗi bài thực hành, bấm “Lưu vào Sổ tay hôm nay” để ghi lại một dòng.</p>';
    }
    o.addEventListener('click', function (e) {
      var b = e.target.closest('.stn-xoa'); if (!b) return;
      var ds = doc(); ds.splice(+b.getAttribute('data-i'), 1); ghi(ds); ve();
    });
    ve();
  });

  // ---------- Thực hành hôm nay (trang chủ) ----------
  var giam = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-th-hom-nay]').forEach(function (w) {
    var buoc = w.querySelectorAll('[data-thn-buoc]'), vong = w.querySelector('[data-thn-vong]'), chu = w.querySelector('[data-thn-chu]'),
      dem = w.querySelector('[data-thn-dem]'), f = w.querySelector('form[data-luu-nhanh]'), chon = '', hen = null;
    function sang(n) { buoc.forEach(function (b) { b.hidden = b.getAttribute('data-thn-buoc') !== String(n); }); }
    function tho(nhip, xong) {
      var i = 0, pha = 0, HIT = 4000, THO = 6000;
      function buocTho() {
        if (i >= nhip) { xong(); return; }
        var hit = pha === 0;
        chu.textContent = hit ? 'Hít vào' : 'Thở ra';
        dem.textContent = 'Nhịp ' + (i + 1) + ' / ' + nhip;
        if (vong && !giam) { vong.style.transitionDuration = (hit ? HIT : THO) + 'ms'; vong.style.transform = hit ? 'scale(1)' : 'scale(.62)'; }
        hen = setTimeout(function () { if (!hit) i++; pha = 1 - pha; buocTho(); }, hit ? HIT : THO);
      }
      buocTho();
    }
    w.addEventListener('click', function (e) {
      var c = e.target.closest('[data-thn-cam]');
      if (c) {
        chon = c.getAttribute('data-thn-cam');
        w.querySelectorAll('[data-thn-cam]').forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
        if (f) { f.setAttribute('data-title', 'Thực hành hôm nay · ' + chon); }
        sang(2); clearTimeout(hen);
        w.querySelectorAll('[data-thn-cho]').forEach(function (g) { g.hidden = g.getAttribute('data-thn-cho') !== chon; });
        tho(+(w.getAttribute('data-thn-nhip') || 6), function () { chu.textContent = 'Xong'; dem.textContent = 'Đủ 1 phút'; if (vong) vong.style.transform = 'scale(.62)'; sang(3); });
        return;
      }
      if (e.target.closest('[data-thn-bo]')) { clearTimeout(hen); chu.textContent = 'Xong'; if (vong) vong.style.transform = 'scale(.62)'; sang(3); }
      if (e.target.closest('[data-thn-lai]')) { clearTimeout(hen); chu.textContent = 'Sẵn sàng'; dem.textContent = 'Hít 4 · thở 6'; sang(1); }
    });
  });
})();
