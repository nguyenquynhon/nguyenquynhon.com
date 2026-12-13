/* Practice Engine · Hệ thống thực hành Sức khỏe Tỉnh thức (Đức Nghiêm Trí, 12/12/2026)
 * Một bộ máy dùng chung cho mọi bài thực hành. Bài nào bật công cụ nào thì khai trong JSON của bài (khối "tools").
 * Lưu dữ liệu: IndexedDB trên máy (khách không cần đăng ký) · localStorage cho cài đặt nhỏ.
 * Thành viên (khi máy chủ được bật): đồng bộ qua /api/thuc-hanh/. Máy chủ chưa bật thì engine ghi rõ "sắp mở".
 * Mọi số liệu tiến trình tính từ bản ghi thật trên máy, không có số giả.
 */
(function () {
  'use strict';
  var SCHEMA = 1, DB_TEN = 'dnt-thuc-hanh', API = '/api/thuc-hanh/', LS = 'pe-cai-dat';
  var BAI = window.PE_BAI || null, DS = window.PE_DS || [];
  // Mẫu bài v2 (13/12/2026): bài đổi mã (PL-001 → TH-001) vẫn nhận dữ liệu cũ đã ghi theo mã cũ.
  var MA_CU = {};
  DS.forEach(function (d) { (d.legacy || []).forEach(function (m) { MA_CU[m] = d.id; }); });
  if (BAI && BAI.legacy && BAI.legacy.ids) BAI.legacy.ids.forEach(function (m) { MA_CU[m] = BAI.id; });
  function maGoc(id) { return MA_CU[id] || id; }
  var PE = window.PE = { phien_ban: '1.0' };

  /* ---------- tiện ích ---------- */
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function bayGio() { return new Date().toISOString(); }
  function ngayCuaMay(d) { d = d || new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function ngayDep(s) { if (!s) return ''; var p = String(s).slice(0, 10).split('-'); return esc(p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : s); }
  function cong(ngay, so) { var d = new Date(ngay + 'T12:00:00'); d.setDate(d.getDate() + so); return ngayCuaMay(d); }
  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    var b = new Uint8Array(16); (window.crypto || window.msCrypto).getRandomValues(b);
    b[6] = (b[6] & 15) | 64; b[8] = (b[8] & 63) | 128;
    var h = Array.prototype.map.call(b, function (x) { return (x + 256).toString(16).slice(1); }).join('');
    return h.slice(0, 8) + '-' + h.slice(8, 12) + '-' + h.slice(12, 16) + '-' + h.slice(16, 20) + '-' + h.slice(20);
  }
  function phut(giay) { var p = Math.round((giay || 0) / 60); return p + ' phút'; }
  function tenBai(id) { id = maGoc(id); for (var i = 0; i < DS.length; i++) if (DS[i].id === id) return DS[i].title; return id || ''; }
  function baiDs(id) { id = maGoc(id); for (var i = 0; i < DS.length; i++) if (DS[i].id === id) return DS[i]; return null; }
  function bao(el, chu, loai) { if (!el) return; el.textContent = chu; el.className = 'pe-bao' + (loai ? ' pe-bao--' + loai : ''); }
  function phat() { try { document.dispatchEvent(new CustomEvent('pe:doi')); } catch (e) { /* trình duyệt cũ */ } }
  function taiFile(ten, noi_dung, kieu) {
    var b = new Blob([noi_dung], { type: kieu }); var a = document.createElement('a');
    a.href = URL.createObjectURL(b); a.download = ten; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  PE.util = { esc: esc, ngayCuaMay: ngayCuaMay, uuid: uuid };

  /* ---------- cài đặt nhỏ (localStorage) ---------- */
  function docCD() { try { return JSON.parse(localStorage.getItem(LS)) || {}; } catch (e) { return {}; } }
  function ghiCD(o) { try { localStorage.setItem(LS, JSON.stringify(o)); } catch (e) { /* chế độ riêng tư */ } }
  function caiDat() { var c = docCD(); if (!c.guest_id) { c.guest_id = 'guest-' + uuid(); ghiCD(c); } return c; }
  function suaCD(fn) { var c = caiDat(); fn(c); ghiCD(c); return c; }
  function chuSoHuu() { var c = caiDat(); return c.user ? { type: 'user', id: c.user.id } : { type: 'guest', id: c.guest_id }; }

  /* ---------- kho IndexedDB (dự phòng: bộ nhớ tạm nếu trình duyệt chặn) ---------- */
  var Kho = (function () {
    var dbP = null, tam = null;
    function mo() {
      if (dbP) return dbP;
      dbP = new Promise(function (ok) {
        var r;
        try { r = window.indexedDB && indexedDB.open(DB_TEN, 1); } catch (e) { r = null; }
        if (!r) { tam = {}; return ok(null); }
        r.onupgradeneeded = function () {
          var s = r.result.createObjectStore('records', { keyPath: 'id' });
          s.createIndex('kind', 'kind'); s.createIndex('sync_status', 'sync_status');
        };
        r.onsuccess = function () { ok(r.result); };
        r.onerror = function () { tam = {}; ok(null); };
      });
      return dbP;
    }
    function yc(r) { return new Promise(function (ok, loi) { r.onsuccess = function () { ok(r.result); }; r.onerror = function () { loi(r.error); }; }); }
    function kho(che_do) { return mo().then(function (db) { return db ? db.transaction('records', che_do).objectStore('records') : null; }); }
    function sao(o) { return JSON.parse(JSON.stringify(o)); }
    return {
      tatCa: function () { return kho('readonly').then(function (s) { return s ? yc(s.getAll()) : Object.keys(tam).map(function (k) { return sao(tam[k]); }); }); },
      lay: function (id) { return kho('readonly').then(function (s) { return s ? yc(s.get(id)) : (tam[id] ? sao(tam[id]) : undefined); }); },
      ghi: function (rec) { return kho('readwrite').then(function (s) { if (s) return yc(s.put(rec)); tam[rec.id] = sao(rec); }); },
      boHan: function (id) { return kho('readwrite').then(function (s) { if (s) return yc(s.delete(id)); delete tam[id]; }); },
      xoaHet: function () { return kho('readwrite').then(function (s) { if (s) return yc(s.clear()); tam = {}; }); },
      tamThoi: function () { return mo().then(function (db) { return !db; }); }
    };
  })();
  PE.kho = Kho;

  /* Một bản ghi: { id (UUID), kind, owner_type, owner_id, practice_id, data, created_at, updated_at, schema_version, sync_status, deleted_at } */
  function luu(kind, data, cu) {
    var c = chuSoHuu(), t = bayGio();
    var rec = cu ? JSON.parse(JSON.stringify(cu)) : { id: uuid(), kind: kind, created_at: t, owner_type: c.type, owner_id: c.id, schema_version: SCHEMA, deleted_at: null };
    rec.data = data; rec.practice_id = data.practice_id || rec.practice_id || null; rec.updated_at = t;
    rec.sync_status = rec.owner_type === 'user' ? 'pending' : 'local';
    return Kho.ghi(rec).then(function () { phat(); Dong.hen(); return rec; });
  }
  function xoaBanGhi(rec) {
    var r = JSON.parse(JSON.stringify(rec)), t = bayGio();
    r.deleted_at = t; r.updated_at = t; r.data = { practice_id: rec.practice_id || null };
    r.sync_status = r.owner_type === 'user' ? 'pending' : 'local';
    return Kho.ghi(r).then(function () { phat(); Dong.hen(); });
  }
  function docLoai(kind, practice) {
    return Kho.tatCa().then(function (ds) {
      return ds.filter(function (r) { return r.kind === kind && !r.deleted_at && (!practice || maGoc(r.practice_id) === practice); })
        .sort(function (a, b) { return a.created_at < b.created_at ? 1 : -1; });
    });
  }
  PE.luu = luu; PE.docLoai = docLoai;

  /* ---------- tính tiến trình (chỉ từ dữ liệu thật) ---------- */
  function tongHop(ds, practice) {
    ds = ds.filter(function (r) { return !r.deleted_at && (!practice || maGoc(r.practice_id) === practice); });
    var ngay = {}, giay = 0, buoi = 0, nk = 0, ngayTT = 0, xongTT = [], tdTruoc = null, tdSau = null, kt = 0, camNhan = [];
    ds.forEach(function (r) {
      var d = r.data || {};
      if (r.kind === 'session') {
        var g = d.actual_sec || 0; if (g >= 30) { ngay[d.ngay] = (ngay[d.ngay] || 0) + g; giay += g; buoi++; }
      } else if (r.kind === 'journal') {
        nk++;
        if (d.hoan_thanh !== 'chua') {
          if (!d.session_id) { var gj = (d.phut || 0) * 60; giay += gj; buoi++; ngay[d.ngay] = (ngay[d.ngay] || 0) + gj; } else if (!(d.ngay in ngay)) ngay[d.ngay] = 0;
        }
        if (d.truoc || d.sau) camNhan.push({ ngay: d.ngay, truoc: d.truoc, sau: d.sau, nang_luong: d.nang_luong });
      } else if (r.kind === 'challenge') {
        Object.keys(d.days || {}).forEach(function (k) { var x = d.days[k]; ngayTT++; if (x.ngay && !(x.ngay in ngay)) ngay[x.ngay] = 0; });
        if (d.completed_at) xongTT.push(d);
      } else if (r.kind === 'assessment') {
        var o = { diem: d.score, toi_da: d.max, ngay: d.ngay };
        if (d.phase === 'sau') { if (!tdSau || tdSau.ngay <= o.ngay) tdSau = o; } else if (!tdTruoc || tdTruoc.ngay <= o.ngay) tdTruoc = o;
      } else if (r.kind === 'quiz') kt++;
    });
    var hom_nay = ngayCuaMay(), dem7 = 0, dem30 = 0;
    Object.keys(ngay).forEach(function (k) { if (k > cong(hom_nay, -7)) dem7++; if (k > cong(hom_nay, -30)) dem30++; });
    camNhan.sort(function (a, b) { return a.ngay < b.ngay ? 1 : -1; });
    return { ngay: ngay, so_ngay: Object.keys(ngay).length, giay: giay, buoi: buoi, nhat_ky: nk, ngay_thu_thach: ngayTT, xong_thu_thach: xongTT,
      tu_danh_gia_truoc: tdTruoc, tu_danh_gia_sau: tdSau, kien_thuc: kt, cam_nhan: camNhan, tuan: dem7, thang: dem30 };
  }
  function huyHieu(t) {
    var ds = [];
    if (t.buoi + t.ngay_thu_thach > 0) ds.push(['Buổi đầu tiên', 'Bạn đã bắt đầu.']);
    if (t.so_ngay >= 3) ds.push(['Ba ngày thực hành', 'Ba ngày khác nhau có thực hành.']);
    if (t.so_ngay >= 7) ds.push(['Bảy ngày thực hành', 'Bảy ngày khác nhau có thực hành.']);
    if (t.nhat_ky >= 5) ds.push(['Người ghi chép', 'Năm lần ghi nhật ký.']);
    if (t.kien_thuc > 0) ds.push(['Hiểu đúng', 'Đã cùng tìm hiểu kiến thức.']);
    t.xong_thu_thach.forEach(function (d) { ds.push(['Hoàn thành ' + (d.title || 'thử thách'), 'Xong ngày ' + ngayDep(d.completed_at)]); });
    return ds;
  }
  PE.tongHop = tongHop;

  /* ---------- tab (một phần hiện một lúc; không có JS thì hiện hết) ---------- */
  function tabs() {
    $$('[data-pe-tabs]').forEach(function (nav) {
      var goc = nav.parentNode, panels = $$('[data-pe-panel]', goc);
      if (!panels.length) return;
      document.documentElement.classList.add('pe-js');
      function hien(id, cuon) {
        var p = panels.filter(function (x) { return x.id === id; })[0] || panels[0];
        panels.forEach(function (x) { x.hidden = x !== p; });
        $$('[data-pe-tab]', nav).forEach(function (a) { var on = a.getAttribute('data-pe-tab') === p.id; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
        if (cuon) nav.scrollIntoView({ block: 'start', behavior: 'smooth' });
      }
      PE.moTab = function (id) { hien(id, true); try { history.replaceState(null, '', '#' + id); } catch (e) { location.hash = id; } };
      nav.addEventListener('click', function (e) { var a = e.target.closest('[data-pe-tab]'); if (!a) return; e.preventDefault(); PE.moTab(a.getAttribute('data-pe-tab')); });
      document.addEventListener('click', function (e) {
        var a = e.target.closest('a[href^="#"]'); if (!a || nav.contains(a)) return;
        var id = a.getAttribute('href').slice(1); if (panels.some(function (x) { return x.id === id; })) { e.preventDefault(); PE.moTab(id); }
      });
      addEventListener('hashchange', function () { hien(location.hash.slice(1), false); });
      hien(location.hash.slice(1), false);
    });
  }

  /* ---------- MODULE 01 · Tự đánh giá ---------- */
  function moduleTuDanhGia(el, bai) {
    var a = bai.assessment;
    function cau(q, i) {
      var lc = q.type === 'scale' ? Array.apply(null, Array(q.max - q.min + 1)).map(function (_, k) { return { label: String(q.min + k), value: q.min + k }; }) : q.options;
      return '<fieldset class="pe-cau"><legend><span>' + (i + 1) + '</span>' + esc(q.text) + '</legend><div class="pe-chon' + (q.type === 'scale' ? ' pe-chon--thang' : '') + '">'
        + lc.map(function (o, k) { return '<label><input type="radio" name="' + esc(q.id) + '" value="' + k + '" required><span>' + esc(o.label) + '</span></label>'; }).join('')
        + '</div>' + (q.type === 'scale' ? '<p class="pe-thang-ghi"><span>Thấp</span><span>Cao</span></p>' : '') + '</fieldset>';
    }
    function ve(ls) {
      var truoc = ls.filter(function (r) { return r.data.phase !== 'sau'; })[0], sau = ls.filter(function (r) { return r.data.phase === 'sau'; })[0];
      var so = (truoc || sau) ? '<div class="pe-so-sanh"><p><small>Trước thực hành</small><b>' + (truoc ? esc(truoc.data.score + '/' + truoc.data.max) : '–') + '</b>' + (truoc ? '<span>' + ngayDep(truoc.data.ngay) + '</span>' : '') + '</p>'
        + '<p><small>Sau thực hành</small><b>' + (sau ? esc(sau.data.score + '/' + sau.data.max) : '–') + '</b>' + (sau ? '<span>' + ngayDep(sau.data.ngay) + '</span>' : '') + '</p></div>' : '';
      el.innerHTML = '<p class="pe-mo">' + esc(a.intro) + '</p>' + so
        + '<form class="pe-form" novalidate><fieldset class="pe-cau pe-cau--pha"><legend>Bạn làm lúc nào?</legend><div class="pe-chon">'
        + '<label><input type="radio" name="phase" value="truoc"' + (truoc ? '' : ' checked') + '><span>Trước khi thực hành</span></label>'
        + '<label><input type="radio" name="phase" value="sau"' + (truoc ? ' checked' : '') + '><span>Sau thực hành</span></label></div></fieldset>'
        + a.questions.map(cau).join('')
        + '<button class="pe-nut" type="submit">Xem kết quả</button><p class="pe-bao" role="status" aria-live="polite"></p></form><div class="pe-ket-qua" aria-live="polite"></div>';
      var f = $('form', el);
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var tl = {}, diem = 0, toi_da = 0, thieu = 0;
        a.questions.forEach(function (q) {
          var chon = f.querySelector('input[name="' + q.id + '"]:checked');
          var lc = q.type === 'scale' ? null : q.options;
          toi_da += q.type === 'scale' ? q.max : Math.max.apply(null, lc.map(function (o) { return o.value; }));
          if (!chon) { thieu++; return; }
          var gt = q.type === 'scale' ? q.min + (+chon.value) : lc[+chon.value].value;
          tl[q.id] = gt; diem += gt;
        });
        if (thieu) return bao($('.pe-bao', f), 'Còn ' + thieu + ' câu chưa chọn.', 'loi');
        var pha = f.phase.value, muc = a.bands.filter(function (b) { return diem >= b.min && diem <= b.max; })[0] || a.bands[a.bands.length - 1];
        luu('assessment', { practice_id: bai.id, assessment_id: a.id, phase: pha, answers: tl, score: diem, max: toi_da, ngay: ngayCuaMay() }).then(function () {
          var kq = $('.pe-ket-qua', el);
          kq.innerHTML = '<div class="pe-hop pe-hop--kq"><p class="pe-nhan">Kết quả · ' + (pha === 'sau' ? 'Sau thực hành' : 'Trước thực hành') + '</p><h3>' + esc(muc.title) + '</h3><p>' + esc(muc.text) + '</p>'
            + '<p class="pe-ghi">Điểm tự đánh giá: ' + diem + '/' + toi_da + '. ' + esc(a.note || '') + '</p>'
            + (bai.tools.challenge ? '<a class="pe-nut" href="#thu-thach">Đến Thử thách →</a>' : '') + '</div>';
          kq.scrollIntoView({ block: 'nearest' });
        });
      });
    }
    function tai() { docLoai('assessment', bai.id).then(ve); }
    tai();
  }

  /* ---------- MODULE 03 · Đồng hồ ---------- */
  var tieng = null;
  function chuong() {
    try {
      tieng = tieng || new (window.AudioContext || window.webkitAudioContext)();
      [0, 0.9].forEach(function (tre) {
        var o = tieng.createOscillator(), g = tieng.createGain(), t = tieng.currentTime + tre;
        o.frequency.value = 528; o.type = 'sine'; o.connect(g); g.connect(tieng.destination);
        g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.25, t + 0.05); g.gain.exponentialRampToValueAtTime(0.0001, t + 2.4);
        o.start(t); o.stop(t + 2.5);
      });
    } catch (e) { /* không có âm thanh */ }
    try { if (navigator.vibrate) navigator.vibrate([200, 120, 200]); } catch (e) { /* bỏ qua */ }
  }
  function moduleDongHo(el, bai) {
    var cfg = bai.timer || { presets: [3, 5, 10], default: 5 };
    var tong = cfg.default * 60, con = tong, het = 0, chay = false, bd = null, daChay = 0, moc = 0, khoa = null;
    el.innerHTML = '<div class="pe-dh"><div class="pe-dh__chon" role="group" aria-label="Chọn thời lượng">'
      + cfg.presets.map(function (p) { return '<button type="button" data-p="' + p + '"' + (p === cfg.default ? ' class="on"' : '') + '>' + p + ' phút</button>'; }).join('')
      + '<label class="pe-dh__tu">Khác <input type="number" min="1" max="120" inputmode="numeric" aria-label="Số phút tự chọn"> phút</label></div>'
      + '<p class="pe-dh__so" role="timer" aria-live="off">' + fmt(con) + '</p><p class="pe-dh__trang" aria-live="polite">Chọn thời lượng vừa sức rồi bấm Bắt đầu.</p>'
      + '<div class="pe-dh__nut"><button class="pe-nut pe-nut--lon" type="button" data-bat>Bắt đầu</button><button class="pe-nut pe-nut--vien pe-nut--lon" type="button" data-ket hidden>Kết thúc</button></div>'
      + '<div class="pe-dh__xong" hidden></div><p class="pe-ghi">Dừng ngay nếu thấy đau, chóng mặt hay khó thở. <a href="#huong-dan">Xem dấu hiệu cần dừng</a></p></div>';
    var so = $('.pe-dh__so', el), trang = $('.pe-dh__trang', el), bat = $('[data-bat]', el), ket = $('[data-ket]', el), xong = $('.pe-dh__xong', el);
    function fmt(g) { g = Math.max(0, Math.ceil(g)); return pad(Math.floor(g / 60)) + ':' + pad(g % 60); }
    function chon(p) { if (chay || daChay) return; tong = con = p * 60; so.textContent = fmt(con); $$('[data-p]', el).forEach(function (b) { b.classList.toggle('on', +b.getAttribute('data-p') === p); }); }
    $$('[data-p]', el).forEach(function (b) { b.addEventListener('click', function () { chon(+b.getAttribute('data-p')); }); });
    $('.pe-dh__tu input', el).addEventListener('change', function () { var p = Math.min(120, Math.max(1, parseInt(this.value, 10) || 0)); if (p) { this.value = p; chon(p); } });
    function nhip() { if (!chay) return; con = (het - Date.now()) / 1000; so.textContent = fmt(con); if (con <= 0) return dung(true); requestAnimationFrame(function () { setTimeout(nhip, 250); }); }
    function giuSang() { try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (k) { khoa = k; }).catch(function () {}); } catch (e) { /* bỏ qua */ } }
    bat.addEventListener('click', function () {
      if (chay) { // tạm dừng
        chay = false; daChay += (Date.now() - moc) / 1000; con = (het - Date.now()) / 1000; so.textContent = fmt(con); bat.textContent = 'Tiếp tục'; trang.textContent = 'Đang tạm dừng.';
        if (khoa) { khoa.release(); khoa = null; } return;
      }
      if (!bd) bd = bayGio();
      chay = true; moc = Date.now(); het = Date.now() + con * 1000; bat.textContent = 'Tạm dừng'; ket.hidden = false; xong.hidden = true;
      trang.textContent = 'Đang thực hành. Thở đều, làm vừa sức.'; giuSang(); nhip();
    });
    ket.addEventListener('click', function () { dung(false); });
    function dung(tron) {
      if (chay) daChay += (Date.now() - moc) / 1000;
      chay = false; if (khoa) { khoa.release(); khoa = null; }
      var thuc = Math.round(Math.min(daChay, tong));
      bat.textContent = 'Bắt đầu'; ket.hidden = true;
      if (tron) { chuong(); so.textContent = '00:00'; }
      var ghiNhan = thuc >= 10;
      var p = ghiNhan ? luu('session', { practice_id: bai.id, ngay: ngayCuaMay(), started_at: bd, ended_at: bayGio(), planned_sec: tong, actual_sec: thuc, completed: !!tron }) : Promise.resolve(null);
      p.then(function (rec) {
        trang.textContent = tron ? 'Hoàn thành. Cảm ơn bạn đã dành thời gian cho chính mình.' : (ghiNhan ? 'Đã kết thúc sớm. Như vậy cũng tốt, hãy làm vừa sức.' : 'Đã dừng.');
        xong.hidden = !rec;
        if (rec) xong.innerHTML = '<p>Đã ghi nhận <b>' + phut(thuc) + '</b> thực hành' + (thuc < 60 ? ' (' + thuc + ' giây)' : '') + '.</p>'
          + (bai.tools.journal ? '<button class="pe-nut pe-nut--vien" type="button" data-ghi>Ghi cảm nhận vào nhật ký</button>' : '');
        var g = rec && $('[data-ghi]', xong);
        if (g) g.addEventListener('click', function () { PE.ghiTu = { session_id: rec.id, phut: Math.max(1, Math.round(thuc / 60)), hoan_thanh: tron ? 'tron' : 'mot-phan' }; phat(); if (PE.moTab) PE.moTab('nhat-ky'); });
        tong = con = tong; so.textContent = fmt(tong); bd = null; daChay = 0;
      });
    }
  }

  /* ---------- MODULE 04 · Nhật ký ---------- */
  var CAM = ['Căng', 'Mệt', 'Uể oải', 'Bình thường', 'Nhẹ nhõm', 'Thư thái'];
  var HT = [['tron', 'Trọn vẹn'], ['mot-phan', 'Một phần'], ['chua', 'Chưa làm được']];
  var MUOI = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(function (x) { return [String(x), String(x)]; });

  /* ---------- Nút "Tôi đã thực hành" (mẫu bài v2): ghi một buổi không cần đồng hồ ---------- */
  function moduleDaTap(el, bai) {
    var phutBai = Math.max(1, Math.min(120, bai.duration_min || 5));
    el.innerHTML = '<div class="pe-da-tap"><button class="pe-nut pe-nut--lon" type="button" data-da-tap>Tôi đã thực hành xong</button>'
      + '<p class="pe-ghi">Ghi nhận ' + phutBai + ' phút vào tiến trình trên máy của bạn. Không cần đăng ký.</p><div class="pe-da-tap__xong" role="status" aria-live="polite"></div></div>';
    var nut = $('[data-da-tap]', el), xong = $('.pe-da-tap__xong', el);
    nut.addEventListener('click', function () {
      nut.disabled = true;
      var t = bayGio();
      luu('session', { practice_id: bai.id, ngay: ngayCuaMay(), started_at: t, ended_at: t, planned_sec: phutBai * 60, actual_sec: phutBai * 60, completed: true, manual: true }).then(function (rec) {
        xong.innerHTML = '<p>Đã ghi nhận một buổi thực hành hôm nay. Cảm ơn bạn đã dành thời gian cho chính mình.</p>'
          + (bai.tools.journal ? '<button class="pe-nut pe-nut--vien" type="button" data-ghi>Ghi cảm nhận trước và sau</button>' : '');
        var g = $('[data-ghi]', xong);
        if (g) g.addEventListener('click', function () { PE.ghiTu = { session_id: rec.id, phut: phutBai, hoan_thanh: 'tron' }; phat(); if (PE.moTab) PE.moTab('nhat-ky'); });
        setTimeout(function () { nut.disabled = false; }, 4000);
      });
    });
  }
  function chips(ten, ds, gt) { return '<div class="pe-chon pe-chon--nho">' + ds.map(function (x) { return '<label><input type="radio" name="' + ten + '" value="' + esc(x[0]) + '"' + (gt === x[0] ? ' checked' : '') + '><span>' + esc(x[1]) + '</span></label>'; }).join('') + '</div>'; }
  function moduleNhatKy(el, bai) {
    var tatCa = !bai, dangSua = null;
    function form(r) {
      var d = r ? r.data : (PE.ghiTu || {}), chuDe = d.chu_de || (bai ? bai.title : '');
      return '<form class="pe-form pe-nk-form" novalidate><h3>' + (r ? 'Sửa nhật ký' : 'Ghi nhật ký hôm nay') + '</h3>'
        + '<div class="pe-hai"><label>Ngày<input type="date" name="ngay" required value="' + esc(d.ngay || ngayCuaMay()) + '" max="' + ngayCuaMay() + '"></label>'
        + '<label>Thời lượng (phút)<input type="number" name="phut" min="0" max="600" inputmode="numeric" value="' + esc(d.phut == null ? '' : d.phut) + '"></label></div>'
        + '<label>Chủ đề<input name="chu_de" maxlength="120" value="' + esc(chuDe) + '"></label>'
        + '<label>Nội dung thực hành <small>(không bắt buộc)</small><input name="noi_dung" maxlength="300" value="' + esc(d.noi_dung || '') + '" placeholder="Ví dụ: đi bộ quanh nhà, cử động các khớp"></label>'
        + '<fieldset><legend>Mức độ hoàn thành</legend>' + chips('hoan_thanh', HT, d.hoan_thanh || 'tron') + '</fieldset>'
        + '<fieldset><legend>Cảm nhận trước</legend>' + chips('truoc', CAM.map(function (x) { return [x, x]; }), d.truoc) + '</fieldset>'
        + '<fieldset><legend>Cảm nhận sau</legend>' + chips('sau', CAM.map(function (x) { return [x, x]; }), d.sau) + '</fieldset>'
        + (bai && bai.check ? '<fieldset><legend>' + esc(bai.check.before) + ' <small>(trước khi tập, 0–10)</small></legend>' + chips('diem_truoc', MUOI, d.diem_truoc == null ? '' : String(d.diem_truoc)) + '</fieldset>'
          + '<fieldset><legend>' + esc(bai.check.after) + ' <small>(sau khi tập, 0–10)</small></legend>' + chips('diem_sau', MUOI, d.diem_sau == null ? '' : String(d.diem_sau)) + '</fieldset>' : '')
        + '<fieldset><legend>Mức năng lượng tự đánh giá (1 thấp, 5 cao)</legend>' + chips('nang_luong', [1, 2, 3, 4, 5].map(function (x) { return [String(x), String(x)]; }), d.nang_luong ? String(d.nang_luong) : '') + '</fieldset>'
        + '<label>Ghi chú riêng <small>(chỉ bạn thấy; xin đừng ghi thông tin bệnh án)</small><textarea name="ghi_chu" rows="3" maxlength="1000">' + esc(d.ghi_chu || '') + '</textarea></label>'
        + '<div class="pe-nhom-nut"><button class="pe-nut" type="submit">Lưu nhật ký</button>' + (r ? '<button class="pe-nut pe-nut--vien" type="button" data-huy>Hủy</button>' : '') + '</div>'
        + '<p class="pe-bao" role="status" aria-live="polite"></p></form>';
    }
    function muc(r) {
      var d = r.data, ht = HT.filter(function (x) { return x[0] === d.hoan_thanh; })[0];
      return '<li class="pe-nk" data-id="' + esc(r.id) + '"><p class="pe-nk__dau"><b>' + ngayDep(d.ngay) + '</b> · ' + esc(d.chu_de || tenBai(r.practice_id))
        + (d.phut ? ' · ' + esc(d.phut) + ' phút' : '') + (ht ? ' · <span class="pe-nk__ht pe-nk__ht--' + ht[0] + '">' + ht[1] + '</span>' : '') + '</p>'
        + (d.noi_dung ? '<p>' + esc(d.noi_dung) + '</p>' : '')
        + ((d.truoc || d.sau) ? '<p class="pe-nk__cam">' + esc(d.truoc || '…') + ' → ' + esc(d.sau || '…') + (d.nang_luong ? ' · năng lượng ' + esc(d.nang_luong) + '/5' : '') + '</p>' : (d.nang_luong ? '<p class="pe-nk__cam">Năng lượng ' + esc(d.nang_luong) + '/5</p>' : ''))
        + ((d.diem_truoc != null || d.diem_sau != null) ? '<p class="pe-nk__cam">Tự chấm: ' + esc(d.diem_truoc == null ? '…' : d.diem_truoc) + ' → ' + esc(d.diem_sau == null ? '…' : d.diem_sau) + ' /10</p>' : '')
        + (d.ghi_chu ? '<p class="pe-nk__ghi">' + esc(d.ghi_chu) + '</p>' : '')
        + '<p class="pe-nk__nut"><button type="button" data-sua>Sửa</button><button type="button" data-xoa>Xóa</button></p></li>';
    }
    function ve() {
      docLoai('journal', bai && bai.id).then(function (ds) {
        var nhom = {};
        ds.sort(function (a, b) { return (a.data.ngay + a.created_at) < (b.data.ngay + b.created_at) ? 1 : -1; });
        el.innerHTML = (tatCa && !dangSua ? '' : form(dangSua)) + '<h3 class="pe-h3">' + (tatCa ? 'Lịch sử nhật ký' : 'Nhật ký của bài này') + ' <small>(' + ds.length + ')</small></h3>'
          + (ds.length ? '<ul class="pe-nk-ds">' + ds.map(muc).join('') + '</ul>' : '<p class="pe-trong">Chưa có nhật ký nào.' + (tatCa ? ' Nhật ký được ghi trong từng bài thực hành.' : '') + '</p>');
        nhom = ds;
        var f = $('form', el);
        if (f) {
          if (PE.ghiTu && !dangSua) f.scrollIntoView({ block: 'nearest' });
          f.addEventListener('submit', function (e) {
            e.preventDefault();
            var v = function (n) { var x = f.querySelector('[name="' + n + '"]:checked') || f.elements[n]; return x && x.value !== undefined ? x.value : ''; };
            if (!v('ngay')) return bao($('.pe-bao', f), 'Xin chọn ngày.', 'loi');
            var cu = dangSua ? dangSua.data : (PE.ghiTu || {});
            var data = { practice_id: dangSua ? dangSua.practice_id : (bai ? bai.id : null), session_id: cu.session_id || null, ngay: v('ngay'),
              chu_de: v('chu_de').trim().slice(0, 120), noi_dung: v('noi_dung').trim().slice(0, 300), phut: v('phut') === '' ? null : Math.min(600, Math.max(0, parseInt(v('phut'), 10) || 0)),
              hoan_thanh: v('hoan_thanh') || 'tron', truoc: v('truoc'), sau: v('sau'), nang_luong: v('nang_luong') ? +v('nang_luong') : null, ghi_chu: v('ghi_chu').trim().slice(0, 1000) };
            if (v('diem_truoc') !== '') data.diem_truoc = +v('diem_truoc');
            if (v('diem_sau') !== '') data.diem_sau = +v('diem_sau');
            luu('journal', data, dangSua).then(function () {
              var lan_dau = !dangSua && !nhom.length;
              dangSua = null; PE.ghiTu = null; ve();
              setTimeout(function () { var b = $('.pe-bao', el) || el; nhacTaiKhoan(el, lan_dau); }, 30);
            });
          });
          var h = $('[data-huy]', f); if (h) h.addEventListener('click', function () { dangSua = null; ve(); });
        }
        $$('.pe-nk', el).forEach(function (li) {
          var r = ds.filter(function (x) { return x.id === li.getAttribute('data-id'); })[0];
          $('[data-sua]', li).addEventListener('click', function () { dangSua = r; ve(); setTimeout(function () { var f2 = $('form', el); if (f2) f2.scrollIntoView({ block: 'nearest' }); }, 20); });
          $('[data-xoa]', li).addEventListener('click', function () {
            if (this.getAttribute('data-chac')) return xoaBanGhi(r);
            this.setAttribute('data-chac', '1'); this.textContent = 'Bấm lần nữa để xóa'; var b = this; setTimeout(function () { b.removeAttribute('data-chac'); b.textContent = 'Xóa'; }, 4000);
          });
        });
      });
    }
    document.addEventListener('pe:doi', function () { if (!dangSua && !(document.activeElement && el.contains(document.activeElement) && document.activeElement.form)) ve(); });
    ve();
  }
  function nhacTaiKhoan(el, lan_dau) {
    var b = document.createElement('div'); b.className = 'pe-hop pe-hop--nhe'; b.setAttribute('role', 'status');
    var c = caiDat();
    Dong.trangThai().then(function (mo) {
      if (c.user) b.innerHTML = '<p>Đã lưu. Nhật ký sẽ được đồng bộ vào tài khoản của bạn.</p>';
      else if (mo && lan_dau) b.innerHTML = '<p>Đã lưu trên máy này. Bạn có muốn lưu hành trình thực hành của mình để tiếp tục trên các thiết bị khác không? Hãy tạo tài khoản miễn phí.</p><a class="pe-nut pe-nut--vien" href="/thuc-hanh/so-tay/#tai-khoan">Tạo tài khoản</a>';
      else b.innerHTML = '<p>Đã lưu trên máy này. Bạn có thể xem lại trong <a href="/thuc-hanh/so-tay/#nhat-ky">Sổ tay thực hành</a>.</p>';
      el.insertBefore(b, el.firstChild); setTimeout(function () { b.remove(); }, 12000);
    });
  }

  /* ---------- MODULE 06 · Kiến thức ---------- */
  function tron(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function moduleKienThuc(el, bai) {
    var q = bai.quiz;
    function ve() {
      el.innerHTML = '<p class="pe-mo">' + esc(q.intro || '') + '</p><form class="pe-form" novalidate>' + q.questions.map(function (c, i) {
        var than;
        if (c.type === 'truefalse') than = '<div class="pe-chon">' + [['1', 'Đúng'], ['0', 'Sai']].map(function (x) { return '<label><input type="radio" name="' + c.id + '" value="' + x[0] + '"><span>' + x[1] + '</span></label>'; }).join('') + '</div>';
        else if (c.type === 'match') {
          var phai = tron(c.pairs.map(function (p) { return p[1]; }));
          than = '<div class="pe-ghep">' + c.pairs.map(function (p, k) { return '<label><span>' + esc(p[0]) + '</span><select name="' + c.id + '-' + k + '"><option value="">Chọn…</option>' + phai.map(function (x) { return '<option>' + esc(x) + '</option>'; }).join('') + '</select></label>'; }).join('') + '</div>';
        } else than = '<div class="pe-chon pe-chon--doc">' + c.options.map(function (o, k) { return '<label><input type="radio" name="' + c.id + '" value="' + k + '"><span>' + esc(o) + '</span></label>'; }).join('') + '</div>';
        return '<fieldset class="pe-cau" data-cau="' + esc(c.id) + '"><legend><span>' + (i + 1) + '</span>' + (c.type === 'situation' ? '<em>Tình huống</em> ' : '') + esc(c.text) + '</legend>' + than + '<p class="pe-giai" hidden></p></fieldset>';
      }).join('') + '<button class="pe-nut" type="submit">Xem đáp án</button><p class="pe-bao" role="status" aria-live="polite"></p></form>';
      var f = $('form', el);
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var dung = 0, tl = {}, thieu = 0;
        q.questions.forEach(function (c) {
          var ok, fs = f.querySelector('[data-cau="' + c.id + '"]');
          if (c.type === 'match') {
            var chon = c.pairs.map(function (p, k) { return f.elements[c.id + '-' + k].value; });
            if (chon.indexOf('') >= 0) { thieu++; return; }
            tl[c.id] = chon; ok = c.pairs.every(function (p, k) { return chon[k] === p[1]; });
          } else {
            var x = f.querySelector('input[name="' + c.id + '"]:checked'); if (!x) { thieu++; return; }
            tl[c.id] = +x.value; ok = c.type === 'truefalse' ? (x.value === '1') === !!c.answer : +x.value === c.answer;
          }
          if (ok) dung++;
          var g = $('.pe-giai', fs); g.hidden = false; g.className = 'pe-giai pe-giai--' + (ok ? 'dung' : 'sai');
          g.innerHTML = '<b>' + (ok ? 'Đúng.' : 'Chưa đúng.') + '</b> ' + (c.type === 'match' && !ok ? 'Cặp đúng: ' + c.pairs.map(function (p) { return esc(p[0]) + ' → ' + esc(p[1]); }).join('; ') + '. ' : '') + esc(c.explain);
        });
        if (thieu) { $$('.pe-giai', f).forEach(function (g) { g.hidden = true; }); return bao($('.pe-bao', f), 'Còn ' + thieu + ' câu chưa trả lời.', 'loi'); }
        luu('quiz', { practice_id: bai.id, quiz_id: q.id, answers: tl, score: dung, total: q.questions.length, ngay: ngayCuaMay() }).then(function () {
          bao($('.pe-bao', f), 'Bạn hiểu đúng ' + dung + '/' + q.questions.length + ' câu. Mục tiêu là hiểu đúng, không phải điểm số.', 'ok');
          var n = $('button[type=submit]', f); n.textContent = 'Làm lại'; n.type = 'button'; n.addEventListener('click', ve);
        });
      });
    }
    ve();
  }

  /* ---------- MODULE 05 · Thử thách ---------- */
  function timThuThach(bai) {
    return docLoai('challenge', bai.id).then(function (ds) { return ds.filter(function (r) { return r.data.challenge_id === bai.challenge.id && !r.data.completed_at; })[0] || null; });
  }
  function moduleThuThach(el, bai) {
    var ch = bai.challenge, n = ch.days.length;
    function ve() {
      Promise.all([timThuThach(bai), docLoai('challenge', bai.id)]).then(function (kq) {
        var r = kq[0], xong = kq[1].filter(function (x) { return x.data.challenge_id === ch.id && x.data.completed_at; });
        var daXong = xong.length ? '<p class="pe-huy-hieu-dong">' + xong.map(function (x) { return '<span class="pe-hh">Hoàn thành · ' + ngayDep(x.data.completed_at) + '</span>'; }).join('') + '</p>' : '';
        if (!r) {
          el.innerHTML = '<p class="pe-mo">' + esc(ch.intro) + '</p>' + daXong + '<ol class="pe-tt-xem">' + ch.days.map(function (d) { return '<li><span>Ngày ' + d.day + '</span>' + esc(d.title) + '</li>'; }).join('') + '</ol>'
            + '<button class="pe-nut pe-nut--lon" type="button" data-bd>' + (xong.length ? 'Bắt đầu lại thử thách' : 'Bắt đầu thử thách ' + n + ' ngày') + '</button>';
          $('[data-bd]', el).addEventListener('click', function () { luu('challenge', { practice_id: bai.id, challenge_id: ch.id, title: ch.title, total: n, started_at: bayGio(), days: {}, completed_at: null }).then(ve); });
          return;
        }
        var d = r.data, so = Object.keys(d.days).length, tiep = 1;
        while (d.days[tiep]) tiep++;
        el.innerHTML = '<div class="pe-tt-thanh" role="progressbar" aria-valuemin="0" aria-valuemax="' + n + '" aria-valuenow="' + so + '" aria-label="Tiến trình thử thách"><span style="width:' + (so / n * 100) + '%"></span></div>'
          + '<p class="pe-tt-dem"><b>' + so + '/' + n + '</b> ngày đã hoàn thành · bắt đầu ' + ngayDep(d.started_at) + '. Không cần liên tiếp; bận thì nghỉ, hôm sau làm tiếp.</p>' + daXong
          + '<ol class="pe-tt-ngay">' + ch.days.map(function (x) {
            var xd = d.days[x.day], mo = x.day <= tiep;
            if (!mo) return '<li class="pe-tt-khoa"><span class="pe-tt-so">' + x.day + '</span><b>' + esc(x.title) + '</b><small>Mở sau khi xong ngày ' + (x.day - 1) + '</small></li>';
            return '<li class="' + (xd ? 'pe-tt-xong' : 'pe-tt-nay') + '"><details' + (x.day === tiep ? ' open' : '') + '><summary><span class="pe-tt-so">' + (xd ? '✓' : x.day) + '</span><b>Ngày ' + x.day + ' · ' + esc(x.title) + '</b>'
              + (xd ? '<small>Xong ' + ngayDep(xd.ngay) + '</small>' : '') + '</summary>'
              + '<p><b>Mục tiêu:</b> ' + esc(x.goal) + '</p><ul class="pe-ds">' + x.guide.map(function (g) { return '<li>' + esc(g) + '</li>'; }).join('') + '</ul>'
              + '<p class="pe-tt-meta"><span>Thời lượng: <b>' + esc(x.minutes) + '</b></span></p><p class="pe-tt-nv"><b>Nhiệm vụ:</b> ' + esc(x.task) + '</p>'
              + (xd ? (xd.note ? '<p class="pe-nk__ghi">Cảm nhận: ' + esc(xd.note) + '</p>' : '')
                : '<form class="pe-form pe-tt-form" data-ngay="' + x.day + '"><label>Cảm nhận hôm nay <small>(không bắt buộc)</small><textarea name="note" rows="2" maxlength="500"></textarea></label>'
                + '<div class="pe-nhom-nut"><button class="pe-nut" type="submit">Hoàn thành ngày ' + x.day + '</button>' + (bai.tools.timer ? '<a class="pe-nut pe-nut--vien" href="#dong-ho">Mở đồng hồ</a>' : '') + '</div></form>')
              + '</details></li>';
          }).join('') + '</ol>';
        $$('.pe-tt-form', el).forEach(function (f) {
          f.addEventListener('submit', function (e) {
            e.preventDefault();
            var k = f.getAttribute('data-ngay'); var moi = JSON.parse(JSON.stringify(d));
            moi.days[k] = { done_at: bayGio(), ngay: ngayCuaMay(), note: f.note.value.trim().slice(0, 500) };
            if (Object.keys(moi.days).length >= n) moi.completed_at = bayGio();
            luu('challenge', moi, r).then(function () { ve(); if (moi.completed_at) el.insertAdjacentHTML('afterbegin', '<div class="pe-hop pe-hop--kq" role="status"><h3>Bạn đã hoàn thành ' + esc(ch.title) + '</h3><p>Hãy làm phần <a href="#tu-danh-gia">Tự đánh giá</a>, chọn “Sau thực hành” để nhìn lại hành trình.</p></div>'); });
          });
        });
      });
    }
    document.addEventListener('pe:doi', function () { if (!(document.activeElement && el.contains(document.activeElement))) ve(); });
    ve();
  }

  /* ---------- MODULE 07 · Tiến trình ---------- */
  function moduleTienTrinh(el, bai) {
    function ve() {
      Kho.tatCa().then(function (ds) {
        var t = tongHop(ds, bai && bai.id), hom_nay = ngayCuaMay();
        if (!t.so_ngay && !t.nhat_ky && !t.tu_danh_gia_truoc && !t.kien_thuc) {
          el.innerHTML = '<p class="pe-trong">Chưa có dữ liệu thực hành' + (bai ? ' cho bài này' : '') + '. Tiến trình chỉ hiện những gì bạn đã thực sự ghi nhận: một buổi đồng hồ, một trang nhật ký hay một ngày thử thách.</p>';
          return;
        }
        var tuan = [], max = 60;
        for (var i = 6; i >= 0; i--) { var k = cong(hom_nay, -i); tuan.push([k, t.ngay[k]]); if ((t.ngay[k] || 0) > max) max = t.ngay[k]; }
        var thu = ['CN', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'];
        var thang = []; for (var j = 29; j >= 0; j--) { var kk = cong(hom_nay, -j); thang.push([kk, kk in t.ngay]); }
        var hh = huyHieu(t);
        el.innerHTML = '<div class="pe-so-lieu">'
          + '<p><b>' + t.so_ngay + '</b><small>ngày có thực hành</small></p><p><b>' + Math.round(t.giay / 60) + '</b><small>phút thực hành</small></p>'
          + '<p><b>' + t.buoi + '</b><small>buổi đã ghi nhận</small></p><p><b>' + t.tuan + '/7</b><small>ngày trong tuần qua</small></p></div>'
          + '<h3 class="pe-h3">7 ngày gần đây <small>(phút)</small></h3><div class="pe-cot" role="img" aria-label="Biểu đồ số phút thực hành 7 ngày gần đây">'
          + tuan.map(function (x) { var g = x[1] || 0, cao = x[1] === undefined ? 0 : Math.max(6, g / max * 100); return '<span title="' + ngayDep(x[0]) + ': ' + Math.round(g / 60) + ' phút"><i style="height:' + cao + '%"' + (x[1] !== undefined ? ' class="co"' : '') + '></i><b>' + Math.round(g / 60) + '</b><small>' + thu[new Date(x[0] + 'T12:00:00').getDay()] + '</small></span>'; }).join('') + '</div>'
          + '<h3 class="pe-h3">30 ngày gần đây <small>(' + t.thang + ' ngày có thực hành)</small></h3><div class="pe-lich" role="img" aria-label="Lịch 30 ngày, ô đậm là ngày có thực hành">'
          + thang.map(function (x) { return '<i class="' + (x[1] ? 'co' : '') + '" title="' + ngayDep(x[0]) + '"></i>'; }).join('') + '</div>'
          + (t.ngay_thu_thach ? '<p class="pe-ghi">Ngày thử thách đã hoàn thành: <b>' + t.ngay_thu_thach + '</b></p>' : '')
          + ((t.tu_danh_gia_truoc || t.tu_danh_gia_sau) ? '<h3 class="pe-h3">Tự đánh giá trước và sau</h3><div class="pe-so-sanh"><p><small>Trước</small><b>' + (t.tu_danh_gia_truoc ? esc(t.tu_danh_gia_truoc.diem + '/' + t.tu_danh_gia_truoc.toi_da) : '–') + '</b></p><p><small>Sau</small><b>' + (t.tu_danh_gia_sau ? esc(t.tu_danh_gia_sau.diem + '/' + t.tu_danh_gia_sau.toi_da) : '–') + '</b></p></div>' : '')
          + (t.cam_nhan.length ? '<h3 class="pe-h3">Cảm nhận trước → sau</h3><ul class="pe-cam-ds">' + t.cam_nhan.slice(0, 7).map(function (c) { return '<li><span>' + ngayDep(c.ngay) + '</span>' + esc(c.truoc || '…') + ' → ' + esc(c.sau || '…') + (c.nang_luong ? ' · năng lượng ' + esc(c.nang_luong) + '/5' : '') + '</li>'; }).join('') + '</ul>' : '')
          + (hh.length ? '<h3 class="pe-h3">Huy hiệu</h3><p class="pe-huy-hieu-dong">' + hh.map(function (x) { return '<span class="pe-hh" title="' + esc(x[1]) + '">' + esc(x[0]) + '</span>'; }).join('') + '</p>' : '')
          + '<p><button class="pe-nut pe-nut--vien" type="button" data-bao-cao>Tải báo cáo hành trình</button></p>';
        $('[data-bao-cao]', el).addEventListener('click', function () { taiFile('bao-cao-hanh-trinh-' + hom_nay + '.txt', baoCao(t, bai), 'text/plain;charset=utf-8'); });
      });
    }
    document.addEventListener('pe:doi', ve);
    ve();
  }
  function baoCao(t, bai) {
    var d = ['BÁO CÁO HÀNH TRÌNH THỰC HÀNH · Đức Nghiêm Trí', bai ? 'Bài: ' + bai.title + ' (' + bai.id + ')' : 'Tất cả bài thực hành', 'Ngày lập: ' + ngayDep(ngayCuaMay()), '',
      'Số ngày có thực hành: ' + t.so_ngay, 'Tổng thời lượng: ' + Math.round(t.giay / 60) + ' phút', 'Số buổi đã ghi nhận: ' + t.buoi, 'Số trang nhật ký: ' + t.nhat_ky,
      'Ngày thử thách đã hoàn thành: ' + t.ngay_thu_thach, 'Ngày thực hành trong 7 ngày qua: ' + t.tuan + '; trong 30 ngày qua: ' + t.thang];
    if (t.tu_danh_gia_truoc || t.tu_danh_gia_sau) d.push('Tự đánh giá: trước ' + (t.tu_danh_gia_truoc ? t.tu_danh_gia_truoc.diem + '/' + t.tu_danh_gia_truoc.toi_da : '–') + ', sau ' + (t.tu_danh_gia_sau ? t.tu_danh_gia_sau.diem + '/' + t.tu_danh_gia_sau.toi_da : '–'));
    if (t.cam_nhan.length) { d.push('', 'Cảm nhận gần đây:'); t.cam_nhan.slice(0, 14).forEach(function (c) { d.push('- ' + ngayDep(c.ngay) + ': ' + (c.truoc || '…') + ' → ' + (c.sau || '…')); }); }
    d.push('', 'Số liệu lấy từ chính những gì bạn đã ghi nhận trên thiết bị. Đây không phải đánh giá y khoa.');
    return d.join('\n');
  }

  /* ---------- Sổ tay: thử thách + huy hiệu ---------- */
  function moduleCacThuThach(el) {
    function ve() {
      Kho.tatCa().then(function (ds) {
        var tt = ds.filter(function (r) { return r.kind === 'challenge' && !r.deleted_at; });
        var hh = huyHieu(tongHop(ds));
        el.innerHTML = (tt.length ? '<ul class="pe-tt-tom">' + tt.map(function (r) {
          var d = r.data, so = Object.keys(d.days || {}).length, b = baiDs(d.practice_id);
          return '<li><b>' + esc(d.title || tenBai(d.practice_id)) + '</b><span>' + so + '/' + esc(d.total) + ' ngày · ' + (d.completed_at ? 'Đã hoàn thành ' + ngayDep(d.completed_at) : 'Đang thực hiện') + '</span>'
            + '<span class="pe-tt-thanh"><span style="width:' + Math.min(100, so / (+d.total || 1) * 100) + '%"></span></span>' + (b && !d.completed_at ? '<a href="' + b.url + '#thu-thach">Tiếp tục →</a>' : '') + '</li>';
        }).join('') + '</ul>' : '<p class="pe-trong">Bạn chưa tham gia thử thách nào. <a href="/thuc-hanh/bai-thuc-hanh/">Xem các chương trình →</a></p>')
          + '<h3 class="pe-h3">Huy hiệu</h3>' + (hh.length ? '<p class="pe-huy-hieu-dong">' + hh.map(function (x) { return '<span class="pe-hh" title="' + esc(x[1]) + '">' + esc(x[0]) + '</span>'; }).join('') + '</p>' : '<p class="pe-trong">Chưa có huy hiệu. Huy hiệu là lời ghi nhận, không phải cuộc thi.</p>');
      });
    }
    document.addEventListener('pe:doi', ve); ve();
  }

  /* ---------- MODULE 08 · Nhắc nhở ---------- */
  var THU = [['MO', 'T2', 1], ['TU', 'T3', 2], ['WE', 'T4', 3], ['TH', 'T5', 4], ['FR', 'T6', 5], ['SA', 'T7', 6], ['SU', 'CN', 0]];
  var LOI_NHAC = 'Đã đến lúc dành một chút thời gian chăm sóc bản thân. Bạn có muốn thực hành hôm nay không?';
  function moduleNhacNho(el) {
    function ve() {
      var n = caiDat().nhac || { on: false, days: [], time: '07:00', text: LOI_NHAC, notify: false };
      var quyen = window.Notification ? Notification.permission : 'khong-ho-tro';
      el.innerHTML = '<p class="pe-mo">Nhắc nhở chỉ bật khi bạn chọn. Không có nhắc nhở mặc định.</p><form class="pe-form" novalidate>'
        + '<label class="pe-cong-tac"><input type="checkbox" name="on"' + (n.on ? ' checked' : '') + '><span>Bật nhắc nhở thực hành</span></label>'
        + '<fieldset><legend>Những ngày</legend><div class="pe-chon pe-chon--nho">' + THU.map(function (x) { return '<label><input type="checkbox" name="days" value="' + x[0] + '"' + (n.days.indexOf(x[0]) >= 0 ? ' checked' : '') + '><span>' + x[1] + '</span></label>'; }).join('') + '</div></fieldset>'
        + '<div class="pe-hai"><label>Giờ nhắc<input type="time" name="time" value="' + esc(n.time) + '"></label>'
        + '<label>Lời nhắc<select name="text">' + [LOI_NHAC, 'Hít thở, đứng dậy, cử động một chút nhé.', 'Một việc nhỏ cho thân thể hôm nay.'].map(function (x) { return '<option' + (x === n.text ? ' selected' : '') + '>' + esc(x) + '</option>'; }).join('') + '</select></label></div>'
        + '<div class="pe-nhom-nut"><button class="pe-nut" type="submit">Lưu nhắc nhở</button><button class="pe-nut pe-nut--vien" type="button" data-ics>Thêm vào lịch điện thoại (.ics)</button></div>'
        + '<fieldset class="pe-tb"><legend>Thông báo trên trình duyệt</legend>'
        + (quyen === 'khong-ho-tro' ? '<p class="pe-ghi">Trình duyệt này không hỗ trợ thông báo. Hãy dùng “Thêm vào lịch”.</p>'
          : '<label class="pe-cong-tac"><input type="checkbox" name="notify"' + (n.notify && quyen === 'granted' ? ' checked' : '') + '><span>Hiện thông báo khi đến giờ (cần cho phép)</span></label>'
          + '<p class="pe-ghi">Thông báo trình duyệt chỉ hiện khi web đang mở. Muốn nhắc chắc chắn, hãy thêm vào lịch điện thoại.' + (quyen === 'denied' ? ' Bạn đã chặn thông báo cho web này; có thể mở lại trong cài đặt trình duyệt.' : '') + '</p>')
        + '</fieldset><p class="pe-bao" role="status" aria-live="polite"></p></form>';
      var f = $('form', el);
      function doc() { return { on: f.on.checked, days: $$('input[name=days]:checked', f).map(function (x) { return x.value; }), time: f.time.value || '07:00', text: f.text.value, notify: !!(f.notify && f.notify.checked && window.Notification && Notification.permission === 'granted') }; }
      if (f.notify) f.notify.addEventListener('change', function () {
        var o = this; if (!o.checked) return;
        Notification.requestPermission().then(function (q) { if (q !== 'granted') { o.checked = false; bao($('.pe-bao', f), 'Chưa được phép hiện thông báo.', 'loi'); } });
      });
      f.addEventListener('submit', function (e) {
        e.preventDefault(); var o = doc();
        if (o.on && !o.days.length) return bao($('.pe-bao', f), 'Xin chọn ít nhất một ngày.', 'loi');
        suaCD(function (c) { c.nhac = Object.assign({}, c.nhac || {}, o); });
        bao($('.pe-bao', f), o.on ? 'Đã lưu nhắc nhở.' : 'Đã tắt nhắc nhở.', 'ok');
      });
      $('[data-ics]', f).addEventListener('click', function () {
        var o = doc(); if (!o.days.length) return bao($('.pe-bao', f), 'Xin chọn ít nhất một ngày.', 'loi');
        taiFile('nhac-thuc-hanh.ics', taoIcs(o), 'text/calendar;charset=utf-8');
        bao($('.pe-bao', f), 'Đã tạo file lịch. Mở file để thêm vào lịch của bạn.', 'ok');
      });
    }
    ve();
  }
  function taoIcs(o) {
    var hm = o.time.split(':'), d = new Date(); d.setHours(+hm[0], +hm[1], 0, 0);
    var bd = d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate()) + 'T' + pad(+hm[0]) + pad(+hm[1]) + '00';
    var tem = new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z';
    var thoat = function (s) { return String(s).replace(/([,;\\])/g, '\\$1'); };
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Duc Nghiem Tri//Thuc hanh//VI', 'CALSCALE:GREGORIAN', 'BEGIN:VEVENT',
      'UID:' + uuid() + '@nguyenquynhon.com', 'DTSTAMP:' + tem, 'DTSTART:' + bd, 'DURATION:PT10M',
      'RRULE:FREQ=WEEKLY;BYDAY=' + o.days.join(','), 'SUMMARY:' + thoat('Thực hành · Đức Nghiêm Trí'), 'DESCRIPTION:' + thoat(o.text),
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + thoat(o.text), 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n') + '\r\n';
  }
  PE.taoIcs = taoIcs;
  function kiemNhac() {
    var n = caiDat().nhac; if (!n || !n.on || !n.notify || !window.Notification || Notification.permission !== 'granted') return;
    var bg = new Date(), ma = THU.filter(function (x) { return x[2] === bg.getDay(); })[0][0], hn = ngayCuaMay(bg);
    if (n.days.indexOf(ma) < 0 || n.da_bao === hn) return;
    var hm = n.time.split(':'), moc = new Date(bg); moc.setHours(+hm[0], +hm[1], 0, 0);
    if (bg >= moc && bg - moc < 3600000) { try { new Notification('Đức Nghiêm Trí', { body: n.text, icon: '/assets/icon-512.png', tag: 'pe-nhac' }); } catch (e) { /* Android cần service worker */ } suaCD(function (c) { c.nhac.da_bao = hn; }); }
  }

  /* ---------- Dữ liệu: xuất, phục hồi, xóa ---------- */
  function moduleDuLieu(el) {
    el.innerHTML = '<div class="pe-doc"><p>Dữ liệu thực hành của bạn được lưu <b>trên chính thiết bị này</b> (bộ nhớ IndexedDB của trình duyệt). Web không gửi đi đâu khi bạn chưa có tài khoản.</p>'
      + '<p class="pe-ghi" data-ma-khach></p></div>'
      + '<div class="pe-nhom-nut"><button class="pe-nut" type="button" data-xuat>Xuất toàn bộ (JSON)</button><button class="pe-nut pe-nut--vien" type="button" data-csv>Xuất nhật ký (CSV)</button>'
      + '<label class="pe-nut pe-nut--vien">Phục hồi từ file<input type="file" accept="application/json,.json" data-nhap hidden></label></div>'
      + '<p class="pe-bao" role="status" aria-live="polite" data-bao-dl></p>'
      + '<div class="pe-hop pe-hop--canh"><h3>Xóa dữ liệu trên máy này</h3><p>Xóa mọi nhật ký, phiên thực hành, thử thách và kết quả trên thiết bị này. Không thể hoàn tác. Nên xuất bản sao trước.</p>'
      + '<button class="pe-nut pe-nut--do" type="button" data-xoa-het>Xóa toàn bộ dữ liệu trên máy</button></div>';
    var b = $('[data-bao-dl]', el);
    Kho.tatCa().then(function (ds) {
      var song = ds.filter(function (r) { return !r.deleted_at; });
      $('[data-ma-khach]', el).textContent = 'Đang có ' + song.length + ' bản ghi. Mã khách ẩn danh trên máy này: ' + caiDat().guest_id.slice(0, 14) + '…';
    });
    Kho.tamThoi().then(function (tam) { if (tam) bao(b, 'Trình duyệt đang chặn bộ nhớ lâu dài (có thể do chế độ ẩn danh). Dữ liệu sẽ mất khi đóng trang; hãy xuất bản sao.', 'loi'); });
    $('[data-xuat]', el).addEventListener('click', function () {
      Kho.tatCa().then(function (ds) {
        var goi = { dinh_dang: 'duc-nghiem-tri-thuc-hanh', schema_version: SCHEMA, xuat_luc: bayGio(), guest_id: caiDat().guest_id, ban_ghi: ds.filter(function (r) { return !r.deleted_at; }) };
        taiFile('thuc-hanh-' + ngayCuaMay() + '.json', JSON.stringify(goi, null, 1), 'application/json');
        bao(b, 'Đã xuất ' + goi.ban_ghi.length + ' bản ghi.', 'ok');
      });
    });
    $('[data-csv]', el).addEventListener('click', function () {
      docLoai('journal').then(function (ds) {
        var o = function (s) { return '"' + String(s == null ? '' : s).replace(/"/g, '""') + '"'; };
        var dong = [['Ngày', 'Bài', 'Chủ đề', 'Nội dung', 'Phút', 'Hoàn thành', 'Trước', 'Sau', 'Năng lượng', 'Ghi chú'].map(o).join(',')].concat(ds.map(function (r) {
          var d = r.data; return [d.ngay, tenBai(r.practice_id), d.chu_de, d.noi_dung, d.phut, d.hoan_thanh, d.truoc, d.sau, d.nang_luong, d.ghi_chu].map(o).join(',');
        }));
        taiFile('nhat-ky-thuc-hanh-' + ngayCuaMay() + '.csv', '﻿' + dong.join('\r\n'), 'text/csv;charset=utf-8');
        bao(b, 'Đã xuất ' + ds.length + ' trang nhật ký.', 'ok');
      });
    });
    $('[data-nhap]', el).addEventListener('change', function () {
      var file = this.files[0]; this.value = ''; if (!file) return;
      file.text().then(function (s) { return phucHoi(JSON.parse(s)); }).then(function (k) { bao(b, 'Đã phục hồi: thêm ' + k.them + ', cập nhật ' + k.moi + ', giữ nguyên ' + k.giu + ' bản ghi.', 'ok'); phat(); })
        .catch(function (e) { bao(b, 'Không đọc được file: ' + (e && e.message || 'sai định dạng') + '.', 'loi'); });
    });
    $('[data-xoa-het]', el).addEventListener('click', function () {
      var n = this;
      if (!n.getAttribute('data-chac')) { n.setAttribute('data-chac', '1'); n.textContent = 'Bấm lần nữa để xóa vĩnh viễn'; setTimeout(function () { n.removeAttribute('data-chac'); n.textContent = 'Xóa toàn bộ dữ liệu trên máy'; }, 5000); return; }
      Kho.xoaHet().then(function () { suaCD(function (c) { delete c.nhac; delete c.con_tro; }); bao(b, 'Đã xóa toàn bộ dữ liệu thực hành trên máy này.', 'ok'); n.removeAttribute('data-chac'); n.textContent = 'Xóa toàn bộ dữ liệu trên máy'; phat(); });
    });
  }
  var LOAI = ['session', 'journal', 'assessment', 'quiz', 'challenge'];
  function phucHoi(goi) {
    if (!goi || goi.dinh_dang !== 'duc-nghiem-tri-thuc-hanh' || !Array.isArray(goi.ban_ghi)) throw new Error('không phải file xuất từ Sổ tay thực hành');
    if (goi.schema_version > SCHEMA) throw new Error('file từ phiên bản mới hơn');
    var c = chuSoHuu(), kq = { them: 0, moi: 0, giu: 0 };
    return goi.ban_ghi.reduce(function (p, r) {
      return p.then(function () {
        if (!r || typeof r.id !== 'string' || LOAI.indexOf(r.kind) < 0 || typeof r.data !== 'object' || !r.updated_at) { kq.giu++; return; }
        return Kho.lay(r.id).then(function (cu) {
          if (cu && cu.updated_at >= r.updated_at) { kq.giu++; return; }
          var moi = { id: r.id, kind: r.kind, practice_id: r.practice_id || null, data: r.data, created_at: r.created_at || r.updated_at, updated_at: r.updated_at,
            schema_version: r.schema_version || SCHEMA, deleted_at: r.deleted_at || null, owner_type: c.type, owner_id: c.id, sync_status: c.type === 'user' ? 'pending' : 'local' };
          if (cu) kq.moi++; else kq.them++;
          return Kho.ghi(moi);
        });
      });
    }, Promise.resolve()).then(function () { Dong.hen(); return kq; });
  }
  PE.phucHoi = phucHoi;

  /* ---------- Tài khoản + đồng bộ (chỉ chạy khi máy chủ đã bật) ---------- */
  var Dong = (function () {
    var tt = null, dang = false, hen_gio = null, lui = 2000;
    function goi(duong, than, phuong_thuc) {
      return fetch(API + duong, { method: phuong_thuc || (than ? 'POST' : 'GET'), credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) { var e = new Error(j.loi || ('Lỗi ' + r.status)); e.ma = r.status; throw e; } return j; }); });
    }
    function trangThai() {
      if (!tt) tt = fetch(API + 'trang-thai', { credentials: 'same-origin' }).then(function (r) { return r.ok ? r.json() : { mo: false }; }).then(function (j) { return !!j.mo; }).catch(function () { return false; });
      return tt;
    }
    function chay() {
      var c = caiDat(); if (!c.user || dang) return Promise.resolve(null);
      if (navigator.onLine === false) return Promise.resolve(null);
      dang = true;
      return Kho.tatCa().then(function (ds) {
        var cho = ds.filter(function (r) { return r.owner_type === 'user' && r.owner_id === c.user.id && r.sync_status === 'pending'; });
        var lo = []; for (var i = 0; i < cho.length; i += 100) lo.push(cho.slice(i, i + 100)); if (!lo.length) lo.push([]);
        var ket = { gui: 0, nhan: 0, xung_dot: 0 };
        return lo.reduce(function (p, phan) {
          return p.then(function () {
            return goi('dong-bo', { ban_ghi: phan.map(goiBanGhi), con_tro: caiDat().con_tro || 0 }).then(function (j) { return apDung(phan, j, ket); });
          });
        }, Promise.resolve()).then(function () { suaCD(function (x) { x.dong_bo_luc = bayGio(); }); lui = 2000; dang = false; phat(); return ket; });
      }).catch(function (e) {
        dang = false;
        if (e && e.ma === 401) { suaCD(function (x) { x.het_phien = true; }); return Promise.reject(e); }
        clearTimeout(hen_gio); hen_gio = setTimeout(chay, lui); lui = Math.min(lui * 2, 300000); // thử lại khi mất mạng
        return Promise.reject(e);
      });
    }
    function goiBanGhi(r) { return { id: r.id, kind: r.kind, practice_id: r.practice_id, data: r.data, created_at: r.created_at, updated_at: r.updated_at, deleted_at: r.deleted_at, schema_version: r.schema_version }; }
    function apDung(phan, j, ket) {
      var c = caiDat(), theo = {}; phan.forEach(function (r) { theo[r.id] = r; });
      var viec = (j.ket_qua || []).map(function (k) {
        var cu = theo[k.id]; if (!cu) return null;
        if (k.tt === 'ok') { ket.gui++; return Kho.lay(k.id).then(function (bay) { if (bay && bay.updated_at === cu.updated_at) { bay.sync_status = 'synced'; return Kho.ghi(bay); } }); }
        if (k.tt === 'xung_dot' && k.ban_ghi) { ket.xung_dot++; return Kho.ghi(tuMayChu(k.ban_ghi, c)); }
        return null;
      });
      (j.moi || []).forEach(function (s) {
        viec.push(Kho.lay(s.id).then(function (cu) {
          if (cu && cu.sync_status === 'pending' && cu.updated_at > s.updated_at) return;
          ket.nhan++; return Kho.ghi(tuMayChu(s, c));
        }));
      });
      return Promise.all(viec).then(function () { suaCD(function (x) { x.con_tro = j.con_tro; }); });
    }
    function tuMayChu(s, c) { return { id: s.id, kind: s.kind, practice_id: s.practice_id, data: s.data, created_at: s.created_at, updated_at: s.updated_at, deleted_at: s.deleted_at, schema_version: s.schema_version || SCHEMA, owner_type: 'user', owner_id: c.user.id, sync_status: 'synced' }; }
    function hen() { var c = docCD(); if (!c.user) return; clearTimeout(hen_gio); hen_gio = setTimeout(function () { chay().catch(function () {}); }, 1500); }
    addEventListener('online', function () { hen(); });
    return { goi: goi, trangThai: trangThai, chay: chay, hen: hen };
  })();
  PE.dong = Dong;

  function moduleTaiKhoan(el) {
    function demKhach() {
      return Kho.tatCa().then(function (ds) {
        var g = caiDat().guest_id, d = {};
        ds.filter(function (r) { return r.owner_type === 'guest' && !r.deleted_at; }).forEach(function (r) { d[r.kind] = (d[r.kind] || 0) + 1; });
        d._tong = Object.keys(d).reduce(function (s, k) { return s + d[k]; }, 0); d._g = g; return d;
      });
    }
    var TEN = { journal: 'Nhật ký', session: 'Phiên đồng hồ', challenge: 'Thử thách', assessment: 'Tự đánh giá', quiz: 'Kiến thức' };
    function ve() {
      var c = caiDat();
      Dong.trangThai().then(function (mo) {
        if (!mo) {
          el.innerHTML = '<div class="pe-doc"><p><b>Tài khoản thành viên đang được chuẩn bị, chưa mở.</b></p><p>Bạn vẫn dùng đầy đủ mọi công cụ thực hành mà không cần đăng ký. Dữ liệu lưu trên máy này; khi cần, hãy <a href="#du-lieu">xuất bản sao</a> để giữ hoặc chuyển sang máy khác.</p></div>';
          return;
        }
        if (!c.user) {
          el.innerHTML = '<div class="pe-doc"><p>Tài khoản miễn phí giúp bạn lưu hành trình và tiếp tục trên các thiết bị khác. Không bắt buộc: không có tài khoản bạn vẫn thực hành bình thường.</p></div>'
            + '<div class="pe-hai pe-tk"><form class="pe-form" data-dk novalidate><h3>Tạo tài khoản</h3>'
            + '<label>Email hoặc số điện thoại<input name="ten_dang_nhap" required maxlength="80" autocomplete="username"></label>'
            + '<label>Tên hiển thị <small>(không bắt buộc)</small><input name="ten_hien_thi" maxlength="60" autocomplete="nickname"></label>'
            + '<label>Mật khẩu <small>(ít nhất 8 ký tự)</small><input name="mat_khau" type="password" required minlength="8" autocomplete="new-password"></label>'
            + '<label class="pe-dong-y"><input type="checkbox" name="dong_y" required><span>Tôi đồng ý để Đức Nghiêm Trí lưu dữ liệu thực hành của tôi nhằm đồng bộ giữa các thiết bị. Tôi có thể xuất hoặc xóa bất cứ lúc nào.</span></label>'
            + '<button class="pe-nut" type="submit">Tạo tài khoản</button><p class="pe-bao" role="status" aria-live="polite"></p></form>'
            + '<form class="pe-form" data-dn novalidate><h3>Đăng nhập</h3>'
            + '<label>Email hoặc số điện thoại<input name="ten_dang_nhap" required maxlength="80" autocomplete="username"></label>'
            + '<label>Mật khẩu<input name="mat_khau" type="password" required autocomplete="current-password"></label>'
            + '<button class="pe-nut" type="submit">Đăng nhập</button><p class="pe-bao" role="status" aria-live="polite"></p>'
            + '<details class="pe-quen"><summary>Quên mật khẩu?</summary><p class="pe-ghi">Dùng mã khôi phục được cấp khi tạo tài khoản.</p>'
            + '<label>Mã khôi phục<input name="ma_khoi_phuc" maxlength="40" autocomplete="off"></label><label>Mật khẩu mới<input name="mat_khau_moi" type="password" minlength="8" autocomplete="new-password"></label>'
            + '<button class="pe-nut pe-nut--vien" type="button" data-kp>Đặt lại mật khẩu</button></details></form></div>';
          var dk = $('[data-dk]', el), dn = $('[data-dn]', el);
          dk.addEventListener('submit', function (e) {
            e.preventDefault(); var b = $('.pe-bao', dk);
            if (!dk.dong_y.checked) return bao(b, 'Xin đánh dấu đồng ý lưu dữ liệu.', 'loi');
            if (dk.mat_khau.value.length < 8) return bao(b, 'Mật khẩu cần ít nhất 8 ký tự.', 'loi');
            Dong.goi('dang-ky', { ten_dang_nhap: dk.ten_dang_nhap.value, ten_hien_thi: dk.ten_hien_thi.value, mat_khau: dk.mat_khau.value, dong_y: true, guest_id: caiDat().guest_id })
              .then(function (j) { daVao(j.nguoi, j.ma_khoi_phuc); }).catch(function (e2) { bao(b, e2.message, 'loi'); });
          });
          dn.addEventListener('submit', function (e) {
            e.preventDefault(); var b = $('.pe-bao', dn);
            Dong.goi('dang-nhap', { ten_dang_nhap: dn.ten_dang_nhap.value, mat_khau: dn.mat_khau.value }).then(function (j) { daVao(j.nguoi); }).catch(function (e2) { bao(b, e2.message, 'loi'); });
          });
          $('[data-kp]', dn).addEventListener('click', function () {
            var b = $('.pe-bao', dn);
            Dong.goi('khoi-phuc', { ten_dang_nhap: dn.ten_dang_nhap.value, ma_khoi_phuc: dn.ma_khoi_phuc.value, mat_khau_moi: dn.mat_khau_moi.value })
              .then(function (j) { daVao(j.nguoi, j.ma_khoi_phuc); }).catch(function (e2) { bao(b, e2.message, 'loi'); });
          });
          return;
        }
        demKhach().then(function (d) {
          el.innerHTML = '<div class="pe-doc"><p>Đang đăng nhập: <b>' + esc(c.user.ten || c.user.ten_dang_nhap) + '</b>' + (c.het_phien ? ' <span class="pe-bao--loi">(phiên đã hết, xin đăng nhập lại)</span>' : '') + '</p>'
            + '<p class="pe-ghi">Lần đồng bộ gần nhất: ' + (c.dong_bo_luc ? new Date(c.dong_bo_luc).toLocaleString('vi-VN') : 'chưa có') + '</p></div>'
            + (d._tong ? '<div class="pe-hop" data-chuyen><h3>Chuyển dữ liệu trên máy này vào tài khoản</h3><p>Trên máy này đang có:</p><ul class="pe-ds">'
              + Object.keys(TEN).filter(function (k) { return d[k]; }).map(function (k) { return '<li>' + TEN[k] + ': <b>' + d[k] + '</b></li>'; }).join('')
              + '</ul><p class="pe-ghi">Bản sao trên máy vẫn được giữ. Bản ghi đã có trên máy chủ sẽ không bị tạo trùng.</p><div class="pe-nhom-nut"><button class="pe-nut" type="button" data-xac-nhan>Chuyển ' + d._tong + ' bản ghi lên tài khoản</button><button class="pe-nut pe-nut--vien" type="button" data-de-sau>Để sau</button></div></div>' : '')
            + '<div class="pe-nhom-nut"><button class="pe-nut" type="button" data-dong>Đồng bộ ngay</button><button class="pe-nut pe-nut--vien" type="button" data-xuat-mc>Tải dữ liệu trên máy chủ</button><button class="pe-nut pe-nut--vien" type="button" data-thoat>Đăng xuất</button></div>'
            + '<p class="pe-bao" role="status" aria-live="polite" data-bao-tk></p>'
            + '<div class="pe-hop pe-hop--canh"><h3>Xóa trên máy chủ</h3><p>Xóa toàn bộ dữ liệu thực hành đã đồng bộ, hoặc xóa luôn tài khoản. Dữ liệu trên máy này không bị ảnh hưởng.</p>'
            + '<div class="pe-nhom-nut"><button class="pe-nut pe-nut--do" type="button" data-xoa-mc>Xóa dữ liệu trên máy chủ</button><button class="pe-nut pe-nut--do" type="button" data-xoa-tk>Xóa tài khoản</button></div></div>';
          var b = $('[data-bao-tk]', el);
          function hai_lan(nut, fn) { nut.addEventListener('click', function () { if (!nut.getAttribute('data-chac')) { nut.setAttribute('data-chac', '1'); var cu = nut.textContent; nut.textContent = 'Bấm lần nữa để xác nhận'; setTimeout(function () { nut.removeAttribute('data-chac'); nut.textContent = cu; }, 5000); return; } fn(); }); }
          var xn = $('[data-xac-nhan]', el);
          if (xn) {
            xn.addEventListener('click', function () { chuyenKhach().then(function (k) { bao(b, 'Đã chuyển và kiểm tra ' + k.da_kiem + '/' + k.tong + ' bản ghi trên máy chủ.' + (k.thieu ? ' Còn ' + k.thieu + ' bản ghi chờ đồng bộ lại.' : ''), k.thieu ? 'loi' : 'ok'); setTimeout(ve, 1600); }).catch(function (e) { bao(b, 'Chưa chuyển được: ' + e.message + '. Dữ liệu vẫn còn trên máy.', 'loi'); }); });
            $('[data-de-sau]', el).addEventListener('click', function () { $('[data-chuyen]', el).remove(); });
          }
          $('[data-dong]', el).addEventListener('click', function () { Dong.chay().then(function (k) { bao(b, k ? 'Đã đồng bộ: gửi ' + k.gui + ', nhận ' + k.nhan + (k.xung_dot ? ', ' + k.xung_dot + ' bản ghi lấy theo bản mới hơn trên máy chủ' : '') + '.' : 'Không có mạng, sẽ thử lại sau.', 'ok'); }).catch(function (e) { bao(b, 'Chưa đồng bộ được (' + e.message + '). Sẽ tự thử lại.', 'loi'); }); });
          $('[data-xuat-mc]', el).addEventListener('click', function () { Dong.goi('xuat').then(function (j) { taiFile('thuc-hanh-may-chu-' + ngayCuaMay() + '.json', JSON.stringify(j, null, 1), 'application/json'); }).catch(function (e) { bao(b, e.message, 'loi'); }); });
          $('[data-thoat]', el).addEventListener('click', function () { Dong.goi('dang-xuat', {}).catch(function () {}).then(function () { suaCD(function (x) { delete x.user; delete x.con_tro; delete x.het_phien; }); ve(); }); });
          hai_lan($('[data-xoa-mc]', el), function () { Dong.goi('xoa-du-lieu', { xac_nhan: 'XOA' }).then(function (j) { bao(b, 'Đã xóa ' + j.da_xoa + ' bản ghi trên máy chủ.', 'ok'); suaCD(function (x) { x.con_tro = 0; }); }).catch(function (e) { bao(b, e.message, 'loi'); }); });
          hai_lan($('[data-xoa-tk]', el), function () { Dong.goi('xoa-tai-khoan', { xac_nhan: 'XOA' }).then(function () { suaCD(function (x) { delete x.user; delete x.con_tro; }); ve(); }).catch(function (e) { bao(b, e.message, 'loi'); }); });
        });
      });
    }
    function daVao(nguoi, ma) {
      suaCD(function (c) { c.user = { id: nguoi.id, ten: nguoi.ten_hien_thi, ten_dang_nhap: nguoi.ten_dang_nhap }; c.con_tro = 0; delete c.het_phien; });
      ve();
      if (ma) setTimeout(function () { el.insertAdjacentHTML('afterbegin', '<div class="pe-hop pe-hop--kq" role="alert"><h3>Mã khôi phục của bạn</h3><p class="pe-ma">' + esc(ma) + '</p><p>Hãy chép và cất mã này. Khi quên mật khẩu, bạn cần mã này để đặt lại. Mã chỉ hiện một lần.</p></div>'); }, 50);
      Dong.chay().catch(function () {});
    }
    // Chuyển dữ liệu khách → thành viên: đổi chủ sở hữu, gửi lên, rồi đối chiếu với máy chủ; bản sao trên máy vẫn giữ.
    function chuyenKhach() {
      var c = caiDat();
      return Kho.tatCa().then(function (ds) {
        var khach = ds.filter(function (r) { return r.owner_type === 'guest' && !r.deleted_at; });
        return Promise.all(khach.map(function (r) { r.owner_type = 'user'; r.owner_id = c.user.id; r.sync_status = 'pending'; return Kho.ghi(r); })).then(function () { return khach; });
      }).then(function (khach) {
        return Dong.goi('khach', { guest_id: c.guest_id, so_ban_ghi: khach.length }).catch(function () {}).then(function () { return Dong.chay(); }).then(function () { return Dong.goi('xuat'); }).then(function (j) {
          var co = {}; (j.ban_ghi || []).forEach(function (s) { co[s.id] = 1; });
          var da = khach.filter(function (r) { return co[r.id]; }).length;
          return { tong: khach.length, da_kiem: da, thieu: khach.length - da };
        });
      });
    }
    document.addEventListener('pe:doi', function () { if (!(document.activeElement && el.contains(document.activeElement) && document.activeElement.tagName === 'INPUT')) { /* giữ nguyên form đang nhập */ } });
    ve();
  }

  /* ---------- tiến độ nhỏ trên thẻ ở trang danh sách ---------- */
  function tienDoThe() {
    $$('[data-pe-tien-do]').forEach(function (i) {
      var id = i.getAttribute('data-pe-tien-do');
      docLoai('challenge', id).then(function (ds) {
        var r = ds.filter(function (x) { return !x.data.completed_at; })[0], x = ds.filter(function (x2) { return x2.data.completed_at; })[0];
        i.textContent = r ? 'Đang làm: ' + Object.keys(r.data.days).length + '/' + r.data.total + ' ngày' : (x ? 'Đã hoàn thành ✓' : '');
      });
    });
  }

  /* ---------- khởi động ---------- */
  function khoiDong() {
    caiDat();
    tabs();
    var M = { assessment: moduleTuDanhGia, timer: moduleDongHo, journal: moduleNhatKy, quiz: moduleKienThuc, challenge: moduleThuThach, progress: moduleTienTrinh,
      challenges: moduleCacThuThach, reminder: moduleNhacNho, done: moduleDaTap, data: moduleDuLieu, account: moduleTaiKhoan };
    $$('[data-pe]').forEach(function (el) {
      var k = el.getAttribute('data-pe'), b = el.hasAttribute('data-pe-tat-ca') ? null : BAI;
      if (!M[k]) return;
      if (['assessment', 'timer', 'quiz', 'challenge', 'done'].indexOf(k) >= 0 && !b) return;
      try { M[k](el, b); } catch (e) { el.innerHTML = '<p class="pe-bao pe-bao--loi">Công cụ này chưa chạy được trên trình duyệt của bạn.</p>'; if (window.console) console.error(e); }
    });
    tienDoThe();
    kiemNhac(); setInterval(kiemNhac, 30000);
    if (caiDat().user) Dong.trangThai().then(function (mo) { if (mo) Dong.chay().catch(function () {}); });
    PE.san_sang = true; document.documentElement.setAttribute('data-pe-san-sang', '1');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', khoiDong); else khoiDong();
})();
