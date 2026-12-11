# 84 Asana Yoga · Hướng dẫn quản trị dữ liệu

Trang: `/phap-lanh/84-asana/` (thư viện) và `/phap-lanh/84-asana/<slug>/` (hồ sơ từng tư thế).
Dữ liệu: `asana.json` (84 bản ghi, số 1…84). Giao diện tự đọc dữ liệu, sửa dữ liệu không cần sửa giao diện.

## Sửa một tư thế
1. Mở `noi-dung/84-asana/asana.json` trên GitHub, bấm biểu tượng bút chì.
2. Tìm bản ghi theo `"serial_number": <số>`, điền các ô. Ô để trống thì trên web hiện "Đang nghiên cứu".
3. Lưu (Commit). Cloudflare tự dựng lại web trong vài phút.

## Ẩn hay công khai
Chỉ bản ghi đủ cả 4 điều kiện mới hiện tên và có trang riêng:
- `publication_status` = `"published"` (các giá trị: draft, under_review, verified, published);
- `research_status` = `"da-xac-minh"`;
- có `slug` (chữ thường không dấu, gạch nối, ví dụ `"siddhasana"`), `sanskrit_name`, `vietnamese_name`, `source_reference`, `review.reviewer`;
- nếu có hướng dẫn thực hành (`practice_steps`) thì phải có `contraindications` hoặc `precautions`.
Thiếu điều kiện nào, lúc dựng web sẽ báo và tư thế vẫn ẩn. Muốn ẩn lại: đổi `publication_status` về `"draft"`.

## Quy ước
- Không thêm, bỏ, hay đổi số thứ tự: phải đủ 84 số, không trùng (sai thì dựng web dừng lại).
- `sanskrit_name`: tên chuẩn hóa; `source_name`: tên đúng như ghi trong nguồn (giữ riêng, không sửa).
- `primary_category`: `than` / `tam` / `tri`; `secondary_categories`: danh sách các nhóm đó.
- `posture_types`: `ngoi`, `dung`, `nam`, `thang-bang`, `dao-nguoc`, `gap-van` (cho bộ lọc).
- `difficulty_level`: `1` Cơ bản, `2` Trung bình, `3` Nâng cao.
- `image_url`: đường dẫn ảnh trong `site/assets/img/asana/`; chỉ hiện khi `image_status` = `"da-duyet"`. Không dùng ảnh AI giả làm tranh cổ.
- Không ghi công dụng chữa bệnh khi chưa có nghiên cứu đáng tin cậy.
- `research_notes`: ghi chú nội bộ, không bao giờ hiện trên web.

## Xuất dữ liệu
Mỗi lần dựng web, `xuat-84-asana.csv` được ghi lại (mở bằng Excel hoặc Google Sheets) để rà soát.

## Xem thử bản nháp trên máy (không đưa lên web)
`cp -r site /tmp/xt && NQN_SITE=/tmp/xt NQN_XEM_THU=1 python3 build.py`
