# 02 · KIẾN TRÚC THÔNG TIN

## 1. Cổng chào, rồi vào Không gian (Thầy chốt 02/01/2027, 16:01)

Lần đầu gõ nguyenquynhon.com thì gặp **cổng chào**. Khai tên gọi xong thì vào màn **Hôm nay**. Các lần sau vào thẳng Hôm nay, lời chào có tên khách ở góc trên.

```mermaid
flowchart TD
  U[Gõ nguyenquynhon.com] --> Q{Máy đã nhớ khách?}
  Q -->|Chưa| C[Cổng chào: hỏi tên] -->|Bắt đầu hành trình hoặc Khám phá tự do| H[Hôm nay, năm khu]
  Q -->|Rồi| H
  G[Link bài viết, sự kiện, sản phẩm, Google] --> T[Vào thẳng trang đó]
  H -->|Chạm ấn triện| V[Trang giới thiệu Thầy Nhơn, là trang chủ hiện nay]
  H -->|Khám phá| T
```

- **Cổng chào (bản chỉnh 17:23):** ấn triện góc trên, tên Không gian lớn nhất, chân dung tròn bên phải kèm lời giới thiệu, hỏi xưng hô (mặc định Anh/Chị) và tên. Không hỏi ngày sinh, địa chỉ, điện thoại, email. Ba lối: "Bắt đầu hành trình", "Khám phá tự do, không cần đăng ký", "Kết nối thành viên".
- **Nhớ khách** trên chính máy đó. Xóa dữ liệu trình duyệt hoặc mở ẩn danh thì thấy lại cổng chào.
- **Trang chủ hiện nay** giữ trọn nội dung và hình thức, chuyển thành trang giới thiệu có địa chỉ riêng.
- **Google.** `/` có chữ sẵn: giới thiệu, dịch vụ, liên hệ, dữ liệu địa phương. Thứ hạng vẫn có thể thay đổi, nên đo trước và sau.
- **Màn Hôm nay hai vùng:** vùng tĩnh (cảnh theo giờ, lời chào, thông điệp theo buổi, một bài để bắt đầu) không có sự kiện hay quảng bá; vùng động ở dưới: cảm nhận và nhật ký, năm trụ cột, Hiểu mình hơn, sự kiện và bài mới.
- Bài viết chỉ có **một bản** ở địa chỉ web; Khám phá dẫn tới bản ấy.

Web đang chạy giữ nguyên cho tới khi Thầy duyệt bản xem thử.

## 2. Năm khu

```mermaid
flowchart TD
  C[Chào đón, chỉ lần đầu] --> H
  subgraph Thanh dưới
    H[Hôm nay] --- K[Khám phá] --- P((Thực hành)) --- N[Nhật ký] --- T[Của tôi]
  end
  H --> P
  H --> N
  K --> P
  P -->|hỏi trước khi ghi| N
  T --> TK[Tài khoản tùy chọn]
  T --> HV[Học viện, khóa học] --> TK
  T --> DL[Đặt lịch]
```

| Khu | Câu hỏi của người dùng | Mục bên trong |
|---|---|---|
| Hôm nay | Hôm nay mình làm gì? | Lời chào · Thông điệp · Một ngày tỉnh thức · Cảm nhận nhanh · Năm trụ cột · Công cụ hiểu mình · Góc Thầy Nhơn · Thông tin mới |
| Khám phá | Mình muốn hiểu thêm | Theo nhu cầu · Theo chuyên ngành · Công cụ hiểu mình · Thư viện · Tìm kiếm |
| Thực hành (giữa) | Mình muốn bắt đầu ngay | Thiền · Hơi thở · Vận động, yoga phục hồi · Tự dưỡng sinh · Lời nguyện · Âm thanh |
| Nhật ký | Mình đang ra sao? | Ghi nhanh · Thân, Tâm, Trí · Lịch · Lịch sử thực hành · Biểu đồ |
| Của tôi | Phần riêng của mình | Tên gọi · Đã lưu · Học viện · Dịch vụ, đặt lịch · Cộng đồng · Cài đặt · Quyền riêng tư · Người sáng lập |

### Khám phá: cùng một bài, hai lối vào

| Theo nhu cầu | Dẫn tới |
|---|---|
| Khó ngủ | Hạ nhịp trước khi ngủ, Dưỡng sinh buổi tối |
| Mỏi cổ vai gáy | Giãn vai gáy, Chăm sóc một vùng |
| Căng thẳng | Dừng lại 3 phút, Hơi thở, Hàm dưỡng tâm hồn |
| Người cứng, ít vận động | Đánh thức khớp, Vận động |
| Ăn uống chưa ổn | Bữa ăn, Ăn ít lại |
| Muốn hiểu thể trạng | Tạng thể âm dương, Bản đồ sức khỏe |

