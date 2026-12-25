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
# Tên và khẩu hiệu ở đầu hình: không vá mờ, thay bằng bầu trời và dãy núi thật (tranh nền Nhân Y Đạo Thầy gửi 18/12)
m = np.zeros((H, W), 'uint8')
for x0, y0, x1, y1 in [(375, 66, 1195, 192), (290, 160, 1262, 182), (530, 8, 830, 80)]:
    m[y0:y1, x0:x1] = 1
a = va(a, cv2.dilate(((sang > 72) & (m > 0)).astype('uint8'), np.ones((13, 13))))
XA = np.array(Image.open(GOC / 'anh-goc/bia/nen-khong-chu/nhan-y-dao-nen-goc-thay-gui.png').convert('RGB'))[:, ::-1].astype('float32')


def muot(x, a0, b0):
    t = np.clip((x - a0) / (b0 - a0), 0, 1)
    return t * t * (3 - 2 * t)


yy, xx = np.mgrid[0:H, 0:W].astype('float32')
troi = cv2.resize(XA[0:225, 0:715], (1000, 265), interpolation=cv2.INTER_CUBIC)  # chỉ phần trời
lop = a.astype('float32').copy()
lop[0:265, 290:1290] = troi * np.interp(np.arange(265), [0, 150, 250], [.44, .56, .74])[:, None, None] + np.array([4, 16, 14])
gon = 26 * np.sin(yy / 23) + 17 * np.sin(yy / 9 + xx / 31) + yy * .12  # mép trời uốn theo tán lá, không thành đường thẳng
mo = muot(xx + gon, 300, 500) * (1 - muot(xx - gon, 1090, 1290)) * (1 - muot(yy, 214, 262))
for cx in (345, 1187):  # chừa vòm hai cổng trên
    mo *= muot(np.hypot(xx - cx, (yy - 335)), 150, 158)
a = (a * (1 - mo[..., None]) + lop * mo[..., None]).clip(0, 255).astype('uint8')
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
# Phía sau người: từng hàng soi gương cảnh hai bên (núi, sương, lối đá, hồ sen) rồi hòa ở giữa, không vá nhòe
hang = np.where(ng[:832].any(axis=1))[0]
trai = np.array([np.where(ng[y])[0][0] for y in hang], 'float32') - 3
phai = np.array([np.where(ng[y])[0][-1] for y in hang], 'float32') + 3
trai, phai = (np.interp(np.arange(842), hang, cv2.GaussianBlur(v[:, None], (0, 0), 5)[:, 0]) for v in (trai, phai))


def soi(d, dai):
    d = d % (2 * dai)
    return np.where(d > dai, 2 * dai - d, d)


bx = xx.copy()
by = xx.copy()
for y in range(842):
    t = xx[y]
    bx[y] = np.where(t > trai[y], trai[y] - soi(t - trai[y], max(60, trai[y] - (505 if y < 440 else 455))), t)
    by[y] = np.where(t < phai[y], phai[y] + soi(phai[y] - t, max(60, (1030 if y < 440 else 1082) - phai[y])), t)
