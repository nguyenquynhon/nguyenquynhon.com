# Xuất 2 tranh nền không chữ (Thầy gửi 18/12/2026) + ảnh cắt cho điện thoại. Chạy: python3 -I anh-goc/bia/nen-khong-chu/xuat.py
import os
from PIL import Image
G = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(G, '..', '..', '..', 'site', 'assets', 'img')
def luu(im, ten, w=None, jpg=True):
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    p = os.path.join(R, ten); os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p + '.webp', quality=82, method=6)
    if jpg: im.save(p + '.jpg', quality=84, optimize=True, progressive=True)
for k, dt in (('hieu-minh', 390), ('nhan-y-dao', 780)):
    im = Image.open(os.path.join(G, f'{k}-nen-goc-thay-gui.png')).convert('RGB')
    luu(im, f'bia/{k}-nen'); luu(im, f'bia/{k}-nen-900', 900, False)
    luu(im.crop((0, 0, 1200, dt)), f'bia/{k}-nen-dt', 800)
im = Image.open(os.path.join(G, 'hieu-minh-nen-goc-thay-gui.png')).convert('RGB')
for i, x in enumerate((226, 596, 966), 1):
    luu(im.crop((x - 104, 396, x + 104, 604)), f'loi-mo/hm-tron-{i}', 160)
im = Image.open(os.path.join(G, 'nhan-y-dao-nen-goc-thay-gui.png')).convert('RGB')
luu(im.crop((22, 940, 330, 1270)), 'loi-mo/nyd-thien', 240)
# Ảnh Thầy (ảnh duy nhất được giữ ở Lời mở), cắt từ tranh Hiểu mình cũ
im = Image.open(os.path.join(R, 'bia', 'hieu-minh.jpg')).convert('RGB')
luu(im.crop((10, 130, 400, 530)), 'loi-mo/quy-nhon-hieu-minh', 390)
