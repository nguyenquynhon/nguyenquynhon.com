"""Tranh Ba Không Gian Thực Hành (Pháp Lành) sau khi xóa logo sen cũ: đặt logo Hơi thở tỉnh thức, viết lại
"Đức Nghiêm Trí" và "Sức khỏe Tỉnh thức Việt" (bản gốc ghi sai dấu "Tinh").
Dùng: sua_chu_ba_khong_gian.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
L = Image.open(logo).convert('RGBA').resize((58, 58), Image.LANCZOS)
im.alpha_composite(L, (512 - 29, 12))
d = ImageDraw.Draw(im)
def phong(co, kieu):
    f = ImageFont.truetype(font, co)
    try: f.set_variation_by_name(kieu)  # Cormorant Garamond biến thể: lấy nét Bold/SemiBold
    except Exception: pass
    return f
d.text((512, 97), 'Đức Nghiêm Trí', font=phong(30, 'Bold'), fill=(246, 233, 204, 255), anchor='ms')
d.text((512, 116), 'Sức khỏe Tỉnh thức Việt', font=phong(16, 'SemiBold'), fill=(228, 216, 188, 255), anchor='ms')
im.convert('RGB').save(ra)
