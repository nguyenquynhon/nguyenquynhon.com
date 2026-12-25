"""Tranh "Chăm sóc & Dưỡng sinh" (Thầy gửi 25/12/2026): lấy cảnh ở giữa (mặt trời, vòng tròn, cầu tre, suối), xóa chữ in sẵn vì chữ trên web viết bằng HTML.
Hai cổng dùng ảnh thật: Thầy Nhơn chăm sóc, và ảnh ba sản phẩm đang bán.
Chạy: python3 anh-goc/cham-soc-duong-sinh/tach_hinh.py"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
D = pathlib.Path(__file__).parent
IMG = D.parents[1] / 'site/assets/img'
RA = IMG / 'cham-soc-duong-sinh'
RA.mkdir(parents=True, exist_ok=True)
goc = Image.open(D / 'cham-soc-duong-sinh-goc-thay-gui.png').convert('RGB')
a = np.asarray(goc).astype(np.float32)


def xoa_chu(vung, nguong):
    """Nét chữ tối trên nền sáng: bỏ nét rồi loang màu nền xung quanh vào."""
    x0, y0, x1, y1 = min(x for x, _ in vung), min(y for _, y in vung), max(x for x, _ in vung), max(y for _, y in vung)
    trong = Image.new('L', (x1 - x0, y1 - y0))
    ImageDraw.Draw(trong).polygon([(x - x0, y - y0) for x, y in vung], fill=255)
    trong = np.asarray(trong) > 0
    o = a[y0:y1, x0:x1]
    m = Image.fromarray(((o.mean(2) < nguong) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
    giu = np.asarray(m) == 0
    kq, con = o.copy(), ~giu & trong
    for r in (4, 9, 20, 45):
        nhan = np.exp(-np.arange(-2 * r, 2 * r + 1) ** 2 / (2 * r * r))
        doc = lambda k: np.apply_along_axis(lambda v: np.convolve(v, nhan, 'full')[2 * r:-2 * r], 0, k)
        mo = lambda k: doc(doc(k).T).T / nhan.sum() ** 2
        w = mo(giu * 1.0)
        du = con & (w > .06)
        for c in range(3):
            kq[..., c][du] = (mo(o[..., c] * giu) / np.maximum(w, 1e-4))[du]
        con &= ~du
    kq[~giu & trong] += np.random.default_rng(5).normal(0, 1.6, (int((~giu & trong).sum()), 1))
    a[y0:y1, x0:x1] = kq


xoa_chu([(424, 366), (600, 366), (600, 470), (585, 481), (440, 481), (426, 471)], 205)  # Hiểu mình · Biết chăm sóc · Sống tỉnh thức
xoa_chu([(452, 794), (584, 794), (632, 835), (632, 872), (424, 872), (424, 832)], 172)  # Học cách tự chăm sóc
# hai cổng in sẵn lấn vào cảnh giữa: soi gương hàng cây bên cạnh để lấp
X0, X1 = 342, 684
TRAI = [(336, 342), (346, 349), (362, 355), (400, 358), (440, 357), (470, 354), (478, 356), (486, 370), (494, 381), (510, 394), (526, 403), (550, 406), (590, 409), (682, 408)]
PHAI = [(340, 684), (360, 668), (470, 664), (482, 664), (496, 650), (510, 632), (530, 618), (560, 611), (590, 609), (660, 610), (690, 613)]
for y in range(336, 676):
    t = int(np.interp(y, *zip(*TRAI)))
    p = int(np.interp(y, *zip(*PHAI)))
    if t > X0:
        a[y, X0:t] = a[y, t:2 * t - X0][::-1]
    if p < X1:
        a[y, p:X1] = a[y, 2 * p - X1:p][::-1]
# góc trên lan can cầu: soi gương phần cây ngay phía trên
for x in [*range(X0, 424), *range(602, X1)]:
    lan = int(np.interp(x, [342, 357, 392, 442, 582, 632, 672, 684], [738, 729, 704, 686, 686, 704, 727, 736]))
    if lan > 676:
        a[676:lan, x] = a[676 - (lan - 676):676, x][::-1]
sach = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def ghi(ten, anh, rong, q=80):
    anh = anh.resize((rong, round(anh.height * rong / anh.width)), Image.LANCZOS)
    anh.save(RA / f'{ten}.webp', quality=q, method=6)
    print(ten, anh.size, (RA / f'{ten}.webp').stat().st_size // 1024, 'KB')


ghi('vong', sach.crop((X0, 252, X1, 600)), 684)
ghi('cau', sach.crop((X0, 600, X1, 1010)), 684)
ghi('nen-mo', sach.filter(ImageFilter.GaussianBlur(16)), 300, 60)

# Cổng trái: ảnh thật, lấy Thầy Nhơn và người được chăm sóc, bỏ người xung quanh
ghi('tay-thay', Image.open(IMG / 'cham-soc-vai.jpg').convert('RGB').crop((40, 0, 800, 606)), 760)

# Cổng phải: ba sản phẩm thật, mép hòa vào nhau
RUOU = Image.open(IMG / 'cot-lac-duong-sinh.jpg').convert('RGB')
MIA = Image.open(IMG / 'duong-mia-thao-duoc.jpg').convert('RGB')
SIRO = Image.open(IMG / 'siro-atiso-do.jpg').convert('RGB')
kho = Image.new('RGB', (760, 606))
for anh, khung, x, w in [(MIA, (400, 170, 850, 570), 190, 380), (RUOU, (262, 0, 602, 740), 0, 250), (SIRO, (178, 640, 660, 1312), 480, 280)]:
    manh = ImageOps.fit(anh.crop(khung), (w, 606), Image.LANCZOS)
    m = np.ones((606, w), np.float32)
    doc = np.linspace(0, 1, 40)
    if x > 400:
        m[:, :40] *= doc
    if x == 0:
        m[:, -40:] *= doc[::-1]
    kho.paste(manh, (x, 0), Image.fromarray((m * 255).astype(np.uint8)))
ghi('san-pham', kho, 760)
# hình vuông nhỏ trên nút và hình đầu trang của từng sản phẩm
for ten, anh, khung in [('ruou', RUOU, (222, 290, 602, 670)), ('duong-mia', MIA, (380, 150, 880, 650)), ('siro', SIRO, (150, 660, 690, 1200))]:
    vuong = anh.crop(khung)
    ghi(ten, vuong, 400)
    ghi(ten + '-nho', vuong, 120)
