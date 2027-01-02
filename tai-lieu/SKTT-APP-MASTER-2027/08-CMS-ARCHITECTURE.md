# 08 · QUẢN TRỊ NỘI DUNG

## 1. Chọn cách làm

| | Mở rộng `/quan-tri/` đang có | CMS ngoài lưu vào GitHub | Dịch vụ CMS thuê |
|---|---|---|---|
| Chi phí | 0 đồng | 0 đồng | Thường có gói miễn phí, lên gói trả tiền khi lớn |
| Thầy đăng từ điện thoại | Được, một đăng nhập | Cần tài khoản GitHub | Thêm một tài khoản |
| Lên web sau khi bấm | Ngay | Chờ dựng lại web | Chờ dựng lại hoặc nối thêm |
| Hợp quy tắc "một đăng nhập quản trị" | Có | Không | Không |

**Đề nghị: mở rộng `/quan-tri/`.** Mẫu đã có và đang chạy: 108 pháp lành có soạn, chờ duyệt, đăng, lưu bản cũ, xem thử; 84 Asana có ảnh và xuất JSON; máy chủ điền bài vào khuôn trang khi có người mở.

## 2. Mô hình

```mermaid
flowchart LR
  S[Biên tập viên soạn] --> D[Nháp] --> C[Chờ duyệt]
  C -->|trả lại, kèm lý do| D
  C -->|Kiểm duyệt chuyên môn| V[Đã duyệt]
  V -->|đăng ngay hoặc tới ngày hẹn| X[Đang hiện]
  X -->|sửa| D2[Bản nháp mới, bản cũ vẫn hiện] --> C
  X --> L[Lưu trữ]
```

```sql
-- Durable Object mới "NoiDung" (migration v7)
CREATE TABLE noi_dung (
  id TEXT PRIMARY KEY, loai TEXT NOT NULL, slug TEXT NOT NULL, tieu_de TEXT NOT NULL, mo_ta TEXT NOT NULL DEFAULT '',
  danh_muc TEXT, chu_de TEXT NOT NULL DEFAULT '[]', tac_gia TEXT, nguoi_duyet TEXT, duyet_luc INTEGER,
  nguon TEXT NOT NULL DEFAULT '[]', trang_thai TEXT NOT NULL DEFAULT 'nhap', hen_luc INTEGER, dang_luc INTEGER, sua_luc INTEGER NOT NULL,
  anh TEXT, lien_quan TEXT NOT NULL DEFAULT '[]', an_toan TEXT NOT NULL DEFAULT '', phi TEXT NOT NULL DEFAULT 'mien_phi',
  than TEXT NOT NULL DEFAULT '{}', UNIQUE (loai, slug));
CREATE TABLE nd_ban (stt INTEGER PRIMARY KEY, id TEXT, luc INTEGER, ai TEXT, du_lieu TEXT);   -- bản cũ
CREATE TABLE nd_so (stt INTEGER PRIMARY KEY, luc INTEGER, ai TEXT, viec TEXT, id TEXT);       -- sổ việc
```

`than` giữ ô riêng theo loại: bài thực hành có bước, thời lượng, dấu hiệu dừng; huyệt có vị trí; câu hỏi có đáp án.

## 3. Mười bốn loại

| Loại | Hiện nằm ở | Bước chuyển |
|---|---|---|
| Nhật ký hành trình, sự kiện | Máy chủ CongDong, tệp sự kiện | Giữ, nối vào danh sách chung |
| Pháp lành · Asana | Máy chủ riêng | Giữ |
| Thông điệp mỗi ngày · lời nguyện · huyệt · bài đọc | JSON trong `noi-dung/` | Đưa vào trước |
| Bài thực hành | JSON và trong `build.py` | Đưa vào sau, có bản đối chiếu |
| Bộ câu hỏi | `build.py`, JSON | Đưa chữ, không đưa cách tính |
| Khóa học, tài liệu | `build.py`, `app_tai_lieu` | Giữ kho tài liệu, không để trong mã |
| Audio, video, hình | Trong kho mã | Tệp mới lên R2; hình cũ để yên |
| Trang năm trụ cột, chuyên môn | `build.py` | Để cuối, chỉ chuyển khi Thầy hay sửa |

`build.py` vẫn là nguồn của trang cũ trong lúc chuyển. Mỗi bài chỉ có một nguồn tại một thời điểm.

## 4. Quy tắc đăng

- Không đủ ô bắt buộc thì nút Đăng mờ và nói thiếu gì. Bài thực hành, huyệt, asana bắt buộc có người duyệt, lưu ý an toàn, dấu hiệu dừng.
- Bài do AI soạn mang nhãn "Bản nháp AI" trong quản trị, không tự chuyển trạng thái. Không ghi đè bài đã duyệt.
- Hẹn ngày: so giờ Việt Nam lúc có người mở, không cần máy hẹn giờ.
- Thông điệp mỗi ngày: lịch theo ngày, tháng, chủ đề. Ngày không xếp thì xoay vòng câu **đã duyệt**.
- `phi` chỉ là nhãn để dành. Giai đoạn này máy chủ không khóa theo nhãn ấy.

## 5. Vai trò

| Vai | Soạn | Duyệt chuyên môn | Đăng | Quản lý người | Xem phần sức khỏe |
|---|---|---|---|---|---|
| Chủ sở hữu | ✓ | ✓ | ✓ | ✓ | Chỉ phần được chia sẻ, và đơn đặt lịch |
| Quản trị viên | ✓ | — | ✓ bài đã duyệt | — | — |
| Kiểm duyệt chuyên môn | ✓ | ✓ | — | — | — |
| Biên tập viên | ✓ | — | — | — | — |
| Thành viên | — | — | — | — | Của mình |

Ba tài khoản hiện nay: Admin → Chủ sở hữu, Support1, Support2 → Biên tập viên (giữ thêm quyền đăng bài Nhật ký hành trình đang có). Thầy Nhơn là người kiểm duyệt chuyên môn cho tới khi chỉ định người khác.

## 6. Màn hình

Điện thoại trước: danh sách có lọc trạng thái → một bài, từng phần gập lại → Xem thử → Gửi duyệt hoặc Đăng. Tự lưu nháp. Nút tải ảnh tự thu nhỏ; audio tải lên hiện thời lượng và nghe thử.

## 7. Sao lưu nội dung

Nút "Tải toàn bộ nội dung" ra JSON, và một bản mỗi tuần vào R2. Tách khỏi dữ liệu người dùng.
