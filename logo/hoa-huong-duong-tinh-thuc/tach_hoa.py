import sys, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(float)
H, W, _ = im.shape
B = np.array([0, 30, 17], float)
# nền xanh: lấy trung vị vùng gần mép trong
B = np.median(im[300:900, 30:80].reshape(-1, 3), axis=0)
d = np.sqrt(((im - B) ** 2).sum(-1))
a = np.clip((d - 18) / (90 - 18), 0, 1)
# bỏ phần trắng ngoài góc bo: chỉ giữ trong hình vuông bo góc (thu vào 40px)
yy, xx = np.mgrid[0:H, 0:W]
m, r = 40, 230
cx = np.clip(xx, m + r, W - m - r); cy = np.clip(yy, m + r, H - m - r)
inside = ((xx - cx) ** 2 + (yy - cy) ** 2) <= r * r
inside &= (xx > m) & (xx < W - m) & (yy > m) & (yy < H - m)
a[~inside] = 0
# khử viền xanh: màu thật = (P - (1-a)B)/a
aa = np.maximum(a, 1e-3)[..., None]
C = np.clip((im - (1 - a[..., None]) * B) / aa, 0, 255)
rgba = np.dstack([C, a * 255]).astype(np.uint8)
ys, xs = np.where(a > 0.02)
y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
hoa = Image.fromarray(rgba[y0:y1, x0:x1], 'RGBA')
print('bbox', x0, y0, x1, y1, 'nen', B)
S = max(hoa.size) + 16
sq = Image.new('RGBA', (S, S), (0, 0, 0, 0)); sq.paste(hoa, ((S - hoa.width) // 2, (S - hoa.height) // 2))
sq.resize((512, 512), Image.LANCZOS).save(f'{out}/logo-hoa-512.png')
for z in (160, 96):
    sq.resize((z, z), Image.LANCZOS).save(f'{out}/logo-{z}.png')
sq.resize((160, 160), Image.LANCZOS).save(f'{out}/logo.webp', quality=90, method=6)
# bản trắng (logo chìm trôi)
al = np.asarray(sq.resize((240, 240), Image.LANCZOS))[..., 3]; al = np.where(al > 30, 255, al * 8).clip(0, 255).astype(np.uint8)
w = np.zeros((240, 240, 4), np.uint8); w[..., :3] = 255; w[..., 3] = al
Image.fromarray(w, 'RGBA').save(f'{out}/logo-trang.png')
# favicon + biểu tượng điện thoại: hoa trên nền xanh phẳng, hoa chiếm ~86%
bg = tuple(int(v) for v in B)
def icon(z, ty, frac, rounded):
    c = Image.new('RGBA', (z * 4, z * 4), bg + (255,))
    f = int(z * 4 * frac); h = sq.resize((f, f), Image.LANCZOS)
    c.alpha_composite(h, ((z * 4 - f) // 2, (z * 4 - f) // 2))
    if rounded:
        mk = Image.new('L', c.size, 0)
        from PIL import ImageDraw
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, z * 4 - 1, z * 4 - 1], radius=int(z * 4 * .22), fill=255)
        c.putalpha(mk)
    c.resize((z, z), Image.LANCZOS).save(f'{out}/{ty}')
icon(64, 'favicon.png', 1.0, True)
icon(180, 'apple-touch-icon.png', 0.88, False)
icon(512, 'icon-512.png', 0.88, False)
