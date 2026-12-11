# -*- coding: utf-8 -*-
"""Danh sách ảnh cần cho 8 trang mẫu "Nhịp Tre" + câu lệnh (prompt) để tạo ảnh bằng ChatGPT. Xuất .docx và .md."""
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

RA = sys.argv[1]

CHUNG = ("Phong cách chung cho mọi ảnh: ảnh chụp tự nhiên kiểu điện ảnh, ánh sáng sớm mai hoặc chiều muộn, dịu và ấm; "
         "khung cảnh làng quê, vườn, chùa, rừng tre Việt Nam; bảng màu xanh rừng sâu, xanh trúc, xanh rêu, cát, gỗ nhạt, giấy ngà, điểm vàng ấm rất nhỏ; "
         "độ bão hòa thấp, tương phản mềm, có hạt phim nhẹ; nhiều khoảng trống yên tĩnh. "
         "KHÔNG có chữ, chữ ký, logo, hình mờ (watermark) trong ảnh. KHÔNG nến, đá nóng, khăn cuộn, phòng spa, giường massage, bệnh viện, áo blouse. "
         "Người trong ảnh (nếu có) là người Việt bình thường, trang phục vải mộc giản dị, nhìn từ phía sau, từ xa hoặc chỉ thấy bàn tay; không thấy rõ mặt; "
         "không tạo dáng quảng cáo, không trang điểm đậm.")
CHUNG_EN = ("Global style: natural cinematic photography, soft warm early-morning or late-afternoon light, Vietnamese countryside, garden, temple yard or bamboo grove; "
            "palette of deep forest green, bamboo green, moss, sand, light wood, ivory paper, tiny warm gold accents; low saturation, soft contrast, subtle film grain; "
            "generous quiet negative space. NO text, letters, logos or watermarks. NO candles, hot stones, rolled towels, spa rooms, massage beds, hospital or lab coats. "
            "People, if any: ordinary Vietnamese people in simple natural-fabric clothes, seen from behind, from afar, or only hands; faces not recognizable; no posed advertising look.")

