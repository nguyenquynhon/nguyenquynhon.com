// Ảnh hiện ra khi gửi link lên Zalo, Facebook, Google (1200×630).
// Cách chạy: cd site && python3 -m http.server 8000, rồi: node anh-goc/og/tao.js [tên ảnh]
const { chromium } = require('playwright');
const path = require('path');
const RA = path.join(__dirname, '../../site/assets/img/og/');
const O = {  // số thứ tư true = của Học viện, dùng logo Sức khỏe Tỉnh thức Việt
  'cham-soc': ['Xoa bóp bấm huyệt', 'Quảng Ngãi · đặt lịch trước', ['xoa-bop', 'bam-huyet', 'ngam-chan', 'xong-hoi']],
  'cham-soc-duong-sinh': ['Chăm sóc & Dưỡng sinh', 'Từ đôi tay Thầy, đến sự tự chăm sóc của bạn', ['xoa-bop', 'ngam-chan', 'la', 'sach']],
  'suc-khoe-tu-than': ['Sức khỏe tự thân', 'Năm trụ cột · đủ Thân, Tâm, Trí', ['tho-bung', 'vung-tay', 'com', 'ngam-chan', 'thien']],
  'giai-ma': ['Giải mã bản đồ sức khỏe', 'Tên và ngày sinh kể gì về thân tâm bạn?', ['sen', 'tim', 'mat', 'bung', 'trang']],
  'am-duong': ['Tạng thể Âm hay Dương?', '12 câu hỏi · hiểu mình trước khi tập, khi ăn', ['nang', 'am-duong', 'nuoc-am', 'di-bo', 'com']],
  'hoi-tho': ['Hơi thở', 'Đi vào ba lớp Thân, Tâm, Trí', ['tho-bung', 'hit-vao', 'tho-ra', 'thien']],
  'van-dong': ['Vận động', 'Hiểu mình trước khi tập', ['kham', 'nang', 'am-duong', 'nha']],
  'an-uong': ['Ăn uống', 'Đủ lượng · Đúng lúc · Đúng tâm', ['com', 'dong-ho', 'rau', 'chap-tay']],
  'tam-hon': ['Hàm dưỡng tâm hồn', 'Chọn điều lành để nuôi tâm', ['khien', 'sach', 'thien', 'yeu-thuong']],
  'tu-duong-sinh': ['Tự dưỡng sinh', 'Sáng đánh thức · Tối lắng yên', ['sang-som', 'xoa-mat', 'ngam-chan', 'trang']],
  'duong-sinh-buoi-toi': ['Dưỡng sinh buổi tối', 'Làm ấm · Kéo giãn · Ngồi yên 5 phút', ['say-chan', 'keo-goi', 'nhan-su', 'thien', 'trang']],
  'triet-ly': ['Triết lý Nhân Y Đạo', 'Con người · Tri thức · Lối sống hòa hợp', ['yeu-thuong', 'sach', 'thien', 'la']],
  'nen-tang': ['Nền tảng chuyên môn', 'Y học cổ truyền và Yoga trị liệu làm gốc', ['kinh-lac', 'gian-co', 'tho-bung', 'la']],
  'thuc-hanh': ['Tự chăm sóc tại nhà', 'Bài tập 3 đến 8 phút', ['nang', 'thu-cam', 'tho-bung', 'thien', 'trang']],
  'an-toan': ['Tập sao cho an toàn', 'Khi nào dừng, khi nào gọi 115', ['khien', 'ngat', 'dau-nguc', 'benh-vien']],
  'san-pham': ['Sản phẩm & sách', 'Rượu bóp · đường mía · siro atiso', ['bam-huyet', 'nuoc-am', 'la', 'sach']],
  'cong-viec': ['Khóa học & workshop', 'Học để tự chăm sóc mình', ['giang-vien', 'hoc-vien', 'xoa-bop', 'tot-nghiep']],
  'hoc-xoa-bop': ['Học xoa bóp bấm huyệt', 'Quảng Ngãi 01/2027 · Đà Nẵng 03/2027', ['bam-huyet', 'xoa-bop', 'hoc-vien', 'tot-nghiep']],
  'hoc-yoga': ['Học Yoga trị liệu 100 giờ', 'Đà Nẵng · khai giảng 01/2027', ['gian-co', 'cot-song', 'giang-vien', 'tot-nghiep']],
  'dat-lich': ['Đặt lịch chăm sóc', '8:00 đến 19:00 · Quảng Ngãi', ['lich', 'dong-ho', 'chap-tay']],
  'dau-vai-gay-gian-co-nhe': ['Giãn cổ vai gáy', '5 phút · khi ngồi lâu mỏi cổ', ['xoay-vai', 'vuon-tay', 'thu-cam', 'ap-gay']],
  'tho-bung-cham-deu': ['Thở bụng chậm', '4 phút · hít 4, ngừng 2, thở 6', ['thien', 'tho-bung', 'hit-vao', 'tho-ra']],
  'danh-thuc-khop-cot-song': ['Đánh thức khớp', '8 phút · buổi sáng, ngồi lâu', ['nang', 'xoay-co-tay', 'xoay-vai', 'xoay-hong']],
  'ha-nhip-truoc-khi-ngu': ['Thả lỏng trước khi ngủ', '7 phút · trước giờ ngủ', ['trang', 'nam-ngua', 'tho-ra', 'ngu']],
  'dieu-hoa-cang-thang-3-phut': ['Dịu căng thẳng', '3 phút · làm ngay tại chỗ', ['chan', 'mat', 'tai', 'tho-phao']],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('http://127.0.0.1:8000/404.html');
  for (const [ten, [chu, phu, hinh, hv]] of Object.entries(O)) {
    if (process.argv[2] && process.argv[2] !== ten) continue;
    await p.setContent(`<base href="http://127.0.0.1:8000/"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap">
<style>*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;background:radial-gradient(circle at 50% 30%,#17492c,#0b2415);color:#fdf6e4;font-family:'Be Vietnam Pro',sans-serif;text-align:center;padding:44px 60px;display:flex;flex-direction:column;justify-content:space-between}
.d{display:flex;align-items:center;justify-content:center;gap:16px;font-size:30px;font-weight:600;color:#f3cf73}.d img{width:64px}
h1{font-size:76px;line-height:1.15;font-weight:700}p{font-size:36px;color:#e9dfc6;margin-top:12px}
.h{display:flex;justify-content:center;gap:26px}.h span{width:196px;height:196px;border-radius:36px;background:#fbf4e2;display:grid;place-items:center}.h img{width:150px;height:150px}</style>
<div class="d">${hv ? '<img src="assets/logo-sktt-dia-192.webp" style="width:104px">Học viện Sức khỏe Tỉnh thức Việt' : '<img src="assets/dau-nyd-192.png">Thầy Nhơn – Nhân Y Đạo'}</div><div><h1>${chu}</h1><p>${phu}</p></div>
<div class="h">${hinh.map(h => `<span><img src="assets/img/hinh/${h}.svg"></span>`).join('')}</div>`, { waitUntil: 'networkidle' });
    const hong = await p.evaluate(async () => { await document.fonts.ready; return [...document.images].filter(i => !i.naturalWidth).map(i => i.src).concat(document.fonts.size ? [] : ['thiếu phông']); });
    if (hong.length) console.log(ten, 'thiếu', hong);
    await p.screenshot({ path: `${RA}${ten}.jpg`, type: 'jpeg', quality: 84 });
  }
  await b.close();
})();
