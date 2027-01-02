# 05 · HỆ THỐNG THIẾT KẾ

Áp cho cổng chào và năm khu, ở `/` và `/app/` (Thầy chốt 02/01/2027). Các trang nội dung theo "TN – Tĩnh Mộc 2027"; hai bảng màu cùng họ giấy ngà, xanh tùng, son nên đi liền nhau được.

## 1. Màu

| Biến | Mã | Dùng cho |
|---|---|---|
| `--kg-nen` | `#F7F3EB` | Nền |
| `--kg-the` | `#FFFCF6` | Thẻ |
| `--kg-chinh` | `#263E32` | Nút chính, tiêu đề, mục đang mở |
| `--kg-phu` | `#68866A` | Hình, viền, mảng màu |
| `--kg-phu-chu` | `#4F6B52` | Chữ phụ màu xanh (thêm) |
| `--kg-xanh-nhat` | `#E2E9DF` | Mảng nhấn nhẹ |
| `--kg-be` | `#E9DFCF` | Mảng ấm, đường kẻ |
| `--kg-vang` | `#B59A70` | Trang trí |
| `--kg-vang-chu` | `#7A6138` | Chữ nhỏ màu vàng (thêm) |
| `--kg-do` | `#963D32` | Cảnh báo, 115 |
| `--kg-chu` | `#303530` | Chữ |

Tương phản đã tính (cần 4,5 cho chữ thường, 3 cho chữ lớn và biểu tượng):

| Màu chữ | trên nền | trên thẻ | Kết luận |
|---|---|---|---|
| `#303530` | 11,3 | 12,2 | Đạt |
| `#263E32` | 10,4 | 11,3 | Đạt |
| `#963D32` | 6,3 | 6,8 | Đạt |
| `#68866A` | 3,6 | 3,9 | **Không dùng cho chữ thường** |
| `#B59A70` | 2,4 | 2,6 | **Không viết chữ, không làm biểu tượng có nghĩa** |
| `#4F6B52` | 5,3 | 5,8 | Đạt; trên `#E9DFCF` chỉ 4,48 nên không dùng ở đó |
| `#7A6138` | 5,3 | 5,7 | Đạt; trên `#E9DFCF` chỉ 4,43 nên không dùng ở đó |

Chế độ tối (màn thiền, tập, và tùy chọn chung): nền `#16231D`, thẻ `#20322A`, chữ `#EFE9DC`, nhấn `#C9B48C`. Tính lại tương phản khi dựng.

## 2. Chữ

- **Lora**: lời chào, tiêu đề lớn, thông điệp. **Be Vietnam Pro**: mọi chỗ khác. App không dùng họ thứ ba.
- Trang đọc trên web giữ phông theo chủ đề đã chốt 02/01/2027 (đề nghị Q4).
- Cỡ: lời chào 26, tiêu đề màn 22, tiêu đề thẻ 18, nội dung 17, chữ phụ 15. Không dưới 14, trừ nhãn thanh dưới 12.5. Giãn dòng 1,5.
- Hai phông để sẵn trên web mình, gồm phần tiếng Việt. Kiểm chuỗi: "Nguyễn Quý Nhơn, thở nhẹ, ngủ yên, dưỡng sinh, khuỷu tay, ẳ ẵ ặ ễ ự ỹ".

## 3. Khoảng cách, hình khối

4 · 8 · 12 · 16 · 24 · 32. Lề màn 16. Bo góc 12 (nút), 16 (thẻ), 20 (thẻ lớn). Bóng `0 2px 12px rgb(38 62 50 / .08)`. Vùng chạm tối thiểu 44×44, cách nhau 8. Biểu tượng nét 1,8 cùng một bộ, luôn có chữ đi kèm. Hình màu quen thuộc ở `assets/img/hinh/` dùng trong bài tập.

## 4. Màn Hôm nay

