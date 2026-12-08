// Trang Cộng đồng và trang một bài. Bài lấy từ /api/cong-dong (worker/cong-dong.js).
// Mọi chữ đưa vào trang bằng textContent, không chèn HTML từ dữ liệu.
(function () {
  const goc = (document.querySelector('[data-cong-dong]') || {}).dataset?.goc || '';
  const API = '/api/cong-dong/';
  const THU = ['Chủ nhật', 'Thứ hai', 'Thứ ba', 'Thứ tư', 'Thứ năm', 'Thứ sáu', 'Thứ bảy'];

  function h(the, thuoc, ...con) {
    const el = document.createElement(the);
    for (const [k, v] of Object.entries(thuoc || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') el.className = v; else el.setAttribute(k, v === true ? '' : v);
    }
    for (const c of con.flat()) if (c !== null && c !== undefined && c !== false) el.append(c.nodeType ? c : String(c));
    return el;
  }
  function ngayVN(s) { if (!s) return ''; const [y, m, d] = s.split('-'); return `${d}/${m}/${y}`; }
  function thu(s) { const [y, m, d] = s.split('-').map(Number); return THU[new Date(y, m - 1, d).getDay()]; }
  const anh = id => id.startsWith('/') ? id : `${API}anh/${id}`;
  const linkBai = b => `${goc}cong-dong/bai?id=${b.id}`;
  const sapToi = (b, homNay) => b.ngay && b.ngay >= homNay;

  function hoaVan() { // khi bài chưa có ảnh
    return h('span', { class: 'cd-anh cd-anh--trong', 'aria-hidden': 'true' }, h('img', { src: `${goc}assets/hoi-tho-tinh-thuc-160.png`, alt: '', width: 56, height: 56 }));
  }
  function anhBia(b) {
    return b.anh.length ? h('span', { class: 'cd-anh' }, h('img', { src: anh(b.anh[0]), alt: b.tieu_de, loading: 'lazy' })) : hoaVan();
  }

  // ---------- Trang Cộng đồng ----------
  const oTB = document.querySelector('[data-cd-thong-bao]');
  if (oTB) {
    const oSap = document.querySelector('[data-cd-sap]');
    const oNK = document.querySelector('[data-cd-nhat-ky]');
    const nutThem = document.querySelector('[data-cd-them]');
    const oTB3 = document.querySelector('[data-cd-tam-bao]');
    const TAM_BAO = 'Phụng sự Tam Bảo';
    const theBai = b => h('a', { class: 'cd-the', href: linkBai(b) }, anhBia(b),
      h('span', { class: 'cd-the__chu' },
        h('span', { class: 'cd-the__meta' }, h('span', { class: 'nhan' }, b.loai), b.ngay ? ngayVN(b.ngay) : '', b.dia_diem ? ' · ' + b.dia_diem : ''),
        h('b', {}, b.tieu_de), b.tom_tat ? h('span', { class: 'cd-the__tom' }, b.tom_tat) : '', h('span', { class: 'kham-pha' }, 'Xem →')));
    let tatCa = [], homNay = '', loc = '', soHien = 9;

    function veNhatKy() {
      const ds = tatCa.filter(b => !b.ghim && !sapToi(b, homNay) && b.loai !== TAM_BAO && (!loc || b.loai === loc));
      oNK.replaceChildren(...(ds.length ? ds.slice(0, soHien).map(theBai)
        : [h('p', { class: 'cd-trong' }, loc ? `Chưa có bài ${loc.toLowerCase()}.` : 'Chưa có bài.')]));
      nutThem.hidden = ds.length <= soHien;
    }

    fetch(API + 'bai').then(r => r.json()).then(d => {
      tatCa = d.bai || []; homNay = d.hom_nay;
      const tb = tatCa.filter(b => b.ghim);
      oTB.replaceChildren(...(tb.length ? tb.map(b =>
        h('a', { class: 'cd-tb', href: linkBai(b) },
          h('span', { class: 'cd-tb__ghim', 'aria-hidden': 'true' }, '✦'),
          h('span', {}, h('b', {}, b.tieu_de), b.tom_tat ? h('span', {}, b.tom_tat) : ''), h('span', { class: 'kham-pha' }, 'Đọc →')))
        : [h('p', { class: 'cd-trong' }, 'Hiện chưa có thông báo.')]));
      const sap = tatCa.filter(b => !b.ghim && sapToi(b, homNay)).sort((a, b) => a.ngay.localeCompare(b.ngay));
      oSap.replaceChildren(...(sap.length ? sap.map(b => {
        const [y, m, dd] = b.ngay.split('-');
        return h('a', { class: 'cd-sap__dong', href: linkBai(b) },
          h('span', { class: 'cd-lich' }, h('b', {}, dd), h('small', {}, `Tháng ${+m}`), h('small', {}, y)),
          h('span', { class: 'cd-sap__chu' },
            h('span', { class: 'cd-the__meta' }, h('span', { class: 'nhan' }, b.loai), `${thu(b.ngay)}${b.gio ? ' · ' + b.gio : ''}${b.dia_diem ? ' · ' + b.dia_diem : ''}`),
            h('b', {}, b.tieu_de), b.tom_tat ? h('span', { class: 'cd-the__tom' }, b.tom_tat) : ''),
          h('span', { class: 'nut' + (b.dang_ky ? '' : ' vien') }, b.dang_ky ? 'Đăng ký tham gia' : 'Xem chi tiết'));
      }) : [h('p', { class: 'cd-trong' }, 'Chưa có lịch hoạt động mới. ',
        h('a', { href: `${goc}dang-ky/` }, 'Đăng ký thành viên'), ' để được báo khi có lịch.')]));
      veNhatKy();
      if (oTB3) {
        const tb3 = tatCa.filter(b => !b.ghim && !sapToi(b, homNay) && b.loai === TAM_BAO);
        oTB3.replaceChildren(...(tb3.length ? tb3.map(theBai) : [h('p', { class: 'cd-trong' }, 'Chưa có bài.')]));
      }
    }).catch(() => {
      [oTB, oSap, oNK, oTB3].filter(Boolean).forEach(o => o.replaceChildren(h('p', { class: 'cd-trong' }, 'Chưa tải được bài. Xin tải lại trang sau ít phút.')));
    });

    document.querySelectorAll('.chip-loc').forEach(n => n.addEventListener('click', () => {
      document.querySelectorAll('.chip-loc').forEach(x => x.setAttribute('aria-pressed', x === n ? 'true' : 'false'));
      loc = n.dataset.loai; soHien = 9; veNhatKy();
    }));
    nutThem.addEventListener('click', () => { soHien += 9; veNhatKy(); });
  }

  // ---------- Trang một bài ----------
  const oBai = document.querySelector('[data-cd-bai]');
  if (oBai) {
    const id = new URLSearchParams(location.search).get('id');
    const veCD = h('p', { class: 'nho' }, h('a', { href: `${goc}cong-dong/`, style: 'text-decoration:none;color:inherit' }, '← Cộng đồng'));
    if (!id) { oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Không tìm thấy bài.')); return; }
    fetch(API + 'bai/' + encodeURIComponent(id)).then(r => r.json()).then(d => {
      const b = d.bai;
      if (!b) { oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Không tìm thấy bài.')); return; }
      document.title = `${b.tieu_de} · Cộng đồng · Đức Nghiêm Trí`;
      const sap = sapToi(b, d.hom_nay);
      const meta = [b.ngay ? `${thu(b.ngay)}, ${ngayVN(b.ngay)}` : '', b.gio, b.dia_diem].filter(Boolean).join(' · ');
      const doan = (b.noi_dung || '').split(/\n\s*\n/).map(t => t.trim()).filter(Boolean).map(doanVan);
      const hinh = b.anh.length ? h('div', { class: 'cd-hinh' + (b.anh.length === 1 ? ' cd-hinh--mot' : '') },
        b.anh.map((a, i) => h('a', { href: anh(a), target: '_blank', rel: 'noopener' }, h('img', { src: anh(a), alt: `${b.tieu_de} · ảnh ${i + 1}`, loading: i ? 'lazy' : 'eager' })))) : '';
      const ds = [veCD, h('p', { class: 'cd-bai__loai' }, h('span', { class: 'nhan' }, b.loai), sap ? h('span', { class: 'nhan cd-nhan-sap' }, 'Sắp diễn ra') : ''),
        h('h1', { style: 'font-size:clamp(32px,4.6vw,50px)' }, b.tieu_de), meta ? h('p', { class: 'meta' }, meta) : '', hinh, ...doan];
      // Bài mở đăng ký không ghi ngày (ví dụ chiêu sinh lớp học, lịch linh hoạt) vẫn nhận đăng ký tham gia.
      if (b.dang_ky && (sap || !b.ngay)) ds.push(formDangKy(b));
      else if (sap) ds.push(h('p', { class: 'mo' }, 'Muốn tham gia, bạn nhắn Zalo ', h('a', { href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, '0915.472.315'), '.'));
      ds.push(h('p', { class: 'cd-bai__cuoi' }, h('a', { class: 'nut vien', href: `${goc}cong-dong/#nhat-ky` }, '← Các hoạt động khác')));
      oBai.replaceChildren(...ds);
    }).catch(() => oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Chưa tải được bài. Xin tải lại trang sau ít phút.')));
  }

  // Định dạng nhẹ cho nội dung bài (gõ thường trong ô Nội dung, không cần mã):
  //   "1. Tiêu đề"   (một dòng)            → tiêu đề mục
  //   "* ý" / "- ý"  (mọi dòng trong đoạn) → danh sách chấm
  //   "Nhãn: lời"    (một dòng, nhãn ngắn) → nhãn in đậm
  //   "⸻" hoặc "---"                       → vạch ngăn
  function doanVan(t) {
    const dong = t.split('\n').map(x => x.trim()).filter(Boolean);
    if (/^(⸻|—{2,}|-{3,})$/.test(t)) return h('hr', { class: 'cd-vach' });
    if (dong.length === 1 && /^\d{1,2}\.\s+\S/.test(t) && t.length <= 120) return h('h2', {}, t);
    if (dong.every(x => /^[*•-]\s+/.test(x))) return h('ul', {}, ...dong.map(x => h('li', {}, x.replace(/^[*•-]\s+/, ''))));
    const m = dong.length === 1 && t.match(/^([^:\n]{3,48}):\s+(.+)$/);
    if (m) return h('p', {}, h('b', {}, m[1] + ':'), ' ' + m[2]);
    return h('p', {}, t);
  }

  function formDangKy(b) {
    const tb = h('p', { class: 'thong-bao', role: 'status' });
    const f = h('form', { class: 'form the cd-dk', novalidate: true },
      h('h2', { style: 'font-size:clamp(24px,3vw,32px);margin:0 0 6px' }, 'Đăng ký tham gia'),
      h('p', { class: 'mo', style: 'margin:0 0 10px' }, 'Tôi sẽ nhắn Zalo để xác nhận và gửi thông tin chi tiết.'),
      h('label', { class: 'dk__bay', 'aria-hidden': 'true' }, 'Bỏ trống ô này', h('input', { name: 'website', tabindex: '-1', autocomplete: 'off' })),
      h('label', {}, 'Họ và tên ', h('em', {}, '*'), h('input', { name: 'ho_ten', required: true, maxlength: 80, autocomplete: 'name' })),
      h('div', { class: 'hai' },
        h('label', {}, 'Số điện thoại Zalo ', h('em', {}, '*'), h('input', { name: 'dien_thoai', type: 'tel', required: true, inputmode: 'tel', pattern: '[0-9 .+]{9,20}', autocomplete: 'tel' })),
        h('label', {}, 'Số người đi cùng (kể cả bạn)', h('input', { name: 'so_nguoi', type: 'number', min: 1, max: 20, value: 1 }))),
      h('label', {}, 'Ghi chú ', h('small', {}, '(không bắt buộc)'), h('textarea', { name: 'ghi_chu', rows: 2, maxlength: 300 })),
      h('label', { class: 'dk__dong-y' }, h('input', { type: 'checkbox', name: 'dong_y', required: true }),
        h('span', {}, 'Tôi đồng ý để Đức Nghiêm Trí lưu thông tin này và liên hệ với tôi về hoạt động. ', h('em', {}, '*'))),
      h('div', { class: 'nhom-nut' }, h('button', { class: 'nut', type: 'submit' }, 'Gửi đăng ký'),
        h('a', { class: 'nut vien', href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, 'Hoặc nhắn Zalo')),
      tb);
    f.addEventListener('submit', e => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      const nut = f.querySelector('button[type=submit]'); nut.disabled = true; tb.textContent = 'Đang gửi…';
      const g = Object.fromEntries(new FormData(f));
      fetch(API + 'dang-ky/' + b.id, { method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ ...g, dong_y: !!g.dong_y }) })
        .then(r => r.json()).then(d => {
          if (d.ok) { f.replaceChildren(h('h2', { style: 'font-size:clamp(24px,3vw,32px);margin:0' }, 'Cảm ơn bạn đã đăng ký'), h('p', { class: 'mo' }, 'Tôi sẽ nhắn Zalo để xác nhận. Hẹn gặp bạn.')); }
          else { tb.textContent = d.loi || 'Chưa gửi được, xin thử lại.'; nut.disabled = false; }
        }).catch(() => { tb.textContent = 'Chưa gửi được. Bạn nhắn Zalo 0915.472.315 giúp tôi nhé.'; nut.disabled = false; });
    });
    return f;
  }
})();
