"""Tách hai hình trang bìa Thầy gửi 25/12/2026 thành từng lớp cho trang chủ "Sáu cánh cửa".

Chạy: python3 anh-goc/trang-chu/tach_hinh.py   (cần Pillow, numpy, opencv-python-headless)
- Xóa chữ in sẵn (tên, khẩu hiệu, nhãn sáu cổng, nút): chữ trên web là chữ thật (HTML).
- Bỏ nhân vật vẽ trong hình; chân dung là ảnh thật Thầy gửi 21/12 đã tách nền (chan-dung-tach-nen.png).
- Cổng Đào tạo và Phụng sự: thay cảnh dựng bằng ảnh thật (lớp Yoga trị liệu K01; khóa học tại chùa Sơn Châu).
Muốn thay ảnh hai cổng này: đổi ANH_THAT rồi chạy lại, sau đó chạy python3 build.py.
"""
import pathlib
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

O = pathlib.Path(__file__).resolve().parent
GOC = O.parents[1]
RA = GOC / 'site/assets/img/trang-chu'
ANH_THAT = {  # (file, khung cắt x0 y0 x1 y1)
    'dao-tao': (GOC / 'anh-goc/cong-dong/lop-k01-yoga-tri-lieu-4-goc-thay-gui.jpg', (0, 600, 1400, 1660)),
    'phung-su': (GOC / 'anh-goc/cong-dong/son-chau-2026-08-poster-goc-thay-gui.png', (262, 473, 742, 821)),
}


