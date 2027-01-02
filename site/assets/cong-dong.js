// Trang Cộng đồng và trang một bài. Bài lấy từ /api/cong-dong (worker/cong-dong.js).
// Mọi chữ đưa vào trang bằng textContent, không chèn HTML từ dữ liệu.
(function () {
  // Tải có hạn 10 giây (17/12/2026): mạng chậm thì báo, không để khung chờ quay mãi
  const layHan = (u) => { const c = window.AbortController ? new AbortController() : null; if (c) setTimeout(() => c.abort(), 10000); return fetch(u, c ? { signal: c.signal } : {}); };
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
  // Chú thích ảnh theo tên tệp (bài nào đủ chú thích cho mọi ảnh thì hiện thành bộ ảnh lớn).
  const CHU_THICH = {
    'tot-nghiep-k01-2026-anh-chung.webp': 'Ảnh chung của buổi lễ: HLV Yoga 200H, HLV Yoga trị liệu và Sound Healer',
    'tot-nghiep-k01-2026-nhan-chung-nhan.webp': 'Học viên nhận chứng nhận trên sân khấu',
    'tot-nghiep-k01-2026-trao-chung-nhan.webp': 'Trao chứng nhận khóa học',
    'tot-nghiep-k01-2026-chia-se.webp': 'Lời chia sẻ tại buổi lễ',
    'tot-nghiep-k01-2026-khach-du-le.webp': 'Thầy cô, học viên và khách mời dự lễ',
  };
  const anh = id => id.startsWith('/') ? id : `${API}anh/${id}`;
  const linkBai = b => `${goc}cong-dong/bai?id=${b.id}`;
  const sapToi = (b, homNay) => b.ngay && (b.ngay > homNay || (b.ngay === homNay && !!(b.gio || b.dang_ky || b.dia_diem))); /* bài chia sẻ viết trong ngày, không giờ, không nơi hẹn: vào thẳng Nhật ký */

  function hoaVan() { // khi bài chưa có ảnh
    return h('span', { class: 'cd-anh cd-anh--trong', 'aria-hidden': 'true' }, h('img', { src: `${goc}assets/an-tam-tai-nho-192.png`, alt: '', width: 56, height: 56 }));
  }
  function anhBia(b) {
    return b.anh.length ? h('span', { class: 'cd-anh' }, h('img', { src: anh(b.anh[0]), alt: b.tieu_de, loading: 'lazy' })) : hoaVan();
  }

  // ---------- Trang Cộng đồng ----------
  // 10/12/2026: Thông báo và Sắp diễn ra nằm ở Thư mục tạm, Nhật ký ở trang Cộng đồng: mỗi khối có thể vắng mặt.
  const oTB = document.querySelector('[data-cd-thong-bao]');
  const oSap = document.querySelector('[data-cd-sap]');
  const oNK = document.querySelector('[data-cd-nhat-ky]');
  const oTB3 = document.querySelector('[data-cd-tam-bao]');
  if (oTB || oSap || oNK || oTB3) {
    const nutThem = document.querySelector('[data-cd-them]');
    const TAM_BAO = 'Phụng sự Tam Bảo';
    const theBai = b => h('a', { class: 'cd-the', href: linkBai(b) }, anhBia(b),
      h('span', { class: 'cd-the__chu' },
        h('span', { class: 'cd-the__meta' }, b.loai === TAM_BAO ? '' : h('span', { class: 'nhan' }, b.loai), b.ngay ? h('span', {}, ngayVN(b.ngay)) : '', b.dia_diem ? h('span', { class: 'cd-the__noi' }, b.dia_diem) : ''),
        h('b', {}, b.tieu_de), b.tom_tat ? h('span', { class: 'cd-the__tom' }, b.tom_tat) : '', h('span', { class: 'kham-pha' }, 'Xem →')));
    let tatCa = [], homNay = '', loc = '', soHien = +(oNK && oNK.dataset.so) || (window.innerWidth < 760 ? 5 : 9);

    function veNhatKy() {
      if (!oNK) return;
      const ds = tatCa.filter(b => !b.ghim && !sapToi(b, homNay) && b.loai !== TAM_BAO && (!loc || b.loai === loc));
      oNK.replaceChildren(...(ds.length ? ds.slice(0, soHien).map(theBai)
        : [h('p', { class: 'cd-trong' }, loc ? `Chưa có bài ${loc.toLowerCase()}.` : 'Chưa có bài.')]));
      if (nutThem) nutThem.hidden = ds.length <= soHien;
    }

    layHan(API + 'bai').then(r => r.json()).then(d => {
      tatCa = (d.bai || []).filter((b) => b.tieu_de !== 'Trang Cộng đồng đã mở'); /* bài mở đầu cũ, tên mục đã đổi 22/12/2026 */ homNay = d.hom_nay;
      const tb = tatCa.filter(b => b.ghim);
      if (oTB) oTB.replaceChildren(...(tb.length ? tb.map(b =>
        h('a', { class: 'cd-tb', href: linkBai(b) },
          b.anh.length ? h('img', { class: 'cd-tb__anh', src: anh(b.anh[0]), alt: '', width: 96, height: 96, loading: 'lazy' }) : h('span', { class: 'cd-tb__ghim', 'aria-hidden': 'true' }, '✦'),
          h('span', {}, h('b', {}, b.tieu_de), b.tom_tat ? h('span', { class: 'cd-tb__tom' }, b.tom_tat) : ''), h('span', { class: 'kham-pha' }, 'Đọc →')))
        : [h('p', { class: 'cd-trong' }, 'Hiện chưa có thông báo.')]));
      const sap = tatCa.filter(b => !b.ghim && sapToi(b, homNay)).sort((a, b) => a.ngay.localeCompare(b.ngay));
      if (oSap) oSap.replaceChildren(...(sap.length ? sap.map(b => {
        const [y, m, dd] = b.ngay.split('-');
        return h('a', { class: 'cd-sap__dong', href: linkBai(b) },
          h('span', { class: 'cd-lich' }, h('b', {}, dd), h('small', {}, `Tháng ${+m}`), h('small', {}, y)),
          h('span', { class: 'cd-sap__chu' },
            h('span', { class: 'cd-the__meta' }, h('span', { class: 'nhan' }, b.loai), `${thu(b.ngay)}${b.gio ? ' · ' + b.gio : ''}${b.dia_diem ? ' · ' + b.dia_diem : ''}`),
            h('b', {}, b.tieu_de), b.tom_tat ? h('span', { class: 'cd-the__tom' }, b.tom_tat) : ''),
          h('span', { class: 'nut' + (b.dang_ky ? '' : ' vien') }, b.dang_ky ? 'Đăng ký tham gia' : 'Xem chi tiết'));
      }) : [h('p', { class: 'cd-trong' }, 'Chưa có lịch hoạt động mới. ',
        h('a', { href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, 'Nhắn Zalo 0915.472.315'), ' để được báo khi có lịch.')]));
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
      loc = n.dataset.loai; soHien = +(oNK && oNK.dataset.so) || (window.innerWidth < 760 ? 5 : 9); veNhatKy();
    }));
    if (nutThem) nutThem.addEventListener('click', () => { soHien += 9; veNhatKy(); });
  }

  // ---------- Trang một bài ----------
  const oBai = document.querySelector('[data-cd-bai]');
  if (oBai) {
    const id = new URLSearchParams(location.search).get('id');
    const veCD = h('p', { class: 'nho' }, h('a', { href: '/cong-viec/nhat-ky/', style: 'text-decoration:none;color:inherit' }, '← Nhật ký'));
    if (!id) { oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Không tìm thấy bài.')); return; }
    layHan(API + 'bai/' + encodeURIComponent(id)).then(r => r.json()).then(d => {
      const b = d.bai;
      if (!b) { oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Không tìm thấy bài.')); return; }
      document.title = `${b.tieu_de} · Thầy Nhơn – Yoga & Y học cổ truyền`;
      // Bài tu tập, phụng sự tại chùa: tiêu đề dùng phông mang nét nhà chùa (Thầy Nhơn giao 02/01/2027)
      if (/^(Tu tập|Phụng sự Tam Bảo)$/.test(b.loai)) oBai.classList.add('phat');
      const sap = sapToi(b, d.hom_nay);
      const meta = [b.ngay ? `${thu(b.ngay)}, ${ngayVN(b.ngay)}` : '', b.gio, b.dia_diem].filter(Boolean).join(' · ');
      // Kiểu "Nhật ký nguyện" (Thầy 19/12/2026): nền giấy sáng, tiêu đề chữ có chân xanh đậm, dòng phụ đỏ son,
      // lời nguyện chữ đỏ căn giữa, hoa văn chim Lạc. Bật bằng dòng "[Nhật ký nguyện]" trong ô Nội dung.
      const MOC_NGUYEN = /^\s*\[Nhật ký nguyện\]\s*$/m;
      if (MOC_NGUYEN.test(b.noi_dung || '') || /^Nhật ký núi Bà Đen/.test(b.tieu_de)) {
        oBai.replaceChildren(...nhatKyNguyen(b, d.hom_nay, veCD, (b.noi_dung || '').replace(MOC_NGUYEN, '')));
        return;
      }
      const doan = veNoiDung(b.noi_dung || '', b.tom_tat);
      // Mọi ảnh đều có chú thích thì xếp thành bộ ảnh lớn, không phải lướt ngang.
      const bo = b.anh.length > 1 && b.anh.every(a => CHU_THICH[a.split('/').pop()]);
      const hinh = bo ? h('div', { class: 'cd-bo' }, b.anh.map((a, i) => {
        const chu = CHU_THICH[a.split('/').pop()];
        return h('figure', {}, h('a', { href: anh(a), target: '_blank', rel: 'noopener', 'aria-label': `Xem ảnh lớn: ${chu}` }, h('img', { src: anh(a), alt: chu, loading: i ? 'lazy' : 'eager' })), h('figcaption', {}, chu));
      })) : b.anh.length ? h('div', { class: 'cd-hinh' + (b.anh.length === 1 ? ' cd-hinh--mot' : ' cd-hinh--day') },
        b.anh.map((a, i) => h('a', { href: anh(a), target: '_blank', rel: 'noopener' }, h('img', { src: anh(a), alt: `${b.tieu_de} · ảnh ${i + 1}`, loading: i ? 'lazy' : 'eager' })))) : '';
      const ds = [veCD, h('p', { class: 'cd-bai__loai' }, h('span', { class: 'nhan' }, b.loai), sap ? h('span', { class: 'nhan cd-nhan-sap' }, 'Sắp diễn ra') : ''),
        h('h1', { style: 'font-size:clamp(32px,4.6vw,50px)' }, b.tieu_de), meta ? h('p', { class: 'meta' }, meta) : '', hinh, ...doan];
      // Bài mở đăng ký không ghi ngày (ví dụ chiêu sinh lớp học, lịch linh hoạt) vẫn nhận đăng ký tham gia.
      if (b.dang_ky && (sap || !b.ngay)) ds.push(formDangKy(b));
      else if (sap) ds.push(h('p', { class: 'mo' }, 'Muốn tham gia, bạn nhắn Zalo ', h('a', { href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, '0915.472.315'), '.'));
      ds.push(h('p', { class: 'cd-bai__cuoi' }, h('a', { class: 'nut vien', href: '/cong-viec/nhat-ky/#nhat-ky' }, '← Các hoạt động khác')));
      oBai.replaceChildren(...ds);
    }).catch(() => oBai.replaceChildren(veCD, h('p', { class: 'cd-trong' }, 'Chưa tải được bài. Xin tải lại trang sau ít phút.')));
  }

  function nhatKyNguyen(b, homNay, veCD, nd) {
    document.body.classList.add('ndn-trang');
    oBai.classList.add('ndn');
    const tach = b.tieu_de.split(/\s+[–-]\s+/);
    const chuoi = tach.length > 1 ? tach[0] : '', ten = tach.length > 1 ? tach.slice(1).join(' – ') : b.tieu_de;
    const nho = [chuoi.replace(/\s*\(\d+\/\d+\)\s*$/, ''), b.ngay ? ngayVN(b.ngay) : ''].filter(Boolean).join(' · ');
    const so = (chuoi.match(/\((\d+)\/(\d+)\)/) || []);
    const phu = [so[1] ? `Bài ${so[1]}/${so[2]}` : '', b.dia_diem].filter(Boolean).join(' · ');
    const hinh = b.anh.length ? h('figure', { class: 'ndn__hinh' }, ...b.anh.map((a, i) =>
      h('a', { href: anh(a), target: '_blank', rel: 'noopener' }, h('img', { src: anh(a), alt: `${b.tieu_de} · ảnh ${i + 1}`, loading: i ? 'lazy' : 'eager' })))) : '';
    const doan = nd.split(/\n\s*\n/).map(x => x.trim()).filter(Boolean);
    const ky = doan.length && /^Phật tử\s/.test(doan[doan.length - 1]) ? doan.pop() : '';
    const than = doan.map(t => {
      if (/^>\s+\S/.test(t)) return h('p', { class: 'ndn__trich' }, ...noiDong(t.replace(/^>\s+/, '')));
      if (/hồi hướng/i.test(t)) return h('p', { class: 'ndn__nguyen' }, ...noiDong(t));
      return doanVan(t);
    });
    const chim = h('p', { class: 'ndn__chim', 'aria-hidden': 'true' }, h('img', { src: `${goc}assets/chim-lac.svg`, alt: '', width: 260, height: 60 }));
    const tiep = h('nav', { class: 'ndn__tiep', 'aria-label': 'Bài tiếp' });
    if (so[1] && chuoi) {
      const sau = +so[1] + 1, goc_chuoi = chuoi.replace(/\s*\(\d+\/\d+\)\s*$/, '');
      layHan(API + 'bai').then(r => r.json()).then(dd => {
        const ds = dd.bai || [];
        const k = ds.find(x => x.tieu_de.startsWith(`${goc_chuoi} (${sau}/`));
        const t = ds.find(x => x.tieu_de.startsWith(`${goc_chuoi} (${+so[1] - 1}/`));
        const ten2 = x => x.tieu_de.split(/\s+[–-]\s+/).slice(1).join(' – ') || x.tieu_de;
        tiep.replaceChildren(
          k ? h('a', { href: linkBai(k) }, h('small', {}, 'Đọc tiếp'), h('b', {}, ten2(k))) : h('a', { href: '/cong-viec/nhat-ky/#nhat-ky' }, h('small', {}, 'Hết chuỗi bài'), h('b', {}, 'Về Nhật ký')),
          t ? h('a', { class: 'ndn__truoc', href: linkBai(t) }, h('small', {}, '← Bài trước'), h('span', {}, ten2(t))) : '');
      }).catch(() => {});
    }
    return [veCD, hinh,
      nho ? h('p', { class: 'ndn__nho' }, nho) : '',
      h('h1', { class: 'ndn__tieu' }, ten),
      phu ? h('p', { class: 'ndn__phu' }, phu) : '',
      ...(soChu(nd) > DAI ? [h('p', { class: 'ndn__tom' }, b.tom_tat || nd.split(/\n\s*\n/)[0]), gapLai('Đọc trọn trang nhật ký', than, soChu(nd))] : than), chim,
      ky ? h('p', { class: 'ndn__ky' }, ky) : '', tiep];
  }

  // Bài có dòng "[Đọc toàn văn]": phần trên là tóm lược (danh sách "* Nhãn: lời" thành sơ đồ biểu tượng),
  // phần dưới là toàn văn, gấp trong nút "Đọc toàn văn" (Thầy 08/12/2026: web ít chữ, toàn văn để trong nút).
  // Bài dài chưa có dòng "[Đọc toàn văn]" (Thầy 23/12/2026: một lần lướt là xem hết ý chính): hiện tóm tắt, chữ nguyên văn gập trong nút.
  const DAI = 120;
  function soChu(t) { return (t.match(/\S+/g) || []).length; }
  function gapLai(nhan, con, so) {
    return h('details', { class: 'cd-toan-van' }, h('summary', {}, h('span', {}, nhan), h('small', {}, `Khoảng ${Math.max(1, Math.round(so / 200))} phút đọc`)), ...con);
  }
  function veNoiDung(t, tom) {
    const tach = t.split(/^\s*\[Đọc toàn văn\]\s*$/m);
    const doan = s => s.split(/\n\s*\n/).map(x => x.trim()).filter(Boolean);
    if (tach.length < 2) return soChu(t) > DAI && tom ? [h('p', { class: 'cd-bai__tom' }, tom), gapLai('Đọc toàn văn', doan(t).map(x => doanVan(x)), soChu(t))] : doan(t).map(x => doanVan(x));
    return [...doan(tach[0]).map(x => doanVan(x, true)),
      h('details', { class: 'cd-toan-van' }, h('summary', {}, h('span', {}, 'Đọc toàn văn'), h('small', {}, 'Bài viết đầy đủ')),
        ...doan(tach.slice(1).join('\n')).map(x => doanVan(x)))];
  }
  // Biểu tượng cho sơ đồ: lấy từ bộ biểu tượng nét vàng in sẵn trong trang (template[data-cd-bt]), chọn theo từ khóa của nhãn.
  const BT_TU = [['xương khớp', 'van-dong'], ['cơ thể', 'cot-song'], ['xoa bóp', 'xoa-bop'], ['huyệt', 'cham-cuu'],
    ['thực hành', 'ban-tay'], ['an toàn', 'khien'], ['chuyên môn', 'sach'], ['tam bảo', 'sen'], ['thiện', 'tim'],
    ['đời sống', 'song-lanh'], ['hơi thở', 'tho'], ['thiền', 'thien'], ['yoga', 'yoga'], ['ăn', 'an-uong']];
  function bieuTuong(nhan) {
    const tp = document.querySelector('template[data-cd-bt]');
    const n = nhan.toLowerCase(), k = (BT_TU.find(([t]) => n.includes(t)) || [, 'la'])[1];
    const g = tp && (tp.content.querySelector(`[data-k="${k}"]`) || tp.content.querySelector('[data-k="la"]'));
    return g ? g.cloneNode(true) : h('span', { class: 'cd-sodo__bt' });
  }
  function soDo(muc) {
    return h('ul', { class: `cd-sodo cd-sodo--${muc.length}` }, ...muc.map(([nhan, loi], i) =>
      h('li', { class: 'cd-sodo__o', style: `--i:${i}` }, bieuTuong(nhan), h('b', {}, nhan), h('span', {}, ...noiDong(loi)))));
  }
  // Liên kết trong bài: "[chữ](/duong-dan/)" (chỉ đường dẫn trong web).
  function noiDong(t) {
    const ra = []; let i = 0; const re = /\[([^\]]+)\]\((\/[^)\s]*)\)/g; let m;
    while ((m = re.exec(t))) { ra.push(t.slice(i, m.index), h('a', { href: m[2] }, m[1])); i = re.lastIndex; }
    ra.push(t.slice(i)); return ra.filter(x => x !== '');
  }

  // Định dạng nhẹ cho nội dung bài (gõ thường trong ô Nội dung, không cần mã):
  //   "## Tiêu đề"   (một dòng)            → tiêu đề mục
  //   "> lời"        (một dòng)            → câu trích nổi bật
  //   "[chữ](/duong/)"                     → liên kết trong web
  //   "1. Tiêu đề"   (một dòng)            → tiêu đề mục
  //   "* ý" / "- ý"  (mọi dòng trong đoạn) → danh sách chấm
  //   "Nhãn: lời"    (một dòng, nhãn ngắn) → nhãn in đậm
  //   "⸻" hoặc "---"                       → vạch ngăn
  function doanVan(t, tomLuoc) {
    const dong = t.split('\n').map(x => x.trim()).filter(Boolean);
    if (/^(⸻|—{2,}|-{3,})$/.test(t)) return h('hr', { class: 'cd-vach' });
    if (dong.length === 1 && /^\d{1,2}\.\s+\S/.test(t) && t.length <= 120) return h('h2', {}, t);
    if (dong.length === 1 && /^##\s+\S/.test(t)) return h('h2', { class: 'cd-sodo__tieu' }, t.replace(/^##\s+/, ''));
    if (dong.length === 1 && /^>\s+\S/.test(t)) return h('p', { class: 'cd-trich' }, ...noiDong(t.replace(/^>\s+/, '')));
    if (dong.every(x => /^[*•-]\s+/.test(x))) {
      const muc = dong.map(x => x.replace(/^[*•-]\s+/, ''));
      const nhan = muc.map(x => x.match(/^([^:]{3,40}):\s+(.+)$/));
      if (tomLuoc && nhan.every(Boolean)) return soDo(nhan.map(m => [m[1], m[2]]));
      return h('ul', {}, ...muc.map(x => h('li', {}, ...noiDong(x))));
    }
    const m = dong.length === 1 && t.match(/^([^:\n]{3,48}):\s+(.+)$/);
    if (m) return h('p', {}, h('b', {}, m[1] + ':'), ' ', ...noiDong(m[2]));
    return h('p', {}, ...noiDong(t));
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
