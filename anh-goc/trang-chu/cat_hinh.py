"""Cắt hình cho bức tranh trang chủ (25/12/2026) → site/assets/img/trang-chu/.
Chạy ở gốc kho: python3 anh-goc/trang-chu/cat_hinh.py
Thầy gửi hình mới thì đổi đường dẫn và khung cắt (trái, trên, phải, dưới; tính theo phần của ảnh) rồi chạy lại."""
from pathlib import Path
from PIL import Image, ImageOps

I = Path('site/assets/img')
RA = I / 'trang-chu'
RA.mkdir(exist_ok=True)
TRON = {  # tên: (ảnh nguồn, khung cắt, cạnh ảnh ra)
    'thay-nhon': (I / 'thay-nhon-bia-dt-1080.jpg', (.44, .29, .98, .72), 560),
    'triet-ly': (I / 'loi-mo/nyd-thien.jpg', (0, 0, 1, 1), 320),
    'cong-viec': (I / 'tru-cot/yhct.jpg', (.32, 0, .95, 1), 320),
    'dao-tao': (I / 'lop-thuc-hanh.jpg', (.0, .0, .68, 1), 320),
    'dau-chan': (I / 'nt/khu-khong-gian-480.jpg', (0, .2, 1, 1), 320),
    'san-pham': (I / 'cong-kg/sach-san-pham.jpg', (.1, .1, 1, 1), 320),
    'nhat-ky': (I / 'cong-kg/nhat-ky-ht.jpg', (.1, .25, .95, 1), 320),
}


def mo(p):
    return Image.open(p if p.exists() else p.with_suffix('.webp')).convert('RGB')


def luu(a, ten):
    a.save(RA / f'{ten}.webp', quality=84, method=6)
    a.save(RA / f'{ten}.jpg', quality=84, progressive=True)


for ten, (p, (x0, y0, x1, y1), c) in TRON.items():
    a = mo(p)
    w, h = a.size
    luu(ImageOps.fit(a.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), (c, c), Image.LANCZOS), ten)

# Nền: núi rừng trong sương, lấy phần không có người của ảnh bìa Thầy gửi
a = mo(I / 'thay-nhon-bia-mt-1912.jpg')
w, h = a.size
luu(a.crop((0, int(.05 * h), int(.58 * w), h)), 'nen-nui')
