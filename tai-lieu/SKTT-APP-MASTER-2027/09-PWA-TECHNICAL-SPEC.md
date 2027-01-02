# 09 · ĐẶC TẢ PWA

## 1. Hiện trạng `/app/`

| Yêu cầu | Trạng thái |
|---|---|
| Manifest, tên, tên ngắn, standalone | ✓ |
| Icon 192, 512, maskable, Apple 180 | ✓, chờ logo mới |
| Service worker, ngoại tuyến | ✓ trong `/app/` |
| Hướng dẫn cài iPhone, Android, cảnh báo khi mở trong Zalo, Facebook | ✓ |
| Safe-area | ✓ `viewport-fit=cover` |
| Cập nhật phiên bản | ◐ tự thay ở nền, chưa báo người dùng |
| Máy tính bảng, máy tính | ◐ khung điện thoại |
| Xoay ngang | ○ đang khóa dọc; bỏ khóa cho máy tính bảng |

## 2. Giữ app đã cài

Giữ `id`, `start_url`, địa chỉ `sw.js` là `/app/…`. Đổi tên, logo chỉ đổi chữ và hình; iPhone giữ tên và biểu tượng cũ tới khi người dùng thêm lại, phải ghi trong lời hướng dẫn.

Mở bài từ Khám phá: mở rộng `scope` thành `/` để trang bài vẫn nằm trong app, kèm nút quay lại Khám phá. Service worker **không** mở rộng theo: vẫn chỉ quản `/app/`, nên trang web và SEO không bị ảnh hưởng. Trang `/` (màn Hôm nay) cần có mạng; muốn dùng khi mất mạng thì cài app, bản cài mở ở `/app/`.

## 3. Giữ gì khi mất mạng

| Thứ | Cách |
|---|---|
| Khung app, bài tập, chuông, lịch âm | Giữ sẵn khi cài |
| Ảnh bìa | Xem tới đâu giữ tới đó, tối đa 30 ảnh |
| Bài đã lưu | Giữ phần chữ khi bấm Lưu |
| Audio | Chỉ khi bấm "Tải về máy", hiện dung lượng, xóa được |
| Nhật ký hành trình | Danh sách gần nhất |
| `/api/` | **Không bao giờ** cache |

Nhật ký không nằm trong Cache Storage, chỉ ở `app-tt`.

## 4. Cập nhật

Mỗi bản có mã phiên bản tự tính từ nội dung (đang có). Bản mới tải xong: hiện dải "Có bản mới · Cập nhật", bấm mới tải lại; không bao giờ tải lại khi đang thiền, tập, đang gõ. Việc này thay `skipWaiting()` tự động hiện nay. Có công tắc dừng khẩn: bản `sw.js` rỗng tự gỡ bộ nhớ đệm.

## 5. Âm thanh khi khóa màn hình

| Điều đã biết | Nguồn |
|---|---|
| iPhone từ iOS 15.4, app đã cài phát nền và điều khiển được từ màn khóa | [WebKit 198277](https://bugs.webkit.org/show_bug.cgi?id=198277) |
| iOS 16, 17: hết bài có thể không tự sang bài kế, nút ở màn khóa không chạy; lỗi vẫn để mở | [WebKit 261858](https://bugs.webkit.org/show_bug.cgi?id=261858) |

Vì vậy:

- Audio dùng thẻ `<audio>` có địa chỉ tệp thật, một bài một tệp; không hứa danh sách tự chuyển khi khóa máy.
- Chuông thiền hiện tạo bằng Web Audio và đồng hồ trong trang, khi khóa máy có thể không reo. Cách thử: phát một tệp yên lặng có sẵn chuông ở cuối, dài đúng thời gian ngồi. Chưa qua máy thật thì màn hình ghi "Để màn hình sáng để nghe chuông".

| Ca thử máy thật | iPhone | Android |
|---|---|---|
| Phát, khóa máy 10 phút | ☐ | ☐ |
| Dừng, phát từ màn khóa | ☐ | ☐ |
| Có cuộc gọi chen vào | ☐ | ☐ |
| Chuông cuối khi khóa máy 5, 20, 60 phút | ☐ | ☐ |
| Hẹn giờ dừng khi khóa máy | ☐ | ☐ |
| Tai nghe Bluetooth | ☐ | ☐ |

## 6. Nhắc giờ

Hiện dùng tệp lịch của điện thoại, không cần quyền, giữ nguyên. Thông báo đẩy để sau; khi làm phải có ô đồng ý riêng và lời nhắc không trách móc.

## 7. Bảo mật

Thêm cho `/app/`: Content-Security-Policy, `frame-ancestors 'self'`, Permissions-Policy tắt camera, micro, vị trí. CSP chạy ở chế độ chỉ báo trước, rồi mới chặn. Mật khẩu quản trị và khóa nằm trong Secret của Cloudflare, không ở mã.

## 8. Đích

App: Lighthouse từ 90 mọi nhóm, trừ SEO khi còn cố ý ẩn khỏi Google. Mã và CSS của app gửi đi dưới 120 KB sau nén ở lần mở đầu. Không tràn ngang từ 320.
