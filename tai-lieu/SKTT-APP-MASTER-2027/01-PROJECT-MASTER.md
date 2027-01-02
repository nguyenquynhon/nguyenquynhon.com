# 01 · PROJECT MASTER · Không gian Sức khỏe Tỉnh thức Việt

Mã: **SKTT-APP-MASTER-2027 v1.0** · lập 02/01/2027 · trạng thái: **KIẾN TRÚC ĐÃ DUYỆT 02/01/2027, đang làm bản xem thử chặng 2; chưa duyệt đưa lên web**. Đây là quy chuẩn gốc; chín tệp còn lại diễn giải chi tiết.

| Tệp | Nội dung |
|---|---|
| 01-PROJECT-MASTER | Nhận diện, nguyên tắc, kiểm kê, chặng làm, sao lưu, rủi ro, câu chờ quyết |
| 02-INFORMATION-ARCHITECTURE | Năm khu, sơ đồ điều hướng, sitemap mới |
| 03-CONTENT-MIGRATION, 03a-BANG-URL.csv | Danh mục tài nguyên, phân loại, bảng 438 địa chỉ |
| 04-USER-EXPERIENCE | Luồng người dùng, trạng thái giao diện, lỗi |
| 05-DESIGN-SYSTEM | Màu, chữ, thành phần, màn hình Hôm nay |
| 06-FEATURE-SPECIFICATION | Thực hành, Nhật ký: có gì, thiếu gì, tiêu chí đạt |
| 07-DATA-AND-PRIVACY | Dữ liệu, tài khoản, quyền, pháp lý |
| 08-CMS-ARCHITECTURE | Quản trị nội dung, phân quyền |
| 09-PWA-TECHNICAL-SPEC | Cài đặt, ngoại tuyến, cập nhật, âm thanh |
| 10-RELEASE-CHECKLIST | Kiểm thử, phát hành, khôi phục |

## 1. Nhận diện

| | |
|---|---|
| Thương hiệu nền tảng | Sức khỏe Tỉnh thức Việt |
| Tên ứng dụng trong đề án | Không gian Sức khỏe Tỉnh thức Việt (Thầy chốt chiều 02/01/2027, thay "Đồng Hành Sức Khỏe"); tên ngắn "Tỉnh thức Việt" |
| Người sáng lập, đồng hành chuyên môn | Y sĩ Nguyễn Quý Nhơn, trong giao diện gọi "Thầy Nhơn" |
| Thương hiệu chuyên môn, tên web | Thầy Nhơn – Yoga & Y học cổ truyền |
| Triết lý | Hiểu mình · Biết chăm sóc · Sống tỉnh thức |
| Thông điệp | Mỗi ngày một điều lành |
| Định vị | Không gian chăm sóc Thân – Tâm – Trí |

Đây là việc chuyển web và app **đang có** thành một nền tảng. Không dựng web thứ hai, không đổi tên miền.

## 2. Nguyên tắc bất biến

1. Người sử dụng là trung tâm. Thầy Nhơn không phải đối tượng quảng bá trên mọi màn hình.
2. Tài nguyên miễn phí dùng được ngay, không đăng ký, không cửa sổ ép đăng ký, không quảng cáo.
3. Tự nguyện kết nối. Hỏi thông tin khi chức năng thật sự cần, mỗi sự đồng ý một ô riêng, không tích sẵn.
4. Nhật ký là của người dùng. Ở trên máy họ, trừ khi họ chọn đồng bộ. Thầy chỉ thấy phần họ tự bấm chia sẻ.
5. Không chẩn đoán, không chấm điểm sức khỏe, không chuỗi ngày gây áp lực, không kết luận nguyên nhân bệnh.
6. Không nội dung, chứng chỉ, số liệu, audio giả. Chưa có hoặc chưa duyệt thì không hiện.
7. Nội dung chuyên môn do Thầy Nhơn duyệt. Nội dung AI soạn phải ghi là bản nháp trong kho và chưa hiện.
8. Giữ địa chỉ cũ. Phải đổi thì chuyển 301, không để địa chỉ chết.
9. Không xóa tài nguyên, không đổi logo, tên miền khi Thầy chưa bảo.
10. Chưa bật thu tiền, chưa khóa nội dung miễn phí.
11. **Với đề án này, không gộp bản thay đổi lớn lên web khi Thầy chưa duyệt bản xem thử.** Câu này thay cho quy tắc "làm xong gộp ngay", chỉ trong phạm vi đề án. Việc nhỏ khác vẫn theo quy tắc cũ.

