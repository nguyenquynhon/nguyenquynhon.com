# -*- coding: utf-8 -*-
"""File Word trình Thầy: ngôn ngữ thiết kế Nhịp Tre + 8 trang (khung, bố cục, chữ, màu, thành phần, hành động chính, ảnh máy tính/điện thoại).
python3 tao_word.py <thư mục ảnh chụp png> <thư mục tạm> <file .docx ra>"""
import sys, os
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ANH, TAM, RA = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(TAM, exist_ok=True)

def cat_mt(f, cao=1750):
    im = Image.open(f).convert('RGB'); out = []
    for i in range(0, im.height, cao):
        p = os.path.join(TAM, os.path.basename(f)[:-4] + f'-{i//cao}.jpg')
        im.crop((0, i, im.width, min(im.height, i + cao))).save(p, quality=78); out.append(p)
    return out

def ghep_dt(f, cao=1900, cot=3):
    im = Image.open(f).convert('RGB'); doan = [im.crop((0, i, im.width, min(im.height, i + cao))) for i in range(0, im.height, cao)]
    out = []
    for k in range(0, len(doan), cot):
        nhom = doan[k:k + cot]; s = Image.new('RGB', (cot * (im.width + 24), cao), 'white')
        for j, d in enumerate(nhom): s.paste(d, (j * (im.width + 24), 0))
        p = os.path.join(TAM, os.path.basename(f)[:-4] + f'-g{k//cot}.jpg'); s.save(p, quality=78); out.append(p)
    return out

