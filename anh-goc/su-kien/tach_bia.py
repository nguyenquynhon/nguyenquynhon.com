"""Tách cảnh nền và vật trang trí từ mẫu trang bìa Thầy Nhơn gửi 31/12/2026: xóa hết chữ, nút, logo in sẵn để chữ thật nằm lên trên.
Mẫu gốc ở thư mục tệp dự án: su-kien/bia/mau-thay-gui.png.   python3 -I anh-goc/su-kien/tach_bia.py <mẫu>   (cần numpy, opencv, pillow)"""
import pathlib, sys
import cv2, numpy as np
R = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img/su-kien'
G = cv2.imread(sys.argv[1]).astype(np.float32); H, W = G.shape[:2]


def lap(im, trong):
    """Lấp vùng trống bằng màu lan dần từ mép vào (thu nhỏ từng nấc rồi phóng lại), hợp với sương mờ."""
    def di(c, w):
        if min(w.shape) <= 3: return c / np.maximum(w, 1e-4)[..., None]
        d = cv2.resize(di(cv2.pyrDown(c), cv2.pyrDown(w)), (w.shape[1], w.shape[0]), interpolation=cv2.INTER_CUBIC)
        k = np.clip(w, 0, 1)[..., None]
        v = c + (1 - k) * d; ho = k < .999
        for _ in range(24): v = np.where(ho, cv2.blur(v, (3, 3)) * (1 - k) + c, v)
        return v
    w = (1 - trong).astype(np.float32)
    return di((im * w[..., None]).astype(np.float32), w)


def vung(*o, no=0):
    m = np.zeros((H, W), np.float32)
    for x0, y0, x1, y1 in o: cv2.rectangle(m, (x0 - no, y0 - no), (x1 + no, y1 + no), 1, -1)
    return m


def on(cao, rong, ngang, doc, hat):
    """Nhiễu mềm, kéo dài theo chiều ngang: gợn nước, sương."""
    n = cv2.GaussianBlur(np.random.default_rng(hat).normal(0, 1, (cao, rong)).astype(np.float32), (0, 0), sigmaX=ngang, sigmaY=doc)
    return n / n.std()


tren = vung((496, 14, 704, 190), (240, 186, 926, 262), (232, 250, 1000, 400), (900, 218, 1078, 380), (142, 262, 256, 424), (946, 380, 1036, 540), (112, 392, 1000, 625),
            (284, 610, 936, 850), (300, 836, 926, 966), (350, 952, 950, 1052))
duoi = vung((168, 1080, 1054, 1220), (276, 1210, 942, 1292))
# Mặt đá dưới thanh bốn mục: lấy vân đá còn thấy ở mép trái, soi gương nối sang phải
da = G.copy(); vien = G[1108:1222, 4:166]; hang = np.concatenate([vien[:, ::-1], vien, vien[:, ::-1]], 1)[:, :390]
da[1108:1222, 168:558] = hang; da[1080:1108, 168:558] = hang[27::-1]
S = lap(G, np.maximum(tren, duoi))
x = np.arange(W)[None, :, None]; y = np.arange(H)[:, None, None]
k = np.clip((545 - x - (y - 1080) * .15) / 60, 0, 1) * np.clip((y - 1078) / 10, 0, 1) * np.clip((x - 164) / 14, 0, 1) * np.clip((1206 - y) / 46, 0, 1)  # chân đá tan dần xuống nước, không để lộ mép vuông
S = S * (1 - k) + da * k
# Gợn nước cho phần mặt hồ được lấp
gon = on(H, W, 22, 1.6, 5) * 5 + on(H, W, 60, 4, 6) * 5
nuoc = np.clip((y[..., 0] - 800) / 200, 0, 1) * np.maximum(tren, duoi) * (1 - k[..., 0])
that = G[1086:1296, 1058:1194]; that = that - cv2.GaussianBlur(that, (0, 0), 26); o = np.concatenate([that, that[:, ::-1]] * 5, 1)[:, -(1194 - 300):]
van = np.zeros_like(G); van[1086:1296, 300:1194] = o; van[876:1086, 300:1194] = o[::-1] * np.linspace(0, .8, 210)[:, None, None]
van[:, 280:400] *= np.linspace(0, 1, 120)[None, :, None]  # vân nước hiện dần từ bờ đá ra
S = S + van * cv2.GaussianBlur(nuoc.astype(np.float32), (0, 0), 8)[..., None] * .8  # vân nước thật lấy từ góc phải mặt hồ
S = S + (gon * cv2.GaussianBlur(nuoc.astype(np.float32), (0, 0), 6))[..., None]
m = cv2.GaussianBlur(np.maximum(tren, duoi), (0, 0), 1.5)[..., None]
S = np.clip(S + np.random.default_rng(3).normal(0, 1.2, (H, W, 1)) * m, 0, 255)