def va(anh, mat_na, thu=1, nhoe=0):
    """Vá vùng mat_na bằng nền chung quanh; thu>1 thì vá trên bản nhỏ cho mềm."""
    h, w = mat_na.shape
    nho = cv2.resize(anh, (w // thu, h // thu), interpolation=cv2.INTER_AREA)
    mn = (cv2.resize(mat_na, (w // thu, h // thu), interpolation=cv2.INTER_AREA) > 0).astype('uint8')
    lap = cv2.resize(cv2.inpaint(nho, mn, 5, cv2.INPAINT_TELEA), (w, h), interpolation=cv2.INTER_CUBIC)
    if nhoe:
        lap = cv2.GaussianBlur(lap, (0, 0), nhoe)
    a = cv2.GaussianBlur((mat_na > 0).astype('float32'), (0, 0), 2 if thu == 1 else 5)[..., None]
    if thu == 1:
        a = np.maximum(a, (mat_na > 0).astype('float32')[..., None])
    return (anh * (1 - a) + lap * a).astype('uint8')


def luu(im, ten, rongs, q=80):
    for r in rongs:
        b = im.resize((r, round(im.height * r / im.width)), Image.LANCZOS) if r != im.width else im
        b.save(RA / f'{ten}-{r}.webp', quality=q, method=6)


def da_giac(size, diem, mem=1.2):
    m = Image.new('L', (size[0] * 2, size[1] * 2))
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in diem], fill=255)
    return m.resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(mem))


# ---------- Máy tính ----------
a = np.array(Image.open(O / 'mau-may-tinh-goc-thay-gui.png').convert('RGB'))
H, W = a.shape[:2]
sang = a.mean(axis=2)
# Tên và khẩu hiệu ở đầu hình
m = np.zeros((H, W), 'uint8')
for x0, y0, x1, y1 in [(375, 66, 1195, 192), (290, 160, 1262, 182), (530, 8, 830, 80)]:
    m[y0:y1, x0:x1] = 1
m = cv2.dilate(((sang > 72) & (m > 0)).astype('uint8'), np.ones((13, 13)))
a = va(a, m)
a[60:186, 500:1040] = cv2.GaussianBlur(a, (0, 0), 6)[60:186, 500:1040]
# Nhãn sáu cổng và nút
m = np.zeros((H, W), 'uint8')
for x0, y0, x1, y1 in [(248, 354, 462, 409), (1075, 350, 1292, 407), (168, 580, 392, 637), (1152, 582, 1378, 632), (175, 832, 384, 890), (1162, 830, 1372, 891), (545, 858, 1000, 942)]:
    m[y0 + 14:y1, x0:x1] = 1
    m[y0:y0 + 14, x0 + 24:x1 - 14] = 1  # chừa hai góc bo của bảng gỗ
m = cv2.dilate(((sang < 165) & (m > 0)).astype('uint8'), np.ones((9, 9)))
a = va(a, m)
# Bỏ nhân vật vẽ
ng = np.zeros((H, W), 'uint8')
ng[222:842, 588:984] = (np.array(Image.open(O / 'nguoi-ve-may-tinh.png')) > 20)[222:842, 588:984]
ng = cv2.dilate(ng, np.ones((17, 17)))
giu = a[832:].copy()
ng[832:, 480:1050] = 1  # không để màu vàng của nút lan lên nền
a = va(a, ng, thu=4, nhoe=6)
a[838:] = giu[6:]
nen = Image.fromarray(a)
# Hai cổng dùng ảnh thật
VOM = {
    'dao-tao': ([(150, 845), (150, 752), (155, 738), (161, 720), (177, 700), (197, 680), (212, 670), (238, 660), (260, 657), (300, 657), (330, 669), (348, 680), (367, 700), (378, 720), (385, 738), (387, 752), (387, 845)],
                [(146, 905), (146, 848), (155, 836), (168, 829), (190, 826), (270, 824.5), (350, 826), (372, 829), (388, 838), (395, 850), (395, 905)]),
    'phung-su': ([(1147, 845), (1147, 752), (1149, 738), (1158, 720), (1172, 700), (1192, 680), (1207, 670), (1232, 660), (1252, 656), (1283, 656), (1322, 669), (1338, 680), (1358, 700), (1371, 720), (1379, 738), (1386, 750), (1386, 845)],
                 [(1140, 905), (1140, 846), (1150, 834), (1164, 828), (1186, 825), (1264, 822.5), (1344, 825), (1366, 828), (1380, 836), (1389, 848), (1389, 905)]),
}
for ten, (vom, bang) in VOM.items():
    f, khung = ANH_THAT[ten]
    x0, x1 = min(p[0] for p in vom), max(p[0] for p in vom)
    y0 = int(min(p[1] for p in vom))
    anh = Image.open(f).convert('RGB').crop(khung)
    r = x1 - x0
    anh = anh.resize((r, round(anh.height * r / anh.width)), Image.LANCZOS)
    lop = nen.copy()
    lop.paste(anh, (x0, y0))
    lom = da_giac(nen.size, vom)
    lom_np = np.array(lom).astype('float32') / 255 * (1 - np.array(da_giac(nen.size, bang, .8)).astype('float32') / 255)
    bong = cv2.GaussianBlur(np.array(lom).astype('float32') / 255, (0, 0), 6)[..., None]  # tối dần sát khung gỗ
    n, l = np.array(nen).astype('float32'), np.array(lop).astype('float32') * np.clip(.35 + .7 * bong, 0, 1)
    nen = Image.fromarray((n * (1 - lom_np[..., None]) + l * lom_np[..., None]).astype('uint8'))
luu(nen, 'vuon-mt', (1536, 1100), 82)

# ---------- Điện thoại ----------
d = np.array(Image.open(O / 'mau-dien-thoai-goc-thay-gui.png').convert('RGB'))
goc_dt = Image.fromarray(d)
H, W = d.shape[:2]
m = np.zeros((H, W), 'uint8')
for x0, y0, x1, y1 in [(165, 0, 1024, 108), (125, 100, 915, 335), (30, 415, 995, 1095), (330, 340, 690, 1140), (215, 1140, 815, 1285), (120, 1285, 885, 1375), (120, 1375, 915, 1500)]:
    m[y0:y1, x0:x1] = 1
d = va(d, m, thu=8, nhoe=22)
toi = np.interp(np.arange(H), [0, 230, 470, 760, 1080, 1250, 1536], [.96, .9, .1, .55, .92, .8, .35])[:, None, None]
giua = np.exp(-((np.arange(W) - W / 2) / 330.0) ** 4)[None, :, None]  # chỉ làm tối phần giữa, chừa tre, hiên nhà, sen, suối
giua = np.maximum(giua, (np.arange(H) < 110)[:, None, None])
d = (d * (1 - toi * giua) + np.array([15, 50, 37]) * toi * giua).astype('uint8')
nen = Image.fromarray(d)
luu(nen.crop((0, 0, 1024, 900)), 'vuon-dt-tren', (1024, 640), 78)
luu(nen.crop((0, 1010, 1024, 1536)), 'vuon-dt-duoi', (1024, 640), 78)

# ---------- Sáu cổng cho điện thoại (hình riêng, chữ viết bằng HTML) ----------
for ten, khung in {'triet-ly': (64, 446, 346, 568), 'nen-tang': (682, 446, 958, 568), 'cham-soc': (66, 680, 350, 778), 'tu-cham-soc': (676, 680, 960, 778)}.items():
    luu(goc_dt.crop(khung).resize((420, round(420 * (khung[3] - khung[1]) / (khung[2] - khung[0]))), Image.LANCZOS), f'cong-{ten}', (420,), 80)
for ten, (f, khung) in ANH_THAT.items():
    luu(Image.open(f).convert('RGB').crop(khung), f'cong-{ten}', (420,), 80)

# ---------- Chân dung thật ----------
cd = Image.open(O / 'chan-dung-tach-nen.png')
for r in (686, 480):
    b = cd.resize((r, round(cd.height * r / cd.width)), Image.LANCZOS)
    b.save(RA / f'chan-dung-{r}.webp', quality=86, method=6)
print({p.name: p.stat().st_size // 1024 for p in sorted(RA.glob('*')) if 'o-' not in p.name})
