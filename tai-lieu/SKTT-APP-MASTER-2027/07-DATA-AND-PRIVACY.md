# 07 · DỮ LIỆU VÀ QUYỀN RIÊNG TƯ

## 1. Dữ liệu nằm ở đâu

| Dữ liệu | Khách | Thành viên chưa bật đồng bộ | Thành viên bật đồng bộ |
|---|---|---|---|
| Tên gọi, xưng hô | Máy | Máy | Máy + máy chủ |
| Nhật ký, lịch sử tập | Máy | Máy | Máy + máy chủ |
| Bài đã lưu | Máy | Máy | Máy + máy chủ |
| Kết quả thể trạng, bản đồ | Máy | Máy | Máy chủ nếu chọn riêng |
| Email, ngày đồng ý | — | Máy chủ | Máy chủ |
| Đơn đặt lịch | Máy chủ khi gửi đơn | như trái | như trái |
| Ảnh đại diện | Máy | Máy | Máy |

Bản đồ sức khỏe gửi tên và ngày sinh lên máy chủ để tính rồi trả ngay, không lưu. Màn nhập phải ghi rõ câu này.

## 2. Lược đồ trên máy

Giữ khóa `localStorage["app-tt"]`, chỉ thêm ô:

```jsonc
{
  "v": 2,
  "goi": { "ten": "An", "xung": "chị", "luc": 1798900000000 },   // hồ sơ thân mật, KHÔNG phải tài khoản
  "chao": 1,                       // đã xem màn chào
  "tuy": { "nen": "sang|toi|may", "ghiTap": "hoi|co|khong", "chuong": 1 },
  "luu": [ { "u": "/suc-khoe-tu-than/hoi-tho/", "t": "Hơi thở", "s": 0 } ],
  "tap": [ { "i": "id", "b": "ngoi", "s0": 0, "giay": 754, "xong": false } ],   // lịch sử tập, giây thật
  "ngay": { "2027-01-02": {
      "s": 0, "lam": [], "bo": [], "ngu": "ngon", "day": "khoe", "nguoi": "", "long": "", "cho": [], "noi": [], "ghi": "",   // ô cũ
      "than": { "gio": 7, "nl": 3, "an": "", "tieu": "", "tc": "" },
      "tam":  { "cx": ["an"], "cang": 2, "binh": 4, "on": ["", "", ""] },
      "tri":  { "nhan": "", "hoc": "", "doi": "", "dich": "", "bai": "" } } },
  "dbo": { "bat": 0, "luc": 0 },   // đồng bộ: mặc định tắt
  "tk": null, "hs": null, "moc": 0
}
```

- Nâng cấp v1 → v2: chép bản cũ sang `app-tt-cu` trước, rồi thêm ô. Không đổi nghĩa ô cũ.
- Người đang có tài khoản và đang đồng bộ: giữ đồng bộ, hiện một lời báo và nút tắt.
- Audio tải về nằm ở Cache Storage, không ở `localStorage`. Gọi `navigator.storage.persist()` sau lần ghi đầu.

## 3. Lược đồ máy chủ (chỉ thêm)

```sql
-- migration 0007, chặng 5, trong Durable Object ThucHanh
CREATE TABLE IF NOT EXISTS dinh_danh (        -- một người, nhiều cách đăng nhập
  nha TEXT NOT NULL, ma TEXT NOT NULL,        -- nhà cung cấp, mã người dùng bên ấy
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  email TEXT, xac_luc INTEGER NOT NULL, PRIMARY KEY (nha, ma));
CREATE TABLE IF NOT EXISTS dong_y (           -- mỗi mục đích một dòng, giữ cả lịch sử rút lại
  id INTEGER PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  muc TEXT NOT NULL,                          -- dong_bo | chia_se_thay | thu_suc_khoe | thong_bao | truyen_thong
  co INTEGER NOT NULL, ban TEXT NOT NULL, luc INTEGER NOT NULL);
```

`app_ho_so`, `app_ngay` giữ nguyên; `sachNgay()` nhận thêm ba tầng với giới hạn độ dài. `users.mat_khau_hash` đang bắt buộc: tài khoản mới không mật khẩu ghi một chuỗi không thể khớp, không đổi cột.

## 4. Đăng nhập không mật khẩu

| Lựa chọn | Hợp | Chưa hợp |
|---|---|---|
| **Clerk** | Miễn phí tới 50.000 người quay lại mỗi tháng; có mã qua email, link | Dữ liệu định danh ở nhà cung cấp nước ngoài; cần kiểm mã email có trong gói miễn phí |
| **Firebase Auth** | Miễn phí tới 50.000 người; đăng nhập Google | Gói không gắn thẻ chỉ gửi **5** link email mỗi ngày |
| **Supabase Auth** | Miễn phí tới 50.000 người | Dự án miễn phí bị tạm dừng sau một tuần không hoạt động |
| Tự gửi mã, thư qua Cloudflare | Ít bên thứ ba nhất | Phải tự viết phần xác thực, trái yêu cầu đề án |

