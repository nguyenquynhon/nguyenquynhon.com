# CLAUDE.md · Dự án website nguyenquynhon.com

Tệp này để Claude Code đọc đầu tiên. Nó tóm tắt mọi điều đã thống nhất với chủ dự án trước khi chuyển sang đây.

## 1. Chủ dự án và thương hiệu

- **Chủ dự án:** Nguyễn Quý Nhơn, Y sĩ YHCT tại Quảng Ngãi. Pháp danh là **Đức Nghiêm Trí**, cũng là tên thương hiệu. Trong chat, gọi là "Thầy", xưng "con". Trên website, tên hiển thị là **"Quý Nhơn"** (chưa chốt việc đổi sang "Thầy Nhơn").
- **Thương hiệu:** Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt.
- **Khẩu hiệu:** Hiểu mình · Biết chăm sóc · Sống tỉnh thức.
- **Liên hệ** (chỉ dùng các thông tin này):
  - Điện thoại / Zalo: 0915.472.315
  - Email: ducnghiemtri@gmail.com
  - Địa chỉ: 5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi
- **Cộng đồng Connecty "Sức khoẻ Tỉnh Thức Việt":**
  - Thảo luận: https://connecty.vn/com/459/discussion
  - Học: https://connecty.vn/com/459/learning
  - Chưa xác nhận Connecty có API, SSO hay cho nhúng trang. Không được giả định là có.