| Theo chuyên ngành | Địa chỉ dùng lại | Hiện trạng |
|---|---|---|
| Y học cổ truyền | `/nen-tang-chuyen-mon/y-hoc-co-truyen/` | Mở |
| Yoga trị liệu, Ayurveda | `/nen-tang-chuyen-mon/yoga-ayurveda/` | Mở, đang chung một trang |
| Y học tự nhiên | `/nen-tang-chuyen-mon/y-hoc-tu-nhien/` | Mở |
| Đồng Ứng, Diện Chẩn | `/nen-tang-chuyen-mon/dong-ung-dien-chan/` | Mở, đang chung một trang |
| Kinesiology · Khí công | `/nen-tang-chuyen-mon/kinesiology/` · `khi-cong/` | Mở |
| Triết lý Nhân Y Đạo | `/nhan-y-dao/triet-ly-nhan-y-dao/` | Mở, 11 trang |
| 108 huyệt · 84 Asana · 108 pháp lành | giữ địa chỉ cũ | Chưa đủ dữ liệu, chưa hiện |

Đề án tách Yoga và Ayurveda, Đồng Ứng và Diện Chẩn thành mục riêng. Đề nghị: hai ô cùng mở một trang, chỉ tách khi Thầy gửi thêm nội dung, để không sinh trang trùng.

## 3. Địa chỉ trong ứng dụng

Giữ kiểu `#` đang chạy để không hỏng liên kết đã chia sẻ và app đã cài.

| Khu | Địa chỉ mới | Địa chỉ cũ vẫn mở được |
|---|---|---|
| Hôm nay | `/app/#hom-nay` | `#hom-nay` |
| Khám phá | `/app/#kham-pha`, `#kham-pha/<chủ đề>` | `#ban-do`, `#bai-viet` |
| Thực hành | `/app/#thuc-hanh`, `#thien`, `#tho` | `#tap`, `#tap/<bài>`, `#tru/<trụ cột>`, `#ngoi`, `#chuong`, `#hat` |
| Nhật ký | `/app/#nhat-ky`, `#nhat-ky/<ngày>` | `#lich`, `#lich/<ngày>` |
| Của tôi | `/app/#cua-toi`, `#cua-toi/<mục>` | `#ca-nhan`, `#tai-khoan/*`, `#hoc`, `#vai-tro`, `#nhac`, `#hoi-thay`, `#gop-y`, `#chia-se`, `#an-toan` |

## 4. Sitemap

```
/                         Màn Hôm nay, năm khu
/app/                     Cùng ứng dụng, cho bản đã cài
/suc-khoe-tu-than/        Năm trụ cột, tự đánh giá           → Khám phá, Thực hành
/nen-tang-chuyen-mon/     Chuyên ngành                       → Khám phá
/nhan-y-dao/triet-ly-…/   Triết lý                           → Khám phá
/than-so-hoc-suc-khoe/    Bản đồ sức khỏe                    → Khám phá
/thuc-hanh/               Bài thực hành, an toàn             → Thực hành
/cham-soc-duong-sinh/ /cham-soc/ /san-pham/ /dat-lich/       → Của tôi
/cong-viec/               Đào tạo; nhật ký hành trình        → Của tôi; Hôm nay
/su-kien/                 Sự kiện                            → Hôm nay
/ve-toi/ /quyen-rieng-tu/                                    → Của tôi
/quan-tri/                Quản trị (không hiện, không lập chỉ mục)
```

`sitemap.xml` giữ 77 địa chỉ. Bài ẩn chỉ vào sitemap sau khi Thầy duyệt mở lại. `/app/` để ngoài Google, vì trang chủ và các trang nội dung đã là bản cho Google đọc.

## 5. Quy tắc

- Thanh dưới luôn đúng năm mục, chữ không quá hai từ, Thực hành nổi ở giữa. Ẩn khi đang thiền, đang tập.
- Không quá ba lần chạm từ Hôm nay tới lúc bắt đầu tập.
- "Nhật ký hành trình" (bài Thầy đăng) luôn ghi đủ tên, để không lẫn với "Nhật ký" của người dùng.
- Sản phẩm, học phí chỉ ở Của tôi. Hôm nay và Thực hành không bán hàng.
