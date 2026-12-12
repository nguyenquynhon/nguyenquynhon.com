"""Đổi dấu huyền thành dấu sắc: "Mời" → "Mới trong Không gian" (tranh do máy vẽ sai dấu).
Lấy chính nét dấu huyền trong tranh, xóa đi rồi lật ngang đặt lại chỗ cũ → dấu sắc cùng nét bút.
Dùng: python3 -I doi_dau.py vao.png ra.png x0 y0 x1 y1"""
import sys
import numpy as np
from PIL import Image

vao, ra, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
nguong = float(sys.argv[7]) if len(sys.argv) > 7 else 30  # nền có vân nét cọ thì đặt cao hơn
im = np.asarray(Image.open(vao).convert('RGB')).astype(float)
o = im[y0:y1, x0:x1].copy()
# nền = trung vị viền ô; nét = màu xa nền nhất
vien = np.concatenate([o[0], o[-1], o[:, 0], o[:, -1]])
nen = np.median(vien, axis=0)
kc = np.sqrt(((o - nen) ** 2).sum(axis=2))
# xóa cả nét lẫn viền quầng quanh nét
rng = np.random.default_rng(1)
bu = vien[rng.integers(0, len(vien), size=o.shape[:2])]
nen_o = 0.6 * nen + 0.4 * bu
from PIL import ImageFilter
m = Image.fromarray((np.clip(kc / nguong, 0, 1) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
xoa = (np.asarray(m).astype(float) / 255)[..., None]
sach = o * (1 - xoa) + nen_o * xoa
# đặt lại nét đã lật ngang (giữ cả quầng viền cho giống nét cũ)
lat = o[:, ::-1]
al = np.clip(kc[:, ::-1] / nguong, 0, 1)[..., None]
moi = sach * (1 - al) + lat * al
out = im.copy()
out[y0:y1, x0:x1] = moi
Image.fromarray(out.clip(0, 255).astype('uint8')).save(ra)
print('nen', nen.round())