TRANG = [
 ('trang-chu', '01 · Trang chủ', 'Night',
  'Cho người mới cảm nhận sự tĩnh tại ngay, rồi tìm được điều mình cần trong một lần cuộn.',
  ['Đầu trang: logo tre, 5 khu, nút Đặt lịch luôn thấy.',
   'Bìa: tranh rừng tre sương (chờ ảnh A01), "Trở về với chính mình", 2 nút: Hôm nay bạn cần gì? · Một phút tĩnh tâm.',
   'Ba cánh cửa: Hiểu mình · Biết chăm sóc · Sống tỉnh thức (ảnh vòm).',
   'Hộp Ivory "Hôm nay bạn cần gì?": 6 chip Đau mỏi, Giấc ngủ, Hơi thở, Cảm xúc, Dinh dưỡng, Vận động + lối sang Sức khỏe.',
   'Thực hành mỗi ngày: 3 thẻ hàng (ảnh nhỏ, tên, 1 dòng).',
   'Tinh thần Đức Nghiêm Trí: một câu trích + đoạn "có cơ sở / kinh nghiệm / còn nghiên cứu".',
   'Năm khu của ngôi nhà: 5 thẻ dẫn tới 5 khu.',
   'Sắp diễn ra: lịch sinh hoạt trong hộp Ivory, có trạng thái đăng ký.',
   'Khép lại: "Cùng nhau học hỏi và đồng hành" · Xem lộ trình học · Tham gia cộng đồng.',
   'Chân trang Night + câu "không thay thế chẩn đoán và điều trị y khoa".'],
  'Chọn một nhu cầu (chip) hoặc bắt đầu Một phút tĩnh tâm.',
  'Máy tính: bìa 2 cột (chữ trái, tranh phải), 5 khu nằm một hàng. Điện thoại: tranh trên, chữ dưới, 2 nút xếp chồng full chiều ngang; 5 khu thành danh sách có mũi tên; thanh dưới cố định 3 lối: Thực hành hôm nay · Tìm · Đặt lịch. Không có chân dung người sáng lập.'),
 ('khong-gian', '02 · Không gian', 'Night (khối cuối Ivory)',
  'Nơi để dừng lại và hiểu tinh thần Đức Nghiêm Trí, không phải trang giới thiệu cá nhân.',
  ['Đầu trang: đường dẫn, "Một nơi để dừng lại", đoạn mở lấy từ văn bản Tinh thần, nút Thở cùng nhau 1 phút.',
   'Mục lục dọc kiểu đốt tre, 7 mục theo menu V2: Hành trình tỉnh thức · Về nhà – Hiểu mình · Triết lý · Đèn Minh Tâm · Chiêm nghiệm · Biểu tượng và ý nghĩa · Người khởi xướng (để cuối, chữ nhỏ hơn).',
   'Ba điều giản dị (Ivory): Hiểu mình · Biết chăm sóc · Sống tỉnh thức.'],
  'Thở 1 phút, hoặc chọn một mục để đọc chậm.',
  'Máy tính: mỗi đốt tre có ảnh bên phải. Điện thoại: ảnh nằm dưới chữ, đường tre chạy dọc mép trái.'),
 ('thuc-hanh', '03 · Thực hành', 'Night (đầu trang) + Ivory',
  'Người cần chăm sóc bản thân tìm được một việc nhỏ làm ngay, theo nhu cầu và thời gian.',
  ['Đầu trang Night: "Hôm nay bạn cần gì?", ô tìm hiểu từ đồng nghĩa, 2 hàng chip: nhu cầu và thời gian (1 phút / 5–15 phút / 30 phút trở lên, Thân, Tâm).',
   'Kết quả: thẻ gọn có loại pháp, tên, 1 dòng, thời gian, "Thực hành →".',
   'Ba kho: 108 Pháp lành · 108 Nguyện lành · 108 Huyệt lành.',
   'Một ngày tỉnh thức: dòng thời gian Sáng · Trưa · Chiều · Tối.',
   'Hộp An toàn khi tự thực hành (luôn hiện).'],
  'Bấm chip → chọn một thẻ → Thực hành.',
  'Máy tính: thẻ 3 cột, một ngày 4 cột. Điện thoại: hàng chip vuốt ngang, thẻ 1 cột, một ngày xếp dọc.'),
 ('suc-khoe', '04 · Sức khỏe', 'Ivory',
  'Người cần chăm sóc thấy rõ: được làm gì, ở đâu, bao lâu, giá ra sao, khi nào phải đi khám. Không giống Spa, không giống bệnh viện.',
  ['Đầu trang: "Chăm sóc thuận tự nhiên, nói rõ giới hạn", Đặt lịch · Hỏi qua Zalo.',
   'Ba lối: Chăm sóc trực tiếp · Dưỡng sinh tại nhà · Sản phẩm dưỡng sinh.',
   'Dịch vụ: thẻ gọn có thời lượng, nơi làm, giá, Đặt lịch.',
   'Hộp "Khi nào cần đi khám trước".',
   'Đặt lịch: 4 bước Liên hệ → Trao đổi → Chăm sóc → Tự thực hành.',
   'Tri thức sức khỏe: thẻ bài có nhãn tin cậy (Có căn cứ / Kinh nghiệm thực hành / Đang nghiên cứu).'],
  'Đặt lịch hoặc nhắn Zalo.',
  'Máy tính: 4 bước nằm ngang. Điện thoại: 4 bước xếp dọc có số tròn; nút Đặt lịch luôn ở đầu trang và thanh dưới.'),
 ('hoc-vien', '05 · Học viện', 'Ivory, điểm nhấn xanh trầm',
  'Người muốn học thấy đường đi cụ thể từ tự học đến đào tạo nghề.',
  ['Đầu trang: "Học có đường đi cụ thể".',
   'Lộ trình 3 bậc: Tự học · Khóa ngắn/Workshop · Đào tạo nghề (bậc 3 nền xanh trầm).',
   'Chương trình: chip lọc (Đào tạo nghề, Cộng đồng, Trực tiếp, Trực tuyến) + thẻ có số giờ, hình thức, nơi, trạng thái.',
   'Nền tảng nghề (Nhân · Y · Đạo) và Giảng viên (ảnh nhỏ, không làm ảnh bìa).',
   'Sách và giáo trình.',
   'Hộp "Chưa biết bắt đầu từ đâu?" → Đăng ký quan tâm.'],
  'Xem chi tiết một chương trình, hoặc Đăng ký quan tâm.',
  'Máy tính: 3 bậc và 3 thẻ một hàng. Điện thoại: xếp dọc, chip lọc vuốt ngang. Ảnh lớp đào tạo dùng ảnh thật (được giữ mặt Thầy theo quy ước 08/12).'),
 ('cong-dong', '06 · Cộng đồng', 'Night (bìa) + Ivory',
  'Không gian cùng thực hành: biết sắp có gì, đã cùng nhau làm gì, và cách tham gia. Không phải mạng xã hội.',
  ['Bìa Night: "Cùng thực hành, cùng lớn lên" + ảnh nhóm từ xa.',
   'Lịch sinh hoạt: chip 6 loại (Học tập, Tu tập, Giao lưu, Thiện nguyện, Hành pháp) + danh sách có ngày, trạng thái, Đăng ký.',
   'Nhật ký đồng hành: thẻ ảnh + loại + tháng.',
   'Thành viên: 5 danh xưng ngang hàng (Phụng sự viền gạch).',
   'Đèn Minh Tâm (đóng góp tùy tâm) và Phụng sự.',
   'Nút Trở thành thành viên.'],
  'Đăng ký một buổi sinh hoạt.',
  'Máy tính: nhật ký 3 cột, nút Đăng ký nằm bên phải mỗi dòng lịch. Điện thoại: nút nằm dưới tên buổi.'),
 ('chi-tiet', '07 · Mẫu trang chi tiết nội dung', 'Ivory',
  'Đọc dài dễ chịu, biết mức tin cậy của thông tin, và mang về một việc làm được.',
  ['Đường dẫn, nhãn mắt, tiêu đề, đoạn dẫn.',
   'Dòng thông tin: nhãn tin cậy, thời gian đọc, ngày cập nhật.',
   'Ảnh đầu bài 16:9 (thiên nhiên/đời sống) + chú thích.',
   'Thân bài 18px, dòng 1,8, rộng tối đa khoảng 680px; tiêu đề phụ; trích dẫn nghiêng.',
   'Hộp "Khi nào cần đi khám".',
   'Hộp "Mang về đời sống" (xanh trúc) + nút sang Pháp lành.',
   'Nguồn tham khảo, câu không thay thế điều trị; Đọc tiếp.'],
  'Đọc xong → Thực hành cùng Pháp lành.',
  'Máy tính rộng (≥1100px): mục lục "Trong bài" dính bên trái. Điện thoại: không mục lục bên, chữ 18px.'),
 ('phap-lanh', '08 · Mẫu trang thực hành 108 Pháp lành', 'Night (đầu trang) + Ivory',
  'Thực hành được ngay, an toàn, và thấy mình đi được bao xa trên chuỗi 108 hạt.',
  ['Đầu trang Night: đường dẫn, "Pháp Lành 12 · Thân", tên pháp, thời gian, nơi làm, dụng cụ, giờ hợp; Bắt đầu thực hành · Khi nào không nên làm; vòng thở logo tre (hít 4 · thở 6).',
   'Thanh Hiểu · Hành · Ngộ dính khi cuộn.',
   'Hiểu (kiến thức + nhãn tin cậy) · Hành (các bước có số) · Ngộ (một câu mang theo).',
   'Khi nào không nên làm (nền nâu đất nhạt, luôn hiện).',
   'Chuỗi 108 hạt: lưu trên máy, không cần đăng nhập; nút Đánh dấu đã thực hành.',
   'Thẻ liên quan, Pháp trước / Pháp sau.'],
  'Bắt đầu thực hành → làm theo bước → Đánh dấu đã thực hành.',
  'Máy tính: Hiểu và Ngộ cạnh nhau, Hành rộng cả hàng. Điện thoại: thứ tự Hiểu → Hành → Ngộ → Không nên làm, vòng thở nằm dưới tên pháp.'),
]

