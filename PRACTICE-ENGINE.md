# Practice Engine · Hệ thống thực hành Sức khỏe Tỉnh thức

Một bộ máy thực hành dùng chung cho mọi bài: 108 Pháp lành, 84 Asana, 108 Huyệt lành, các chương trình 7 ngày, 21 ngày.
Không xây ba ứng dụng riêng. Mỗi bài chỉ là **một file JSON**; giao diện và công cụ là chung.

> Bắt đầu: 12/12/2026, theo master prompt Practice Engine v1.0 của Thầy Nhơn.

## 1. Kiến trúc website hiện tại (đã kiểm tra)

| Phần | Thực tế |
|---|---|
| Sinh trang | `build.py` (Python thuần) sinh HTML tĩnh vào `site/`. Không framework. |
| Giao diện | HTML + CSS + JS thuần (`site/assets/`). Hai nền Night / Ivory (`lop_body`). |
| Hosting | Cloudflare **Workers** + Static Assets (`wrangler.jsonc`), tự triển khai khi đẩy lên `main`. |
| Máy chủ | `worker/index.js`; dữ liệu trong **Durable Object SQLite**: LuotXem, CongDong, PhapLanh, Asana. Chưa dùng D1. |
| Quản trị | Một đăng nhập chung `/quan-tri/` (phiên trong DO CongDong). |
| Thực hành sẵn có | `/thuc-hanh/` (cổng), 108 Pháp lành (DO PhapLanh), 84 Asana (JSON + DO), 108 Huyệt lành (JSON), 108 Nguyện lành, An toàn thực hành. |

Không đổi framework, không đổi kiến trúc. Practice Engine gắn thêm vào `build.py` và `site/assets/thuc-hanh/`.

## 2. Practice Engine đã triển khai

```
noi-dung/thuc-hanh/<MÃ>.json      Nội dung từng bài (PL-001 là bài mẫu)
build.py  (khối PRACTICE ENGINE)  Kiểm dữ liệu, sinh trang, nhúng JSON vào trang
site/assets/thuc-hanh/engine.js   9 công cụ dùng chung + kho IndexedDB + đồng bộ
site/assets/thuc-hanh/engine.css  Giao diện chung (mobile-first, nút ≥ 48px)
site/assets/thuc-hanh/soan.js     Trang Soạn bài (quản trị) chạy trên trình duyệt
```

Trang sinh ra:

| Địa chỉ | Nội dung |
|---|---|
| `/thuc-hanh/bai-thuc-hanh/` | Danh sách chương trình thực hành |
| `/thuc-hanh/bai-thuc-hanh/<slug>/` | Một bài: Giới thiệu · Tự đánh giá · Hướng dẫn · Đồng hồ · Thử thách · Kiến thức · Nhật ký · Tiến trình (chỉ phần được bật) |
| `/thuc-hanh/so-tay/` | Sổ tay thực hành (hồ sơ): Tiến trình · Nhật ký · Thử thách và huy hiệu · Nhắc nhở · Dữ liệu · Tài khoản |
| `/quan-tri/bai-thuc-hanh/` | Soạn bài thực hành (noindex) |

Các công cụ (module) trong `engine.js`:

| Module | Việc làm được |
|---|---|
| Assessment | Câu lựa chọn, đúng/sai, thang điểm, thói quen, cảm nhận cơ thể; kết quả + gợi ý; trước và sau thực hành. Không chẩn đoán. |
| Guide | Phần tĩnh do `build.py` in: mục tiêu, đối tượng, chuẩn bị, các bước, ảnh, video/audio, an toàn, dấu hiệu dừng, 115. |
| Timer | Chọn thời lượng, bắt đầu, tạm dừng, tiếp tục, kết thúc, chuông + rung, giữ màn hình sáng, ghi nhận thời gian thật. |
| Journal | Ngày, chủ đề, nội dung, thời lượng, mức hoàn thành, cảm nhận trước/sau, năng lượng, ghi chú; xem theo ngày, sửa, xóa, xuất CSV. |
| Challenge | 3/7/21 ngày hay chuyên đề; mỗi ngày: chủ đề, mục tiêu, hướng dẫn, thời lượng, nhiệm vụ, nút hoàn thành, cảm nhận; thanh tiến trình, huy hiệu. Không bảng xếp hạng, không bắt liên tiếp. |
| Quiz | Nhiều lựa chọn, đúng/sai, tình huống, ghép cặp; giải thích từng câu; không xếp hạng. |
| Progress | Số ngày, tổng phút, số buổi, tần suất 7/30 ngày, biểu đồ tuần, lịch tháng, trước/sau, huy hiệu, tải báo cáo. Chỉ từ dữ liệu thật. |
| Reminder | Tự chọn bật/tắt, ngày, giờ, lời nhắc; file lịch `.ics`; thông báo trình duyệt khi được phép. Mặc định tắt. |
| Profile | Sổ tay: thử thách, nhật ký, báo cáo, huy hiệu, nhắc nhở, xuất/phục hồi/xóa dữ liệu, tài khoản. |