# (mã, trang, vị trí, tỉ lệ / cỡ, chỗ chừa chữ, mô tả VI, prompt EN, ghi chú)
ANH = [
 ('A01', 'Trang chủ', 'Ảnh bìa (hero) đầu trang, nền Night', '4:5 · 2000×2500 px (một ảnh dùng cho cả máy tính và điện thoại)', 'Phần trên 1/3 tối và thoáng',
  'Rừng tre xanh trong sương sớm, nắng xuyên qua thân tre thành tia mềm, lối đất nhỏ dẫn vào sâu, rêu xanh dưới gốc. Tông xanh rừng sâu, sương ngà, một chút vàng ấm ở nguồn sáng. Không có người.',
  'Vertical 4:5 photo of a Vietnamese bamboo grove in morning mist, soft sun rays filtering between tall culms, a small earthen path leading inward, moss at the base. Deep forest green tones, ivory mist, a touch of warm gold at the light source. No people. Upper third darker and calm for text.',
  'Thay tranh rừng tre đang vẽ tạm bằng mã.'),
 ('A02', 'Trang chủ', 'Ba cánh cửa · Hiểu mình', '3:4 · 1200×1600 px, sẽ cắt vòm tròn phía trên', 'Chủ thể ở giữa, phía trên trống',
  'Một người ngồi yên trên hiên gỗ nhìn ra vườn lúc bình minh, nhìn từ phía sau, áo vải màu ngà, hai tay đặt trên gối. Khung cửa tre, lá xanh mờ phía trước.',
  'Vertical 3:4 photo, a person sitting still on a wooden veranda facing a garden at dawn, seen from behind, ivory linen clothes, hands resting on knees, bamboo door frame, soft blurred leaves in foreground. Subject centered, empty space above.',
  ''),
 ('A03', 'Trang chủ', 'Ba cánh cửa · Biết chăm sóc', '3:4 · 1200×1600 px, cắt vòm', 'Chủ thể ở giữa',
  'Cận cảnh đôi bàn tay đang xoa ấm cổ chân hoặc ngâm chân trong chậu gỗ nước gừng, bên cạnh vài lát gừng, lá sả trên mẹt tre. Ánh sáng ấm từ cửa sổ.',
  'Vertical 3:4 close-up of hands gently warming an ankle, feet soaking in a wooden basin of ginger water, a few ginger slices and lemongrass on a bamboo tray beside it, warm window light. No face.',
  ''),
 ('A04', 'Trang chủ', 'Ba cánh cửa · Sống tỉnh thức', '3:4 · 1200×1600 px, cắt vòm', 'Chủ thể ở giữa',
  'Bàn tay rót trà vào chén gốm mộc trên bàn gỗ, hơi nước bốc nhẹ, nắng chiếu xiên tạo bóng lá tre trên mặt bàn.',
  'Vertical 3:4 photo of a hand pouring tea into a rustic ceramic cup on a wooden table, gentle steam, slanted sunlight casting bamboo-leaf shadows on the table.',
  ''),
 ('A05', 'Trang chủ', 'Thực hành mỗi ngày · ảnh nhỏ (3 ảnh)', '1:1 · 1080×1080 px', 'Không cần',
  '(a) Hai bàn tay đặt nhẹ lên bụng, áo vải ngà, theo dõi hơi thở. (b) Lá tre đọng sương cận cảnh, nền xanh mờ. (c) Một đóa sen hồng trên mặt hồ phẳng lúc sớm.',
  'Square 1:1 photos: (a) two hands resting lightly on the belly over ivory linen, breathing awareness; (b) macro of bamboo leaves with dew drops, soft green bokeh; (c) a single pink lotus on a still pond at dawn.',
  'Ba ảnh tạo riêng, cùng ánh sáng.'),
 ('A06', 'Trang chủ', 'Năm khu của ngôi nhà (5 ảnh)', '3:4 · 1200×1600 px', 'Không cần',
  '(1) Không gian: lối đá nhỏ trong vườn tre dẫn tới cổng gỗ. (2) Thực hành: tấm thảm tập trải trên hiên gỗ, cạnh chậu cây, không người. (3) Sức khỏe: gừng, sả, ngải cứu, lá lốt trên mẹt tre. (4) Học viện: bàn học gỗ có sổ tay, sách mở, bút, ánh đèn bàn ấm. (5) Cộng đồng: nhóm 6–8 người ngồi vòng tròn dưới tán cây lớn, nhìn từ xa.',
  'Five vertical 3:4 photos with matching light: (1) small stone path in a bamboo garden leading to a wooden gate; (2) a practice mat on a wooden veranda next to a potted plant, no people; (3) fresh ginger, lemongrass, mugwort and betel leaves on a woven bamboo tray; (4) wooden study desk with an open book, notebook, pen, warm desk lamp; (5) a group of 6–8 people sitting in a circle under a big tree, seen from far away.',
  ''),
 ('A07', 'Không gian', 'Ảnh cho 4 mục (Hành trình, Về nhà, Đèn Minh Tâm, Chiêm nghiệm)', '3:2 · 1500×1000 px', 'Không cần',
  '(1) Con đường đất xuyên qua đồi lúc bình minh. (2) Ngôi nhà gỗ nhỏ có đèn ấm giữa vườn lúc chạng vạng. (3) Ngọn lửa nhỏ trên đóa sen vàng bằng đồng, nền tối xanh rừng (không dùng nến). (4) Trang sổ để trống, bút mực và nhành tre trên bàn gỗ.',
  'Four 3:2 photos: (1) an earthen path over gentle hills at sunrise; (2) a small wooden house with warm light in a garden at dusk; (3) a small flame on a brass golden lotus lamp against a deep forest-green dark background (not a candle); (4) a blank notebook page, ink pen and a bamboo twig on a wooden table.',
  ''),
 ('A08', 'Thực hành', 'Ba kho 108 (Pháp lành, Nguyện lành, Huyệt lành)', '3:2 · 1500×1000 px', 'Không cần',
  '(1) Pháp lành: người vươn vai trên bãi cỏ sớm, nhìn từ sau. (2) Nguyện lành: hai bàn tay chắp nhẹ trước ngực, chỉ thấy tay và áo. (3) Huyệt lành: ngón tay ấn nhẹ vùng vai gáy của chính mình, cận cảnh, không thấy mặt.',
  'Three 3:2 photos: (1) a person stretching arms up on a morning lawn, seen from behind; (2) two hands gently joined in front of the chest, only hands and linen visible; (3) close-up of fingers gently pressing one\'s own shoulder-neck area, no face.',
  ''),
 ('A09', 'Thực hành', 'Một ngày tỉnh thức (4 ảnh, tùy chọn)', '4:3 · 1200×900 px', 'Không cần',
  'Sáng: cửa sổ mở, nắng sớm. Trưa: bát cơm rau giản dị trên bàn gỗ. Chiều: người vươn vai cạnh bàn làm việc, nhìn từ sau. Tối: đèn bàn ấm, sổ ghi biết ơn.',
  'Four 4:3 photos: morning window opening to soft sunrise; simple bowl of rice and vegetables on wooden table at noon; a person stretching beside a desk in the afternoon, seen from behind; warm lamp and a gratitude notebook at night.',
  ''),
 ('A10', 'Sức khỏe', 'Ba lối: Chăm sóc trực tiếp · Dưỡng sinh tại nhà · Sản phẩm', '4:3 · 1200×900 px', 'Không cần',
  '(1) Cận cảnh đôi tay người làm nghề đặt trên vai người được chăm sóc, áo vải, nền phòng gỗ sáng, KHÔNG nến, khăn, đá. (2) Bếp nhà: nồi nước gừng, chanh, rau xanh. (3) Dùng ẢNH THẬT sản phẩm của Thầy (không tạo bằng AI).',
  '(1) 4:3 close-up of a practitioner\'s hands resting on a client\'s shoulder, natural linen clothes, bright plain wooden room, NO candles, towels or stones; (2) home kitchen with a pot of ginger water, lemons and greens.',
  'Ảnh sản phẩm phải là ảnh chụp thật để đúng nhãn mác.'),
 ('A11', 'Học viện', 'Ảnh chương trình đào tạo', '4:3 · 1200×900 px', 'Không cần',
  'Nên dùng ẢNH THẬT các lớp Thầy đã dạy (đã chốt 08/12: khóa đào tạo giữ ảnh có mặt Thầy). Ảnh AI chỉ dùng cho khóa chưa có ảnh: mô hình cột sống gỗ, sách, sổ ghi chép trên bàn học.',
  '4:3 photo of a wooden spine model, an open textbook and handwritten notes on a study table, soft daylight.',
  ''),
 ('A12', 'Cộng đồng', 'Ảnh bìa đầu trang', '16:9 · 1920×1080 px (điện thoại cắt giữa)', 'Giữa ảnh có chủ thể, hai bên thoáng',
  'Sân chùa lúc sáng sớm, một nhóm người tập vận động nhẹ nhàng thành hàng, nhìn từ xa, cây bồ đề lớn, nắng xiên.',
  '16:9 photo of a temple courtyard in early morning, a group of people doing gentle movement practice in rows, seen from far away, a large bodhi tree, slanted sunlight. Faces not recognizable.',
  'Nhật ký cộng đồng ưu tiên ảnh thật các buổi sinh hoạt.'),
 ('A13', 'Bài chi tiết', 'Ảnh đầu bài (mẫu cho mọi bài)', '16:9 · 1600×900 px', 'Không cần',
  'Mỗi bài một ảnh thiên nhiên hoặc đời sống gắn với chủ đề, cùng phong cách chung. Ví dụ bài mỏi cổ vai gáy: bàn làm việc gỗ gần cửa sổ, ghế trống, cây xanh.',
  '16:9 photo: wooden work desk by a window, an empty chair, green plants, soft daylight (example for an article about neck and shoulder strain).',
  ''),
 ('A14', 'Trang Pháp lành', 'Tranh minh họa các bước động tác', '4:3 · 1200×900 px, nền ngà #F3EDE1', 'Không cần',
  'Tranh nét mảnh màu xanh trúc trên nền giấy ngà, một người trung tính (không rõ mặt) ngồi ghế làm từng bước: ngồi thẳng, nghiêng đầu trái, nghiêng đầu phải, xoay vai. Mỗi bước một tranh, cùng nét vẽ.',
  'Minimal line illustration, thin bamboo-green (#0F3D1F) strokes on ivory paper background (#F3EDE1), a neutral faceless figure seated on a chair performing one step of a gentle neck-and-shoulder release. Consistent line style across a series. No text.',
  'Mẫu cho mọi pháp có động tác.'),
 ('A15', 'Toàn web', 'Nền giấy và hoa văn (tùy chọn)', 'Ô vuông lặp 1024×1024 px', 'Toàn bộ',
  'Kết cấu giấy dó màu ngà rất nhẹ, lặp liền mạch; và một hoa văn lá tre mảnh màu xanh trúc độ mờ thấp.',
  'Seamless tileable very subtle ivory dó paper texture; and a separate seamless pattern of fine bamboo leaves in bamboo green at low opacity.',
  ''),
]

