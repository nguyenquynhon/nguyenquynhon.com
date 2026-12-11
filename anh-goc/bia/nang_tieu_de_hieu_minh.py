"""Tranh Lời mở "Hiểu mình" (Thầy 11/12/2026): bỏ logo + "Đức Nghiêm Trí / Sức khỏe Tỉnh thức Việt" + "01 · LỜI MỞ" ở đầu tranh,
đưa dòng "Hiểu mình • Biết chăm sóc / Sống tỉnh thức" lên cao. Chỉ dùng PIL + numpy (lấp nền bằng tích chập chuẩn hóa).
Dùng: python3 -I nang_tieu_de_hieu_minh.py vao.png ra.png [dy]"""
import sys
import numpy as np
from PIL import Image, ImageFilter

vao, ra = sys.argv[1:3]
DY = int(sys.argv[3]) if len(sys.argv) > 3 else 100
im = Image.open(vao).convert('RGB')
A = np.asarray(im).astype(np.float32)
H, W, _ = A.shape
lum = A @ np.array([.299, .587, .114], np.float32)


def _hop(a, k, truc):
    # làm mờ hộp bán kính k theo một trục (cộng dồn), biên lặp lại
    p = np.pad(a, [(k + 1, k) if i == truc else (0, 0) for i in range(a.ndim)], mode='edge')
    c = np.cumsum(p, axis=truc, dtype=np.float64)
    n = a.shape[truc]
    hi = np.take(c, np.arange(2 * k + 1, 2 * k + 1 + n), axis=truc)
    lo = np.take(c, np.arange(0, n), axis=truc)
    return ((hi - lo) / (2 * k + 1)).astype(np.float32)


def blur(arr, r):
    # gần Gauss: 3 lần làm mờ hộp
    if r < 1:
        return arr.astype(np.float32)
    k = max(1, int(round(r * 0.9)))
    a = arr.astype(np.float32)
    for _ in range(3):
        a = _hop(_hop(a, k, 0), k, 1)
    return a


def nen_uoc(lum, r=18):
    # nền cục bộ: lấy mức sáng thấp (chữ sáng trên nền tối) qua lọc min rồi làm mượt
    m = np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.MinFilter(15)), np.float32)
    return blur(m, r)


# Một vùng chung chứa logo, tên, "01 · LỜI MỞ" và tiêu đề + nét lượn. Lấp nền bằng mảng Coons
# (nội suy từ mép trái, phải, dưới; mép trên nội suy giữa hai góc), rồi thêm hạt cho tự nhiên.
X0, Y0, X1, Y1 = 280, 0, 1010, 308
V2 = (280, 151, 930, 308)



def lam_muot_1d(v, r):
    # v: (n, 3); làm mờ dọc theo n
    k = max(1, r)
    pad = np.pad(v, ((k, k), (0, 0)), mode='edge')
    ker = np.ones(2 * k + 1, np.float32) / (2 * k + 1)
    out = v.copy()
    for _ in range(3):
        pad = np.pad(out, ((k, k), (0, 0)), mode='edge')
        out = np.stack([np.convolve(pad[:, c], ker, mode='valid') for c in range(3)], -1)
    return out


h, w = Y1 - Y0, X1 - X0
L = lam_muot_1d(A[Y0:Y1, X0 - 8:X0 - 2].mean(1), 12)
R = lam_muot_1d(A[Y0:Y1, X1 + 2:X1 + 8].mean(1), 12)
Bo = lam_muot_1d(A[Y1 + 1:Y1 + 4, X0:X1].mean(0), 18)
To = None
u = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
v = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
P00, P10, P01, P11 = L[0], R[0], L[-1], R[-1]
To = (1 - u[0]) * P00 + u[0] * P10
F = ((1 - u) * L[:, None] + u * R[:, None] + (1 - v) * To[None] + v * Bo[None]
     - ((1 - u) * (1 - v) * P00 + u * (1 - v) * P10 + (1 - u) * v * P01 + u * v * P11))
rng = np.random.default_rng(7)
F += rng.normal(0, 2.0, F.shape).astype(np.float32)
B = A.copy()
# hòa mép (mép dưới, trái, phải) để không lộ khung
a_v = np.ones((h, w), np.float32); f = 18
for i in range(f):
    t = (i + 1) / (f + 1)
    a_v[-1 - i, :] = np.minimum(a_v[-1 - i, :], t); a_v[:, i] = np.minimum(a_v[:, i], t); a_v[:, -1 - i] = np.minimum(a_v[:, -1 - i], t)
fr = 78  # mép phải giáp trời và núi: hòa rộng hơn
for i in range(fr):
    a_v[:, -1 - i] = np.minimum(a_v[:, -1 - i], (i + 1) / (fr + 1))
B[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a_v[..., None]) + F * a_v[..., None]

# Lớp tiêu đề (cả chữ lẫn bóng đổ) = chỗ tranh gốc khác nền đã lấp
x0, y0, x1, y1 = V2
T = A[y0:y1, x0:x1]
khac = np.abs(T - B[y0:y1, x0:x1]).max(-1)
a = np.clip((khac - 10) / 45, 0, 1)
# chỉ giữ quanh nét chữ (chữ sáng hơn nền cục bộ), nở thêm để lấy cả bóng đổ; bỏ núi đồi bị kéo theo
nen = np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.MinFilter(21)), np.float32)
la_chu = ((lum - nen) > 38)[y0:y1, x0:x1].astype(np.uint8) * 255
quanh = np.asarray(Image.fromarray(la_chu).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
a = a * np.clip(quanh * 1.4, 0, 1)
# mép vùng: mờ dần để không lộ khung
vien = np.ones_like(a); f = 14
for i in range(f):
    t = (i + 1) / (f + 1)
    vien[i, :] *= t; vien[-1 - i, :] *= t; vien[:, i] *= t; vien[:, -1 - i] *= t
a = (a * vien)[..., None]
ny0 = y0 - DY
B[ny0:ny0 + (y1 - y0), x0:x1] = B[ny0:ny0 + (y1 - y0), x0:x1] * (1 - a) + T * a

Image.fromarray(np.clip(B, 0, 255).astype(np.uint8)).save(ra)
