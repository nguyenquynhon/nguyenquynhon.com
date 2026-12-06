"""Tranh "Thực hành Thắp Đèn Minh Tâm – 5 bước" sau khi xóa logo sen cũ (xoa_vung.py):
đặt logo Hơi thở tỉnh thức, viết lại "Đức Nghiêm Trí" + "Sức khỏe Tỉnh thức Việt" (bản gốc thiếu dấu),
thay hoa sen dưới người ngồi thiền bằng hoa hướng dương có quầng sáng.
Dùng: sua_chu_minh_tam.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
goc = Image.open(logo).convert('RGBA')
def phong(co, kieu):
    f = ImageFont.truetype(font, co)
    try: f.set_variation_by_name(kieu)
    except Exception: pass
    return f
im.alpha_composite(goc.resize((62, 62), Image.LANCZOS), (600 - 31, 10))
d = ImageDraw.Draw(im)
d.text((600, 98), 'Đức Nghiêm Trí', font=phong(31, 'Bold'), fill=(246, 236, 212, 255), anchor='ms')
d.text((600, 121), 'Sức khỏe Tỉnh thức Việt', font=phong(19, 'Bold'), fill=(232, 214, 168, 255), anchor='ms')
# Hoa hướng dương dưới người ngồi thiền
c, r = (598, 900), 46
quang = Image.new('RGBA', im.size, (0, 0, 0, 0))
ImageDraw.Draw(quang).ellipse((c[0]-r-26, c[1]-r-20, c[0]+r+26, c[1]+r+20), fill=(255, 214, 120, 150))
im.alpha_composite(quang.filter(ImageFilter.GaussianBlur(22)))
im.alpha_composite(goc.resize((2*r, 2*r), Image.LANCZOS), (c[0]-r, c[1]-r))
im.convert('RGB').save(ra)
