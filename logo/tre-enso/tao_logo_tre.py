"""Logo tre xanh + vòng Enso + ngọn lửa trên sen vàng (Thầy gửi 11/12/2026, bản chốt thay bản đèn cầu sáng).
Chạy: python3 -I logo/tre-enso/tao_logo_tre.py  (từ thư mục gốc kho)
- Tách hình (phần trên chữ) khỏi nền giấy → bản màu gốc (nền sáng) và bản nền tối (xanh trúc sáng lên cho rõ trên nền đêm)."""
import colorsys
import numpy as np
from PIL import Image, ImageDraw
G = 'logo/tre-enso/'; A = 'site/assets/'
goc = Image.open(G + 'goc-tre-sen-chu-nen-giay.png').convert('RGB')
im = np.asarray(goc).astype(float)[:800]
B = np.median(im[:30, :30].reshape(-1, 3), 0)
d = np.sqrt(((im - B) ** 2).sum(-1))
a = np.clip((d - 14) / (70 - 14), 0, 1)
aa = np.maximum(a, 1e-3)[..., None]
C = np.clip((im - (1 - a[..., None]) * B) / aa, 0, 255)
ys, xs = np.where(a > 0.05)
y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
C, a = C[y0:y1, x0:x1], a[y0:y1, x0:x1]

def vuong(rgb, al):
    h = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA')
    S = max(h.size) + 16
    sq = Image.new('RGBA', (S, S), (0, 0, 0, 0)); sq.paste(h, ((S - h.width) // 2, (S - h.height) // 2))
    return sq

# bản nền tối: màu xanh tối (V thấp) nâng sáng, giữ sắc; vàng giữ nguyên
def sang_len(rgb):
    out = rgb.copy(); f = rgb / 255.0
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in f.reshape(-1, 3)]).reshape(f.shape)
    xanh = (hsv[..., 0] > 0.17) & (hsv[..., 0] < 0.5)
    v = hsv[..., 2]; v2 = np.where(xanh, 0.42 + 0.62 * v, v).clip(0, 1)
    s2 = np.where(xanh, np.minimum(hsv[..., 1], 0.78), hsv[..., 1])
    for i, (hh, ss, vv) in enumerate(zip(hsv[..., 0].ravel(), s2.ravel(), v2.ravel())):
        out.reshape(-1, 3)[i] = np.array(colorsys.hsv_to_rgb(hh, ss, vv)) * 255
    return out

sang = vuong(C, a)              # màu gốc, dùng trên nền sáng
xanh_sang = vuong(sang_len(C), a)  # bản xanh nâng sáng (để dành)
# Thầy 11/12/2026: trên nền tối đậm dùng tre + vòng Enso màu TRẮNG cho nổi; ngọn lửa và sen giữ vàng làm điểm nhấn.
def trang_hoa(rgb):
    f = rgb / 255.0; mx, mn = f.max(-1), f.min(-1)
    vang = (f[..., 0] > f[..., 1] * 1.08) & (mx - mn > 0.25)
    out = rgb.copy(); out[~vang] = 250
    return out
toi = vuong(trang_hoa(C), a)
sang.resize((512, 512), Image.LANCZOS).save(G + 'logo-tre-nen-sang-512.png', optimize=True)
toi.resize((512, 512), Image.LANCZOS).save(G + 'logo-tre-512.png', optimize=True)
xanh_sang.resize((512, 512), Image.LANCZOS).save(G + 'logo-tre-xanh-sang-512.png', optimize=True)
for z in (160, 96):
    sang.resize((z, z), Image.LANCZOS).save(f'{A}logo-tre-xanh-{z}.png', optimize=True)  # nền trắng/ngà (Thầy 11/12)
    toi.resize((z, z), Image.LANCZOS).save(f'{A}logo-tre-{z}.png', optimize=True)
toi.resize((420, 420), Image.LANCZOS).save(f'{A}logo-tre-420.webp', quality=88, method=6)
# đơn sắc trắng (nền tối)
al = np.asarray(toi.resize((240, 240), Image.LANCZOS))[..., 3]
w = np.zeros((240, 240, 4), np.uint8); w[..., :3] = 255; w[..., 3] = al
Image.fromarray(w, 'RGBA').save(f'{A}logo-tre-trang.png', optimize=True)
# favicon + biểu tượng điện thoại: hình màu gốc trên nền giấy (bản "nền sáng ưu tiên")
NG = tuple(int(v) for v in B) + (255,)
def icon(z, ten, frac, bo):
    k = z * 4; c = Image.new('RGBA', (k, k), NG)
    f = int(k * frac); c.alpha_composite(sang.resize((f, f), Image.LANCZOS), ((k - f) // 2, (k - f) // 2))
    if bo:
        mk = Image.new('L', c.size, 0)
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, k - 1, k - 1], radius=int(k * .22), fill=255); c.putalpha(mk)
    c.resize((z, z), Image.LANCZOS).save(A + ten, optimize=True)
icon(64, 'favicon.png', 1.0, True)
icon(180, 'apple-touch-icon.png', .88, False)
icon(512, 'icon-512.png', .88, False)
# ảnh chia sẻ 1200×630: logo có chữ trên nền giấy
og = Image.new('RGB', (1200, 630), NG[:3])
h = 600; og.paste(goc.resize((h, h), Image.LANCZOS), ((1200 - h) // 2, 15))
og.save(A + 'img/og-duc-nghiem-tri.jpg', quality=86, optimize=True, progressive=True)
print('xong', (x0, y0, x1, y1), B)
