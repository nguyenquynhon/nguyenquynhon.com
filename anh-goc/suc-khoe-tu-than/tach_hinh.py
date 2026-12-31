"""Tách tranh "Sức khỏe tự thân" Thầy Nhơn gửi 31/12/2026: python3 anh-goc/suc-khoe-tu-than/tach_hinh.py (cần opencv-python-headless, potracer)
Xóa chữ, vòng tròn, khung in sẵn để làm cảnh nền (dọc cho điện thoại, ngang cho máy tính); chép nét chữ tiêu đề và các biểu tượng trong tranh thành SVG.
Chữ trên trang là HTML. Ra site/assets/img/suc-khoe-tu-than/ và net.json (build.py đọc)."""
import json
import pathlib
import cv2
import numpy as np
import potrace
G = pathlib.Path(__file__).parent
RA = G.parents[1] / 'site/assets/img/suc-khoe-tu-than'
goc = cv2.imread(str(G / 'mau-goc-thay-gui.png'))[..., :3]
H, W = goc.shape[:2]

# ---- 1. Cảnh nền: vùng có chữ, vòng, khung ở mỗi hàng được thay bằng màu trời, núi, nước nối êm từ hai bên
VUNG = [(16, 150, 415, 615), (150, 305, 128, 925), (300, 405, 205, 830), (395, 490, 355, 675), (480, 570, 225, 800), (565, 860, 50, 978), (850, 1050, 108, 905), (1040, 1075, 146, 872), (1075, 1105, 160, 856), (1105, 1130, 180, 838), (1130, 1160, 212, 806), (1155, 1200, 325, 700), (1192, 1385, 42, 985), (1385, 1505, 165, 885)]
m = np.zeros((H, W), np.float32)
nen = goc.astype(np.float32).copy()
mo = cv2.GaussianBlur(goc, (0, 0), 7).astype(np.float32)
trai, phai = np.full(H, W), np.zeros(H, int)
for a, b, l, r in VUNG:
    m[a:b, l:r] = 1
    trai[a:b], phai[a:b] = np.minimum(trai[a:b], l), np.maximum(phai[a:b], r)
SUONG = np.array([222, 238, 236], np.float32)  # màu sương (BGR) làm dịu phần giữa
doc = cv2.GaussianBlur(mo, (0, 0), sigmaX=4, sigmaY=34)
doc[560:] = cv2.GaussianBlur(mo[560:], (0, 0), sigmaX=4, sigmaY=70)
for i in np.flatnonzero(phai):
    l, r = trai[i], phai[i]
    t = np.linspace(0, 1, r - l)[:, None]
    t = t * t * (3 - 2 * t)
    x = np.abs(np.linspace(-1, 1, r - l))[:, None]
    k = (1 - x ** 6) * min(max((i - 380) / 200, 0), 1)  # gần mép giữ màu thật, vào trong thì êm dần
    ma = np.clip((1 - x) * 6, 0, 1)
    gan = mo[i, max(l - 10, 0)] * (1 - t) + mo[i, min(r + 10, W - 1)] * t
    xa = doc[i, max(l - 10, 0)] * (1 - t) + doc[i, min(r + 10, W - 1)] * t
    nen[i, l:r] = (gan * (1 - ma) + xa * ma) * (1 - .5 * k) + SUONG * .5 * k
nen = cv2.GaussianBlur(nen, (0, 0), 14)
mm = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13))), (0, 0), 7)[..., None]
canh = (goc * (1 - mm) + nen * mm).clip(0, 255).astype(np.uint8)


def ghi(ten, a, cl=84):
    cv2.imwrite(str(RA / ten), a, [cv2.IMWRITE_WEBP_QUALITY, cl])


ghi('canh-doc.webp', canh)

# ---- 2. Cảnh ngang: nền mờ kéo rộng, bốn góc (tre, lá, đá, sen) giữ đúng cỡ
hsv = cv2.cvtColor(canh, cv2.COLOR_BGR2HSV)
vat = np.zeros((H, W), np.uint8)
xanh = ((hsv[..., 1] > 95) & (hsv[..., 0] > 14) & (hsv[..., 0] < 75)).astype(np.uint8) | (hsv[..., 2] < 90).astype(np.uint8)
xanh[560:] = 0
xanh[400:, 200:] = 0
xanh[:, 420:800] = 0
vat |= xanh


