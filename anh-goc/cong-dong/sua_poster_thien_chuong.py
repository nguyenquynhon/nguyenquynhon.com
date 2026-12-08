"""Poster Workshop Thiền Chuông Cộng Đồng (Thầy gửi 08/12/2026): đổi logo vòng chấm cũ của Đức Nghiêm Trí sang
logo Hơi thở tỉnh thức (hoa hướng dương), viết lại "Đức Nghiêm Trí" + "Sức khỏe Tỉnh thức Việt" (gốc ghi "Tình").
Giữ nguyên logo CLB Yoga Trị liệu Quảng Ngãi và Greenlife (đối tác).
Dùng: python3 -I sua_poster_thien_chuong.py vao.png ra.png logo.(png|webp) serif-dam.ttf serif-nghieng.ttf"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, logo, dam, nghieng = sys.argv[1:6]
im = Image.open(vao).convert('RGB')
a = np.array(im).astype(float)

def xoa(x0, y0, x1, y1):
    L = a[y0:y1, x0 - 3:x0].mean(1); R = a[y0:y1, x1:x1 + 3].mean(1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
    T = a[y0 - 2, x0:x1]; B = a[y1 + 1, x0:x1]
    s = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = 0.5 * a[y0:y1, x0:x1] + 0.5 * (T[None] * (1 - s) + B[None] * s)

VUNG = {'logo': (158, 12, 234, 86), 'ten': (240, 20, 440, 76)}
for v in VUNG.values():
    xoa(*v)
im = Image.fromarray(a.clip(0, 255).astype('uint8'))
mem = im.filter(ImageFilter.GaussianBlur(2))
for v in VUNG.values():
    im.paste(mem.crop(v), v[:2])
im = im.convert('RGBA')
hoa = Image.open(logo).convert('RGBA')
im.alpha_composite(hoa.resize((74, 74), Image.LANCZOS), (160, 12))
d = ImageDraw.Draw(im)
def vua(s, font, rong):
    for co in range(40, 6, -1):
        if ImageFont.truetype(font, co).getlength(s) <= rong:
            return co
t = 'Đức Nghiêm Trí'
d.text((245, 46), t, font=ImageFont.truetype(dam, vua(t, dam, 190)), fill=(22, 40, 18, 255), anchor='ls')
s = 'Sức khỏe Tỉnh thức Việt'
d.text((245, 67), s, font=ImageFont.truetype(nghieng, vua(s, nghieng, 190)), fill=(26, 30, 22, 255), anchor='ls')
im.convert('RGB').save(ra)
