/* 84 Asana Yoga: lọc Thân/Tâm/Trí × Cơ bản/Nâng cao, tư thế, tình trạng xác minh, tìm kiếm không dấu;
   hai chế độ xem Cộng đồng / Chuyên môn; ghi nhận cá nhân (localStorage, không đăng nhập). */
(function () {
  'use strict';
  var bo = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); };
  var co = function (ds, x) { return (' ' + ds + ' ').indexOf(' ' + x + ' ') > -1; };

  var luoi = document.getElementById('as-luoi');
  if (luoi) {
    var the = [].slice.call(luoi.querySelectorAll('.as-the'));
    var o = document.getElementById('as-tim'), dem = document.getElementById('as-dem'), rong = document.getElementById('as-rong'), mt = document.getElementById('as-mo-ta');
    var loc = { mien: '', cap: '', 'tu-the': '', xm: '' };
    var TEN = { THAN: 'Thân', TAM: 'Tâm', TRI: 'Trí' }, CAP = { basic: 'Cơ bản', advanced: 'Nâng cao' };
    the.forEach(function (t) { t._tim = bo(t.getAttribute('data-tim')); });
    var ve = function () {
      var q = bo(o.value.trim()), n = 0, so = /^\d+$/.test(q) ? String(parseInt(q, 10)) : '';
      the.forEach(function (t) {
        var hop = (!loc.mien || t.getAttribute('data-mien') === loc.mien) && (!loc.cap || co(t.getAttribute('data-cap'), loc.cap)) &&
          (!loc['tu-the'] || co(t.getAttribute('data-tu-the'), loc['tu-the'])) && (!loc.xm || t.getAttribute('data-xm') === loc.xm);
        if (hop && q) hop = so ? t.getAttribute('data-so') === so : t._tim.indexOf(q) > -1;
        t.hidden = !hop; if (hop) n++;
      });
      dem.textContent = n + ' kết quả';
      rong.hidden = n > 0;
      // Khối mô tả thư viện con đang chọn (theo cách Thầy gợi ý: chọn nhóm rồi chọn cấp)
      var html = '';
      if (loc.mien) {
        var ds = (window.AS_TVC || []).filter(function (s) { return s.mien === loc.mien && (!loc.cap || s.cap === loc.cap); });
        html = ds.map(function (s) { return '<div class="as-mo-ta__o as-mo-ta__o--' + s.mien.toLowerCase() + '"><b>' + s.ma + ' · ' + s.ten + '</b><span>' + s.phu + ' · ' + s.muc + '</span></div>'; }).join('');
      } else if (loc.cap) {
        html = '<div class="as-mo-ta__o"><b>' + CAP[loc.cap] + '</b><span>' + (loc.cap === 'basic' ? 'Có thể hướng dẫn sau khi người học được sàng lọc, có điều chỉnh và giảm tải phù hợp.' : 'Đòi hỏi năng lực vận động, sức mạnh, thăng bằng, phối hợp hoặc kiểm soát tốt hơn.') + '</span></div>';
      }
      mt.innerHTML = html;
    };
    var bam = function (nhom, gt) {
      loc[nhom] = gt;
      [].forEach.call(document.querySelectorAll('[data-nhom-loc="' + nhom + '"]'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-gia-tri') === gt ? 'true' : 'false'); });
      ve();
    };
    [].forEach.call(document.querySelectorAll('[data-nhom-loc]'), function (b) {
      b.addEventListener('click', function () { bam(b.getAttribute('data-nhom-loc'), b.getAttribute('data-gia-tri')); });
    });
    [].forEach.call(document.querySelectorAll('[data-chon]'), function (s) {
      s.addEventListener('change', function () { loc[s.getAttribute('data-chon')] = s.value; ve(); });
    });
    [].forEach.call(document.querySelectorAll('[data-den-mien]'), function (b) {
      b.addEventListener('click', function () { bam('mien', b.getAttribute('data-den-mien')); document.getElementById('thu-vien-asana').scrollIntoView({ behavior: 'smooth' }); });
    });
    o.addEventListener('input', ve);
    ve();
  }

  // Hai chế độ xem trên trang hồ sơ
  var tab = [].slice.call(document.querySelectorAll('.as-che-do [role=tab]'));
  tab.forEach(function (b) {
    b.addEventListener('click', function () {
      tab.forEach(function (x) {
        var chon = x === b;
        x.setAttribute('aria-selected', chon ? 'true' : 'false');
        document.getElementById(x.getAttribute('aria-controls')).hidden = !chon;
      });
    });
  });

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