Đề nghị: **Clerk hoặc Firebase có gắn thẻ**, chốt sau một ngày thử ở đầu chặng 5. Nhà cung cấp chỉ biết email; không gửi họ nhật ký, ngày sinh, thông tin sức khỏe. Máy chủ mình kiểm chữ ký mã đăng nhập, sau đó phát phiên riêng như hiện nay.

Tài khoản cũ: vẫn đăng nhập bằng mật khẩu; lần sau được mời thêm email. Tài khoản chỉ có số điện thoại không bị khóa. Chỉ nối email vào tài khoản cũ khi người ấy **đang đăng nhập**, không tự nối theo email trùng.

Nguồn: [so sánh gói miễn phí, 25/11/2026](https://freetier.co/articles/free-authentication-tiers-2026), [giới hạn Firebase](https://firebase.google.com/docs/auth/limits).

## 5. Trường thông tin

| Trường | Khi nào hỏi | Bắt buộc |
|---|---|---|
| Email | Tạo tài khoản | Có |
| Tên gọi | Chào đón | Không |
| Họ tên, điện thoại | Đặt lịch, ghi danh học | Khi dùng chức năng ấy |
| Ngày sinh | Bản đồ sức khỏe | Khi xem phần ấy |
| Tỉnh, thành | Học viện | Không |
| Địa chỉ | Giao hàng, dịch vụ tại nhà | Khi dùng chức năng ấy |
| Mối quan tâm, mục tiêu | Của tôi | Không |

Hồ sơ đã có địa chỉ: giữ, người dùng sửa và xóa được.

## 6. Sự đồng ý

Năm ô riêng, không tích sẵn, rút lại được ở Của tôi: (1) đồng bộ nhật ký, (2) cho Thầy Nhơn xem tự đánh giá, (3) thư chia sẻ sức khỏe, (4) thông báo, (5) nội dung truyền thông. Từ chối ô nào thì các phần khác vẫn chạy. Không dùng một ô gộp.

## 7. Ai xem được gì

| | Nội dung | Đơn đặt lịch | Danh sách thành viên | Nhật ký |
|---|---|---|---|---|
| Chủ sở hữu | ✓ | ✓ | ✓ | Chỉ phần người ấy đang chia sẻ |
| Quản trị viên | ✓ | — | — | — |
| Kiểm duyệt chuyên môn | Xem, duyệt | — | — | — |
| Biên tập viên | Soạn | — | — | — |
| Thành viên | Đọc | Của mình | — | Của mình |

Máy chủ kiểm quyền, không dựa vào việc ẩn nút. Mỗi lần Chủ sở hữu mở phần được chia sẻ thì ghi vào sổ truy cập. Ghi chú: hiện quyền `*` của Admin gộp cả nội dung lẫn đơn có thông tin sức khỏe; chặng 4 tách ra.

## 8. Quyền của người dùng

Xem · sửa từng ngày · xuất (chữ để đọc, JSON để nhập lại) · xóa từng ngày, toàn bộ nhật ký, hoặc tài khoản. Xóa trên máy chủ có hiệu lực ngay; bản khôi phục của Cloudflare tự hết sau 30 ngày, phải nói rõ điều này.

## 9. Không được làm

- Không ghi nội dung nhật ký, tên, ngày sinh vào log hay địa chỉ trang.
- Không gắn công cụ phân tích hành vi vào `/app/`. Web thật đang có Cloudflare Web Analytics tự chèn (thấy khi đo); đề nghị tắt cho `/app/`, và không đưa tên ô sức khỏe vào địa chỉ.
- Không cache `/api/`.

## 10. Pháp lý (cần luật sư xác nhận)

Theo [Luật 91/2025/QH15](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx), hiệu lực 01/01/2026:

- Đồng ý phải tự nguyện, rõ từng mục đích; im lặng không phải đồng ý (Điều 9).
- Dữ liệu sức khỏe cần đồng ý khi thu thập, xử lý (Điều 26).
- Hồ sơ đánh giá tác động nộp trong 60 ngày từ lần xử lý đầu (Điều 21). Hộ kinh doanh, doanh nghiệp siêu nhỏ được miễn, **trừ khi** trực tiếp xử lý dữ liệu nhạy cảm (Điều 38).
- Máy chủ và nhà cung cấp đăng nhập ở nước ngoài: hỏi thêm về chuyển dữ liệu ra nước ngoài.
