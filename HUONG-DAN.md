# Website nguyenquynhon.com · Hướng dẫn cài đặt, xem trước và chỉnh sửa

Đây là website tĩnh: chỉ gồm các file HTML, CSS, JS và ảnh, không cần cơ sở dữ liệu. Ưu điểm là nhanh, an toàn, và lưu trữ (hosting) miễn phí.

## 1. Cấu trúc thư mục

```
site/
├── index.html            Trang chủ
├── ve-nha.html           Cửa 01 · Về nhà (vòng thở 1 phút + 5 câu hỏi tự soi)
├── tinh-thuc.html        Cửa 02 · Tỉnh thức (câu chuyện, pháp danh)
├── y-dao.html            Cửa 03 · Y đạo (triết lý, phương pháp, bằng cấp)
├── thuc-hanh.html        Cửa 04 · Thực hành (lớp 7/21/30 ngày + form đăng ký)
├── dong-hanh.html        Cửa 05 · Đồng hành (dịch vụ, đặt lịch, bản đồ)
├── bai-viet.html         Danh sách bài viết
├── bai-viet/tho-4-6.html Bài viết mẫu
└── assets/
    ├── style.css         Màu sắc, phông chữ, bố cục
    ├── main.js           Menu điện thoại, vòng thở, biểu mẫu
    ├── logo.svg          Logo Tỉnh thức nở hoa
    └── img/              Ảnh thật lấy từ Google Drive
build.py                  Bộ tạo trang (dùng khi cần đổi cấu trúc nhiều trang)
```

## 2. Xem trước trên máy tính

**Cách nhanh nhất:** giải nén file zip, mở thư mục `site`, bấm đúp vào `index.html`. Trang mở trong trình duyệt.

**Cách giống web thật (khuyên dùng):** cần Python (máy Mac có sẵn).
1. Mở ứng dụng Terminal.
2. Gõ `cd ` (có dấu cách), kéo thả thư mục `site` vào cửa sổ Terminal, bấm Enter.
3. Gõ `python3 -m http.server 8000` rồi Enter.
4. Mở trình duyệt, vào `http://localhost:8000`.
5. Xem trên điện thoại: điện thoại và máy tính cùng mạng Wi-Fi, vào `http://<địa-chỉ-IP-máy-tính>:8000`.

## 3. Chỉnh sửa

Nên dùng **Visual Studio Code** (miễn phí) để mở thư mục `site`.

| Muốn sửa | Mở file | Tìm |
|---|---|---|
| Câu chữ trên một trang | file `.html` của trang đó | Đoạn chữ cần sửa, gõ lại rồi lưu |
| Màu sắc toàn trang | `assets/style.css` | Các dòng `--nen`, `--chu`, `--vang` ở đầu file |
| Số điện thoại, email | `assets/main.js` (mục CAI_DAT) và chân trang mỗi file `.html` | `0915` hoặc `ducnghiemtri` |
| Thay ảnh | `assets/img/` | Chép ảnh mới đè lên ảnh cũ, giữ nguyên tên file |

**Ô màu vàng nhạt có chữ nghiêng** `[Quý Nhơn bổ sung: …]` là chỗ cần Thầy viết nội dung thật: câu chuyện bệnh và chuyển hoá, lịch lớp, học phí, giờ mở cửa. Viết xong, xoá chữ `cho` trong `class="cho"` để ô màu biến mất.

**Lưu ý về `build.py`:** file này tạo lại toàn bộ các trang. Nếu Thầy đã sửa trực tiếp file `.html`, đừng chạy lại `build.py`, vì nó sẽ ghi đè. Khi cần đổi lớn (thêm cửa, đổi menu), hãy gửi Claude cả thư mục.

### Thêm bài viết mới
1. Chép `bai-viet/tho-4-6.html` thành file mới, ví dụ `bai-viet/ten-bai-moi.html` (không dấu, nối bằng gạch ngang).
2. Sửa tiêu đề, ảnh, nội dung trong file mới.
3. Mở `bai-viet.html`, chép một khối `<a class="the anh-tren …">…</a>` và sửa đường dẫn, tiêu đề, mô tả.

## 4. Các phần tương tác (giai đoạn 1)

| Phần | Ở đâu | Sửa nội dung |
|---|---|---|
| **Thắp đèn tâm** | Màn đầu trang chủ. Khách chạm và giữ 4 giây, mặt trời vàng sáng dần, hiện tên Đức Nghiêm Trí | `build.py`, mục `THAP_DEN` |
| **Hành trình lật trang** | Trang chủ và cửa Tỉnh thức. 5 chương, lật bằng mũi tên, chấm tròn, phím ← → hoặc vuốt | `build.py`, mục `CHUONG` (số, tên chương, ảnh, nội dung) |
| **Bảng tin** | Hiện một lần mỗi lượt vào trang chủ, sau khi khách thắp đèn | `build.py`, mục `BANG_TIN` |
| **Âm thanh nền** | Nút sóng nhạc cạnh menu | Chép file vào `assets/am-thanh/nen.mp3` (đúng tên). Chưa có file thì nút báo "Âm thanh nền sẽ có sớm" |

Sửa trong `build.py` xong thì chạy `python3 build.py` để tạo lại các trang.

## 4b. Biểu mẫu đăng ký

Hiện tại nút **Gửi đăng ký** mở ứng dụng email của khách với nội dung điền sẵn gửi tới ducnghiemtri@gmail.com. Nút **Gửi qua Zalo** chép nội dung và mở Zalo 0915.472.315.

Để khách bấm gửi là Thầy nhận email ngay, không cần mở ứng dụng:
1. Đăng ký miễn phí tại formspree.io bằng ducnghiemtri@gmail.com.
2. Tạo form mới, chép địa chỉ dạng `https://formspree.io/f/xxxxxxx`.
3. Mở `assets/main.js`, dán vào dòng `formEndpoint: ''` giữa hai dấu nháy, lưu lại.

## 5. Đưa website lên mạng (khuyên dùng Cloudflare Pages hoặc Netlify, miễn phí)

**Netlify (dễ nhất):**
1. Tạo tài khoản tại netlify.com.
2. Vào mục *Sites*, kéo thả cả thư mục `site` vào ô *Deploy manually*. Vài giây sau có địa chỉ dạng `ten-ngau-nhien.netlify.app`.
3. Vào *Domain settings* → *Add custom domain* → nhập `nguyenquynhon.com`, làm theo hướng dẫn trỏ tên miền (sửa DNS tại nơi Thầy mua tên miền).
4. Mỗi lần sửa xong, kéo thả lại thư mục `site` để cập nhật.

**Khi nào nên chuyển sang WordPress?** Khi Thầy muốn tự đăng bài hằng ngày qua giao diện quản trị mà không đụng tới file. Giao diện và màu sắc hiện tại có thể chuyển sang WordPress sau.

## 6. Việc cần làm trước khi ra mắt
- [ ] Viết nội dung các ô `[Quý Nhơn bổ sung]`.
- [ ] Kiểm tra lại toàn bộ thông tin bằng cấp, dịch vụ.
- [ ] Bật Formspree cho biểu mẫu.
- [ ] Trỏ tên miền nguyenquynhon.com (tên miền duy nhất; thaynhontrilieu.vn đã ngừng).
- [ ] Xem thử trên ít nhất 2 điện thoại khác nhau.
