// Ảnh bài đăng theo KHUNG ẢNH CHUNG. cd site && python3 -m http.server 8000, rồi: NODE_PATH=$(npm root -g) node anh-goc/khung-anh/tao.js [tên bài]
// Mỗi bài ra: <tên>-fb.jpg (1080×1350, Facebook) · <tên>-tt1.jpg, -tt2.jpg (1080×1920, TikTok: bìa, rồi các bước) · <tên>-gg.jpg (1200×630, Google, link)
// TikTok che 250px trên (ô tìm kiếm), cột nút bên phải từ nửa màn hình, và từ khoảng 1390px trở xuống (tên kênh, lời bài): chữ quan trọng nằm ngoài các chỗ ấy.
const { chromium } = require('playwright'), path = require('path');
const { chim, anh, logo, nen, trang, svgGiay, chup, LOGO } = require('./khung.js');
const RA = path.join(__dirname, '../../site/assets/img/bai-dang/');
const H = 'img/hinh/', C = 'img/chin-dong-tac/', B = 'img/app/bia/';
const O = {
  'chin-dong-tac': { loai: 'bai', logo: 'tt', chu: 'Chín động tác<br>buổi sáng', phu: 'Dưỡng sinh tại nhà · 15–20 phút mỗi sáng', anh: [C + 'bia-sang-dt.webp', '50% 12%'], nen: B + '3.webp', dan: 'Làm chậm, nhẹ, vừa sức mình.',
    buoc: [['1.webp', 'Chải tóc', '3–5 phút'], ['2.webp', 'Dưỡng mắt', '8 vòng mỗi chiều'], ['3.webp', 'Gõ răng', '36 lần'], ['4.webp', 'Nuốt ngọc dịch', '3 ngụm nhỏ'], ['5.webp', 'Đánh trống trời', '36 lần'], ['6.webp', 'Xoa mặt khô', '10–20 lần'], ['7.webp', 'Xoay cổ, lắc đầu', '10 lần mỗi hướng'], ['8.webp', 'Xoay thắt lưng', '30 lượt'], ['9.webp', 'Xoa bụng', '5–10 phút']].map(b => [C + b[0], b[1], b[2]]) },
  'danh-thuc-khop': { loai: 'bai', logo: 'tt', chu: 'Đánh thức khớp', phu: '8 phút · buổi sáng hoặc khi ngồi lâu', anh: ['img/trang-chu/cong-tu-cham-soc-xa-640.webp', '50% 20%'], nen: B + '6.webp', dan: 'Đau gối, dễ ngã: đứng cạnh tường hoặc ngồi ghế.',
    buoc: [[H + 'xoay-co-tay.svg', 'Xoay cổ tay, cổ chân', '8 vòng mỗi chiều'], [H + 'xoay-vai.svg', 'Xoay vai', 'Ra sau 8, ra trước 5'], [H + 'xoay-hong.svg', 'Xoay hông', '6 vòng mỗi chiều'], [H + 'vuon-tay.svg', 'Vươn tay, hạ xuống', '6 lần'], [H + 'vung-tay.svg', 'Vung tay nhẹ', '1 phút']] },
  'diu-cang-thang': { loai: 'bai', logo: 'tt', chu: 'Dịu căng thẳng', phu: '3 phút · làm ngay tại chỗ', anh: [B + '14.webp', '50% 62%'], nen: B + '9.webp', dan: 'Buồn lo kéo dài: gặp bác sĩ hoặc chuyên gia tâm lý.',
    buoc: [[H + 'chan.svg', 'Hai chân chạm sàn', ''], [H + 'mat.svg', 'Nhìn 5 vật', ''], [H + 'tai.svg', 'Nghe 3 tiếng', ''], [H + 'ban-tay.svg', 'Chạm 1 thứ', ''], [H + 'tho-phao.svg', 'Thở phào', '3 lần'], [H + 'hoi.svg', 'Tự hỏi', 'Việc nhỏ nào cần làm ngay?']] },
  'quan-sat-hoi-tho': { loai: 'bai', logo: 'tt', chu: 'Hơi thở', phu: 'Khởi đầu, và cũng là nơi trở về', anh: ['img/to-ong/phap-lanh.webp', '50% 22%'], nen: B + '1.webp', dan: 'Chỉ quan sát, không điều chỉnh.',
    buoc: [[B + '3.webp', 'Mới thức dậy', 'Khi còn nằm'], ['img/suc-khoe-tu-than/an-uong.webp', 'Trước bữa trưa', 'Khi đã ngồi vào bàn'], [C + 'ngu.webp', 'Trước khi ngủ', 'Khi đã nằm yên']] },
  'gian-co-vai-gay': { loai: 'bai', logo: 'tt', chu: 'Giãn cổ vai gáy', phu: '5 phút · khi ngồi lâu mỏi cổ', anh: [B + '26.webp', '50% 78%'], nen: B + '9.webp', dan: 'Làm chậm, nhẹ. Không bẻ cổ kêu rắc.',
    buoc: [[H + 'ngoi-ghe.svg', 'Ngồi thẳng', 'Chân chạm sàn'], [H + 'nang-vai.svg', 'Nâng vai, thả xuống', '5 lần'], [H + 'gian-co.svg', 'Nghiêng đầu', 'Mỗi bên 15–⁠20 giây, 2 lượt'], [H + 'thu-cam.svg', 'Thu cằm về sau', '5 giây, 5 lần'], [H + 'ap-gay.svg', 'Áp tay ấm lên gáy', '20 giây']] },
  'tha-long-truoc-khi-ngu': { loai: 'bai', logo: 'tt', chu: 'Thả lỏng trước khi ngủ', phu: '7 phút · trước giờ ngủ 20–30 phút', anh: [C + 'ngu.webp', '50% 40%'], nen: B + '2.webp', dan: 'Tắt bớt đèn, để điện thoại ra xa.',
    buoc: [[H + 'nam-ngua.svg', 'Nằm ngửa', 'Kê gối mỏng dưới gối'], [H + 'hit-vao.svg', 'Hít vào 4 giây', 'Bụng nâng lên'], [H + 'tho-ra.svg', 'Thở ra 6 giây', '8 nhịp'], [H + 'tha-long.svg', 'Thả lỏng dần', 'Từ trán tới gót chân'], [H + 'ngu.svg', 'Còn nghĩ ngợi?', 'Quay về hơi thở']] },
  'giai-ma': { loai: 'giaima', logo: 'tt', chu: 'Giải Mã<br>Bản Đồ Sức Khỏe', phu: 'Năm con số – Năm góc nhìn về chính mình', anh: ['img/giai-ma/vong-nam-so.webp', '50% 50%', 'contain'], nen: B + '2.webp', nhan: 'Góc nhìn văn hóa · tâm linh', dan: 'Không thay thế khám và điều trị y khoa.' },
  'k02-yoga': { loai: 'chieusinh', logo: 'hv', chu: 'Yoga trị liệu 100H', co: .82, phu: 'Huấn luyện viên · Khóa K02 tại Đà Nẵng', anh: ['img/cong-dong/lop-k01-yoga-tri-lieu-2.webp', '60% 50%'], nen: B + '24.webp', dan: 'Khai giảng tháng 01/2027 · Tối đa 7 học viên', chi: ['tt1', 'gg'] },
};
const ten = (l, c) => `<div class="ten" style="font-size:${c}px">${LOGO[l][1]}</div>`;
const buoc = (o, x, y, w, h, cot, hinh, chuB, chuS, doc) => { const hang = Math.ceil(o.length / cot);
  return `<div class="buoc" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;grid-template-columns:repeat(${cot * 2},1fr);grid-template-rows:repeat(${hang},1fr);gap:8px 12px">${o.map(([s, t, n], k) => { const cuoi = o.length % cot, le = cot > 1 && cuoi && k === o.length - cuoi;
    return `<div class="b" style="grid-column:${le ? cot - cuoi + 1 : 'auto'}/span 2;${doc ? 'flex-direction:column;text-align:center;justify-content:flex-start;padding-top:12px;gap:10px' : 'gap:34px'}"><div class="v" style="width:${hinh}px;height:${hinh}px"><img src="/assets/${s}" style="${/svg$/.test(s) ? 'width:80%;height:80%;border-radius:0;object-fit:contain' : 'width:100%;height:100%;object-position:50% 20%'}"><i>${k + 1}</i></div><div><b style="font-size:${chuB}px">${t}</b>${n ? `<small style="font-size:${chuS}px">${n}</small>` : ''}</div></div>`; }).join('')}</div>`; };
