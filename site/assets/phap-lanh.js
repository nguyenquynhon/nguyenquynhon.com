/* Thế giới Pháp Lành (05/12/2026): tìm theo nhu cầu + ô được chạm sáng vàng.
   Chưa có pháp nào được đăng: tìm kiếm trả về các lối chăm sóc phù hợp. */
(function () {
  'use strict';
  var giam = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Ô được chạm: sáng vàng, các ô cùng lưới lắng xuống, rồi mới chuyển trang
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.pl-o');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target) return;
    var cha = a.parentElement;
    document.querySelectorAll('.pl-o.chon').forEach(function (x) { x.classList.remove('chon'); });
    document.querySelectorAll('.co-chon').forEach(function (x) { x.classList.remove('co-chon'); });
    a.classList.add('chon');
    if (cha) cha.classList.add('co-chon');
    if (giam) return;
    e.preventDefault();
    setTimeout(function () { location.href = a.href; }, 260);
  }, true);
  // Quay lại bằng nút trở về: bỏ trạng thái mờ
  window.addEventListener('pageshow', function () {
    document.querySelectorAll('.co-chon').forEach(function (x) { x.classList.remove('co-chon'); });
  });

  var kq = document.querySelector('[data-pl-kq]');
  var D = window.PL_DU_LIEU;
  if (!kq || !D) return;

  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var bo = function (s) { return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase().replace(/\s+/g, ' ').trim(); };
  var thuong = function (s) { return String(s).toLowerCase().replace(/\s+/g, ' ').trim(); };
  var co = function (van, cum) { return (' ' + van + ' ').indexOf(' ' + cum + ' ') >= 0; };
  // Mọi chữ của câu tìm đều có trong văn bản (tính theo từng chữ, không tính nửa chữ)
  var du = function (van, cum) { return cum.split(' ').every(function (w) { return co(van, w); }); };

  function tim(q) {
    var phan = q.split(/[,;.]+/).map(function (x) { return x.trim(); }).filter(Boolean);
    var coDau = function (x) { return thuong(x) !== bo(x); };
    var lam = function (s) { return thuong(s).replace(/[^\p{L}\p{N} ]/gu, ' ').replace(/\s+/g, ' ').trim(); };
    var lamBo = function (s) { return bo(s).replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim(); };
    var ra = [];
    D.loi.forEach(function (l) {
      var vanDau = lam(l[1] + ' ' + l[2] + ' ' + l[3].join(' '));
      var vanBo = lamBo(l[1] + ' ' + l[2] + ' ' + l[3].join(' ')) + ' ' + l[4];
      var trung = phan.some(function (p) {
        var pb = lamBo(p);
        if (!pb) return false;
        if (coDau(p) ? du(vanDau, lam(p)) : du(vanBo, pb)) return true;
        return Object.keys(D.dong_nghia).some(function (k) { return co(pb, k) && co(vanBo, D.dong_nghia[k]); });
      });
      if (trung) ra.push(l);
    });
    return ra;
  }

  function ve(q) {
    var o = document.getElementById('pl-q');
    if (o) o.value = q;
    if (!q.trim()) { kq.innerHTML = ''; return; }
    var qb = bo(q), h = '';
    if (D.co_do.some(function (c) { return co(qb.replace(/[^a-z0-9 ]/g, ' '), c); })) {
      h += '<div class="pl-canh-bao" role="alert"><b>Điều bạn mô tả có thể cần bác sĩ khám ngay.</b> Nếu đang đau ngực, khó thở dữ dội, yếu liệt, méo miệng, sốt cao hay ngất, hãy gọi <a href="tel:115">115</a> hoặc đến cơ sở y tế gần nhất. Pháp Lành không thay thế chẩn đoán và điều trị y khoa.</div>';
    }
    var loi = tim(q);
    h += '<p class="pl-ghi">Pháp phù hợp: chưa có pháp đã duyệt. Các pháp đang được biên soạn và sẽ được duyệt trước khi đăng.</p>';
    if (loi.length) {
      h += '<h2 class="pl-h3" style="margin-top:22px">Lối chăm sóc gần với điều bạn cần</h2><div class="pl-loi-luoi">' + loi.map(function (l) {
        var huy = document.querySelector('[data-pl-huy="' + l[0] + '"]');
        return '<a class="pl-o pl-loi-the" href="/phap-lanh/loi/' + esc(l[0]) + '/">' + (huy ? huy.innerHTML : '') + '<h3>' + esc(l[1]) + '</h3><p>' + esc(l[2]) + '</p></a>';
      }).join('') + '</div>';
    } else {
      h += '<p class="pl-dan" style="margin-top:18px">Chưa tìm thấy lối nào khớp với "' + esc(q) + '". Bạn thử gõ cách khác, hoặc xem <a href="/phap-lanh/#tam-loi">Tám lối chăm sóc</a>.</p>';
    }
    kq.innerHTML = h;
  }

  var form = document.querySelector('[data-pl-tim]');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = (document.getElementById('pl-q') || {}).value || '';
    history.replaceState(null, '', '?q=' + encodeURIComponent(q));
    ve(q);
  });
  ve(new URLSearchParams(location.search).get('q') || '');
})();
