"""Dán hoa hướng dương lên bìa sách và cốc trong tranh Thành viên (sau khi đã xóa logo sen cũ). Dùng: dan_logo_thanh_vien.py <vào> <ra>"""
import sys
from PIL import Image
src, dst = sys.argv[1:3]
im = Image.open(src).convert('RGBA')
hoa = Image.open('logo/hoi-tho-tinh-thuc/hoi-tho-tinh-thuc-512.png').convert('RGBA')
for (cx, cy, s, a) in [(977, 1117, 36, .85), (1109, 1094, 48, .85)]:
    h = hoa.resize((s, s), Image.LANCZOS)
    h.putalpha(h.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(h, (cx - s // 2, cy - s // 2))
im.convert('RGB').save(dst)