def cat(x0, y0, x1, y1, vien):
    """Tách vật bằng grabCut trong khung, trả mặt nạ mềm cỡ cả tranh."""
    k = np.full((H, W), cv2.GC_BGD, np.uint8)
    k[y0:y1, x0:x1] = cv2.GC_PR_BGD
    for poly in vien:
        cv2.fillPoly(k, [np.array(poly)], cv2.GC_PR_FGD)
    cv2.grabCut(canh, k, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    return ((k == 1) | (k == 3)).astype(np.uint8)


da = cat(0, 1030, 210, 1210, [[(30, 1140), (60, 1050), (110, 1050), (140, 1130), (205, 1165), (200, 1205), (0, 1205), (0, 1140)]])
sen = cat(795, 1030, W, 1215, [[(800, 1170), (870, 1070), (945, 1035), (1023, 1070), (1023, 1210), (960, 1210), (850, 1190)]])
vat |= da | sen
la = np.zeros((H, W), np.uint8)
la[970:1130, :75] = 1
da2 = np.zeros((H, W), np.uint8)
da2[1375:, :175] = 1
da2[1160:1300, 940:] = 1
sach = cv2.inpaint(canh, cv2.dilate(vat | la | da2, np.ones((13, 13))), 9, cv2.INPAINT_TELEA)
sach = cv2.GaussianBlur(sach, (0, 0), 5)
NW, NH = 2000, 940
ngang = cv2.resize(sach[150:1500], (NW, NH), interpolation=cv2.INTER_CUBIC).astype(np.float32)


def dan(mat, x0, y0, x1, y1, tx, ty, co, mem=1.2):
    """Dán phần vật (x0..x1, y0..y1) vào cảnh ngang ở (tx, ty), phóng co lần."""
    a = cv2.GaussianBlur(mat.astype(np.float32), (0, 0), mem)[y0:y1, x0:x1]
    p = canh[y0:y1, x0:x1].astype(np.float32)
    s = (int((x1 - x0) * co), int((y1 - y0) * co))
    a, p = cv2.resize(a, s, interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None], cv2.resize(p, s, interpolation=cv2.INTER_CUBIC)
    X0, Y0, X1, Y1 = max(tx, 0), max(ty, 0), min(tx + s[0], NW), min(ty + s[1], NH)
    a, p = a[Y0 - ty:Y1 - ty, X0 - tx:X1 - tx], p[Y0 - ty:Y1 - ty, X0 - tx:X1 - tx]
    ngang[Y0:Y1, X0:X1] = ngang[Y0:Y1, X0:X1] * (1 - a) + p * a


dan(xanh, 0, 0, 380, 540, 0, -10, 1.15)
dan(xanh, 820, 0, W, 140, NW - 250, 0, 1.25)
dan(da, 0, 1030, 215, 1215, 0, NH - 255, 1.4, 2)
dan(sen, 795, 1030, W, 1215, NW - 330, NH - 300, 1.45, 1.6)
ghi('canh-ngang.webp', ngang.clip(0, 255).astype(np.uint8))


# ---- 3. Nét chữ tiêu đề, biểu tượng, người ngồi thiền: dò nét thành SVG
def net(x0, y0, x1, y1, nguong=None, bo=6, xoa=(), tranh=None, kenh=2):
    v = (goc if tranh is None else tranh)[y0:y1, x0:x1].copy()
    for a, b, c, d in xoa:
        v[b - y0:d - y0, a - x0:c - x0] = (225, 245, 252)
    L = 6
    g = cv2.resize(v, None, fx=L, fy=L, interpolation=cv2.INTER_CUBIC)[..., kenh]  # kênh đỏ: nét xanh tối, nền ngà sáng
    g = cv2.GaussianBlur(g, (0, 0), L * .35)
    ng = nguong or cv2.threshold(g, 0, 255, cv2.THRESH_OTSU)[0]
    d = []
    f = lambda p: f'{p.x / L:.1f} {p.y / L:.1f}'
    for c in potrace.Bitmap(g > ng).trace(turdsize=bo * L * L, opttolerance=.6):
        s = 'M' + f(c.start_point)
        for q in c.segments:
            s += f'L{f(q.c)}L{f(q.end_point)}' if q.is_corner else f'C{f(q.c1)} {f(q.c2)} {f(q.end_point)}'
        d.append(s + 'z')
    return [x1 - x0, y1 - y0, ''.join(d)]


NET = {'tieu-de': net(136, 160, 918, 304, 150, 40), 'hoi-tho': net(460, 424, 580, 520), 'tam-hon': net(156, 586, 268, 662), 'van-dong': net(768, 584, 886, 680), 'duong-sinh': net(238, 894, 362, 984), 'an-uong': net(668, 890, 774, 986),
       'khoe': net(144, 1222, 206, 1290), 'an-tam': net(326, 1226, 410, 1288), 'nang-luong': net(546, 1226, 596, 1288), 'chu-dong': net(786, 1220, 868, 1286)}
# ---- 4. Tranh thứ hai "Hơi thở" + "Thân, Tâm, Trí không tách rời": bốn góc cảnh, hình cô gái đặt tay lên ngực bụng, biểu tượng
g2 = cv2.imread(str(G / 'mau-hoi-tho-goc-thay-gui.png'))[..., :3]
N2 = lambda *a, **k: net(*a, tranh=g2, **k)
tim = g2.copy()
cv2.ellipse(tim, (643, 1218), (30, 40), 0, 0, 360, (30, 70, 60), -1)  # lấp trái tim sáng để dò được nguyên dáng người
NET.update({'td-hoi-tho': N2(322, 132, 728, 252, 140, 40), 'td-ba': N2(232, 790, 806, 866, 140, 40), 'gio': N2(148, 134, 300, 258), 'phoi': N2(412, 334, 500, 420, 175, kenh=1), 'sen': N2(410, 440, 506, 510), 'nao': N2(412, 536, 508, 616),
            'gian': N2(98, 1106, 182, 1202), 'met': N2(576, 970, 706, 1064), 'yen': net(572, 1152, 704, 1278, 190, tranh=tim), 'la-doi': N2(926, 930, 990, 966)})
(G / 'net.json').write_text(json.dumps(NET, separators=(',', ':')))

giay = np.array([238, 246, 251], np.float32)  # màu giấy (BGR) của trang: #FBF6EE


def goc_canh(ten, x0, y0, x1, y1, tan):
    """Một góc cảnh, mép trong suốt dần. tan = (trái, trên, phải, dưới) số điểm tan mép."""
    p = g2[y0:y1, x0:x1].astype(np.float32)
    h, w = p.shape[:2]
    # càng giống màu giấy càng trong, để đặt lên nền nào cũng liền
    lech = np.abs(p - giay).max(2)
    a = np.clip((lech - 6) / 42, 0, 1)
    p = giay + (p - giay) / np.maximum(a, .12)[..., None]
    X, Y = np.meshgrid(np.arange(w), np.arange(h))
    if ten == 'goc-tre.webp':
        a[(X > 138) & (Y > 126)] = 0  # chừa biểu tượng gió in sẵn
    if ten == 'goc-sen.webp':
        a = a * np.clip(X / (50 + 85 * np.clip((Y - 90) / 40, 0, 1)), 0, 1)
    for d, k in zip((X, Y, w - 1 - X, h - 1 - Y), tan):
        if k:
            a = a * np.clip(d / k, 0, 1)
    cv2.imwrite(str(RA / ten), np.dstack([p.clip(0, 255), a * 255]).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 84])