- **LOGO WEB HIỆN TẠI (Thầy chốt 06/12/2026): "Hơi thở tỉnh thức"** (Thầy dặn 06/12/2026: biểu tượng vẫn gọi là Hơi thở tỉnh thức; hình là hoa hướng dương vàng nhiều cánh trên nền xanh đậm, không gọi là sen), ảnh Thầy gửi lưu ở logo/hoi-tho-tinh-thuc/goc-thay-gui.png. Tách nền bằng `python3 -I logo/hoi-tho-tinh-thuc/tach_hoa.py <ảnh gốc> <thư mục ra>` → (đổi tên file ra thành hoi-tho-tinh-thuc-*) site/assets/hoi-tho-tinh-thuc-96.png, -160.png (đầu trang, chân trang, hoa văn chương, Cộng đồng), hoi-tho-tinh-thuc-trang.png (logo chìm trôi ở Lời mở), favicon.png (ô bo góc nền xanh), apple-touch-icon.png, icon-512.png. Mẫu "Sen trong một hơi thở" (05/12) không dùng. Đèn Minh Tâm trên bìa và hoa văn nền hoa-van.svg vẫn theo logo cũ. Đừng chạy lại logo/tao_logo.py để làm logo web.
- **Logo cũ "Tỉnh thức nở hoa" (thay ngày 06/12/2026, chỉ còn trong đèn Minh Tâm):** vòng hơi thở để hở, bên trong có 5 cánh sen và một mặt trời vàng.
  - MÀU CÁNH CHỐT 04/12/2026: Thầy chọn bộ "A · Sen hồng" — một tông hồng sen, cánh giữa đậm nhất (#E393A1/#A85567), hai cánh trong (#EBB3BC/#B9707E), hai cánh ngoài nhạt nhất (#F3D3D6/#C98F98); KHÔNG dùng 5 màu ngũ hành nữa (Thầy: gây rối tâm). favicon.png, apple-touch-icon.png chụp lại từ logo.svg.
  - (Cũ, đã thay) 5 cánh sen mang màu ngũ hành, xếp theo vòng tương sinh từ trái sang phải: ngoài trái Thủy (lam) → trong trái Mộc (lục) → giữa Hỏa (đỏ son, vươn lên mặt trời Thức) → trong phải Thổ (vàng nghệ) → ngoài phải Kim (trắng ngà); hai cánh ngoài gặp nhau ở gốc khép vòng Kim → Thủy. Không còn dùng cách gán ngũ đại cũ (Địa/Thủy/Hỏa/Phong/Không) cho cánh logo.
  - Cánh sen bầu tròn như sen thật, đầu cánh tròn, không có mũi nhọn hướng lên ngọn đèn (Thầy dặn).
  - Vòng hơi thở đậm (nét 10/120), hở phía trên; bên trong nét vòng khắc ẩn chú Dược Sư bằng tiếng Phạn (Thầy chọn, 02/12/2026): "Tadyathā · Oṃ · Bhaiṣajye · Bhaiṣajye · Bhaiṣajya · Samudgate · Svāhā", ứng với bản Hán của ngài Huyền Trang (Đát điệt tha · Án · Bệ sát thệ · Bệ sát thệ · Bệ sát xã · Tam một yết đế · Tóa ha). Chú này không có bản Pali vì kinh Dược Sư thuộc Đại thừa. Chỉ thấy rõ khi logo lớn.
  - Sinh logo bằng `python3 logo/tao_logo.py` (ghi 4 bản SVG + site/assets/logo.svg); build.py dùng chung dữ liệu cánh/chú từ file này cho đèn trang chủ; đảo Về nhà có bản sao màu cánh trong main.js (veNguoi).
  - Mặt trời vàng là **Thức**. Năm cánh cộng mặt trời thành **lục đại**.
  - File logo nằm trong `logo/`. Tre trúc không dùng trong logo; chỉ dùng cho ảnh nền, ảnh minh họa (Thầy chốt 03/12/2026).

## 2. Quy tắc bắt buộc

1. Dùng ngôn ngữ đơn giản. Không làm chức năng thừa.
2. Không xoá dữ liệu. Không đổi tên miền hay DNS. Không ghi đè website đang chạy. Không đổi cấu hình quan trọng khi Thầy chưa đồng ý.
3. Không bao giờ hỏi mật khẩu, OTP hay khoá bí mật trong chat.
4. Chưa kiểm tra thì không nói một kết nối "đã chạy".
5. **Nội dung sức khoẻ phải được Thầy duyệt trước khi đăng.** AI không chẩn đoán, không kê đơn, không đưa phác đồ cá nhân.
6. Chân trang luôn có câu: "không thay thế chẩn đoán và điều trị y khoa".
7. **Ảnh (THAY ĐỔI 06/12/2026):** Thầy dặn GỠ mọi hình có mặt Thầy trên web, CHỈ giữ một hình là ảnh Thầy trong tranh Lời mở trang chủ (bia/hieu-minh). Không thêm ảnh chụp Thầy ở chỗ khác. Dùng tranh/ảnh không mặt người.
8. Ưu tiên chi phí thấp, miễn phí trước.
9. Không sao chép mã hay tài nguyên của chuahunglong.com. Chỉ học cách bố cục và tự viết lại.
10. Pháp mang tính tâm linh hoặc văn hoá (thần số học, tần số, màu sắc, phong thuỷ, năng lượng bàn tay…) phải gắn nhãn "Góc nhìn văn hóa · tâm linh". Không ghi là chữa bệnh. Ghi rõ "hỗ trợ thư giãn, không thay thế điều trị".

## 2b. Bản 2 (01/12/2026)

- Trang chủ dựng lại theo nhịp bố cục chuahunglong.com (tự viết lại mã): màn thắp đèn → 01 Lời mở → 02 Nơi đồng hành (biển vàng Học viện + 4 điểm đến) → 03 Hành trình (khung lễ + sách lật + 3 thẻ số) → 04 Vòng sáu cánh (4 trụ cột + Về nhà + 108 Pháp Lành "sắp ra mắt") → 05 Thẻ khung vàng các chương trình → 06 Sách · 07 Sản phẩm → 08 Bài viết → chân trang.
- Menu (Thầy chốt 02/12/2026 tối, theo ảnh bìa): Về Nhà (ve-nha) · Tỉnh Thức (tinh-thuc) · Y Đạo (y-dao) · Đào Tạo (thuc-hanh) · Cộng Đồng (dong-hanh) + nút "Đăng nhập" (mở Connecty). Bài viết chỉ còn ở chân trang. Tên "Pháp lành" để dành cho trang 108 Pháp Lành sau này.
- Nội dung chứng chỉ, chương trình, sản phẩm lấy theo hồ sơ tổng thể Thầy gửi (Yoga Therapy 100 giờ IYA, GPHN 802/QNG-GPHN…). Danh sách cũ (Yoga 200H, Yin Yoga, Reiki cấp 1–2…) đã bỏ, chờ Thầy xác nhận.
- Trang chủ: màn "Thắp đèn tâm" theo cấu trúc cũ (THAP_DEN_GOC, Thầy chốt 02/12/2026): lúc đầu chỉ có ngọn đèn + nút "Nhấn giữ, bình tâm hơi thở để thắp ngọn đèn tâm"; giữ 4 giây xong mới hiện tên Đức Nghiêm Trí, khẩu hiệu và "Bước vào nhà ↓". THAP_DEN_DEN (bản tên hiện sẵn) để dành. Cảnh vườn tâm chỉ dùng ở trang Về nhà. Cảnh cây bên hồ cũ để dành trong KHONG_GIAN_CAY (không hiển thị).
- (Cũ) Màn đầu · Không gian (02/12/2026): tranh SVG cây đại thụ bên hồ, 8 cánh cổng Yoga dọc thân cây từ gốc (Yama) lên ngọn (Samadhi), mặt trời Thức trên ngọn, người ngồi thiền quay lưng trong vòng hơi thở + 5 cánh sen của logo. Sửa trong build.py: TAM_CHI, VI_TRI_CONG, canh_cay(). Muốn thay bằng ảnh riêng: chép ảnh vào site/assets/img/, ghi tên vào ANH_KHONG_GIAN, chỉnh VI_TRI_CONG cho khớp thân cây.
- Trang Về nhà (02/12/2026): đảo nhỏ kéo để xoay (vẽ bằng JS trong main.js), 8 cánh cổng Yoga có ghim số vàng, biển vàng, thanh menu 8 cổng; nội dung 8 con đường nguyên văn lời Thầy (CONG trong build.py). Vị trí cổng: VI_TRI_DAO. Menu có thêm "Về nhà".
- Xem trước: artifact https://claude.ai/artifact/THEV6CJk4GZHz6ZTdZ3RWJ

## 3. Kỹ thuật hiện tại

- Website tĩnh: HTML, CSS và JS thuần. Không có framework, không có backend.
- `build.py` sinh ra mọi trang trong `site/` từ một khuôn chung. **Sửa nội dung trong build.py rồi chạy `python3 build.py`.** Không sửa tay file .html rồi chạy lại build.py, vì build.py sẽ ghi đè.
- Xem thử: `cd site && python3 -m http.server 8000`.
- Hosting đề xuất: Netlify hoặc Cloudflare Pages, đều miễn phí. Tên miền **nguyenquynhon.com chưa mua** (đã kiểm tra RDAP ngày 27/11/2026, trả về 404).
- Biểu mẫu: `CAI_DAT.formEndpoint` trong `main.js` đang để trống. Khi trống, form gửi qua mailto và Zalo. Muốn nhận form qua Formspree thì điền endpoint vào đây.

### Cấu trúc

```
build.py                 Bộ sinh trang (MENU, THAP_DEN, CHUONG, sach(), BANG_TIN…)
site/index.html          Trang chủ: tháp đèn (giữ 4 giây để thắp) + sách lật 5 chương + bảng tin
site/ve-nha.html         Cửa 01 · Về nhà (vòng thở 4s/6s × 6, 5 câu tự soi)
site/tinh-thuc.html      Cửa 02 · Tỉnh thức (câu chuyện, pháp danh)
site/y-dao.html          Cửa 03 · Y đạo (triết lý, phương pháp, bằng cấp)
site/thuc-hanh.html      Cửa 04 · Thực hành (lớp 7/21/30 ngày + form)
site/dong-hanh.html      Cửa 05 · Đồng hành (dịch vụ, đặt lịch, bản đồ)
site/bai-viet.html       Danh sách bài · site/bai-viet/tho-4-6.html là bài mẫu
site/assets/style.css    Giao diện tối: --nen #071011, --chu #F4EDDF, --vang #E1B65B
                         Phông Cormorant Garamond (tiêu đề) + Be Vietnam Pro (chữ)
site/assets/main.js      Menu, hiện dần khi cuộn, vòng thở, form, đom đóm (canvas),
                         thắp đèn (sessionStorage 'da-thap-den'), sách lật (phím, vuốt),
                         bảng tin hiện 1 lần mỗi phiên, nút âm thanh
site/assets/logo.svg     Logo bản tối · favicon.png, apple-touch-icon.png
site/assets/img/         12 ảnh thật của Thầy (lấy từ Google Drive)
site/assets/am-thanh/    CHỜ file nen.mp3 do Thầy gửi
du-lieu/108-phap-lanh.json|csv   Dữ liệu 108 Pháp Lành (bản nháp, đang chờ duyệt)
logo/                    Bộ logo SVG: sáng, tối, đơn sắc, âm bản
```

### Ảnh và chương sách (trong build.py)

| Chương | Ảnh |
|---|---|
| 01 Người kỹ sư | bang-day.jpg |
| 02 Đau bệnh | tinh-lang.jpg |
| 03 Gặp Y đạo | cham-soc-vai.jpg |
| 04 Đức Nghiêm Trí | nguyen-nguyen.jpg |
| 05 Con đường hôm nay | dang-tram.jpg |

Ảnh chân dung chính là `chan-dung.jpg`. Ô `<p class="cho">[Quý Nhơn bổ sung…]</p>` là chỗ Thầy cần tự viết, hiện có ở chương 02, chương 04, lịch lớp, học phí và giờ mở cửa.

## 4. 108 Pháp Lành: cốt lõi nội dung

Đây là phần song song với "99 Âm Nguyện" của chùa Hưng Long. Thầy là Phật tử chùa Hưng Long, nên chỉ học cách làm, không sao chép.

- **Trục:** lục đại × 18 = 108. Có **12 góc nhìn** = 6 đại × (Thân / Tâm), mỗi góc nhìn 9 pháp.

  | Số | Đại | Góc nhìn |
  |---|---|---|
  | 1–9 | Địa | Thân Vững Như Đất |
  | 10–18 | Địa | Tâm Vững Như Đất |
  | 19–27 | Thủy | Thân Mềm Như Nước |
  | 28–36 | Thủy | Tâm Trong Như Nước |
  | 37–45 | Hỏa | Thân Ấm Như Lửa |
  | 46–54 | Hỏa | Tâm Sáng Như Lửa |
  | 55–63 | Phong | Thân Thông Như Gió |
  | 64–72 | Phong | Tâm Nhẹ Như Gió |
  | 73–81 | Không | Thân Thoáng Như Không |
  | 82–90 | Không | Tâm Rộng Như Không |
  | 91–99 | Thức | Thân Biết Mình |
  | 100–108 | Thức | Tâm Sáng Biết Mình |

- **Cách đặt tên:** "Pháp Lành [số] · [tên 4 âm]", kèm một dòng phụ đề.
- **Mỗi trang pháp có:**
  - Hiểu (kiến thức)
  - Hành (thực hành)
  - Ngộ (chân lý sống)
  - Khi nào không nên làm
  - Thẻ liên quan
- **Dữ liệu:** `du-lieu/108-phap-lanh.json`. Nguồn gốc là bảng Claude Sheets "108 Pháp Lành · Bản nháp để Thầy duyệt". **Cả 108 pháp đang "Chờ duyệt"**, chưa được đăng lên web khi Thầy chưa chuyển sang "Đồng ý".
- **Thầy đã chốt:**
  - Giữ chữ "Yoga".
  - "Năng lượng số" = thần số học và số huyền học (gắn với sách *Bản đồ số học chữa lành*).
  - Có thêm thuốc nam: mía gừng, sắn dây, cháo hành, nước chanh, lá trinh nữ.
  - Có thêm: sấy chân, sấy gáy, nhịn ăn, tần số, màu sắc, ngôn từ, năng lượng bàn tay, rải tâm từ, bố thí tâm pháp.
  - Thầy sẽ còn bổ sung thêm góc nhìn.

### Trang "108 Pháp Lành" cần dựng (chưa làm)

Khách tìm pháp theo nỗi lo của họ, không theo lục đại. Thiết kế đề xuất:

1. **Cửa "Tôi đang…":** khó ngủ, đau mỏi vai gáy và lưng, căng thẳng, mệt, tiêu hoá kém, cảm lạnh hoặc nóng trong, buồn giận, dính điện thoại, muốn sống chậm. Mỗi nỗi lo dẫn tới 5–9 pháp.
2. **Bộ lọc:** thời gian (1 phút / 5–15 phút / 30 phút trở lên), nơi làm, dụng cụ, Thân/Tâm, có hoặc không có góc nhìn tâm linh.
3. **Lọc an toàn:** có thai, tiểu đường, cao huyết áp, đau gối. Ẩn pháp không hợp và ghi lý do.
4. **Gợi ý sẵn:**
   - 9 Pháp Khởi Đầu
   - "Pháp của giờ này" theo 12 canh giờ
   - Trắc nghiệm 3 câu, trả về 3 pháp
   - Lộ trình 7 ngày / 21 ngày (nối sang Connecty)
5. **Danh sách:** có chip theo đại và ô tìm kiếm hiểu từ đồng nghĩa ("đau cổ" ra pháp vai gáy).
6. **Trang chi tiết:** Hiểu · Hành · Ngộ. Có chuỗi 108 hạt để đánh dấu tiến độ, lưu trong localStorage và bọc try/catch.

Dữ liệu còn thiếu cột cho các bộ lọc trên: `giup_gi`, `noi_lo[]`, `thoi_gian`, `noi_lam`, `dung_cu`, `gio_hop`, `khong_nen[]`. Thầy cần duyệt các cột này trước khi dựng trang.

## 5. Việc đang chờ Thầy quyết

- [ ] Gọi "Thầy Nhơn" hay "Quý Nhơn" trên web
- [ ] Giữ nền tối hiện tại, hay đổi sang bảng màu sáng
- [ ] Menu: đề xuất 4 mục, có chữ dọc 德嚴智 làm nền mờ và nút "Vào cộng đồng"
- [ ] Mua tên miền nguyenquynhon.com
- [x] Âm thanh nền: nen.mp3 (bài 1, 0:00–3:00, cắt từ file nhạc cổ phong Thầy gửi; Thầy đồng ý dùng 03/12/2026). Phát khi bấm nút loa, tiếp tục khi chuyển trang.
- [ ] Viết các ô `[Quý Nhơn bổ sung…]`
- [ ] Duyệt 108 Pháp Lành, rồi viết Hiểu – Hành – Ngộ (bắt đầu từ đại Phong)
- [ ] (Tuỳ chọn) Supabase để đếm số người thắp đèn và số lời nguyện. Đăng nhập và khoá học thì để Connecty lo, không tự xây.

## 6. Thứ tự làm tiếp theo gợi ý

1. Thêm `site/108-phap-lanh.html` và trang chi tiết, sinh từ JSON trong build.py.
2. Thêm "108 Pháp Lành" vào MENU.
3. Kiểm tra trên điện thoại (390px) và máy tính (1280px). Có thể chụp màn hình bằng Playwright.
4. Đưa lên Netlify hoặc Cloudflare Pages bằng tên miền tạm, chờ Thầy duyệt rồi mới gắn tên miền thật.


## Về nhà · bản ảnh (02/12/2026, Thầy gửi ảnh)
- Ảnh "Bình minh thiền bên hồ sen" của Thầy: site/assets/img/ve-nha-tam-canh-cong.jpg (+ bản -900). 8 vòng sáng trên ảnh là 8 nút bấm (.vn-nut), tâm đặt theo VI_TRI_ANH (pixel trên ảnh 1448×1086). Đổi ảnh thì đo lại VI_TRI_ANH.
- 8 vòng trên ảnh đồng bộ với 8 nút vàng (.dao__menu): bấm bên nào cũng chọn cùng một cổng, biển vàng cố định "GIÁC NGỘ TỰ THÂN" + dòng "Mỗi cánh cổng là con đường quay về ngôi nhà tỉnh thức" (Thầy chốt); khi chọn cổng thì tên cổng + tóm lược hiện dưới biển; nút "Đường về nhà"; đầu trang chỉ còn dòng nhỏ "01 Về nhà" (bỏ chữ "Về nhà" to và dòng phụ theo lời Thầy; h1 ẩn cho máy đọc). Tên cổng ghi tiếng Việt kèm (tiếng Phạn), ví dụ "Điều hòa hơi thở (Pranayama)". Nút cổng 8 Samadhi không có mũi tên.
- TOM_TAT trong build.py: tóm lược nguyên văn của Thầy (bản mới). SAU: phần "Tìm hiểu sâu hơn" (dòng phụ · Ý nghĩa · Con đường quay vào trong), nguyên văn Thầy, hiện có cổng 3–8; cổng 1–2 chờ Thầy gửi. Lời giải thích dài trước đó (CONG) nằm trong mục "Tìm hiểu sâu hơn" của mỗi thẻ cổng.
- Đảo xoay 3D cũ không còn dùng trên trang (mã JS vẫn để, chỉ chạy khi có [data-dao]).
- Biểu tượng 8 thẻ cổng (Bát chi Yoga) cắt từ chính ảnh Về nhà: site/assets/img/cong/cong-1..8.webp (đồng bộ với 8 vòng sáng trên hình, Thầy dặn 02/12/2026). Đổi ảnh thì cắt lại theo VI_TRI_ANH.
- Trang bìa (02/12/2026, Thầy yêu cầu theo bố cục bìa chùa Hưng Long, tự vẽ lại): THAP_DEN_BIA trong build.py, hình đèn trong den_minh_tam(). "Đèn Minh Tâm" chính là logo Hơi thở tỉnh thức: vòng khắc chú Dược Sư ôm bầu đèn, 5 cánh sen ngũ hành trong bầu kính, mặt trời Thức là ngọn lửa. Chữ lớn: "Đức" (dòng nhỏ) / "Nghiêm" / "Trí", phụ đề "Đèn Minh Tâm · Hơi Thở Tỉnh Thức", chữ dọc 德嚴智 bên phải. Nhấn giữ 4 giây để thắp đèn (bầu kính sáng, lửa lay, tia sáng chéo), sau đó hiện "Bước vào nhà ↗". THAP_DEN_GOC và THAP_DEN_DEN để dành.
- Trang bìa hiện tại (02/12/2026, 22:26): ảnh "Không gian Tỉnh thức Việt" Thầy gửi, THAP_DEN_ANH trong build.py. Ảnh có sẵn chữ; thanh menu vẽ trong ảnh đã xoá. Máy tính: ảnh đủ khung, 3 lối vào (Y Đạo, Thiền học, Dưỡng sinh) là vùng bấm trên ảnh. Điện thoại: ảnh cắt phần đèn + người ngồi (bia-...-dt.jpg), chữ và 3 lối vào viết bằng HTML. Đèn Minh Tâm tỏa sáng bằng lớp CSS .bia-anh__den đặt đúng tâm đèn (35% / 27.4%). Bìa SVG vẽ tay (THAP_DEN_BIA) để dành.
- Chữ thương hiệu góc trái đầu trang: chỉ còn "Đức Nghiêm Trí" (bỏ dòng "Sức khỏe tỉnh thức Việt"), viết hoa phông Cormorant đậm, màu ngà-vàng giống tiêu đề ảnh bìa (Thầy dặn 02/12/2026).
- Mục 01 Lời mở trang chủ: nội dung Thầy viết lại (02/12/2026, 23:04), con chỉ sắp câu: đoạn mở + 3 trụ Hiểu mình / Biết chăm sóc / Sống tỉnh thức + 2 đoạn + câu kết. Có JSON-LD Person (tên, pháp danh, điện thoại, địa chỉ) và mô tả meta trang chủ mới.
- Ảnh đoạn Lời mở (02/12/2026, Thầy gửi): nguyen-quy-nhon-duc-nghiem-tri-560/1080 (.webp + .jpg, tỉ lệ 4:5, <picture> + srcset, lazy). Ảnh này cũng là og:image khi chia sẻ link. chan-dung.jpg (áo tràng nâu) vẫn giữ trong thư mục, không còn ở Lời mở.

- Lời mở (ảnh Thầy): tên "Nguyễn Quý Nhơn" + "Y sĩ Y học cổ truyền · Giấy phép hành nghề số 802/QNG-GPHN" nằm trên cạnh dưới ảnh (figcaption.khung-anh__ten). Đã xoá dòng chu-ky "Đức Nghiêm Trí · Y sĩ YHCT…" theo yêu cầu Thầy.
- Trang chủ mục 02 (Thầy, 03/12/2026): bỏ "Nơi đồng hành" (bốn nơi, liên kết trang Đồng hành). Nay là "02 · Không gian · Về nhà": ảnh 8 cánh cổng (canh_ve_nha_tc, mỗi vòng sáng dẫn sang ve-nha.html#cong-N), biển vàng GIÁC NGỘ TỰ THÂN dẫn sang ve-nha.html, menu 8 cổng. Trang dong-hanh.html (menu Cộng Đồng) vẫn giữ.
- Trang chủ mục 02 (Thầy, 03/12/2026, học bố cục màn "Không gian" của chùa Hưng Long, không chép mã): màn chuyển chương toàn màn hình section.chuong#khong-gian: dòng dẫn "Thắp đèn Minh Tâm quay về Chân Tánh.", "02 —— Không gian", chữ lớn "MINH TÂM", dòng nhỏ "Tám cánh cổng về nhà thắp sáng đèn Minh Tâm.", vạch vàng chảy xuống; nền hoa văn sen trong vòng (SVG tự vẽ). JS [data-chuong]: chữ hiện dần, trôi và mờ khi cuộn qua.
- Màn chương 02 (bản chỉnh 03/12/2026 theo ảnh Thầy): thẻ bo góc trên, viền vàng mảnh, trượt phủ lên cuối mục Lời mở; trên cùng có hoa văn "vạch vàng · hạt thoi · logo nhỏ · hạt thoi · vạch vàng", dưới là dòng dẫn cỡ vừa; dòng phụ cỡ nhỏ vừa đọc.
- Logo chốt (Thầy, 03/12/2026): giữ đèn Minh Tâm trên năm cánh sen. Tre trúc chỉ dùng cho ảnh nền và ảnh minh họa (master prompt ghi "cây tre" là không áp dụng).
- Menu Tỉnh Thức (Thầy duyệt master prompt + 5 điểm, 03/12/2026): tinh-thuc.html (tổng quan: Hiểu·Ngộ·Hành·Thức, 5 thẻ, "Một việc nhỏ hôm nay", cam kết rút gọn) + tinh-thuc/triet-ly.html, den-minh-tam.html, mot-ngay.html, thu-vien.html, loi-cam-ket.html. Chữ Triết lý, Lời cam kết, thông điệp Đèn Minh Tâm, Một ngày lấy nguyên văn master prompt. Chỗ chưa có nội dung ghi "Đang biên soạn" (.nhan-bs), không nội dung giả. Thêm bài vào thư viện: thêm dòng vào BAI_TV trong build.py. bai-viet.html nay chuyển thẳng sang Thư viện. Hành trình cá nhân không nằm ở Tỉnh Thức, giữ ở trang chủ (#hanh-trinh).
- Mỗi nội dung một nhà: Về Nhà giữ bài thở + 5 câu tự soi; Góc YHCT là bài kiến thức, Y Đạo là dịch vụ/chuyên môn. Xưng "Quý Nhơn"/"tôi" trên web.
- Không hiệu ứng phát sáng quá mức: đèn bìa chỉ thở dịu (bỏ tia xoay), 8 vòng Về Nhà không nhấp nháy, sáng nhẹ khi rê chuột.
- Kho chính thức (03/12/2026): GitHub nguyenquynhon/nguyenquynhon.com (nhánh main). Cloudflare Workers "nguyenquynhon-com" tự lấy kho này; wrangler.jsonc phục vụ thư mục site/. Đẩy lên main = web tạm cập nhật. du-lieu/ (nháp 108 pháp) không đưa lên kho (.gitignore).
- Y Đạo (03/12/2026) = dịch vụ và chuyên môn: màn chương, 01 Dịch vụ (DICH_VU) + lưu ý an toàn, 02 Đặt lịch (#dat-lich, chuyển từ Cộng Đồng sang), 03 Phương pháp, 04 Nền tảng chuyên môn, rồi hai liên kết sang Triết lý và Lời cam kết (bỏ phần lặp).
- Đào Tạo (03/12/2026): màn chương, thanh 5 mục (Đào tạo chuyên môn · Workshop cộng đồng · Đạo tràng · Học trực tuyến · Đăng ký), bỏ ô [Quý Nhơn bổ sung] thay bằng lời mời hỏi Zalo; mỗi chương trình có "Đăng ký quan tâm →" chọn sẵn chương trình trong biểu mẫu (data-chon-ct).
- Cộng Đồng (03/12/2026): màn chương, thanh 5 mục: 01 Học viện Sức khỏe Tỉnh thức (HOC_VIEN, nút Connecty), 02 Đạo tràng, 03 Sách, 04 Sản phẩm dưỡng sinh (#san-pham), 05 Kết nối (Zalo + đặt lịch ở Y Đạo).
- Trang bìa tối giản (Thầy, 03/12/2026 tối, theo bố cục bìa chùa Hưng Long, tự viết lại): THAP_DEN_GON trong build.py dùng đèn SVG den_minh_tam(), đèn sáng sẵn (không còn nút giữ 4 giây), chữ dọc 德嚴智 bên phải, "Đức" nhỏ + vạch, "NGHIÊM / TRÍ" lớn căn trái, dòng phụ "Đèn Minh Tâm · Hơi Thở Tỉnh Thức", "Khám phá ↗". Chữ thương hiệu đầu trang nhỏ lại (17px, giãn chữ, như "HƯNG LONG TỰ"), đầu trang có vạch mảnh dưới. Bìa ảnh THAP_DEN_ANH để dành.
- Trang bìa CHỐT (Thầy, 03/12/2026 19:15): giữ ảnh Thầy ngồi soạn bài dưới Đèn Minh Tâm (không dùng bìa đèn trên lá sen). THAP_DEN_ANH_GON trong build.py: máy tính dùng bia-khong-gian-sach(.jpg/-1200) là ảnh bìa đã xoá chữ in sẵn (xoá bằng OpenCV inpaint), chữ viết bằng HTML; điện thoại dùng bia-...-dt.jpg. Chữ theo bố cục Hưng Long: "Đức" nhỏ + vạch, "NGHIÊM / TRÍ" lớn căn trái, khẩu hiệu nghiêng nhỏ, dòng nhỏ "Y Đạo · Thiền học · Dưỡng sinh", "Khám phá ↗". THAP_DEN_GON và THAP_DEN_ANH để dành.
- Đầu trang và khoảng cách (Thầy, 03/12/2026 19:30): nút nhạc tắt = viền xám + dấu chéo, mở = vàng + sóng chạy; nút menu là hộp vuông, ba gạch ở giữa; "Về Nhà" trên menu sáng nhẹ (màu vàng + bóng mờ, không nhấp nháy). Mục 01 Lời mở có logo trắng chìm to nhỏ trôi chậm (assets/logo-trang.svg, JS "Logo chìm" trong main.js). Màn chương nhỏ lại (chữ lớn clamp 44–112px, điện thoại 38–60px, bỏ chiều cao toàn màn hình); trên điện thoại .muc chỉ còn 52px trên/dưới.
- Hành trình (Thầy, 03/12/2026 20:40): nút "Đọc hành trình" ở Lời mở mở trang riêng hanh-trinh.html (sách lật 5 chương CHUONG + 3 thẻ số) = hành trình của Thầy. Trang chủ mục 03 nay là "Hành trình tỉnh thức" cho người đọc/học viên: bốn cánh cửa HIỂU → NGỘ → HÀNH → THỨC (CUA_TT, lời Thầy; TT_BUOC = CUA_TT), kèm ghi chú "không phải cấp bậc giác ngộ hay trạng thái tâm linh đặc biệt".
- Tỉnh Thức tổng quan 6 phần (Thầy giao 03/12/2026 20:41, theo 6 mục tiêu): 01 Sức khỏe tỉnh thức là gì (+BA_LOI) · 02 Vai trò của bạn (HOI_VAI_TRO, đoạn văn con viết NHÁP, chờ Thầy duyệt) · 03 Bắt đầu từ việc nhỏ (thở 1 phút + 3 buổi BUOI) · 04 Học có hệ thống (bốn cửa + 5 thẻ TT_TRANG) · 05 Giữ thói quen (chuỗi 7 ngày, localStorage 'chuoi-7-ngay'; lộ trình BO_TH "Đang biên soạn") · 06 Đồng hành (CAM_KET rút gọn, Connecty, Zalo). Mã trang nằm cuối build.py, trước trang Hành trình.
- SEO cơ bản (Thầy giao 03/12/2026 20:52): trong build.py có WEB (địa chỉ web, đang là tên miền tạm workers.dev; gắn tên miền thật thì đổi dòng này), canonical + Open Graph đầy đủ (og:url, og:image tuyệt đối, ANH_OG ảnh riêng từng trang) + twitter card cho mọi trang; JSON-LD WebPage/CollectionPage + BreadcrumbList cho 6 trang Tỉnh Thức (TEN_SEO); ALT_ANH tự điền alt cho ảnh; sitemap.xml + robots.txt tự sinh khi chạy build.py. Lời cam kết: 5 nguyên tắc là H2. Từ khóa định hướng dùng tự nhiên trong title/description, không nhồi.
- Menu điện thoại (Thầy, 03/12/2026, theo cảm giác menu chùa Hưng Long): tên mục viết hoa chữ đầu (Về nhà, Tỉnh thức, Y đạo, Đào tạo, Cộng đồng); chữ mảnh (300, 15px) giãn nhẹ, vạch vàng mảnh ngăn mục; khi mở, menu phủ hết màn hình với nền tối trong mờ + làm nhòe (blur 14px) nên vẫn thấy mờ nội dung phía sau; JS thêm body.menu-dang-mo để tắt blur của đầu trang. Nút "Đăng nhập" viền tròn nằm cuối menu (li.menu__dn, ẩn trên máy tính).
- Nút trở lại + đếm lượt truy cập + nhạc nền mặc định mở (Thầy, 03/12/2026 21:20):
  - Trang menu chính có "← Trang chủ"; trang nhỏ (tinh-thuc/*, bai-viet/*, hanh-trinh) có "← Trở lại" (về trang vừa xem, không có thì về trang mẹ). Hàm nut_ve_lai() trong build.py.
  - Đếm lượt truy cập: worker/index.js + Durable Object "LuotXem" (khai trong wrangler.jsonc, gói miễn phí). API /api/luot-xem: POST cộng 1 (mỗi phiên xem web một lần), GET đọc số. Chân trang hiện "Lượt truy cập: N"; lỗi thì ẩn, không hiện số giả. Bắt đầu đếm từ 0 ngày 03/12/2026.
  - Nhạc nền mặc định MỞ; tắt thì nhớ trong localStorage 'am-nen-tat' cho mọi trang tới khi mở lại. Trình duyệt chặn tự phát nên nhạc bắt đầu ở lần chạm đầu tiên vào trang. Nút loa tắt = một gạch chéo "/".
- Đầu trang và chân trang theo bố cục Hưng Long (Thầy, 03/12/2026 21:38, tự viết lại mã):
  - Trang con (mọi trang trừ trang chủ): góc trái đầu trang là "← TRANG CHỦ" (trang menu chính) hoặc "← TRỞ LẠI" (trang nhỏ), chữ vàng giãn, thay chỗ chữ thương hiệu. Trang chủ vẫn giữ logo + Đức Nghiêm Trí.
  - Chân trang mới footer.chan2: câu nghiêng khẩu hiệu · logo + ĐỨC NGHIÊM TRÍ + dòng phụ · Liên hệ (Địa chỉ + Xem bản đồ ↗ sang y-dao.html#dat-lich, Điện thoại, Email) · Khám phá (KHAM_PHA + Học viện Connecty, mũi tên ↗) · vạch · LƯỢT TRUY CẬP + số · © + GPHN · câu "không thay thế chẩn đoán và điều trị y khoa". Nền xanh rêu đậm, hoa văn sen trong vòng (tự vẽ) rất mờ. Dòng tên miền chưa thêm vì nguyenquynhon.com chưa mua.
- Đăng ký thành viên (Thầy giao 03/12/2026 21:50): trang dang-ky.html (biến dang_ky trong build.py). Nút "Đăng nhập" ở đầu trang và trong menu nay dẫn tới trang này; trong trang có dòng "Đã là thành viên? Vào Học viện trên Connecty".
  - Ô bắt buộc: Họ tên, Ngày sinh, Số điện thoại Zalo, Tỉnh thành (34 tỉnh thành sau sáp nhập 2025 + Ngoài Việt Nam), Mối quan tâm (chọn nhiều, QUAN_TAM), ô đồng ý lưu và liên hệ (Nghị định 13/2023).
  - Ô con đề xuất, chưa bắt buộc: Email, Hình thức (trực tuyến/trực tiếp/cả hai), Biết đến qua đâu (BIET_QUA), Điều mong muốn (dặn không ghi bệnh lý).
  - Gửi: tạm thời vẫn qua email soạn sẵn hoặc chép sang Zalo (như form Đào tạo). Chưa có nơi lưu dữ liệu, chờ Thầy chọn.
- Lưu đơn vào Google Sheet + Cổng thành viên (Thầy chốt 03/12/2026 21:55):
  - Bảng "Thành viên Học viện Sức khỏe Tỉnh thức · Đức Nghiêm Trí" trong Drive của Thầy (id 1G7lcTpCjmJMdVK1_-lj0Qd58BMPQtgitymuihyP5Ucw), trang tính "Đơn đăng ký", cột Trạng thái (Chờ duyệt / Đã duyệt / Đã mời vào Connecty / Chưa phù hợp) để Thầy duyệt.
  - Mã nhận đơn: google-sheet/nhan-don.gs (Apps Script gắn với bảng, triển khai Ứng dụng web, gửi thư báo về ducnghiemtri@gmail.com). Thầy tự dán và triển khai; địa chỉ /exec điền vào CAI_DAT.sheetDangKy trong main.js. Trống thì form đăng ký gửi qua email như cũ. Có ô bẫy "website" chống gửi rác.
  - dang-nhap.html = Cổng thành viên: "Đăng nhập Học viện" (Connecty lo tài khoản, mật khẩu, quên mật khẩu) + "Đăng ký thành viên" + 4 bước Đăng ký → Quý Nhơn duyệt → Nhận lời mời → Đăng nhập. Nút "Đăng nhập" đầu trang dẫn vào đây. Web KHÔNG lưu mật khẩu; tài khoản riêng trên web chỉ làm khi Thầy quyết.
- BỎ CONNECTY (Thầy, 03/12/2026 21:58): tạm gỡ mọi liên kết sang Connecty trên web (hằng CONNECTY vẫn để trong build.py, không dùng). Thầy muốn Cộng đồng chạy trực tiếp trên web này, quản trị tương tự Connecty. Các nút cũ nay dẫn về dang-ky.html hoặc Zalo; Cổng thành viên ghi "Sắp mở". Đề xuất xây Cộng đồng đang chờ Thầy duyệt trước khi dựng.
- Cộng đồng bản gọn (Thầy, 03/12/2026 22:16): KHÔNG trao đổi giữa thành viên như mạng xã hội; chỉ thông báo, chia sẻ, đăng bài về hoạt động (học tập, giao lưu, tu tập, ngoại khóa, thiện nguyện, hành pháp). Đã bỏ mục 08 "Bài viết" trên trang chủ. Đề xuất bản gọn (chờ Thầy trả lời 6 câu): https://claude.ai/artifact/BuYkQEdfJEmpAE8AU9ujQK — trang Cộng đồng = Thông báo ghim + Sắp diễn ra (đăng ký tham gia qua form/Zalo) + Nhật ký hoạt động lọc theo 6 loại; Thầy đăng qua trang quản trị nhỏ (mật khẩu đặt trong Cloudflare). Bản đề xuất cũ có tài khoản thành viên (2LapeZgq7JNogQPQXjzk2F) đã bị thay.
- Cộng đồng ĐÃ DỰNG (Thầy chốt 6 câu, 03/12/2026 22:24):
  - dong-hanh.html = 01 Thông báo (bài ghim) · 02 Sắp diễn ra (bài có ngày ≥ hôm nay, giờ VN) · 03 Nhật ký hoạt động (lọc 6 loại: Học tập, Giao lưu, Tu tập, Ngoại khóa, Thiện nguyện, Hành pháp; 9 bài, "Xem thêm"). Trang một bài: /cong-dong/bai?id=N (worker điền sẵn title/og cho Zalo/Facebook). Vẽ bằng site/assets/cong-dong.js.
  - Dữ liệu: Durable Object "CongDong" (worker/cong-dong.js, SQLite, gói miễn phí): bài, ảnh (trình duyệt thu nhỏ còn 1600px WebP trước khi tải), đơn đăng ký tham gia (họ tên, Zalo, số người, ghi chú, đồng ý). Không có tài khoản thành viên, không bình luận.
  - Quản trị: quan-tri.html (noindex), lối vào là dấu © ở chân trang. 3 tài khoản: thay (Quý Nhơn), tro-ly-1, tro-ly-2. Mật khẩu là Secret trong Cloudflare: MK_THAY, MK_TRO_LY_1, MK_TRO_LY_2 (Thầy tự đặt; chưa đặt thì không đăng nhập được). Đổi mật khẩu thì phiên cũ tự hết hạn. Sai 6 lần thì khoá 15 phút.
  - 7 bài mở đầu con viết tạm từ hồ sơ (1 thông báo ghim + 6 hoạt động), chưa có ảnh, gieo một lần khi Durable Object chạy lần đầu. Thầy gửi ảnh thì thêm qua trang quản trị.
  - Ảnh trang Cộng đồng KHÔNG bắt buộc có mặt Thầy (Thầy cho phép riêng trang này).
  - Đạo tràng, Sách, Sản phẩm chuyển sang Đào tạo (thuc-hanh.html #dao-trang, #sach, #san-pham). Nút đầu trang đổi "Đăng ký" → dang-ky.html; dang-nhap.html chỉ còn chuyển hướng sang dang-ky.html.
- NHÂN Y ĐẠO (Thầy, 04/12/2026): trang Y Đạo đổi tên thành Nhân Y Đạo (giữ địa chỉ y-dao.html). Trang chủ: màn chương (định vị + thông điệp) · 01 Giới thiệu (hai phương diện, hai nhóm đối tượng) · 02 Ba nền tảng Nhân · Y · Đạo · 03 Sáu chuyên mục · 04 Lời cam kết (nguyên tắc nội dung của Thầy) · lời kết + điều hướng. Mọi chữ lấy nguyên văn bản chỉ dẫn dự án Nhân Y Đạo của Thầy (NYD_* trong build.py). Sáu trang y-dao/{nhan-dao,y-thuat,y-hanh,tu-duong,y-duc,nghien-cuu}.html "Đang biên soạn", noindex, không vào sitemap (CHO_HOAN_THIEN) cho tới khi có bài. "Mười nguyên tắc Nhân Y Đạo" ghi "chờ duyệt".
- Dịch vụ, Đặt lịch (#dat-lich), Phương pháp, Nền tảng chuyên môn chuyển nguyên văn từ Y Đạo sang thuc-hanh.html (DICH_VU_KHOI); menu "Đào tạo" đổi thành "Đào tạo & Dịch vụ" (Thầy duyệt 03/12/2026). Logo giữ đèn Minh Tâm (Thầy duyệt 03/12/2026) dù bản chỉ dẫn ghi "logo cây tre".
- Nhân Y Đạo (Thầy duyệt 04/12/2026 10:52): lời giới thiệu, phạm vi và câu mở cho Y Thuật, Y Hành, Tu Dưỡng, Y Đức, Nghiên cứu (NYD_GT) + Mười nguyên tắc Nhân Y Đạo (MUOI_NT, ở trang y-dao/y-duc.html#muoi-nguyen-tac). "Không tạo sự lệ thuộc" để riêng ở Lời cam kết. Bản đồ năng lượng nhân sinh: Đang hoàn thiện. Nhân Đạo chưa có chữ (vẫn noindex). Bài đầu tiên Thầy chọn: câu chuyện hành trình bản thân.
- KIẾN TRÚC 4 KHU VỰC (Thầy duyệt phương án tổng thể 04/12/2026 22:23, bước A): menu Không gian · Nhân Y Đạo · Học viện · Cộng đồng. Địa chỉ dạng thư mục: build.py giữ khóa tên file cũ trong PAGES, bảng DUONG đổi sang địa chỉ mới (/khong-gian/, /khong-gian/ve-nha/, /nhan-y-dao/…, /hoc-vien/, /cong-dong/, /dat-lich/, /tim-kiem/, /dang-ky/, /quan-tri/). doi_link() đổi mọi link tương đối trong trang sang địa chỉ tuyệt đối mới, nên trong nội dung cứ viết link kiểu cũ ('tinh-thuc.html'). site/_redirects (tự sinh) chuyển 301 địa chỉ .html cũ. Không gian mở bằng cửa Tỉnh thức (/khong-gian/). Dịch vụ chăm sóc → /khong-gian/cham-soc-suc-khoe/, đặt lịch → /dat-lich/ (nút "Đặt lịch" đầu trang), Học viện chỉ còn đào tạo + câu pháp lý HV_PHAP_LY. Breadcrumb (vet) + JSON-LD mọi trang, tên trong TEN_DUONG. Tìm kiếm: /tim-kiem/ + chi-muc.json tự sinh + assets/tim-kiem.js (không dấu vẫn tìm được). Nhạc nền chỉ tải sau lần chạm đầu (hoặc đang nghe dở từ trang trước).
- Hành trình của tôi (Thầy giao 04/12/2026, đổi tên và thay bài cũ 05/12/2026): /khong-gian/hanh-trinh/ (khóa 'hanh-trinh.html' = CC_TEN; /khong-gian/cau-chuyen/ chuyển 301 sang đây). Bài kể chuyện nguyên văn của Thầy chia 7 phần (CC_PHAN trong build.py), 4 khối trích dẫn nổi bật, mục lục, ảnh đầu trang chan-dung.jpg (WebP 560/1040), schema ProfilePage + Person (cc_schema; breadcrumb do vet() lo). Thay hẳn trang Hành trình/sách lật cũ (CHUONG/sach() để dành, không dùng). Nút "Đọc hành trình của tôi" ở Lời mở. CSS .cc-* cuối style.css. Sách và Sản phẩm dưỡng sinh nằm trong Học viện (Thầy chốt 05/12/2026).
- Bìa tranh (Thầy gửi 06/12/2026): bia_tranh() trong build.py + CSS .bia-tranh cuối style.css là KHUÔN BÌA CHUNG cho trang con có tranh in sẵn chữ. Đang dùng ở Tỉnh thức (/khong-gian/, tranh "Hành Trình Tỉnh Thức"), Cộng đồng, Nhân Y Đạo (4 ô NYD_O) và mục 01 Lời mở trang chủ (LM_O, tranh dọc 1024×1536, lop bia-tranh--doc, tiêu đề h2; ảnh Thầy + 2 đoạn văn + nút nằm dưới tranh). Tranh Lời mở: chữ "Minh tâm", "logo Thức tỉnh" và logo hoa hướng dương vẽ lại bằng anh-goc/bia/sua_chu_loi_mo.py (phông Cormorant Garamond Bold). Thẻ "Ý nghĩa logo Thức tỉnh" mở trang /khong-gian/y-nghia-logo-thuc-tinh/ (YN_* trong build.py, bài nguyên văn Thầy gửi 06/12/2026, giữ "Thầy Nhơn"; logo lớn assets/hoi-tho-tinh-thuc-420.webp); thẻ "Hơi thở tỉnh thức" mở trang /khong-gian/hoi-tho-tinh-thuc/ (HT_*, nút data-mo-tho mở hộp thở 1 phút); thẻ "Giải mã Đức Nghiêm Trí" mở trang /khong-gian/giai-ma-duc-nghiem-tri/ (GM_* trong build.py, bài nguyên văn Thầy gửi 06/12/2026, giữ chữ "Thầy Nhơn" như bản gốc). Máy tính: cả tranh, ô trên tranh là nút bấm (vung, tính theo %). Điện thoại: phần đầu tranh (-dt) + khối chữ HTML (them). Ảnh ở site/assets/img/bia/; ảnh gốc + mã xóa logo cũ trên tranh (xoa_vung.py) và xuất ảnh (xuat.py) ở anh-goc/bia/. Logo cũ và dòng "Sức khỏe Tinh thức Việt" (sai dấu) in trên tranh đã được xóa.

- Đèn Minh Tâm · Đóng góp tùy tâm (Thầy gửi 06/12/2026): khối #dong-gop-minh-tam ở trang Đèn Minh Tâm có tài khoản riêng MB Bank (chủ TK Nguyen Quy Nhon) + mã VietQR tĩnh site/assets/img/minh-tam-vietqr.svg, nội dung "Thap den Minh Tam". Sinh lại mã: anh-goc/qr/tao_vietqr.py (cần segno; tự tính theo chuẩn NAPAS, không gọi dịch vụ ngoài). Không dùng tài khoản Techcombank học phí cho Minh Tâm. Nút "Chép số" (data-chep) trong main.js.
- Con đường Tỉnh thức Yogi (Thầy gửi 06/12/2026): tranh "8 Nhánh Yoga · Giác ngộ Tự Thân" (assets/img/bia/yogi*, gốc anh-goc/bia/yogi-goc-thay-gui.png, đã xóa logo cũ + "Sức khỏe Tinh thức Việt") thay ảnh Về nhà cũ ở trang Về nhà (bìa h1) và trang chủ mục 02 (lop bia-tranh--trong). 16 ô bấm (8 hàng chữ + 8 vòng trên con đường) → #cong-N, tính trong yogi_vung(); điện thoại: dải tiêu đề tranh + danh sách yogi_ds() (YOGI_MO = dòng mô tả in trên tranh). 8 biểu tượng cong-N.webp cắt lại từ tranh này (anh-goc/bia/cat_cong_yogi.py). Ảnh/JS 8 vòng cũ (canh_ve_nha, VI_TRI_ANH) để dành, không dùng.
- Bìa Học trực tuyến (Thầy gửi 06/12/2026): tranh "Học mọi lúc, ở bất cứ đâu" thay khung chữ cũ ở Học viện (#hoc-online, assets/img/bia/hoc-online*). Đã xóa logo cũ + "Sức khỏe Tinh thức Việt" ở đầu tranh; logo sen trên laptop và cốc thay bằng hoa hướng dương (anh-goc/bia/dan_logo_hoc_online.py). Ô bấm: Bài học → #truc-tuyen, Hỏi đáp → Zalo, Tài liệu → #sach, nút Đăng ký thành viên → /dang-ky/.
- Bìa Thành viên (Thầy gửi 06/12/2026): tranh "Thành viên · Học viện Sức khỏe Tỉnh thức" (assets/img/bia/thanh-vien*) làm bìa trang /dang-ky/ (h1; tiêu đề cũ thành h2) và khối 07 Thành viên trên trục trang chủ (TRUC). Đã xóa logo cũ + "Sức khỏe Tinh thức Việt"; logo sen trên sách và cốc đổi sang hoa hướng dương (anh-goc/bia/dan_logo_thanh_vien.py). 4 ô TV_O: Yoga trị liệu → Học viện #dao-tao, Dưỡng sinh → Pháp Lành, Thiền → Về nhà, Hơi thở → trang Hơi thở tỉnh thức; nút → #form-dang-ky.
- Vòng thở hoa hướng dương (Thầy chọn phương án 3+1+4, 06/12/2026): thay quả cầu vàng ở Về nhà và hộp "Thở cùng tôi 1 phút" bằng hoa hướng dương SVG (_hoa_tho(), VONG_THO_HOA trong build.py). Biến CSS --p (0.35 nghỉ → 1 đầy hơi) điều khiển cánh nở/khép, hào quang, xoay nhẹ; main.js chayVongTho tính --p bằng requestAnimationFrame (hít: cos ease + lơ lửng nhẹ ở đỉnh; thở: easeInOutCubic) và mỗi lần thở ra phát 2 vòng sóng (.song.lan). prefers-reduced-motion: không chuyển động, không sóng.
- Vòng thở CHỐT kiểu "ánh sáng thở" (Thầy, 06/12/2026 tối: chuyển động nở/khép quá nhanh): hoa hướng dương đứng yên, chỉ hào quang và độ sáng thở theo --p. Hít 4 giây sáng bừng dần, thở 6 giây tắt dần (đường sin, main.js chayVongTho, NGHI=0.12). Bỏ cánh nở/khép và sóng lan (.song ẩn). Lớp .anh-sang phủ trước hoa. Đã đo trong trình duyệt: đổi pha đúng 4,0s / 6,0s.
- Pháp Lành · Hành trình (điện thoại): Thầy bỏ biểu đồ tháp núi (06/12/2026, "xấu quá"); thay bằng danh sách 7 chặng giản dị (ol.yogi-ds.pl-ht-ds, nhãn Cấp 1/2/3) trong pl_hanh_trinh(). Đừng dùng lại kim_tu_thap ở đây.
- Pháp Lành · tranh Hành trình là nút nhấn (Thầy 06/12/2026): bỏ danh sách dưới tranh; PL_HT_O thêm ô Sườn núi · Cấp 2 → lộ trình, Chân núi · Cấp 1 → tìm pháp. Máy cảm ứng (@media hover:none) thấy viền vàng mảnh quanh từng ô (.pl-ht-bia .bia-tranh__o).
- Pháp Lành · tranh "Ba Không Gian Thực Hành" (PL_BA_KG, assets/img/bia/ba-khong-gian*) thay 3 thẻ chờ cũ: cả thẻ trên tranh là nút → lời ghi "Sắp mở" dưới tranh (#hoc-ma-vui, #nhat-ky-tinh-thuc, #hanh-trinh-cua-toi) cho tới khi có trang riêng. Tranh "Pháp Lành Cộng Tu" (PL_CONG_TU_BIA, assets/img/bia/cong-tu*) thay khung ảnh cũ: 3 biểu tượng → Cộng đồng, Bản đồ hành trình, Đèn Minh Tâm; nút → /dang-ky/. Cả hai đã đổi logo cũ + "Tinh" thiếu dấu sang hoa hướng dương (sua_chu_cong_tu.py, sua_chu_ba_khong_gian.py, dan_logo_ba_khong_gian.py; phông /tmp/font/cg.ttf = Cormorant Garamond biến thể, đặt Bold). Thầy gửi 06/12/2026.
- Năm danh xưng thành viên (Thầy 06/12/2026, bỏ 4 ô Yoga/Dưỡng sinh/Thiền/Hơi thở): DANH_XUNG trong build.py (ý nghĩa, điều kiện, quyền lợi theo Đặc tả v2.0). Tranh Thành viên vẽ lại 5 thẻ danh xưng (anh-goc/bia/sua_tranh_thanh_vien.py → thanh-vien-danh-xung.png), ô bấm TV_O → thẻ #so-duyen… trên /dang-ky/ (danh_xung_khoi(), thẻ details bấm mở; JS mở thẻ theo #). "Tôi mong muốn trở thành…" (data-chon-dx) chọn sẵn ô "Danh xưng mong muốn" trong đơn (mặc định Sơ duyên). Trang chủ khối 07: truc_dx() 5 nút danh xưng. Trình bày ngang hàng, không bậc thang, không chữ "cấp" (Thầy chốt 04/12); Phụng sự viền gạch = vai trò riêng.
- Tranh "Thực hành Thắp Đèn Minh Tâm – 5 bước" (Thầy gửi 06/12/2026): TDMT_BIA ở trang Đèn Minh Tâm, ngay trước bài Thắp đèn. Ô TDMT_O: 5 bước → #buoc-1..5 (li trong ol.dmt-buoc), hình người ngồi thiền → #thap-den, dải dưới → #thuc-hanh-thap-den, #y-nghia-den, #ba-anh-sang, #tu-van-minh-tam. Logo cũ + "Tinh" thiếu dấu và hoa sen dưới người ngồi thiền đã đổi sang hoa hướng dương (sua_chu_minh_tam.py; gốc minh-tam-5-buoc-goc-thay-gui.png). Trang ở thư mục tinh-thuc/ nên bia_tranh cần goc='../'.
- Lời mở trang chủ · tranh "Hiểu mình · Biết chăm sóc · Sống tỉnh thức" (Thầy gửi 06/12/2026, có ảnh Thầy): LM_HM_BIA (ca_tranh, h2 #loi-mo-tieu-de) THAY đoạn chữ "Tôi là Nguyễn Quý Nhơn…" + 3 trụ. Ô LM_HM_O: ảnh Thầy → Hành trình của tôi, Hiểu mình → Về nhà, Biết chăm sóc → Pháp Lành, Sống tỉnh thức → Một ngày tỉnh thức. Tranh Lời mở cũ (loi-mo, 5 thẻ) nay ẩn ảnh ở mọi màn hình (trùng chữ), chỉ còn 5 thẻ "Cùng lan tỏa các ý niệm lành" (.lm-o4-bia). Logo cũ + "Tinh" thiếu dấu đổi bằng sua_chu_hieu_minh.py.
- Trang bìa trang chủ MỚI (Thầy gửi 06/12/2026): THAP_DEN = THAP_DEN_BO_DE (cây bồ đề, Đèn Minh Tâm trên sen, bàn đá sách và trà), ảnh assets/img/bia-bo-de.webp/.jpg cắt từ ảnh chụp màn hình Thầy gửi (anh-goc/bia/hero-bo-de-goc-thay-gui.png, cắt 0,176,956,880 bỏ đầu trang và chữ ghép). Chữ HTML giữ nguyên. Điện thoại: ảnh trên, chữ dưới. Máy tính (.bia-g--bd): ảnh cột trái mờ dần sang phải, chữ cột phải. Ảnh nhỏ (956px) nên không phóng to cả khung. THAP_DEN_ANH_GON (ảnh Thầy soạn bài) để dành.
- Lời mở · tranh "Lời Nguyện" (Thầy gửi 06/12/2026): LN_BIA (ca_tranh, h3 #loi-nguyen) THAY khối ảnh Thầy ngồi + tên/GPHN + đoạn "Tôi xây dựng không gian này…"; giữ 2 nút Thở cùng tôi 1 phút / Đọc hành trình (.ln-nut). 2 logo sen nhỏ trên tranh đổi sang hoa hướng dương (dan_logo_loi_nguyen.py).
- Nguyện niệm lành (Thầy 06/12/2026): 5 thẻ "Cùng lan tỏa các ý niệm lành" (LM_O4) tách khỏi Lời mở, đặt cuối trang chủ ngay trên chân trang, mục #nguyen-niem-lanh ("Khám phá · Nguyện niệm lành", CSS .nnl). Tranh Lời mở cũ (loi-mo) không còn dùng.
- GỠ ẢNH THẦY (Thầy 06/12/2026 tối): an_anh_thay() trong build.py chạy khi xuất mọi trang, đổi mọi đường dẫn ảnh chụp Thầy (ANH_THAY_DOI: chap-tay, cham-soc-vai, thien-ao-nau, bang-day, ban-tay, nguyen-cau, lop-thuc-hanh, cham-soc-truc-tiep, tinh-lang, nguyen-nguyen, dang-tram, chan-dung, nguyen-quy-nhon-duc-nghiem-tri) sang tranh không mặt người + alt mới (ALT_THAY_DOI); og:image mặc định = bia-bo-de.jpg. Hành trình của tôi: bỏ chân dung đầu trang (cc-dau__luoi--mot) và 4 ảnh trong bài (cc_anh trả ''). File ảnh gốc vẫn giữ. Bản scan chứng nhận có ảnh thẻ chưa gỡ (chờ Thầy).
- Bản đồ "Sáu cánh cửa một ngôi nhà" trang chủ (Thầy 06/12/2026, học bố cục "Hệ thống Âm Nguyện" chùa Hưng Long, tự vẽ lại): tổ ong 6 ô lục giác viền vàng + ô tâm logo (TO_ONG, to_ong() trong build.py; CSS .to-ong* cuối style.css). Ảnh ô cắt từ tranh bìa từng khu (anh-goc/to-ong/cat_o.py → assets/img/to-ong/), không mặt Thầy. Ô Không gian nền vàng nổi bật. Nền hoa văn nút vô tận tự vẽ assets/nut-vo-tan.svg. Vòng so_do_vong cũ để dành.
- Trang chủ gọn lại (Thầy 06/12/2026 tối): sau Lời mở chỉ còn Bản đồ tổ ong → câu nối → Nguyện niệm lành; bỏ các khối lối tắt 02–07 (TRUC_TRANG_CHU vẫn để trong build.py, không dùng). Nút "Thở cùng tôi 1 phút" nằm TRONG tranh Lời Nguyện (bia_tranh tham số phu; bông sen sáng cũng mở hộp thở). Nút "Đọc hành trình của tôi" bỏ khỏi trang chủ, chuyển sang trang Không gian (khối #cau-chuyen-cua-toi ngay dưới thanh Tỉnh thức); ảnh Thầy trong tranh Lời mở vẫn dẫn sang Hành trình.
- Khoảng cách (Thầy 06/12/2026 khuya: "cho khoảng cách các trang gần hơn"): --khoang = clamp(40px,5.5vw,72px), điện thoại 34px (toàn web); .phan-cach, .cau-noi, #loi-mo đáy cũng gọn lại. Nút trong tranh Lời Nguyện đổi chữ thành "1 PHÚT TĨNH TÂM" (viết hoa bằng CSS).
- NGẮT DÒNG (Thầy 12/12/2026: tiêu đề trên điện thoại rớt chữ sai chỗ): ngat_dong.py chạy cuối build.py trên mọi trang, nối từ ghép trong ngat-dong/tu-ghep.txt bằng dấu cách không ngắt, nối số với chữ sau, và dính hai cụm cuối của tiêu đề/câu ngắn để không còn chữ lẻ cuối dòng. CSS khối "NGẮT DÒNG" cuối style.css: tiêu đề text-wrap:balance, đoạn văn pretty. Từ ghép mới (tên riêng, thuật ngữ) bị tách thì thêm một dòng vào tu-ghep.txt rồi chạy lại build.py.
- BA NÚT CUỐI BÀI (Thầy 12/12/2026): Yêu thích · Chia sẻ · Lưu bài, có số người. Hàm chung nut_tuong_tac() trong build.py (đặt ở cuối thân bài; bài mới thì gọi thêm), JS assets/tuong-tac.js, máy chủ worker/tuong-tac.js (Durable Object TuongTac, migration v6, /api/tuong-tac). Mỗi thiết bị một mã ngẫu nhiên, tính một lần mỗi bài mỗi nút; "Chia sẻ" = số người bấm nút chia sẻ trên web (không phải số chia sẻ thật trên Facebook/Zalo). Lưu bài: trên máy (localStorage dnt-bai-luu), đã đăng nhập tài khoản Thực hành thì đồng bộ (/api/thuc-hanh/bai-luu, bảng saved_articles). Danh sách: Sổ tay /thuc-hanh/so-tay/#bai-da-luu.
- TRANH NỀN KHÔNG CHỮ (Thầy gửi 18/12/2026): tranh Hiểu mình (trang chủ, khối tc-nguoi) và Nhân Y Đạo (/nhan-y-dao/triet-ly-nhan-y-dao/) nay là tranh nền, chữ viết bằng HTML đặt lên (tnc_hieu_minh(), tnc_nhan_y_dao() trong build.py; CSS khối ".tnc" cuối style.css). Vị trí khối theo % tranh 1200×1310 (_tnc_vt). Ảnh gốc + xuất: anh-goc/bia/nen-khong-chu/xuat.py. Tranh nhồi chữ cũ (bia/hieu-minh, bia/nhan-y-dao) giữ nguyên, không dùng ở hai chỗ này. Tranh mới cần chữ thì xin Thầy bản nền không chữ rồi làm theo mẫu này.
- SEO ĐỊA PHƯƠNG (Thầy giao 19/12/2026): khối "SEO ĐỊA PHƯƠNG" đầu build.py. TEN_GBP = tên Trang doanh nghiệp Google ("Thầy Nhơn Trị Liệu"); LINK_FACEBOOK + LINK_TIKTOK đã điền 19/12/2026 + LINK_GOOGLE_MAPS đã điền 19/12/2026 → tự vào JSON-LD sameAs/hasMap (ld_nhan_dien(): WebSite + Person + MedicalBusiness, ở trang chủ, Đặt lịch, Chăm sóc sức khỏe) và chân trang (một hàng biểu tượng tròn "Kết nối", mxh_bieu_tuong()). Tiêu đề trang tự rút gọn ≤65 ký tự (gon_tieu_de bỏ nhãn chuyên mục giữa). Tên, địa chỉ, số điện thoại phải giống hệt nhau trên web, Google, Facebook.
- WEB CÁ NHÂN (Thầy duyệt sơ đồ 21/12/2026, https://claude.ai/artifact/GA7R2x5jhXDh13tfbRYPmW): khối "WEB CÁ NHÂN NGUYỄN QUÝ NHƠN" cuối build.py (trước chi_muc_tim_kiem). Menu Về tôi · Chăm sóc · Thực hành · Công việc · Sản phẩm & Sách + nút Đặt lịch gặp. CN_GIU = trang giữ; mọi trang khác (thuộc web Sức khỏe Tỉnh thức Việt, cả Đèn Minh Tâm, 108 Nguyện lành) TẠM ẨN: noindex, không sitemap/tìm kiếm, link vào trang ẩn trong trang giữ thành chữ thường (go_lien_an). Địa chỉ mới CN_DUONG (/ve-toi/, /cham-soc/, /san-pham/, /cong-viec/…), cũ 301. Trang chủ 9 khối (home trong khối này); ảnh chân dung bìa: điền CN_ANH_BIA khi Thầy gửi. Khóa K1/K02/K2 ở Công việc #dao-tao (Thầy 21/12). Sản phẩm hiện giá.
- ĐỢT 1 SAU PHẢN BIỆN (22/12/2026): chữ toàn web to hơn (thân 17,5px, chữ phụ 15–16px, không dưới 14px; đừng đặt chữ mới nhỏ hơn 15px), chữ xám sáng hơn. Giá, giờ, số khách: GIA_DV, GIO_LAM, KHACH_NGAY trong build.py (một vùng 400.000đ 45–55 phút; toàn thân 750.000đ 75–90 phút; 8:00–19:00; tối đa 3 khách/ngày; tư vấn, kiểm tra miễn phí, đồng ý làm mới tính phí). 5/5/3 Lê Lợi là nơi chăm sóc sức khỏe, KHÔNG phải phòng khám: không đưa châm cứu vào dịch vụ. Hướng dẫn trước/sau: HD_TRUOC, HD_SAU, HD_NEN, HD_TRANH, HD_NGAY; một buổi gồm gì: BUOI_GOM, BUOI_NANG_LUONG (theo hai hình Thầy gửi 22/12). Đăng ký học: form data-dang-ky-hoc → /api/cong-dong/dang-ky-hoc (bảng dk_hoc), xem ở quản trị, thẻ Cộng đồng. Trang gõ sai địa chỉ: site/404.html (lac_duong). Trang chính (run_worker_first) tự chuyển http → https. Tên gọi luôn là "Thầy Nhơn"; nếu tin nhắn đọc bằng giọng nói ghi "thầy nhân" thì đó là Thầy Nhơn.
- ĐẶT LỊCH LƯU ĐƠN + NHỚ KHÁCH (Thầy giao 22/12/2026): đơn lưu ở Durable Object ThucHanh (worker/dat-lich.js, bảng bookings + health_profiles, migration 0004), API /api/thuc-hanh/dat-lich/* và qt/dat-lich*. Khách tick "Nhớ thông tin cho lần sau" + mật khẩu = tạo tài khoản bằng số điện thoại (chung tài khoản Thực hành), cookie 60 ngày tự gia hạn, lần sau tự điền sẵn. Tối đa 3 khách mỗi ngày: đổi số thì sửa CẢ KHACH_MOI_NGAY (worker) và KHACH_NGAY (build.py). Thầy xem, xác nhận, giữ chỗ, đánh dấu ngày nghỉ ở /quan-tri/#dat-lich (assets/quan-tri-dl.js), chỉ Admin vì có thông tin sức khỏe. Web CHƯA tự báo khi có đơn mới. Máy chủ lỗi thì quay về cách chép sang Zalo. Đổi cách thu dữ liệu thì sửa QRT_MUC trước.
- (Cũ, trang chủ đã thay 25/12/2026) TRANG CHỦ TỔNG QUAN (Thầy 23/12/2026: "nhìn biểu tượng là hiểu", chữ thật ngắn, ai cần chi tiết thì bấm vào): khối TG_* + tg_mo() trước home trong build.py, CSS .tg-* cuối style.css, JS [data-tg] cuối main.js. Mỗi mục gọn trong một màn hình điện thoại; chữ dài nằm trong ô mở ra (CN_CAN, CN_VONG, CN_BUOC) hoặc trang trong. Đừng thêm đoạn văn dài vào trang chủ. Bìa điện thoại: ảnh Thầy ở trên, chữ nằm dưới ảnh, không đè lên mặt. Giá: GIA_DV (ngâm chân 150.000đ, xông hơi 150.000đ, mỗi mục tính riêng), gói định kỳ GOI_DK*, GIA_PHUNG_SU. Mọi khóa học và workshop đều cấp giấy chứng nhận (CAP_CN), không ghi số "8 khóa".
- LOGO + TÊN WEB (Thầy gửi 23/12/2026): logo "Thầy Nhơn · Nhân Y Đạo" (vòng vàng, sen, mặt trời, núi, mầm lá) THAY logo tre + Enso ở mọi chỗ làm logo. Gốc + mã xuất: logo/thay-nhon-nhan-y-dao/tao_logo.py → logo-nyd-* (đủ chữ, từ 56px trở lên), dau-nyd-* (dấu rút gọn không chữ, chỗ nhỏ), *-nen-* (có đĩa xanh đậm cho trang ngà, logo_theo_nen() tự đổi), favicon, apple-touch-icon, icon-512, img/og-thay-nhon.jpg. Đổi icon thì đổi cả đuôi ?v= trong build.py. GIỮ: ấn triện đỏ ở chân trang; logo tre trong bài Ý nghĩa biểu tượng. Tên web hiện ở tiêu đề là TEN_WEB = "Thầy Nhơn Dưỡng Sinh" (thẻ trình duyệt, og:site_name, tên WebSite cho Google, đầu trang, tên khi lưu ra màn hình điện thoại); tiêu đề trang mới viết đuôi "· Đức Nghiêm Trí" như cũ, build.py tự đổi. TEN_GBP (tên Trang doanh nghiệp Google) không đổi.
- HÌNH THAY CHỮ (Thầy 23/12/2026: người trung niên nhìn hình là biết, chữ thật ngắn, bên trong chi tiết cũng ngắn): hình màu ở site/assets/img/hinh/, sinh bằng anh-goc/hinh/tao_hinh.py (động tác chăm sóc tự vẽ; đồ vật quen thuộc từ Fluent Emoji, giấy phép MIT, giữ GIAY-PHEP-FLUENT.txt). Trong build.py: hinh(ten), luoi_hinh([(hình, tên, dòng phụ, cấm)]), mo_them(nhãn, ruột) cho phần bấm mới mở. Đang dùng ở Chăm sóc (BUOI_GOM, HD_*, CS_PP), Đặt lịch (DL_HINH, cùng thứ tự DL_NHU_CAU), trang chủ (TG_HINH), Thực hành (TH_NGAN), Công việc (CV_WS), Sản phẩm (SP_CHON, SP_NGAN). Thêm mục mới thì thêm hình đúng động tác, đừng dùng biểu tượng nét mảnh khó đoán; tên ≤ 4 từ, dòng phụ ≤ 6 từ. Lời dặn an toàn (báo trước bệnh nền, dời lịch, 115) luôn hiện sẵn, không giấu sau nút.
- HÌNH THAY CHỮ, ĐỢT 2 (23/12/2026): hai trang khóa học (khoi_hinh(), nguoi_day(), YT_NHANH/XB_NHANH…), Chứng nhận (CN_NGAN = tên ngắn cạnh ảnh, tên đúng trên giấy và đơn vị cấp nằm trong "Xem chi tiết"), Về tôi (CC_HINH: bảy chặng, bấm chặng nào đọc chặng đó). Bài nguyên văn của Thầy vẫn còn đủ, nằm trong mo_them(). Thêm giấy tờ mới thì thêm cả CHUNG_NHAN và CN_NGAN.
- RÀ SOÁT CÂU CHỮ + SEO, ĐỢT 3 (Thầy 23/12/2026: một lần lướt là xem hết một nội dung, viết chuẩn SEO, người 30–60 tuổi): mỗi mục cố gắng gọn trong một màn hình điện thoại 390×844. Trong build.py: the_tab(ds, nhãn) = hàng thẻ hình, bấm thẻ nào hiện khung đó (địa chỉ có # tự mở đúng thẻ); PE_NGAN = bản ngắn năm bài thực hành (bài đầy đủ ở "Làm kỹ từng bước"); AT_115, AT_SAU, AT_HOI = trang An toàn. Trang mới phải có dòng trong CN_TIEU_DE (≤65 ký tự kể cả tên web), CN_MO_TA (≤155), và ảnh chia sẻ 1200×630 trong anh-goc/og/tao.js (tên khai ở _og). cn_schema() = dữ liệu dịch vụ, khóa học, sản phẩm, bài tập cho Google. noi-dung/ngay-sua.json tự ghi ngày sửa cho sitemap, đừng sửa tay. Bài Nhật ký dài trên 120 chữ tự hiện tóm tắt, nguyên văn sau nút (cong-dong.js, DAI); sơ đồ bài Nhật ký cho Google: /sitemap-nhat-ky.xml do worker trả.
- HAI LỚP XOA BÓP (Thầy 23/12/2026): Quảng Ngãi 01/2027 tại 5/5/3 Lê Lợi và Đà Nẵng K2 03/2027 tại 62 Nguyễn Thuật; nội dung, học phí, quyền lợi giống nhau. Dữ liệu ở _xb_lop()/XB_LOP trong build.py, trang có thẻ chọn nơi học (#quang-ngai, #da-nang). Poster Quảng Ngãi: anh-goc/cong-dong/sua_poster_quang_ngai.py.
- CHỨNG NHẬN KHÓA HỌC (Thầy 23/12/2026): khóa Yoga trị liệu ghi do Yoga Alliance cấp. Hai lớp xoa bóp giữ chữ "Chứng nhận nghề Kỹ thuật viên xoa bóp ấn huyệt. Chi tiết Thầy Nhơn tư vấn riêng.", KHÔNG ghi đơn vị cấp, không thêm chữ nào nói nhà nước hay cơ quan công nhận. Các khóa khác ghi "có cấp giấy chứng nhận, chi tiết Thầy Nhơn tư vấn riêng". Bằng cấp của chính Thầy vẫn giữ. Sửa vài câu trong bài Cộng đồng đã gieo: thêm vào THAY_CAU trong worker/cong-dong.js.
- MẪU CHỨNG NHẬN YOGA (Thầy gửi 23/12/2026): trang Yoga trị liệu, mục #chung-nhan. Ảnh đã che tên và số học viên bằng anh-goc/hoc-vien/che_ten_chung_nhan.py; bản gốc có tên học viên nên không đưa lên kho. Học viên có HAI giấy: giấy hoàn thành khóa học của Học viện (trong ảnh) và chứng nhận Yoga Alliance cấp riêng.
- (Cũ, thay cùng ngày bởi SÁU CÁNH CỬA ở dưới) TRANG CHỦ MỘT MÀN HÌNH THEO ẢNH MẪU (25/12/2026): KHÔNG cuộn trên điện thoại (thử từ 360×640) và máy tính (từ 1280×650). home trong build.py (khối "Trang chủ"), CSS .tn-* cuối style.css. Mở đầu + Đặt lịch → bốn trụ cột (TN_TRU) → năm ô bấm (TN_O: Công việc, Khóa học, Dấu chân = nhật ký, Thầy Nhơn là ai, Sản phẩm; cột cuối là trang mở ra) → gọi, Zalo, Facebook → giấy phép, lời ghi không phải trang khám bệnh hay phòng khám. Đừng thêm khối nào làm trang phải cuộn; chi tiết để ở trang trong. Con số chỉ dùng số Thầy đã chốt. Màu: xanh đậm xen xanh nhạt, KHÔNG nền kem; vàng cho nút. Trang chủ không dùng chân trang chung và nút nổi (gỡ trong trang()). Mọi trang trong có nút viền vàng "Trang chủ" góc trái đầu trang (nut_ve_lai()). Xưng "Thầy Nhơn", không "tôi" (cả web cá nhân; trang trong sửa khi làm tới từng trang). Hình: Thầy tự chọn và gửi, con gợi ý nội dung; thay ở anh-goc/trang-chu/cat_hinh.py.
- TRANG CHỦ SÁU CÁNH CỬA (Thầy gửi đặc tả "Khu vườn Nhân Y Đạo" và hai hình bìa 25/12/2026): home + VN_CUA trong build.py, CSS .vuon* cuối style.css. Một màn hình, không cuộn (từ 360×640, máy tính từ 1000×560). Điện thoại: sáu thẻ cổng HTML quanh chân dung. Máy tính: tranh vườn 1536×1024, chữ và nút đặt theo tọa độ tranh (--u = một điểm của tranh). Hình tách lớp bằng anh-goc/trang-chu/tach_hinh.py: xóa chữ in sẵn, bỏ nhân vật vẽ, chân dung là ảnh thật Thầy gửi 21/12, cổng Đào tạo và Phụng sự dùng ảnh thật (đổi ở ANH_THAT). Cổng: Triết lý → /nhan-y-dao/triet-ly-nhan-y-dao/ (mở lại, sáu trang con vẫn ẩn), Nền tảng → /ve-toi/chung-nhan/, Chăm sóc → /cham-soc/, Tự chăm sóc → /thuc-hanh/, Đào tạo → /cong-viec/#dao-tao, Dấu chân → /cong-viec/nhat-ky/; chân dung → /ve-toi/; nút chính → /thuc-hanh/bat-dau/ (BD_CHON: chọn nhu cầu, mở một bài). Sản phẩm, Đặt lịch, nhạc nền, quyền riêng tư nằm trong menu, không đưa ra mặt tiền. Không cam kết chữa khỏi, không dùng ảnh dựng cho hoạt động có thật. TEN_WEB nay là "Thầy Nhơn – Nhân Y Đạo". Mọi trang trong vẫn có nút "Trang chủ".
- TRANG CHỦ TRÊN MÁY TÍNH (Thầy 25/12/2026, chỉ máy tính; điện thoại giữ nút ba gạch): đầu trang cố định 60px gồm logo + tên web, menu mở sẵn, nút nhạc, Đặt lịch, tìm kiếm. Chân trang 128–138px (--chan): biểu tượng liên hệ không chữ (VN_MXH, thêm mạng mới là thêm một dòng), giấy phép, "Tìm hiểu thêm" (VN_KHAM_PHA), dòng © + nguyenquynhon.com + chính sách (VN_CHINH_SACH). Vẫn một màn hình, không cuộn. Biểu tượng luôn có aria-label.
- TRANG CHỦ TRÊN ĐIỆN THOẠI, GÓP Ý 25/12/2026: sáu cổng nhỏ, dáng vòm, không lấn chân dung; nút nhạc cạnh nút ba gạch; gọi điện, Zalo, Facebook… là biểu tượng (chung VN_MXH với máy tính). Tên cổng đổi trên cả hai bản: "Sức khỏe tự thân", "Đào tạo và truyền nghề", "Nhật ký hành trình". site/manifest.webmanifest (tự sinh) giữ tên web khi lưu ra màn hình điện thoại; đổi icon thì đổi đuôi ?v=.
- TRANG CHỦ, GÓP Ý TỐI 25/12/2026: cổng "Chăm sóc và dưỡng sinh"; hoa sen (_VN_SEN) trước "Bắt đầu chăm sóc chính mình"; chiếc lá (_VN_LA) trước "Y sĩ Y học cổ truyền", dưới là "Y học cổ truyền và Yoga trị liệu làm gốc, tích hợp các phương pháp chăm sóc tự nhiên." Chữ đặt thẳng lên cảnh, KHÔNG dùng mảng mờ hay mảng tối che cảnh, chỉ đổ bóng chữ. tach_hinh.py lấy trời thật từ nhan-y-dao-nen-goc-thay-gui.png và vẽ tiếp cảnh sau lưng chân dung. Máy tính từ 1240px: khẩu hiệu nằm dưới tên web ở đầu trang.
- TRANG CHỦ HÌNH NỔI 3D (Thầy giao 25/12/2026): các lớp ảnh trôi lệch nhau (núi xa, vườn, sáu cổng, chân dung, cành tre gần), theo chuột trên máy tính, trôi rất nhẹ trên điện thoại hoặc theo ngón tay lướt. Khối "HÌNH NỔI" cuối style.css và main.js (biên độ là các số 4, 10, 24, 46 trong lop). tach_hinh.py tách hai hàng cổng thành cong-cot-trai/phai.webp, vá tranh nền chỗ cổng; đổi tranh thì đo lại COT. Nút "Hình nổi: Bật/Tắt" (data-noi) ở chân trang máy tính và trong menu điện thoại, nhớ ở localStorage 'hinh-noi-tat'; máy đặt giảm chuyển động thì đứng yên. Chỉ dùng transform, không thư viện ngoài.