## 3. Kiểm kê hệ thống (đo trên mã nguồn và web thật, 02/01/2027)

### 3.1. Kỹ thuật

| Phần | Hiện trạng |
|---|---|
| Nơi chạy | Cloudflare Workers, tự cập nhật khi gộp vào `main` |
| Trang | Tĩnh, `build.py` (11.830 dòng) sinh 438 trang: 78 trang mở, 360 trang ẩn; 77 địa chỉ trong sitemap |
| Ứng dụng | `/app/`, mã `app-thu/` + `app_thu.py`, cài được ra màn hình chính, chạy khi mất mạng |
| Máy chủ | `worker/`, sáu Durable Object SQLite: LuotXem, CongDong, PhapLanh, Asana, ThucHanh, TuongTac |
| Tài khoản người dùng | Email hoặc số điện thoại + mật khẩu (PBKDF2), mã khôi phục, phiên 60 ngày |
| Quản trị | `/quan-tri/`, ba tài khoản cố định (Admin, Support1, Support2) |
| Chuyển hướng | 969 dòng `_redirects` |
| Kiểm thử tự động | 22 bài, đạt 22/22 |
| Chi phí vận hành hiện tại | Gói miễn phí của Cloudflare, cộng tiền tên miền |

### 3.2. Đo Lighthouse trên web thật (điện thoại giả lập, một lần đo)

| Trang | Tốc độ | Tiếp cận | Thực hành tốt | SEO | Hình lớn nhất hiện sau |
|---|---|---|---|---|---|
| `/` | 79 | 100 | 96 | 100 | 4,8 giây |
| `/app/` | 100 | 100 | 96 | 66 (do cố ý ẩn khỏi Google) | 0,9 giây |
| `/suc-khoe-tu-than/` | 87 | 100 | 96 | 100 | 3,6 giây |
| `/thuc-hanh/` | 96 | 98 | 96 | 100 | 2,3 giây |

`/app/` đo ở màn chào, chưa đo màn trong. Nguyên nhân chậm ở trang web: `style.css` 624 KB, phần lớn không dùng tới.

### 3.3. Chức năng đối chiếu với đề án