af = a.astype('float32')
T = cv2.remap(af, bx, yy, cv2.INTER_LINEAR)
P = cv2.remap(af, by, yy, cv2.INTER_LINEAR)
g = muot(xx, 735, 815)[..., None]
lap = T * (1 - g) + P * g
b = cv2.GaussianBlur(ng.astype('float32'), (0, 0), 7)
b = np.maximum(b, cv2.erode(ng, np.ones((3, 3))).astype('float32'))[..., None]
a = (a * (1 - b) + lap * b).clip(0, 255).astype('uint8')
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
# Lớp chiều sâu (3D): hai hàng cổng tách thành lớp riêng có nền trong; tranh phía sau được vá chỗ cổng cũ
COT = {
    'trai': [[(196, 432), (196, 418), (207, 416), (201, 300), (206, 282), (222, 246), (252, 212), (292, 193), (345, 188), (398, 193), (440, 212), (470, 246), (486, 282), (493, 300), (489, 416), (497, 418), (497, 432), (449, 434), (449, 640), (400, 640), (400, 500), (230, 434)],
             [(110, 658), (110, 643), (122, 640), (110, 520), (118, 498), (138, 462), (172, 430), (214, 412), (265, 407), (318, 412), (362, 430), (394, 462), (414, 498), (422, 520), (418, 640), (428, 643), (428, 658)],
             [(104, 919), (104, 903), (118, 900), (106, 752), (114, 728), (134, 692), (168, 658), (212, 641), (264, 636), (318, 641), (362, 658), (394, 692), (410, 728), (417, 752), (410, 900), (416, 903), (416, 919)]],
}
COT['phai'] = [[(1035, 434), (1035, 418), (1046, 416), (1038, 300), (1046, 282), (1062, 246), (1092, 212), (1134, 193), (1187, 188), (1240, 193), (1282, 212), (1312, 246), (1326, 282), (1334, 300), (1328, 416), (1339, 418), (1339, 434), (1300, 436), (1130, 500), (1130, 640), (1081, 640), (1081, 436)],
               [(1103, 659), (1103, 643), (1116, 640), (1107, 520), (1114, 498), (1136, 462), (1170, 430), (1212, 411), (1264, 406), (1318, 411), (1362, 430), (1394, 462), (1414, 498), (1423, 520), (1418, 640), (1428, 643), (1428, 659)],
               [(1118, 920), (1118, 903), (1130, 900), (1120, 752), (1128, 728), (1148, 692), (1180, 658), (1222, 640), (1268, 635), (1318, 640), (1358, 658), (1390, 692), (1408, 728), (1422, 752), (1416, 900), (1426, 903), (1426, 920)]]
KHUNG_COT = {'trai': (96, 176, 508, 930), 'phai': (1024, 176, 1440, 930)}
lo = np.zeros((H, W), 'uint8')
for ten, ds in COT.items():
    ma = np.max([np.array(da_giac(nen.size, k, 1.6)) for k in ds], axis=0)
    lo = np.maximum(lo, (ma > 8).astype('uint8'))
    lop = nen.convert('RGBA')
    lop.putalpha(Image.fromarray(ma))
    k = KHUNG_COT[ten]
    lop.crop(k).save(RA / f'cong-cot-{ten}.webp', quality=80, alpha_quality=80, method=6)
