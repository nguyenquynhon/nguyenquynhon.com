# 10 · KIỂM THỬ, PHÁT HÀNH, KHÔI PHỤC

Chưa chạy; dùng cho từng chặng. Mỗi dòng ghi ngày, máy, kết quả thật.

## 1. Trước khi trình Thầy

- [ ] Nhánh riêng, PR để nháp, mô tả đủ: tệp đổi, xong gì, chưa xong gì, kết quả kiểm, rủi ro.
- [ ] `node --test kiem-thu/thuc-hanh/*.test.mjs` đạt hết; có bài kiểm mới cho phần mới.
- [ ] Bản xem thử mở được trên điện thoại Thầy, không dùng dữ liệu thật của người khác.
- [ ] Bảy mục tự phản biện trong bộ nhớ dự án.

Bản xem thử: bản dựng nhánh trên Cloudflare hiện luôn báo đỏ. Cách tạm: trang xem thử riêng chỉ người có link mở được, dữ liệu nằm trên máy. Chặng 2 sẽ tìm cách dựng một Worker xem thử riêng, tách hẳn dữ liệu thật; tạo mới trong Cloudflare cần Thầy đồng ý.

## 2. Mười lăm ca của đề án

| # | Ca | Đạt khi | Chặng | Kết quả |
|---|---|---|---|---|
| 1 | Người mới không đăng ký | Mở, tập, ghi được; không gửi gì tới máy chủ ngoài lấy bài | 2 | ☐ |
| 2 | Chỉ nhập biệt danh | Lời chào đúng; không ghi là đã đăng nhập | 2 | ☐ |
| 3 | Đổi xưng hô | Đổi ngay mọi màn | 2 | ☐ |
| 4 | Tạo tài khoản tùy chọn | Ô đồng ý trống sẵn; từ chối vẫn dùng được | 5 | ☐ |
| 5 | Đăng nhập không mật khẩu | Mã đúng, sai, hết hạn, gửi lại | 5 | ☐ |
| 6 | Thiền | Chuông, dừng, tiếp, giây thật | 3 | ☐ |
| 7 | Ghi nhật ký | Dưới 60 giây, tự lưu | 3 | ☐ |
| 8 | Xem lại | Số liệu khớp, ngày trống để trống | 3 | ☐ |
| 9 | Xuất, xóa | Xuất rồi nhập lại giống hệt; xóa xong máy chủ trả rỗng | 3, 5 | ☐ |
| 10 | Mất mạng | Mở, tập, ghi; có mạng lại gửi đủ | 3, 6 | ☐ |
| 11 | Cài ra màn hình chính | iPhone Safari, Android Chrome | 6 | ☐ |
| 12 | Cập nhật bản | Dữ liệu v1 còn nguyên; không tải lại giữa buổi thiền | 2, 6 | ☐ |
| 13 | iOS và Android thật | Bảng tệp 09 | 6 | ☐ |
| 14 | Địa chỉ cũ | 438 trang và mọi dòng chuyển hướng đúng | mỗi chặng | ☐ |
| 15 | Quyền, bảo mật | Đổi mã người trong yêu cầu vẫn không đọc được của người khác; biên tập viên bị từ chối ở đơn đặt lịch, nhật ký | 4, 5 | ☐ |

Chất lượng: ☐ Lighthouse ≥ 90 ☐ WCAG 2.2 AA ☐ không tràn ngang 320–430 ☐ mọi nút chạy ☐ không lỗi JavaScript ☐ không khóa bí mật trong mã ☐ không dữ liệu sức khỏe trong log ☐ không số liệu giả.

## 3. Phát hành

1. Thầy xem bản thử và nhắn "duyệt chặng N" trong luồng này.
2. Lấy `main` mới nhất, gộp bằng merge, chạy lại kiểm thử.
3. Gắn mốc `truoc-chang-N`; chặng 4, 5 xuất thêm dữ liệu.
4. Gộp PR. Cloudflare tự đưa lên trong vài phút.
5. Kiểm web thật: trang chủ, app, đặt lịch, quản trị, năm địa chỉ cũ bất kỳ.
6. Báo Thầy: đã xong, chưa xong, rủi ro còn lại.

## 4. Khôi phục

| Sự cố | Làm gì |
|---|---|
| Giao diện hỏng | Cloudflare → Workers → nguyenquynhon-com → Deployments → chọn bản trước → Rollback. Sau đó gộp PR đảo ngược |
| App kẹt bản cũ | Đưa lên `sw.js` gỡ bộ nhớ đệm |
| Dữ liệu sai | Ngừng ghi, lấy mốc thời gian trước sự cố, khôi phục trong vòng 30 ngày. Việc này mất các đơn ghi sau mốc, nên xuất bản hiện tại trước |
| Nội dung đăng nhầm | Quản trị → bài → Lưu trữ, hoặc mở bản cũ |
| Lộ mật khẩu quản trị | Thầy đổi Secret trong Cloudflare; mọi phiên cũ tự mất |

Bảng `phien` quản trị gắn với mật khẩu nên đổi mật khẩu là đăng xuất mọi nơi. Không quay Cloudflare về bản trước một migration Durable Object mới khi chưa kiểm khả năng tương thích.

## 5. Bảo trì

| Khi nào | Việc |
|---|---|
| Mỗi tuần | Xem đơn, câu hỏi; duyệt bài chờ |
| Mỗi tháng | Xuất nội dung; thử cài app trên một máy; xem mức dùng Cloudflare |
| Mỗi quý | Thử khôi phục trên bản xem thử; rà quyền tài khoản; đối chiếu quy định y tế |
| Trước 03/12/2029 | Gia hạn tên miền |
