"""Nền thẻ do Học viện cấp, lấy từ khung master v1.4 Thầy Nhơn gửi 02/01/2027.
Xóa chữ, logo, ảnh và tích mẫu (mọi thứ ấy vẽ thành lớp riêng trong site/assets/the/the-sktt.js), giữ nguyên khung viền vàng và hoa lá.
Màu khác: đổi bảng màu theo độ sáng, khung vàng giữ nguyên. Thêm màu: thêm một dòng vào MAU khi Thầy Nhơn đã duyệt.
Cần numpy, pillow, scipy. Chạy: python3 anh-goc/the-hoc-vien/tao_nen.py <master.png>   (gốc: /mnt/project-files/the-hoc-vien/goc/)
"""
import sys, pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, maximum_filter
GOC = pathlib.Path(__file__).resolve().parents[2]
RA = GOC / 'site/assets/the'
MAU = {'yoga': None, 'cong-dong': ('#233D2C', '#72845C'), 'yhct': ('#17483B', '#679077'), 'giang-vien': ('#502730', '#9A6260')}   # None: giữ màu master. Bảng màu theo đặc tả Thầy gửi; yoga, cong-dong đã duyệt, hai màu sau CHỜ DUYỆT

def mo(a, r):  # làm mờ từng kênh
    return np.stack([gaussian_filter(a[..., k].astype('float32'), r) for k in range(a.shape[2])], -1)
def no(m, r):
    return maximum_filter(m.astype('uint8'), 2 * r + 1) > 0

def lat(a, cx, cy, r, truc, hong_ngoai=None, tim=26):
    # a lật ngang qua trục truc/2, dời vài điểm cho viền quanh (cx,cy,r) khớp nhất
    H, W = a.shape[:2]; yy, xx = np.mgrid[:H, :W]; d = np.hypot(xx - cx, yy - cy); v = (d > r) & (d < r + 14)
    if hong_ngoai is not None: v &= ~hong_ngoai
    y, x = np.nonzero(v); tot = None
    for dy in range(-tim, tim + 1, 2):
        for dx in range(-tim, tim + 1, 2):
            e = np.abs(a[np.clip(y + dy, 0, H - 1), np.clip(truc - x + dx, 0, W - 1)] - a[y, x]).mean()
            if tot is None or e < tot[0]: tot = (e, dy, dx)
    _, dy, dx = tot; return a[np.clip(yy + dy, 0, H - 1), np.clip(truc - xx + dx, 0, W - 1)]

def sen(f):  # hoa sen hồng mặc định, lấy từ chính khung master
    a = np.asarray(Image.open(f).convert('RGB').crop((1064, 297, 1440, 673))).astype('float32'); yy, xx = np.mgrid[:376, :376]
    d = np.hypot(xx - 340, yy - 325); k = np.clip((54 - d) / 6, 0, 1)[..., None]; ngoai = np.hypot(xx - 188, yy - 188) > 184
    Image.fromarray((a * (1 - k) + lat(a, 340, 325, 54, 376, ngoai) * k).astype('uint8')).crop((8, 8, 368, 368)).resize((480, 480), Image.LANCZOS).save(RA / 'sen.webp', quality=90, method=6)

