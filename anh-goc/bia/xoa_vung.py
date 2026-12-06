"""Xóa vùng chữ nhật trên ảnh bằng lấp điều hòa. Dùng: xoa_vung.py goc ra x0,y0,x1,y1 ..."""
import sys, numpy as np
from PIL import Image
src, dst, *rects = sys.argv[1:]
a = np.asarray(Image.open(src).convert('RGB')).astype(np.float64)
H, W, _ = a.shape
m = np.zeros((H, W), bool)
f = a.copy()
for r in rects:
    x0, y0, x1, y1 = map(int, r.split(','))
    m[y0:y1, x0:x1] = True
    for y in range(y0, y1):
        L, R = a[y, x0-1], a[y, min(x1, W-1)]
        t = np.linspace(0, 1, x1-x0)[:, None]
        f[y, x0:x1] = L*(1-t) + R*t
for it in range(6000):
    p = np.pad(f, ((1,1),(1,1),(0,0)), mode='edge')
    avg = (p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4
    f[m] = avg[m]
rng = np.random.default_rng(1)
f[m] += rng.normal(0, 1.4, (m.sum(), 1))
Image.fromarray(np.clip(f,0,255).astype(np.uint8)).save(dst)
