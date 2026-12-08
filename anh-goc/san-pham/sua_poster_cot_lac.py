"""Poster Cốt Lạc Dưỡng Sinh (Thầy gửi 08/12/2026): đổi logo vòng chấm cũ sang logo Hơi thở tỉnh thức
(hoa hướng dương), viết lại "Sức khỏe Tỉnh thức Việt" (bản gốc ghi "Tình"/"Tinh"), sửa "nhức môi" → "nhức mỏi".
Ô công dụng đầu tiên: nhan1 (2 dòng) thay "Giảm đau / nhức, môi".
Dùng: python3 -I sua_poster_cot_lac.py vao.png ra.png logo.png BVP-500.ttf BVP-600.ttf "dòng 1|dòng 2" """
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, logo, f5, f6, nhan1 = sys.argv[1:7]
im = Image.open(vao).convert('RGB')
a = np.array(im).astype(float)

def xoa(x0, y0, x1, y1):
    """Lấp vùng bằng nội suy tuyến tính từng hàng giữa cột trái và cột phải (nền gradient mềm)."""
    L = a[y0:y1, x0 - 3:x0].mean(1)
    R = a[y0:y1, x1:x1 + 3].mean(1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
    # trộn dọc với hàng trên/dưới cho mềm
    T = a[y0 - 2, x0:x1]; B = a[y1 + 1, x0:x1]
    s = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = 0.5 * a[y0:y1, x0:x1] + 0.5 * (T[None] * (1 - s) + B[None] * s)

VUNG = {'logo_tren': (982, 23, 1072, 111), 'phu_tren': (1114, 80, 1344, 106),
        'logo_chai': (463, 406, 508, 455), 'phu_chai': (526, 433, 644, 451),
        'nhan1': (782, 664, 906, 724), 'cach_dung2': (800, 866, 1040, 896)}
for v in VUNG.values():
    xoa(*v)
im = Image.fromarray(a.clip(0, 255).astype('uint8'))
# làm mịn nhẹ chỉ trong vùng đã xóa
mem = im.filter(ImageFilter.GaussianBlur(2))
for v in VUNG.values():
    im.paste(mem.crop(v), v[:2])
im = im.convert('RGBA')
hoa = Image.open(logo).convert('RGBA')
im.alpha_composite(hoa.resize((86, 86), Image.LANCZOS), (984, 24))
im.alpha_composite(hoa.resize((44, 44), Image.LANCZOS), (463, 409))
d = ImageDraw.Draw(im)
XANH = (38, 64, 30, 255)
def chu(xy, s, font, co, anchor='ls', fill=XANH):
    d.text(xy, s, font=ImageFont.truetype(font, co), fill=fill, anchor=anchor)
def vua(s, font, rong):
    for co in range(40, 6, -1):
        if ImageFont.truetype(font, co).getlength(s) <= rong:
            return co
co = vua('Sức khỏe Tỉnh thức Việt', f5, 222); chu((1118, 98), 'Sức khỏe Tỉnh thức Việt', f5, co)
co = vua('Sức khỏe Tỉnh thức Việt', f5, 110); chu((530, 446), 'Sức khỏe Tỉnh thức Việt', f5, co, fill=(30, 30, 24, 255))
d1, d2 = nhan1.split('|')
chu((844, 690), d1, f5, 25, anchor='ms'); chu((844, 717), d2, f5, 25, anchor='ms')
chu((804, 887), 'bị nhức mỏi, ngày 2 – 3 lần.', f5, 18, fill=(40, 40, 30, 255))
im.convert('RGB').save(ra)
