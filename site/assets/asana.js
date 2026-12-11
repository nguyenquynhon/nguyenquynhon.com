/* 84 Asana Yoga: lọc + tìm trong thư viện, ghi nhận cá nhân trên trang hồ sơ (localStorage, không đăng nhập). */
(function () {
  'use strict';
  var bo = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); };

  var luoi = document.getElementById('as-luoi');
  if (luoi) {
    var the = [].slice.call(luoi.querySelectorAll('.as-the'));
    var nut = [].slice.call(document.querySelectorAll('.as-loc__nut'));
    var o = document.getElementById('as-tim'), dem = document.getElementById('as-dem'), rong = document.getElementById('as-rong');
    var loc = 'tat-ca';
    the.forEach(function (t) { t._tim = bo(t.getAttribute('data-tim')); });
    var ve = function () {
      var q = bo(o.value.trim()), n = 0, so = /^\d+$/.test(q) ? String(parseInt(q, 10)) : '';
      the.forEach(function (t) {
        var hop = loc === 'tat-ca' || (' ' + t.getAttribute('data-nhom') + ' ').indexOf(' ' + loc + ' ') > -1 ||
          (' ' + t.getAttribute('data-tu-the') + ' ').indexOf(' ' + loc + ' ') > -1;
        if (hop && q) hop = so ? t.getAttribute('data-so') === so : t._tim.indexOf(q) > -1;
        t.hidden = !hop; if (hop) n++;
      });
      dem.textContent = 'Đang hiện ' + n + ' / 84 tư thế';
      rong.hidden = n > 0;
    };
    var chon = function (k) {
      loc = k;
      nut.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-loc') === k ? 'true' : 'false'); });
      ve();
    };
    nut.forEach(function (b) { b.addEventListener('click', function () { chon(b.getAttribute('data-loc')); }); });
    o.addEventListener('input', ve);
    [].forEach.call(document.querySelectorAll('[data-den-loc]'), function (b) {
      b.addEventListener('click', function () {
        chon(b.getAttribute('data-den-loc'));
        document.getElementById('thu-vien-asana').scrollIntoView({ behavior: 'smooth' });
      });
    });
    ve();
  }

  var gn = document.querySelector('.as-ghi-nhan');
  if (gn) {
    var KHOA = 'asana-v1', id = gn.getAttribute('data-asana'), kho = {};
    try { kho = JSON.parse(localStorage.getItem(KHOA)) || {}; } catch (e) { kho = {}; }
    var cua = kho[id] || {};
    [].forEach.call(gn.querySelectorAll('[data-k]'), function (el) {
      var k = el.getAttribute('data-k');
      if (el.type === 'checkbox') el.checked = !!cua[k]; else el.value = cua[k] || '';
      el.addEventListener('change', function () {
        cua[k] = el.type === 'checkbox' ? el.checked : el.value;
        kho[id] = cua;
        try { localStorage.setItem(KHOA, JSON.stringify(kho)); } catch (e) { /* trình duyệt chặn lưu: bỏ qua */ }
      });
    });
  }
})();
