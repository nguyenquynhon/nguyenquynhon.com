"""Ảnh trang Bản đồ năng lượng nhân sinh (12/12/2026): ban-hoc-02 trong kho ảnh Thầy gửi, không mặt người.
Chạy từ gốc repo: python3 -I anh-goc/ban-do-nlns/xuat.py"""
from PIL import Image
import pathlib
RA = pathlib.Path('site/assets/img/ban-do-nlns'); RA.mkdir(parents=True, exist_ok=True)
a = Image.open('anh-goc/kho-anh/cat/ban-hoc-02.jpg').convert('RGB')
w, h = a.size
nh = min(h, int(w * 3 / 4)); nw = int(nh * 4 / 3)
a = a.crop(((w - nw) // 2, (h - nh) // 2, (w - nw) // 2 + nw, (h - nh) // 2 + nh))
a.resize((480, 360), Image.LANCZOS).save(RA / 'bia-480.webp', quality=80)
b = a.resize((min(nw, 960), min(nw, 960) * 3 // 4), Image.LANCZOS)
b.save(RA / 'bia-960.webp', quality=82)
b.save(RA / 'bia-720.jpg', quality=84, optimize=True)
