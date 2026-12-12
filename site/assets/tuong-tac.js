/* Ba nút cuối bài viết (Thầy 12/12/2026): Yêu thích · Chia sẻ · Lưu để đọc lại.
   - Số hiện ra là số NGƯỜI (theo thiết bị): mỗi thiết bị chỉ tính một lần mỗi bài, mỗi nút.
   - "Chia sẻ" đếm số người bấm nút chia sẻ trên web, không phải số chia sẻ thật trên Facebook/Zalo.
   - Bài đã lưu nằm trên máy (localStorage); nếu đã đăng nhập tài khoản Thực hành thì đồng bộ thêm lên tài khoản.
   - Không gửi tên, số điện thoại, email. Mã thiết bị là chuỗi ngẫu nhiên do trình duyệt tự tạo.
   Khối HTML do hàm nut_tuong_tac() trong build.py sinh ra. Danh sách bài đã lưu: [data-bai-da-luu] (Sổ tay thực hành). */
(function () {
  'use strict';
  var API = '/api/tuong-tac', API_TK = '/api/thuc-hanh/bai-luu', K_MAY = 'dnt-may', K_LUU = 'dnt-bai-luu', K_TOI = 'dnt-tuong-tac';

  function doc(k, mac) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? mac : v; } catch (e) { return mac; } }
  function ghi(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    var b = new Uint8Array(16); (window.crypto || window.msCrypto).getRandomValues(b);
    b[6] = (b[6] & 15) | 64; b[8] = (b[8] & 63) | 128;
    var h = Array.prototype.map.call(b, function (x) { return (x + 256).toString(16).slice(1); }).join('');
    return h.slice(0, 8) + '-' + h.slice(8, 12) + '-' + h.slice(12, 16) + '-' + h.slice(16, 20) + '-' + h.slice(20);
  }
  function may() { var m = doc(K_MAY, ''); if (!/^[0-9a-f-]{36}$/i.test(m)) { m = uuid(); ghi(K_MAY, m); } return m; }

  function duongBai() {
    var p = location.pathname.replace(/\/index\.html$/, '/');
    if (p === '/cong-dong/bai') { var id = new URLSearchParams(location.search).get('id'); return /^\d{1,9}$/.test(id || '') ? p + '?id=' + id : ''; }
    return p;
  }
  function tenBai() {
    var h = document.querySelector('main h1');
    var t = h ? (h.innerText || h.textContent).replace(/\s+/g, ' ').trim() : '';
    if (!t) t = (document.title || '').split(' · ')[0];
    return t.slice(0, 160);
  }
  function soDep(n) { n = n || 0; return n >= 10000 ? (Math.round(n / 100) / 10).toString().replace('.', ',') + 'k' : String(n); }

  /* ---------- bài đã lưu (trên máy + tài khoản) ---------- */
  var coTK = null; // null: chưa biết, true/false
  function dsLuu() { var d = doc(K_LUU, []); return Array.isArray(d) ? d : []; }
  function datLuu(ds) { ghi(K_LUU, ds.slice(0, 300)); }
  function daLuu(u) { return dsLuu().some(function (x) { return x.u === u; }); }
  function guiTK(than) {
    return fetch(API_TK, { method: than ? 'POST' : 'GET', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
      .then(function (r) { if (!r.ok) throw r.status; return r.json(); });
  }
  function dongBo() {
    // Đã đăng nhập: gộp danh sách trên máy và trên tài khoản (không mất bài nào)
    return guiTK().then(function (r) {
      if (r.dang_nhap === false) { coTK = false; return; }
      coTK = true;
      var tren = r.ds || [], may_ = dsLuu(), co = {};
      tren.forEach(function (x) { co[x.u] = 1; });
      var thieu = may_.filter(function (x) { return !co[x.u]; });
      var gop = function (ds) { var m = {}; may_.concat(ds).forEach(function (x) { if (!m[x.u] || (x.l || '') > (m[x.u].l || '')) m[x.u] = x; }); return Object.keys(m).map(function (k) { return m[k]; }).sort(function (a, b) { return (b.l || '') < (a.l || '') ? -1 : 1; }); };
      if (!thieu.length) { datLuu(gop(tren)); return; }
      return guiTK({ them: thieu }).then(function (r2) { datLuu(gop(r2.ds || [])); });
    }).catch(function () { coTK = false; });
  }
  function luuBai(u, t, bat) {
    var ds = dsLuu().filter(function (x) { return x.u !== u; });
    if (bat) ds.unshift({ u: u, t: t, l: new Date().toISOString() });
    datLuu(ds);
    if (coTK) guiTK(bat ? { them: [{ u: u, t: t }] } : { bo: [u] }).catch(function () {});
  }

  /* ---------- đếm trên máy chủ ---------- */
  function goi(than) {
    var u = than ? API : API + '?bai=' + encodeURIComponent(duongBai()) + '&may=' + may();
    return fetch(u, { method: than ? 'POST' : 'GET', headers: than ? { 'content-type': 'application/json' } : {}, body: than ? JSON.stringify(than) : undefined })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok && !j.so) throw j; return j; }); });
  }

  function ganKhoi(k) {
    var u = duongBai();
    if (!u) { k.hidden = true; return; }
    var toiMay = doc(K_TOI, {}); toiMay = (toiMay && toiMay[u]) || {};
    var nut = {}, so = {};
    ['yeu', 'chia', 'luu'].forEach(function (l) { nut[l] = k.querySelector('[data-tt="' + l + '"]'); so[l] = k.querySelector('[data-tt-so="' + l + '"]'); });
    var bang = k.querySelector('[data-tt-bang]'), bao = k.querySelector('[data-tt-bao]');
    var trang = { yeu: !!toiMay.yeu, luu: daLuu(u), chia: !!toiMay.chia }, dem = null;

    function nhac(m) { if (!bao) return; bao.textContent = m; clearTimeout(nhac.t); nhac.t = setTimeout(function () { bao.textContent = ''; }, 4000); }
    function ve() {
      ['yeu', 'luu'].forEach(function (l) {
        nut[l].setAttribute('aria-pressed', trang[l] ? 'true' : 'false');
        nut[l].classList.toggle('on', trang[l]);
      });
      nut.luu.querySelector('span').textContent = trang.luu ? 'Đã lưu' : 'Lưu bài';
      nut.yeu.querySelector('span').textContent = trang.yeu ? 'Đã thích' : 'Yêu thích';
      ['yeu', 'chia', 'luu'].forEach(function (l) {
        if (!so[l]) return;
        if (dem) { so[l].textContent = soDep(dem[l]); so[l].hidden = false; so[l].setAttribute('aria-label', dem[l] + ' người'); }
        else so[l].hidden = true;
      });
    }
    function nhoTrenMay() { var t = doc(K_TOI, {}); if (!t || typeof t !== 'object') t = {}; t[u] = { yeu: trang.yeu, chia: trang.chia }; ghi(K_TOI, t); }
    function nhan(j) {
      if (!j || !j.so) return;
      dem = j.so;
      if (j.toi) { trang.yeu = j.toi.yeu; trang.chia = j.toi.chia; nhoTrenMay(); }
      ve();
    }
    function bam(loai, bat) {
      return goi({ bai: u, loai: loai, bat: bat, may: may() }).then(nhan).catch(function (e) { if (e && e.loi) nhac(e.loi); });
    }

    nut.yeu.addEventListener('click', function () {
      trang.yeu = !trang.yeu;
      if (dem) dem.yeu = Math.max(0, dem.yeu + (trang.yeu ? 1 : -1));
      ve(); nhoTrenMay();
      bam('yeu', trang.yeu);
    });
    nut.luu.addEventListener('click', function () {
      trang.luu = !daLuu(u);
      if (dem) dem.luu = Math.max(0, dem.luu + (trang.luu ? 1 : -1));
      ve();
      luuBai(u, tenBai(), trang.luu);
      nhac(trang.luu ? 'Đã lưu. Xem lại trong Sổ tay → Bài đã lưu.' : 'Đã bỏ lưu bài này.');
      bam('luu', trang.luu);
    });

    function daChia() {
      if (!trang.chia) { trang.chia = true; if (dem) dem.chia += 1; ve(); nhoTrenMay(); }
      bam('chia', true);
    }
    function diaChi() { return location.origin + u; }
    function chep(xong) {
      var s = diaChi();
      var ok = function () { nhac(xong || 'Đã chép liên kết.'); daChia(); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(s).then(ok, function () { thuCu(s, ok); });
      else thuCu(s, ok);
    }
    function thuCu(s, ok) {
      var o = document.createElement('textarea'); o.value = s; o.setAttribute('readonly', ''); o.style.position = 'fixed'; o.style.opacity = '0';
      document.body.appendChild(o); o.select();
      try { document.execCommand('copy'); ok(); } catch (e) { nhac('Không chép được, xin chép địa chỉ trên thanh trình duyệt.'); }
      document.body.removeChild(o);
    }
    function moBang(mo) { bang.hidden = !mo; nut.chia.setAttribute('aria-expanded', mo ? 'true' : 'false'); }
    nut.chia.addEventListener('click', function () {
      var cam = window.matchMedia && matchMedia('(hover: none)').matches;
      if (cam && navigator.share) {
        navigator.share({ title: tenBai(), url: diaChi() }).then(daChia, function (e) { if (e && e.name !== 'AbortError') moBang(true); });
        return;
      }
      moBang(bang.hidden);
    });
    bang.addEventListener('click', function (e) {
      var b = e.target.closest('[data-chia]'); if (!b) return;
      var c = b.getAttribute('data-chia'), s = encodeURIComponent(diaChi());
      if (c === 'facebook') { window.open('https://www.facebook.com/sharer/sharer.php?u=' + s, '_blank', 'noopener,width=620,height=560'); daChia(); }
      else if (c === 'zalo') { chep('Đã chép liên kết. Mở Zalo và dán vào cuộc trò chuyện để gửi.'); window.open('https://chat.zalo.me/', '_blank', 'noopener'); }
      else if (c === 'chep') chep();
      else if (c === 'may' && navigator.share) navigator.share({ title: tenBai(), url: diaChi() }).then(daChia, function () {});
      moBang(false);
    });
    var nutMay = bang.querySelector('[data-chia="may"]');
    if (nutMay && navigator.share) nutMay.hidden = false;
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !bang.hidden) { moBang(false); nut.chia.focus(); } });
    document.addEventListener('click', function (e) { if (!bang.hidden && !k.contains(e.target)) moBang(false); });

    ve();
    goi().then(nhan).catch(function () {});
  }

  /* ---------- danh sách Bài đã lưu (Sổ tay) ---------- */
  function veDs(o) {
    var ds = dsLuu();
    o.innerHTML = '';
    if (!ds.length) {
      o.innerHTML = '<p class="tt-luu__trong">Chưa có bài nào. Khi đọc một bài, bấm nút <b>Lưu bài</b> ở cuối bài để đọc lại sau.</p>';
    } else {
      var ul = document.createElement('ul'); ul.className = 'tt-luu__ds';
      ds.forEach(function (x) {
        var li = document.createElement('li');
        var a = document.createElement('a'); a.href = x.u; a.textContent = x.t || x.u;
        var nho = document.createElement('small');
        try { nho.textContent = 'Lưu ngày ' + new Date(x.l).toLocaleDateString('vi-VN'); } catch (e) {}
        var bo = document.createElement('button'); bo.type = 'button'; bo.className = 'tt-luu__bo'; bo.textContent = 'Bỏ lưu';
        bo.setAttribute('aria-label', 'Bỏ lưu bài ' + (x.t || ''));
        bo.addEventListener('click', function () {
          luuBai(x.u, x.t, false);
          goi({ bai: x.u, loai: 'luu', bat: false, may: may() }).catch(function () {});
          veDs(o);
        });
        li.appendChild(a); li.appendChild(nho); li.appendChild(bo); ul.appendChild(li);
      });
      o.appendChild(ul);
    }
    var g = document.createElement('p'); g.className = 'tt-luu__ghi';
    g.textContent = coTK ? 'Danh sách đang đồng bộ với tài khoản của bạn.' : 'Danh sách lưu trên máy này. Đăng nhập tài khoản ở phần Tài khoản để mang theo sang máy khác.';
    o.appendChild(g);
  }

  function chay() {
    var khoi = document.querySelectorAll('[data-tuong-tac]'), dsO = document.querySelectorAll('[data-bai-da-luu]');
    Array.prototype.forEach.call(khoi, ganKhoi);
    Array.prototype.forEach.call(dsO, veDs);
    dongBo().then(function () {
      Array.prototype.forEach.call(dsO, veDs);
      Array.prototype.forEach.call(khoi, function (k) {
        var b = k.querySelector('[data-tt="luu"]'); if (!b) return;
        var on = daLuu(duongBai()); b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.classList.toggle('on', on);
        b.querySelector('span').textContent = on ? 'Đã lưu' : 'Lưu bài';
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', chay); else chay();
})();
