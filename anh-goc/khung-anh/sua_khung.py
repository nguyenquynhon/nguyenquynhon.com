"""Sửa hai khung theo lời Thầy Nhơn 02/01/2027: KH-03 "Phục hồi chức năng" → "Phục hồi vận động"; KH-05 nền, viền xanh lá → vàng trầm
(lá bồ đề, lá sen, dòng chữ đầu khung giữ màu). Chạy: python3 sua_khung.py <thư mục hình gốc> → thêm tệp …-sua.png cạnh bản gốc."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
d = sys.argv[1]; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phong/Faustina.ttf')
# KH-03
a = np.array(Image.open(d + '/KH-03-yoga-tri-lieu.png').convert('RGB')).astype(float)
x1, x2, y1, y2 = 464, 692, 1088, 1136
t = np.linspace(0, 1, y2 - y1)[:, None, None]
a[y1:y2, x1:x2] = a[y1 - 4:y1, x1:x2].mean(0) * (1 - t) + a[y2:y2 + 4, x1:x2].mean(0) * t + np.random.default_rng(3).normal(0, 1.6, (y2 - y1, x2 - x1, 1))
im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); S = 4
f = ImageFont.truetype(P, 26 * S); f.set_variation_by_axes([720])
c = Image.new('L', (300 * S, 60 * S)); ImageDraw.Draw(c).text((10 * S, 40 * S), 'Phục hồi vận động', font=f, fill=255, anchor='ls')
c = c.resize((round(300 * .985), 60), Image.LANCZOS); o = (472 - 10, 1118 - 40)
bong = c.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: v * .5)
im.paste((2, 40, 34), (o[0] + 1, o[1] + 2), bong); im.paste((250, 249, 240), o, c); im.save(d + '/KH-03-yoga-tri-lieu-sua.png')
# KH-05
a = np.array(Image.open(d + '/KH-05-thien-phat-phap.png').convert('RGB')).astype(float); R, G, B = a[..., 0], a[..., 1], a[..., 2]
loi = (G - R > 18) & (B - R > 2) & (R < 90); loi[40:270, 150:1046] = False
lab, n = nd.label(loi); ct = np.bincount(lab.ravel()); ct[0] = 0; loi = np.isin(lab, np.where(ct > 6)[0])
quanh = nd.binary_dilation(loi, iterations=4) & ~loi
la = (G - R > 6) & (G - B > 32) | (R > G) & (R - B > 30) & (R < 150) & (np.arange(a.shape[0])[:, None] > 830) & (np.arange(a.shape[1])[None] < 340)
w = np.where(loi, 1, np.where(quanh & ~la, np.clip((232 - R) / 205, 0, 1), 0)); w = np.where(quanh & ~la & (R < 60), 1, w)
sang = np.where(loi | quanh, nd.gaussian_filter(np.where(loi, G, 0.), 3) / np.maximum(nd.gaussian_filter(loi.astype(float), 3), 1e-3), 71) / 71
sang = np.clip(np.where(loi, G / 71, sang), .55, 1.35)[..., None]
xanh = np.array([28, 71, 47]) * sang; vang = np.array([134, 90, 18]) * sang ** .55
vang[1204:1236, 572:684] = (74, 42, 8)  # chữ mã khung trên nền vàng sáng
a = np.where(loi[..., None], vang + (a - xanh) * .35, np.clip(a + w[..., None] * (vang - xanh), 0, 255)).clip(0, 255)
Image.fromarray(a.astype('uint8')).save(d + '/KH-05-thien-phat-phap-sua.png')
