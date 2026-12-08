"""Poster Lớp Yoga Phục Hồi cộng đồng (Thầy gửi 08/12/2026): đổi logo vòng chấm cũ sang logo Hơi thở tỉnh thức
(hoa hướng dương), viết lại cả hai dòng tên ("Đức Nghiêm Trí" +  "Sức khỏe Tỉnh thức Việt" (bản gốc ghi "Tinh"), sửa "(theo lịch dố định" → "(theo lịch cố định)".
Dùng: python3 -I sua_poster_yoga_phuc_hoi.py vao.png ra.png logo.(png|webp) serif.ttf serif-dam.ttf sans.ttf"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, logo, serif, dam, sans = sys.argv[1:7]
im = Image.open(vao).convert('RGB')
a = np.array(im).astype(float)

def xoa(x0, y0, x1, y1):
    L = a[y0:y1, x0 - 3:x0].mean(1); R = a[y0:y1, x1:x1 + 3].mean(1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
    T = a[y0 - 2, x0:x1]; B = a[y1 + 1, x0:x1]
    s = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = 0.5 * a[y0:y1, x0:x1] + 0.5 * (T[None] * (1 - s) + B[None] * s)

VUNG = {'logo': (498, 26, 596, 121), 'ten': (606, 36, 872, 112), 'lich': (194, 1073, 378, 1100)}
for v in VUNG.values():
    xoa(*v)
im = Image.fromarray(a.clip(0, 255).astype('uint8'))
mem = im.filter(ImageFilter.GaussianBlur(2))
for v in VUNG.values():
    im.paste(mem.crop(v), v[:2])
im = im.convert('RGBA')
hoa = Image.open(logo).convert('RGBA')
im.alpha_composite(hoa.resize((92, 92), Image.LANCZOS), (501, 27))
d = ImageDraw.Draw(im)
def vua(s, font, rong):
    for co in range(40, 6, -1):
        if ImageFont.truetype(font, co).getlength(s) <= rong:
            return co
t = 'Đức Nghiêm Trí'
d.text((614, 74), t, font=ImageFont.truetype(dam, vua(t, dam, 246)), fill=(22, 44, 18, 255), anchor='ls')
s = 'Sức khỏe Tỉnh thức Việt'
d.text((621, 104), s, font=ImageFont.truetype(serif, vua(s, serif, 240)), fill=(30, 36, 24, 255), anchor='ls')
d.text((197, 1092), '(theo lịch cố định)', font=ImageFont.truetype(sans, 20), fill=(30, 30, 26, 255), anchor='ls')
im.convert('RGB').save(ra)