CHU = 'Tiêu đề Noto Serif 500 (phương án A, có bản so với Cormorant); thân, nút, thẻ Be Vietnam Pro 400–600; thân 17px điện thoại / 18px máy tính; chữ nhỏ nhất 15px.'

d = Document()
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10.5)
for s in d.sections: s.left_margin = s.right_margin = Cm(1.8); s.top_margin = s.bottom_margin = Cm(1.6)
XANH = RGBColor(0x0F, 0x3D, 0x1F)
def h(t, lv): x = d.add_heading(t, lv); [setattr(r.font.color, 'rgb', XANH) for r in x.runs]
def dong(k, v): p = d.add_paragraph(); p.add_run(k + ': ').bold = True; p.add_run(v)
def anh(p, w): d.add_picture(p, width=Cm(w)); d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
def chu_thich(t): p = d.add_paragraph(t); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].italic = True; p.runs[0].font.size = Pt(9)

h('Nhịp Tre · Ngôn ngữ thiết kế UX/UI Đức Nghiêm Trí', 0)
d.add_paragraph('Bản đề xuất ngày 11/12/2026. Đây là bản thiết kế và xem trước, CHƯA đưa lên web chính. Chữ có nhãn "mẫu" trong ảnh là ví dụ bố cục, chưa phải nội dung đăng.')
h('1. Tinh thần thiết kế', 1)
d.add_paragraph('Thiền vị – Tĩnh tại – Thực tiễn. Cây tre thẳng mà mềm, ruột rỗng để chứa, lớn lên từng đốt. Website cũng vậy: rõ ràng, khiêm cung, đi từng nhịp. Mỗi khối nội dung là một "đốt tre", ngăn nhau bằng một dải phân cách hình đốt tre nhỏ.')
for t in ['Đẹp để người ta muốn ở lại: nền Night cho khoảnh khắc lắng lại, khoảng trắng rộng, ảnh thiên nhiên, rất ít hiệu ứng.',
          'Rõ ràng để tìm được điều cần: 5 khu cố định, "Hôm nay bạn cần gì?" ở trang chủ và Thực hành, nút Đặt lịch luôn thấy.',
          'Hữu ích để mang một điều tốt về đời sống: mỗi trang kết bằng một việc nhỏ làm được ngay.']:
    d.add_paragraph(t, style='List Bullet')
