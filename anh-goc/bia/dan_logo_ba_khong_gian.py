"""Dán hoa hướng dương lên sổ và cốc trong tranh Ba Không Gian Thực Hành (sau khi đã xóa hình sen cũ). Dùng: dan_logo_ba_khong_gian.py <vào> <ra>"""
import sys
from PIL import Image
src, dst = sys.argv[1:3]
im = Image.open(src).convert('RGBA')
hoa = Image.open('logo/hoi-tho-tinh-thuc/hoi-tho-tinh-thuc-512.png').convert('RGBA')
for (cx, cy, s, a) in [(227, 826, 36, .85), (330, 789, 28, .8)]:
    h = hoa.resize((s, s), Image.LANCZOS)
    h.putalpha(h.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(h, (cx - s // 2, cy - s // 2))
im.convert('RGB').save(dst)
