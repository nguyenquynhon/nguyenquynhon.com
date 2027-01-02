# 04 · TRẢI NGHIỆM NGƯỜI DÙNG

Mô hình: khách dùng ngay, riêng tư trước, không mật khẩu. Khi tệp này được duyệt, nó **thay** đoạn "vào app phải đăng ký đủ thông tin và chọn vai trò" (sáng 02/01/2027).

## 1. Ba mức kết nối

| | Khách tự do | Hồ sơ trên máy | Thành viên |
|---|---|---|---|
| Cần gì | Không gì cả | Một tên gọi, tùy thích | Email đã xác nhận |
| Dùng được | Mọi tài nguyên miễn phí | Thêm lời chào theo tên | Thêm đồng bộ, học viện, hỏi Thầy |
| Dữ liệu ở đâu | Trên máy | Trên máy | Máy chủ, chỉ phần đã chọn |
| Có phải tài khoản không | Không | **Không**, giao diện không gọi là "đã đăng nhập" | Có |

## 2. Luồng lần đầu

```mermaid
flowchart TD
  A[Mở app] --> B{Đã chào trên máy này?}
  B -->|rồi| H[Hôm nay]
  B -->|chưa, mở từ link một bài| L[Vào thẳng bài ấy] -.->|lần sau| B
  B -->|chưa| C[Chúng tôi có thể gọi bạn là gì?]
  C -->|Bắt đầu hành trình của tôi| D[Ghi tên, xưng hô] --> H
  C -->|Khám phá tự do| K[Khám phá]
  C -->|Tôi muốn kết nối sâu hơn| E[Nói rõ lợi ích, dữ liệu lưu gì] -->|đồng ý| X[Email, mã xác nhận] --> H
  E -->|để sau| H
  X -->|lỗi, hủy| H
```

Màn chào gồm câu hỏi, dòng "Bạn có thể sử dụng bất kỳ tên gọi nào khiến mình cảm thấy thoải mái.", một ô tên, hàng xưng hô, ba nút. Hiện đúng một lần; đóng cũng tính là đã chào. Mở lại ở Của tôi → Tên gọi.

Xưng hô: Bạn (mặc định) · Anh · Chị · Cô · Chú · Bác · Thầy · Sư cô · tự ghi. Thầy, Sư cô là phần thêm vì có người dùng là Tăng Ni; Thầy Nhơn có thể bỏ.

## 3. Lời chào

| Giờ trên máy | Có tên | Không tên |
|---|---|---|
| 4–10 giờ | Ngày mới an lành, chị An! | Ngày mới an lành! |
| 11–12 giờ | Chào buổi trưa, chị An! | Chào buổi trưa! |
| 13–17 giờ | Chào buổi chiều, anh Minh! | Chào buổi chiều! |
| 18–3 giờ | Buổi tối bình an, cô Hương! | Buổi tối bình an! |

- "Bạn" + tên: "Thân chào An". Chỉ có xưng hô: "Ngày mới an lành, chị!".
- Tên từ hai chữ giữ nguyên người dùng gõ, không tự cắt. Pháp danh: "Diệu An" không thành "An".
- Tên tối đa 40 ký tự, hiển thị như chữ thường, không chạy mã. Không đoán giới tính.

## 4. Luồng hằng ngày

1. **Tập**: Hôm nay → Bắt đầu → màn yên tĩnh → xong → "Thấy thế nào?" (bỏ qua được) → "Ghi vào nhật ký?" (hỏi lần đầu, nhớ lựa chọn).
2. **Ghi nhanh**: bốn chạm trên Hôm nay (ngủ, năng lượng, cảm xúc, cơ thể), tự lưu. Mở rộng mới thấy ba tầng.
3. **Lưu bài**: chạm Lưu → lưu trên máy ngay. Không mời đăng ký xen ngang.
4. **Mời kết nối**: chỉ hiện trong Của tôi, khi bấm đồng bộ, học viện, hoặc hỏi Thầy.

## 5. Trạng thái giao diện

| Trạng thái | Cách hiện |
|---|---|
| Đang tải | Khung xám nhẹ, không vòng xoay quá 300 ms |
| Chưa có dữ liệu | Một câu và một nút. "Chưa có ngày nào được ghi. Ghi vài nét hôm nay?" |
| Mất mạng | Dải nhỏ "Đang dùng ngoại tuyến". Phần cần mạng mờ đi, nói lý do |
| Chưa có audio | Không hiện mục ấy |
| Đã xong bài hôm nay | Dấu nhẹ "Đã tập", vẫn tập lại được |
| Chờ đồng bộ | "Còn 2 ngày chưa gửi", có nút gửi lại |
| Chỉ trên máy | "Chỉ lưu trên máy này" cạnh mỗi nơi ghi chép |

## 6. Tình huống lỗi

| Tình huống | Xử lý |
|---|---|
| Trình duyệt chặn lưu, duyệt ẩn danh | Vẫn dùng đủ, báo "Máy này không cho lưu" một lần |
| Bộ nhớ đầy | Giữ bản cũ, báo, mời xuất dữ liệu |
| Dữ liệu trên máy hỏng | Cất bản hỏng sang khóa khác, không ghi đè, mở bằng bản trống |
| Mã hết hạn, sai | Nói rõ, cho gửi lại sau 60 giây; nhật ký trên máy không mất |
| Mở link đăng nhập bằng trình duyệt khác app đã cài | Ưu tiên **mã số** gõ vào app, không chỉ dựa vào link |
| Hai máy sửa cùng một ngày | Gộp bài tập; ô khác lấy bản sau. Đã có sẵn và có kiểm thử |
| Người khác đăng nhập cùng máy | Hỏi trước, không trộn nhật ký hai người |
| Từ chối đồng bộ | App chạy như cũ, không hỏi lại mỗi lần mở |
| Đổi múi giờ | Theo ngày trên máy lúc ghi |
| Mở trong Zalo, Facebook | Dùng được; muốn cài thì chỉ cách mở trình duyệt |
