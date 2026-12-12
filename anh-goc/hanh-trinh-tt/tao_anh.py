"""Ảnh 7 bài Hành trình tỉnh thức (12/12/2026): cắt từ kho ảnh Thầy gửi (không mặt người).
Chạy: python3 -I anh-goc/hanh-trinh-tt/tao_anh.py <thư mục kho-anh> <site/assets/img/hanh-trinh-tt>
Ra: bai-N-480.webp, bai-N-720.webp, bai-N-720.jpg (tỉ lệ 3:2)."""
import sys, pathlib
from PIL import Image
KHO, RA = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
RA.mkdir(parents=True, exist_ok=True)
DS = ['cat/cong-tre-03.jpg', 'cat/san-tap-03.jpg', 'cat/cong-tre-07.jpg', 'cat/ban-hoc-01.jpg',
      'cat/thao-duoc-03.jpg', 'cat/san-tap-06.jpg', 'cat/ban-hoc-05.jpg']


def cat32(im):
    w, h = im.size
    if w / h > 1.5:
        nw = int(h * 1.5); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = int(w / 1.5); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))


for i, f in enumerate(DS, 1):
    im = cat32(Image.open(KHO / f).convert('RGB'))
    for w in (480, 720):
        t = im.resize((w, int(w / 1.5)), Image.LANCZOS)
        t.save(RA / f'bai-{i}-{w}.webp', quality=80)
        if w == 720:
            t.save(RA / f'bai-{i}-720.jpg', quality=82, optimize=True)
print('xong', len(DS))
