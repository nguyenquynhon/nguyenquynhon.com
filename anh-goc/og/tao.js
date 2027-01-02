// Ảnh hiện ra khi gửi link lên Zalo, Facebook, Google (1200×630), theo KHUNG ẢNH CHUNG (anh-goc/khung-anh/).
// Cách chạy: cd site && python3 -m http.server 8000, rồi: NODE_PATH=$(npm root -g) node anh-goc/og/tao.js [tên ảnh]
const { chromium } = require('playwright'), path = require('path');
const { chim, anh, logo, nen, trang, svgGiay, chup, LOGO } = require('../khung-anh/khung.js');
const ten = (l, c) => `<div class="ten" style="font-size:${c}px">${LOGO[l][1]}</div>`;
const dai = (t, x, y, w, h, c) => `<div class="dai" data-o style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;font-size:${c}px">${t}</div>`;
const VE = {
  gg(d) { return nen(d.nen, 'rgba(6,28,15,.4)') + svgGiay(1200, 630, 14, 14, 1172, 602) + anh(d.anh[0], 62, 64, 500, 502, d.anh[1], d.anh[2]) + chim(d.logo, 40, 40, 1120, 550, ...(d.logo === 'an' ? [210, 440, 230] : [600, 340, 330])) + logo(d.logo, 858, 118, 118)
      + `<div data-o style="position:absolute;left:584px;top:186px;width:548px;height:${d.nhan ? 250 : 290}px;display:flex;flex-direction:column;justify-content:center;gap:12px;--c:${/<br>/.test(d.chu) ? 66 : 70 * (d.co || 1)}px">${ten(d.logo, 25)}<h1>${d.chu}</h1><div class="phu" style="font-size:31px">${d.phu}</div></div>`
      + (d.nhan ? `<div style="position:absolute;left:584px;width:548px;text-align:center;top:442px;font-size:24px"><span class="nh">${d.nhan}</span></div>` : '') + dai(d.dan, 592, 498, 534, 68, 24); },
};
const RA = path.join(__dirname, '../../site/assets/img/og/'), S = 'img/suc-khoe-tu-than/', B = 'img/app/bia/', T = 'img/trang-chu/', C = 'img/cham-soc-duong-sinh/';
// tên: [loại chữ, logo (tt Sức khỏe tự thân · hv Học viện · an ấn triện), tiêu đề, dòng phụ, ảnh, vị trí ảnh, dải dưới (bỏ trống = tên web)]
const O = {
  'cham-soc': ['bai', 'an', 'Xoa bóp<br>bấm huyệt', 'Quảng Ngãi · đặt lịch trước', C + 'tay-thay.webp', '50% 50%'],
  'cham-soc-duong-sinh': ['bai', 'an', 'Chăm sóc<br>& Dưỡng sinh', 'Từ đôi tay Thầy, đến sự tự chăm sóc của bạn', C + 'cau.webp', '50% 75%'],
  'suc-khoe-tu-than': ['bai', 'tt', 'Sức khỏe tự thân', 'Năm trụ cột · đủ Thân, Tâm, Trí', B + '22.webp', '50% 40%'],
  'than-so-hoc': ['giaima', 'an', 'Thần số<br>sức khỏe', 'Xem từ tên và ngày sinh · miễn phí', 'img/giai-ma/vong-nam-so.webp', '50% 50%', 'Góc nhìn văn hóa · tâm linh'],
  'dong-y': ['giaima', 'an', 'Sức khỏe<br>Đông y', 'Xem từ biểu hiện cơ thể · miễn phí', S + 'sang-toi.webp', '50% 50%'],
  'am-duong': ['giaima', 'tt', 'Tạng thể<br>Âm hay Dương?', '12 câu hỏi · hiểu mình trước khi tập, khi ăn', S + 'sang-toi.webp', '50% 50%'],
  'hoi-tho': ['bai', 'tt', 'Hơi thở', 'Đi vào ba lớp Thân, Tâm, Trí', 'img/cong-kg/phap-lanh.webp', '50% 20%'],
  'van-dong': ['bai', 'tt', 'Vận động', 'Hiểu mình trước khi tập', T + 'cong-tu-cham-soc-xa-640.webp', '45% 30%'],
  'an-uong': ['bai', 'tt', 'Ăn uống', 'Đủ lượng · Đúng lúc · Đúng tâm', B + '13.webp', '50% 50%'],
  'tam-hon': ['bai', 'tt', 'Hàm dưỡng<br>tâm hồn', 'Chọn điều lành để nuôi tâm', B + '26.webp', '50% 60%'],
  'tu-duong-sinh': ['bai', 'tt', 'Tự dưỡng sinh', 'Sáng đánh thức · Tối lắng yên', B + '17.webp', '50% 50%'],
  'duong-sinh-buoi-toi': ['bai', 'tt', 'Dưỡng sinh<br>buổi tối', 'Làm ấm · Kéo giãn · Ngồi yên 5 phút', B + '19.webp', '60% 50%'],
  'triet-ly': ['triet', 'an', 'Triết lý<br>Nhân Y Đạo', 'Con người · Tri thức · Lối sống hòa hợp', B + '18.webp', '50% 70%'],
  'nen-tang': ['nen', 'an', 'Nền tảng<br>chuyên môn', 'Y học cổ truyền và Yoga trị liệu làm gốc', B + '21.webp', '40% 50%'],
  'thuc-hanh': ['bai', 'tt', 'Tự chăm sóc<br>tại nhà', 'Bài tập 3 đến 8 phút', B + '7.webp', '50% 60%'],
  'an-toan': ['bai', 'tt', 'Tập sao cho<br>an toàn', 'Khi nào dừng, khi nào gọi 115', B + '8.webp', '50% 60%'],
  'san-pham': ['bai', 'an', 'Sản phẩm<br>& sách', 'Rượu xoa bóp · đường mía · siro atiso', C + 'san-pham.webp', '8% 50%'],
  'cong-viec': ['chieusinh', 'hv', 'Khóa học<br>& workshop', 'Học để tự chăm sóc mình', T + 'cong-dao-tao-xa-640.webp', '50% 50%'],
  'hoc-xoa-bop': ['chieusinh', 'hv', 'Học xoa bóp<br>bấm huyệt', 'Quảng Ngãi 01/2027 · Đà Nẵng 03/2027', 'img/lop-thuc-hanh-1000.webp', '40% 50%'],
  'hoc-yoga': ['chieusinh', 'hv', 'Yoga trị liệu<br>100 giờ', 'Đà Nẵng · khai giảng 01/2027', 'img/cong-dong/lop-k01-yoga-tri-lieu-2.webp', '60% 50%'],
  'dat-lich': ['bai', 'an', 'Đặt lịch<br>chăm sóc', '8:00 đến 19:00 · Quảng Ngãi', 'img/thay-nhon-bia-dt-1080.webp', '50% 62%'],
  'dau-vai-gay-gian-co-nhe': ['bai', 'tt', 'Giãn cổ vai gáy', '5 phút · khi ngồi lâu mỏi cổ', 'img/chin-dong-tac/7.webp', '50% 40%', 'Làm chậm, nhẹ. Không bẻ cổ.'],
  'tho-bung-cham-deu': ['bai', 'tt', 'Thở bụng chậm', '4 phút · hít 4, ngừng 2, thở 6', S + 'tho.webp', '50% 50%', 'Thở nhẹ, không gắng sức.'],
  'danh-thuc-khop-cot-song': ['bai', 'tt', 'Đánh thức khớp', '8 phút · buổi sáng, ngồi lâu', T + 'cong-tu-cham-soc-xa-640.webp', '45% 30%', 'Làm chậm, vừa sức mình.'],
  'ha-nhip-truoc-khi-ngu': ['bai', 'tt', 'Thả lỏng<br>trước khi ngủ', '7 phút · trước giờ ngủ', 'img/chin-dong-tac/ngu.webp', '50% 50%', 'Tắt bớt đèn, để điện thoại ra xa.'],
  'dieu-hoa-cang-thang-3-phut': ['bai', 'tt', 'Dịu căng thẳng', '3 phút · làm ngay tại chỗ', B + '14.webp', '50% 60%'],
  'chin-dong-tac-buoi-sang': ['bai', 'tt', 'Chín động tác<br>buổi sáng', 'Dưỡng sinh tại nhà · 15–20 phút', 'img/chin-dong-tac/bia-sang-dt.webp', '50% 12%', 'Làm chậm, nhẹ, vừa sức mình.'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  for (const [ten, [loai, logo, chu, phu, anh, vi, dan]] of Object.entries(O)) {
    if (process.argv[2] && process.argv[2] !== ten) continue;
    await chup(p, trang(1200, 630, VE.gg({ loai, logo, chu, phu, anh: [anh, vi], nen: B + '2.webp', dan: dan || 'nguyenquynhon.com' }), loai), 1200, 630, `${RA}${ten}.jpg`, 86);
  }
  await b.close();
})();
