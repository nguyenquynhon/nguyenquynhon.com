"""Ba tranh "Mới trong Không gian" Thầy gửi 12/12/2026: làm sạch trước khi đưa lên web.
- Bỏ logo vòng tròn cũ (và triện đỏ chữ không rõ nghĩa ở tranh ấn độ) → logo tre + Enso + đèn Minh Tâm hiện hành.
- "Mời trong Không gian" (máy vẽ sai dấu) → "Mới trong Không gian" bằng cách lật chính nét dấu (doi_dau.py).
Chạy từ gốc kho: python3 -I anh-goc/bia/moi-khong-gian/sua_tranh.py"""
import subprocess, sys, os
import numpy as np
from PIL import Image, ImageFilter

D = 'anh-goc/bia/moi-khong-gian/'
LOGO = Image.open('logo/tre-enso/logo-tre-nen-sang-512.png').convert('RGBA')


def xoa(im, box):
    """Lấp ô bằng nền trơn nội suy từ bốn cạnh (bầu trời trong tranh vốn mịn)."""
    a = np.asarray(im).astype(float)
    x0, y0, x1, y1 = box
    L, R = a[y0:y1, x0 - 3:x0].mean(1), a[y0:y1, x1:x1 + 3].mean(1)
    T, B = a[y0 - 3:y0, x0:x1].mean(0), a[y1:y1 + 3, x0:x1].mean(0)
    w, h = x1 - x0, y1 - y0
    tx = np.linspace(0, 1, w)[None, :, None]
    ty = np.linspace(0, 1, h)[:, None, None]
    H = L[:, None] * (1 - tx) + R[:, None] * tx
    V = T[None] * (1 - ty) + B[None] * ty
    a[y0:y1, x0:x1] = (H + V) / 2
    o = Image.fromarray(a.clip(0, 255).astype('uint8'))
    vung = o.crop(box).filter(ImageFilter.GaussianBlur(2))
    o.paste(vung, box[:2])
    return o


def dan_logo(im, tam, co):
    lg = LOGO.crop(LOGO.getbbox())
    r = co / max(lg.size)
    lg = lg.resize((round(lg.width * r), round(lg.height * r)), Image.LANCZOS)
    o = im.convert('RGBA')
    o.alpha_composite(lg, (tam[0] - lg.width // 2, tam[1] - lg.height // 2))
    return o.convert('RGB')


VIEC = {
    # tên: (dấu sắc (ô, ngưỡng) hoặc None, [ô xóa], tâm logo, cỡ logo)
    'vuon-tre': ((459, 265, 472, 278, 70), [(553, 15, 666, 116)], (609, 64), 100),
    'nui-suong': (None, [(540, 15, 652, 122)], (596, 68), 100),
    'an-do': ((375, 247, 398, 270, 30), [(557, 24, 650, 108), (742, 120, 771, 164)], (603, 64), 86),
}
for ten, (dau, o_xoa, tam, co) in VIEC.items():
    vao, ra = D + ten + '-goc.png', D + ten + '-da-sua.png'
    if dau:
        subprocess.run([sys.executable, '-I', D + 'doi_dau.py', vao, ra, *map(str, dau)], check=True)
        vao = ra
    im = Image.open(vao).convert('RGB')
    for b in o_xoa:
        im = xoa(im, b)
    dan_logo(im, tam, co).save(ra)
    print(ten, '→', ra)
