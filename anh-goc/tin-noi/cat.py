"""Cắt ảnh to và ảnh vuông nhỏ (-nho) cho ba tin nổi ở trang chủ (TIN_NOI trong build.py). Chạy: python3 -I anh-goc/tin-noi/cat.py"""
import pathlib
from PIL import Image, ImageDraw, ImageOps
G = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img'
ImageOps.fit(Image.open(G / 'cong-dong/lop-k01-yoga-tri-lieu-2.webp').convert('RGB'), (840, 560), Image.LANCZOS, centering=(.5, .6)).save(G / 'tin-noi/tot-nghiep-k01.webp', quality=80, method=6)
# Tin lớn: bìa trang sự kiện chụp bằng chup_bia_su_kien.js, bỏ hàng ngày giờ ở dưới vì đã viết bằng chữ
Image.open(pathlib.Path(__file__).parent / 'le-tot-nghiep-2027.jpg').crop((0, 0, 1200, 530)).resize((1000, 442), Image.LANCZOS).save(G / 'tin-noi/le-tot-nghiep-2027.webp', quality=84, method=6)

# Tin 1: phần trên tranh chín động tác Thầy gửi 31/12/2026, dưới là năm hình nhỏ cắt từ chính tranh ấy (không lấy chữ trong ô)
t = Image.open(pathlib.Path(__file__).parent / 'chin-dong-tac-thay-gui.jpg')
d = ImageDraw.Draw(t)  # che phần chữ dính ở mép hình nhỏ bằng màu giấy cạnh đó
for o, mau in [((600, 478, 653, 524), (668, 484)), ((1000, 674, 1042, 726), (1050, 684)), ((600, 870, 655, 945), (664, 884)), ((1005, 874, 1034, 990), (1040, 884))]:
    d.rectangle(o, fill=t.getpixel(mau))
k = Image.new('RGB', (959, 639), '#0B2E1C')
k.paste(t.crop((240, 0, 1199, 452)), (0, 0))
for i, (x, y) in enumerate([(232, 474), (614, 480), (1006, 676), (627, 872), (1012, 878)]):
    o, m = t.crop((x, y, x + 160, y + 150)), Image.new('L', (640, 600), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 639, 599), 88, fill=255)
    k.paste(o, (33 + i * 183, 470), m.resize((160, 150), Image.LANCZOS))
k.resize((840, 560), Image.LANCZOS).save(G / 'tin-noi/chin-dong-tac.webp', quality=84, method=6)

# Ảnh vuông nhỏ ở các hàng tiêu đề
for ten, anh, o in [('chin-dong-tac', t, (985, 165, 1199, 379)), ('tot-nghiep-k01', Image.open(G / 'tin-noi/tot-nghiep-k01.webp'), (510, 110, 840, 440)), ('le-tot-nghiep-2027', Image.open(G / 'su-kien/yoga-an-binh.webp'), None)]:
    ImageOps.fit((anh.crop(o) if o else anh).convert('RGB'), (200, 200), Image.LANCZOS).save(G / f'tin-noi/{ten}-nho.webp', quality=82, method=6)