| Thứ tự | Khối | Cao khoảng | Ghi chú |
|---|---|---|---|
| A | Đầu trang: ấn triện, lời chào đúng tên khách, thông báo, hồ sơ | 56 | Chuông mở danh sách tin; không xin quyền thông báo |
| B | Ngày dương, âm · lời chào | 76 | |
| C | Thông điệp: ảnh thiên nhiên, một câu | 168 | Nút nghe chỉ khi có audio |
| D | **Một ngày tỉnh thức**: bài, phút, Bắt đầu | 112 | Nút đậm duy nhất |
| F' | Cảm nhận nhanh: một hàng ba mức (khỏe, vừa, mệt) | 110 | Ba mức để dữ liệu cũ vẫn đọc được |
| — | *Hết màn đầu ở 390×844* | | |
| E | Năm trụ cột: một hàng ngang | 120 | |
| F | Mở rộng nhật ký | — | |
| G | Công cụ hiểu mình | — | Bản đồ, Thể trạng, Thư viện |
| H | Góc Thầy Nhơn: ảnh 64px, một lời, link hồ sơ | 120 | Không chiếm màn đầu |
| I | Thông tin mới: tối đa 3 | — | Hết hạn tự ẩn |

Một điểm khác đề án: hàng "Cảm nhận nhanh" (F) đưa lên trước E, vì mục 5 của đề án yêu cầu màn đầu cho thấy ngay chỗ ghi sức khỏe. Máy 360×640: ảnh ở C thấp còn 96.

```
┌──────────────────────────────┐
│ ◍ Sức khỏe Tỉnh thức Việt 🔔 ◯ │
│ Thứ bảy 2/1 · 25 tháng 11 âm │
│ Ngày mới an lành, chị An!    │
│ ┌──────────────────────────┐ │
│ │ [ảnh]  Một câu hôm nay   │ │
│ └──────────────────────────┘ │
│ ┌ Một ngày tỉnh thức ──────┐ │
│ │ Quan sát hơi thở · 3 phút│ │
│ │ [     Bắt đầu     ]      │ │
│ └──────────────────────────┘ │
│ Trong người thấy sao? ○○○○○  │
├──────────────────────────────┤
│ Hôm nay Khám phá ⬤ Nhật ký … │
└──────────────────────────────┘
```

Ngày âm do app tự tính.

## 5. Thành phần dùng chung

`kg-dau` đầu trang · `kg-the` thẻ · `kg-nut` (chính, viền, chữ) · `kg-chon` nút chọn có `aria-pressed` · `kg-muc` hàng có mũi tên · `kg-thanh` thanh dưới · `kg-man-yen` màn thiền, tập · `kg-nghe` trình phát · `kg-bieu` biểu đồ · `kg-bao` thông báo ngắn · `kg-trong` màn trống · `kg-hoi` hộp hỏi xác nhận · `kg-an-toan` lời dặn, 115.

Thanh dưới: cao 64 + `env(safe-area-inset-bottom)`, nút Thực hành tròn 56 nhô 14. Nội dung có lề dưới tương ứng. Bàn phím mở thì ẩn.

## 6. Rộng hơn điện thoại

Từ 768: hai cột, thanh dưới vẫn giữ. Từ 1024: thanh chuyển sang cạnh trái, nội dung tối đa 1080. Hiện app trên máy tính chạy trong khung điện thoại; bỏ khung này ở chặng 2.

## 7. Tiếp cận

Đích WCAG 2.2 AA: đủ bàn phím, viền focus 2px, không chỉ dùng màu để báo nghĩa, phóng chữ 200% không vỡ, tôn trọng `prefers-reduced-motion` (vòng thở đổi thành chữ và số), biểu đồ có bảng chữ thay thế.

## Bộ thông số V2.0 (Thầy Nhơn giao 02/01/2027, 16:27; bốn màu đầu chỉnh lại 17:23)

Nền #F6F3EC · Mặt #FCFBF8 · Chính #233D32 · Phụ #68866A · Xanh nhạt #E2E9DF · Be #E9DFCF · Vàng #C8A96E (nét mảnh, không viết chữ) · Đỏ #963D32 · Chữ #303530. Lora cho tiêu đề, Be Vietnam Pro cho phần còn lại. Tiêu đề chính 30–34px, lời chào 26px, tiêu đề khu 18–20px, nội dung 15–16px, nút chính từ 52px, chạm từ 44px, lề 16–20px, giữa khu 24px, bo 16–24px. Chữ chú thích và thanh dưới 14px. Nút Thực hành 48px, nhô 12px.
