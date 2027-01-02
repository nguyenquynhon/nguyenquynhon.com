"""Màn mở đầu app Sức khỏe tự thân (hình Thầy Nhơn gửi 02/01/2027): tách cảnh nền, logo, chữ viết tay, ba hình thẻ.
Chữ, nút, biểu tượng nhỏ là HTML (app-thu/app.js, chao). Chạy: python3 -I anh-goc/app/mo-dau/tach.py"""
from pathlib import Path
import cv2, numpy as np
from PIL import Image
D = Path(__file__).parent; RA = D.parents[2] / 'site/assets/img/app/mo-dau'; RA.mkdir(exist_ok=True)
g = np.asarray(Image.open(D / 'goc-thay-gui.png').convert('RGB')).astype(np.float32); H, W = g.shape[:2]
m = np.zeros((H, W), np.uint8)
for x0, y0, x1, y1 in ((380, 28, 684, 250), (268, 252, 772, 322), (170, 322, 866, 356), (158, 380, 884, 486), (145, 494, 902, 876), (160, 888, 858, 1030), (174, 1030, 858, 1122), (225, 1142, 740, 1242), (738, 1142, 786, 1230), (205, 1396, 822, 1492)):
    m[y0:y1, x0:x1] = 1
cv2.fillPoly(m, [np.array([(376, 20), (476, 20), (440, 34), (416, 52), (398, 74), (385, 98), (376, 120)])], 0)  # chùm lá sát vành logo: giữ nguyên đầu lá, không để vùng xóa chữ cắt ngang

def lap(img, mask):  # làm phẳng vùng có chữ: nội suy mượt từ viền vào, từ cỡ nhỏ lên cỡ lớn
    h, w = mask.shape
    if min(h, w) > 24:
        k = 1 - mask; s = (w // 2, h // 2); kk = cv2.resize(k.astype(np.float32), s, interpolation=cv2.INTER_AREA)
        c = cv2.resize(img * k[..., None], s, interpolation=cv2.INTER_AREA) / np.maximum(kk, 1e-3)[..., None]
        u = cv2.resize(lap(c, (kk < .5).astype(np.uint8)), (w, h), interpolation=cv2.INTER_LINEAR)
    else:
        u = np.broadcast_to(img[mask == 0].mean(0), img.shape).copy()
    u = np.where(mask[..., None] > 0, u, img).astype(np.float32)
    for _ in range(40):
        u = np.where(mask[..., None] > 0, cv2.blur(u, (3, 3)), img)
    return u.astype(np.float32)
# chữ "Bền vững" sát mép đá: lúc nội suy thay mép đá bằng màu nền tối để đá không hắt sáng lên, xong trả đá về
cv2.fillPoly(m, [np.array([(736, 1228), (784, 1228), (784, 1232), (776, 1235), (756, 1241), (736, 1242)])], 1)
g2 = g.copy(); v = np.zeros_like(m); v[1222:1300, 680:810] = 1; v = (v > 0) & (m == 0); g2[v] = np.median(g[1150:1200, 690:736].reshape(-1, 3), axis=0)
nen = lap(g2, m); nen[v] = g[v]
nen += np.random.default_rng(1).normal(0, 1.2, (H, W, 1)) * m[..., None]
# điện thoại hẹp hơn hình gốc: kéo hai bên vào, hòa nhau ở dải giữa (chỗ vốn là sương và nền trơn)
# Phía trên dải hòa nằm lệch sang phải để chùm lá còn nguyên, không bị mờ nửa chừng
em = lambda z: z * z * (3 - 2 * z)
N, T = 730, 220; bo = W - N; lech = 190 * (1 - em(np.clip((np.arange(H) - 100) / 170, 0, 1)))
a = em(np.clip((np.arange(N)[None, :] - (N - T) / 2 - lech[:, None]) / T, 0, 1))[..., None]
hep = nen[:, :N] * (1 - a) + nen[:, bo:] * a
Image.fromarray(hep.clip(0, 255).astype(np.uint8)).save(RA / 'nen.webp', quality=80, method=6)

def tach(ten, x0, y0, x1, y1, lo, hi, rong):
    c, b = g[y0:y1, x0:x1], nen[y0:y1, x0:x1]; d = np.abs(c - b).max(2)
    al = np.clip((d - lo) / (hi - lo), 0, 1)[..., None]; mau = np.where(al > .02, (c - (1 - al) * b) / np.maximum(al, .02), c).clip(0, 255)
    o = Image.fromarray(np.dstack([mau, al * 255]).astype(np.uint8)); o.thumbnail((rong, 999), Image.LANCZOS); o.save(RA / f'{ten}.webp', quality=90, method=6)
tach('logo', 380, 28, 682, 248, 16, 64, 304)
tach('chu-tay', 160, 382, 882, 484, 14, 90, 722)
for t, (x0, y0, x1, y1) in {'ban-do': (170, 511, 294, 610), 'thuc-hanh': (166, 639, 296, 736), 'nhat-ky': (166, 764, 297, 860)}.items():
    Image.fromarray(g[y0:y1, x0:x1].astype(np.uint8)).save(RA / f'{t}.webp', quality=90, method=6)
