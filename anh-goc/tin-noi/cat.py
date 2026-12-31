"""Cắt ảnh to và ảnh vuông nhỏ (-nho) cho ba tin nổi ở trang chủ (TIN_NOI trong build.py). Chạy: python3 -I anh-goc/tin-noi/cat.py"""
import pathlib
from PIL import Image, ImageOps
G = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img'
k01 = Image.open(G / 'cong-dong/tot-nghiep-k01-2026-trao-chung-nhan.webp').convert('RGB')  # ảnh trao chứng nhận Thầy gửi 31/12/2026
k01.crop((160, 480, 1680, 1266)).resize((1199, 620), Image.LANCZOS).save(G / 'tin-noi/tot-nghiep-k01.webp', quality=88, method=6)
# Tin lớn: phần trên tranh bìa Thầy gửi 31/12/2026, dừng trước hàng ngày giờ và đồng hồ vẽ sẵn. Giữ nguyên cỡ gốc cho nét
Image.open(pathlib.Path(__file__).parent / 'bia-le-tot-nghiep-thay-gui.jpg').crop((0, 0, 1199, 620)).save(G / 'tin-noi/le-tot-nghiep-2027.webp', quality=92, method=6)

# Chín động tác: phần trên tranh Thầy gửi 31/12/2026, nối thêm dải xanh cho đủ tỉ lệ (chỉ hiện hình to khi lễ tốt nghiệp đã qua)
t = Image.open(pathlib.Path(__file__).parent / 'chin-dong-tac-thay-gui.jpg')
k = Image.new('RGB', (959, 496), '#0B2E1C')
k.paste(t.crop((240, 0, 1199, 452)), (0, 0))
k.save(G / 'tin-noi/chin-dong-tac.webp', quality=90, method=6)

# Ảnh vuông nhỏ ở các hàng tiêu đề
for ten, anh, o in [('chin-dong-tac', t, (985, 165, 1199, 379)), ('tot-nghiep-k01', k01, (455, 830, 1345, 1720)), ('le-tot-nghiep-2027', Image.open(G / 'su-kien/yoga-an-binh.webp'), None)]:
    ImageOps.fit((anh.crop(o) if o else anh).convert('RGB'), (288, 288), Image.LANCZOS).save(G / f'tin-noi/{ten}-nho.webp', quality=90, method=6)
