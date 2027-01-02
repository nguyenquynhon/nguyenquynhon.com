// Ảnh đứng 1080×1350 cho bài Facebook, TikTok, lấy hình và chữ của chính bài trên web.
// Cách chạy: cd site && python3 -m http.server 8000, rồi: node anh-goc/xa-hoi/tao.js [tên ảnh]
const { chromium } = require('playwright');
const path = require('path');
const RA = path.join(__dirname, '../../site/assets/img/cong-dong/xa-hoi/');
// tên ảnh: [tiêu đề, dòng phụ, [[hình, tên, dòng nhỏ]…], lời dặn]
const O = {
  'tha-long-truoc-khi-ngu': ['Thả lỏng trước khi ngủ', '7 phút · trước giờ ngủ 20–30 phút', [['nam-ngua', 'Nằm ngửa', 'Kê gối mỏng dưới gối'], ['hit-vao', 'Hít vào 4 giây', 'Bụng nâng lên'], ['tho-ra', 'Thở ra 6 giây', '8 nhịp'], ['tha-long', 'Thả lỏng dần', 'Từ trán tới gót chân'], ['ngu', 'Còn nghĩ ngợi?', 'Quay về hơi thở']], 'Tắt bớt đèn, để điện thoại ra xa.'],
  'gian-co-vai-gay': ['Giãn cổ vai gáy', '5 phút · khi ngồi lâu mỏi cổ', [['ngoi-ghe', 'Ngồi thẳng', 'Chân chạm sàn'], ['nang-vai', 'Nâng vai, thả xuống', '5 lần'], ['gian-co', 'Nghiêng đầu', 'Mỗi bên 15–20 giây, 2 lượt'], ['thu-cam', 'Thu cằm về sau', '5 giây, 5 lần'], ['ap-gay', 'Áp tay ấm lên gáy', '20 giây']], 'Làm chậm, nhẹ. Không bẻ cổ kêu rắc.'],
  'quan-sat-hoi-tho': ['Hơi thở', 'Khởi đầu, và cũng là nơi trở về', [['sang-som', 'Mới thức dậy', 'Khi còn nằm'], ['com', 'Trước bữa trưa', 'Khi đã ngồi vào bàn'], ['ngu', 'Trước khi ngủ', 'Khi đã nằm yên']], 'Chỉ quan sát, không điều chỉnh.'],
  'danh-thuc-khop': ['Đánh thức khớp', '8 phút · buổi sáng hoặc khi ngồi lâu', [['xoay-co-tay', 'Xoay cổ tay, cổ chân', '8 vòng mỗi chiều'], ['xoay-vai', 'Xoay vai', 'Ra sau 8, ra trước 5'], ['xoay-hong', 'Xoay hông', '6 vòng mỗi chiều'], ['vuon-tay', 'Vươn tay, hạ xuống', '6 lần'], ['vung-tay', 'Vung tay nhẹ', '1 phút']], 'Đau gối, dễ ngã: đứng cạnh tường hoặc ngồi ghế.'],
  'diu-cang-thang': ['Dịu căng thẳng', '3 phút · làm ngay tại chỗ', [['chan', 'Hai chân chạm sàn', ''], ['mat', 'Nhìn 5 vật', ''], ['tai', 'Nghe 3 tiếng', ''], ['ban-tay', 'Chạm 1 thứ', ''], ['tho-phao', 'Thở phào', '3 lần'], ['hoi', 'Tự hỏi', 'Việc nhỏ nào cần làm ngay?']], 'Buồn lo kéo dài: gặp bác sĩ hoặc chuyên gia tâm lý.'],
  // ô thứ hai là chuỗi thay vì danh sách: một hình lớn ở giữa, kèm nhãn (bài văn hóa, tâm linh)
  'giai-ma-ban-do': ['Giải Mã<br>Bản Đồ Sức Khỏe', 'Năm con số – Năm góc nhìn về chính mình', 'assets/img/giai-ma/vong-nam-so.webp', 'Công cụ khám phá bản thân, không thay thế khám và điều trị y khoa.', 'Góc nhìn văn hóa · tâm linh'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('http://127.0.0.1:8000/404.html');
  for (const [ten, [chu, phu, o, dan, nhan]] of Object.entries(O)) {
    if (process.argv[2] && process.argv[2] !== ten) continue;
    await p.setContent(`<base href="http://127.0.0.1:8000/"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&display=swap">
<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:radial-gradient(circle at 50% 25%,#17492c,#0b2415);color:#fdf6e4;font-family:'Be Vietnam Pro',sans-serif;text-align:center;padding:56px 50px 60px;display:flex;flex-direction:column;justify-content:space-between}
.d{display:flex;align-items:center;justify-content:center;gap:16px;font-size:32px;font-weight:600;color:#f3cf73}.d img{width:68px}
h1{font-size:78px;line-height:1.15;font-weight:700;text-wrap:balance}p{font-size:36px;color:#e9dfc6;margin-top:12px}
.h{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.h div{width:310px;min-height:350px;border-radius:32px;background:#fbf4e2;color:#0f3d1f;padding:22px 16px;position:relative}
.h img{width:190px;height:190px}.h b{display:block;font-size:32px;line-height:1.2;text-wrap:balance}.h small{display:block;font-size:26px;line-height:1.3;color:#3d4a40;margin-top:6px;text-wrap:balance}
.h i{position:absolute;left:16px;top:16px;width:50px;height:50px;border-radius:50%;background:#0f3d1f;color:#fff;font:700 28px/50px 'Be Vietnam Pro'}
.h .lon{width:860px;height:auto}.nh{display:table;margin:0 auto 22px;padding:8px 28px;border:2px solid #f3cf73;border-radius:40px;font-size:32px}
.n{font-size:34px;font-weight:600;color:#f3cf73;text-wrap:balance}</style>
<div class="d"><img src="assets/an-tam-tai-nho-192.png">Thầy Nhơn – Yoga & YHCT</div><div><h1>${chu}</h1><p>${phu}</p></div>
<div class="h">${typeof o === 'string' ? `<img class="lon" src="${o}">` : o.map(([h, t, n], k) => `<div><i>${k + 1}</i><img src="assets/img/hinh/${h}.svg"><b>${t}</b><small>${n}</small></div>`).join('')}</div><div class="n">${nhan ? `<span class="nh">${nhan}</span>` : ''}${dan}</div>`, { waitUntil: 'networkidle' });
    const hong = await p.evaluate(async () => { await document.fonts.ready; return [...document.images].filter(i => !i.naturalWidth).map(i => i.src).concat(document.fonts.size ? [] : ['thiếu phông'], document.body.scrollHeight > 1350 ? ['tràn khung'] : []); });
    if (hong.length) console.log(ten, 'lỗi', hong);
    await p.screenshot({ path: `${RA}${ten}.jpg`, type: 'jpeg', quality: 88 });
  }
  await b.close();
})();
