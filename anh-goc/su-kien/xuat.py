"""Ảnh cho trang sự kiện: python3 -I anh-goc/su-kien/xuat.py (cần pillow, numpy, segno).
Logo Học viện tách từ poster Thầy gửi; ảnh lịch trình thu nhỏ; mã QR chỉ đường theo noi-dung/su-kien/*.json."""
import json, pathlib
import numpy as np, segno
from PIL import Image
G = pathlib.Path(__file__).resolve().parents[2]
A, R = G / 'site/assets/img', G / 'site/assets/img/su-kien'
p = Image.open(G / 'anh-goc/cong-dong/le-tot-nghiep-ktv-2027-goc-thay-gui.jpg').convert('RGB').crop((474, 4, 648, 130))
a = np.asarray(p).astype(float)
al = np.clip((a.max(2) - 62) / 60, 0, 1)
Image.fromarray(np.dstack([a, al * 255]).astype('uint8'), 'RGBA').save(R / 'logo-hoc-vien.webp', quality=90)
for ten, nguon, khung in (('yoga', 'cong-dong/fb-yoga-phuc-hoi-2026-05-1.webp', None), ('hoc-vien', 'cong-dong/fb-doi-ban-tay-2026-05-3.webp', None), ('vuon', 'trang-chu/vuon-mt-1536.webp', (816, 130, 1536, 608))):
    im = Image.open(A / nguon).convert('RGB')
    if khung: im = im.crop(khung)
    im.resize((720, round(720 * im.height / im.width)), Image.LANCZOS).crop((0, 0, 720, 478)).save(R / f'{ten}.webp', quality=78)
for f in (G / 'noi-dung/su-kien').glob('*.json'):
    e = json.loads(f.read_text(encoding='utf-8'))
    segno.make(e['ban_do'], error='m').save(str(R / f"qr-{e['slug']}.svg"), scale=8, border=3, dark='#073B28', light='#fff')
