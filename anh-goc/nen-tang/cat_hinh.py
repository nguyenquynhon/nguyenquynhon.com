"""Cắt phần tranh (không chữ) từ sơ đồ cây "Một gốc · Bảy nhánh" Thầy gửi 25/12/2026 cho trang Nền tảng chuyên môn.
Chạy: python3 -I anh-goc/nen-tang/cat_hinh.py  (cần pillow, numpy, opencv-python-headless)"""
import pathlib
import cv2
import numpy as np
from PIL import Image, ImageFilter

D = pathlib.Path(__file__).resolve().parent
RA = D.parents[1] / 'site/assets/img/nen-tang'
im = Image.open(D / 'so-do-cay-goc-thay-gui.png').convert('RGB')
O = {'yoga-ayurveda': (26, 588, 206, 769), 'dong-ung-dien-chan': (536, 589, 698, 769), 'khi-cong': (26, 800, 214, 966), 'thien-hoi-tho': (536, 801, 712, 966),
     'kinesiology': (26, 997, 206, 1151), 'y-hoc-tu-nhien': (536, 996, 712, 1151), 'nang-luong-tam-linh': (92, 1184, 326, 1311)}
for ten, o in O.items():
    c = np.array(im.crop(o))
    h, w = c.shape[:2]
    r = 62 if ten == 'nang-luong-tam-linh' else 54  # góc bo và viền vàng ở mép trái: vá bằng màu cảnh bên cạnh
    yy, xx = np.mgrid[:h, :w]
    goc = (xx < r) & (((yy < r) & (np.hypot(xx - r, yy - r) > r - 3)) | ((yy > h - r) & (np.hypot(xx - r, yy - (h - r)) > r - 3)))
    c = cv2.inpaint(c, goc.astype(np.uint8), 5, cv2.INPAINT_TELEA)
    Image.fromarray(c).save(RA / f'{ten}.webp', quality=90, method=6)

# Gốc: tách sách, cối thuốc, lá, táo đỏ khỏi thẻ để tranh nhô ra ngoài khung như bản thiết kế
x0, y0, x1, y1 = 14, 264, 356, 500
a = np.array(im.crop((x0, y0, x1, y1)))[:, :, ::-1].copy()
m = np.full(a.shape[:2], cv2.GC_PR_BGD, np.uint8)
dg = lambda *p: np.array([[x - x0, y - y0] for x, y in p], np.int32)
cv2.fillPoly(m, [dg((22, 372), (56, 344), (100, 312), (150, 306), (186, 316), (196, 276), (222, 268), (242, 282), (236, 336), (262, 318), (298, 350), (324, 374), (350, 404),
                    (344, 472), (290, 496), (160, 498), (118, 482), (22, 458))], cv2.GC_PR_FGD)
ngoai = np.ones_like(m)
cv2.fillPoly(ngoai, [dg((18, 368), (54, 338), (100, 306), (150, 300), (184, 308), (192, 272), (222, 264), (246, 280), (244, 326), (266, 314), (302, 344), (328, 370), (355, 402),
                        (350, 478), (294, 499), (150, 499), (112, 486), (18, 462))], 0)
m[ngoai == 1] = cv2.GC_BGD
for p in (dg((34, 384), (60, 374), (150, 392), (150, 460), (120, 470), (32, 446)), dg((134, 350), (234, 350), (232, 420), (150, 420)), dg((206, 288), (226, 280), (212, 350), (188, 352)),
          dg((136, 452), (200, 440), (290, 450), (280, 484), (150, 488)), dg((204, 412), (276, 412), (268, 434), (212, 434))):
    cv2.fillPoly(m, [p], cv2.GC_FGD)
cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
mat = ((m == 1) | (m == 3)).astype(np.uint8)
n, nh, st, _ = cv2.connectedComponentsWithStats(mat)
mat = (nh == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
mat = cv2.morphologyEx(mat, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
al = Image.fromarray(mat).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
r = im.crop((x0, y0, x1, y1)).convert('RGBA')
r.putalpha(al)
r.crop(r.getbbox()).save(RA / 'y-hoc-co-truyen.webp', quality=92, method=6)
print(r.getbbox())