def nen_sach(f):
    im = Image.open(f).convert('RGBA'); a = np.asarray(im).astype('float32'); rgb, al = a[..., :3], a[..., 3]
    H, W = al.shape; yy, xx = np.mgrid[:H, :W]; L = rgb @ [.299, .587, .114]
    o = np.zeros((H, W), bool)
    for x0, y0, x1, y1, t in [(104, 42, 320, 256, 0), (385, 92, 1000, 250, 62), (1000, 92, 1240, 250, 175), (90, 286, 940, 304, 50), (90, 325, 900, 515, 66), (90, 625, 640, 905, 62)]:
        o[y0:y1, x0:x1] |= (L[y0:y1, x0:x1] > t)
    o = no(o, 7); o[:, :92] = False; o[:46] = False; o[46:116, :116] = False
    tron = (xx - 1252) ** 2 + (yy - 485) ** 2 < 216 ** 2
    tron |= (xx - 1404) ** 2 + (yy - 622) ** 2 < 50 ** 2
    hong = o | tron; nguon = ~hong; nguon[:50] = nguon[:, :50] = False; giu = nguon.astype('float32')[..., None]   # không lấy màu từ khung vàng
    # màu chung của vùng hỏng nội suy từ quanh, rồi rắc lại hạt da lấy từ chỗ sạch
    lam = gc = None
    for r in (14, 40, 110):   # chỗ nào quanh nó còn sạch thì lấy gần, không thì lấy xa hơn
        g = mo(giu, r); q = mo(rgb * giu, r) / np.maximum(g, 1e-4)
        lam = q if lam is None else np.where(gc > .03, lam, q); gc = g if gc is None else np.maximum(gc, g)
    lam = mo(lam, 4)
    sach = rgb[530:620, 130:880]; hat = sach - mo(sach, 6); hat = np.concatenate([hat, hat[::-1]], 0); hat = np.concatenate([hat, hat[:, ::-1]], 1)
    hat = np.tile(hat, (H // hat.shape[0] + 1, W // hat.shape[1] + 1, 1))[:H, :W]
    k = np.maximum(gaussian_filter(hong.astype('float32'), 2), hong)[..., None]
    ra = rgb * (1 - k) + (lam + hat) * k
    # chỗ tích mẫu che trang sách (ngoài vòng ảnh): lấy nửa sách bên trái lật sang, khớp mép rồi hòa
    kk = np.clip((54 - np.hypot(xx - 1404, yy - 622)) / 6, 0, 1)[..., None]; la = lat(rgb, 1404, 622, 54, 2504, hong_ngoai=tron)
    return np.clip(ra * (1 - kk) + la * kk, 0, 255), al

def doi_mau(rgb, toi, sang):
    c = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], 'float32')
    L = (rgb @ [.299, .587, .114]); moc = [0, 52, 92, 150, 255]
    mau = [c(toi) * .22, c(toi) * 1.0, c(sang) * .82, c('#CDAA6A'), c('#FFF0C8')]
    ra = np.stack([np.interp(L, moc, [m[k] for m in mau]) for k in range(3)], -1)
    H, W = L.shape; yy, xx = np.mgrid[:H, :W]; vien = np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy]) < 38   # khung vàng giữ nguyên
    k = gaussian_filter(vien.astype('float32'), 1)[..., None]
    return ra * (1 - k) + rgb * k

def logo():
    a = np.asarray(Image.open(GOC / 'anh-goc/logo-suc-khoe-tinh-thuc-viet/goc-thay-gui.png').convert('RGB')).astype('float32')
    al = np.clip((255 - a.min(-1)) / 120, 0, 1); al[al < .06] = 0
    L = a @ [.299, .587, .114]; yy = np.linspace(0, 1, a.shape[0])[:, None]
    t = np.clip((L - 50) / 170, 0, 1) * .75 + .25 * (1 - yy)
    toi, sang = np.array([190, 138, 72.]), np.array([250, 224, 164.])
    im = Image.fromarray(np.dstack([toi + (sang - toi) * t[..., None], al * 255]).round().astype('uint8'), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())

if __name__ == '__main__':
    rgb, al = nen_sach(sys.argv[1]); RA.mkdir(exist_ok=True)
    sen(sys.argv[1])
    for ten, m in MAU.items():
        b = doi_mau(rgb, *m) if m else rgb
        Image.fromarray(np.dstack([b, al]).clip(0, 255).round().astype('uint8'), 'RGBA').save(RA / f'nen-{ten}.webp', quality=88, method=6)
    l = logo(); l.resize((520, round(520 * l.height / l.width)), Image.LANCZOS).save(RA / 'logo-vang.webp', quality=90, method=6)
    for f in RA.glob('*.webp'): print(f.name, f.stat().st_size // 1024, 'KB')
