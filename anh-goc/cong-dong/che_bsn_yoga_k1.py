"""Poster khóa HLV Yoga trị liệu 100H K1 Đà Nẵng (Thầy gửi 08/12/2026):
che huy hiệu "BSN METHOD" góc phải trên (Thầy dặn không dùng tên BSN nữa),
viết lại "Đức Nghiêm Trí" + "Sức khỏe Tỉnh thức Việt" và đặt logo Hơi thở tỉnh thức trong khiên xanh.
Dùng: python3 -I che_bsn_yoga_k1.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
d = ImageDraw.Draw(im)
# Xóa chữ BSN và hoa sen cũ: mỗi hàng lấy màu xanh trung vị của chính hàng đó trong khiên (giữ nguyên viền vàng)
px = im.load()
for y in range(36, 181):
    # phần thân thẳng của khiên rộng 966..1116; phần đáy cong chỉ sửa quanh hoa sen
    x0, x1 = (966, 1116) if y < 140 else (1003, 1080)
    xanh = sorted((px[x, y][:3] for x in range(x0, x1) if max(px[x, y][:3]) < 80), key=sum)
    if not xanh:
        continue
    m = xanh[len(xanh) // 2]
    for x in range(x0, x1):
        px[x, y] = (*m, 255)
def phong(co, kieu):
    f = ImageFont.truetype(font, co)
    try: f.set_variation_by_name(kieu)
    except Exception: pass
    return f
cx = 1041
# Viết chữ trên lớp phóng to 4 lần rồi thu nhỏ để dấu tiếng Việt cỡ nhỏ vẫn rõ
K = 4
lop = Image.new('RGBA', (160 * K, 40 * K), (0, 0, 0, 0))
dl = ImageDraw.Draw(lop)
dl.text((80 * K, 18 * K), 'ĐỨC NGHIÊM TRÍ', font=phong(19 * K, 'Bold'), fill=(236, 200, 110, 255), anchor='ms')
dl.text((80 * K, 38 * K), 'Sức khỏe Tỉnh thức Việt', font=phong(15 * K, 'Bold'), fill=(246, 240, 224, 255), anchor='ms')
im.alpha_composite(lop.resize((160, 40), Image.LANCZOS), (cx - 80, 56))
g = Image.open(logo).convert('RGBA').resize((58, 58), Image.LANCZOS)
im.alpha_composite(g, (cx - 29, 112))
im.convert('RGB').save(ra)
# Xuất (chạy tay sau khi có ra.png):
#   poster nhật ký  -> site/assets/img/cong-dong/yoga-tri-lieu-k1-2026-poster.webp (nguyên khổ, WebP q82)
#   ảnh trang khóa  -> site/assets/img/hoc-vien/yoga-tri-lieu-100h.webp/.jpg: cắt (0,160,711,670),
#                      chỉ phần tiêu đề + người tập, KHÔNG lấy mặt Thầy (ảnh mặt Thầy chỉ dùng trong Nhật ký).
