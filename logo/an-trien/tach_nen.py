"""Tách nền trắng ấn triện 德嚴智 (Thầy gửi 12/12/2026) → ảnh trong suốt cho chân trang.
Chạy: python3 -I logo/an-trien/tach_nen.py logo/an-trien/goc-thay-gui.png site/assets
Chỉ nền trắng NGOÀI ấn bị bỏ (loang từ mép ảnh); chữ và viền trắng bên trong ấn giữ nguyên."""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

goc, ra = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(goc).convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
do = np.clip((r - (g + b) / 2) / 120, 0, 1)          # độ "đỏ" của điểm ảnh
sang = (do < 0.35)                                       # gần trắng
nhan, _ = ndimage.label(sang)
mep = set(np.unique(np.concatenate([nhan[0], nhan[-1], nhan[:, 0], nhan[:, -1]]))) - {0}
ngoai = np.isin(nhan, list(mep))
# Lấp lỗ: mọi thứ bên trong khung ấn giữ đục
trong = ndimage.binary_fill_holes(~ngoai)
alpha = np.where(trong, 1.0, 0.0)
# Mép mềm theo độ đỏ ở vùng sát biên
bien = ndimage.binary_dilation(trong, iterations=3) & ~ndimage.binary_erosion(trong, iterations=3)
alpha = np.where(bien, np.maximum(alpha * 0, do), alpha)
alpha = np.where(trong & ~bien, 1.0, alpha)
A = Image.fromarray((alpha * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.6))
rgba = Image.open(goc).convert('RGB')
rgba.putalpha(A)
rgba = rgba.crop(rgba.getbbox())
for cao in (120, 240):
    w = round(rgba.width * cao / rgba.height)
    nho = rgba.resize((w, cao), Image.LANCZOS)
    nho.save(f'{ra}/an-trien-{cao}.png', optimize=True)
    nho.save(f'{ra}/an-trien-{cao}.webp', quality=88, method=6)
print(rgba.size)