def md():
    o = ['# Danh sách ảnh cần cho thiết kế «Nhịp Tre»', '', '## Đoạn phong cách chung (dán vào đầu mỗi lần yêu cầu)', '', CHUNG, '', '*English:* ' + CHUNG_EN, '']
    for a in ANH:
        o += [f'## {a[0]} · {a[1]} · {a[2]}', f'- Tỉ lệ, cỡ: {a[3]}', f'- Chừa chỗ: {a[4]}', f'- Mô tả: {a[5]}', f'- Prompt: {a[6]}'] + ([f'- Ghi chú: {a[7]}'] if a[7] else []) + ['']
    open(RA + '.md', 'w', encoding='utf-8').write('\n'.join(o))

def word():
    d = Document()
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
    for s in d.sections: s.left_margin = s.right_margin = Cm(2)
    d.add_heading('Danh sách ảnh cần cho thiết kế «Nhịp Tre»', 0)
    d.add_paragraph('Đức Nghiêm Trí · 11/12/2026. Mỗi mục có: vị trí dùng, tỉ lệ và cỡ chuẩn, chỗ chừa chữ, mô tả tiếng Việt và câu lệnh tiếng Anh để dán vào ChatGPT.')
    d.add_heading('Cách dùng', 1)
    for t in ['Mở ChatGPT, dán ĐOẠN PHONG CÁCH CHUNG trước, rồi dán câu lệnh của từng ảnh.',
              'Ghi rõ tỉ lệ khung (ví dụ "tỉ lệ 4:5, dọc") trong mỗi lần tạo.',
              'Tạo xong, đặt tên file theo mã (ví dụ A01-rung-tre.png) và gửi lại để con xử lý cỡ ảnh cho web.',
              'Ảnh sản phẩm, lớp học, buổi sinh hoạt cộng đồng: ưu tiên ảnh chụp thật.']:
        d.add_paragraph(t, style='List Number')
    d.add_heading('Đoạn phong cách chung', 1)
    d.add_paragraph(CHUNG)
    p = d.add_paragraph(); r = p.add_run('English: ' + CHUNG_EN); r.italic = True
    d.add_heading('Bảng tóm tắt', 1)
    t = d.add_table(rows=1, cols=4); t.style = 'Light Grid Accent 1'
    for i, h in enumerate(['Mã', 'Trang', 'Vị trí', 'Tỉ lệ · cỡ']): t.rows[0].cells[i].text = h
    for a in ANH:
        c = t.add_row().cells; c[0].text, c[1].text, c[2].text, c[3].text = a[0], a[1], a[2], a[3]
    for a in ANH:
        d.add_heading(f'{a[0]} · {a[1]} · {a[2]}', 2)
        for k, v in [('Tỉ lệ, cỡ', a[3]), ('Chừa chỗ chữ', a[4]), ('Mô tả', a[5])]:
            p = d.add_paragraph(); p.add_run(k + ': ').bold = True; p.add_run(v)
        p = d.add_paragraph(); p.add_run('Câu lệnh (dán vào ChatGPT): ').bold = True; r = p.add_run(a[6]); r.font.color.rgb = RGBColor(0x0F, 0x3D, 0x1F)
        if a[7]:
            p = d.add_paragraph(); p.add_run('Ghi chú: ').bold = True; p.add_run(a[7])
    d.save(RA + '.docx')

md(); word(); print('ok', len(ANH))
