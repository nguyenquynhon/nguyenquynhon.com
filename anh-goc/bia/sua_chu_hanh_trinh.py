"""Tranh Hành trình tỉnh thức (Pháp Lành) sau khi xóa logo sen cũ: đặt logo Hơi thở tỉnh thức,
viết lại "Đức Nghiêm Trí" và "Sức khỏe Tỉnh thức Việt" (bản gốc ghi sai dấu "Tinh").
Dùng: sua_chu_hanh_trinh.py vao.png ra.png font-chu.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
L = Image.open(logo).convert('RGBA').resize((72, 72), Image.LANCZOS)
im.alpha_composite(L, (512 - 36, 14))
d = ImageDraw.Draw(im)
XANH = (31, 84, 44, 255)
d.text((512, 104), 'Đức Nghiêm Trí', font=ImageFont.truetype(font, 21), fill=XANH, anchor='ms')
d.text((512, 123), 'Sức khỏe Tỉnh thức Việt', font=ImageFont.truetype(font, 11), fill=(60, 80, 52, 255), anchor='ms')
d.arc((440, 108, 584, 142), 25, 155, fill=(206, 160, 62, 255), width=2)
im.convert('RGB').save(ra)
