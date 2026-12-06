"""Dán logo hoa hướng dương (Hơi thở tỉnh thức) lên màn hình laptop và cốc trong tranh Học trực tuyến (sau khi đã xóa logo sen cũ).
Dùng: python3 -I anh-goc/bia/dan_logo_hoc_online.py <ảnh đã xóa> <ảnh ra>"""
import sys
from PIL import Image
src, dst = sys.argv[1:3]
im = Image.open(src).convert('RGBA')
hoa = Image.open('logo/hoi-tho-tinh-thuc/hoi-tho-tinh-thuc-512.png').convert('RGBA')
for (cx, cy, s, a) in [(188, 900, 92, .92), (947, 1077, 56, .8)]:
    h = hoa.resize((s, s), Image.LANCZOS)
    al = h.getchannel('A').point(lambda v: int(v * a))
    h.putalpha(al)
    im.alpha_composite(h, (cx - s // 2, cy - s // 2))
im.convert('RGB').save(dst)