h('2. Định hướng 70 · 20 · 10', 1)
t = d.add_table(rows=1, cols=3); t.style = 'Light Grid Accent 1'
for i, x in enumerate(['Nguồn', 'Học điều gì', 'Thể hiện ở']): t.rows[0].cells[i].text = x
for r in [('70% Plum Village', 'Giọng "cùng nhau", khiêm cung; thực hành miễn phí đặt trước; lịch sinh hoạt rõ ngày, rõ trạng thái; đóng góp tùy tâm nhẹ nhàng.', 'Trang chủ, Không gian, Cộng đồng, Đèn Minh Tâm'),
          ('20% Kripalu', 'Menu theo nhu cầu; lối cho người mới; Học viện chia bậc; thư viện theo chủ đề; nút Đặt lịch luôn thấy.', 'Học viện, Sức khỏe, Thực hành'),
          ('10% Kijani / Breathe', 'Chữ có chân lớn, khoảng trắng, ảnh thiên nhiên; kể chuyện theo dòng thời gian; chuyển động chậm.', 'Bìa trang, Một ngày tỉnh thức, bài chi tiết')]:
    c = t.add_row().cells; c[0].text, c[1].text, c[2].text = r
d.add_paragraph()
p = d.add_paragraph(); p.add_run('Không học: ').bold = True
p.add_run('ảnh phòng trị liệu, nến, đá, khăn (Spa) · thuật ngữ, bảng lâm sàng (bệnh viện) · chỉ thiền mà thiếu thông tin sức khỏe, đào tạo · chân dung người sáng lập ở khắp nơi · tối toàn bộ trang · banner giảm giá. Không sao chép giao diện, ảnh, mã của 4 website tham khảo.')
h('3. Hai chế độ thị giác (theo đề xuất của Thầy)', 1)
t = d.add_table(rows=1, cols=3); t.style = 'Light Grid Accent 1'
for i, x in enumerate(['Chế độ', 'Màu', 'Dùng cho']): t.rows[0].cells[i].text = x
for r in [('Night · Không gian tĩnh tại', 'Xanh rừng sâu #0E1A14 · Trúc #0F3D1F · Rêu #5B6B3C · Đồng nhạt #C9AE7C · chữ ngà #EEE7D8', 'Trang chủ, Không gian, Đèn Minh Tâm, đầu trang Thực hành và Pháp lành, bìa Cộng đồng, chân trang'),
          ('Ivory · Không gian tri thức', 'Giấy ngà #F3EDE1 · Giấy sáng #FBF8F1 · Cát #E7DCC6 · Gỗ nhạt #C8A57A · Xanh rêu #4F8F2E · Xanh trầm #1F4A3A · chữ mực #1D2620', 'Tri thức sức khỏe, bài chi tiết, Sức khỏe, Học viện, danh mục Thực hành, nội dung Cộng đồng')]:
    c = t.add_row().cells; c[0].text, c[1].text, c[2].text = r
