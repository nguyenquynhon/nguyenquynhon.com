/* Trang Giải Mã Bản Đồ Sức Khỏe: chỉ vẽ giao diện. Máy chủ trả kết quả (/api/thuc-hanh/luu-tam/giai-ma) và không lưu lại;
   chỉ lưu khi người xem đánh dấu đồng ý và bấm lưu. Điều đánh dấu ở phần câu hỏi không gửi đi đâu, chỉ tạm giữ trong sessionStorage
   để tải lại trang không mất. "Đúng với bạn không?" chỉ gửi phần, hành và câu trả lời để cộng vào tổng số. */
(() => {
  const goc = document.querySelector('[data-luu-tam]');
  if (!goc) return;
  const $ = (i) => document.getElementById('lt-' + i), TUOI_NHO_NHAT = 18;
  const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const diu = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';

  /* Hình màu: "3:tên" là hình nổi (hinh3d, Fluent Emoji, giấy phép MIT), còn lại là hình vẽ động tác (hinh) */
  const hinhAnh = (t, c = 64) => `<img src="/assets/img/${t.startsWith('3:') ? `hinh3d/${t.slice(2)}.webp` : `hinh/${t}.svg`}" alt="" width="${c}" height="${c}">`;
  /* Trang sách (Thầy chọn mẫu 1, 30/12/2026): băng tiêu đề màu + hình lớn, ruột giấy ngà; mỗi dòng có hình và tiêu đề đứng trước */
  const bang = (nhan, ten, hinh) => `<header class="lt-to__bang">${nhan ? `<p>${nhan}</p>` : ''}<h2>${ten}</h2>${hinh}</header>`;
  const dong = (h, t, n, lop = '') => `<li${lop ? ` class="${lop}"` : ''}>${hinhAnh(h)}<div><h3>${esc(t)}</h3><p>${n}</p></div></li>`;
  const muc = (h, t) => `<h3 class="lt-to__muc">${hinhAnh(h, 40)}<span>${t}</span></h3>`;
  const ds = (a) => (a || []).map((x) => `<li>${esc(x)}</li>`).join(''), doan = (a) => (a || []).map((x) => `<p>${esc(x)}</p>`).join('');

  /* ---------- Bông sen năm chỉ số: bốn cánh là bốn chỉ số, nhụy vàng ở giữa là Bài học sức khỏe. Một tông hồng sen (Thầy chốt 04/12/2026) ---------- */
  const CANH = 'M0-24C-111-93-90-240-21-264Q0-273 21-264C90-240 111-93 0-24Z';
  const O = [['duongDoi', 'Đường đời', 0, 50, 21.5], ['linhHon', 'Linh hồn', 270, 21.5, 50], ['nhanCach', 'Nhân cách', 90, 78.5, 50], ['suMenh', 'Sứ mệnh', 180, 50, 78.5], ['baiHoc', 'Bài học', 0, 50, 50]];
  const veHoa = () => `<svg viewBox="0 0 600 600" aria-hidden="true"><defs>
    <linearGradient id="lt-g1" x1="0" y1="1" x2="0" y2="0"><stop stop-color="#5E2338"/><stop offset=".55" stop-color="#96455A"/><stop offset="1" stop-color="#C9768A"/></linearGradient>
    <radialGradient id="lt-g2" cx=".42" cy=".36"><stop stop-color="#FFF3CB"/><stop offset=".55" stop-color="#E9C36B"/><stop offset="1" stop-color="#B98429"/></radialGradient>
    <radialGradient id="lt-g3"><stop stop-color="#F3D386" stop-opacity=".5"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient></defs>
    <g class="lt-song" fill="none" stroke="#E3C47F">${[292, 246, 196].map((r, i) => `<circle cx="300" cy="300" r="${r}" opacity="${0.5 - i * 0.12}"/>`).join('')}</g>
    <g class="lt-vach">${Array.from({ length: 60 }, (_, i) => `<path d="M300 ${i % 5 ? 14 : 11}V${i % 5 ? 20 : 26}" transform="rotate(${i * 6} 300 300)" stroke="#E3C47F" stroke-width="${i % 5 ? 1.5 : 3}" stroke-linecap="round"/>`).join('')}</g>
    ${[45, 135, 225, 315].map((g) => `<g transform="translate(300 300) rotate(${g})"><path class="lt-canhsau" d="${CANH}" fill="#3F2A3A" stroke="#C9768A" stroke-opacity=".55" stroke-width="2"/></g>`).join('')}
    ${O.slice(0, 4).map(([ma, , g], i) => `<g transform="translate(300 300) rotate(${g})"><g class="lt-canh" data-canh="${ma}" style="--i:${i}"><path d="${CANH}" fill="url(#lt-g1)" stroke="#F0D79B" stroke-width="2.5"/><path d="M0-60V-122M-22-78Q-34-100-36-122M22-78Q34-100 36-122" fill="none" stroke="#F4C7CF" stroke-opacity=".4" stroke-width="2" stroke-linecap="round"/></g><circle class="lt-hat" style="--i:${i}" cy="-165" r="9" fill="#FFF0BF"/></g>`).join('')}
    <circle class="lt-quang" cx="300" cy="300" r="150" fill="url(#lt-g3)"/><g class="lt-nhuy" data-canh="baiHoc"><circle cx="300" cy="300" r="82" fill="url(#lt-g2)" stroke="#FFF0BF" stroke-width="3"/><circle cx="300" cy="300" r="71" fill="none" stroke="#7A5314" stroke-opacity=".5" stroke-width="2" stroke-dasharray="1 9" stroke-linecap="round"/></g></svg>`;
  $('cham').addEventListener('click', (e) => { e.preventDefault(); $('f').scrollIntoView({ behavior: diu, block: 'start' }); $('ten').focus({ preventScroll: true }); });

  /* ---------- Hình người ngồi thiền: chấm sáng là vùng nên lưu tâm ---------- */
  const DIEM = { // hành: [[nhãn, bên, y của nhãn, [các chấm x, y]]]
    'Mộc': [['Mắt', 1, 52, [[172, 60], [188, 60]]], ['Vai gáy', 0, 104, [[134, 120], [226, 120]]], ['Gan mật', 0, 190, [[160, 180]]]],
    'Hỏa': [['Giấc ngủ', 1, 42, [[180, 40]]], ['Tim mạch', 1, 142, [[188, 146]]]],
    'Thổ': [['Miệng', 1, 78, [[180, 76]]], ['Dạ dày', 1, 186, [[190, 184]]], ['Tiêu hóa', 0, 214, [[178, 212]]]],
    'Kim': [['Mũi họng', 1, 72, [[180, 70], [180, 94]]], ['Phổi', 0, 140, [[158, 142], [202, 142]]], ['Đại tràng', 1, 216, [[180, 216]]]],
    'Thủy': [['Tai', 1, 60, [[152, 64], [208, 64]]], ['Thận, lưng', 0, 190, [[160, 196], [200, 196]]], ['Gối', 1, 262, [[98, 284], [262, 284]]]]
  };
  const veNguoi = (h) => `<svg class="lt-nguoi" viewBox="0 0 360 336" role="img" aria-label="Vùng nên lưu tâm: ${DIEM[h].map((x) => x[0]).join(', ')}"><circle cx="180" cy="168" r="150" class="lt-nguoi__vong"/><circle cx="180" cy="168" r="122" class="lt-nguoi__vong"/>
    <g class="lt-nguoi__than"><path d="M166 84Q168 104 160 108Q130 112 120 132Q106 172 92 212Q80 250 66 272L92 284Q116 254 132 222L142 178Q146 214 138 246L222 246Q214 214 218 178L228 222Q244 254 268 284L294 272Q280 250 268 212Q254 172 240 132Q230 112 200 108Q192 104 194 84Z"/><path d="M138 240Q70 256 50 286Q44 308 84 308Q132 308 180 296Q228 308 276 308Q316 308 310 286Q290 256 222 240Z"/><ellipse cx="180" cy="58" rx="28" ry="34"/><circle cx="180" cy="21" r="9"/></g>
    ${DIEM[h].map(([t, ben, y, c]) => { const x = ben ? 266 : 94, d = c.reduce((a, b) => (Math.abs(a[0] - x) < Math.abs(b[0] - x) ? a : b)); return `<path class="lt-nguoi__day" d="M${d[0]} ${d[1]}L${x} ${y - 5}"/>${c.map((k) => `<circle class="lt-nguoi__toa" cx="${k[0]}" cy="${k[1]}" r="17"/><circle class="lt-nguoi__cham" cx="${k[0]}" cy="${k[1]}" r="6"/>`).join('')}<text x="${ben ? x + 5 : x - 5}" y="${y}" text-anchor="${ben ? 'start' : 'end'}">${t}</text>`; }).join('')}</svg>`;

  /* ---------- Tra cứu ---------- */
  let cuoi = null, khach = null;
  const g = (i) => $(i).value.trim();
  const doc = () => ({ ten: g('ten'), phapDanh: g('phap'), d: +g('d'), m: +g('m'), y: +g('y'), gioi: goc.querySelector('[name=gioi]:checked')?.value });
  const homNay = () => { const n = new Date(); return { d: n.getDate(), m: n.getMonth() + 1, y: n.getFullYear() }; };
  const kiem = (v) => {
    if (!v.ten) return ['ten', 'Xin ghi họ và tên.'];
    const t = new Date(v.y, v.m - 1, v.d), n = homNay();
    if (!(v.y >= 1900 && t.getFullYear() === v.y && t.getMonth() === v.m - 1 && t.getDate() === v.d) || t > new Date()) return ['d', 'Ngày sinh chưa đúng. Xin ghi đủ ngày, tháng và năm có bốn chữ số.'];
    if (!v.gioi) return ['nu', 'Xin chọn giới tính.'];
    if (n.y - v.y - (n.m < v.m || (n.m === v.m && n.d < v.d) ? 1 : 0) < TUOI_NHO_NHAT) return ['y', `Trang chỉ dành cho người từ ${TUOI_NHO_NHAT} tuổi. Trẻ có dấu hiệu lạ thì nên đưa đi khám nhi.`];
    return null;
  };
  /* ---------- Kết quả ---------- */
  let kq = null, chon = '', tuChon = false, namXem = 0, dauNam = {}, gopY = {};  // dauNam: điều đã đánh dấu của từng năm
  const TANG = {
    tienThien: ['Sức khỏe tiên thiên', 'Bài học từ quá khứ', 'Vốn liếng bạn mang theo từ ngày sinh ra.', 'Bạn đã từng gặp điều nào?'],
    hauThien: ['Sức khỏe hậu thiên', 'Cách sống tạo nên', 'Phần đổi thay theo ăn, ngủ, làm việc và cảm xúc mỗi ngày.', 'Gần đây bạn có gặp không?']
  };
  // "Đúng với bạn không?": ba mức, chỉ cộng vào tổng số ẩn danh
  const MUC_DUNG = [['dung', 'Đúng với tôi'], ['mot-phan', 'Đúng một phần'], ['chua', 'Chưa đúng']];
  const hoiDung = (phan, hanh) => { const k = phan === 'namNay' ? phan + namXem : phan;
    return `<div class="lt-dung" role="group" aria-label="Phần này đúng với bạn không?" data-phan="${phan}" data-hanh="${hanh}" data-khoa="${k}"><p><b>Phần này đúng với bạn không?</b></p><div>${MUC_DUNG.map(([m, t]) => `<button type="button" data-muc="${m}" aria-pressed="${gopY[k] === m}">${t}</button>`).join('')}</div><p class="lt-to__nho" role="status">${gopY[k] ? CAM_ON : 'Web chỉ đếm số lượt bấm, không ghi tên bạn.'}</p></div>`; };
  const CAM_ON = 'Cảm ơn bạn. Câu trả lời giúp lời giải mã sát với mọi người hơn.';
  const tich = (tang, a) => (a || []).map((q) => `<label class="lt-tich"><input type="checkbox" data-tang="${tang}"><span>${esc(q)}</span></label>`).join('');
  const giai = (ma, dua = false) => {
    const o = kq.nam5[ma], n = o.noi, ten = ma === 'baiHoc' ? 'Bài học sức khỏe' : O.find((x) => x[0] === ma)[1];
    $('hoa').querySelectorAll('[role=tab]').forEach((b) => { const c = b.dataset.ma === ma; b.setAttribute('aria-selected', c); b.tabIndex = c ? 0 : -1; if (c && dua) b.focus({ preventScroll: true }); });
    $('hoa').querySelectorAll('[data-canh]').forEach((c) => c.classList.toggle('la-chon', c.dataset.canh === ma));
    $('giai').setAttribute('aria-labelledby', 'lt-tab-' + ma);
    $('giai').innerHTML = `<p class="lt-giai__ten"><b>${o.so}</b><span>${ten}<small>hành ${o.hanh || 'chưa rõ'}</small></span></p><div class="lt-giai__ruot">${n ? `<h3>${esc(n.tieuDe)}</h3><p class="lt-giai__tom">${esc(n.tomTat)}</p>${doan(n.chiTiet)}<div class="lt-giai__sk">${hinhAnh('3:tim2', 44)}<p><b>Về sức khỏe.</b> ${esc(n.sucKhoe)}</p></div>` : '<p>Tên này chưa đủ chữ để tính chỉ số.</p>'}</div>`;
  };
  const HINH_PHAN = { 'Gan mật': '3:gan', 'Gân cơ, cổ vai gáy': '3:taytren', 'Mắt và đầu': '3:mat', 'Tim mạch': '3:tim', 'Giấc ngủ': '3:trang', 'Tinh thần': '3:sen', 'Dạ dày': 'bung', 'Ruột và ăn uống': '3:salad', 'Cơ bắp và cân nặng': '3:taytren', 'Phổi, mũi họng': '3:phoi', 'Da': '3:nuoc', 'Đại tràng': 'xoa-bung', 'Thận, tiết niệu': '3:nuocly', 'Xương khớp, lưng gối': '3:xuong', 'Tai và sức bền': '3:tai' };
  const HINH_HANH = { 'Mộc': '3:gan', 'Hỏa': '3:tim', 'Thổ': 'bung', 'Kim': '3:phoi', 'Thủy': '3:nuoc' };
  const veTang = (ma, h) => {
    const n = kq[ma], t = TANG[ma];
    $(ma).innerHTML = `<div class="khung"><article class="lt-to lt-to--${ma}">${bang(t[1], t[0], hinhAnh(ma === 'tienThien' ? '3:cay' : '3:nang', 120))}<div class="lt-to__ruot">
      <p class="lt-to__y">${t[2]}</p><div class="lt-tg__luoi"><div class="lt-tg__hinh">${veNguoi(h)}<p>Hành <b>${h}</b>: ${kq.hanh[h].tang}</p></div>
      <div><div class="lt-to__vung"><b>${kq.hanh[h].vung}</b>${esc(n.baiHoc)}</div><ul class="lt-ds">${n.phan.map((x) => dong(HINH_PHAN[x.ten] || HINH_HANH[h], x.ten, esc(x.noi))).join('')}</ul></div></div>
      <div class="lt-hoihan"><div>${muc('3:but', t[3])}<p>Chạm vào điều đúng với bạn.</p>${tich(ma, n.hoi)}</div><div class="lt-kham">${muc('3:kham', 'Nên đi khám khi có')}<p>Chạm vào nếu bạn đang gặp.</p>${tich('kham', n.kham)}</div></div>${hoiDung(ma, h)}</div></article></div>`;
  };
  // Tháng 12 cho xem thêm năm kế tiếp
  const veNam = (k, sau = false) => {
    const nam = k.nam[sau ? 1 : 0], n = nam.noi; namXem = nam.y;
    $('namNay').innerHTML = `<div class="khung">${k.nam[1] ? `<div class="lt-nam__chon">${k.nam.map(({ y }) => `<button type="button" data-nam="${y}" aria-pressed="${y === nam.y}">Năm ${y}</button>`).join('')}</div>` : ''}<article class="lt-to lt-to--nam">${bang(`Hiện tại, bạn ${k.tuoi} tuổi`, `Sức khỏe lưu niên ${nam.y}`, `<span class="lt-nam__so" aria-hidden="true">${nam.so}</span>`)}<div class="lt-to__ruot">
      <div class="lt-to__vung"><b>${esc(n.tieuDe)}</b>Năm ${nam.y} với bạn là năm số ${nam.so}, hành ${nam.hanh}. ${esc(n.tomTat)}</div>
      <div class="lt-nam__luoi"><div>${muc('3:chuong', `Năm ${nam.y} nên chú ý`)}<ol class="lt-so-ds">${ds(n.chuY)}</ol></div><div>${muc('3:but', 'Bạn thấy mình có')}${tich('namNay', n.hoi)}</div></div>
      <div class="lt-nam__luoi lt-nam__tuoi"><div>${muc('3:kim', 'Theo tuổi của bạn')}<p>Sách Tố Vấn viết về tuổi này: ${k.moc[1]}. Nên để ý ${k.moc[2]}.</p>${k.mocToi ? `<p>Mốc kế tiếp là ${k.mocToi.tuoi} tuổi, năm ${k.mocToi.nam}: chuẩn bị trước cho ${k.mocToi.y}.</p>` : ''}</div>
      <div>${muc('3:kham', 'Nên hỏi bác sĩ về sàng lọc')}<ul class="lt-sl">${['Đo huyết áp', ...k.sangLoc].map((x) => `<li>${x}</li>`).join('')}</ul><p>Mục này chỉ dựa vào tuổi và giới tính, không dựa vào con số.</p></div></div>${hoiDung('namNay', nam.hanh)}</div></article></div>`;
    $('namNay').querySelectorAll('input[data-tang]').forEach((x, i) => { x.checked = !!(dauNam[nam.y] || [])[i]; });
  };
  // Đánh giá cuối: gom những điều đã đánh dấu, tính trên máy người xem, không gửi đi đâu
  const danhDau = () => [...goc.querySelectorAll('input[data-tang]')];
  const danhGia = () => {
    const tat = danhDau(), co = tat.filter((x) => x.checked), kham = co.filter((x) => x.dataset.tang === 'kham'), hoi = co.filter((x) => x.dataset.tang !== 'kham');
    const nhom = [['tienThien', 'Tiên thiên'], ['hauThien', 'Hậu thiên'], ['namNay', `Năm ${namXem}`]], D = kq.danhGia, [tt, ht] = kq.tang.map((t) => t.hanh);
    const dem = (m) => hoi.filter((x) => x.dataset.tang === m).length, liet = (a) => `<ul>${a.map((x) => `<li>${x.nextElementSibling.innerHTML}</li>`).join('')}</ul>`;
    const nhat = tt === ht ? '' : [[tt, dem('tienThien')], [ht, dem('hauThien')]].find((x) => hoi.length > 1 && x[1] > hoi.length / 2);
    $('danhGia').innerHTML = `<article class="lt-to lt-to--dg">${bang('Từ những điều bạn đánh dấu', 'Đánh giá của bạn', hinhAnh('3:sach', 120))}<div class="lt-to__ruot">${kham.length ? `<div class="lt-kham">${muc('3:bvien', 'Việc cần làm trước')}<p>${esc(D.dauHieuKham)}</p>${liet(kham)}${kham.some((x) => /115|cấp cứu/.test(x.nextElementSibling.textContent)) ? '<div class="lt-bao"><a href="tel:115">Gọi 115</a></div>' : ''}</div>` : ''}
      <div class="lt-dg">${nhom.map(([m, t]) => { const a = tat.filter((x) => x.dataset.tang === m), c = dem(m); return `<div><b>${t}</b><span class="lt-dg__cot" aria-hidden="true">${a.map((_, i) => `<i${i < c ? ' class="co"' : ''}></i>`).join('')}</span><span>${c} trên ${a.length}</span></div>`; }).join('')}</div>
      ${hoi.length ? `${muc('3:but', 'Bạn đã đánh dấu')}${liet(hoi)}` : ''}<p class="lt-dg__loi">${hinhAnh('3:trai', 48)}<span>${[D[!co.length ? 'khong' : co.length < 4 ? 'it' : 'nhieu'], tt === ht ? D.trungVung : nhat ? D.noiBat[nhat[0]] : ''].filter(Boolean).map(esc).join('<br>')}</span></p>
      <p class="lt-to__nho">Danh sách này chỉ nằm trên máy của bạn, không gửi đi đâu.</p></div></article>`;
  };
  // Dấu hiệu cần khám: nhắc ngay dưới dòng vừa chạm; dấu hiệu nguy cấp có nút gọi 115
  const baoKham = (o) => {
    const l = o.closest('label'), cu = l.nextElementSibling;
    if (cu && cu.classList.contains('lt-bao')) cu.remove();
    if (!o.checked) return;
    const gap = /115|cấp cứu/.test(l.textContent);
    l.insertAdjacentHTML('afterend', `<div class="lt-bao" role="alert"><p>${gap ? 'Nếu đang xảy ra, xin gọi 115 ngay, đừng chờ.' : 'Xin sắp xếp đi khám sớm, đừng chờ.'}</p>${gap ? '<a href="tel:115">Gọi 115</a>' : ''}</div>`);
  };
  // Mở sẵn vùng được đánh dấu nhiều nhất, trừ khi người xem đã tự chọn vùng khác
  const theoDau = () => {
    if (tuChon) return;
    const [tt, ht] = kq.tang.map((t) => t.hanh), dem = (m) => goc.querySelectorAll(`input[data-tang=${m}]:checked`).length, moi = dem('tienThien') > dem('hauThien') ? tt : ht;
    if (moi !== chon) { chon = moi; veGoiY(); veTom(); }
  };
  // Mỗi mục một màu, một cách trình bày: mâm món ăn, đường tập, sóng thở, lời nhắn, thẻ nhắc, bầu trời một ngày (CSS .lt-gy--…)
  const MUC = [['anUong', 'Ăn uống', '3:noi'], ['baiTap', 'Bài tập', 'vung-tay'], ['hitTho', 'Hít thở', '3:gio'], ['tamTri', 'Tâm trí', '3:thien'], ['loiSong', 'Lối sống', '3:dongho']];
  const tach = (x, t) => { const y = x.startsWith(t + ':') ? x.slice(t.length + 1).trim() : x; return esc(y.replace(/\p{L}/u, (c) => c.toUpperCase())); };  // tiêu đề đã nêu thì không lặp lại trong lời
  const troi = (a) => `<ol class="lt-troi lt-troi--${a.length}">${a.map(([t, n]) => { const i = t.indexOf(', '); return `<li><i aria-hidden="true"></i><b>${esc(i < 0 ? t : t.slice(0, i))}${i < 0 ? '' : `<small>${esc(t.slice(i + 2))}</small>`}</b><span>${esc(n)}</span></li>`; }).join('')}</ol>`;
  const veGoiY = () => {
    $('gyvung').innerHTML = kq.vung.map((h) => `<button type="button" data-h="${h}" aria-pressed="${h === chon}">${hinhAnh(HINH_HANH[h], 44)}<span>${kq.hanh[h].vung}<small>${kq.tang.filter((t) => t.hanh === h).map((t) => t.ten).join(', ')}</small></span></button>`).join('');
    const the = (m, t, a, ruot, luu, mo) => `<details class="lt-to lt-gy--${m}"${mo ? ' open' : ''}><summary class="lt-to__bang"><b>${t}</b>${hinhAnh(a, 96)}</summary><div class="lt-to__ruot">${ruot}${luu ? `<div class="lt-gy__luu">${hinhAnh('3:canhbao', 40)}<p><b>Lưu ý.</b> ${esc(luu)}</p></div>` : ''}</div></details>`;
    const L = kq.lichNgay;
    $('gy').innerHTML = MUC.map(([m, t, a], i) => {
      const g = kq.goiY[chon][m], d = g.thucDon, v = [...g.lam, ...(g.boSung || [])];
      const ruot = g.dau ? `<ul class="lt-ds">${v.map((x, j) => dong(g.dau[j][0], g.dau[j][1], tach(x, g.dau[j][1]), g.dau[j][1] === 'Nên bớt' ? 'lt-bot' : g.dau[j][1].startsWith('Huyệt') ? 'lt-rong' : '')).join('')}</ul>` : `<ol class="lt-so-ds">${ds(v)}</ol>`;
      return the(m, t, a, `${g.ten ? `<h3 class="lt-gy__ten">${esc(g.ten)}</h3>` : ''}${ruot}${d ? `<h3 class="lt-gy__ten">Một ngày ăn thử</h3>${troi([['Sáng', d.sang], ['Trưa', d.trua], ['Chiều', d.chieu]])}` : ''}`, g.luuY, !i);
    }).join('') + (L ? the('nepSong', 'Nếp sống một ngày', '3:nui', troi(L.viec.map((x) => [x.gio, x.viec])), L.luuY) : '');
  };
  /* ---------- Tóm tắt ở đầu kết quả và ảnh để lưu ---------- */
  const BA = [['Từ ngày sinh', 'tiên thiên'], ['Từ cách sống', 'hậu thiên'], ['Bài học sức khỏe', '']];
  const baVung = () => kq.tang.map((t, i) => ({ h: t.hanh, ten: BA[i][0], phu: BA[i][1], vung: kq.hanh[t.hanh].vung }));
  const veTom = () => {
    const kham = goc.querySelector('input[data-tang=kham]:checked'), trung = kq.vung.length < 3;
    $('tom').innerHTML = `<article class="lt-to lt-tom">${bang('Xem nhanh', 'Ba vùng của bạn', hinhAnh('3:sen', 110))}<div class="lt-to__ruot"><ul class="lt-ds">${baVung().map((x) => `<li>${hinhAnh(HINH_HANH[x.h])}<div><p>${x.ten}${x.phu ? ` <small>(${x.phu})</small>` : ''}</p><h3>${x.vung}</h3></div></li>`).join('')}</ul>
      ${trung ? '<p class="lt-to__nho">Có vùng được nhắc nhiều lần: đó là nơi nên để tâm trước, không có nghĩa là bệnh nặng hơn.</p>' : ''}
      <div class="lt-tom__viec">${hinhAnh(kham ? '3:kham' : '3:nang', 52)}<p><b>Một việc nên làm hôm nay</b>${kham ? 'Sắp xếp đi khám, vì bạn đã đánh dấu điều nên đi khám. Nếu đang nguy cấp, xin gọi <a href="tel:115">115</a>.' : esc(kq.viec[chon]) + '.'}</p></div>
      <div class="lt-tom__nut"><button type="button" class="nut" data-anh>Lưu ảnh bản đồ</button><a href="#lt-gytieu">Xem gợi ý đầy đủ</a></div></div></article>`;
  };
  const taiAnh = (src) => new Promise((ok) => { const a = new Image(); a.onload = () => ok(a); a.onerror = () => ok(null); a.src = src; });
  // Ảnh 1080 × 1440 vẽ trên máy người xem. Không ghi ngày sinh, con số hay điều đã đánh dấu.
  const veAnh = async (coTen) => {
    const W = 1080, H = 1440, c = document.createElement('canvas'), x = c.getContext('2d'), s = getComputedStyle(goc), nghiem = s.getPropertyValue('--nghiem'), sans = getComputedStyle(document.body).fontFamily; c.width = W; c.height = H;
    const chuTo = (n) => `400 ${n}px ${nghiem}`, chuThuong = (n, d = 500) => `${d} ${n}px ${sans}`, ba = baVung();
    const [vong, ...hinh] = await Promise.all([taiAnh('/assets/img/giai-ma/vong-nam-so.webp'), ...ba.map((v) => taiAnh(`/assets/img/hinh3d/${(v.h === 'Thổ' ? '3:noi' : HINH_HANH[v.h]).slice(2)}.webp`)), ...[chuTo(60), chuThuong(34), chuThuong(34, 700)].map((f) => document.fonts.load(f, 'Bản đồ sức khỏe').catch(() => {}))]);
    const viet = (t, y, font, mau, rong = W - 140, giua = W / 2, can = 'center', cach = 1.3) => {  // tự xuống dòng, trả về y của dòng kế
      x.font = font; x.fillStyle = mau; x.textAlign = can; const co = +font.match(/(\d+)px/)[1]; let d = '';
      for (const w of t.split(' ')) { if (d && x.measureText(d + ' ' + w).width > rong) { x.fillText(d, giua, y); y += co * cach; d = w; } else d = d ? d + ' ' + w : w; }
      x.fillText(d, giua, y); return y + co * cach;
    };
    const o = (a, b, w, h, r, mau, vien) => { x.beginPath(); x.roundRect(a, b, w, h, r); x.fillStyle = mau; x.fill(); if (vien) { x.strokeStyle = vien; x.lineWidth = 4; x.stroke(); } };
    const nen = x.createRadialGradient(W / 2, 330, 60, W / 2, 500, 1000); nen.addColorStop(0, '#1D7A4E'); nen.addColorStop(0.5, '#07402D'); nen.addColorStop(1, '#021A14'); x.fillStyle = nen; x.fillRect(0, 0, W, H);
    x.strokeStyle = '#E3B65B'; x.lineWidth = 4; x.strokeRect(28, 28, W - 56, H - 56);
    x.textBaseline = 'alphabetic';
    viet('GIẢI MÃ BẢN ĐỒ SỨC KHỎE', 112, chuTo(54), '#F3D386');
    viet('Góc nhìn văn hóa · tâm linh', 164, chuThuong(30), '#F4E9CC');
    if (vong) x.drawImage(vong, W / 2 - 181, 184, 362, 300);
    let y = 540; const ten = cuoi.ten.trim();
    if (coTen) { let n = 46; x.font = chuTo(n); while (n > 26 && x.measureText(ten).width > W - 160) x.font = chuTo(--n); viet(ten, y, chuTo(n), '#FFF0C4', 9999); } else viet('Ba vùng nên lưu tâm của tôi', y, chuTo(46), '#FFF0C4');
    y = 568;
    ba.forEach((v, i) => { o(70, y, W - 140, 152, 30, '#FBF4DF', '#E3B65B'); if (hinh[i]) x.drawImage(hinh[i], 100, y + 24, 104, 104);
      viet(v.ten + (v.phu ? ` (${v.phu})` : ''), y + 56, chuThuong(30, 600), '#5D5642', 740, 236, 'left');
      let n = 44; x.font = chuTo(n); while (n > 28 && x.measureText(v.vung).width > 750) x.font = chuTo(--n); viet(v.vung, y + 110, chuTo(n), '#14493A', 9999, 236, 'left'); y += 170; });
    x.font = chuThuong(34, 600); const haiDong = x.measureText(kq.viec[chon] + '.').width > W - 220, cao = haiDong ? 190 : 146; y += 4 + (haiDong ? 0 : 20);
    o(70, y, W - 140, cao, 30, '#F3D386');
    viet('Một việc nên làm hôm nay', y + 58, chuTo(36), '#5A3510');
    viet(kq.viec[chon] + '.', y + 110, chuThuong(34, 600), '#2B2A20', W - 220);
    viet('Lời nhắc để tự quan sát, không thay thế khám và điều trị y khoa.', 1326, chuThuong(27), '#F4E9CC');
    viet('nguyenquynhon.com', 1376, chuThuong(30, 700), '#F3D386');
    return new Promise((ok, hong) => c.toBlob((b) => (b ? ok(b) : hong(new Error('anh'))), 'image/png'));
  };
  let tep = null, lanAnh = 0;
  const moAnh = async () => {
    const lan = ++lanAnh, b = await veAnh($('anhten').checked); if (lan !== lanAnh) return;
    if (tep) URL.revokeObjectURL($('anh').src);
    tep = new File([b], 'ban-do-suc-khoe.png', { type: 'image/png' }); $('anh').src = $('anhluu').href = URL.createObjectURL(tep);
    $('anhgui').hidden = !(navigator.canShare && navigator.canShare({ files: [tep] })); if (!$('hopanh').open) $('hopanh').showModal();
  };
  $('tom').addEventListener('click', (e) => {
    const b = e.target.closest('[data-anh]'); if (!b) return;
    b.disabled = true; b.textContent = 'Đang vẽ ảnh…'; moAnh().then(() => { b.textContent = 'Lưu ảnh bản đồ'; }, () => { b.textContent = 'Chưa vẽ được, bấm lại'; }).finally(() => { b.disabled = false; });
  });
  $('anhten').addEventListener('change', () => moAnh().catch(() => {}));
  $('anhdong').addEventListener('click', () => $('hopanh').close());
  $('anhgui').addEventListener('click', () => navigator.share({ files: [tep] }).catch(() => {}));

  /* ---------- Tạm giữ trên máy để tải lại trang không mất (sessionStorage: đóng thẻ là hết) ---------- */
  const KHO = 'lt-tam', dauRieng = () => danhDau().filter((x) => x.dataset.tang !== 'namNay');
  const giu = () => { if (!cuoi || $('kq').hidden) return; try { sessionStorage.setItem(KHO, JSON.stringify({ v: cuoi, dau: dauRieng().map((x) => x.checked), dauNam, namXem, gopY, chon, tuChon, cuon: scrollY })); } catch { /* trình duyệt chặn thì thôi */ } };
  const boGiu = () => { try { sessionStorage.removeItem(KHO); } catch { /* như trên */ } };
  const moLai = async () => {
    let t = null; try { t = JSON.parse(sessionStorage.getItem(KHO)); } catch { /* như trên */ }
    if (!t || !t.v || kiem(t.v)) return;
    dien(t.v); await hien(t.v, false, t);
    if (performance.getEntriesByType('navigation')[0]?.type !== 'navigate') scrollTo({ top: t.cuon || 0, behavior: 'instant' });
  };
  addEventListener('pagehide', giu);
  let luot = 0;
  const hien = async (v, cuon = true, cu = null) => {
    const lan = ++luot, k = await goi('luu-tam/giai-ma', { ten: v.ten, phapDanh: v.phapDanh, d: v.d, m: v.m, y: v.y, gioi: v.gioi });
    if (lan !== luot) return;  // đã bấm giải mã người khác trong lúc chờ
    kq = k; cuoi = v; dauNam = cu?.dauNam || {}; gopY = cu?.gopY || {}; tuChon = false;
    $('kq').hidden = false; $('tieu').textContent = `Bản đồ sức khỏe của ${v.ten}`;
    $('hoa').innerHTML = `${veHoa()}<div role="tablist" aria-label="Năm chỉ số">${O.map(([ma, t, , x, y], i) => `<button type="button" role="tab" id="lt-tab-${ma}" aria-controls="lt-giai" data-ma="${ma}" class="lt-so${ma === 'baiHoc' ? ' lt-so--giua' : ''}" style="left:${x}%;top:${y}%;--i:${i}"><b>${k.nam5[ma].so || '–'}</b><span>${t}</span></button>`).join('')}</div>`;
    $('hoa').classList.remove('no'); void $('hoa').offsetWidth; $('hoa').classList.add('no');
    giai('baiHoc'); veTang('tienThien', k.tang[0].hanh); veTang('hauThien', k.tang[1].hanh); veNam(k, !!cu && k.nam[1]?.y === cu.namXem);
    if (cu) dauRieng().forEach((x, i) => { x.checked = !!cu.dau[i]; if (x.checked && x.dataset.tang === 'kham') baoKham(x); });
    danhGia(); chon = k.tang[1].hanh; if (cu?.tuChon && k.vung.includes(cu.chon)) { chon = cu.chon; tuChon = true; }
    veGoiY(); theoDau(); veTom(); veLuu(); giu();
    if (cuon) { $('tieu').focus({ preventScroll: true }); $('kq').scrollIntoView({ behavior: diu }); }
  };
  $('hoa').addEventListener('click', (e) => { const b = e.target.closest('[role=tab]'); if (b) giai(b.dataset.ma); });
  $('hoa').addEventListener('keydown', (e) => {
    const b = e.target.closest('[role=tab]'), d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (b && d) { e.preventDefault(); giai(O[(O.findIndex((x) => x[0] === b.dataset.ma) + d + 5) % 5][0], true); }
  });
  $('gyvung').addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) { chon = b.dataset.h; tuChon = true; veGoiY(); veTom(); giu(); $('gyvung').querySelector('[aria-pressed=true]').focus({ preventScroll: true }); } });
  $('namNay').addEventListener('click', (e) => { const b = e.target.closest('[data-nam]'); if (b) { veNam(kq, +b.dataset.nam !== kq.nam[0].y); danhGia(); giu(); $('namNay').querySelector('[data-nam][aria-pressed=true]').focus({ preventScroll: true }); } });
  $('kq').addEventListener('click', (e) => {
    const b = e.target.closest('.lt-dung [data-muc]'); if (!b) return;
    const o = b.closest('.lt-dung'), { phan, hanh, khoa } = o.dataset, cu = gopY[khoa], muc = b.dataset.muc, loi = o.querySelector('[role=status]'), nut = [...o.querySelectorAll('button')]; if (cu === muc) return;
    const to = (m) => nut.forEach((n) => n.setAttribute('aria-pressed', n.dataset.muc === m));
    to(muc); nut.forEach((n) => { n.disabled = true; });
    goi('luu-tam/gop-y', { phan, hanh, muc, cu }).then(() => { gopY[khoa] = muc; loi.textContent = CAM_ON; giu(); }, () => { to(cu); loi.textContent = 'Chưa gửi được, xin bấm lại.'; }).finally(() => { nut.forEach((n) => { n.disabled = false; }); });
  });
  $('kq').addEventListener('change', (e) => {
    const t = e.target.dataset.tang; if (!t) return;
    if (t === 'namNay') dauNam[namXem] = [...$('namNay').querySelectorAll('input[data-tang]')].map((x) => x.checked);
    if (t === 'kham') baoKham(e.target);
    danhGia(); theoDau(); veTom(); giu();
  });
  $('f').addEventListener('submit', (e) => {
    e.preventDefault(); const v = doc(), l = kiem(v); $('loi').textContent = l ? l[1] : '';
    if (l) { $('kq').hidden = true; $(l[0]).focus(); return; }
    const nut = $('f').querySelector('.lt-xem'), chu = nut.querySelector('b'), cu = chu.textContent; nut.disabled = true; chu.textContent = 'Đang giải mã…';
    hien(v).catch((x) => { $('kq').hidden = true; $('loi').textContent = x.message; }).finally(() => { nut.disabled = false; chu.textContent = cu; });
  });
  const dien = (v) => { for (const [i, x] of Object.entries({ ten: v.ten, phap: v.phapDanh, d: v.d, m: v.m, y: v.y })) $(i).value = x; $(v.gioi).checked = true; };
  $('lai').addEventListener('click', () => { $('f').reset(); $('kq').hidden = true; cuoi = null; luot++; boGiu(); $('f').scrollIntoView({ behavior: diu, block: 'center' }); $('ten').focus({ preventScroll: true }); });

  /* ---------- Tài khoản: chung với Thực hành và Đặt lịch (cookie 60 ngày) ---------- */
  const goi = (duong, than) => fetch('/api/thuc-hanh/' + duong, { method: than ? 'POST' : 'GET', credentials: 'same-origin', cache: 'no-store', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: than ? JSON.stringify(than) : undefined })
    .then(async (r) => { const d = await r.json().catch(() => null); if (r.ok && d) return d; const e = new Error((d && d.loi) || 'Mạng đang chập chờn, xin thử lại.'); e.tt = r.status; throw e; });
  const tenTK = (v) => (v.includes('@') ? v.trim() : v.replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0'));
  const cung = (a, b) => ['ten', 'phapDanh', 'd', 'm', 'y', 'gioi'].every((k) => (a[k] || '') === (b[k] || ''));
  const chao = $('chao'), da = $('da'), chua = $('chua');
  const gan = (o, s, fn) => { const b = o.querySelector(s); if (b) b.addEventListener('click', () => fn(b)); };
  const ra = () => goi('dang-xuat', {}).then(() => location.reload()).catch((e) => { chao.querySelector('[role=alert]').textContent = e.message; });
  const veChao = () => {
    chao.hidden = false;
    if (khach.dang_nhap) {
      chao.innerHTML = `<p>${khach.ho_so ? `Chào <b>${esc(khach.ho_so.ten)}</b>, bảng của bạn đã mở sẵn ở dưới.` : 'Bạn đang đăng nhập.'} <button type="button" class="dl-lk" data-ra>Đăng xuất</button></p><p class="dl-tk__bao" role="alert"></p>`;
      gan(chao, '[data-ra]', ra); return;
    }
    chao.innerHTML = `<details><summary>Đã lưu bảng lần trước? Đăng nhập để mở lại</summary><form novalidate><label class="dl-o"><span class="dl-o__nhan">Số điện thoại</span><input name="tk" autocomplete="username" inputmode="tel" maxlength="80"></label>
      <label class="dl-o"><span class="dl-o__nhan">Mật khẩu</span><input name="mk" type="password" autocomplete="current-password" maxlength="200"></label><button class="nut">Đăng nhập</button><p class="dl-tk__bao" role="alert"></p>
      <p>Quên mật khẩu thì <a href="/thuc-hanh/so-tay/#tai-khoan">đặt lại bằng mã khôi phục</a>.</p></form></details>`;
    const f = chao.querySelector('form');
    f.addEventListener('submit', (e) => {
      e.preventDefault(); const bao = f.querySelector('[role=alert]'), nut = f.querySelector('button');
      if (!f.tk.value.trim() || !f.mk.value) { bao.textContent = 'Xin ghi số điện thoại và mật khẩu.'; return; }
      nut.disabled = true; bao.textContent = '';
      goi('dang-nhap', { ten_dang_nhap: tenTK(f.tk.value), mat_khau: f.mk.value }).then(() => taiKhach(true)).catch((x) => { bao.textContent = x.message; nut.disabled = false; });
    });
  };
  function veLuu() {
    if (!cuoi || !khach) return;  // máy chủ chưa trả lời: không hiện phần lưu
    $('luu').hidden = false;
    const co = !!(khach.ho_so && cung(khach.ho_so, cuoi));
    da.hidden = !co; chua.hidden = co;
    $('mkhop').hidden = khach.dang_nhap;
    $('nutluu').textContent = khach.ho_so ? 'Lưu bảng này thay bảng cũ' : 'Lưu bảng của tôi';
    if (!co && khach.dang_nhap && !$('sdt').value) $('sdt').value = khach.ho_so ? khach.ho_so.sdt : /^0\d{9}$/.test(khach.ten_dang_nhap) ? khach.ten_dang_nhap : '';
    if (co) $('daghi').textContent = `Số điện thoại ${khach.ho_so.sdt}. ${khach.lien_he ? 'Bạn đã đồng ý để Thầy Nhơn liên hệ tư vấn.' : 'Bạn chưa chọn nhận tư vấn.'}`;
  }
  const taiKhach = (cuon = false) => goi('luu-tam/ho-so').then((d) => {
    khach = d; veChao();
    if (d.ho_so && (cuon || !cuoi)) { dien(d.ho_so); return hien(d.ho_so, cuon).catch((x) => { $('loi').textContent = x.message; }); } else veLuu();
  });
  $('fl').addEventListener('submit', async (e) => {
    e.preventDefault(); const bao = $('loiluu'), nut = $('nutluu'), sdt = tenTK(g('sdt')), mk = $('mk').value;
    const l = !/^0\d{9}$/.test(sdt) ? 'Số điện thoại chưa đúng, cần đủ 10 số.' : !khach.dang_nhap && mk.length < 8 ? 'Mật khẩu cần ít nhất 8 ký tự.' : !$('dy1').checked ? 'Cần đánh dấu đồng ý thì web mới được lưu.' : '';
    bao.textContent = l; if (l) return;
    nut.disabled = true;
    try {
      if (!khach.dang_nhap) {
        const tk = { ten_dang_nhap: sdt, mat_khau: mk };
        try { const r = await goi('dang-ky', { ...tk, ten_hien_thi: cuoi.ten, dong_y: true }); $('ma').textContent = r.ma_khoi_phuc; $('mahop').hidden = false; }
        catch (x) {
          if (x.tt !== 409) throw x;
          try { await goi('dang-nhap', tk); } catch (y) { throw y.tt === 401 ? new Error('Số này đã có tài khoản, mật khẩu chưa đúng. Bạn ghi lại mật khẩu cũ.') : y; }
        }
        khach = { ...khach, dang_nhap: true, ten_dang_nhap: sdt }; $('mk').value = '';
      }
      const r = await goi('luu-tam/luu', { dong_y: true, lien_he: $('dy2').checked, ho_so: { ...cuoi, sdt } });
      khach = { ...khach, ho_so: r.ho_so, lien_he: r.lien_he }; $('fl').reset(); veChao(); veLuu();
    } catch (x) { bao.textContent = x.message; veLuu(); } finally { nut.disabled = false; }
  });
  gan(goc, '#lt-sua', () => { $('sdt').value = khach.ho_so.sdt; $('dy2').checked = khach.lien_he; da.hidden = true; chua.hidden = false; $('sdt').focus(); });
  gan(goc, '#lt-xoa', (b) => {
    if (!b.dataset.chac) { b.dataset.chac = '1'; const cu = b.textContent; b.textContent = 'Bấm lần nữa để xóa'; setTimeout(() => { delete b.dataset.chac; b.textContent = cu; }, 5000); return; }
    goi('luu-tam/xoa', {}).then(() => { khach.ho_so = null; khach.lien_he = false; $('mahop').hidden = true; veChao(); veLuu(); }).catch((x) => { $('daghi').textContent = x.message; });
  });
  moLai().catch((x) => { $('loi').textContent = x.message; }).finally(() => taiKhach().catch(() => {}));
})();
