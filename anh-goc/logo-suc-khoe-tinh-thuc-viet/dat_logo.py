"""Đặt logo Sức khỏe Tỉnh thức Việt (Thầy gửi 31/12/2026) thay logo cũ của Học viện.
Dùng: python3 -I anh-goc/logo-suc-khoe-tinh-thuc-viet/dat_logo.py (cần pillow, numpy)
Ra: poster Lễ tốt nghiệp, poster Yoga trị liệu K1, dấu tròn site/assets/logo-sktt-dia-192.webp."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw
G = pathlib.Path(__file__).resolve().parents[2]
C, S = G / 'anh-goc/cong-dong', G / 'site/assets/img/cong-dong'
a = np.asarray(Image.open(G / 'anh-goc/logo-suc-khoe-tinh-thuc-viet/goc-thay-gui.png').convert('RGB')).astype(float)
al = np.clip((250 - a.min(2)) / 150, 0, 1)
m = np.clip(np.where(al[..., None] > 0, (a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], .01), 255), 0, 255)
lg = Image.fromarray(np.dstack([m, al * 255]).astype('uint8'), 'RGBA')
lg.paste((0, 0, 0, 0), (0, 638, 560, 1024)); lg.paste((0, 0, 0, 0), (1000, 622, 1536, 1024))
hinh = lg.crop((410, 18, 1142, 656))

def dia(d):
    """Hình logo trên đĩa trắng ngà viền vàng, dùng trên nền tối (như trên giấy chứng nhận của Học viện)."""
    k = 4; o = Image.new('RGBA', (d * k, d * k)); v = ImageDraw.Draw(o)
    v.ellipse((0, 0, d * k - 1, d * k - 1), fill='#D4B36A'); b = round(d * k * .025)
    v.ellipse((b, b, d * k - 1 - b, d * k - 1 - b), fill='#FBF8EF')
    w = round(d * k * .74); h = hinh.resize((w, round(w * hinh.height / hinh.width)), Image.LANCZOS)
    o.alpha_composite(h, (round(d * k * .5 - w * .47), round(d * k * .5 - h.height * .5)))
    return o.resize((d, d), Image.LANCZOS)

def xoa(im, x0, y0, x1, y1):
    """Lấp chỗ logo cũ bằng màu nền hai bên, chuyển dần từ trái sang phải."""
    p = np.asarray(im.convert('RGB')).astype(float).copy()
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    trai, phai = (np.stack([np.median(p[max(0, y - 2):y + 3, x:x + 8].reshape(-1, 3), 0) for y in range(y0, y1)])[:, None] for x in (x0 - 8, x1))
    p[y0:y1, x0:x1] = trai * (1 - t) + phai * t + np.random.default_rng(1).normal(0, 1.2, (y1 - y0, x1 - x0, 1))
    return Image.fromarray(np.clip(p, 0, 255).astype('uint8')).convert('RGBA')

dia(192).save(G / 'site/assets/logo-sktt-dia-192.webp', quality=92)
p = xoa(Image.open(C / 'le-tot-nghiep-ktv-2027-goc-thay-gui.jpg'), 474, 0, 648, 131)
p.alpha_composite(dia(118), (561 - 59, 5)); p = p.convert('RGB')
p.save(S / 'le-tot-nghiep-ktv-2027.jpg', quality=90); p.save(S / 'le-tot-nghiep-ktv-2027.webp', quality=86)
p = xoa(Image.open(C / 'yoga-tri-lieu-k1-2026-poster-da-sua.png'), 452, 0, 578, 86)
h = hinh.resize((92, round(92 * hinh.height / hinh.width)), Image.LANCZOS)
p.alpha_composite(h, (517 - 43, 4)); p.convert('RGB').save(S / 'yoga-tri-lieu-k1-2026-poster.webp', quality=88)
