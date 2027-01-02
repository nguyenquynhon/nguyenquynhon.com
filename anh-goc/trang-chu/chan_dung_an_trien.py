"""Chân dung cổng chào (Thầy Nhơn dặn 02/01/2027, 17:30): bỏ hai hàng chữ Hán và con dấu nhỏ ở nền,
thay bằng ấn triện của Thầy trong vòng mực tròn và dòng chữ Nguyễn Quý Nhơn. CHỈ sửa nền bên phải, không đụng khuôn mặt và người.
Cần opencv-python-headless. Chạy: python3 anh-goc/trang-chu/chan_dung_an_trien.py"""
import pathlib
import cv2, numpy as np
from PIL import Image
G = pathlib.Path(__file__).resolve().parent; GOC = G.parents[1]; RA = GOC / 'site/assets/img/trang-chu'
goc = np.asarray(Image.open(G / 'chan-dung-khung-tron-goc-thay-gui.jpg').convert('RGB'))
v = (1070, 395, 1192, 790)                                   # vùng có chữ Hán, con dấu
o = goc[v[1]:v[3], v[0]:v[2]].astype(np.int16)
nen = cv2.medianBlur(goc, 75)[v[1]:v[3], v[0]:v[2]].astype(np.int16)
nho = (np.abs(o - nen).max(2) > 14).astype('uint8')
mat = np.zeros(goc.shape[:2], 'uint8'); mat[v[1]:v[3], v[0]:v[2]] = cv2.dilate(nho, np.ones((9, 9), 'uint8'))
yy, xx = np.mgrid[:goc.shape[0], :goc.shape[1]]; mat[(xx - 627) ** 2 + (yy - 627) ** 2 > 578 ** 2] = 0   # chừa vành khung
va = cv2.inpaint(goc, mat, 9, cv2.INPAINT_TELEA)
mem = cv2.GaussianBlur(va, (0, 0), 5); hat = np.random.default_rng(1).normal(0, 1.6, goc.shape[:2])[..., None]
m = cv2.GaussianBlur(mat.astype(float), (0, 0), 3)[..., None]
im = Image.fromarray(np.clip(va * (1 - m) + (mem + hat) * m, 0, 255).astype('uint8')).convert('RGBA')
# ấn triện trong vòng mực; tên Nguyễn Quý Nhơn là chữ HTML ở biển nhỏ dưới khung (.cong__bien) cho nét trên điện thoại
an = Image.open(GOC / 'site/assets/an-tam-tai-nho-192.png').convert('RGBA').resize((190, 190), Image.LANCZOS)
im.alpha_composite(an, (915 - 95, 326 - 95))
im = im.convert('RGB').crop((40, 40, 1214, 1214))
for c in (480,):
    im.resize((c, c), Image.LANCZOS).save(RA / f'chan-dung-an-trien-{c}.webp', quality=90, method=6)
