"""Cắt 8 biểu tượng cánh cổng từ tranh "Con đường Tỉnh thức Yogi" (Thầy gửi 06/12/2026) → site/assets/img/cong/cong-N.webp (160px)."""
from PIL import Image
im = Image.open('anh-goc/bia/yogi-goc-thay-gui.png').convert('RGB')
T = [(387, 945, 50), (493, 864, 44), (405, 777, 44), (302, 705, 42), (365, 637, 41), (420, 573, 39), (477, 517, 37), (535, 447, 52)]
for i, (x, y, r) in enumerate(T, 1):
    im.crop((x - r, y - r, x + r, y + r)).resize((160, 160), Image.LANCZOS).save(f'site/assets/img/cong/cong-{i}.webp', quality=85, method=6)
