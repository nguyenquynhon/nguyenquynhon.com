/* Thế giới Pháp Lành (05/12/2026): tìm theo nhu cầu + ô được chạm sáng vàng.
   P2: danh sách pháp đã đăng lấy từ /api/phap-lanh/phap (lối, nhóm, nổi bật, tìm kiếm),
   và phần "Thực hành cùng trang" ở trang một pháp. */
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

  var esc0 = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  // ---------- Pháp đã đăng ----------
  var phapHua = null;
  function layPhap() {
    if (!phapHua) phapHua = fetch('/api/phap-lanh/phap').then(function (r) { return r.ok ? r.json() : { phap: [] }; })
      .then(function (d) { return d.phap || []; }).catch(function () { return []; });
    return phapHua;
  }
  window.PL_LAY_PHAP = layPhap;
  var theP = function (p) {
    return '<a class="pl-o pl-the-phap" href="/thuc-hanh/phap/' + esc0(p.ma) + '/"><small>' + esc0(p.ma) + (p.thoi_luong ? ' · ' + p.thoi_luong + ' phút' : '') +
      (p.muc_do ? ' · ' + esc0(p.muc_do) : '') + '</small><b>' + esc0(p.ten) + '</b>' + (p.phu_de ? '<span>' + esc0(p.phu_de) + '</span>' : '') + '</a>';
  };
  var oDs = document.querySelectorAll('[data-pl-ds]');
  var oCham = document.querySelectorAll('a.pl-nhom-o, [data-pl-dem]');
  if (oDs.length || oCham.length) layPhap().then(function (ds) {
    if (!ds.length) return;
    var dem = {};
    ds.forEach(function (p) { dem[p.nhom] = (dem[p.nhom] || 0) + 1; });
    oDs.forEach(function (o) {
      var k = o.getAttribute('data-pl-ds').split(':');
      var chon = k[0] === 'moi' ? ds.slice(0, 6) : ds.filter(function (p) { return k[0] === 'nhom' ? p.nhom === k[1] : p.loi.indexOf(k[1]) >= 0; });
      if (k[0] === 'nhom') chon.sort(function (a, b) { return a.ma < b.ma ? -1 : 1; });
      if (!chon.length) return;
      o.innerHTML = '<div class="pl-luoi-phap">' + chon.map(theP).join('') + '</div>';
      if (k[0] === 'nhom') {  // bớt ô "Đang biên soạn" tương ứng
        var trong = document.querySelectorAll('.pl-luoi-trong .pl-o-trong');
        for (var i = 0; i < Math.min(chon.length, trong.length); i++) trong[trong.length - 1 - i].remove();
      }
    });
    document.querySelectorAll('[data-pl-dem]').forEach(function (x) { x.textContent = dem[x.getAttribute('data-pl-dem')] || 0; });
    document.querySelectorAll('a.pl-nhom-o').forEach(function (a) {
      var m = (a.getAttribute('href') || '').match(/nhom\/([a-z-]+)/);
      var n = m ? dem[m[1]] || 0 : 0;
      if (!n) return;
      var sm = a.querySelector('small'); if (sm) sm.textContent = n + '/12';
      a.querySelectorAll('.pl-cham circle').forEach(function (c, i) { if (i < n) c.setAttribute('fill', '#F3D386'); });
    });
  });

  // ---------- Thực hành cùng trang (trang một pháp) ----------
  var tap = document.querySelector('[data-pl-tap]');
  var dl = document.getElementById('pl-phap-du-lieu');
  if (tap && dl) (function () {
    var P; try { P = JSON.parse(dl.textContent); } catch (e) { return; }
    var nut = tap.querySelector('[data-pl-bat-dau]'), khung = tap.querySelector('[data-pl-khung-tap]');
    var i = 0, dong = null, con = 0, batDau = 0;
    // Thực hành pháp: nhạc nền trang tạm dừng, chuyển sang nhạc riêng (main.js, sự kiện 'am-rieng')
    var amPhap = function (loai) { document.dispatchEvent(new CustomEvent('am-rieng', { detail: { loai: loai } })); };
    function ve() {
      clearInterval(dong);
      var b = P.buoc[i], cuoi = i === P.buoc.length - 1;
      var can = b.bat_buoc ? (b.toi_thieu_giay || 0) : 0;
      con = b.giay || 0;
      khung.innerHTML = '<p class="pl-tap__so">Bước ' + (i + 1) + ' / ' + P.buoc.length + (b.bat_buoc ? '' : ' · không bắt buộc') + '</p>' +
        '<div class="pl-tap__chu">' + esc0(b.noi_dung).replace(/\n/g, '<br>') + '</div>' +
        (con ? '<p class="pl-tap__dong" aria-live="polite" data-dong></p>' : '') +
        '<div class="pl-tap__nut">' + (i ? '<button type="button" class="pl-nut pl-nut--vien" data-lui>← Bước trước</button>' : '') +
        '<button type="button" class="pl-nut pl-nut--vang" data-toi>' + (cuoi ? 'Hoàn thành' : 'Bước tiếp →') + '</button>' +
        '<button type="button" class="pl-nut pl-nut--vien" data-dung>Dừng</button></div>';
      var toi = khung.querySelector('[data-toi]'), oD = khung.querySelector('[data-dong]');
      var tu = Date.now();
      function nhip() {
        var qua = Math.floor((Date.now() - tu) / 1000);
        if (oD) { var c = Math.max(con - qua, 0); oD.textContent = c ? Math.floor(c / 60) + ':' + String(c % 60).padStart(2, '0') : 'Đủ thời gian gợi ý'; }
        var cho = Math.max(can - qua, 0);
        toi.disabled = cho > 0;
        if (cho > 0) toi.title = 'Còn ' + cho + ' giây tối thiểu cho bước này'; else toi.removeAttribute('title');
      }
      nhip(); dong = setInterval(nhip, 500);
      toi.addEventListener('click', function () { if (cuoi) return xong(); i++; ve(); });
      var lui = khung.querySelector('[data-lui]'); if (lui) lui.addEventListener('click', function () { i--; ve(); });
      khung.querySelector('[data-dung]').addEventListener('click', function () { clearInterval(dong); khung.hidden = true; nut.hidden = false; amPhap(null); });
    }
    function xong() {
      clearInterval(dong); amPhap(null);
      var phut = Math.max(1, Math.round((Date.now() - batDau) / 60000));
      khung.innerHTML = '<p class="pl-tap__so">Đã đi hết các bước</p><div class="pl-tap__chu">Cảm ơn bạn đã dành khoảng ' + phut +
        ' phút cho chính mình. Mời bạn ngồi yên thêm một chút, đọc câu hỏi quán chiếu bên dưới.</div>' +
        '<div class="pl-tap__nut"><a class="pl-nut pl-nut--vang" href="#quan-chieu">Câu hỏi quán chiếu ↓</a><button type="button" class="pl-nut pl-nut--vien" data-lai>Thực hành lại</button></div>';
      khung.querySelector('[data-lai]').addEventListener('click', bat);
    }
    function bat() { amPhap('phap'); i = 0; batDau = Date.now(); nut.hidden = true; khung.hidden = false; ve(); khung.scrollIntoView({ block: 'nearest' }); }
    if (!P.buoc.length) { nut.disabled = true; return; }
    nut.addEventListener('click', bat);
  })();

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
      h += '<div class="pl-canh-bao" role="alert"><b>Điều bạn mô tả có thể cần bác sĩ khám ngay.</b> Nếu đang đau ngực, khó thở dữ dội, yếu liệt, méo miệng, sốt cao hay ngất, hãy gọi <a href="tel:115">115</a> hoặc đến cơ sở y tế gần nhất. Các bài thực hành không thay thế chẩn đoán và điều trị y khoa.</div>';
    }
    var loi = tim(q);
    var phan = q.split(/[,;.]+/).map(function (x) { return x.trim(); }).filter(Boolean);
    var qp = bo(q).replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
    var maLoi = loi.map(function (l) { return l[0]; });
    var phap = (D.phap || []).filter(function (p) {
      var van = bo([p.ma, p.ten, p.phu_de, p.tu_khoa].join(' ')).replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ');
      return (qp && du(van, qp)) || p.loi.some(function (k) { return maLoi.indexOf(k) >= 0; });
    });
    // Bài thực hành đã duyệt (17/12/2026): so không dấu trên tên, nhãn và từ khóa
    var bai = (D.bai || []).filter(function (x) {
      var van = ' ' + x.tu + ' ';
      return phan.some(function (p) {
        var pb = bo(p).replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
        if (!pb) return false;
        if (pb.split(' ').every(function (w) { return van.indexOf(' ' + w + ' ') >= 0; })) return true;
        return Object.keys(D.dong_nghia).some(function (k) { return co(pb, k) && van.indexOf(' ' + D.dong_nghia[k] + ' ') >= 0; });
      });
    });
    if (bai.length) h += '<h2 class="pl-h3" style="margin-top:22px">Bài thực hành phù hợp</h2><div class="pl-luoi-phap">' + bai.map(function (x) {
      return '<a class="pl-o pl-the-phap" href="' + esc(x.url) + '"><small>' + esc(x.lv) + (x.phut ? ' · ' + x.phut + ' phút' : '') + '</small><b>' + esc(x.ten) + '</b><span>' + esc(x.phu) + '</span></a>';
    }).join('') + '</div>';
    if (phap.length) h += '<h2 class="pl-h3" style="margin-top:22px">Thực hành gợi ý · Pháp lành</h2><div class="pl-luoi-phap">' + phap.map(theP).join('') + '</div>';
    if (!bai.length && !phap.length) h += '<p class="pl-dan" style="margin-top:18px">Chưa có bài thực hành riêng cho điều này. Bạn xem <a href="/thuc-hanh/bai-thuc-hanh/">các bài thực hành đang mở</a>, hoặc thử một gợi ý bên trên.</p>';
    if (loi.length) {
      h += '<h2 class="pl-h3" style="margin-top:22px">Lối chăm sóc gần với điều bạn cần</h2><div class="pl-loi-luoi">' + loi.map(function (l) {
        var huy = document.querySelector('[data-pl-huy="' + l[0] + '"]');
        return '<a class="pl-o pl-loi-the" href="/thuc-hanh/loi/' + esc(l[0]) + '/">' + (huy ? huy.innerHTML : '') + '<h3>' + esc(l[1]) + '</h3><p>' + esc(l[2]) + '</p></a>';
      }).join('') + '</div>';
    } else {
      h += '<p class="pl-dan" style="margin-top:18px">Chưa tìm thấy lối nào khớp với "' + esc(q) + '". Bạn thử gõ cách khác, hoặc xem <a href="/thuc-hanh/thu-muc-tam/#tam-loi">Tám lối chăm sóc</a>.</p>';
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
  var q0 = new URLSearchParams(location.search).get('q') || '';
  ve(q0);
  layPhap().then(function (ds) { D.phap = ds; if (ds.length) ve((document.getElementById('pl-q') || {}).value || q0); });
})();