d.add_paragraph('Vàng minh tâm #F7C744 chỉ là điểm sáng nhỏ (ngọn lửa, hạt đang thực hành, viền tiêu điểm), không dùng cho mảng lớn. Nâu đất #9C6B45 dành cho lưu ý an toàn và nhãn "kinh nghiệm". Nội dung dài trên trang Night luôn đặt trong hộp Ivory.')
h('4. Chữ', 1)
for x in ['Tiêu đề: Noto Serif (phương án A, đề xuất) – thanh lịch, nét chắc, có họ hàng chữ Hán nên mang chút dáng Á Đông, dấu tiếng Việt rõ. Phương án B: Cormorant Garamond (đang dùng) – cổ điển phương Tây, nét mảnh, phải rất to mới rõ dấu. Ảnh so sánh ở cuối mục này.',
          'Nội dung, nút, thẻ: Be Vietnam Pro – phông làm riêng cho tiếng Việt.',
          'Cỡ: H1 34–62px · H2 27–42px · H3 19–20px · thân 17px (điện thoại) / 18px (máy tính), dòng 1,7 · bài dài 18px, dòng 1,8 · chữ nhỏ nhất 15px; nhãn in hoa 12.5px.',
          'Không dùng thư pháp cho nội dung. Thư pháp (nếu có) chỉ là hình trang trí.']:
    d.add_paragraph(x, style='List Bullet')
for f, cap in [('trang-chu-dt.png', 'Phương án A · Noto Serif'), ('trang-chu-dt-phongb.png', 'Phương án B · Cormorant Garamond')]:
    pass