def suong(im, cx, cy, rx, ry, dam):
    """Sương sáng sau chữ: màu ngà, đậm ở giữa, tan dần ra mép."""
    h, w = im.shape[:2]; X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    k = np.clip(1.25 - np.hypot((X - cx) / rx, (Y - cy) / ry), 0, 1); k = (k * k * (3 - 2 * k) * dam)[..., None]
    may = 1 + on(h, w, w / 14, h / 30, 9)[..., None] * .06
    return np.clip(im * (1 - np.clip(k * may, 0, 1)) + np.array([232, 249, 254]) * np.clip(k * may, 0, 1), 0, 255).astype(np.uint8)


luu = lambda ten, im, q=80: cv2.imwrite(str(R / ten), im, [cv2.IMWRITE_WEBP_QUALITY, q])
# Bản dọc cho điện thoại: giữ hai mép tranh, bỏ bớt khoảng giữa, hai nửa tan vào nhau
n, ph = 410, 120
t = np.clip((np.arange(700) - (n - ph)) / ph, 0, 1); t = (t * t * (3 - 2 * t))[None, :, None]
tr, ph_ = np.zeros((H, 700, 3)), np.zeros((H, 700, 3)); tr[:, :n] = S[:, :n]; ph_[:, 700 - n:] = S[:, W - n:]
D = cv2.resize((tr * (1 - t) + ph_ * t).astype(np.float32), (1080, 2024), interpolation=cv2.INTER_LANCZOS4)
luu('bia-doc.webp', suong(D, .5, .30, .60, .42, .9))
# Bản ngang cho máy tính: hai mép giữ nguyên, khoảng sương và mặt hồ ở giữa kéo rộng ra
CR, CC = 2100, 1148; ti = H / CC
o = np.interp(np.arange(W), [0, 470, 560, 690, 760, W], [1, 1, 5, 5, 1, 1]); o = cv2.GaussianBlur(o.astype(np.float32)[None], (0, 0), 22)[0]
thieu = CR * ti - W; o = 1 + (o - 1) * thieu / (o - 1).sum(); vt = np.concatenate([[0], np.cumsum(o)])[:-1]
mx = np.interp(np.arange(CR) * ti, vt, np.arange(W)).astype(np.float32)
Ng = cv2.remap(S.astype(np.float32), np.tile(mx, (CC, 1)), np.tile((np.arange(CC) * ti).astype(np.float32)[:, None], (1, CR)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
if len(sys.argv) > 2: cv2.imwrite(sys.argv[2], np.clip(Ng, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 88])  # cảnh không sương, dùng cho ảnh chia sẻ
luu('bia-ngang.webp', suong(np.clip(Ng, 0, 255), .5, .36, .40, .60, .88))


# Vật trang trí tách rời, nền trong suốt
def tach(ten, x0, y0, x1, y1, chac=None, bo=None, vang=False):
    k = G[y0:y1, x0:x1].astype(np.uint8); nen = S[y0:y1, x0:x1]
    if vang:  # cành lá vàng: lấy theo độ vàng
        lab = cv2.cvtColor(k, cv2.COLOR_BGR2LAB).astype(np.float32); a = np.clip((lab[..., 2] - 128 - 17) / 16, 0, 1)
        if x0 < 500: a[:, 232 - x0:] *= np.arange(y0, y1)[:, None] > 392  # bỏ nét chữ L nằm sát cành
        sl, nh, tk, _ = cv2.connectedComponentsWithStats((a > .3).astype(np.uint8)); giu = np.isin(nh, [i for i in range(1, sl) if tk[i, 4] > 45]).astype(np.uint8)
        a = a * cv2.dilate(giu, np.ones((3, 3), np.uint8))
    else:
        mm = np.full(k.shape[:2], cv2.GC_PR_BGD, np.uint8); mm[[0, -1]] = 0; mm[:, [0, -1]] = 0
        cv2.fillPoly(mm, [np.array(chac) - (x0, y0)], cv2.GC_PR_FGD)
        for b in bo or []: mm[max(0, b[1] - y0):max(0, b[3] - y0), max(0, b[0] - x0):max(0, b[2] - x0)] = 0
        cv2.grabCut(k, mm, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
        a = np.isin(mm, (1, 3)).astype(np.uint8)
        sl, nh, tk, _ = cv2.connectedComponentsWithStats(a); a = np.isin(nh, [i for i in range(1, sl) if tk[i, 4] > 60]).astype(np.float32)
        a = cv2.GaussianBlur(a, (0, 0), .9); a = np.clip((a - .35) / .5, 0, 1)
    ra = np.dstack([k.astype(np.float32), a * 255]); ra = cv2.resize(ra, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    luu(ten, np.clip(ra, 0, 255).astype(np.uint8), 88)


tach('mu.webp', 904, 222, 1078, 378, [(912, 235), (990, 228), (1066, 262), (1046, 300), (1044, 368), (1012, 366), (1018, 300), (948, 292)], [(904, 300, 1008, 378)])
tach('la-vang-trai.webp', 146, 266, 250, 422, vang=True)
tach('la-vang-phai.webp', 948, 384, 1034, 540, vang=True)
tach('coi-thuoc.webp', 118, 434, 300, 562, [(124, 520), (150, 445), (216, 470), (250, 470), (270, 438), (290, 446), (280, 474), (296, 482), (284, 538), (214, 544), (196, 556)])


def vet_co(ten, rong, cao, mau, hat):
    """Vệt cọ tự vẽ làm nền chữ: hai đầu xơ, mép hơi gợn, vân theo chiều kéo cọ."""
    Y, X = np.mgrid[0:cao, 0:rong].astype(np.float32); g = np.random.default_rng(hat)
    muot = lambda n, s: (lambda v: v / np.abs(v).max())(cv2.GaussianBlur(g.normal(0, 1, (1, n)).astype(np.float32), (0, 0), s)[0])
    tren_, duoi_ = cao * (.09 + .05 * muot(rong, 40) + .02 * muot(rong, 5)), cao * (.91 + .05 * muot(rong, 55) + .02 * muot(rong, 5))
    trai, phai = rong * (.045 + .035 * muot(cao, 9) + .018 * muot(cao, 2)), rong * (.955 + .035 * muot(cao, 9) + .018 * muot(cao, 2))
    a = np.clip((Y - tren_) / 2 + .5, 0, 1) * np.clip((duoi_ - Y) / 2 + .5, 0, 1) * np.clip((X - trai[:, None]) / 5 + .5, 0, 1) * np.clip((phai[:, None] - X) / 5 + .5, 0, 1)
    van = on(cao, rong, 90, 1.2, hat) * 5 + on(cao, rong, 30, 14, hat + 1) * 3
    luu(ten, np.dstack([np.clip(np.array(mau, np.float32) + van[..., None], 0, 255), a * 255]).astype(np.uint8), 82)


vet_co('co-xanh.webp', 1200, 260, (52, 78, 22), 11); vet_co('co-vang.webp', 1200, 150, (150, 214, 240), 21)
