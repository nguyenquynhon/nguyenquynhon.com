"""Logo tre xanh + vòng Enso + đèn Minh Tâm (Thầy gửi 11/12/2026).
Chạy: python3 -I logo/tre-enso/tao_logo_tre.py  (từ thư mục gốc kho)"""
import numpy as np
from PIL import Image, ImageDraw
G = 'logo/tre-enso/'; A = 'site/assets/'
im = Image.open(G + 'goc-enso-tre-trong-suot.png').convert('RGBA')
a = np.asarray(im)[..., 3]
ys, xs = np.where(a > 12)
hop = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
logo = im.crop(hop)
S = max(logo.size) + 12
sq = Image.new('RGBA', (S, S), (0, 0, 0, 0)); sq.paste(logo, ((S - logo.width) // 2, (S - logo.height) // 2))
for z in (512, 160, 96):
    sq.resize((z, z), Image.LANCZOS).save(f'{G if z == 512 else A}logo-tre-{z}.png', optimize=True)
sq.resize((420, 420), Image.LANCZOS).save(f'{A}logo-tre-420.webp', quality=88, method=6)
# đơn sắc trắng (nền tối)
al = np.asarray(sq.resize((240, 240), Image.LANCZOS))[..., 3]
w = np.zeros((240, 240, 4), np.uint8); w[..., :3] = 255; w[..., 3] = al
Image.fromarray(w, 'RGBA').save(f'{A}logo-tre-trang.png', optimize=True)
# favicon + biểu tượng điện thoại: nền xanh trúc #0F3D1F
XT = (15, 61, 31, 255)
def icon(z, ten, frac, bo):
    k = z * 4; c = Image.new('RGBA', (k, k), XT)
    f = int(k * frac); c.alpha_composite(sq.resize((f, f), Image.LANCZOS), ((k - f) // 2, (k - f) // 2))
    if bo:
        mk = Image.new('L', c.size, 0)
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, k - 1, k - 1], radius=int(k * .22), fill=255); c.putalpha(mk)
    c.resize((z, z), Image.LANCZOS).save(A + ten, optimize=True)
icon(64, 'favicon.png', .98, True)
icon(180, 'apple-touch-icon.png', .86, False)
icon(512, 'icon-512.png', .86, False)
# ảnh chia sẻ 1200×630: logo kèm chữ trên nền giấy
z = Image.open(G + 'goc-logo-chu-nen-giay.png').convert('RGB')
nen = tuple(int(v) for v in np.median(np.asarray(z)[:40, :40].reshape(-1, 3), 0))
og = Image.new('RGB', (1200, 630), nen)
h = 600; og.paste(z.resize((h, h), Image.LANCZOS), ((1200 - h) // 2, 15))
og.save(A + 'img/og-duc-nghiem-tri.jpg', quality=86, optimize=True, progressive=True)
print('xong', hop, nen)
