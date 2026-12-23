"""Mẫu chứng nhận HLV Yoga trị liệu 100H (Thầy gửi 23/12/2026): cắt tờ lớn bên trái, che tên và số của học viên.
Bản gốc có tên học viên nên KHÔNG đưa lên kho. Chạy: python3 anh-goc/hoc-vien/che_ten_chung_nhan.py <ảnh gốc> [phông]"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.int16)
rng = np.random.default_rng(1)
# tờ giấy nghiêng khoảng 3 độ: dịch mỗi cột theo độ nghiêng rồi nội suy từ dòng nền sát trên xuống dòng nền sát dưới
for x0, x1, y0, cao in [(258, 570, 416, 54)]:
    for x in range(x0, x1):
        y = round(y0 - (x - x0) * 0.05)
        tren, duoi = np.median(im[y - 3:y, max(0, x - 6):x + 7], (0, 1)), np.median(im[y + cao:y + cao + 3, max(0, x - 6):x + 7], (0, 1))
        t = np.linspace(0, 1, cao)[:, None]
        im[y:y + cao, x] = tren * (1 - t) + duoi * t + rng.normal(0, 1.5, (cao, 1))
# số chứng nhận: chép mảng nền trống ngay bên phải sang
for x in range(268, 370):
    y = round(894 - (x - 268) * 0.06)
    im[y:y + 23, x] = im[y - 6:y + 17, x + 102 if x + 102 < 438 else 437]
g = Image.fromarray(im.clip(0, 255).astype(np.uint8)).convert('RGBA')
S = 4
o = Image.new('RGBA', (320 * S, 60 * S))
ImageDraw.Draw(o).text((160 * S, 30 * S), 'Họ tên học viên', font=ImageFont.truetype(sys.argv[2] if len(sys.argv) > 2 else '/tmp/font/ns.ttf', 29 * S), fill='#D9A94A', anchor='mm')
o = o.rotate(2, Image.BICUBIC).resize((320, 60), Image.LANCZOS)
g.alpha_composite(o, (414 - 160, 432 - 30))
g = g.convert('RGB').crop((20, 70, 805, 1000))
g.save('site/assets/img/hoc-vien/chung-nhan-yoga-tri-lieu.jpg', quality=88, progressive=True)
g.save('site/assets/img/hoc-vien/chung-nhan-yoga-tri-lieu.webp', quality=86, method=6)
print(g.size)