| Chức năng | Hiện trạng | Việc |
|---|---|---|
| Năm mục dưới màn hình | Có: Hôm nay · Lịch · Tự thân · Ngồi yên · Cá nhân | Đổi thành Hôm nay · Khám phá · Thực hành · Nhật ký · Của tôi |
| Dùng không cần đăng nhập | **Chưa.** App đang bắt đăng ký họ tên, điện thoại, địa chỉ, ngày sinh | Mở (Q2) |
| Lời chào theo giờ, theo tên | Có chào theo giờ và tên | Thêm xưng hô, hồ sơ thân mật trên máy |
| Câu tỉnh thức mỗi ngày | Có khung, ngày âm dương; bộ 365 câu Thầy gửi 02/01/2027, dùng 350, 11 trích dẫn có nguồn | Đã lọc câu gây nặng lòng |
| Bài đề xuất | Có, theo buổi và trụ cột chưa tập | Dùng lại |
| Năm trụ cột | Có ở web và app | Dùng lại |
| Đồng hồ thiền | Có 1, 3, 5, 10, 15, 20 phút, chuông đầu cuối | Thêm 30, 45, 60, tùy chỉnh, tạm dừng, chuông định kỳ |
| Hơi thở | Có quan sát hơi thở 1, 3, 5 phút; video thở 1 phút | Thêm nhịp tùy chỉnh |
| Thiền có giọng dẫn | **Không có tệp audio nào** | Chờ Thầy thu âm |
| Nhạc | Một bản nhạc nền 3 phút | Chờ xác nhận nguồn |
| Nhật ký | Có giấc ngủ, trong người, trong lòng, chỗ chưa ổn, năm trụ cột, viết tự do | Thêm tầng Trí, biết ơn, căng thẳng, tiêu hóa |
| Biểu đồ | Có 14 ngày và theo tháng | Thêm tuần, quý, năm; bỏ câu kết luận và chuỗi ngày |
| Xuất, xóa dữ liệu | Có chép ra chữ, xóa nhật ký, xóa tài khoản; máy chủ có xuất JSON | Thêm nút tải tệp và nhập lại |
| Bài đã lưu | Có | Gom vào Của tôi |
| Tự đánh giá thể trạng | Có Tạng thể âm dương 12 câu, Thần số sức khỏe; bộ Đông y chờ duyệt | Dùng lại |
| Học viện theo nhóm | Có vai trò, Thầy duyệt, trắc nghiệm, quyền có hạn | Dùng lại, vẫn cần tài khoản |
| Đặt lịch | Có, tối đa 3 khách mỗi ngày | Dùng lại |
| Quản trị nội dung | Có cho Nhật ký hành trình, 84 Asana, 108 pháp, tài liệu học. Bài viết khác nằm trong mã | Xây kho nội dung chung |
| Đăng nhập không mật khẩu | Chưa | Chặng 5 |

## 4. Thứ tự sáu chặng

| Chặng | Làm gì | Xong khi |
|---|---|---|
| 1. Kiến trúc nền tảng | Kiểm kê, mười tài liệu này, chốt Q1–Q5 | Thầy duyệt |
| 2. Trải nghiệm người dùng | Chào đón, tên gọi, màn Hôm nay, năm mục, dùng tự do | Thầy duyệt bản xem thử trên điện thoại |
| 3. Tiện ích miễn phí | Đồng hồ thiền, hơi thở, Khám phá, nhật ký cơ bản | Dùng được khi mất mạng, không cần tài khoản |
| 4. Quản trị nội dung | Kho nội dung, soạn, duyệt, hẹn ngày đăng, tải audio | Thầy tự đăng được một bài không cần sửa mã |
| 5. Kết nối chuyên sâu | Đăng nhập không mật khẩu, đồng bộ tùy chọn, quyền riêng tư | Kiểm thử quyền và hồ sơ pháp lý đạt |
| 6. Hoàn thiện PWA | Ngoại tuyến có chọn lọc, máy thật, phát hành | Đạt tệp 10 |

Mỗi chặng ra bản xem thử riêng. Chặng sau không bắt đầu lên web khi chặng trước chưa được duyệt.

## 5. Sao lưu và khôi phục

| Thứ cần giữ | Cách giữ | Cách quay lại |
|---|---|---|
| Mã, trang, hình | Gắn mốc `truoc-chang-N` trên GitHub trước khi gộp; một gói `git bundle` trong tệp dự án | Gộp bản đảo ngược, hoặc chọn bản cũ trong Cloudflare (Deployments) |
| Dữ liệu người dùng | Durable Object SQLite quay lại được mọi lúc trong 30 ngày qua; trước chặng 4 và 5 xuất thêm một bản | Khôi phục theo mốc thời gian, chỉ Thầy bấm |
| Địa chỉ cũ | `03a-BANG-URL.csv` + `_redirects` | Kiểm tự động mọi địa chỉ trước mỗi lần gộp |
| Nhật ký trên máy khách | Giữ nguyên khóa `app-tt`; bản mới phải đọc được dữ liệu cũ | Chỉ thêm ô, không đổi nghĩa ô cũ |

