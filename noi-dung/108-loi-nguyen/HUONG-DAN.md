# 108 Lời nguyện Tỉnh thức · Hướng dẫn cập nhật nội dung và audio

Địa chỉ trên web: `/phap-lanh/108-loi-nguyen/` (tổng quan), `/thu-vien/`, `/nhat-ky/`, và mỗi lời nguyện một trang `/phap-lanh/108-loi-nguyen/<slug>/`.

## Các tệp

| Tệp | Chứa gì |
| --- | --- |
| `khung.json` | Tên 3 chương, 9 nhóm, lời dẫn, 4 bước Hành trình trở về, danh sách nhãn hoàn cảnh, lời kết "Nguyện trở về" |
| `loi-nguyen.json` | 108 bản ghi, mỗi dòng một lời nguyện |
| `nguon/` | Bản gốc Thầy gửi (09/12/2026), để đối chiếu nguyên văn |

## Một bản ghi

```json
{"id": "LN037", "number": 37, "slug": "037-nguyen-thanh-that-voi-cam-xuc", "title": "Nguyện thành thật với cảm xúc",
 "label": "", "chapter": "tam", "group": "tam-1", "prayer": "…", "reflection": "…", "practice": "…",
 "tags": [], "situations": ["dau-buon", "quay-ve"], "audio": {"voice": "", "nature": ""}, "published": true}
```

- Không đổi `id`, `number`, `chapter`, `group`. Đổi `slug` sẽ làm đổi địa chỉ trang đã chia sẻ.
- `reflection` là "Lặng một chút…" (câu lặng). Để trống thì trang không hiện khối này.
- `situations` dùng mã trong `khung.json` → `hoan_canh`. Nhãn chỉ hiện trên web khi `khung.json` có `"hoan_canh_da_duyet": true`.
- `published: false` thì lời nguyện không có trang riêng và không hiện trong thư viện.

## Thêm audio

1. Thu MP3 20–45 giây, mono 64–96 kbps là đủ (khoảng 200–500 KB mỗi tệp).
2. Đặt tên theo số, ví dụ `037-giong.mp3` (chỉ giọng đọc) và `037-thien-nhien.mp3` (giọng đọc + âm thanh thiên nhiên).
3. Chép vào `site/assets/am-thanh/loi-nguyen/`.
4. Ghi vào bản ghi: `"audio": {"voice": "am-thanh/loi-nguyen/037-giong.mp3", "nature": "am-thanh/loi-nguyen/037-thien-nhien.mp3"}`.
5. Chạy `python3 build.py`. Tệp không có thật thì trang tự coi như chưa có audio (nút nghe bị khóa, ghi "đang được thu âm").

Trang chỉ tải audio khi người nghe bấm phát (`preload="none"`), không tự phát, mỗi trang một trình phát. Khi phát, nhạc nền của web tự dừng.

## Kiểm tra khi build

`python3 build.py` sẽ dừng và báo lỗi nếu: không đủ 108 bản ghi, sai thứ tự, trùng id, trùng slug, sai chương/nhóm, nhãn hoàn cảnh lạ, đường dẫn audio sai dạng, bản đã đăng thiếu tên/lời nguyện/thực hành, còn chữ mẫu ("Đang biên soạn", "[ ]", "TODO"), hoặc hai lời nguyện trùng nội dung.

## Dữ liệu người dùng

Đánh dấu, yêu thích, nhật ký, lịch sử nằm trong IndexedDB `dnt-108-loi-nguyen` trên trình duyệt của từng người. Máy chủ không nhận, không lưu. Người dùng tự xuất/nhập bản sao lưu JSON ở trang Nhật ký.
