# Hướng dẫn file bài thực hành (Practice Engine)

Mỗi bài là một file `<MÃ>.json` trong thư mục này. Cách dễ nhất: soạn ở `/quan-tri/bai-thuc-hanh/` rồi tải file về.
Chạy `python3 build.py` để sinh trang; build tự kiểm và dừng nếu file sai.

| Trường | Bắt buộc | Ý nghĩa |
|---|---|---|
| `schema_version` | có | luôn là `1` |
| `id` | có | mã bài, dạng `PL-001` (2–4 chữ in hoa, gạch, 3 số) |
| `slug` | có | đường dẫn: `/thuc-hanh/bai-thuc-hanh/<slug>/` |
| `title`, `subtitle` | có / không | tên bài, dòng phụ |
| `collection_label`, `category_label`, `level_label`, `duration_label` | không | nhãn hiển thị |
| `review_status` | có | `nhap`, `cho_duyet`, `da_duyet`. Chỉ Quý Nhơn chuyển sang `da_duyet`. Chưa duyệt → noindex, nhãn “Chờ duyệt”. |
| `visible` | không | `false` = ẩn bài, không sinh trang |
| `image` | không | `{file: "thuc-hanh/pl-001", alt, w, h}`; cần `<file>-480.webp`, `-700.webp`, `-700.jpg` trong `site/assets/img/` |
| `tools` | có | bật công cụ: `guide`, `assessment`, `timer`, `journal`, `quiz`, `challenge`, `progress` |
| `intro`, `goal`, `benefits`, `benefits_note`, `audience`, `not_for`, `prepare` | không | phần Giới thiệu, Hướng dẫn |
| `steps` | không | `[{title, text}]` |
| `media` | không | `{video, audio, video_note}`; chưa có video thì để `null`, trang ghi “Đang biên soạn” |
| `safety`, `stop_signs`, `emergency` | `stop_signs` bắt buộc | lưu ý an toàn, dấu hiệu cần dừng, câu khẩn cấp (115) |
| `timer` | khi bật timer | `{presets: [3,5,10], default: 5}` (phút) |
| `assessment` | khi bật | `{id, title, intro, questions, bands, note}`; câu: `habit`, `body`, `single`, `truefalse` có `options: [{label, value}]`; `scale` có `min`, `max`. `bands: [{min, max, title, text}]` theo tổng điểm |
| `quiz` | khi bật | câu `single`/`situation`: `options` (chuỗi) + `answer` (số thứ tự, từ 0); `truefalse`: `answer` true/false; `match`: `pairs: [[trái, phải]]`; câu nào cũng có `explain` |
| `challenge` | khi bật | `{id, title, intro, days: [{day, title, goal, guide: [], minutes, task}]}`, `day` đánh số 1, 2, 3… |
| `related` | không | `[{href, label}]` |

Nguyên tắc nội dung: không chẩn đoán, không hứa chữa khỏi, không áp một mức tập chung cho mọi người, luôn có dấu hiệu dừng.
Nội dung sức khỏe phải được Quý Nhơn duyệt trước khi đổi sang `da_duyet`.
