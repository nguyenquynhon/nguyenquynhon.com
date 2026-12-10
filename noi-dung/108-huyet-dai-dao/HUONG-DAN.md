# 108 Huyệt Đại Đạo · Hướng dẫn cập nhật nội dung

Phân hệ nằm trong menu Pháp Lành: /phap-lanh/108-huyet-dai-dao/

## Nội dung ở đâu
- `dao.json`: 9 đạo (tên, số, vùng cơ thể tô sáng trên hình người, lời giới thiệu).
- `huyet/<slug>.json`: mỗi huyệt một file, theo mẫu `MAU-HUYET.json` (8 cửa, thẻ nhớ, an toàn, nguồn, trạng thái).
- Hình huyệt: `site/assets/img/huyet/<tên file>` (ghi tên vào `image.file`).
- Audio lời dẫn: `site/assets/am-thanh/huyet/<tên file>.mp3` (ghi vào `audio.file`).

## Trạng thái duyệt (review_status)
draft (bản nháp) → reviewing (đang thẩm định) → approved (đã duyệt) → published (xuất bản).
Chỉ người phụ trách chuyên môn (Thầy) chuyển sang `published`.

## Điều kiện để một huyệt hiện công khai
`review_status` = `published` VÀ đủ: tên Việt, chữ Hán, mã, kinh lạc, vị trí, cách xác định, mức bằng chứng + giới hạn,
mức an toàn + chống chỉ định/cảnh báo, các bước và thời lượng (nếu có hướng dẫn day ấn), lời dẫn thiền, câu hỏi tự vấn,
hành động trong ngày, thẻ nhớ hai mặt, ít nhất một nguồn tham khảo, người và ngày thẩm định,
hình minh họa có file và `illustration_status` = `da-duyet`.
Thiếu một mục thì `python3 build.py` báo "CHƯA đăng" và huyệt vẫn ẩn. Nháp không bao giờ ra web.

## Các bước cập nhật
1. Sửa hoặc thêm file JSON trong `huyet/` (thêm huyệt mới: chép `MAU-HUYET.json`, đặt slug không dấu, không trùng tên đạo).
2. Chạy `python3 build.py` ở thư mục gốc.
3. Xem thử cả bản nháp trên máy (không đưa lên web):
   `cp -r site /tmp/xt && NQN_SITE=/tmp/xt NQN_XEM_THU=1 python3 build.py && cd /tmp/xt && python3 -m http.server 8000`
4. Đẩy lên nhánh, mở PR, Thầy duyệt rồi gộp vào main. Cloudflare tự đưa lên web.

## Tiến độ học
Lưu trên trình duyệt (localStorage `hdd-v1`), không cần đăng nhập. Đồng bộ nhiều thiết bị: làm sau, cùng tài khoản thành viên.
