"""Video "1 phút tĩnh tâm" (Thầy 14/12/2026, học bố cục video thở mẫu Thầy gửi, tự vẽ lại):
Bản đang dùng trên web (Thầy 14/12/2026): --nhip 4-2-6 --lan 5 (12 giây × 5 = 60 giây).
nền đêm xanh rêu, mặt trời ở giữa đầy dần ánh vàng khi hít vào 4 giây, cạn dần khi thở ra 6 giây,
một đốm sáng đi quanh vòng tròn (nửa trái = hít vào, nửa phải = thở ra), chữ pha + số đếm, 6 nhịp = 60 giây.
Không nhạc, không nín thở. Khổ dọc 9:16 để đăng được cả reel.
KHUÔN DÙNG LẠI: Thầy cho số giây nào thì đổi tham số, không sửa mã.
  --nhip 4-6      hít 4, thở ra 6 (2 số)      --nhip 4-7-8   hít 4, giữ 7, thở ra 8 (3 số)
  --nhip 4-4-4-4  hít, giữ, thở ra, nghỉ (4 số)  --lan 6  số nhịp   --ten "1 phút tĩnh tâm"   --ra tho-1-phut
Chạy: python3 -I anh-goc/video/tao_video_tho.py <thư mục phông> [--nhip 4-2-6] [--lan 5] [--ten ...] [--ra ...] [--thu]
Phông (Google Fonts): CormorantGaramond[wght].ttf, CormorantGaramond-Italic[wght].ttf, BeVietnamPro-Light.ttf, BeVietnamPro-Regular.ttf.
Ra: site/assets/video/tho-1-phut.mp4 + tho-1-phut.jpg (ảnh bìa)."""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '/tmp/font'
W, H, FPS = 720, 1280, 30
def tham(ten, mac):
    return sys.argv[sys.argv.index(ten) + 1] if ten in sys.argv else mac

SO_GIAY = [float(x) for x in tham('--nhip', '4-6').split('-')]
KHOA = {2: ['hit', 'tho'], 3: ['hit', 'giu', 'tho'], 4: ['hit', 'giu', 'tho', 'nghi']}[len(SO_GIAY)]
PHA = list(zip(KHOA, SO_GIAY))
NHIP = int(tham('--lan', '6'))
TEN = tham('--ten', '1 phút tĩnh tâm')
RA = tham('--ra', 'tho-1-phut')
CHU_KY = sum(SO_GIAY)
TONG = NHIP * CHU_KY
NHAN = {'hit': 'Hít vào', 'giu': 'Giữ nhẹ' if len(SO_GIAY) > 2 and SO_GIAY[1] <= 3 else 'Giữ hơi', 'tho': 'Thở ra', 'nghi': 'Nghỉ'}
LOI = {'hit': 'đón hơi thở mới vào thân', 'giu': 'lắng yên, không gắng sức', 'tho': 'buông nhẹ mọi căng thẳng', 'nghi': 'nghỉ trong khoảng lặng'}
def gs(x): return f'{x:g}'

VANG, VANG_NHAT, NGA, MO = (232, 184, 92), (255, 226, 150), (244, 237, 223), (170, 176, 168)


def phong(ten, co, nang=None):
    f = ImageFont.truetype(os.path.join(F, ten), co)
    if nang:
        try: f.set_variation_by_axes([nang])
        except Exception: pass
    return f

F_NHAN = phong('BeVietnamPro-Regular.ttf', 17)
F_TIEU = phong('CormorantGaramond[wght].ttf', 58, 600)
F_PHU = phong('BeVietnamPro-Light.ttf', 19)
F_CANH = phong('BeVietnamPro-Regular.ttf', 18)
F_PHA = phong('BeVietnamPro-Regular.ttf', 20)
F_SO = phong('CormorantGaramond[wght].ttf', 92, 600)
F_NGHIENG = phong('CormorantGaramond-Italic[wght].ttf', 30, 500)
F_TEN = phong('BeVietnamPro-Regular.ttf', 18)

CX, CY = W // 2, 560          # tâm vòng
RV, RM = 236, 118             # bán kính vòng đi của đốm sáng, bán kính mặt trời

