"""Thư mời Lễ tốt nghiệp từ mẫu Thầy Nhơn gửi 31/12/2026: gỡ người và tên ví dụ, để trống chỗ ghép ảnh, tên, đơn vị, tỉnh.
Sửa trên mẫu: "vă nghệ" → "văn nghệ", bữa trưa là tiệc chay, mã QR vẽ lại từ link Google Maps thật.
python3 -I anh-goc/su-kien/tao_thu_moi.py <mẫu.png>   (cần opencv, pillow, node + playwright) → site/assets/img/su-kien/thu-moi-{nen,sen,mo}.webp
Tọa độ ghép ở site/assets/su-kien.js theo cỡ mẫu 1024×1536, ảnh ra gấp rưỡi."""
import pathlib, subprocess, sys, tempfile, base64
import cv2, numpy as np
G = pathlib.Path(__file__).resolve().parents[2]; R = G / 'site/assets/img/su-kien'; K = 1.5
m = cv2.imread(sys.argv[1]).astype(np.float32); H, W = m.shape[:2]; rng = np.random.default_rng(7)
def xoa(x0, y0, x1, y1, le=6, phai=False):
    """Lấp bằng màu giấy ở hai mép trái phải, thêm hạt giấy."""
    a = cv2.GaussianBlur(m[y0:y1, x0 - le:x0].mean(1, keepdims=True), (1, 31), 0).reshape(-1, 1, 3); b = cv2.GaussianBlur(m[y0:y1, x1:x1 + le].mean(1, keepdims=True), (1, 31), 0).reshape(-1, 1, 3)
    if phai: a = b  # mép trái có búp sen
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    m[y0:y1, x0:x1] = a * (1 - t) + b * t + rng.normal(0, 1.6, (y1 - y0, x1 - x0, 1))
# 1. Bông sen góc phải tấm ảnh: tách ra lớp riêng để nằm trên ảnh của khách
sx0, sy0, sx1, sy1 = 300, 970, 504, 1158
o = m[sy0:sy1, sx0:sx1].astype(np.uint8); hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV)
k = np.full(o.shape[:2], cv2.GC_BGD, np.uint8)
p = lambda *q: np.array([[(x / 2 + 0 - sx0), (y / 2 + 620 - sy0)] for x, y in q], np.int32)
hoa = p((640, 886), (700, 890), (732, 806), (800, 836), (838, 814), (884, 868), (984, 880), (965, 950), (1004, 962), (962, 1004), (960, 1068), (850, 1052), (770, 1050), (660, 1048), (608, 1010), (690, 975))
nu = p((928, 712), (966, 790), (960, 850), (920, 882), (884, 905), (878, 878), (848, 836), (850, 780))
for d in (hoa, nu): cv2.fillPoly(k, [d], cv2.GC_PR_FGD)
loi = cv2.erode((k == cv2.GC_PR_FGD).astype(np.uint8), np.ones((11, 11))); k[loi > 0] = cv2.GC_FGD
vien = cv2.dilate((k != cv2.GC_BGD).astype(np.uint8), np.ones((7, 7))); k[(vien > 0) & (k == cv2.GC_BGD)] = cv2.GC_PR_BGD
cv2.grabCut(o, k, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
al = np.isin(k, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8) * 255
al = cv2.morphologyEx(al, cv2.MORPH_OPEN, np.ones((3, 3))); al = cv2.GaussianBlur(cv2.erode(al, np.ones((2, 2))), (3, 3), 0)
sen = np.dstack([o, al])
# 2. Chỗ ảnh: giấy trơn, rồi hồ sen mờ ghép từ hai dải nền còn lại của mẫu
trai, phai = m[690:940, 14:44].copy(), m[690:930, 416:498].copy()
ax0, ay0, ax1, ay1 = 11, 634, 501, 1150; aw, ah = ax1 - ax0, ay1 - ay0
duoi = m[1201:1205, 90:430].mean((0, 1)); vx, vy = slice(13, 501), slice(1138, 1201)  # quanh dải "Trân trọng kính mời": giữ nét cọ, lấp giấy
h = cv2.cvtColor(m[vy, vx].astype(np.uint8), cv2.COLOR_BGR2HSV); co = ((h[..., 0] > 38) & (h[..., 0] < 95) & (h[..., 1] > 95) & (h[..., 2] < 190)).astype(np.uint8); co[:14] = 0; co[:, :66] = 0; co[:, 424:] = 0
co = cv2.GaussianBlur(np.maximum(co, cv2.morphologyEx(co, cv2.MORPH_CLOSE, np.ones((21, 21)))).astype(np.float32), (3, 3), 0)[:, :, None]
m[vy, vx] = m[vy, vx] * co + (duoi + rng.normal(0, 1.6, co.shape)) * (1 - co)
tren = m[629:633, 60:450].mean((0, 1)); t = np.linspace(0, 1, ah)[:, None, None]
giay = tren * (1 - t) + duoi * t + rng.normal(0, 1.6, (ah, aw, 1)); hoa_mep = np.clip(np.minimum(np.arange(ah) / 3, (ah - np.arange(ah)) / 5), 0, 1)[:, None, None]
m[ay0:ay1, ax0:ax1] = m[ay0:ay1, ax0:ax1] * (1 - hoa_mep) + giay * hoa_mep
nen = cv2.resize(phai, (aw, ah), interpolation=cv2.INTER_CUBIC); nen[:, :aw // 2] = cv2.resize(phai[:, ::-1], (aw, ah), interpolation=cv2.INTER_CUBIC)[:, :aw // 2] * .5 + nen[:, :aw // 2] * .5
nen = cv2.GaussianBlur(nen, (0, 0), 24) * .8 + 45
lon = cv2.resize(sen, None, fx=1.95, fy=1.95, interpolation=cv2.INTER_CUBIC).astype(np.float32); lh, lw = lon.shape[:2]; ly, lx = (ah - lh) // 2 - 6, (aw - lw) // 2  # khách không gửi ảnh: một đóa sen lớn
a = lon[:, :, 3:] / 255; nen[ly:ly + lh, lx:lx + lw] = nen[ly:ly + lh, lx:lx + lw] * (1 - a) + lon[:, :, :3] * a
mo = np.zeros((ah, aw), np.uint8); cv2.rectangle(mo, (44, 34), (aw - 40, ah - 34), 255, -1); mo = cv2.GaussianBlur(cv2.GaussianBlur(mo, (0, 0), 20), (0, 0), 6).astype(np.float32)
mo = np.clip((mo - 26) / 205, 0, 1); f = mo[:, :, None]
m[ay0:ay1, ax0:ax1] = m[ay0:ay1, ax0:ax1] * (1 - f) + nen * f
# 3. Xóa tên, đơn vị, tỉnh ví dụ; dòng tiệc trưa; mã QR
xoa(68, 1200, 460, 1268); xoa(68, 1266, 460, 1318, phai=True); xoa(110, 1317, 440, 1357, phai=True); xoa(698, 562, 940, 625)
cv2.rectangle(m, (565, 1254), (729, 1405), (255, 255, 255), -1)
# 4. Nâng nút "Quét mã chỉ đường" lên ngang mép trên khung QR, chừa khoảng trời phía trên mặt trời cho số thứ tự (Thầy 01/01/2027)
bx0, by0, bx1, by1, len_ = 750, 1268, 973, 1359, 26
nut = m[by0:by1, bx0:bx1].copy(); xoa(bx0, by0, bx1, by1)
ria = np.clip(np.minimum.reduce(np.broadcast_arrays(np.arange(by1 - by0)[:, None], np.arange(by1 - by0)[::-1, None], np.arange(bx1 - bx0)[None], np.arange(bx1 - bx0)[None, ::-1])) / 2.5, 0, 1)[:, :, None]
v = m[by0 - len_:by1 - len_, bx0:bx1]; v[:] = v * (1 - ria) + nut * ria
lon = cv2.resize(m, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4); lon = lon + .5 * (lon - cv2.GaussianBlur(lon, (0, 0), 1.6))
T = pathlib.Path(tempfile.mkdtemp()); cv2.imwrite(str(T / 'nen.png'), np.clip(lon, 0, 255).astype(np.uint8))
u = lambda f, k: f'data:{k};base64,' + base64.b64encode(pathlib.Path(f).read_bytes()).decode()
(T / 'a.html').write_text(f'''<style>{(G / "site/assets/font/noto-serif.css").read_text().replace("/assets/", (G / "site/assets").as_uri() + "/").replace("url(noto", "url(" + (G / "site/assets/font").as_uri() + "/noto").replace("url('noto", "url('" + (G / "site/assets/font").as_uri() + "/noto")}
*{{margin:0}}body{{zoom:{K};width:1024px;height:1536px;position:relative;background:url({u(T / "nen.png", "image/png")}) 0 0/100% 100%}}p{{position:absolute;left:706px;top:558px;font:700 27px/30px "Noto Serif DNT";letter-spacing:-.3px;color:#0E2A17;white-space:nowrap}}img{{position:absolute;left:569px;top:1251px;width:156px}}</style>
<p>Tiệc trưa chay &amp;<br>giao lưu văn nghệ</p><img src="{u(R / "qr-le-tot-nghiep-2027.svg", "image/svg+xml")}">''', encoding='utf-8')
(T / 'a.js').write_text(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:1536,height:2304}}}});await p.goto('{(T / "a.html").as_uri()}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({{path:'{T}/ra.png'}});await b.close()}})()''')
subprocess.run(['node', str(T / 'a.js')], check=True)
from PIL import Image
Image.open(T / 'ra.png').convert('RGB').save(R / 'thu-moi-nen.webp', quality=86, method=6)
s = cv2.resize(sen, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); Image.fromarray(cv2.cvtColor(s, cv2.COLOR_BGRA2RGBA)).save(R / 'thu-moi-sen.webp', quality=88, method=6)
Image.merge('LA', [Image.new('L', (aw, ah), 255), Image.fromarray((mo * 255).astype(np.uint8))]).convert('RGBA').save(R / 'thu-moi-mo.webp', quality=80)
print('mã QR:', cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(T / 'ra.png')))[0])
