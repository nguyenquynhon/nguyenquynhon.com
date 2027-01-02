# 02 · KIẾN TRÚC THÔNG TIN

## 1. Một cửa vào (Thầy chốt 02/01/2027)

Gõ nguyenquynhon.com là vào thẳng màn **Hôm nay**. Không còn trang chủ giới thiệu riêng.

```mermaid
flowchart LR
  G[Google, Facebook, Zalo] --> A["nguyenquynhon.com/ (màn Hôm nay, năm khu)"]
  G --> T[Các trang nội dung đang mở]
  T -->|Lưu, Thực hành bài này| A
  A -->|Khám phá mở bài| T
  I[App đã cài ra màn hình chính] --> P["/app/ (cùng năm khu)"]
  A --> M[Máy chủ dùng chung: bài, đặt lịch, tài khoản]
  P --> M
```

Để gộp mà không mất gì:

- **Google.** `/` là HTML có chữ sẵn: tên "Thầy Nhơn – Yoga & Y học cổ truyền", hai chuyên môn, địa chỉ, điện thoại, liên kết tới các trang chính, dữ liệu địa phương. Lời chào và phần cá nhân hóa do máy khách điền sau. Tiêu đề và mô tả trang giữ như hiện nay. Thứ hạng vẫn có thể thay đổi, nên đo trước và sau.
- **Khách mới.** Màn Hôm nay có một khối ngắn "Về Thầy Nhơn" và lối Đặt lịch, dẫn tới `/ve-toi/` và `/dat-lich/`. Không dùng chân dung làm bìa.
- **Các phần của trang chủ cũ** (hai trụ cột, sáu cửa, sự kiện, chứng nhận, liên hệ) chia về năm khu, không bỏ phần nào. Mã trang chủ cũ giữ trong kho để quay lại được.
- **App đã cài** vẫn mở ở `/app/`, không hỏng biểu tượng hay dữ liệu trên máy; cùng tên miền nên `/` và `/app/` dùng chung dữ liệu ấy.
- Bài viết chỉ có **một bản** ở địa chỉ web; Khám phá dẫn tới bản ấy, không chép lại.

Trang chủ đang chạy giữ nguyên cho tới khi Thầy duyệt bản xem thử.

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

`sitemap.xml` giữ 77 địa chỉ. Bài ẩn chỉ vào sitemap sau khi Thầy duyệt mở lại. `/app/` để ngoài Google, vì `/` đã là bản cho Google đọc.

## 5. Quy tắc

- Thanh dưới luôn đúng năm mục, chữ không quá hai từ, Thực hành nổi ở giữa. Ẩn khi đang thiền, đang tập.
- Không quá ba lần chạm từ Hôm nay tới lúc bắt đầu tập.
- "Nhật ký hành trình" (bài Thầy đăng) luôn ghi đủ tên, để không lẫn với "Nhật ký" của người dùng.
- Sản phẩm, học phí chỉ ở Của tôi. Hôm nay và Thực hành không bán hàng.
