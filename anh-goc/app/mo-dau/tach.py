"""Màn mở đầu app Sức khỏe tự thân (hình thứ hai Thầy Nhơn gửi 02/01/2027, nền xanh đậm): tách cảnh nền, logo, dải cọ, ba hình thẻ, biểu tượng app.
Chữ, nút, biểu tượng nhỏ là HTML (app-thu/app.js, chao). Hình thứ nhất: mo-dau-1-goc-thay-gui.png. Chạy: python3 -I anh-goc/app/mo-dau/tach.py"""
from pathlib import Path
import cv2, numpy as np
from PIL import Image
D = Path(__file__).parent; AP = D.parents[2] / 'site/assets/img/app'; RA = AP / 'mo-dau'; RA.mkdir(exist_ok=True)
g = np.asarray(Image.open(D / 'mo-dau-2-goc-thay-gui.png').convert('RGB')).astype(np.float32); H, W = g.shape[:2]
CX, CY, R = 509, 198, 166  # tâm và bán kính logo tròn
# chữ trên mặt đá: xóa sát nét chữ để giữ thớ đá
v = np.zeros((H, W), bool); v[1384:1492, 160:866] = True
sang = g.min(2) - cv2.GaussianBlur(g.min(2), (0, 0), 14)
chu = cv2.dilate(((sang > 14) & v).astype(np.uint8), np.ones((7, 7), np.uint8))
vang = np.zeros((H, W), np.uint8); vang[1448:1490, 786:842] = 1
da = cv2.inpaint(g.astype(np.uint8), np.maximum(chu, vang), 5, cv2.INPAINT_TELEA).astype(np.float32)
m = np.zeros((H, W), np.uint8)
for x0, y0, x1, y1 in ((345, 8, 720, 376), (262, 92, 760, 376), (160, 352, 880, 442), (148, 436, 894, 548), (104, 546, 922, 948), (146, 944, 884, 1088), (186, 1082, 842, 1184), (216, 1180, 816, 1292)):
    m[y0:y1, x0:x1] = 1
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
# lúc nội suy thay mặt đá sáng ở mép dưới bằng màu nền tối để đá không hắt màu lên
g2 = da.copy(); mep = np.zeros_like(m); mep[1290:1316, 200:830] = 1; g2[mep > 0] = np.median(da[1186:1290, 196:214].reshape(-1, 3), axis=0)
nen = lap(g2, m); nen[mep > 0] = da[mep > 0]
nen += np.random.default_rng(1).normal(0, 1.2, (H, W, 1)) * m[..., None]
# điện thoại hẹp hơn hình gốc: kéo hai bên vào, hòa nhau ở dải giữa (chỗ vốn là sương và nền trơn)
em = lambda z: z * z * (3 - 2 * z)
N, T = 730, 240; bo = W - N
a = em(np.clip((np.arange(N) - (N - T) / 2) / T, 0, 1))[None, :, None]
hep = nen[:, :N] * (1 - a) + nen[:, bo:] * a
Image.fromarray(hep.clip(0, 255).astype(np.uint8)).save(RA / 'nen.webp', quality=82, method=6)

def tach(x0, y0, x1, y1, lo, hi, dac=None):
    c, b = g[y0:y1, x0:x1], nen[y0:y1, x0:x1]; al = np.clip((np.abs(c - b).max(2) - lo) / (hi - lo), 0, 1)
    if dac is not None: al = np.maximum(al, dac)
    al = al[..., None]; mau = np.where(al > .02, (c - (1 - al) * b) / np.maximum(al, .02), c).clip(0, 255)
    return Image.fromarray(np.dstack([mau, al * 255]).astype(np.uint8))
k = cv2.morphologyEx((np.abs(g - nen).max(2)[447:546, 152:890] > 90).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))  # nét chữ xanh gần màu nền: lấp kín lòng dải cọ cho chữ không bị trong
k = cv2.GaussianBlur(cv2.erode(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))).astype(np.float32), (5, 5), 0)
tach(152, 447, 890, 546, 20, 110, k).save(RA / 'dai-co.webp', quality=90, method=6)
yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot(xx - CX, yy - CY); o = slice(CY - R - 6, CY + R + 6), slice(CX - R - 6, CX + R + 6)
tron = np.clip(R - r + .5, 0, 1)[o]
logo = Image.fromarray(np.dstack([g[o], tron * 255]).clip(0, 255).astype(np.uint8)); logo.save(RA / 'logo.webp', quality=92, method=6)
logo.resize((240, 240), Image.LANCZOS).save(AP / 'bieu-tuong.webp', quality=92, method=6)  # thẻ app ở trang chủ web
for t, (x0, y0, x1, y1) in {'ban-do': (144, 568, 286, 668), 'thuc-hanh': (144, 699, 289, 798), 'nhat-ky': (144, 830, 295, 927)}.items():
    Image.fromarray(g[y0:y1, x0:x1].astype(np.uint8)).save(RA / f'{t}.webp', quality=92, method=6)
# biểu tượng app khi đưa ra màn hình điện thoại: logo trên nền xanh đậm, chừa lề cho khung tròn của Android
def icon(co, tile, ten):
    y, x = np.mgrid[0:co, 0:co]; t = np.clip(np.hypot(x - co / 2, y - co * .46) / (co * .72), 0, 1)[..., None]
    b = Image.fromarray((np.array([38, 104, 78]) * (1 - t) + np.array([9, 42, 30]) * t).astype(np.uint8)).convert('RGBA'); k = int(co * tile)
    b.alpha_composite(logo.resize((k, k), Image.LANCZOS), ((co - k) // 2, (co - k) // 2)); b.convert('RGB').save(AP / ten, optimize=True)
icon(192, .9, 'icon-app-192.png'); icon(512, .9, 'icon-app-512.png'); icon(512, .76, 'icon-app-512-tron.png'); icon(180, .9, 'icon-app-180.png')
