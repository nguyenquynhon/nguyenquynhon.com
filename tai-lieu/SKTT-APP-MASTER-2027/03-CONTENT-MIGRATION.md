# 03 · CHUYỂN ĐỔI NỘI DUNG

Bảng đủ từng địa chỉ: [03a-BANG-URL.csv](03a-BANG-URL.csv), 438 dòng, sinh bằng `tao_bang_url.py`. **Cả 438 địa chỉ giữ nguyên**; "chuyển vị trí" chỉ là đổi lối vào trong app.

## 1. Phân loại

| Loại | Số trang | Gồm |
|---|---|---|
| Giữ nguyên | 86 (76 mở, 10 ẩn) | Trang web đang chạy |
| Chuyển vị trí | 277 (đều ẩn) | 166 trang thư viện, 111 trang lời nguyện |
| Cần chỉnh sửa | 19 (2 mở, 17 ẩn) | Trang chủ, app, quản trị, sổ tay, Một ngày tỉnh thức, quyền riêng tư… |
| Chưa đủ dữ liệu | 34 (ẩn) | 108 huyệt, 84 asana, 108 pháp lành, Bản đồ năng lượng |
| Để trong kho | 22 (ẩn) | Trang nhận diện cũ, thư mục tạm, thải độc |

### Cần xây mới

Màn chào ba lựa chọn · hồ sơ thân mật trên máy · màn Khám phá · trình phát audio · nhịp thở tùy chỉnh · tầng Trí của nhật ký · báo cáo tuần, quý, năm · kho nội dung quản trị · đăng nhập không mật khẩu.

## 2. Danh mục tài nguyên

| Tài nguyên | Có thật | Tình trạng | Hướng dùng |
|---|---|---|---|
| Năm trụ cột | 16 trang + 2 bài sáng, tối | Mở | Khám phá, Thực hành |
| Nền tảng chuyên môn | 9 trang | Mở | Khám phá |
| Triết lý Nhân Y Đạo | 11 trang | Mở | Khám phá |
| Bài thực hành có bước | 8 bài: 5 đã duyệt, 3 chờ duyệt | 5 mở | Thực hành |
| Bài trong app | 10 bài (5 bài trùng dòng trên) | Mở trong app | Thực hành |
| Nhật ký hành trình | 31 bài | Mở, trong máy chủ | Hôm nay |
| Tạng thể âm dương | 12 câu | Mở | Công cụ hiểu mình |
| Thần số sức khỏe | Đủ | Mở, có nhãn văn hóa | Công cụ hiểu mình |
| Bộ hỏi Đông y | Bản nháp | Chờ Thầy viết, duyệt | Chưa hiện |
| 108 lời nguyện | 108 lời đủ chữ | Ẩn, 0 audio | Thực hành |
| Đèn Minh Tâm | 50 bài suy ngẫm | Ẩn | Thư viện |
| Góc bài đọc | 66 bài: YHCT 15, Dưỡng sinh 15, Hiểu mình 15, Thiền 12, Đọc 9 | Ẩn | Thư viện |
| Tỉnh thức là gì | 7 bài | Ẩn | Thư viện |
| 108 huyệt | 12 bản nháp do Claude soạn, 12 hình | Chưa duyệt; 96 huyệt chưa có | Chưa hiện |
| 84 Asana | 84 tên gốc theo sách | Chưa có hướng dẫn, hình | Chưa hiện |
| 108 pháp lành | Khung chín nhóm | 0 pháp đã đăng | Chưa hiện |
| Câu tỉnh thức | 35 câu mẫu do Claude soạn, 11 trích dẫn có nguồn | 35 câu Thầy duyệt 02/01/2027, mỗi buổi một câu; Thầy sẽ gửi thêm | Hôm nay |
| Audio | 1 bản nhạc nền 3 phút | Chờ xác nhận nguồn | Nhạc nền |
| Video | 1 video thở 1 phút | Dùng được | Hơi thở |
| Giọng dẫn thiền, âm thanh thiên nhiên | **0** | Chưa có | Chưa hiện |

## 3. Cách mở lại 277 trang ẩn

Các trang này ẩn theo quyết định 21/12/2026. Chữ "tái sử dụng toàn bộ" trong đề án được hiểu là cho phép đưa trở lại, nhưng vẫn qua duyệt từng đợt:

1. **Đợt A**: 108 lời nguyện. Thầy gửi nguyên văn, ít rủi ro y tế.
2. **Đợt B**: 7 bài Tỉnh thức là gì, 12 bài Thiền, 15 bài Hiểu mình.
3. **Đợt C**: 50 bài Đèn Minh Tâm. Chỉ bài đọc, không kéo theo phần đóng góp.
4. **Đợt D**: YHCT, Dưỡng sinh, Đọc. Bài về ung thư, nhịn ăn, enzyme: Thầy đọc lại và đối chiếu quy định y tế trước.

Mỗi bài khi mở: bỏ `noindex`, xưng "Thầy Nhơn", phông và khung mới, rà bảy mục kiểm tra, rà trùng ý với trang đang mở. Trùng thì giữ bản đang mở.

## 4. Chuyển hướng

- Không đổi địa chỉ trang nào ở chặng 2 và 3, nên không thêm dòng `_redirects`.
- Giới hạn cần nhớ: đã dùng 969 dòng. Sau này gộp hai trang trùng thì 301 về bản giữ, không nối chuỗi hai lần chuyển.
- Địa chỉ `#` cũ trong app được đổi bằng bảng ở tệp 02, mục 3.
- Kiểm trước khi gộp: mọi địa chỉ trong 03a và cột nguồn của `_redirects` phải trả 200 hoặc 301 tới trang 200.

## 5. Nội dung chờ Thầy

| Việc | Mở khóa cho |
|---|---|
| Câu tỉnh thức bổ sung (35 câu đầu đã duyệt) | Thông điệp mỗi buổi |
| Đồng ý mở lại đợt A | Lời nguyện |
| Thu giọng dẫn thiền sáng, tối, thư giãn, từ bi, quan sát | Thiền có hướng dẫn |
| Duyệt 3 bài đang chờ (thở 4–6, vận động đều, thiền tối) | Thêm ba bài |
| Kỹ thuật thở bước ba, bộ hỏi Đông y, 12 huyệt Minh Đầu | Các mục đang để trống |
