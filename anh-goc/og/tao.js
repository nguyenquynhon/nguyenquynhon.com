// Ảnh hiện ra khi gửi link lên Zalo, Facebook, Google (1200×630), theo BỘ 7 KHUNG THẦY NHƠN GỬI (anh-goc/khung-anh/, khuôn <mã>-the).
// Cách chạy: cd site && python3 -m http.server 8000, rồi: NODE_PATH=$(npm root -g) node anh-goc/og/tao.js [tên ảnh]
const { chromium } = require('playwright'), path = require('path');
const { trang, chup } = require('../khung-anh/khung.js'), { VE, MAN } = require('../khung-anh/tao.js');
const RA = path.join(__dirname, '../../site/assets/img/og/'), S = 'img/suc-khoe-tu-than/', B = 'img/app/bia/', T = 'img/trang-chu/', C = 'img/cham-soc-duong-sinh/';
// ảnh có mặt Thầy Nhơn: không đặt chữ mờ lên ảnh
const CO_MAT = ['cham-soc', 'dat-lich', 'hoc-xoa-bop', 'cong-viec', 've-toi', 'nhat-ky'];
// tên: [loại chữ, mã khung theo chủ đề, tiêu đề, dòng phụ, ảnh, vị trí ảnh, lời dặn an toàn (có thì hiện dải đỏ), nhãn]
const O = {
  'cham-soc': ['bai', 'kh02', 'Xoa bóp<br>bấm huyệt', 'Quảng Ngãi · đặt lịch trước', C + 'tay-thay.webp', '50% 0%'],
  'cham-soc-duong-sinh': ['bai', 'kh02', 'Chăm sóc<br>& Dưỡng sinh', 'Từ đôi tay Thầy Nhơn', B + '16.webp', '50% 50%'],
  'suc-khoe-tu-than': ['bai', 'kh01', 'Sức khỏe tự thân', 'Năm trụ cột · đủ Thân, Tâm, Trí', B + '22.webp', '50% 40%'],
  'than-so-hoc': ['giaima', 'kh04', 'Thần số<br>sức khỏe', 'Xem từ tên và ngày sinh · miễn phí', 'img/giai-ma/vong-nam-so.webp', '50% 50%', '', 'Góc nhìn văn hóa · tâm linh'],
  'dong-y': ['giaima', 'kh01', 'Sức khỏe<br>Đông y', 'Xem từ biểu hiện cơ thể · miễn phí', S + 'sang-toi.webp', '50% 50%'],
  'am-duong': ['giaima', 'kh01', 'Tạng thể<br>Âm hay Dương?', '12 câu hỏi để hiểu mình', S + 'sang-toi.webp', '50% 50%'],
  'hoi-tho': ['bai', 'kh01', 'Hơi thở', 'Đi vào ba lớp Thân, Tâm, Trí', 'img/cong-kg/phap-lanh.webp', '50% 20%'],
  'van-dong': ['bai', 'kh01', 'Vận động', 'Hiểu mình trước khi tập', T + 'cong-tu-cham-soc-xa-640.webp', '45% 30%'],
  'an-uong': ['bai', 'kh01', 'Ăn uống', 'Đủ lượng · Đúng lúc · Đúng tâm', B + '13.webp', '50% 50%'],
  'tam-hon': ['bai', 'kh05', 'Hàm dưỡng<br>tâm hồn', 'Chọn điều lành để nuôi tâm', B + '26.webp', '50% 60%'],
  'tu-duong-sinh': ['bai', 'kh01', 'Tự dưỡng sinh', 'Sáng đánh thức · Tối lắng yên', B + '17.webp', '50% 50%'],
  'duong-sinh-buoi-toi': ['bai', 'kh01', 'Dưỡng sinh<br>buổi tối', 'Làm ấm · Kéo giãn · Ngồi yên', B + '19.webp', '60% 50%'],
  'triet-ly': ['triet', 'kh04', 'Triết lý<br>Nhân Y Đạo', 'Con người · Tri thức · Lối sống', B + '18.webp', '50% 70%'],
  'nen-tang': ['nen', 'kh06', 'Nền tảng<br>chuyên môn', 'Một gốc · Bảy nhánh tích hợp', B + '21.webp', '40% 50%'],
  'thuc-hanh': ['bai', 'kh01', 'Tự chăm sóc<br>tại nhà', 'Bài tập 3 đến 8 phút', B + '7.webp', '50% 60%'],
  'an-toan': ['bai', 'kh01', 'Tập sao cho<br>an toàn', 'Khi nào dừng, khi nào gọi 115', B + '8.webp', '50% 60%'],
  'san-pham': ['bai', 'kh02', 'Sản phẩm<br>& sách', 'Rượu xoa bóp · đường mía · siro atiso', C + 'san-pham.webp', '8% 50%'],
  'cong-viec': ['chieusinh', 'kh06', 'Khóa học<br>& workshop', 'Học để tự chăm sóc mình', T + 'cong-dao-tao-xa-640.webp', '50% 50%'],
  'hoc-xoa-bop': ['chieusinh', 'kh06', 'Học xoa bóp<br>bấm huyệt', 'Quảng Ngãi · Đà Nẵng · 2027', 'img/lop-thuc-hanh-1000.webp', '40% 50%'],
  'hoc-yoga': ['chieusinh', 'kh06', 'Yoga trị liệu<br>100 giờ', 'Đà Nẵng · khai giảng 01/2027', 'img/cong-dong/lop-k01-yoga-tri-lieu-2.webp', '60% 50%'],
  've-toi': ['triet', 'kh04', 'Về Thầy Nhơn', 'Nguyễn Quý Nhơn · Đức Nghiêm Trí', 'img/thay-nhon-bia-dt-1080.webp', '50% 62%'],
  'chung-nhan': ['nen', 'kh06', 'Chứng nhận<br>nghề nghiệp', 'Giấy phép số 802/QNG-GPHN', B + '25.webp', '50% 60%'],
  'khong-gian': ['bai', 'kh01', 'Sức khỏe<br>Tỉnh thức Việt', 'Không gian tự chăm sóc · miễn phí', 'img/app/tru/hoi-tho-2.webp', '50% 60%'],
  'nhat-ky': ['bai', 'kh04', 'Nhật ký<br>hành trình', 'Lớp học · Workshop · Phụng sự', T + 'cong-nhat-ky-xa-640.webp', '50% 40%'],
  'dat-lich': ['bai', 'kh02', 'Đặt lịch<br>chăm sóc', '8:00 đến 19:00 · Quảng Ngãi', 'img/thay-nhon-bia-dt-1080.webp', '50% 62%'],
  'dau-vai-gay-gian-co-nhe': ['bai', 'kh01', 'Giãn cổ vai gáy', '5 phút · khi ngồi lâu mỏi cổ', 'img/chin-dong-tac/7.webp', '50% 0%', 'Làm chậm, nhẹ. Không bẻ cổ.'],
  'tho-bung-cham-deu': ['bai', 'kh01', 'Thở bụng chậm', '4 phút · hít 4, ngừng 2, thở 6', S + 'tho.webp', '50% 50%', 'Thở nhẹ, không gắng sức.'],
  'danh-thuc-khop-cot-song': ['bai', 'kh01', 'Đánh thức khớp', '8 phút · buổi sáng, ngồi lâu', T + 'cong-tu-cham-soc-xa-640.webp', '45% 30%', 'Làm chậm, vừa sức mình.'],
  'ha-nhip-truoc-khi-ngu': ['bai', 'kh01', 'Thả lỏng<br>trước khi ngủ', '7 phút · trước giờ ngủ', 'img/chin-dong-tac/ngu.webp', '50% 50%'],
  'dieu-hoa-cang-thang-3-phut': ['bai', 'kh01', 'Dịu căng thẳng', '3 phút · làm ngay tại chỗ', B + '14.webp', '50% 60%'],
  'chin-dong-tac-buoi-sang': ['bai', 'kh01', 'Chín động tác<br>buổi sáng', 'Dưỡng sinh tại nhà · 15–20 phút', 'img/chin-dong-tac/bia-sang-dt.webp', '50% 12%'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  for (const [ten, [loai, khung, chu, phu, anh, vi, dan, nhan]] of Object.entries(O)) {
    if (process.argv[2] && process.argv[2] !== ten) continue;
    await chup(p, trang(...MAN.the, VE.the({ khung, chu, phu, anh: [anh, vi, ten === 'than-so-hoc' ? 'contain' : 'cover'], dan, nhan, mat: CO_MAT.includes(ten) }), loai), ...MAN.the, `${RA}${ten}.jpg`, 88);
  }
  await b.close();
})();