### Lưu dữ liệu (hybrid)

- **localStorage** `pe-cai-dat`: mã khách ẩn danh `guest-<uuid>`, nhắc nhở, thông tin tài khoản (không có mật khẩu), con trỏ đồng bộ.
- **IndexedDB** `dnt-thuc-hanh`, kho `records`: mọi bản ghi. Mỗi bản ghi có
  `id` (UUID), `kind` (session · journal · assessment · quiz · challenge), `owner_type` + `owner_id` (guest/user), `practice_id`,
  `data`, `created_at`, `updated_at`, `schema_version`, `sync_status` (local · pending · synced), `deleted_at`.
- Trình duyệt chặn IndexedDB (ẩn danh): dùng bộ nhớ tạm và báo người dùng xuất bản sao.
- **Máy chủ** (thành viên, chưa bật): xem mục 4.

## 3. Thêm hoặc sửa một bài (không sửa mã giao diện)

1. Mở `/quan-tri/bai-thuc-hanh/`, chọn bài có sẵn hoặc bài mới.
2. Điền thông tin, bật/tắt công cụ, soạn câu hỏi theo cú pháp ghi trong trang, thêm ngày thử thách.
3. Bấm **Kiểm tra và tải file JSON** (trang kiểm đúng các quy tắc như `build.py`).
4. Đặt file vào `noi-dung/thuc-hanh/<MÃ>.json`, chạy `python3 build.py`, đẩy lên `main`.

Quy tắc khi build (sai thì dừng, không đưa dữ liệu hỏng lên web): mã dạng `PL-001`, slug a–z 0–9 -, trạng thái duyệt
`nhap | cho_duyet | da_duyet`, bài nào cũng phải có `stop_signs`, câu hỏi đủ lựa chọn/đáp án/giải thích, ngày thử thách đánh số liên tục.
Bài chưa `da_duyet` vẫn dùng được nhưng **noindex**, không vào sitemap và hiện nhãn “Chờ Quý Nhơn duyệt”.
Chi tiết từng trường: `noi-dung/thuc-hanh/HUONG-DAN.md`.

Quản lý 108 Pháp lành, 84 Asana, 108 Huyệt: vẫn ở các khu quản trị sẵn có (`/quan-tri/`). Một bài trong các kho đó muốn có
công cụ thực hành thì tạo file Practice Engine cùng mã/tên và liên kết qua `related`.

## 4. Máy chủ thành viên (CHƯA BẬT, chờ Thầy duyệt)

Mã ở nhánh riêng (xem PR “Practice Engine · máy chủ thành viên”): `worker/thuc-hanh.js`, `worker/thuc-hanh-schema.js`,
`migrations/thuc-hanh/0001_practice_engine.sql`, `kiem-thu/thuc-hanh/`. Khi chưa bật, `/api/thuc-hanh/trang-thai`
không trả `mo:true` nên Sổ tay ghi “Tài khoản thành viên đang được chuẩn bị, chưa mở”.

### API (`/api/thuc-hanh/`)

| Đường | Việc |
|---|---|
| `GET trang-thai` | `{mo:true}` khi máy chủ bật |
| `POST dang-ky` | email hoặc số điện thoại + mật khẩu ≥ 8 + đồng ý → cấp **mã khôi phục** (hiện một lần) |
| `POST dang-nhap`, `POST dang-xuat`, `GET toi` | phiên cookie |
| `POST khoi-phuc` | mã khôi phục + mật khẩu mới → cấp mã mới, đăng xuất thiết bị cũ |
| `POST dong-bo` | gửi tối đa 200 bản ghi + `con_tro`; nhận kết quả từng bản ghi (`ok · xung_dot · tu_choi`) và bản ghi mới |
| `POST khach` | ghi nhận mã khách đã chuyển vào tài khoản |
| `GET xuat` | toàn bộ dữ liệu của mình (JSON) |
| `GET/POST cai-dat` | cài đặt riêng (nhắc nhở) |
| `POST xoa-du-lieu`, `POST xoa-tai-khoan` | cần `{xac_nhan:"XOA"}` |