Nguyên tắc: cơ sở dữ liệu chỉ **thêm** bảng, thêm cột. Nhờ vậy quay về mã cũ vẫn chạy. Nguồn: [SQLite Durable Objects](https://developers.cloudflare.com/durable-objects/api/sql-storage/), [xuất dữ liệu](https://developers.cloudflare.com/durable-objects/observability/export-database/).

## 6. Rủi ro

| Mã | Rủi ro | Mức | Cách xử lý |
|---|---|---|---|
| R1–R3, R6 | Ghi ở tệp riêng của dự án (00-RUI-RO-RIENG) | Cao | Trình Thầy trong bản tóm tắt |
| R4 | Khách không tài khoản mất nhật ký khi xóa trình duyệt. Safari xóa dữ liệu sau bảy ngày dùng Safari mà không mở lại web; app đã cài ra màn hình chính có bộ đếm riêng | Vừa | Nhắc cài app, nút xuất, lời giải thích rõ |
| R5 | 108 huyệt, 84 asana, 108 pháp lành gần như chưa có nội dung đã duyệt | Vừa | Không mở cổng rỗng; mở từng bài khi duyệt |
| R7 | Nhạc và chuông khi khóa màn hình iPhone không ổn định | Vừa | Thử máy thật, không hứa trước |
| R8 | Nhiều luồng cùng sửa `build.py`, `style.css` | Vừa | App có thư mục và CSS riêng |
| R9 | Màu xanh phụ và vàng của bảng màu không đủ tương phản để viết chữ | Thấp | Đã có sắc đậm thay thế, tệp 05 |

## 7. Chi phí dự kiến

| Chặng | Tăng thêm mỗi tháng |
|---|---|
| 1–3 | 0 đồng |
| 4, kho audio trên Cloudflare R2 | 0 đồng trong 10 GB đầu, khoảng 0,02 USD cho mỗi GB sau đó |
| 5, gửi thư đăng nhập | Cloudflare Workers Paid từ 5 USD (khoảng 130.000 đồng), gồm 3.000 thư; hoặc dịch vụ đăng nhập có gói miễn phí tới 50.000 người |
| Mã OTP qua tin nhắn | Tính tiền từng tin. Đề nghị không dùng giai đoạn đầu |

Nguồn: [Email Service](https://developers.cloudflare.com/email-service/platform/pricing/), [R2](https://developers.cloudflare.com/r2/pricing/), [Durable Objects](https://developers.cloudflare.com/durable-objects/platform/pricing/).

## 8. Câu chờ Thầy quyết

| | Câu | Đề nghị |
|---|---|---|
| Q1 | Tên: "Đồng Hành Sức Khỏe" hay "Không gian Sức khỏe Tỉnh thức"? | ĐÃ CHỐT 02/01/2027: Không gian Sức khỏe Tỉnh thức Việt, tên ngắn "Tỉnh thức Việt" |
| Q2 | Mở app cho dùng tự do, thay việc bắt đăng ký từ sáng 02/01? | ĐÃ CHỐT 02/01/2027: mở tự do. Nhóm học chuyên sâu vẫn cần tài khoản và Thầy duyệt |
| Q3 | Trang chủ web và màn hình chính app là một hay hai? | ĐÃ CHỐT 02/01/2027 16:01: một cửa. Lần đầu gõ tên miền thấy cổng chào, các lần sau vào thẳng Hôm nay; trang chủ cũ thành trang giới thiệu Thầy Nhơn (xem 02, mục 1) |
| Q4 | Phông: hai họ hay mỗi chủ đề một phông? | ĐÃ CHỐT 02/01/2027: app dùng hai họ; trang đọc trên web giữ phông hoài cổ |
| Q5 | Duyệt kiến trúc, cho làm bản xem thử chặng 2? | ĐÃ DUYỆT 02/01/2027: làm bản xem thử, chưa đưa lên web |

Việc khác cần Thầy, không chặn chặng 2: câu tỉnh thức bổ sung, xác nhận 108 lời nguyện được mở lại, thu âm, nguồn nhạc nền. Không cần logo app mới: dùng ấn triện đỏ.