goc_canh('goc-tre.webp', 0, 0, 216, 245, (0, 0, 55, 40))
goc_canh('goc-nui.webp', 745, 20, W, 262, (40, 10, 0, 30))
goc_canh('goc-sen.webp', 884, 1384, W, H, (20, 40, 0, 0))
goc_canh('goc-nui-duoi.webp', 700, 1315, W, 1386, (90, 14, 0, 20))

# hình cô gái trong vòng tròn nét cọ: ngoài vòng thì trong suốt
x0, y0, x1, y1 = 2, 262, 396, 654
p = g2[y0:y1, x0:x1].astype(np.float32)
X, Y = np.meshgrid(np.arange(x1 - x0), np.arange(y1 - y0))
r = np.hypot(X - 197, Y - 196)
a = np.clip((np.abs(p - giay).max(2) - 8) / 60, 0, 1)
a = np.where(r < 165, 1, a)
a[(p[..., 2] > 110) & (p[..., 1] < 90) & (Y > 350)] = 0  # góc dải đỏ in sẵn
a[(X > 236) & (Y < 70) & (r > 158)] = 0  # góc dải vàng in sẵn
a[(r > 197)] = 0
a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .8)
q = giay + (p - giay) / np.maximum(a, .15)[..., None]
q = np.where((r < 163)[..., None], p, q)
anh = np.dstack([q.clip(0, 255), a * 255]).astype(np.uint8)
cv2.imwrite(str(RA / 'tho.webp'), cv2.resize(anh, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC), [cv2.IMWRITE_WEBP_QUALITY, 86])