# ---- Nền: xanh rêu đêm, sáng nhẹ quanh tâm, vài hạt sao mờ (vẽ một lần)
def tao_nen():
    nen = Image.new('RGB', (W // 4, H // 4))
    px = nen.load()
    for y in range(H // 4):
        for x in range(W // 4):
            d = math.hypot(x * 4 - CX, (y * 4 - CY) * 0.8) / 900
            k = max(0.0, 1 - d)
            px[x, y] = (int(6 + 16 * k * k), int(14 + 26 * k * k), int(12 + 20 * k * k))
    nen = nen.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
    d = ImageDraw.Draw(nen); rd = random.Random(7)
    for _ in range(90):
        x, y = rd.randrange(W), rd.randrange(H); a = rd.randint(30, 90)
        d.point((x, y), fill=(a, a, int(a * .9)))
    return nen

NEN = tao_nen()
LOGO = Image.open(os.path.join(GOC, 'site/assets/logo-tre-trang.png')).convert('RGBA')
LOGO.thumbnail((66, 66), Image.LANCZOS)

# ---- Mặt trời: đĩa vàng đầy (gradient) và đĩa đêm, vẽ một lần
def dia(mau_tren, mau_duoi):
    g = Image.new('RGB', (2 * RM, 2 * RM))
    dg = ImageDraw.Draw(g)
    for y in range(2 * RM):
        k = y / (2 * RM)
        dg.line((0, y, 2 * RM, y), fill=tuple(int(a + (b - a) * k) for a, b in zip(mau_tren, mau_duoi)))
    return g

VANG_DIA = dia((255, 228, 140), (205, 140, 40))
DEM_DIA = dia((22, 34, 52), (10, 16, 28))
TRON = Image.new('L', (2 * RM, 2 * RM), 0)
ImageDraw.Draw(TRON).ellipse((0, 0, 2 * RM - 1, 2 * RM - 1), fill=255)


def em(k):
    return 0.5 - 0.5 * math.cos(math.pi * min(max(k, 0.0), 1.0))


def mat_troi(muc, t):
    """muc 0..1: mực vàng dâng trong đĩa, mặt nước gợn sóng."""
    m = Image.new('L', (2 * RM, 2 * RM), 0)
    if muc > 0.002:
        y0 = 2 * RM * (1 - muc)
        bien = 5 * math.sin(math.pi * muc)  # sóng lặng khi đầy hoặc cạn
        diem = [(x, y0 + bien * math.sin(x / 26 + t * 2.4)) for x in range(0, 2 * RM + 6, 6)]
        ImageDraw.Draw(m).polygon(diem + [(2 * RM, 2 * RM), (0, 2 * RM)], fill=255)
    m = ImageChops.multiply(m, TRON)
    o = Image.composite(VANG_DIA, DEM_DIA, m).convert('RGBA')
    o.putalpha(TRON)
    return o


def diem_vong(goc):
    """goc 0 = đáy vòng, tăng theo chiều kim đồng hồ: trái lên đỉnh (π) rồi phải xuống đáy (2π)."""
    return CX - RV * math.sin(goc), CY + RV * math.cos(goc)


def cung(d, a0, a1, mau, rong):
    if a1 <= a0: return
    n = max(2, int((a1 - a0) * 60))
    d.line([diem_vong(a0 + (a1 - a0) * i / n) for i in range(n + 1)], fill=mau, width=rong, joint='curve')


def chu(d, xy, s, f, mau, a=255, neo='mm', gian=0):
    if gian:
        s = (' ' * gian).join(s)
    d.text(xy, s, font=f, fill=mau + (int(a),), anchor=neo)


def khung(t):
    u = t % CHU_KY; nhip = min(int(t // CHU_KY) + 1, NHIP)
    n = len(PHA); dau = 0.0
    for i, (pha, giay) in enumerate(PHA):
        if u < dau + giay or i == n - 1: break
        dau += giay
    k = min((u - dau) / giay, 1.0); con = max(1, math.ceil(dau + giay - u - 1e-6))
    muc = {'hit': em(k), 'giu': 1.0, 'tho': 1 - em(k), 'nghi': 0.0}[pha]
    if pha == 'giu' and 'tho' not in KHOA[:i]: muc = 1.0
    if pha == 'nghi': muc = 0.0
    goc = 2 * math.pi * (i + k) / n
    anh = NEN.copy().convert('RGBA')

    # Hào quang và tia sáng theo mực vàng (vẽ 1/4 rồi làm nhòe)
    s = muc ** 1.5
    q = Image.new('L', (W // 4, H // 4), 0); dq = ImageDraw.Draw(q)
    cx, cy = CX / 4, CY / 4
    if s > 0.01:
        for tia in range(28):
            a = tia * 2 * math.pi / 28 + t * 0.05
            dai = (RM / 4) * (1.25 + 0.55 * (0.5 + 0.5 * math.sin(tia * 2.7)))
            dq.line((cx + RM / 4 * .9 * math.cos(a), cy + RM / 4 * .9 * math.sin(a), cx + dai * math.cos(a), cy + dai * math.sin(a)), fill=int(150 * s), width=2)
        r2 = RM / 4 * 1.35
        dq.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=int(120 * s))
    q = q.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    sang = Image.new('RGBA', (W, H), (255, 205, 120, 0)); sang.putalpha(q)
    anh = Image.alpha_composite(anh, sang)

    lop = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lop)
    # Vòng đi: nét mờ cả vòng; nửa đã đi sáng vàng
    d.ellipse((CX - RV, CY - RV, CX + RV, CY + RV), outline=(200, 200, 190, 70), width=2)
    for j in range(i):   # các chặng đã qua: sáng dịu
        cung(d, 2 * math.pi * j / n, 2 * math.pi * (j + 1) / n, VANG + (max(60, int(200 - 110 * (j + 1) / n - 40 * k)),), 4)
    cung(d, 2 * math.pi * i / n, goc, VANG + (240,), 4)
    for j in range(n):   # mốc chuyển chặng
        x, y = diem_vong(2 * math.pi * j / n); d.ellipse((x - 5, y - 5, x + 5, y + 5), outline=NGA + (160,), width=2)
    # Nhãn các chặng, chặng đang thở sáng vàng
    for j, (kh, gi) in enumerate(PHA):
        chu(d, (W * (j + 0.5) / n, CY + RV + 50), f'{NHAN[kh]} · {gs(gi)} giây', F_CANH, VANG if j == i else MO, 250 if j == i else 190)
    anh = Image.alpha_composite(anh, lop)

    # Đốm sáng đi trên vòng
    x, y = diem_vong(goc)
    q = Image.new('L', (W // 4, H // 4), 0)
    ImageDraw.Draw(q).ellipse((x / 4 - 6, y / 4 - 6, x / 4 + 6, y / 4 + 6), fill=210)
    q = q.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    sang = Image.new('RGBA', (W, H), (255, 230, 170, 0)); sang.putalpha(q)
    anh = Image.alpha_composite(anh, sang)
    d = ImageDraw.Draw(anh)
    d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 246, 220, 255))

    # Mặt trời
    anh.alpha_composite(mat_troi(muc, t), (CX - RM, CY - RM))
    d.ellipse((CX - RM - 2, CY - RM - 2, CX + RM + 2, CY + RM + 2), outline=VANG + (int(120 + 120 * muc),), width=2)

    # Đầu trang
    lop = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lop)
    chu(d, (CX, 96), 'ĐỨC NGHIÊM TRÍ', F_NHAN, VANG, 240, gian=0)
    chu(d, (CX, 156), TEN, F_TIEU, NGA)
    d.line((CX - 18, 198, CX + 18, 198), fill=VANG + (180,), width=1)
    chu(d, (CX, 226), 'Thở chậm. Lắng lòng. Trở về.', F_PHU, MO, 230)

    # Pha, số đếm, lời dẫn, thanh tiến trình
    chu(d, (CX, 930), '   '.join(' '.join(w) for w in NHAN[pha].upper().split()), F_PHA, VANG, 240)
    # số đếm sáng ở đầu mỗi giây rồi dịu lại như mẫu
    nhay = 1 - (u % 1.0)
    chu(d, (CX, 1000), str(con), F_SO, NGA, 120 + 135 * nhay ** 0.6)
    chu(d, (CX, 1072), LOI[pha], F_NGHIENG, MO, 235)
    d.line((CX - 80, 1112, CX + 80, 1112), fill=(200, 200, 190, 60), width=2)
    d.line((CX - 80, 1112, CX - 80 + 160 * (u / CHU_KY), 1112), fill=VANG + (230,), width=2)
    chu(d, (CX, 1140), f'Nhịp {nhip} / {NHIP}', F_CANH, MO, 200)
    anh = Image.alpha_composite(anh, lop)
    # Chân: logo + tên
    anh.alpha_composite(LOGO, (CX - LOGO.width // 2, 1166))
    d = ImageDraw.Draw(anh)
    chu(d, (CX, 1252), 'Nguyễn Quý Nhơn', F_TEN, NGA, 220)
    anh = anh.convert('RGB')
    mo = min(1.0, t / 0.6, (TONG - t) / 0.8)
    if mo < 1:
        anh = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), anh, max(mo, 0))
    return anh


def main():
    ra = os.path.join(GOC, 'site/assets/video'); os.makedirs(ra, exist_ok=True)
    mp4 = os.path.join(ra, RA + '.mp4')
    khung(SO_GIAY[0] + 0.3).save(os.path.join(ra, RA + '.jpg'), quality=82)
    if '--thu' in sys.argv:
        for t in (0.8, 2.0, 3.9, 5.0, 7.0, 9.6, CHU_KY + 1): khung(t).save(f'/tmp/thu-{t}.jpg', quality=85)
        return
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '26', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', mp4],
                         stdin=subprocess.PIPE)
    for i in range(int(TONG * FPS)):
        p.stdin.write(khung(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print('đã tạo', mp4, os.path.getsize(mp4) // 1024, 'KB')


main()
