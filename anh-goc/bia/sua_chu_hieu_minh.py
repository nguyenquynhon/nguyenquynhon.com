"""Tranh Lời mở "Hiểu mình · Biết chăm sóc · Sống tỉnh thức" sau khi xóa logo sen cũ: đặt logo Hơi thở tỉnh thức, viết lại
"Đức Nghiêm Trí" và "Sức khỏe Tỉnh thức Việt" (bản gốc ghi sai dấu "Tinh").
Dùng: sua_chu_hieu_minh.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
L = Image.open(logo).convert('RGBA').resize((66, 66), Image.LANCZOS)
im.alpha_composite(L, (600 - 33, 4))
d = ImageDraw.Draw(im)
def phong(co, kieu):
    f = ImageFont.truetype(font, co)
    try: f.set_variation_by_name(kieu)  # Cormorant Garamond biến thể: lấy nét Bold/SemiBold
    except Exception: pass
    return f
d.text((600, 90), 'Đức Nghiêm Trí', font=phong(30, 'Bold'), fill=(246, 236, 212, 255), anchor='ms')
d.text((600, 105), 'Sức khỏe Tỉnh thức Việt', font=phong(17, 'Bold'), fill=(232, 214, 168, 255), anchor='ms')
im.convert('RGB').save(ra)
