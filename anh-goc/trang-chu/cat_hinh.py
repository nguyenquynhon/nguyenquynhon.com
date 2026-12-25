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
    'o-dau-chan': (I / 'cong-dong/nui-ba-den-2026-12-hoang-hon.webp', (.2, .22, 1, 1), (720, 480)),
    'thay-nhon-la-ai': (I / 'nguyen-quy-nhon-duc-nghiem-tri-1080.jpg', (0, .08, 1, .92), (900, 945)),
    'sp-ruou': (I / 'cot-lac-duong-sinh.jpg', (.02, .08, .44, .98), (360, 480)),
    'sp-duong-mia': (I / 'duong-mia-thao-duoc.jpg', (.25, .05, .8, 1), (360, 480)),
    'sp-atiso': (I / 'siro-atiso-do.jpg', (.02, .4, .9, .98), (360, 480)),
}
for ten, (p, (x0, y0, x1, y1), c) in HINH.items():
    a = Image.open(p if p.exists() else p.with_suffix('.webp')).convert('RGB')
    w, h = a.size
    a = ImageOps.fit(a.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), c, Image.LANCZOS)
    a.save(RA / f'{ten}.webp', quality=82, method=6)
    a.save(RA / f'{ten}.jpg', quality=82, progressive=True)
