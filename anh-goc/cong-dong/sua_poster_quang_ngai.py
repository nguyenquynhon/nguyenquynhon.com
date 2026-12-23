"""Poster lớp Xoa bóp ấn huyệt QUẢNG NGÃI (Thầy 23/12/2026: nội dung như K2 Đà Nẵng, khác địa điểm, khai giảng 01/2027).
Lấy poster K2 Thầy gửi, chỉ đổi 5 dòng chữ: huy hiệu, tháng, nơi thực hành, địa chỉ. Hình và phần còn lại giữ nguyên.
Chạy: python3 anh-goc/cong-dong/sua_poster_quang_ngai.py <thư mục phông: os.ttf, osm.ttf, ns.ttf>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/font'
im = np.asarray(Image.open('anh-goc/cong-dong/chieu-sinh-k2-xoa-bop-2027-goc-thay-gui.png').convert('RGB')).astype(np.int16)
rng = np.random.default_rng(1)
for x0, y0, x1, y1 in [(605, 80, 702, 164), (608, 195, 703, 222), (503, 952, 746, 980), (506, 1034, 781, 1062), (508, 1066, 768, 1120)]:
    trai, phai = im[y0:y1, x0 - 4:x0].mean(1), im[y0:y1, x1:x1 + 4].mean(1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    im[y0:y1, x0:x1] = trai[:, None] * (1 - t) + phai[:, None] * t + rng.normal(0, 1.2, (y1 - y0, x1 - x0, 1))
im = Image.fromarray(im.clip(0, 255).astype(np.uint8))
S = 4  # vẽ chữ to gấp 4 rồi thu lại cho mịn
lop = Image.new('RGBA', (im.width * S, im.height * S)); d = ImageDraw.Draw(lop)


def chu(x, y, t, phong, co, mau, neo='ls'):
    d.text((x * S, y * S), t, font=ImageFont.truetype(f'{P}/{phong}.ttf', int(co * S)), fill=mau, anchor=neo)


chu(654, 107, 'Lớp', 'ns', 24, '#FFFFFF', 'ms')
chu(652, 146, 'Quảng Ngãi', 'ns', 29, '#F8CB55', 'ms')
chu(655, 215, 'Tháng 01', 'os', 20.5, '#FFFFFF', 'ms')
chu(506, 971, 'Khai giảng: Tháng 01/2027', 'osm', 19.2, '#151515')
chu(510, 1053, 'Thực hành trực tiếp', 'osm', 19.2, '#151515')
chu(511, 1087, '5/5/3 Lê Lợi, P. Cẩm Thành', 'osm', 19.2, '#151515')
chu(511, 1112, 'Quảng Ngãi', 'osm', 19.2, '#151515')
im = im.convert('RGBA'); im.alpha_composite(lop.resize(im.size, Image.LANCZOS)); im = im.convert('RGB')
im.save('anh-goc/cong-dong/chieu-sinh-xoa-bop-quang-ngai-2027.png')
im.save('site/assets/img/hoc-vien/ktv-xoa-bop-quang-ngai.jpg', quality=86, progressive=True)
for f in ('hoc-vien/ktv-xoa-bop-quang-ngai', 'cong-dong/chieu-sinh-xoa-bop-quang-ngai-2027'):
    im.save(f'site/assets/img/{f}.webp', quality=86, method=6)
