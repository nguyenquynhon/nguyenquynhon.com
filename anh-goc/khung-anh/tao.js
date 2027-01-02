// ẢNH BÀI ĐĂNG VÀ ẢNH ĐẦU BÀI VIẾT WEB theo BỘ 7 KHUNG THẦY NHƠN GỬI (02/01/2027). cd site && python3 -m http.server 8000, rồi: NODE_PATH=$(npm root -g) node anh-goc/khung-anh/tao.js [tên bài]
// khung: kh01 Sức khỏe tự thân · kh02 Y học cổ truyền · kh03 Yoga trị liệu & phục hồi · kh04 Chiêm nghiệm nhân sinh · kh05 Thiền, Phật pháp, Tu tập · kh06 Đào tạo & kiến thức chuyên môn · sukien Thông báo sự kiện
// Mỗi bài ra: <tên>-fb.jpg (1200×1500, Facebook) · -tt1.jpg, -tt2.jpg (1080×1920, TikTok: bìa, rồi các bước) · -gg.jpg (1200×800, KHÔNG số điện thoại: Google và ảnh đầu bài viết trên web)
// Khuôn nền trong bo-khung/ sinh từ hình Thầy bằng sua_khung.py, chuan_bi_khung.py. Khung đã có ấn triện, không đóng thêm logo.
// TikTok che 250px trên, cột nút bên phải từ nửa màn hình, và từ khoảng 1390px trở xuống: chữ quan trọng nằm ngoài các chỗ ấy.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const { chuMo, anh, nen, trang, chup } = require('./khung.js');
const RA = path.join(__dirname, '../../site/assets/img/bai-dang/');
const H = 'img/hinh/', C = 'img/chin-dong-tac/', B = 'img/app/bia/';
const O = {
  'chin-dong-tac': { khung: 'kh01', loai: 'bai', chu: 'Chín động tác<br>buổi sáng', phu: 'Dưỡng sinh tại nhà · 15–20 phút mỗi sáng', anh: [C + 'bia-sang-dt.webp', '50% 12%'], nen: B + '3.webp', dan: 'Làm chậm, nhẹ, vừa sức mình.',
    buoc: [['1.webp', 'Chải tóc', '3–5 phút'], ['2.webp', 'Dưỡng mắt', '8 vòng mỗi chiều'], ['3.webp', 'Gõ răng', '36 lần'], ['4.webp', 'Nuốt ngọc dịch', '3 ngụm nhỏ'], ['5.webp', 'Đánh trống trời', '36 lần'], ['6.webp', 'Xoa mặt khô', '10–20 lần'], ['7.webp', 'Xoay cổ, lắc đầu', '10 lần mỗi hướng'], ['8.webp', 'Xoay thắt lưng', '30 lượt'], ['9.webp', 'Xoa bụng', '5–10 phút']].map(b => [C + b[0], b[1], b[2]]) },
  'danh-thuc-khop': { khung: 'kh01', loai: 'bai', chu: 'Đánh thức khớp', chu2: 'Đánh thức<br>khớp', phu: '8 phút · buổi sáng hoặc khi ngồi lâu', anh: ['img/trang-chu/cong-tu-cham-soc-xa-640.webp', '50% 20%'], nen: B + '6.webp', dan: 'Đau gối, dễ ngã: đứng cạnh tường hoặc ngồi ghế.',
    buoc: [[H + 'xoay-co-tay.svg', 'Xoay cổ tay, cổ chân', '8 vòng mỗi chiều'], [H + 'xoay-vai.svg', 'Xoay vai', 'Ra sau 8, ra trước 5'], [H + 'xoay-hong.svg', 'Xoay hông', '6 vòng mỗi chiều'], [H + 'vuon-tay.svg', 'Vươn tay, hạ xuống', '6 lần'], [H + 'vung-tay.svg', 'Vung tay nhẹ', '1 phút']] },
  'diu-cang-thang': { khung: 'kh01', loai: 'bai', chu: 'Dịu căng thẳng', chu2: 'Dịu<br>căng thẳng', phu: '3 phút · làm ngay tại chỗ', anh: [B + '14.webp', '50% 62%'], nen: B + '9.webp', dan: 'Buồn lo kéo dài: gặp bác sĩ hoặc chuyên gia tâm lý.',
    buoc: [[H + 'chan.svg', 'Hai chân chạm sàn', ''], [H + 'mat.svg', 'Nhìn 5 vật', ''], [H + 'tai.svg', 'Nghe 3 tiếng', ''], [H + 'ban-tay.svg', 'Chạm 1 thứ', ''], [H + 'tho-phao.svg', 'Thở phào', '3 lần'], [H + 'hoi.svg', 'Tự hỏi', 'Việc nhỏ nào cần làm ngay?']] },
  'quan-sat-hoi-tho': { khung: 'kh01', loai: 'bai', chu: 'Hơi thở', phu: 'Khởi đầu, và cũng là nơi trở về', anh: ['img/to-ong/phap-lanh.webp', '50% 22%'], nen: B + '1.webp', dan: 'Chỉ quan sát, không điều chỉnh.',
    buoc: [[B + '3.webp', 'Mới thức dậy', 'Khi còn nằm'], ['img/suc-khoe-tu-than/an-uong.webp', 'Trước bữa trưa', 'Khi đã ngồi vào bàn'], [C + 'ngu.webp', 'Trước khi ngủ', 'Khi đã nằm yên']] },
  'gian-co-vai-gay': { khung: 'kh01', loai: 'bai', chu: 'Giãn cổ vai gáy', chu2: 'Giãn cổ<br>vai gáy', phu: '5 phút · khi ngồi lâu mỏi cổ', anh: [B + '26.webp', '50% 78%'], nen: B + '9.webp', dan: 'Làm chậm, nhẹ. Không bẻ cổ kêu rắc.',
    buoc: [[H + 'ngoi-ghe.svg', 'Ngồi thẳng', 'Chân chạm sàn'], [H + 'nang-vai.svg', 'Nâng vai, thả xuống', '5 lần'], [H + 'gian-co.svg', 'Nghiêng đầu', 'Mỗi bên 15–⁠20 giây, 2 lượt'], [H + 'thu-cam.svg', 'Thu cằm về sau', '5 giây, 5 lần'], [H + 'ap-gay.svg', 'Áp tay ấm lên gáy', '20 giây']] },
  'tha-long-truoc-khi-ngu': { khung: 'kh01', loai: 'bai', chu: 'Thả lỏng trước khi ngủ', chu2: 'Thả lỏng<br>trước khi ngủ', phu: '7 phút · trước giờ ngủ 20–30 phút', anh: [C + 'ngu.webp', '50% 40%'], nen: B + '2.webp', dan: 'Tắt bớt đèn, để điện thoại ra xa.',
    buoc: [[H + 'nam-ngua.svg', 'Nằm ngửa', 'Kê gối mỏng dưới gối'], [H + 'hit-vao.svg', 'Hít vào 4 giây', 'Bụng nâng lên'], [H + 'tho-ra.svg', 'Thở ra 6 giây', '8 nhịp'], [H + 'tha-long.svg', 'Thả lỏng dần', 'Từ trán tới gót chân'], [H + 'ngu.svg', 'Còn nghĩ ngợi?', 'Quay về hơi thở']] },
  'than-so-suc-khoe': { khung: 'kh04', loai: 'giaima', chu: 'Thần Số<br>Sức Khỏe', phu: 'Năm con số – Năm góc nhìn về chính mình', anh: ['img/giai-ma/vong-nam-so.webp', '50% 50%', 'contain'], nen: B + '2.webp', nhan: 'Góc nhìn văn hóa · tâm linh', dan: 'Không thay thế khám và điều trị y khoa.' },
  'k02-yoga': { khung: 'kh06', loai: 'chieusinh', chu: 'Yoga trị liệu 100H', co: .82, phu: 'Huấn luyện viên · Khóa K02 tại Đà Nẵng', anh: ['img/cong-dong/lop-k01-yoga-tri-lieu-2.webp', '60% 50%'], nen: B + '24.webp', dan: 'Khai giảng tháng 01/2027 · Tối đa 7 học viên' },
  'le-tot-nghiep': { khung: 'sukien', loai: 'chieusinh', chu: 'Lễ tốt nghiệp', phu: 'Kỹ thuật viên chăm sóc sức khỏe bằng Y học cổ truyền', anh: ['img/su-kien/hoa-san-2.webp', '50% 62%'], nen: B + '24.webp', dan: 'Chủ nhật 10/01/2027 · 7:30 · An Bình, Quảng Ngãi' },
};
// màu tiêu đề theo màu chủ đạo của khung
const MAU = { kh01: '#0E4A2B', kh02: '#7A1614', kh03: '#0B4C44', kh04: '#6A2F1B', kh05: '#7A4E0C', kh06: '#123F68', sukien: '#A3271B' };
const hinh = t => `data:image/webp;base64,${fs.readFileSync(`${__dirname}/bo-khung/${t}.webp`).toString('base64')}`;
// ảnh trong khung vàng kèm hàng chữ tên web mờ vắt qua ảnh
const hinhMo = (a, x, y, w, h) => anh(a[0], x, y, w, h, a[1], a[2]) + chuMo(x + 14, y + 14, w - 28, h - 28);
const buoc = (o, x, y, w, h, cot, hinh, chuB, chuS, doc) => { const hang = Math.ceil(o.length / cot);
  return `<div class="buoc" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;grid-template-columns:repeat(${cot * 2},1fr);grid-template-rows:repeat(${hang},1fr);gap:8px 12px">${o.map(([s, t, n], k) => { const cuoi = o.length % cot, le = cot > 1 && cuoi && k === o.length - cuoi;
    return `<div class="b" style="grid-column:${le ? cot - cuoi + 1 : 'auto'}/span 2;${doc ? 'flex-direction:column;text-align:center;justify-content:flex-start;padding-top:8px;gap:7px' : 'gap:34px'}"><div class="v" style="width:${hinh}px;height:${hinh}px"><img src="/assets/${s}" style="${/svg$/.test(s) ? 'width:80%;height:80%;border-radius:0;object-fit:contain' : 'width:100%;height:100%;object-position:50% 20%'}"><i>${k + 1}</i></div><div><b style="font-size:${chuB}px">${t}</b>${n ? `<small style="font-size:${chuS}px">${n}</small>` : ''}</div></div>`; }).join('')}</div>`; };
