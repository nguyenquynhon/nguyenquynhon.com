"""Cắt ảnh to và ảnh vuông nhỏ (-nho) cho ba tin nổi ở trang chủ (TIN_NOI trong build.py). Chạy: python3 -I anh-goc/tin-noi/cat.py"""
import pathlib
from PIL import Image, ImageOps
G = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img'
k01 = Image.open(G / 'cong-dong/tot-nghiep-k01-2026-trao-chung-nhan.webp').convert('RGB')  # ảnh trao chứng nhận Thầy gửi 31/12/2026
k01.crop((160, 480, 1680, 1266)).resize((1199, 620), Image.LANCZOS).save(G / 'tin-noi/tot-nghiep-k01.webp', quality=88, method=6)
# Tin lớn: phần trên tranh bìa Thầy gửi 31/12/2026, dừng trước hàng ngày giờ và đồng hồ vẽ sẵn. Giữ nguyên cỡ gốc cho nét
Image.open(pathlib.Path(__file__).parent / 'bia-le-tot-nghiep-thay-gui.jpg').crop((0, 0, 1199, 620)).save(G / 'tin-noi/le-tot-nghiep-2027.webp', quality=92, method=6)

# Chín động tác buổi sáng (Thầy dặn 31/12/2026: không phải trước khi ngủ, không dùng cảnh ngủ đêm). Tám hình động tác, bỏ số 5 vì tranh khác bài
D = [Image.open(G / f'chin-dong-tac/{i}.webp').convert('RGB') for i in (1, 2, 3, 4, 6, 7, 8, 9)]
k = Image.new('RGB', (1199, 620), '#0B2E1C')
for n, a in enumerate(D):
    k.paste(ImageOps.fit(a, (296, 307), Image.LANCZOS, centering=(.5, .3)), (n % 4 * 301, n // 4 * 313))
k.save(G / 'tin-noi/chin-dong-tac-sang.webp', quality=90, method=6)

# Ảnh vuông nhỏ ở các hàng tiêu đề
for ten, anh, o in [('chin-dong-tac-sang', D[0], None), ('tot-nghiep-k01', k01, (455, 830, 1345, 1720)), ('le-tot-nghiep-2027', Image.open(G / 'su-kien/yoga-an-binh.webp'), None)]:
    ImageOps.fit((anh.crop(o) if o else anh).convert('RGB'), (288, 288), Image.LANCZOS).save(G / f'tin-noi/{ten}-nho.webp', quality=90, method=6)
