"""Cắt hình trang chủ (25/12/2026) → site/assets/img/trang-chu/.
Chạy ở gốc kho: python3 anh-goc/trang-chu/cat_hinh.py
Thầy gửi hình mới thì đổi đường dẫn và khung cắt (trái, trên, phải, dưới; tính theo phần của ảnh) rồi chạy lại."""
from pathlib import Path
from PIL import Image, ImageOps

I = Path('site/assets/img')
RA = I / 'trang-chu'
RA.mkdir(exist_ok=True)
HINH = {  # tên: (ảnh nguồn, khung cắt, cỡ ảnh ra)
    'o-cong-viec': (I / 'tru-cot/yhct.jpg', (.1, 0, 1, 1), (576, 384)),
    'o-khoa-hoc': (I / 'cham-soc-vai.jpg', (0, 0, 1, 1), (720, 480)),
    'o-dau-chan': (I / 'cong-dong/nui-ba-den-2026-12-hoang-hon.webp', (.36, .34, .95, .86), (720, 480)),
    'o-thay-nhon': (I / 'nguyen-quy-nhon-duc-nghiem-tri-1080.jpg', (0, .1, 1, .7), (720, 540)),
    'o-san-pham': (I / 'cot-lac-duong-sinh.jpg', (0, .12, .5, 1), (640, 480)),
}
for ten, (p, (x0, y0, x1, y1), c) in HINH.items():
    a = Image.open(p if p.exists() else p.with_suffix('.webp')).convert('RGB')
    w, h = a.size
    a = ImageOps.fit(a.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), c, Image.LANCZOS)
    a.save(RA / f'{ten}.webp', quality=82, method=6)
    a.save(RA / f'{ten}.jpg', quality=82, progressive=True)