const dai = (t, x, y, w, h, c) => `<div class="dai" data-o style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;font-size:${t.length > 44 && w > 600 ? c - 3 : c}px">${t}</div>`;
const dau = (d, x, y, w, h, c, p) => `<div data-o style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;display:flex;flex-direction:column;justify-content:center;gap:10px;--c:${c * (d.co || 1)}px"><h1 style="color:${MAU[d.khung]}">${d.chu}</h1>${p ? `<div class="phu" style="font-size:${p}px">${d.phu}</div>` : ''}</div>`;
const nhan = (d, x, y, w) => d.nhan ? `<div style="position:absolute;left:${x}px;width:${w}px;text-align:center;top:${y}px;font-size:29px"><span class="nh">${d.nhan}</span></div>` : '';
// khổ khung: [rộng, cao, mép trên vùng trống, mép dưới vùng trống (đáy dải lời dặn)]
const KHO = (k, b) => { const v = !/kh0[123]/.test(k); return { goc: v ? [1254, 1254, k === 'sukien' ? 484 : 272, k === 'sukien' ? 965 : 972] : [1199, 1312, 284, 1034], doc: v ? [1254, 1568, k === 'sukien' ? 484 : 272, k === 'sukien' ? 1278 : 1286] : [1199, 1499, 284, 1221], ngang: v ? [1254, 836, 170, 528] : [1199, 799, 166, 496], the: v ? [1254, 658, 162, 398] : [1199, 629, 158, 372] }[b]; };
// thứ tự lớp: khung, ảnh, chữ mờ chống sao chép, cành lá hoa của khung, rồi mới tới chữ
const dung = (d, b, tl, x, y, f) => { const [W, CAO, t, day] = KHO(d.khung, b), [duoi, tren] = f(W, t, day), k = `${d.khung}-${b}`;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${W}px;height:${CAO}px;transform:scale(${tl / W});transform-origin:0 0;filter:${y ? 'drop-shadow(0 14px 34px rgba(0,0,0,.6))' : 'none'}"><img src="${hinh(k)}" style="position:absolute;inset:0">${duoi}<img src="${hinh(k + '-tren')}" style="position:absolute;inset:0">${tren}</div>`; };
const MAN = { fb: [1200, 1500], tt1: [1080, 1920], tt2: [1080, 1920], gg: [1200, 800], the: [1200, 630] };
const canhTT = d => nen(d.nen, 'linear-gradient(rgba(6,28,15,.12),rgba(6,28,15,.2) 60%,rgba(4,20,11,.72) 82%)');
const VE = {
  fb: d => dung(d, 'doc', 1200, 0, 0, (W, t, day) => { const hai = /<br>/.test(d.chu), n = d.buoc ? d.buoc.length : 0, L = 76, R = W - 152, dY = day - 62, D = dai(d.dan, 176, dY, W - 352, 62, 31);
    if (n > 3) { const aH = n > 6 ? 246 : 316, y = t + aH + 22; // nhiều bước: tên bài bên trái, ảnh bên phải, lưới ba cột ở dưới
      return [hinhMo(d.anh, W / 2 - 4, t + 6, W / 2 - 78, aH), dau({ ...d, chu: d.chu2 || d.chu, phu: d.phu.replace(' · ', '<br>') }, L, t + 6, W / 2 - 96, aH, n > 6 ? 71 : 80, n > 6 ? 33 : 37) + buoc(d.buoc, n > 6 ? 158 : 84, y, n > 6 ? W - 258 : W - 168, dY - y - 8, 3, n > 6 ? 106 : 138, n > 6 ? 30 : 32, n > 6 ? 26 : 28, 1) + D]; }
    const dH = hai ? 244 : 174, bH = n ? 236 : 0, aY = t + dH + 10, aH = dY - bH - aY - (d.nhan ? 84 : 18);
    return [hinhMo(d.anh, n ? L : 92, aY, n ? R : W - 184, aH), dau(d, L, t, R, dH, hai ? 92 : 104, 37) + nhan(d, 0, aY + aH + 16, W) + (n ? buoc(d.buoc, 150, dY - bH - 4, W - 260, bH - 6, 3, 122, 31, 27, 1) : '') + D]; }),
  tt1: d => canhTT(d) + dung(d, d.khung === 'sukien' ? 'doc' : 'goc', 1080, 0, 236, (W, t, day) => { if (W > 1200) d = { ...d, chu: d.chu.replace('<br>', ' ') }; const hai = /<br>/.test(d.chu), dH = hai ? 246 : 176, aY = t + dH + 8, dY = day - 64, aH = dY - aY - (d.nhan ? 80 : 16);
    return [hinhMo(d.anh, 88, aY, W - 176, aH), dau(d, 76, t, W - 152, dH, hai ? 88 : 102, 38) + nhan(d, 0, aY + aH + 14, W) + dai(d.dan, 176, dY, W - 352, 64, 32)]; }),
  tt2: d => canhTT(d) + dung(d, 'goc', 1080, 0, 236, (W, t, day) => { const n = d.buoc.length, dY = day - 60, y = t + 92;
    return ['', dau({ ...d, chu: d.chu.replace('<br>', ' ') }, 76, t, W - 152, 84, 68) + (n > 6 ? buoc(d.buoc, 150, y, W - 250, dY - y - 8, 3, 106, 30, 26, 1) : buoc(d.buoc, 190, y, W - 380, dY - y - 10, 1, n > 5 ? 82 : n > 3 ? 98 : 150, n > 3 ? 38 : 44, n > 3 ? 31 : 35)) + dai(d.dan, 176, dY, W - 352, 60, 31)]; }),
  gg: d => dung(d, 'ngang', 1200, 0, 0, (W, t, day) => { d = { ...d, chu: d.chu2 || d.chu, phu: d.phu.length > 32 ? d.phu.replace(' · ', '<br>').replace(' – ', '<br>') : d.phu, dan: d.dan.length > 30 ? d.dan.replace(/\s·\s(?!.*\s·\s)/, '<br>') : d.dan }; const x = W - 640 - 4, w = 486, dY = day - 62, hai = /<br>/.test(d.chu);
    return [hinhMo(d.anh, 60, 60, x - 88, day - 62), dau(d, x, t, w, dY - t + 4 - (d.nhan ? 72 : 14), hai ? 68 : 72, 30) + nhan(d, x, dY - 60, w).replace('29px', '25px') + dai(d.dan, x, dY - 4, w, 68, 23)]; }),
  // thẻ chia sẻ link (anh-goc/og/tao.js)
  the: d => dung(d, 'the', 1200, 0, 0, (W, t, day) => { const x = W - 644, w = d.khung === 'kh06' ? 404 : 432, hai = /<br>/.test(d.chu), them = d.nhan ? 52 : d.dan ? 62 : 0;
    return [(d.mat ? anh(d.anh[0], 62, 58, x - 92, day - 50, d.anh[1]) : hinhMo(d.anh, 62, 58, x - 92, day - 50)), dau(d, x, t, w, day - t - them, hai ? 62 : 68, 29) + nhan(d, x, day - 50, w).replace('29px', '23px') + (d.dan ? dai(d.dan, x + 10, day - 58, w - 20, 54, 24).replace('font-size', 'padding:0 20px;white-space:nowrap;font-size') : '')]; }),
};
module.exports = { VE, MAN };
if (require.main === module) (async () => {
  const b = await chromium.launch(), p = await b.newPage();
  for (const [t, d] of Object.entries(O)) { if (process.argv[2] && process.argv[2] !== t) continue;
    for (const k of ['fb', 'tt1', ...(d.buoc ? ['tt2'] : []), 'gg']) await chup(p, trang(...MAN[k], VE[k](d), d.loai), ...MAN[k], `${RA}${t}-${k}.jpg`); }
  await b.close();
})();