# vệt cọ đỏ: đổi màu từ vệt cọ xanh có sẵn của trang sự kiện
co = cv2.imread(str(G.parents[1] / 'site/assets/img/su-kien/co-xanh.webp'), -1).astype(np.float32)
l = co[..., :3].mean(2, keepdims=True) / max(co[..., :3][co[..., 3] > 200].mean(), 1)
for ten, mau in (('co-do', (34, 30, 140)), ('co-la', (38, 78, 20))):
    cv2.imwrite(str(RA / f'{ten}.webp'), np.dstack([(np.array(mau, np.float32) * (.55 + .45 * l)).clip(0, 255), co[..., 3]]).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])

# hình mặt trước các trụ cột: ảnh có sẵn đặt trong đúng vòng nét cọ của hình trên. (tên, ảnh, tâm ảnh theo % rộng, cao)
nen = cv2.imread(str(RA / 'tho.webp'), cv2.IMREAD_UNCHANGED)
h, w = nen.shape[:2]
R, cx, cy = 262, w // 2, h // 2
X, Y = np.meshgrid(np.arange(w), np.arange(h))
r = np.hypot(X - cx, Y - cy)
b_, g_, r_ = (nen[:, :, i].astype(int) for i in range(3))
nen[(r > R) & ((b_ + g_ + r_ > 420) | (g_ < r_)) & (Y > h * .6)] = 0  # chỉ giữ nét cọ xanh, bỏ mép ảnh cũ
nen[..., 3] = (nen[..., 3] * np.where((r > R) & (X > cx), np.clip((h * .7 - Y) / 130, 0, 1), 1)).astype(np.uint8)  # nét cọ bên phải mờ dần, bỏ phần dính ảnh cũ
trong = np.clip(R - r, 0, 2)[cy - R:cy + R, cx - R:cx + R] / 2
for ten, anh, tx, ty in (('van-dong', 'chin-dong-tac/ngoi-yen', .52, .47), ('an-uong', 'tru-cot/an-uong', .5, .5), ('tam-hon', 'goc-thien-tap/bai-12-720', .5, .62)):
    v = nen.copy()
    f = cv2.imread(str(RA.parent / f'{anh}.webp'))[:, :, :3]
    k = 540 / min(f.shape[:2])
    f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA)
    nx, ny = (int(np.clip(f.shape[i] * t, R, f.shape[i] - R)) for i, t in ((1, tx), (0, ty)))
    v[r < R + 2] = 0
    v[cy - R:cy + R, cx - R:cx + R][trong > 0] = np.dstack([f[ny - R:ny + R, nx - R:nx + R], trong * 255])[trong > 0]
    cv2.imwrite(str(RA / f'{ten}.webp'), v, [cv2.IMWRITE_WEBP_QUALITY, 86])