const dai = (t, x, y, w, h, c) => `<div class="dai" data-o style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;font-size:${c}px">${t}</div>`;
const dau = (d, x, y, w, h, c, p, t) => `<div data-o style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;display:flex;flex-direction:column;justify-content:center;gap:12px;--c:${c * (d.co || 1)}px">${ten(d.logo, t)}<h1>${d.chu}</h1><div class="phu" style="font-size:${p}px">${d.phu}</div></div>`;
const MAN = { fb: [1080, 1350], tt1: [1080, 1920], tt2: [1080, 1920], gg: [1200, 630] };
// thứ tự lớp: nền, giấy, ảnh, LOGO CHÌM, rồi mới tới chữ, nên logo chìm không làm khó đọc
const VE = {
  // chín bước: tên bài bên trái, ảnh bên phải, lưới ba hàng ở dưới
  fb9(d) { return nen(d.nen, 'rgba(6,28,15,.4)') + svgGiay(1080, 1350, 24, 78, 1032, 1250) + logo(d.logo, 540, 82, 138)
      + `<div style="position:absolute;left:0;width:1080px;top:160px">${ten(d.logo, 29)}</div><div data-o style="position:absolute;left:72px;top:208px;width:500px;height:322px;display:flex;flex-direction:column;justify-content:center;gap:14px;--c:73px"><h1>${d.chu}</h1><div class="phu" style="font-size:36px">${d.phu.replace(' · ', '<br>')}</div></div>`
      + anh(d.anh[0], 590, 214, 412, 318, d.anh[1]) + chim(d.logo, 50, 110, 980, 1190, 540, 880, 560) + buoc(d.buoc, 66, 548, 948, 666, 3, 126, 30, 26, 1) + dai(d.dan, 78, 1222, 924, 66, 31); },
  fb(d) { const hai = /<br>/.test(d.chu), n = d.buoc ? d.buoc.length : 0, dY = hai ? 296 : 222, aY = 130 + dY + 14, duoi = 1214, bH = !n ? 0 : n > 3 ? 470 : 310, aH = duoi - bH - aY - (n ? 14 : 22);
    return nen(d.nen, 'rgba(6,28,15,.45)') + svgGiay(1080, 1350, 24, 78, 1032, 1250) + logo(d.logo, 540, 82, 138) + dau(d, 70, 152, 940, dY, hai ? 88 : 102, 37, 29)
      + anh(d.anh[0], n ? 78 : 92, aY + 12, n ? 924 : 896, aH - 12 - (d.nhan ? 66 : 0), d.anh[1], d.anh[2]) + chim(d.logo, 50, 110, 980, 1190, 540, 800, 520)
      + (d.nhan ? `<div style="position:absolute;left:0;width:100%;text-align:center;top:${aY + aH - 46}px;font-size:31px"><span class="nh">${d.nhan}</span></div>` : '')
      + (n ? buoc(d.buoc, 66, duoi - bH + 4, 948, bH - 8, 3, n > 6 ? 104 : 124, n > 6 ? 28 : 30, 25, 1) : '') + dai(d.dan, 78, 1222, 924, 66, 31); },
  tt1(d) { const hai = /<br>/.test(d.chu), dY = hai ? 330 : 250, aY = 330 + dY;
    return nen(d.nen, 'linear-gradient(rgba(6,28,15,.12),rgba(6,28,15,.2) 60%,rgba(4,20,11,.72) 82%)') + svgGiay(1080, 1920, 30, 244, 1020, 1140) + logo(d.logo, 540, 250, 150) + dau(d, 76, 326, 928, dY, hai ? 100 : 116, 41, 31)
      + anh(d.anh[0], 84, aY + 20, 912, 1262 - aY - 20 - (d.nhan ? 74 : 0), d.anh[1], d.anh[2]) + chim(d.logo, 56, 280, 968, 1070, 540, 1070, 380) + (d.nhan ? `<div style="position:absolute;left:84px;width:820px;text-align:center;top:1212px;font-size:32px"><span class="nh">${d.nhan}</span></div>` : '') + dai(d.dan, 84, 1278, 826, 76, 29); },
  tt2(d) { const n = d.buoc.length, luoi = n > 6;
    return nen(d.nen, 'linear-gradient(rgba(6,28,15,.12),rgba(6,28,15,.2) 60%,rgba(4,20,11,.72) 82%)') + svgGiay(1080, 1920, 30, 244, 1020, 1140) + logo(d.logo, 540, 250, 150) + `<div data-o style="position:absolute;left:76px;top:328px;width:928px;height:136px;display:flex;flex-direction:column;justify-content:center;gap:8px;--c:66px">${ten(d.logo, 29)}<h1>${d.chu.replace('<br>', ' ')}</h1></div>`
      + chim(d.logo, 56, 280, 968, 1070, 500, 880, 620) + (luoi ? buoc(d.buoc, 66, 476, 852, 800, 3, 144, 30, 26, 1) : buoc(d.buoc, 112, 480, 800, 792, 1, n > 5 ? 108 : 124, 40, 33)) + dai(d.dan, 84, 1278, 826, 76, 29); },
  gg(d) { return nen(d.nen, 'rgba(6,28,15,.4)') + svgGiay(1200, 630, 14, 14, 1172, 602) + anh(d.anh[0], 62, 64, 500, 502, d.anh[1], d.anh[2]) + chim(d.logo, 40, 40, 1120, 550, ...(d.logo === 'an' ? [210, 440, 230] : [600, 340, 330])) + logo(d.logo, 858, 118, 118)
      + `<div data-o style="position:absolute;left:584px;top:186px;width:548px;height:${d.nhan ? 250 : 290}px;display:flex;flex-direction:column;justify-content:center;gap:12px;--c:${/<br>/.test(d.chu) ? 66 : 70 * (d.co || 1)}px">${ten(d.logo, 25)}<h1>${d.chu}</h1><div class="phu" style="font-size:31px">${d.phu}</div></div>`
      + (d.nhan ? `<div style="position:absolute;left:584px;width:548px;text-align:center;top:442px;font-size:24px"><span class="nh">${d.nhan}</span></div>` : '') + dai(d.dan, 592, 498, 534, 68, 24); },
};
module.exports = { VE, MAN };
if (require.main === module) (async () => {
  const b = await chromium.launch(), p = await b.newPage();
  for (const [t, d] of Object.entries(O)) { if (process.argv[2] && process.argv[2] !== t) continue;
    for (const k of d.chi || ['fb', 'tt1', ...(d.buoc ? ['tt2'] : []), 'gg']) await chup(p, trang(...MAN[k], VE[k === 'fb' && d.buoc && d.buoc.length > 6 ? 'fb9' : k](d), d.loai), ...MAN[k], `${RA}${t}-${k}.jpg`); }
  await b.close();
})();
