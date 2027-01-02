"""Nền trang chủ bản SÁNG, NHẠT (Thầy Nhơn góp ý 02/01/2027: nền quá xanh, sáu ô bị chìm).
Lấy tranh vườn đã tách (vuon-*.webp), rút màu xanh, phủ sương ngà ấm, ghi ra vuon-*-sang-*.webp.
Chạy: python3 anh-goc/trang-chu/nen_sang.py"""
from pathlib import Path
import numpy as np
from PIL import Image
RA = Path(__file__).resolve().parents[2] / 'site/assets/img/trang-chu'
MAU = .26                                  # giữ lại bao nhiêu phần màu gốc
TOI = np.array([176, 176, 152.])           # chỗ tối nhất trong tranh gốc thành màu này
SANG = np.array([255, 249, 234.])          # chỗ sáng nhất
for ten, co in (('vuon-dt-tren', (1024, 640)), ('vuon-dt-duoi', (1024, 640)), ('vuon-mt', (1536, 1100))):
    goc = Image.open(RA / f'{ten}-{co[0]}.webp').convert('RGB')
    a = np.asarray(goc, float)
    y = (a @ [.299, .587, .114])[..., None]
    t = (y / 255) ** .62
    ra = TOI + (SANG - TOI) * t + (a - y) * MAU * (1 - .35 * t)
    im = Image.fromarray(ra.clip(0, 255).astype('uint8'))
    for w in co:
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(RA / f'{ten}-sang-{w}.webp', quality=78, method=6)
