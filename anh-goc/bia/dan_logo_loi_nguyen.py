"""Tranh Lời Nguyện: sau khi xóa 2 logo sen cũ (xoa_vung.py), đặt logo Hơi thở tỉnh thức (hoa hướng dương).
Dùng: dan_logo_loi_nguyen.py vao.png ra.png logo.png"""
import sys
from PIL import Image
vao, ra, logo = sys.argv[1:4]
im = Image.open(vao).convert('RGBA')
goc = Image.open(logo).convert('RGBA')
for (cx, cy), r in [((543, 72), 34), ((545, 967), 26)]:
    im.alpha_composite(goc.resize((2 * r, 2 * r), Image.LANCZOS), (cx - r, cy - r))
im.convert('RGB').save(ra)
