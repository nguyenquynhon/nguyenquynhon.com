"""Tách bìa buổi sáng từ tranh Thầy Nhơn gửi 31/12/2026: python3 anh-goc/chin-dong-tac/tach_bia_sang.py (cần opencv)
Xóa chữ, logo, ô chữ in sẵn; chữ viết bằng HTML. Ra bia-sang.webp (máy tính), bia-sang-dt.webp (điện thoại), ngoi-yen.webp (thẻ khép lại)."""
import pathlib
import cv2
import numpy as np
G = pathlib.Path(__file__).parent
RA = G.parents[1] / 'site/assets/img/chin-dong-tac'
b = cv2.imread(str(G / 'buoi-sang-goc-thay-gui.png'))[:440, :, :3]
H, W = b.shape[:2]
# mỗi hàng: vùng chữ từ TRAI[y] tới PHAI[y] được thay bằng màu trời, đồi nối êm từ hai bên
y = np.arange(H)
TRAI = np.where(y < 184, 52, np.where(y < 354, 246, 188))
PHAI = np.where(y < 224, 786, np.where(y < 354, 770, 1022))
mo = cv2.GaussianBlur(b, (0, 0), 9).astype(np.float32)
nen = b.astype(np.float32).copy()
for i in range(H):
    l, r = TRAI[i], PHAI[i]
    t = np.linspace(0, 1, r - l)[:, None]
    t = t * t * (3 - 2 * t)
    nen[i, l:r] = mo[i, max(l - 8, 0)] * (1 - t) + mo[i, min(r + 8, W - 1)] * t
nen = cv2.GaussianBlur(nen, (0, 0), 16)
m = np.zeros((H, W), np.float32)
for i in range(16, H):
    m[i, TRAI[i]:PHAI[i]] = 1
m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 6)[..., None]
b = (b * (1 - m) + nen * m).clip(0, 255).astype(np.uint8)


def ghi(ten, a, co):
    a = cv2.resize(a, None, fx=co, fy=co, interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(str(RA / ten), a, [cv2.IMWRITE_WEBP_QUALITY, 86])


ghi('bia-sang.webp', b, 1.5)
ghi('bia-sang-dt.webp', b[:, 735:], 1.9)
ghi('ngoi-yen.webp', b[14:364, 770:1199], 1.2)
