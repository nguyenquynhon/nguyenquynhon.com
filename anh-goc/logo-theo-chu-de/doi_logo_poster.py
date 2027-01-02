"""Thay logo cũ (hoa hướng dương, vòng Enso, chữ "Đức Nghiêm Trí") trên poster đang hiện ở web (Thầy Nhơn giao 02/01/2027).
Bài của Học viện, nói về Sức khỏe Tỉnh thức: logo "Sức khỏe Tỉnh thức Việt". Sản phẩm của Thầy Nhơn: ấn triện đỏ.
Dùng: python3 -I anh-goc/logo-theo-chu-de/doi_logo_poster.py (cần pillow, numpy). Bao giờ cũng đi từ ảnh gốc, chạy lại nhiều lần không hỏng."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
G = pathlib.Path(__file__).resolve().parents[2]
C, S = G / 'anh-goc/cong-dong', G / 'site/assets/img'
a = np.asarray(Image.open(G / 'anh-goc/logo-suc-khoe-tinh-thuc-viet/goc-thay-gui.png').convert('RGB')).astype(float)
al = np.clip((250 - a.min(2)) / 150, 0, 1)
m = np.clip(np.where(al[..., None] > 0, (a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], .01), 255), 0, 255)
LG = Image.fromarray(np.dstack([m, al * 255]).astype('uint8'), 'RGBA')

def cat(im):
    h = np.asarray(im)[..., 3] > 40
    y, x = np.where(h.any(1))[0], np.where(h.any(0))[0]
    return im.crop((x[0], y[0], x[-1] + 1, y[-1] + 1))

_h = LG.copy(); _h.paste((0, 0, 0, 0), (0, 638, 560, 1024)); _h.paste((0, 0, 0, 0), (1000, 622, 1536, 1024))
HINH = cat(_h.crop((410, 18, 1142, 656)))          # hình người, lá, mặt trời, cờ
_c = LG.copy(); _c.paste((0, 0, 0, 0), (560, 0, 1100, 654))
CHU = cat(_c.crop((0, 625, 1536, 1024)))           # hàng chữ SỨC KHOẺ TỈNH THỨC VIỆT
DU = cat(LG)

def cao(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

def lap(p, x0, y0, x1, y1):
    """Lấp một ô bằng cách nối mềm màu nền bốn phía (giải phương trình Laplace), giữ nền loang tự nhiên."""
    o = p[y0 - 1:y1 + 1, x0 - 1:x1 + 1].copy()
    for c in range(1):                              # viền lấy trung bình 5 điểm bên ngoài để không kéo vệt
        o[0] = p[y0 - 6:y0 - 1, x0 - 1:x1 + 1].mean(0); o[-1] = p[y1 + 1:y1 + 6, x0 - 1:x1 + 1].mean(0)
        o[:, 0] = p[y0 - 1:y1 + 1, x0 - 6:x0 - 1].mean(1); o[:, -1] = p[y0 - 1:y1 + 1, x1 + 1:x1 + 6].mean(1)
    H, W = o.shape[:2]; tx = np.linspace(0, 1, W)[None, :, None]; ty = np.linspace(0, 1, H)[:, None, None]
    o[1:-1, 1:-1] = ((o[:, :1] * (1 - tx) + o[:, -1:] * tx + o[:1] * (1 - ty) + o[-1:] * ty) / 2)[1:-1, 1:-1]
    for _ in range(4000):
        o[1:-1, 1:-1] = (o[:-2, 1:-1] + o[2:, 1:-1] + o[1:-1, :-2] + o[1:-1, 2:]) / 4
    p[y0:y1, x0:x1] = o[1:-1, 1:-1] + np.random.default_rng(1).normal(0, 1.1, (y1 - y0, x1 - x0, 1))

def sua(goc, o, ve, ra):
    im = Image.open(goc).convert('RGB'); p = np.asarray(im).astype(float).copy()
    for r in o: lap(p, *r)
    im = Image.fromarray(np.clip(p, 0, 255).astype('uint8')).convert('RGBA'); ve(im); im = im.convert('RGB')
    for f, rong, q in ra:
        i = im if not rong else im.resize((rong, round(im.height * rong / im.width)), Image.LANCZOS)
        i.save(S / f, quality=q)

def dung(cx, y, h): return lambda im: im.alpha_composite(cao(DU, h), (round(cx - DU.width * h / DU.height / 2), y))
def ngang(x, cy, h, hc):
    def f(im):
        t, c = cao(HINH, h), cao(CHU, hc)
        im.alpha_composite(t, (x, round(cy - h / 2))); im.alpha_composite(c, (x + t.width + round(h * .16), round(cy - hc / 2)))
    return f

PO = [  # tên ảnh ra, ảnh gốc, các ô xóa, cách đặt logo
 ('ktv-k12-2026-poster', 'ktv-k12-2026-poster-da-sua', [(338, 8, 424, 84), (222, 78, 548, 140)], dung(382, 8, 136)),
 ('yoga-phuc-hoi-2026-poster', 'yoga-phuc-hoi-poster-da-sua', [(496, 30, 868, 114)], ngang(512, 72, 92, 62)),
 ('thien-chuong-2026-04-poster', 'thien-chuong-2026-04-poster-da-sua', [(158, 14, 442, 82)], ngang(176, 48, 72, 50)),
 ('vien-quang-2026-10-poster', 'vien-quang-2026-10-poster-goc-thay-gui', [(370, 6, 456, 80), (252, 80, 584, 142)], dung(414, 8, 136)),
 ('son-chau-2026-08-poster', 'son-chau-2026-08-poster-goc-thay-gui', [(550, 10, 650, 98), (406, 98, 792, 168)], dung(599, 12, 152)),
 ('tinh-nghiem-2026-poster', 'tinh-nghiem-2026-poster-goc-thay-gui', [(390, 8, 476, 84), (262, 84, 606, 146)], dung(433, 9, 138)),
 ('phuoc-dien-2026-poster', 'phuoc-dien-2026-poster-goc-thay-gui', [(398, 14, 482, 84), (270, 84, 612, 144)], dung(440, 12, 134)),
]
for ten, goc, o, ve in PO:
    sua(C / f'{goc}.png', o, ve, [(f'cong-dong/{ten}.webp', 0, 90)])

def k1(im):  # dải ruy băng xanh của K1: bỏ tên cũ, hoa cũ; đầu poster đã có logo Học viện
    d = 104; k = 4; n = Image.new('RGBA', (d * k, d * k)); v = ImageDraw.Draw(n)
    v.ellipse((0, 0, d * k - 1, d * k - 1), fill='#D4B36A'); v.ellipse((10, 10, d * k - 11, d * k - 11), fill='#FBF8EF')
    h = cao(HINH, round(d * k * .66)); n.alpha_composite(h, ((d * k - h.width) // 2 + 8, (d * k - h.height) // 2))
    im.alpha_composite(n.resize((d, d), Image.LANCZOS), (1041 - d // 2, 52))

def cot_lac(im):  # sản phẩm của Thầy Nhơn: ấn triện; nhãn dán trên chai là hàng thật nên giữ nguyên
    an = Image.open(G / 'site/assets/an-tam-tai-480.webp').convert('RGBA').resize((92, 92), Image.LANCZOS)
    im.alpha_composite(an, (1012, 22)); v = ImageDraw.Draw(im)
    f = ImageFont.truetype(PHONG, 44); f.set_variation_by_axes([700]); v.text((1122, 18), 'Thầy Nhơn', font=f, fill='#1d3f1c')
    f = ImageFont.truetype(PHONG, 27); f.set_variation_by_axes([600]); v.text((1123, 73), 'Yoga & YHCT', font=f, fill='#2f4a2a')

PHONG = str(pathlib.Path(__file__).parent / 'EBGaramond.ttf')   # giấy phép OFL
sua(G / 'anh-goc/san-pham/cot-lac-poster-da-sua.png', [(978, 24, 1352, 108)], cot_lac,
    [('cot-lac-duong-sinh-1536.webp', 0, 88), ('cot-lac-duong-sinh-800.webp', 800, 86), ('cot-lac-duong-sinh.jpg', 1200, 84)])

# Poster K1 do anh-goc/logo-suc-khoe-tinh-thuc-viet/dat_logo.py dựng; chạy tệp ấy trước, rồi dòng này thay phần trên dải ruy băng
k = S / 'cong-dong/yoga-tri-lieu-k1-2026-poster.webp'
im = Image.open(k).convert('RGB'); p = np.asarray(im).astype(float).copy()
if p[56:96, 966:1112].max() > 150:                  # còn chữ cũ thì mới làm
    for x0, y0, x1, y1 in [(962, 40, 1118, 104), (1004, 104, 1078, 172)]:
        a, b = p[y0 - 3:y0, x0:x1].mean((0, 1)), p[y1:y1 + 3, x0 + 8:x1 - 8].mean((0, 1)); t = np.linspace(0, 1, y1 - y0)[:, None, None]
        p[y0:y1, x0:x1] = a * (1 - t) + b * t
    im = Image.fromarray(p.astype('uint8')).convert('RGBA'); k1(im); im.convert('RGB').save(k, quality=90)
