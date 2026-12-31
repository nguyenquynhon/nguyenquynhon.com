"""Tách tranh "9 động tác trước khi ngủ" Thầy Nhơn gửi 31/12/2026: python3 anh-goc/chin-dong-tac/tach_hinh.py (cần opencv, pillow)
Ra site/assets/img/chin-dong-tac/: bia.webp (đầu tranh đã xóa chữ, chữ viết bằng HTML), bia-dt.webp (điện thoại), 1..9.webp, ngu.webp (người đang ngủ)."""
import pathlib
import cv2
import numpy as np
G = pathlib.Path(__file__).parent
RA = G.parents[1] / 'site/assets/img/chin-dong-tac'
t = cv2.imread(str(G / 'goc-thay-gui.png'))[:, :, :3]


def ghi(ten, a, co=1.0, q=84):
    if co != 1:
        a = cv2.resize(a, None, fx=co, fy=co, interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(str(RA / ten), a, [cv2.IMWRITE_WEBP_QUALITY, q])


# ---- bìa: xóa chữ và logo in sẵn ----
b = t[:462].copy()
m = np.zeros(b.shape[:2], np.uint8)
for x0, y0, x1, y1 in [(48, 28, 245, 192), (262, 18, 692, 104), (262, 80, 735, 284), (262, 108, 884, 200), (262, 196, 890, 284), (238, 294, 800, 357), (310, 364, 800, 438), (300, 436, 800, 462)]:
    m[y0:y1, x0:x1] = 255
nho = cv2.resize(b, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
mn = (cv2.resize(m, (nho.shape[1], nho.shape[0]), interpolation=cv2.INTER_NEAREST) > 0).astype(np.uint8) * 255
va = cv2.inpaint(nho, mn, 5, cv2.INPAINT_TELEA)
va = cv2.GaussianBlur(va, (0, 0), 7)
va = cv2.resize(va, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_CUBIC)
rong = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))).astype(np.float32) / 255, (0, 0), 3)[..., None]
b = (b * (1 - rong) + va * rong).clip(0, 255).astype(np.uint8)
# ô "Không dùng thuốc" nằm chồng lên tay áo: cho tay áo chìm dần vào bóng tối
o = np.zeros(b.shape[:2], np.uint8)
o[294:357, 796:914] = 255
b = cv2.inpaint(b, o, 7, cv2.INPAINT_TELEA)
yy, xx = np.mgrid[0:b.shape[0], 0:b.shape[1]].astype(np.float32)
toi = np.clip((945 - xx) / 75, 0, 1) * np.clip((xx - 560) / 160, 0, 1) * np.clip((yy - 190) / 60, 0, 1)
toi = (toi * toi * (3 - 2 * toi))[..., None]
b = (b * (1 - toi) + np.array([24, 42, 14], np.float32) * toi).clip(0, 255).astype(np.uint8)
ghi('bia.webp', b, 1.35)
ghi('bia-dt.webp', b[:, 735:], 1.8)
ghi('ngu.webp', b[180:455, 916:1190], 1.6)
# ---- chín động tác: phần người trong từng thẻ (x0, y0, x1, y1) ----
O = [(236, 472, 394, 650), (626, 472, 780, 650), (1004, 472, 1158, 650), (250, 674, 394, 848), (630, 672, 782, 848), (1024, 688, 1160, 848), (240, 874, 396, 1058), (614, 868, 784, 1058), (1012, 872, 1164, 1058)]
CHU = {2: [(0, 8, 26, 44)], 5: [(0, 86, 24, 112)], 6: [(0, 4, 20, 34)], 8: [(0, 8, 38, 72)], 9: [(0, 14, 24, 52), (0, 86, 20, 118)]}  # chữ còn sót bên trái
for i, (x0, y0, x1, y1) in enumerate(O, 1):
    a = t[y0:y1, x0:x1].copy()
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    for u0, v0, u1, v1 in CHU.get(i, []):
        m[v0:v1, u0:u1] = 255
    tron = np.zeros((h, w), np.uint8)  # góc thẻ bo tròn, viền vàng
    cv2.rectangle(tron, (-60, 0), (w - 32, h), 255, -1)
    cv2.rectangle(tron, (0, 30), (w, h - 30), 255, -1)
    cv2.circle(tron, (w - 32, 30), 27, 255, -1)
    cv2.circle(tron, (w - 32, h - 30), 27, 255, -1)
    m[tron == 0] = 255
    a = cv2.inpaint(a, m, 4, cv2.INPAINT_TELEA)
    ghi(f'{i}.webp', a[2:-2, :-3], 2.2, 82)
