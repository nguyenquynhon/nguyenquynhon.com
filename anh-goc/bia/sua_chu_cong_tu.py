"""Tranh Pháp Lành Cộng tu sau khi xóa logo sen cũ: đặt logo Hơi thở tỉnh thức, viết lại
"Đức Nghiêm Trí" và "Sức khỏe Tỉnh thức Việt" (bản gốc ghi sai dấu "Tinh").
Dùng: sua_chu_cong_tu.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
L = Image.open(logo).convert('RGBA').resize((84, 84), Image.LANCZOS)
im.alpha_composite(L, (587 - 42, 62))
d = ImageDraw.Draw(im)
def phong(co, kieu):
    f = ImageFont.truetype(font, co)
    try: f.set_variation_by_name(kieu)  # Cormorant Garamond biến thể: lấy nét Bold/SemiBold
    except Exception: pass
    return f
d.text((587, 165), 'Đức Nghiêm Trí', font=phong(32, 'Bold'), fill=(24, 66, 40, 255), anchor='ms')
d.text((587, 188), 'Sức khỏe Tỉnh thức Việt', font=phong(18, 'SemiBold'), fill=(52, 72, 46, 255), anchor='ms')
im.convert('RGB').save(ra)
