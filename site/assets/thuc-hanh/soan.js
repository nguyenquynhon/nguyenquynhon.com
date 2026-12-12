/* Practice Engine · trang Soạn bài thực hành (quản trị, chạy hoàn toàn trên trình duyệt).
 * Soạn/sửa một bài → kiểm tra theo đúng quy tắc của build.py → tải file JSON.
 * Đặt file vào noi-dung/thuc-hanh/<MÃ>.json rồi chạy build.py là bài lên web, không sửa mã giao diện.
 * Cú pháp ô câu hỏi xem ngay trong trang. */
(function () {
  'use strict';
  var goc = document.querySelector('[data-pe-soan]'); if (!goc) return;
  var TAT_CA = window.PE_TAT_CA || [];
  var CONG_CU = [['guide', 'Giới thiệu + Hướng dẫn'], ['assessment', 'Tự đánh giá'], ['timer', 'Đồng hồ'], ['journal', 'Nhật ký'], ['quiz', 'Kiến thức'], ['challenge', 'Thử thách'], ['progress', 'Tiến trình']];
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function dong(a) { return (a || []).join('\n'); }
  function tach(s) { return String(s || '').split('\n').map(function (x) { return x.trim(); }).filter(Boolean); }
  var MAU = { schema_version: 1, id: '', slug: '', title: '', subtitle: '', collection: '108-phap-lanh', collection_label: '108 Pháp lành', category: 'than', category_label: 'Thân',
    level: 'co-ban', level_label: 'Cơ bản', duration_label: '', review_status: 'nhap', reviewed_by: '', reviewed_at: '', visible: true, image: { file: '', alt: '' },
    tools: { guide: true, journal: true, progress: true }, intro: [], goal: '', benefits: [], benefits_note: '', audience: [], not_for: [], prepare: [], steps: [], media: { video: null, audio: null, video_note: '' },
    safety: [], stop_signs: [], emergency: 'Đau ngực, khó thở nặng, yếu liệt một bên hoặc ngất: gọi 115 ngay.', timer: { presets: [3, 5, 10], default: 5 },
    assessment: { id: '', title: '', intro: '', questions: [], bands: [], note: '' }, quiz: { id: '', title: '', intro: '', questions: [] }, challenge: { id: '', title: '', intro: '', days: [] }, related: [] };

  // ---- câu hỏi ⇄ chữ ----
  function tdRaChu(qs) {
    return (qs || []).map(function (q) {
      if (q.type === 'scale') return '? scale ' + q.min + '-' + q.max + ' | ' + q.text;
      return '? ' + q.type + ' | ' + q.text + '\n' + q.options.map(function (o) { return '- ' + o.label + ' = ' + o.value; }).join('\n');
    }).join('\n\n');
  }
  function chuRaTd(s) {
    var ds = [], q = null, i = 0;
    tach(s).forEach(function (x) {
      var m;
      if ((m = x.match(/^\?\s*scale\s+(\d+)\s*-\s*(\d+)\s*\|\s*(.+)$/))) { q = { id: 'q' + (++i), type: 'scale', min: +m[1], max: +m[2], text: m[3] }; ds.push(q); }
      else if ((m = x.match(/^\?\s*(single|truefalse|habit|body)\s*\|\s*(.+)$/))) { q = { id: 'q' + (++i), type: m[1], text: m[2], options: [] }; ds.push(q); }
      else if ((m = x.match(/^-\s*(.+?)\s*=\s*(-?\d+)$/)) && q && q.options) q.options.push({ label: m[1], value: +m[2] });
      else throw new Error('Tự đánh giá: không hiểu dòng “' + x + '”');
    });
    return ds;
  }
  function ktRaChu(qs) {
    return (qs || []).map(function (q) {
      var d = ['? ' + q.type + (q.type === 'truefalse' ? (q.answer ? ' dung' : ' sai') : '') + ' | ' + q.text];
      if (q.type === 'match') q.pairs.forEach(function (p) { d.push('= ' + p[0] + ' => ' + p[1]); });
      else if (q.type !== 'truefalse') q.options.forEach(function (o, k) { d.push((k === q.answer ? '* ' : '- ') + o); });
      d.push('! ' + q.explain); return d.join('\n');
    }).join('\n\n');
  }
  function chuRaKt(s) {
    var ds = [], q = null, i = 0;
    tach(s).forEach(function (x) {
      var m;
      if ((m = x.match(/^\?\s*(single|situation|match)\s*\|\s*(.+)$/))) { q = { id: 'k' + (++i), type: m[1], text: m[2] }; if (m[1] === 'match') q.pairs = []; else q.options = []; ds.push(q); }
      else if ((m = x.match(/^\?\s*truefalse\s+(dung|sai)\s*\|\s*(.+)$/))) { q = { id: 'k' + (++i), type: 'truefalse', answer: m[1] === 'dung', text: m[2] }; ds.push(q); }
      else if ((m = x.match(/^([-*])\s*(.+)$/)) && q && q.options) { if (m[1] === '*') q.answer = q.options.length; q.options.push(m[2]); }
      else if ((m = x.match(/^=\s*(.+?)\s*=>\s*(.+)$/)) && q && q.pairs) q.pairs.push([m[1], m[2]]);
      else if ((m = x.match(/^!\s*(.+)$/)) && q) q.explain = m[1];
      else throw new Error('Kiến thức: không hiểu dòng “' + x + '”');
    });
    return ds;
  }
  function bandRaChu(b) { return (b || []).map(function (x) { return x.min + '-' + x.max + ' | ' + x.title + ' | ' + x.text; }).join('\n'); }
  function chuRaBand(s) { return tach(s).map(function (x) { var m = x.match(/^(\d+)\s*-\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+)$/); if (!m) throw new Error('Mức điểm: không hiểu dòng “' + x + '”'); return { min: +m[1], max: +m[2], title: m[3], text: m[4] }; }); }

  // ---- kiểm tra (giống pe_kiem trong build.py) ----
  function kiem(b) {
    var loi = [];
    if (!/^[A-Z]{2,4}-[A-Za-z0-9-]{1,60}$/.test(b.id)) loi.push('Mã bài dạng PL-001, PL-T01 hoặc AS-JP001.');
    if (!/^[a-z0-9-]+$/.test(b.slug)) loi.push('Đường dẫn (slug) chỉ gồm chữ thường không dấu, số, dấu gạch.');
    if (!b.title) loi.push('Thiếu tên bài.');
    if (!b.stop_signs.length) loi.push('Mỗi bài phải có dấu hiệu cần dừng thực hành.');
    if (b.tools.assessment) { if (!b.assessment.id || !b.assessment.questions.length) loi.push('Bật Tự đánh giá nhưng thiếu mã bộ câu hỏi hoặc câu hỏi.'); if (!b.assessment.bands.length) loi.push('Tự đánh giá thiếu mức điểm và lời gợi ý.');
      b.assessment.questions.forEach(function (q) { if (q.type !== 'scale' && !q.options.length) loi.push('Câu “' + q.text + '” thiếu lựa chọn.'); }); }
    if (b.tools.quiz) b.quiz.questions.forEach(function (q) {
      if (!q.explain) loi.push('Câu “' + q.text + '” thiếu lời giải thích (dòng bắt đầu bằng !).');
      if (q.type === 'match' && q.pairs.length < 2) loi.push('Câu ghép “' + q.text + '” cần ít nhất 2 cặp.');
      if ((q.type === 'single' || q.type === 'situation') && typeof q.answer !== 'number') loi.push('Câu “' + q.text + '” chưa đánh dấu đáp án đúng (dòng bắt đầu bằng *).');
    });
    if (b.tools.challenge && !b.challenge.days.length) loi.push('Bật Thử thách nhưng chưa có ngày nào.');
    if (b.id && TAT_CA.some(function (x) { return x.id !== b.id && x.slug === b.slug; })) loi.push('Đường dẫn trùng với bài khác.');
    return loi;
  }

  function ngayHtml(d, i) {
    return '<div class="pe-soan__lap" data-ngay><b>Ngày ' + (i + 1) + '</b><label>Chủ đề<input name="d_title" value="' + esc(d.title) + '"></label><label>Mục tiêu<input name="d_goal" value="' + esc(d.goal) + '"></label>'
      + '<label>Hướng dẫn (mỗi dòng một ý)<textarea name="d_guide" rows="3">' + esc(dong(d.guide)) + '</textarea></label><div class="pe-hai"><label>Thời lượng<input name="d_minutes" value="' + esc(d.minutes) + '"></label><label>Nhiệm vụ<input name="d_task" value="' + esc(d.task) + '"></label></div>'
      + '<button class="pe-nut pe-nut--do" type="button" data-bo-ngay>Bỏ ngày này</button></div>';
  }

  function ve(b) {
    b = JSON.parse(JSON.stringify(Object.assign({}, MAU, b)));
    goc.innerHTML = '<form class="pe-form pe-soan" novalidate>'
      + '<fieldset><legend>Chọn bài</legend><div class="pe-hai"><label>Mở bài có sẵn<select data-mo><option value="">— Bài mới —</option>' + TAT_CA.map(function (x) { return '<option value="' + esc(x.id) + '"' + (x.id === b.id ? ' selected' : '') + '>' + esc(x.id + ' · ' + x.title) + '</option>'; }).join('') + '</select></label>'
      + '<label>Hoặc mở file JSON<input type="file" accept=".json,application/json" data-file></label></div></fieldset>'
      + '<fieldset><legend>Thông tin chung</legend><div class="pe-hai"><label>Mã bài<input name="id" value="' + esc(b.id) + '" placeholder="PL-002"></label><label>Đường dẫn (slug)<input name="slug" value="' + esc(b.slug) + '"></label></div>'
      + '<label>Tên bài<input name="title" value="' + esc(b.title) + '"></label><label>Dòng phụ<input name="subtitle" value="' + esc(b.subtitle) + '"></label>'
      + '<div class="pe-hai"><label>Thuộc kho<input name="collection_label" value="' + esc(b.collection_label) + '"></label><label>Nhóm<input name="category_label" value="' + esc(b.category_label) + '"></label>'
      + '<label>Cấp độ<input name="level_label" value="' + esc(b.level_label) + '"></label><label>Thời gian<input name="duration_label" value="' + esc(b.duration_label) + '"></label></div>'
      + '<div class="pe-hai"><label>Trạng thái duyệt<select name="review_status">' + [['nhap', 'Bản nháp'], ['cho_duyet', 'Chờ Quý Nhơn duyệt'], ['da_duyet', 'Đã duyệt']].map(function (x) { return '<option value="' + x[0] + '"' + (b.review_status === x[0] ? ' selected' : '') + '>' + x[1] + '</option>'; }).join('') + '</select></label>'
      + '<label>Người duyệt<input name="reviewed_by" value="' + esc(b.reviewed_by) + '"></label></div>'
      + '<label class="pe-cong-tac"><input type="checkbox" name="visible"' + (b.visible ? ' checked' : '') + '><span>Hiện bài trên web (bỏ chọn = ẩn bài)</span></label>'
      + '<div class="pe-hai"><label>Ảnh (tên trong assets/img, không đuôi)<input name="image_file" value="' + esc(b.image.file) + '"></label><label>Mô tả ảnh<input name="image_alt" value="' + esc(b.image.alt) + '"></label></div></fieldset>'
      + '<fieldset><legend>Công cụ của bài</legend><div class="pe-soan__cong-cu">' + CONG_CU.map(function (x) { return '<label><input type="checkbox" name="tool_' + x[0] + '"' + (b.tools[x[0]] ? ' checked' : '') + '>' + x[1] + '</label>'; }).join('') + '</div></fieldset>'
      + '<fieldset><legend>Giới thiệu</legend><label>Đoạn giới thiệu (mỗi dòng một đoạn)<textarea name="intro" rows="4">' + esc(dong(b.intro)) + '</textarea></label>'
      + '<label>Mục tiêu<input name="goal" value="' + esc(b.goal) + '"></label><label>Lợi ích (mỗi dòng một ý)<textarea name="benefits" rows="3">' + esc(dong(b.benefits)) + '</textarea></label>'
      + '<label>Ghi chú dưới lợi ích<input name="benefits_note" value="' + esc(b.benefits_note) + '"></label><label>Phù hợp với<textarea name="audience" rows="2">' + esc(dong(b.audience)) + '</textarea></label>'
      + '<label>Cần hỏi ý kiến chuyên môn trước<textarea name="not_for" rows="3">' + esc(dong(b.not_for)) + '</textarea></label>'
      + '<label>Đọc thêm (mỗi dòng: Tên | đường dẫn)<textarea name="related" rows="2">' + esc((b.related || []).map(function (r) { return r.label + ' | ' + r.href; }).join('\n')) + '</textarea></label></fieldset>'
      + '<fieldset><legend>Hướng dẫn và an toàn</legend><label>Chuẩn bị<textarea name="prepare" rows="3">' + esc(dong(b.prepare)) + '</textarea></label>'
      + '<label>Các bước (mỗi dòng: Tiêu đề | Nội dung)<textarea name="steps" rows="5">' + esc((b.steps || []).map(function (s) { return s.title + ' | ' + s.text; }).join('\n')) + '</textarea></label>'
      + '<div class="pe-hai"><label>Video (đường dẫn, để trống nếu chưa có)<input name="video" value="' + esc(b.media.video || '') + '"></label><label>Audio (đường dẫn)<input name="audio" value="' + esc(b.media.audio || '') + '"></label></div>'
      + '<label>Ghi chú khi chưa có video<input name="video_note" value="' + esc(b.media.video_note || '') + '"></label>'
      + '<label>Lưu ý an toàn<textarea name="safety" rows="3">' + esc(dong(b.safety)) + '</textarea></label><label>Dấu hiệu cần dừng (bắt buộc)<textarea name="stop_signs" rows="4">' + esc(dong(b.stop_signs)) + '</textarea></label>'
      + '<label>Câu khẩn cấp<input name="emergency" value="' + esc(b.emergency) + '"></label></fieldset>'
      + '<fieldset><legend>Đồng hồ</legend><div class="pe-hai"><label>Các mức phút (cách nhau dấu phẩy)<input name="presets" value="' + esc(b.timer.presets.join(', ')) + '"></label><label>Mức mặc định<input name="timer_default" type="number" value="' + esc(b.timer.default) + '"></label></div></fieldset>'
      + '<fieldset><legend>Tự đánh giá</legend><div class="pe-hai"><label>Mã bộ câu hỏi<input name="a_id" value="' + esc(b.assessment.id) + '" placeholder="TD-PL002"></label><label>Tên<input name="a_title" value="' + esc(b.assessment.title) + '"></label></div>'
      + '<label>Lời dẫn<input name="a_intro" value="' + esc(b.assessment.intro) + '"></label>'
      + '<label>Câu hỏi <small>(? loại | câu hỏi, loại: habit, body, single, truefalse, scale 1-5; dòng “- lựa chọn = điểm”)</small><textarea name="a_q" rows="10">' + esc(tdRaChu(b.assessment.questions)) + '</textarea></label>'
      + '<label>Mức điểm <small>(mỗi dòng: từ-đến | tiêu đề | lời gợi ý)</small><textarea name="a_bands" rows="3">' + esc(bandRaChu(b.assessment.bands)) + '</textarea></label>'
      + '<label>Ghi chú kết quả<input name="a_note" value="' + esc(b.assessment.note) + '"></label></fieldset>'
      + '<fieldset><legend>Kiến thức</legend><div class="pe-hai"><label>Mã<input name="q_id" value="' + esc(b.quiz.id) + '" placeholder="KT-PL002"></label><label>Tên<input name="q_title" value="' + esc(b.quiz.title) + '"></label></div>'
      + '<label>Lời dẫn<input name="q_intro" value="' + esc(b.quiz.intro) + '"></label>'
      + '<label>Câu hỏi <small>(? single | …, ? situation | …, ? truefalse dung|sai | …, ? match | …; “- sai”, “* đúng”, “= trái => phải”, “! giải thích”)</small><textarea name="q_q" rows="12">' + esc(ktRaChu(b.quiz.questions)) + '</textarea></label></fieldset>'
      + '<fieldset><legend>Thử thách</legend><div class="pe-hai"><label>Mã<input name="c_id" value="' + esc(b.challenge.id) + '" placeholder="TT-PL002-7"></label><label>Tên<input name="c_title" value="' + esc(b.challenge.title) + '"></label></div>'
      + '<label>Lời dẫn<input name="c_intro" value="' + esc(b.challenge.intro) + '"></label><div data-cac-ngay>' + b.challenge.days.map(ngayHtml).join('') + '</div>'
      + '<button class="pe-nut pe-nut--vien" type="button" data-them-ngay>+ Thêm ngày</button></fieldset>'
      + '<div class="pe-nhom-nut"><button class="pe-nut" type="submit">Kiểm tra và tải file JSON</button><button class="pe-nut pe-nut--vien" type="button" data-chep>Chép JSON</button></div>'
      + '<p class="pe-soan__loi" role="alert"></p>'
      + '<p class="pe-ghi">Lưu file vào thư mục <code>noi-dung/thuc-hanh/</code> của kho mã (tên file = mã bài), chạy <code>python3 build.py</code>. Bài “Chờ duyệt” vẫn dùng được nhưng không lên Google; chỉ Quý Nhơn chuyển sang “Đã duyệt”. Nội dung sức khỏe phải được Quý Nhơn duyệt trước khi đăng.</p></form>';
    var f = goc.querySelector('form'), cn = goc.querySelector('[data-cac-ngay]');
    goc.querySelector('[data-mo]').addEventListener('change', function () { var x = TAT_CA.filter(function (y) { return y.id === this.value; }, this)[0]; ve(x || {}); });
    goc.querySelector('[data-file]').addEventListener('change', function () { var fi = this.files[0]; if (fi) fi.text().then(function (s) { ve(JSON.parse(s)); }).catch(function () { goc.querySelector('.pe-soan__loi').textContent = 'File không đúng định dạng JSON.'; }); });
    goc.querySelector('[data-them-ngay]').addEventListener('click', function () { cn.insertAdjacentHTML('beforeend', ngayHtml({ guide: [] }, cn.children.length)); });
    cn.addEventListener('click', function (e) { if (e.target.hasAttribute('data-bo-ngay')) e.target.closest('[data-ngay]').remove(); });
    function doc() {
      var v = function (n) { return (f.elements[n].value || '').trim(); };
      var o = JSON.parse(JSON.stringify(b));
      ['id', 'slug', 'title', 'subtitle', 'collection_label', 'category_label', 'level_label', 'duration_label', 'review_status', 'reviewed_by', 'goal', 'benefits_note', 'emergency'].forEach(function (k) { o[k] = v(k); });
      o.visible = f.visible.checked; o.image = { file: v('image_file'), alt: v('image_alt'), w: b.image.w || 700, h: b.image.h || 560 };
      o.tools = {}; CONG_CU.forEach(function (x) { if (f.elements['tool_' + x[0]].checked) o.tools[x[0]] = true; });
      ['intro', 'benefits', 'audience', 'not_for', 'prepare', 'safety', 'stop_signs'].forEach(function (k) { o[k] = tach(f.elements[k].value); });
      o.related = tach(f.related.value).map(function (x) { var p = x.split('|'); return { label: p[0].trim(), href: (p[1] || '').trim() }; });
      o.steps = tach(f.steps.value).map(function (x) { var p = x.split('|'); return { title: p[0].trim(), text: p.slice(1).join('|').trim() }; });
      o.media = { video: v('video') || null, audio: v('audio') || null, video_note: v('video_note') };
      var pr = v('presets').split(',').map(function (x) { return parseInt(x, 10); }).filter(function (x) { return x > 0 && x <= 120; });
      o.timer = { presets: pr.length ? pr : [5], default: parseInt(v('timer_default'), 10) || pr[0] || 5 };
      o.assessment = { id: v('a_id'), title: v('a_title'), intro: v('a_intro'), questions: chuRaTd(f.a_q.value), bands: chuRaBand(f.a_bands.value), note: v('a_note') };
      o.quiz = { id: v('q_id'), title: v('q_title'), intro: v('q_intro'), questions: chuRaKt(f.q_q.value) };
      o.challenge = { id: v('c_id'), title: v('c_title'), intro: v('c_intro'), days: Array.prototype.map.call(cn.querySelectorAll('[data-ngay]'), function (n, i) {
        var g = function (k) { return n.querySelector('[name="' + k + '"]').value.trim(); };
        return { day: i + 1, title: g('d_title'), goal: g('d_goal'), guide: tach(g('d_guide')), minutes: g('d_minutes'), task: g('d_task') };
      }) };
      o.schema_version = 1;
      return o;
    }
    function lam(fn) {
      var l = goc.querySelector('.pe-soan__loi');
      try { var o = doc(), loi = kiem(o); if (loi.length) { l.textContent = 'Cần sửa:\n• ' + loi.join('\n• '); return; } l.textContent = ''; fn(o); } catch (e) { l.textContent = e.message; }
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      lam(function (o) { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(o, null, 2) + '\n'], { type: 'application/json' })); a.download = o.id + '.json'; document.body.appendChild(a); a.click(); setTimeout(function () { a.remove(); }, 300); goc.querySelector('.pe-soan__loi').textContent = 'Đã tạo file ' + o.id + '.json.'; });
    });
    goc.querySelector('[data-chep]').addEventListener('click', function () { lam(function (o) { navigator.clipboard.writeText(JSON.stringify(o, null, 2)).then(function () { goc.querySelector('.pe-soan__loi').textContent = 'Đã chép JSON.'; }); }); });
  }
  // ---- Duyệt và xuất bản (chỉ tài khoản Quý Nhơn; lưu trên máy chủ, trang bài đổi ngay không cần dựng lại web) ----
  var hop = document.querySelector('[data-pe-duyet]');
  function veDuyet() {
    if (!hop) return;
    var tde = '<h2 id="pe-duyet-tde">Duyệt và xuất bản</h2>';
    Promise.all([
      fetch('/api/cong-dong/qt/toi', { credentials: 'same-origin' }).then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; }),
      fetch('/api/thuc-hanh/duyet', { credentials: 'same-origin' }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
    ]).then(function (kq) {
      var nguoi = kq[0] && kq[0].nguoi, may = kq[1];
      if (!may) { hop.innerHTML = tde + '<p>Máy chủ chưa trả lời, xin tải lại trang sau.</p>'; return; }
      var laThay = !!(nguoi && (nguoi.quyen || []).indexOf('*') >= 0);
      var ds = {}; (may.ds || []).forEach(function (x) { ds[x.practice_id] = x; });
      var dong = TAT_CA.map(function (b) {
        var d = ds[b.id], tt = d ? d.review_status : b.review_status;
        var nhan = tt === 'da_duyet' ? 'Đã duyệt' + (d ? ' · ' + esc(d.reviewed_by) + ', ' + esc(new Date(d.reviewed_at).toLocaleString('vi-VN')) : '') : 'Chờ Quý Nhơn duyệt';
        var nut = !laThay ? '' : tt === 'da_duyet'
          ? '<button type="button" class="pe-nut pe-nut--vien" data-duyet="cho_duyet" data-id="' + esc(b.id) + '" data-slug="' + esc(b.slug) + '">Đưa về chờ duyệt</button>'
          : '<button type="button" class="pe-nut" data-duyet="da_duyet" data-id="' + esc(b.id) + '" data-slug="' + esc(b.slug) + '">Duyệt và xuất bản</button>';
        return '<li class="pe-duyet-dong"><span><b>' + esc(b.id) + ' · ' + esc(b.title) + '</b><br><small>' + nhan + '</small> · <a href="/thuc-hanh/bai-thuc-hanh/' + esc(b.slug) + '/" target="_blank" rel="noopener">Xem bài ↗</a></span>' + nut + '</li>';
      }).join('');
      var ghiChu = laThay ? '<p class="pe-duyet-gc">Đọc kỹ bài trước khi bấm. Duyệt xong, trang bài bỏ nhãn "Chờ duyệt" và Google được phép tìm thấy. Bấm "Đưa về chờ duyệt" để rút lại.</p>'
        : nguoi ? '<p class="pe-duyet-gc">Tài khoản này chỉ xem. Chỉ tài khoản Admin được duyệt bài.</p>'
        : '<p class="pe-duyet-gc">Xin <a href="/quan-tri/">đăng nhập ở trang Quản trị</a> bằng tài khoản Admin, rồi quay lại trang này.</p>';
      hop.innerHTML = tde + ghiChu + '<ul class="pe-duyet-ds">' + dong + '</ul><p class="pe-duyet-tb" role="status"></p>';
    });
  }
  if (hop) {
    hop.addEventListener('click', function (e) {
      var n = e.target.closest('[data-duyet]'); if (!n) return;
      var di = n.getAttribute('data-duyet') === 'da_duyet';
      if (n.getAttribute('data-hoi') !== '1') { n.setAttribute('data-hoi', '1'); n.textContent = di ? 'Bấm lần nữa để xác nhận duyệt' : 'Bấm lần nữa để rút lại'; return; }
      n.disabled = true;
      fetch('/api/thuc-hanh/qt/duyet', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' },
        body: JSON.stringify({ practice_id: n.getAttribute('data-id'), slug: n.getAttribute('data-slug'), review_status: n.getAttribute('data-duyet') }) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.loi || 'Không lưu được.'); return j; }); })
        .then(function () { veDuyet(); })
        .catch(function (er) { n.disabled = false; var t = hop.querySelector('.pe-duyet-tb'); if (t) t.textContent = er.message; });
    });
    veDuyet();
  }
  window.PE_SOAN = { chuRaTd: chuRaTd, chuRaKt: chuRaKt, tdRaChu: tdRaChu, ktRaChu: ktRaChu, kiem: kiem };
  ve(TAT_CA[0] || {});
})();
