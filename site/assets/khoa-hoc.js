// Khóa học chuyên sâu của học viên (02/01/2027). Máy chủ: worker/khoa-hoc.js, /api/thuc-hanh/khoa-hoc/*. Trang chỉ vẽ những gì máy chủ trả về: bài chưa duyệt không bao giờ tới đây.
(function () {
  const o = document.querySelector('[data-khoa-hoc]'); if (!o) return;
  const KHOA = o.dataset.khoaHoc, TEN = o.dataset.ten, VAI = o.dataset.vai || 'Kỹ thuật viên theo y học cổ truyền', DE = JSON.parse(o.dataset.de || '{}'), API = '/api/thuc-hanh/';
  function h(the, t, ...con) { const e = document.createElement(the); for (const [k, v] of Object.entries(t || {})) { if (v === null || v === undefined || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'class') e.className = v; else e.setAttribute(k, v === true ? '' : v); } for (const c of con.flat(3)) if (c !== null && c !== undefined && c !== false && c !== '') e.append(c.nodeType ? c : String(c)); return e; }
  async function goi(viec, than) {
    let r; try { r = await fetch(API + viec, { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify({ khoa: KHOA, ...than }) }); } catch (e) { throw Object.assign(new Error('Chưa kết nối được. Xin kiểm tra mạng rồi thử lại.'), { ma: 0 }); }
    const d = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(d.loi || 'Có lỗi, xin thử lại.'), { ma: r.status }); return d;
  }
  const so = (x) => String(x).replace('.', ','), nut = (t, f, lop = '', them) => h('button', { type: 'button', class: 'ot-nut ' + lop, onclick: f, ...them }, t), ngay = (x) => String(x).split('-').reverse().join('/'), luc = (t) => new Date(t).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' });
  const DAU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>';
  const o1 = (xong, so) => { const e = h('span', { class: 'kh-o' + (xong ? ' kh-o--xong' : '') }); if (xong) e.innerHTML = DAU; else e.textContent = so; return e; };
  const ve = (...c) => { o.replaceChildren(...c.flat().filter(Boolean)); o.removeAttribute('aria-busy'); window.scrollTo({ top: 0, behavior: 'instant' }); const t = o.querySelector('h1'); if (t) { t.tabIndex = -1; t.focus({ preventScroll: true }); } };
  const H1 = (t) => h('h1', { class: 'ot-h1' }, t), cua = (t, loi, ...c) => ve(h('section', { class: 'ot-the ot-cua' }, H1(t), h('p', {}, loi), c));
  const CAN = () => (du && du.luu_y) || 'Nội dung phục vụ đào tạo, không thay thế chẩn đoán và điều trị y khoa.', nhanGN = () => du.nhan && h('p', { class: 'kh-goc' }, du.nhan);
  let du = null, dm = null, lan = 0;

  function dangNhap() {
    const tb = h('p', { class: 'ot-bao', role: 'alert' }), f = h('form', { class: 'ot-dn' }, h('label', { for: 'kh-sdt' }, 'Số điện thoại'), h('input', { id: 'kh-sdt', name: 'sdt', type: 'tel', autocomplete: 'username', required: true }), h('label', { for: 'kh-mk' }, 'Mật khẩu'), h('input', { id: 'kh-mk', name: 'mk', type: 'password', autocomplete: 'current-password', required: true }), tb, h('button', { class: 'ot-nut ot-nut--chinh' }, 'Đăng nhập'));
    f.addEventListener('submit', async (e) => { e.preventDefault(); tb.textContent = ''; const b = f.querySelector('button'), t = f.sdt.value.trim(); b.disabled = true; try { await goi('dang-nhap', { ten_dang_nhap: /@/.test(t) ? t : t.replace(/[^\d+]/g, ''), mat_khau: f.mk.value }); vao(); } catch (x) { tb.textContent = x.message; b.disabled = false; } });
    cua(TEN, 'Khóa học dành cho học viên đã được Thầy Nhơn duyệt. Bạn đăng nhập bằng tài khoản đã dùng trên web hoặc trong app.', f, h('p', { class: 'ot-nho' }, 'Chưa có tài khoản? ', h('a', { href: '/app/' }, 'Mở app'), `, đăng ký và chọn vai trò ${VAI}.`));
  }
  function suCo(e) {
    if (e.ma === 401) return dangNhap();
    if (e.ma === 403) return cua(TEN, e.message, h('p', {}, h('a', { class: 'ot-nut', href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, 'Nhắn Zalo Thầy Nhơn')));
    if (e.ma === 404) { history.replaceState(null, '', location.pathname); return vao(); }
    cua('Chưa mở được', e.message, nut('Thử lại', vao, 'ot-nut--chinh'));
  }
  async function vao() { du = null; try { du = await goi('khoa-hoc/mo'); man(); } catch (e) { suCo(e); } }

  const TAB = () => [['', 'Lộ trình'], ...(du.pt['bang-cap'] ? [['bang-cap', 'Bảng cặp số']] : []), ...(du.de.length ? [['on-tap', 'Ôn tập']] : []), ...(du.pt['nhat-ky'] ? [['nhat-ky', 'Nhật ký']] : []), ...(du.kiem || du.thuc_hanh.length || du.pt['tinh-huong'] || du.pt['du-an'] ? [['thuc-hanh', 'Thực hành']] : []), ['tien-do', 'Tiến độ'], ...(du.gv ? [['danh-muc', 'Thư viện nguồn']] : [])];
  const thanh = (k) => h('nav', { class: 'kh-tab' + (TAB().length > 4 ? ' kh-tab--luoi' : ''), 'aria-label': 'Các phần của khóa' }, TAB().map(([a, t]) => h('button', { type: 'button', 'aria-current': a === k ? 'page' : null, onclick: () => di(a) }, t)));
  const di = (k) => { const m = k ? '#' + k : ''; if (location.hash === m) return man(); if (!m) { history.pushState(null, '', location.pathname); return man(); } location.hash = m; };
  const tat = () => du.phan.flatMap((p) => p.bai), tiep = () => tat().find((b) => !b.xong);
  function man() {
    lan++; // bài đang tải dở thì bỏ, không đè lên màn vừa mở
    if (!du) return vao(); du.pt = du.pt || {};
    const k = location.hash.slice(1), b = k.match(/^bai-([A-Za-z0-9-]+)$/);
    if (du.cho) return k === 'danh-muc' && du.gv ? danhMuc() : cua(TEN, 'Khi Thầy Nhơn mở khóa, bài học sẽ hiện ở đây.', h('a', { class: 'ot-nut', href: '/app/#hoc' }, 'Về Tài liệu chuyên sâu'), du.gv && nut('Thư viện nguồn của giảng viên', () => di('danh-muc')));
    if (b) return moBai(b[1]);
    ({ 'on-tap': onTap, ...(du.pt['bang-cap'] && { 'bang-cap': bangCap, 'tach-cap': tachCap }), ...(du.pt['nhat-ky'] && { 'nhat-ky': nhatKy }), 'thuc-hanh': thucHanh, 'tien-do': tienDo, 'danh-muc': du.gv ? danhMuc : loTrinh }[k] || loTrinh)();
  }
  function thanhTien() { const n = tat().length, x = tat().filter((b) => b.xong).length; return [h('p', {}, h('b', {}, `Đã học ${x}/${n} bài đang mở`)), h('progress', { max: n, value: x, 'aria-label': 'Số bài đã học' })]; }
  function loTrinh() {
    const t = tiep(), x = tat().filter((b) => b.xong).length; let so = 0;
    ve(h('header', { class: 'ot-mo' }, nhanGN(), H1(du.ten), du.gio && h('p', { class: 'ot-nho' }, `${du.gio.tong} giờ: ${du.gio.ly_thuyet} giờ lý thuyết, ${du.gio.thuc_hanh} giờ thực hành${du.luu_y ? '' : ' có giám sát'}. ${du.phan.length} học phần, ${tat().length} bài.`)), thanh(''),
      h('section', { class: 'ot-the ot-tiep' }, thanhTien(), t ? nut(x ? 'Tiếp tục học' : 'Bắt đầu học', () => di('bai-' + t.ma), 'ot-nut--chinh ot-nut--rong') : h('p', {}, 'Bạn đã học hết các bài đang mở.')), du.pt['gioi-thieu'] && h('details', { class: 'ot-the kh-gt' }, h('summary', {}, h('b', {}, du.pt['gioi-thieu'].ten)), du.pt['gioi-thieu'].loi && h('p', {}, du.pt['gioi-thieu'].loi), h('ul', { class: 'kh-cham-dau' }, du.pt['gioi-thieu'].ds.map((x) => h('li', {}, x.loi)))),
      du.phan.map((p) => h('section', { class: 'ot-the kh-phan' }, h('div', { class: 'kh-phan__d' }, h('h2', {}, p.ten), h('small', {}, `${p.bai.filter((b) => b.xong).length}/${p.bai.length} bài`)), h('ul', { class: 'kh-ds' }, p.bai.map((b) => { so++; return h('li', {}, h('a', { href: '#bai-' + b.ma }, o1(b.xong, so), h('span', {}, b.ten, (b.xong || b.moi || b.phut) && h('small', {}, b.moi ? 'Bài có bản mới, mời bạn đọc lại' : [b.phut && `${b.phut} phút`, b.xong && 'Đã học'].filter(Boolean).join(' · '))))); })))),
      h('p', { class: 'ot-nho ot-giua' }, (du.luu_y ? '' : 'Học trên màn hình là phần bổ trợ, không thay cho thực hành có giám sát. ') + CAN()));
  }
  async function moBai(ma) {
    const l = ++lan; let b; try { b = await goi('khoa-hoc/bai', { ma }); } catch (e) { return suCo(e); } if (l !== lan) return;
    const ds = tat(), i = ds.findIndex((x) => x.ma === ma), c = ds[i] || {}, sau = ds[i + 1], tb = h('div', { role: 'alert' });
    const danh = (xong) => async (e) => { e.currentTarget.disabled = true; try { await goi('khoa-hoc/xong', { ma, pb: b.pb, xong }); c.xong = xong ? 1 : 0; delete c.moi; if (xong && sau) return di('bai-' + sau.ma); if (xong) return di(''); moBai(ma); } catch (x) { if (x.ma === 401 || x.ma === 403) return suCo(x); tb.replaceChildren(h('p', { class: 'ot-bao' }, x.message)); o.querySelectorAll('button').forEach((y) => { y.disabled = false; }); } };
    ve(h('p', {}, h('button', { type: 'button', class: 'nh-chu', onclick: () => di('') }, '‹ Về lộ trình')),
      h('article', { class: 'ot-the kh-bai' }, h('div', { class: 'kh-khuc' }, nhanGN(), h('p', { class: 'ot-nho' }, b.phan + (b.phut ? ` · ${b.phut} phút tại lớp` : '')), H1(b.ten)), b.muc_tieu && h('div', { class: 'kh-khuc kh-mt' }, h('h2', {}, 'Học xong, bạn có thể'), h('p', {}, b.muc_tieu)), h('div', { class: 'kh-khuc' }, h('h2', {}, 'Nội dung'), h('p', { class: 'kh-doc' }, b.noi_dung)),
        b.hoat_dong && h('div', { class: 'kh-khuc' + (b.muc_tieu ? '' : ' kh-mt') }, h('h2', {}, b.muc_tieu ? 'Hoạt động tại lớp' : 'Thực hành'), h('p', { class: 'kh-doc' }, b.hoat_dong)),
        b.nguon.length > 0 && h('p', { class: 'kh-nguon' }, 'Nguồn tham khảo: ', b.nguon.map((n, j) => [j ? ' · ' : '', n.url ? h('a', { href: n.url, target: '_blank', rel: 'noopener' }, n.ten) : n.ten])), tb,
        c.xong && !c.moi ? h('div', { class: 'ot-hang' }, h('p', {}, h('b', {}, 'Bạn đã học bài này')), nut('Bỏ đánh dấu', danh(false), 'ot-nut--nho'), sau && nut('Bài tiếp theo', () => di('bai-' + sau.ma), 'ot-nut--chinh')) : nut(sau ? 'Đã học xong, sang bài sau' : 'Đánh dấu đã học xong', danh(true), 'ot-nut--chinh ot-nut--rong')),
      h('p', { class: 'ot-nho ot-giua' }, CAN()));
  }
  function onTap() {
    ve(h('header', { class: 'ot-mo' }, H1('Ôn tập'), h('p', {}, 'Làm từng câu, xem ngay lời giải thích, luyện lại câu chưa đúng.')), thanh('on-tap'),
      du.de.map((d) => h('section', { class: 'ot-the' }, h('h2', {}, d.ten.replace(/^Ngân hàng \d+ câu\s*[–:-]\s*/, '')), h('p', {}, `${d.so} câu`), DE[d.ma] && h('a', { class: 'ot-nut ot-nut--chinh', href: DE[d.ma] }, 'Vào ôn tập'))),
      h('p', { class: 'ot-nho ot-giua' }, du.luu_y ? 'Điểm trắc nghiệm chỉ cho biết phần kiến thức đã nhớ.' : 'Kết quả trắc nghiệm không thay cho đánh giá tay nghề.'));
  }
  const ketBuoi = (x) => h('details', { class: 'ot-xl' }, h('summary', {}, h('small', {}, ngay(x.ngay)), h('b', {}, x.tt === 'hen' ? 'Lịch thực hành' : `${so(x.tong)}/${x.toi_da} điểm · ${x.dat ? 'Đạt' : 'Cần ôn thêm'}`)), x.diem && h('ul', { class: 'kh-diem' }, x.diem.map((d) => h('li', {}, h('span', {}, d.ten), h('b', {}, `${d.d}/${d.m || 2}`)))), x.ghi && h('p', {}, h('b', {}, x.tt === 'hen' ? 'Ghi chú: ' : 'Nhận xét: '), x.ghi), x.tt === 'ky' && h('p', { class: 'ot-nho' }, `Người giám sát ký: ${x.boi}, ngày ${luc(x.luc)}`));
  const cacBuoi = () => (du.thuc_hanh.length ? du.thuc_hanh.map(ketBuoi) : h('p', {}, du.luu_y ? 'Chưa có kết quả nào được ghi.' : 'Chưa có buổi thực hành nào được ghi.'));
  function thucHanh() {
    ve(h('header', { class: 'ot-mo' }, H1('Thực hành'), h('p', {}, du.luu_y ? 'Luyện tình huống, làm dự án cuối khóa. Thầy Nhơn chấm tại lớp và ký xác nhận.' : 'Người giám sát chấm trực tiếp tại lớp và ký xác nhận.')), thanh('thuc-hanh'),
      du.pt['tinh-huong'] && h('section', { class: 'ot-the' }, h('h2', {}, du.pt['tinh-huong'].ten), du.pt['tinh-huong'].loi && h('p', {}, du.pt['tinh-huong'].loi), h('ol', { class: 'kh-so' }, du.pt['tinh-huong'].ds.map((x) => h('li', {}, x.tinh_huong, x.tieu_chi && h('small', {}, 'Giảng viên chấm: ' + x.tieu_chi))))),
      du.pt['du-an'] && h('section', { class: 'ot-the' }, h('h2', {}, du.pt['du-an'].ten), du.pt['du-an'].loi && h('p', {}, du.pt['du-an'].loi), h('ol', { class: 'kh-so' }, du.pt['du-an'].ds.map((x) => h('li', {}, x.loi)))),
 h('section', { class: 'ot-the' }, h('h2', {}, du.luu_y ? 'Kết quả của bạn' : 'Buổi thực hành của bạn'), cacBuoi()),
      du.kiem && h('section', { class: 'ot-the' }, h('h2', {}, trong() ? 'Thang điểm' : 'Bảng kiểm'), h('p', {}, trong() ? `Đạt khi từ ${du.kiem.dat}/${du.kiem.toi_da} điểm và giữ đúng điều kiện bắt buộc.` : `Mỗi mục 0, 1 hoặc 2 điểm. Đạt khi từ ${du.kiem.dat}/${du.kiem.toi_da} điểm và mọi mục trọng yếu đều 2 điểm.`), h('ol', { class: 'kh-diem' }, du.kiem.tc.map((x, i) => h('li', {}, h('span', {}, `${i + 1}. ${x.ten}`), x.he_so > 0 ? h('b', {}, `${so(Math.round(x.toi_da * x.he_so * 10) / 10)} điểm`) : x.trong_yeu && h('span', { class: 'kh-ty' }, x.he_so === 0 ? 'Bắt buộc' : 'Trọng yếu'))))), h('p', { class: 'ot-nho ot-giua' }, 'Kết quả này không tự động cấp chứng nhận.'));
  }
  const trong = () => du.kiem && du.kiem.tc.some((x) => x.he_so !== undefined);

  /* ---------- Bảng cặp số và tập tách cặp. Chỉ tra tên nhóm và đếm; không chấm điểm, không luận. Chuỗi tập ở lại trong trang, không gửi đi, không lưu. ---------- */
  const haiLoi = (k) => h('div', { class: 'kh-hai', role: 'group', 'aria-label': 'Chọn cách xem' }, [['bang-cap', 'Bảng tra'], ['tach-cap', 'Tập tách cặp']].map(([a, t]) => h('button', { type: 'button', 'aria-pressed': String(a === k), onclick: () => di(a) }, t)));
  const nhomCua = (c) => du.pt['bang-cap'].ds.find((g) => g.cap.includes(c));
  function bangCap() {
    const P = du.pt['bang-cap'], kq = h('div', { role: 'status' }), tim = h('input', { type: 'text', inputmode: 'numeric', maxlength: '2', id: 'kh-cap', placeholder: 'Ví dụ 13', autocomplete: 'off' });
    const the1 = (g, c) => h('details', { class: 'kh-nhom', open: !!c }, h('summary', {}, h('span', {}, h('b', {}, g.ten), g.nhan && h('small', {}, g.nhan))), h('ul', { class: 'kh-cap' }, g.cap.map((x) => h('li', { class: x === c ? 'kh-cap--chon' : null }, x))), h('dl', { class: 'kh-soi' }, [['Điều để tự soi', g.diem], ['Mặt cần cân bằng', g.can_bang], ['Việc có thể làm', g.goi_y]].map(([a, b]) => h('div', {}, h('dt', {}, a), h('dd', {}, b)))));
    tim.addEventListener('input', () => { tim.value = tim.value.replace(/\D/g, ''); const c = tim.value, g = c.length === 2 && nhomCua(c); kq.replaceChildren(...(c.length < 2 ? [] : [g ? the1(g, c) : h('p', {}, h('b', {}, c), ': chưa phân loại theo bảng chính. Cặp này không mang nghĩa tốt hay xấu.')])); });
    ve(h('header', { class: 'ot-mo' }, nhanGN(), H1(P.ten), P.loi && h('p', {}, P.loi)), thanh('bang-cap'), haiLoi('bang-cap'), h('section', { class: 'ot-the' }, h('label', { class: 'kh-nhan1', for: 'kh-cap' }, 'Tra một cặp số'), tim, kq), h('section', { class: 'ot-the kh-cacnhom' }, P.ds.map((g) => the1(g))), h('p', { class: 'ot-nho ot-giua' }, CAN()));
  }
  function tachCap() {
    const MAU = ['131467', '160531', '191746', '131499'], vao1 = h('input', { type: 'text', inputmode: 'numeric', maxlength: '32', id: 'kh-chuoi', placeholder: 'Ví dụ 131467', autocomplete: 'off' }), kq = h('div', { role: 'status', class: 'kh-kq' });
    const tach = () => {
      const s = vao1.value.trim(); if (!s) return kq.replaceChildren(); if (!/^[0-9]{2,32}$/.test(s)) return kq.replaceChildren(h('p', { class: 'ot-bao' }, 'Xin nhập từ 2 đến 32 chữ số, không có dấu cách hay chữ cái.'));
      const ds = Array.from({ length: s.length - 1 }, (_, i) => { const c = s.slice(i, i + 2); return { c, g: nhomCua(c) }; }), dem = du.pt['bang-cap'].ds.map((g) => [g.ten, ds.filter((x) => x.g === g).length]).filter((x) => x[1]), chua = ds.filter((x) => !x.g).length;
      kq.replaceChildren(h('h2', {}, `${ds.length} cặp liền kề`), h('ol', { class: 'kh-tach' }, ds.map((x, i) => h('li', {}, h('small', {}, `Vị trí ${i + 1}`), h('b', {}, x.c), h('span', {}, x.g ? x.g.ten : 'Chưa phân loại')))), h('h2', {}, 'Số lần gặp'), h('ul', { class: 'kh-diem' }, [...dem, ...(chua ? [['Chưa phân loại', chua]] : [])].map(([t, n]) => h('li', {}, h('span', {}, t), h('b', {}, `${n} lần`)))), h('p', { class: 'ot-nho' }, 'Đây chỉ là phép đếm theo bảng, không phải điểm số, không nói lên vận mệnh hay sức khỏe của ai.'));
    };
    const f = h('form', { class: 'ot-the' }, h('div', { class: 'kh-dan' }, h('b', {}, 'Chỉ dùng chuỗi số giả để tập. '), 'Xin đừng nhập số điện thoại, căn cước, tài khoản hay mật khẩu. Chuỗi bạn nhập không được lưu, không gửi đi đâu.'), h('div', {}, h('p', { class: 'kh-nhan1' }, 'Chọn một chuỗi mẫu'), h('div', { class: 'kh-mau' }, MAU.map((m) => nut(m, () => { vao1.value = m; tach(); }, 'ot-nut--nho')))), h('label', { class: 'kh-nhan1', for: 'kh-chuoi' }, 'Hoặc tự đặt một chuỗi giả'), vao1, h('div', { class: 'ot-hang ot-hang--nut' }, h('button', { class: 'ot-nut ot-nut--chinh' }, 'Tách cặp'), nut('Xóa', () => { vao1.value = ''; kq.replaceChildren(); vao1.focus(); })), kq);
    f.addEventListener('submit', (e) => { e.preventDefault(); tach(); });
    ve(h('header', { class: 'ot-mo' }, nhanGN(), H1('Tập tách cặp'), h('p', {}, 'Đi từng chữ số, cứ hai số đứng cạnh nhau là một cặp. Giữ cả số 0 và số 5.')), thanh('bang-cap'), haiLoi('tach-cap'), f, h('p', { class: 'ot-nho ot-giua' }, CAN()));
  }
  /* ---------- Nhật ký từng ngày: chỉ đánh dấu, lời viết ở sổ riêng của học viên ---------- */
  function nhatKy() {
    const P = du.pt['nhat-ky'], tb = h('div', { role: 'alert' }), dem = h('b', {}), td = h('progress', { max: P.ds.length, 'aria-label': 'Số ngày đã làm' }), capNhat = () => { dem.textContent = `Đã làm ${du.nk.length}/${P.ds.length} ngày`; td.value = du.nk.length; };
    const ngay1 = (x, i) => { const n = i + 1, e = h('input', { type: 'checkbox', id: 'kh-nk-' + n, checked: du.nk.includes(n) }); e.addEventListener('change', async () => { const c = e.checked; e.disabled = true; tb.replaceChildren(); try { await goi('khoa-hoc/xong', { ma: 'NK-' + String(n).padStart(2, '0'), xong: c }); du.nk = c ? [...du.nk, n] : du.nk.filter((y) => y !== n); capNhat(); } catch (x1) { if (x1.ma === 401 || x1.ma === 403) return suCo(x1); e.checked = !c; tb.replaceChildren(h('p', { class: 'ot-bao' }, x1.message)); } e.disabled = false; }); return h('li', {}, h('label', { class: 'ot-o', for: e.id }, e, h('span', {}, h('small', {}, 'Ngày ' + n), x.loi))); };
    capNhat(); ve(h('header', { class: 'ot-mo' }, H1(P.ten), P.loi && h('p', {}, P.loi)), thanh('nhat-ky'), h('section', { class: 'ot-the ot-tiep' }, h('p', {}, dem), td, h('p', { class: 'ot-nho' }, 'Bạn viết vào sổ riêng của mình, ở đây chỉ đánh dấu ngày đã làm.')), tb, h('ol', { class: 'kh-nk' }, P.ds.map(ngay1)), h('p', { class: 'ot-nho ot-giua' }, 'Nhật ký là tự nguyện, không tính điểm. Ngày nào chưa làm thì hôm sau làm tiếp.'));
  }
  function tienDo() {
    ve(h('header', { class: 'ot-mo' }, H1('Tiến độ của bạn')), thanh('tien-do'), h('section', { class: 'ot-the' }, h('h2', {}, 'Bài học'), thanhTien(), h('ul', { class: 'ot-tk' }, du.phan.map((p) => { const x = p.bai.filter((b) => b.xong).length; return h('li', {}, h('span', {}, p.ten), h('b', {}, `${x}/${p.bai.length}`), h('i', { 'aria-hidden': 'true' }, h('i', { style: `width:${(100 * x) / p.bai.length}%` }))); }))),
      h('section', { class: 'ot-the' }, h('h2', {}, 'Ôn tập gần đây'), du.luot.length ? h('ul', { class: 'kh-diem' }, du.luot.map((l) => h('li', {}, h('span', {}, luc(l.luc)), h('b', {}, `${l.dung}/${l.tong} câu đúng`)))) : h('p', {}, 'Bạn chưa làm lượt ôn tập nào.')), h('section', { class: 'ot-the' }, h('h2', {}, 'Thực hành'), cacBuoi()), h('p', { class: 'ot-nho ot-giua' }, 'Chỉ bạn và Thầy Nhơn xem được phần này.'));
  }
  // Giảng viên đối chiếu nguồn. Chỉ tìm theo mã, số gốc, tên phương; không có đường tìm theo bệnh.
  async function danhMuc() {
    if (!dm) { try { dm = (await goi('khoa-hoc/danh-muc')).ds; } catch (e) { return suCo(e); } }
    const ul = h('ul', {}), tim = h('input', { type: 'search', placeholder: 'Tìm theo mã hoặc tên phương', 'aria-label': 'Tìm theo mã hoặc tên phương' }), NG = { chua: 'Chưa xác minh nguồn', dang: 'Đang đối chiếu nguồn', roi: 'Đã đối chiếu nguồn' };
    const loc = () => { const t = tim.value.trim().toLowerCase(); ul.replaceChildren(...dm.filter((x) => !t || (x.ma + ' ' + x.ten).toLowerCase().includes(t)).map((x) => h('li', { class: 'kh-dm' }, h('b', {}, `${x.ma} · ${x.ten}`), h('span', { class: 'kh-muc-do kh-muc-do--' + x.muc }, x.muc_ten), h('p', {}, `Ảnh ${x.anh}, số gốc ${x.so_goc}. Chủ đề ghi trên ảnh: ${x.chu_de}.`), h('p', {}, x.ghi_chu), h('p', { class: 'ot-nho' }, NG[x.nguon_tt] + (x.nguon_ghi ? ': ' + x.nguon_ghi : ''))))); }; tim.addEventListener('input', loc); loc();
    ve(h('header', { class: 'ot-mo' }, H1('Thư viện nguồn'), h('p', {}, 'Nội bộ giảng viên. Đây là chỉ mục để đối chiếu sách gốc, không phải phác đồ, không dùng để chọn thuốc theo bệnh.')), du.cho ? '' : thanh('danh-muc'), h('section', { class: 'ot-the' }, tim, ul));
  }
  window.addEventListener('hashchange', man); window.addEventListener('popstate', () => { if (!location.hash) man(); });
  vao();
})();