a = Image.open(os.path.join(ANH, 'trang-chu-dt.png')).crop((0, 0, 390, 1250)); b = Image.open(os.path.join(ANH, 'trang-chu-dt-phongb.png')).crop((0, 0, 390, 1250))
s = Image.new('RGB', (820, 1250), 'white'); s.paste(a, (0, 0)); s.paste(b, (430, 0)); ps = os.path.join(TAM, 'so-phong.jpg'); s.save(ps, quality=80)
anh(ps, 11); chu_thich('Trái: phương án A (Noto Serif) · Phải: phương án B (Cormorant Garamond)')
h('5. Thành phần dùng chung', 1)
for x in ['Đầu trang: logo tre + 5 khu + Tìm + Đặt lịch. Điện thoại: logo, Đặt lịch, nút menu; thêm thanh dưới cố định 3 lối (Thực hành hôm nay · Tìm · Đặt lịch).',
          'Nút chính (đồng nhạt trên Night, xanh trúc trên Ivory), nút phụ viền, liên kết chữ gạch chân. Nút cao tối thiểu 48px cho ngón tay.',
          'Chip nhu cầu / bộ lọc: bo tròn, có biểu tượng nét mảnh; đang chọn = nền đậm.',
          'Thẻ gọn: ảnh + nhãn + tên + 1–2 dòng + giá/thời lượng + "Xem chi tiết" (đúng quy ước thẻ gọn đã chốt).',
          'Thẻ hàng: ảnh vuông nhỏ + tên + 1 dòng, dùng cho danh sách.',
          'Lịch sinh hoạt: ô ngày + tên + nơi/giờ + trạng thái (Đang nhận đăng ký / Sắp mở) + nút.',
          'Nhãn tin cậy, lấy từ văn bản Tinh thần: Có căn cứ · Kinh nghiệm thực hành · Đang nghiên cứu · Góc nhìn văn hóa – tâm linh.',
          'Hộp lưu ý an toàn: viền trái nâu đất, luôn hiện, không giấu sau nút.',
          'Vòng thở: logo tre đứng yên, chỉ quầng sáng thở 4 giây / 6 giây; tắt khi máy đặt giảm chuyển động.',
          'Đốt tre: dải phân cách hai vạch + một đốt nhỏ ở giữa.',
          'Chuyển động: chỉ 3 loại (hiện dần một lần khi cuộn, quầng thở, mở/gập chi tiết). Không trượt, không xoay, không hoa bay.']:
    d.add_paragraph(x, style='List Bullet')

h('6. Tám trang mẫu', 1)
d.add_paragraph('Mỗi trang có: mục đích, bố cục từ trên xuống, chữ, màu, hành động chính, khác biệt máy tính / điện thoại, rồi ảnh KHUNG (wireframe, xám) và ảnh XEM TRƯỚC (màu thật).')
for k, ten, nen, md, bc, hd, mt_dt in TRANG:
    d.add_page_break(); h(ten, 1)
    dong('Mục đích', md); dong('Nền', nen); dong('Chữ', CHU); dong('Hành động chính', hd)
    p = d.add_paragraph(); p.add_run('Bố cục (từ trên xuống):').bold = True
    for i, x in enumerate(bc, 1): q = d.add_paragraph(f'{i}. {x}'); q.paragraph_format.left_indent = Cm(0.6)
    dong('Máy tính và điện thoại', mt_dt)
    h('Khung (wireframe) · điện thoại', 3)
    for g in ghep_dt(os.path.join(ANH, f'{k}-dt-khung.png')): anh(g, 15)
    h('Khung (wireframe) · máy tính', 3)
    for g in cat_mt(os.path.join(ANH, f'{k}-mt-khung.png'), 2600): anh(g, 11)
    h('Xem trước · điện thoại', 3)
    for g in ghep_dt(os.path.join(ANH, f'{k}-dt.png')): anh(g, 15)
    h('Xem trước · máy tính', 3)
    for g in cat_mt(os.path.join(ANH, f'{k}-mt.png')): anh(g, 15)

d.add_page_break(); h('7. Việc tiếp theo (chờ Thầy duyệt)', 1)
for x in ['Duyệt tinh thần "Nhịp Tre" và hai chế độ Night / Ivory.',
          'Chọn phông tiêu đề: A Noto Serif (đề xuất) hay B Cormorant Garamond (đang dùng).',
          'Gửi ảnh theo danh sách A01–A15 (đặc biệt A01 rừng tre sương cho bìa trang chủ).',
          'Sau khi Thầy duyệt: áp dụng dần từng khu vào web thật (bắt đầu từ trang chủ), dùng lại khuôn build.py và thành phần sẵn có; mỗi đợt có ảnh xem trước trước khi gộp.']:
    d.add_paragraph(x, style='List Number')
d.save(RA); print('ok', RA)