Quy tắc đồng bộ: UUID chống trùng; gửi lại cùng `updated_at` = không đổi; bản mới hơn thắng, bản cũ lưu vào `sync_logs`
(không mất lịch sử); bản gửi lên cũ hơn → giữ bản máy chủ, lưu bản gửi lên vào `sync_logs`; thử thách gộp các ngày đã xong
của mọi thiết bị; xóa là xóa mềm (`deleted_at`, dọn nội dung) để thiết bị khác cũng xóa; mất mạng thì giữ `pending`, tự thử lại
(lùi dần 2 giây → 5 phút) và gửi ngay khi có mạng.

Bảo mật: PBKDF2-SHA256 100.000 vòng; phiên 32 byte ngẫu nhiên, máy chủ chỉ giữ SHA-256; cookie `HttpOnly; Secure;
SameSite=Strict; Path=/api/thuc-hanh`; POST phải có đầu `x-pe: 1` và đúng nguồn; mọi truy vấn lọc theo `user_id` của phiên;
bản ghi trùng mã của người khác bị từ chối; giới hạn 16 KB mỗi bản ghi; sai 6 lần khóa 15 phút. Không thu thông tin bệnh án.

### Lược đồ (19 bảng yêu cầu + 2 bảng phụ)

`users, guest_profiles, practice_contents, practice_categories, practice_steps, practice_media, assessment_questions,
assessment_results, quiz_questions, quiz_attempts, practice_challenges, challenge_days, challenge_participants,
practice_sessions, practice_journals, progress_records, achievements, user_settings, sync_logs` + `auth_sessions, login_attempts`.
Bảng dữ liệu cá nhân có khóa ngoại `user_id → users(id) ON DELETE CASCADE` và chỉ mục `(user_id, seq)`.
Các bảng nội dung (`practice_contents`…`challenge_days`) để dành cho quản trị trên máy chủ sau này; hiện nội dung nằm trong JSON.
`achievements` để dành: huy hiệu hiện tính trực tiếp từ dữ liệu.

### Cấu hình Cloudflare (sau khi Thầy duyệt)

**Cách A (đề xuất): Durable Object**, cùng kiểu Cộng đồng/Pháp Lành, không phải tạo tài nguyên mới:
1. Thêm vào `wrangler.jsonc`: binding `{ "name": "THUC_HANH", "class_name": "ThucHanh" }` và migration `{ "tag": "v5", "new_sqlite_classes": ["ThucHanh"] }`.
2. Trong `worker/index.js`: `export { ThucHanh }` và chuyển `/api/thuc-hanh/*` sang `apiThucHanh(req, env)`.
3. Đẩy lên `main`. Không cần secret nào.

**Cách B: D1**: `wrangler d1 create thuc-hanh`, thêm `d1_databases: [{ binding: "THUC_HANH_DB", database_name: "thuc-hanh", database_id: "…", migrations_dir: "migrations/thuc-hanh" }]`,
`wrangler d1 migrations apply thuc-hanh --remote`, rồi bước 2 như trên.

Cả hai đều nằm trong gói miễn phí ở quy mô hiện tại (cần kiểm hạn mức trên bảng điều khiển trước khi bật).

## 5. Kiểm thử

```
node --no-warnings --test kiem-thu/thuc-hanh/api.test.mjs     # 7 nhóm kiểm thử máy chủ
python3 build.py && node --no-warnings kiem-thu/thuc-hanh/e2e.mjs   # 22 tình huống trên Chromium thật
node --no-warnings kiem-thu/thuc-hanh/may-chu-gia.mjs 8790     # chạy thử bằng tay (DONG=1: giả lập máy chủ chưa bật)
```

Kết quả gần nhất: `kiem-thu/thuc-hanh/ket-qua-e2e.json`.

## 6. Chưa làm / giới hạn

- Video, audio hướng dẫn PL-001: Đang biên soạn.
- Nội dung PL-001 chờ Thầy duyệt (đang noindex).
- Thông báo trình duyệt chỉ hiện khi web đang mở (không dùng máy chủ đẩy tin để giữ chi phí 0). Nhắc chắc chắn: file `.ics`.
- Quản trị nội dung trên máy chủ (sửa bài trực tiếp trên web) chưa làm; hiện soạn → tải JSON → build.
- Tài khoản/đồng bộ: mã và kiểm thử xong, chưa bật trên web.