nen_co_cong = nen
lo[826:972, 490:1040] = np.maximum(lo[826:972, 490:1040], np.array(da_giac(nen.size, [(500, 900), (520, 850), (560, 836), (970, 836), (1012, 850), (1032, 900), (1012, 950), (970, 966), (560, 966), (520, 950)]))[826:972, 490:1040] // 200)
nen = Image.fromarray(va(np.array(nen), cv2.dilate(lo, np.ones((7, 7))), thu=4))
luu(nen, 'vuon-mt', (1536, 1100), 82)
nen = nen_co_cong
# Cành tre gần mắt nhất: lấy lá trên nền tối của hình dọc
t = np.array(Image.open(O / 'mau-dien-thoai-goc-thay-gui.png').convert('RGB'))[0:330, 0:215].astype('float32')
sg = np.clip((t[..., 1] * 1.0 - t[..., 2] * .55 - 62) / 55, 0, 1) * (1 - np.clip((np.arange(215) - 165) / 45, 0, 1))[None] * (1 - np.clip((np.arange(330) - 190) / 55, 0, 1))[:, None]
la_gan = Image.fromarray(np.dstack([t, sg * 255]).clip(0, 255).astype('uint8'), 'RGBA').resize((430, 660), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
la_gan.save(RA / 'la-tre-gan.webp', quality=76, alpha_quality=70, method=6)

# ---------- Điện thoại ----------
d = np.array(Image.open(O / 'mau-dien-thoai-goc-thay-gui.png').convert('RGB'))
goc_dt = Image.fromarray(d)
H, W = d.shape[:2]
# Phần trên: khoảng vườn giữa hai hàng cổng của tranh máy tính (trời, núi, lối đá, hồ sen), hai mép ghép tre và hiên nhà của hình dọc
A0, A1, CAO = 424, 1106, 836
ty = np.arange(CAO)
gt = np.interp(ty, [0, 165, 205, 425, 445, 640, 660, 836], [424, 424, 505, 505, 455, 455, 440, 440])
gp = np.interp(ty, [0, 165, 205, 425, 445, 640, 660, 836], [1106, 1106, 1028, 1028, 1074, 1074, 1098, 1098])
kx = np.tile(np.arange(A0, A1, dtype='float32'), (CAO, 1))
kx = np.where(kx < gt[:, None], 2 * gt[:, None] - kx, kx)
kx = np.where(kx > gp[:, None], 2 * gp[:, None] - kx, kx).astype('float32')
ky = np.tile(ty[:, None].astype('float32'), (1, A1 - A0))
vuon = cv2.remap(np.array(nen), kx, ky, cv2.INTER_LINEAR)
TC = round(CAO * W / (A1 - A0))
vuon = cv2.resize(vuon, (W, TC), interpolation=cv2.INTER_CUBIC).astype('float32')
yy, xx = np.mgrid[0:TC, 0:W].astype('float32')
le_t = np.interp(yy[:, 0], [110, 200, 225, 335, 360, 400, 440, TC], [150, 150, 106, 106, 140, 140, 34, 34])[:, None]
le_p = np.interp(yy[:, 0], [110, 200, 225, 335, 360, 400, 440, TC], [865, 865, 918, 918, 890, 890, 988, 988])[:, None]
rong = np.interp(yy[:, 0], [200, 225, 335, 360, 400, 440], [34, 9, 9, 24, 24, 14])[:, None]
le = np.maximum(1 - muot(xx, le_t - rong, le_t + rong), muot(xx, le_p - rong, le_p + rong)) * muot(yy, 112, 150)
dt = d[:TC].astype('float32')
la = np.clip((dt[..., 1] - dt[..., 2] - 22) / 40, 0, 1)  # đoạn trên chỉ lấy lá tre và mái hiên, không lấy nền tối quanh lá
la = np.maximum(cv2.GaussianBlur(la, (0, 0), 1.6), muot(xx, 908, 922) * muot(yy + (xx - 915) * .93, 240, 252))
le = le * np.where(yy < 345, la, la + (1 - la) * muot(yy, 345, 420))
vuon = vuon * (1 - le[..., None]) + d[:TC].astype('float32') * le[..., None]
luu(Image.fromarray(vuon.clip(0, 255).astype('uint8')), 'vuon-dt-tren', (1024, 640), 78)
# Phần dưới: suối, sen và đá hai bên; giữa là mặt nước tối cho chữ
m = np.zeros((H, W), 'uint8')
for x0, y0, x1, y1 in [(30, 415, 995, 1095), (330, 340, 690, 1140), (215, 1140, 815, 1285), (120, 1285, 885, 1375), (120, 1375, 915, 1500)]:
    m[y0:y1, x0:x1] = 1
d = va(d, m, thu=8, nhoe=22)
toi = np.interp(np.arange(H), [0, 1080, 1250, 1536], [.92, .92, .8, .35])[:, None, None]
giua = np.exp(-((np.arange(W) - W / 2) / 330.0) ** 4)[None, :, None]
d = (d * (1 - toi * giua) + np.array([15, 50, 37]) * toi * giua).astype('uint8')
luu(Image.fromarray(d).crop((0, 1010, 1024, 1536)), 'vuon-dt-duoi', (1024, 640), 78)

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
