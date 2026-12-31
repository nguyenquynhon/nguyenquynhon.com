"""Ảnh cho trang sự kiện: python3 -I anh-goc/su-kien/xuat.py (cần pillow, numpy, segno).
Logo Sức khỏe Tỉnh thức Việt Thầy gửi; ảnh lịch trình thu nhỏ; mã QR chỉ đường theo noi-dung/su-kien/*.json."""
import json, pathlib
import numpy as np, segno
from PIL import Image
G = pathlib.Path(__file__).resolve().parents[2]
A, R = G / 'site/assets/img', G / 'site/assets/img/su-kien'
# Logo Sức khỏe Tỉnh thức Việt (Thầy gửi 31/12/2026): bỏ nền trắng, giữ nguyên hình và màu
a = np.asarray(Image.open(G / 'anh-goc/logo-suc-khoe-tinh-thuc-viet/goc-thay-gui.png').convert('RGB')).astype(float)
al = np.clip((250 - a.min(2)) / 150, 0, 1)
mau = np.where(al[..., None] > 0, (a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], .01), 255)
lg = Image.fromarray(np.dstack([np.clip(mau, 0, 255), al * 255]).astype('uint8'), 'RGBA')
for ten, khung, rong in (('logo-sktt', (255, 20, 1281, 1002), 560), ('logo-sktt-hinh', (410, 18, 1142, 656), 320)):
    im = lg.copy()
    if ten.endswith('hinh'):  # xóa dấu của hàng chữ bên dưới lọt vào khung
        im.paste((0, 0, 0, 0), (0, 638, 560, 1024)); im.paste((0, 0, 0, 0), (1000, 622, 1536, 1024))
    im = im.crop(khung)
    im.resize((rong, round(rong * im.height / im.width)), Image.LANCZOS).save(R / f'{ten}.webp', quality=92)
for ten, nguon, khung in (('yoga', 'cong-dong/fb-yoga-phuc-hoi-2026-05-1.webp', None), ('hoc-vien', 'cong-dong/fb-doi-ban-tay-2026-05-1.webp', None), ('vuon', 'trang-chu/vuon-mt-1536.webp', (816, 130, 1536, 608))):
    im = Image.open(A / nguon).convert('RGB')
    if khung: im = im.crop(khung)
    im.resize((720, round(720 * im.height / im.width)), Image.LANCZOS).crop((0, 0, 720, 478)).save(R / f'{ten}.webp', quality=78)
for f in (G / 'noi-dung/su-kien').glob('*.json'):
    e = json.loads(f.read_text(encoding='utf-8'))
    segno.make(e['ban_do'], error='m').save(str(R / f"qr-{e['slug']}.svg"), scale=8, border=3, dark='#073B28', light='#fff')
