"""Khối Lời mở trang chủ dựng lại bằng HTML (Thầy 11/12/2026: được chuyển hóa tranh thành trang đẹp hơn).
Cắt các mảnh từ tranh Lời mở (bản chưa sửa tiêu đề): chân dung, 3 ảnh tròn, cảnh bình minh.
Dùng: python3 -I anh-goc/bia/cat_loi_mo.py anh-goc/bia/hieu-minh-da-sua.png site/assets/img/loi-mo"""
import sys
from PIL import Image
vao, ra = sys.argv[1:3]
im = Image.open(vao).convert('RGB')
MANH = {
    'chan-dung': (8, 135, 292, 575),
    'hieu-minh': (234 - 112, 640 - 120, 234 + 112, 640 + 104),
    'cham-soc': (594 - 112, 632 - 120, 594 + 112, 632 + 104),
    'tinh-thuc': (950 - 112, 640 - 120, 950 + 112, 640 + 104),
    'binh-minh': (930, 0, 1199, 240),
}
for ten, hop in MANH.items():
    m = im.crop(hop)
    if ten != 'chan-dung' and ten != 'binh-minh':
        m = m.resize((360, 360), Image.LANCZOS)
    elif ten == 'chan-dung':
        m = m.resize((m.width * 2, m.height * 2), Image.LANCZOS)
    m.save(f'{ra}/{ten}.webp', quality=84, method=6)
    m.save(f'{ra}/{ten}.jpg', quality=84, optimize=True, progressive=True)
    print(ten, m.size)
