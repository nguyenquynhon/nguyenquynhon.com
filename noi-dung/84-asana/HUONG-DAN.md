# 84 Asana Yoga · Hướng dẫn quản trị dữ liệu (Master Prompt 02, 11/12/2026)

Trang: `/phap-lanh/84-asana-yoga/` (thư viện) và `/phap-lanh/84-asana-yoga/<slug>/` (hồ sơ một tư thế).
Dữ liệu gốc: `asana.json` = 84 bản ghi JP-001…JP-084 theo danh mục Jogapradīpikā (Jayatarāma, 1737),
số thứ tự theo phụ lục Bühnemann 2007. Tranh British Library Add. 24099 vẽ khoảng 1830, KHÔNG phải năm 1737.

## Cách sửa (khuyên dùng)
1. Vào `/quan-tri/`, đăng nhập, chọn thẻ **84 Asana**.
2. Tìm theo mã, tên Sanskrit, tên Việt, biến thể; lọc theo trạng thái, nhóm. Bấm **Mở**.
3. Điền từng phần (01 Nhận diện … 10 Thẩm định), tải ảnh, bấm **Lưu hồ sơ**. Mỗi lần lưu giữ lại bản cũ.
4. Bấm **Xem trước Cộng đồng / Chuyên môn** để xem.
5. Khi muốn đưa lên web: bấm **Xuất JSON**, thay file này (`asana.json`) bằng file vừa tải, chạy `python3 build.py`, đẩy lên.
   (Nhờ Claude làm bước 5 cũng được: gửi file xuất ra.)

Quyền: Quý Nhơn làm mọi việc. Trợ lý (`asana_soan`) soạn và chuyển "Chờ thẩm định"; không tự chuyển "Đã xác minh" / "Công khai",
không đánh dấu bước 9, không điền người duyệt, không đổi tên trong danh mục nguồn.

## Trạng thái
- `publication_status` (hồ sơ Cộng đồng) và `professional_status` (phần Chuyên môn): `draft` → `pending_review` → `verified` → `published`.
- `reconstruction_status` (hình thái) và `classification_status` (phân loại): `pending` / `candidate` / `verified`.
  7 ứng viên phân loại theo lời Thầy: JP-002 Padmasana, JP-016 Mayurasana, JP-028 Vrischikasana, JP-063 Garudasana,
  JP-072 Kukkutasana, JP-081 Kurmasana, JP-084 Siddhasana. Chỉ gán nhóm khi có mô tả hoặc hình nguồn đủ căn cứ.
- Phần Chuyên môn chỉ hiện khi `professional_status` = `published`.

## Điều kiện công khai (thiếu một điều, tư thế vẫn ẩn: thẻ chỉ hiện mã, tên trong danh mục, "Đang nghiên cứu")
- `publication_status` = `published`;
- có `slug`, `sanskrit_name`, `vietnamese_name`;
- `reconstruction_status` = `verified`; `classification_status` = `verified` + `primary_domain` + `levels`;
- đã đánh dấu các bước xác minh 1, 2, 4, 5, 6, 7, 8, 9 (bước 3 đối chiếu tranh làm khi truy cập hợp pháp được);
- có chống chỉ định hoặc thận trọng, có dấu hiệu cần dừng, có người duyệt (`review.reviewer`).
Cổng "84 Asana" ở Thực hành, Học viện và việc cho Google vào chỉ mở khi có ít nhất một hồ sơ công khai.

## Phân loại
- `primary_domain`: `THAN` / `TAM` / `TRI` (một nhóm chính); `secondary_domains`: tối đa hai nhóm khác.
- `levels`: danh sách `basic`, `advanced` (một tư thế có thể có cả hai).
- 6 thư viện con: T01 Thân–Cơ bản, T02 Thân–Nâng cao, M01 Tâm–Cơ bản, M02 Tâm–Nâng cao, I01 Trí–Cơ bản, I02 Trí–Nâng cao.
  Không cân bằng số lượng giữa các nhóm cho đẹp.
- `posture_types`: `dung`, `ngoi`, `nam`, `dao-nguoc`, `thang-bang`, `gap-van`.

## Quy tắc an toàn
Không ghi chữa khỏi bệnh; không gợi ý tư thế theo bệnh; không ép đạt tư thế hoàn chỉnh; không thời gian giữ cực đoan;
không tự đưa tư thế đảo ngược, chịu lực lớn, vặn sâu vào chương trình cộng đồng; luôn có hướng dẫn dừng khi đau, chóng mặt, khó thở.

## Quy ước khác
- Không thêm, bỏ, đổi số thứ tự hay mã JP (build.py dừng nếu sai). Machendra (12) và Machindra (46) là hai bản ghi riêng.
- Tên: `name_on_painting` (trên tranh), `name_in_text` (trong văn bản), `sanskrit_name` (chuẩn hóa), `source_name` (đúng danh mục, giữ nguyên).
- Ảnh: tải trong trang quản trị (đường dẫn `/api/asana/anh/...`) hoặc đặt file trong `site/assets/img/asana/`; chỉ hiện khi `image_status` = `da-duyet`.
  Không dùng ảnh AI giả làm tranh cổ.
- `research_notes`, `verification.ghi_chu`: ghi chú nội bộ, không hiện trên web.
- Mỗi lần build, `xuat-84-asana.csv` được ghi lại, có cột "con_thieu_de_cong_khai" để rà soát.

## Xem thử bản nháp trên máy (không đưa lên web)
`cp -r site /tmp/xt && NQN_SITE=/tmp/xt NQN_XEM_THU=1 python3 build.py`
