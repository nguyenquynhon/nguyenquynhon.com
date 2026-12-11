// Quản trị 84 Asana Yoga (Master Prompt 02, Thầy giao 11/12/2026). Dùng chung đăng nhập /quan-tri/ (window.QT).
// Tìm trong 84 hồ sơ, mở, sửa, tải ảnh, chọn nhóm chính/phụ, cấp độ, nguồn tham khảo, trạng thái thẩm định,
// xem trước chế độ Cộng đồng và Chuyên môn, xuất JSON. Trang công khai chỉ đổi sau khi đưa file JSON xuất ra vào kho và build lại.
(function () {
  const API = '/api/asana/qt/';
  const goc = document.querySelector('[data-as-qt]');
  if (!goc) return;
  let khung = null, ds = [], dangMo = null, loc = { tim: '', tt: '', nhom: '' };

  const MIEN = { THAN: 'Thân', TAM: 'Tâm', TRI: 'Trí' };
  const CAP = { basic: 'Cơ bản', advanced: 'Nâng cao' };
  const TU_THE = { dung: 'Đứng', ngoi: 'Ngồi', nam: 'Nằm', 'dao-nguoc': 'Đảo ngược', 'thang-bang': 'Thăng bằng', 'gap-van': 'Gập và vặn' };
  const TT_DANG = { draft: 'Nháp', pending_review: 'Chờ thẩm định', verified: 'Đã xác minh', published: 'Công khai' };
  const TT_XM = { pending: 'Đang nghiên cứu', candidate: 'Ứng viên', verified: 'Đã xác minh' };
  const TT_ANH = { 'chua-co': 'Chưa có', 'cho-duyet': 'Chờ duyệt', 'da-duyet': 'Đã duyệt' };
  const BUOC = [['b1_ten_goc', '1. Kiểm tra tên gốc'], ['b2_mo_ta_van_ban', '2. Tìm mô tả trong Jogapradīpikā'],
    ['b3_doi_chieu_tranh', '3. Đối chiếu tranh British Library Add. 24099'], ['b4_hinh_thai', '4. Xác định hình thái thực tế'],
    ['b5_yeu_cau_van_dong', '5. Xác định yêu cầu vận động'], ['b6_cap_do', '6. Đánh giá cơ bản / nâng cao'],
    ['b7_than_tam_tri', '7. Xác định mục tiêu Thân / Tâm / Trí'], ['b8_an_toan', '8. Thẩm định an toàn'], ['b9_bien_tap_duyet', '9. Biên tập và phê duyệt (chỉ Quý Nhơn)']];

  // Khung biểu mẫu: [đường dẫn, nhãn, kiểu, lựa chọn/gợi ý]. ds = mỗi dòng một ý.
  const PHAN = [
    ['01 · Nhận diện', [
      ['source_name', 'Tên trong danh mục nguồn (chỉ Quý Nhơn sửa)', 'chu'], ['name_on_painting', 'Tên ghi trên tranh', 'chu'],
      ['name_in_text', 'Tên trong văn bản', 'chu'], ['sanskrit_name', 'Tên Sanskrit chuẩn hóa', 'chu'],
      ['transliteration', 'Phiên âm IAST', 'chu'], ['vietnamese_name', 'Tên tiếng Việt', 'chu'], ['english_name', 'Tên tiếng Anh', 'chu'],
      ['alternate_names', 'Tên biến thể, dị bản', 'ds'], ['slug', 'Slug (địa chỉ trang, chữ thường không dấu)', 'chu'], ['source_note', 'Ghi chú danh mục', 'doan']]],
    ['02 · Nguồn và lịch sử', [
      ['source_text', 'Văn bản nguồn', 'chu'], ['manuscript', 'Bản thảo', 'chu'], ['source_reference', 'Trích dẫn nguồn', 'chu'],
      ['manuscript_folio', 'Tờ bản thảo (folio)', 'chu'], ['source_description', 'Mô tả trong nguồn (nguyên văn)', 'doan'],
      ['source_translation', 'Bản dịch mô tả', 'doan'], ['historical_notes', 'Ghi chú lịch sử', 'doan'],
      ['references', 'Tài liệu tham khảo (mỗi dòng: Tác giả | Năm | Tên tài liệu)', 'ref']]],
    ['03 · Hình thái và phân loại', [
      ['reconstruction_status', 'Hình thái', 'chon', TT_XM], ['posture_types', 'Kiểu tư thế', 'nhieu', TU_THE],
      ['primary_domain', 'Nhóm chính', 'chon', { '': '(chưa gán)', ...MIEN }], ['secondary_domains', 'Nhóm phụ (tối đa hai)', 'nhieu', MIEN],
      ['levels', 'Cấp độ', 'nhieu', CAP], ['classification_status', 'Trạng thái phân loại', 'chon', TT_XM],
      ['practice_objectives', 'Mục tiêu thực hành', 'ds']]],
    ['04 · Hình ảnh', [
      ['images.image_status', 'Trạng thái hình', 'chon', TT_ANH], ['images.credit', 'Nguồn ảnh, bản quyền', 'chu'], ['images', '', 'anh']]],
    ['05 · Cấp độ cơ bản (Cộng đồng)', [
      ['community.basic.preparation', 'Chuẩn bị', 'ds'], ['community.basic.instructions', 'Hướng dẫn từng bước', 'ds'],
      ['community.basic.hold', 'Giữ tư thế', 'ds'], ['community.basic.exit', 'Ra khỏi tư thế', 'ds'],
      ['community.basic.breathing', 'Hơi thở', 'doan'], ['community.basic.duration', 'Thời lượng gợi ý (không cực đoan)', 'chu'],
      ['community.basic.modifications', 'Biến thể nhẹ, dụng cụ hỗ trợ', 'ds'], ['community.basic.safety', 'Lưu ý an toàn', 'ds']]],
    ['06 · Cấp độ nâng cao (Cộng đồng)', [
      ['community.advanced.prerequisites', 'Điều kiện trước', 'ds'], ['community.advanced.movement_requirements', 'Yêu cầu vận động', 'ds'],
      ['community.advanced.instructions', 'Hướng dẫn', 'ds'], ['community.advanced.technique', 'Kỹ thuật', 'ds'],
      ['community.advanced.verified_variations', 'Biến thể đã xác minh', 'ds'], ['community.advanced.safety', 'Lưu ý an toàn', 'ds']]],
    ['07 · Thân – Tâm – Trí và Pháp lành', [
      ['application.body', 'Thân', 'doan'], ['application.mind', 'Tâm', 'doan'], ['application.intellect', 'Trí', 'doan'],
      ['mindful_practice.meaning', 'Ý nghĩa', 'doan'], ['mindful_practice.reflection', 'Câu chiêm nghiệm', 'doan'],
      ['mindful_practice.practice_message', 'Lời nhắn thực hành', 'doan']]],
    ['08 · An toàn', [
      ['safety.suitable_for', 'Phù hợp với', 'ds'], ['safety.contraindications', 'Chống chỉ định', 'ds'],
      ['safety.precautions', 'Thận trọng', 'ds'], ['safety.stop_signs', 'Dấu hiệu cần dừng', 'ds']]],
    ['09 · Chuyên môn (chỉ hiện khi được duyệt riêng)', [
      ['professional.anatomy', 'Giải phẫu', 'ds'], ['professional.biomechanics', 'Cơ sinh học', 'ds'], ['professional.physiology', 'Sinh lý', 'ds'],
      ['professional.adjustments', 'Chỉnh sửa, hỗ trợ', 'ds'], ['professional.teaching_method', 'Phương pháp giảng dạy', 'ds'],
      ['professional.assessment', 'Đánh giá', 'ds'], ['professional.contraindications', 'Chống chỉ định chuyên môn', 'ds'],
      ['professional.risk_management', 'Quản lý rủi ro', 'ds']]],
    ['10 · Thẩm định và công khai', [
      ['verification', '', 'buoc'], ['verification.ghi_chu', 'Ghi chú thẩm định', 'doan'], ['research_notes', 'Ghi chú nghiên cứu', 'doan'],
      ['publication_status', 'Trạng thái hồ sơ (Cộng đồng)', 'chon', TT_DANG], ['professional_status', 'Trạng thái nội dung Chuyên môn', 'chon', TT_DANG],
      ['review.reviewer', 'Người duyệt (chỉ Quý Nhơn)', 'chu'], ['review.date', 'Ngày duyệt', 'chu']]],
  ];

  const h = (...a) => window.QT.h(...a);
  const lay = (o, d) => d.split('.').reduce((x, k) => (x == null ? x : x[k]), o);
  const dat = (o, d, v) => { const k = d.split('.'); const cuoi = k.pop(); k.reduce((x, y) => x[y], o)[cuoi] = v; };
  const boDau = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();

  function goi(duong, tuy = {}) {
    const dau = { 'x-qt': '1', ...(tuy.headers || {}) };
    if (tuy.json !== undefined) { dau['content-type'] = 'application/json'; tuy.body = JSON.stringify(tuy.json); }
    return fetch(API + duong, { method: tuy.method || 'GET', headers: dau, body: tuy.body, credentials: 'same-origin' }).then(async r => {
      const d = await r.json().catch(() => ({ loi: 'Có lỗi, xin thử lại.' }));
      if (r.status === 401) { window.QT.hien('dn'); throw new Error(d.loi); }
      if (!r.ok) throw new Error(d.loi || 'Có lỗi, xin thử lại.');
      return d;
    });
  }

  // Giống as_thieu() trong build.py: những gì còn thiếu trước khi một hồ sơ được công khai
  function thieu(a) {
    const t = [];
    if (!a.slug) t.push('Slug');
    if (!a.sanskrit_name) t.push('Tên Sanskrit chuẩn hóa');
    if (!a.vietnamese_name) t.push('Tên tiếng Việt');
    if (a.reconstruction_status !== 'verified') t.push('Hình thái chưa xác minh');
    if (a.classification_status !== 'verified' || !a.primary_domain || !a.levels.length) t.push('Phân loại chưa xác minh (nhóm chính, cấp độ)');
    for (const [k, ten] of BUOC) if (k !== 'b3_doi_chieu_tranh' && !a.verification[k]) t.push('Bước ' + ten);
    if (!a.safety.contraindications.length && !a.safety.precautions.length) t.push('Chống chỉ định hoặc thận trọng');
    if (!a.safety.stop_signs.length) t.push('Dấu hiệu cần dừng');
    if (!a.review.reviewer) t.push('Người duyệt');
    return t;
  }

  // ---------- Danh sách 84 ----------
  function veDS() {
    const dem = Object.fromEntries(Object.keys(TT_DANG).map(k => [k, ds.filter(x => x.ho_so.publication_status === k).length]));
    const chon = (ten, gt, ds_chon) => h('select', { 'aria-label': ten, onchange: e => { loc[gt] = e.target.value; veDS(); } },
      Object.entries(ds_chon).map(([k, v]) => { const o = h('option', { value: k }, v); if (loc[gt] === k) o.selected = true; return o; }));
    const o = h('input', { type: 'search', placeholder: 'Tìm mã, tên Sanskrit, tên Việt, biến thể…', value: loc.tim,
      oninput: e => { loc.tim = e.target.value; veKetQua(); } });
    const khoiKQ = h('div', {});
    function veKetQua() {
      const q2 = boDau(loc.tim).trim();
      const hop2 = ds.filter(({ ho_so: a }) => (!loc.tt || a.publication_status === loc.tt)
        && (!loc.nhom || (loc.nhom === 'chua' ? !a.primary_domain : a.primary_domain === loc.nhom))
        && (!q2 || boDau([a.id, a.source_number, a.source_name, a.sanskrit_name, a.transliteration, a.vietnamese_name, a.name_on_painting, a.name_in_text, ...a.alternate_names].join(' ')).includes(q2)));
      khoiKQ.replaceChildren(h('p', { class: 'asq__dem' }, `${hop2.length} / 84 hồ sơ`),
        h('ul', { class: 'asq__ds' }, hop2.map(({ ho_so: a, sua_luc }) => h('li', {},
          h('span', { class: 'asq__ma' }, a.id),
          h('div', {}, h('b', {}, a.source_name), a.vietnamese_name ? ' · ' + a.vietnamese_name : '',
            h('small', {}, [a.primary_domain ? 'Nhóm ' + MIEN[a.primary_domain] : 'Chưa gán nhóm', 'Phân loại: ' + TT_XM[a.classification_status],
              `Còn thiếu ${thieu(a).length} mục`, sua_luc ? 'Sửa ' + new Date(sua_luc).toLocaleDateString('vi-VN') : 'Bản gốc'].join(' · '))),
          h('span', { class: 'qt__nut' }, h('span', { class: 'asq__tt asq__tt--' + a.publication_status }, TT_DANG[a.publication_status]),
            h('button', { class: 'nut vien', type: 'button', onclick: () => mo(a.id) }, 'Mở'))))));
    }
    goc.replaceChildren(
      h('div', { class: 'asq__dau' },
        h('div', {}, h('h2', {}, '84 Asana Yoga'), h('p', { class: 'mo' },
          `Nháp ${dem.draft} · Chờ thẩm định ${dem.pending_review} · Đã xác minh ${dem.verified} · Công khai ${dem.published}`)),
        h('span', { class: 'qt__nut' },
          h('a', { class: 'nut vien', href: '/phap-lanh/84-asana-yoga/', target: '_blank' }, 'Xem thư viện ↗'),
          h('a', { class: 'nut', href: API + 'xuat', download: '' }, 'Xuất JSON'))),
      h('p', { class: 'asq__goi' }, 'Sửa ở đây được lưu trong kho quản trị. Trang công khai chỉ thay đổi khi file "Xuất JSON" được đưa vào noi-dung/84-asana/asana.json và web được build lại. Hồ sơ chỉ hiện tên, hướng dẫn khi đủ mọi điều kiện và ở trạng thái Công khai.'),
      h('div', { class: 'asq__loc' }, o,
        chon('Trạng thái', 'tt', { '': 'Mọi trạng thái', ...TT_DANG }),
        chon('Nhóm', 'nhom', { '': 'Mọi nhóm', ...MIEN, chua: 'Chưa gán nhóm' })),
      khoiKQ);
    veKetQua();
  }

  function taiDS() {
    goc.replaceChildren(h('p', { class: 'mo' }, 'Đang tải 84 hồ sơ…'));
    Promise.all([khung ? Promise.resolve(khung) : goi('khung'), goi('ds')]).then(([k, d]) => { khung = k; ds = d.ds; veDS(); })
      .catch(err => goc.replaceChildren(h('p', { class: 'mo' }, err.message)));
  }

  // ---------- Một hồ sơ ----------
  function mo(id) {
    goc.replaceChildren(h('p', { class: 'mo' }, 'Đang mở…'));
    goi('ho-so/' + id).then(d => { dangMo = structuredClone(d.ho_so); veHoSo(d); window.scrollTo(0, 0); })
      .catch(err => goc.replaceChildren(h('p', { class: 'mo' }, err.message)));
  }

  function o(a, [duong, nhan, kieu, lua]) {
    const gt = lay(a, duong);
    const id = 'asq-' + duong.replace(/\./g, '-');
    if (kieu === 'chu') {
      const khoa = !khung.la_thay && (duong === 'source_name' || duong.startsWith('review.'));
      return h('label', { for: id }, nhan, h('input', { id, type: 'text', value: gt ?? '', disabled: khoa, oninput: e => dat(a, duong, e.target.value) }));
    }
    if (kieu === 'doan') { const t = h('textarea', { id, rows: 3, oninput: e => dat(a, duong, e.target.value) }); t.value = gt || ''; return h('label', { for: id }, nhan, t); }
    if (kieu === 'ds') {
      const t = h('textarea', { id, rows: Math.max(3, gt.length + 1), oninput: e => dat(a, duong, e.target.value.split('\n').map(x => x.trim()).filter(Boolean)) });
      t.value = gt.join('\n');
      return h('label', { for: id }, nhan, h('span', { class: 'asq__goi' }, 'Mỗi dòng một ý.'), t);
    }
    if (kieu === 'ref') {
      const t = h('textarea', { id, rows: Math.max(3, gt.length + 1), oninput: e => dat(a, duong, e.target.value.split('\n').map(x => x.trim()).filter(Boolean)
        .map(x => { const [author = '', year = '', title = ''] = x.split('|').map(y => y.trim()); return { author, year, title }; })) });
      t.value = gt.map(r => [r.author, r.year, r.title].join(' | ')).join('\n');
      return h('label', { for: id }, nhan, t);
    }
    if (kieu === 'chon') {
      const s = h('select', { id, onchange: e => dat(a, duong, duong === 'primary_domain' && !e.target.value ? null : e.target.value) },
        Object.entries(lua).map(([k, v]) => { const op = h('option', { value: k }, v); if ((gt ?? '') === k) op.selected = true; return op; }));
      return h('label', { for: id }, nhan, s);
    }
    if (kieu === 'nhieu') {
      return h('div', {}, h('span', {}, nhan), h('div', { class: 'asq__hop' }, Object.entries(lua).map(([k, v]) => {
        const c = h('input', { type: 'checkbox', checked: gt.includes(k), onchange: e => {
          const ds2 = lay(a, duong).filter(x => x !== k); if (e.target.checked) ds2.push(k); dat(a, duong, ds2); } });
        return h('label', {}, c, v);
      })));
    }
    if (kieu === 'buoc') {
      return h('div', { class: 'asq__hop', style: 'flex-direction:column' }, BUOC.map(([k, v]) => h('label', {},
        h('input', { type: 'checkbox', checked: a.verification[k], disabled: k === 'b9_bien_tap_duyet' && !khung.la_thay, onchange: e => { a.verification[k] = e.target.checked; } }), v)));
    }
    if (kieu === 'anh') {
      const LOAI = { source_image: 'Hình nguồn (tranh)', front: 'Mặt trước', side: 'Mặt bên', contact_points: 'Điểm tiếp xúc' };
      return h('div', { class: 'asq__anh' }, Object.entries(LOAI).map(([k, v]) => {
        const hinh = a.images[k] ? h('img', { src: a.images[k].startsWith('/') ? a.images[k] : '/assets/img/asana/' + a.images[k], alt: v }) : h('p', { class: 'asq__goi' }, 'Chưa có');
        const tb = h('small', { class: 'asq__goi' });
        const file = h('input', { type: 'file', accept: 'image/*', hidden: true, onchange: async e => {
          const f = e.target.files[0]; e.target.value = ''; if (!f) return;
          tb.textContent = 'Đang tải…';
          try {
            const blob = await thuNho(f);
            const r = await goi(`anh/${a.id}?loai=${k}`, { method: 'POST', headers: { 'content-type': blob.type }, body: blob });
            a.images[k] = r.duong; if (a.images.image_status === 'chua-co') a.images.image_status = 'cho-duyet';
            veHoSo({ ho_so: a, giu: true });
          } catch (err) { tb.textContent = err.message; }
        } });
        return h('figure', {}, hinh, h('figcaption', {}, v, ' ', h('label', { class: 'nut vien', style: 'display:inline-block;padding:4px 10px;font-size:13px' }, 'Tải ảnh', file),
          a.images[k] ? h('button', { type: 'button', class: 'nut vien', style: 'padding:4px 10px;font-size:13px', onclick: () => { a.images[k] = ''; veHoSo({ ho_so: a, giu: true }); } }, 'Bỏ') : '', tb));
      }));
    }
    return '';
  }

  async function thuNho(file) {
    const bm = await createImageBitmap(file);
    const k = Math.min(1, 1600 / Math.max(bm.width, bm.height));
    const c = document.createElement('canvas'); c.width = Math.round(bm.width * k); c.height = Math.round(bm.height * k);
    c.getContext('2d').drawImage(bm, 0, 0, c.width, c.height);
    let blob = await new Promise(r => c.toBlob(r, 'image/webp', 0.85));
    if (!blob || blob.type !== 'image/webp') blob = await new Promise(r => c.toBlob(r, 'image/jpeg', 0.86));
    return blob;
  }

  // Xem trước nhanh: chế độ Cộng đồng (người tập) và Chuyên môn (HLV)
  function xemTruoc(a, che_do) {
    const muc = (ten, ds2) => ds2 && ds2.length ? h('div', {}, h('h4', {}, ten), h('ul', {}, ds2.map(x => h('li', {}, x)))) : '';
    const doan = (ten, x) => x ? h('div', {}, h('h4', {}, ten), h('p', {}, x)) : '';
    const tieu = h('h3', {}, `${a.id} · ${a.sanskrit_name || a.source_name}${a.vietnamese_name ? ' · ' + a.vietnamese_name : ''}`);
    const dung = h('p', { class: 'as-dung' }, 'Dừng thực hành ngay khi thấy đau, chóng mặt, khó thở hoặc bất kỳ dấu hiệu bất thường nào. Không cố gắng đạt tư thế hoàn chỉnh.');
    if (che_do === 'cm') return h('div', { class: 'asq__xem' }, tieu, h('p', {}, 'Chế độ Chuyên môn · ' + TT_DANG[a.professional_status]),
      ...[['Giải phẫu', 'anatomy'], ['Cơ sinh học', 'biomechanics'], ['Sinh lý', 'physiology'], ['Chỉnh sửa, hỗ trợ', 'adjustments'],
        ['Phương pháp giảng dạy', 'teaching_method'], ['Đánh giá', 'assessment'], ['Chống chỉ định', 'contraindications'], ['Quản lý rủi ro', 'risk_management']]
        .map(([t, k]) => muc(t, a.professional[k])), dung);
    const cb = a.community.basic, nc = a.community.advanced;
    return h('div', { class: 'asq__xem' }, tieu, h('p', {}, 'Chế độ Cộng đồng · ' + TT_DANG[a.publication_status]),
      muc('Chuẩn bị', cb.preparation), muc('Hướng dẫn', cb.instructions), muc('Giữ tư thế', cb.hold), muc('Ra khỏi tư thế', cb.exit),
      doan('Hơi thở', cb.breathing), doan('Thời lượng', cb.duration), muc('Biến thể nhẹ', cb.modifications),
      muc('Nâng cao · điều kiện trước', nc.prerequisites), muc('Nâng cao · hướng dẫn', nc.instructions),
      doan('Thân', a.application.body), doan('Tâm', a.application.mind), doan('Trí', a.application.intellect),
      muc('Chống chỉ định', a.safety.contraindications), muc('Thận trọng', a.safety.precautions), muc('Dấu hiệu cần dừng', a.safety.stop_signs),
      doan('Câu chiêm nghiệm', a.mindful_practice.reflection), dung);
  }

  function veHoSo(d) {
    const a = d.giu ? d.ho_so : dangMo;
    const t = thieu(a);
    const tb = h('p', { class: 'thong-bao', role: 'status' });
    const oXem = h('div', {});
    const form = h('form', { class: 'form asq__form', onsubmit: e => {
      e.preventDefault();
      tb.textContent = 'Đang lưu…';
      goi('ho-so/' + a.id, { method: 'PUT', json: a }).then(r => {
        dangMo = r.ho_so; const i = ds.findIndex(x => x.ho_so.id === a.id);
        if (i >= 0) ds[i] = { ho_so: r.ho_so, sua_luc: new Date().toISOString() };
        veHoSo({ ho_so: dangMo, giu: true }); window.scrollTo(0, 0);
      }).catch(err => { tb.textContent = err.message; });
    } },
    PHAN.map(([ten, cac]) => h('fieldset', {}, h('legend', {}, ten), cac.map(x => o(a, x)))),
    h('div', { class: 'asq__dinh' },
      h('button', { class: 'nut', type: 'submit' }, 'Lưu hồ sơ'),
      h('button', { class: 'nut vien', type: 'button', onclick: () => oXem.replaceChildren(xemTruoc(a, 'cd')) }, 'Xem trước Cộng đồng'),
      h('button', { class: 'nut vien', type: 'button', onclick: () => oXem.replaceChildren(xemTruoc(a, 'cm')) }, 'Xem trước Chuyên môn'),
      h('button', { class: 'nut vien', type: 'button', onclick: taiDS }, '← Danh sách 84'), tb));
    goc.replaceChildren(
      h('div', { class: 'asq__dau' }, h('div', {}, h('p', { class: 'asq__ma' }, `${a.id} · số ${a.source_number}`), h('h2', {}, a.source_name)),
        h('button', { class: 'nut vien', type: 'button', onclick: taiDS }, '← Danh sách 84')),
      h('div', { class: 'asq__thieu' + (t.length ? '' : ' asq__thieu--du') },
        t.length ? [h('b', {}, `Còn thiếu ${t.length} mục trước khi công khai:`), h('ul', {}, t.map(x => h('li', {}, x)))]
          : h('b', {}, 'Đủ điều kiện công khai. Chọn trạng thái "Công khai" rồi lưu và xuất JSON.')),
      h('p', { class: 'asq__goi' }, 'An toàn: không ghi chữa khỏi bệnh, không gợi ý theo bệnh, không ép tư thế hoàn chỉnh, không thời gian giữ cực đoan; đảo ngược, chịu lực lớn, vặn sâu không tự đưa vào chương trình cộng đồng.'),
      oXem, form);
  }

  document.addEventListener('qt:as', taiDS);
})();
