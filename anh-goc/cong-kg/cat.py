# Cắt ảnh cho các cánh cổng trang Không gian (10/12/2026). Chỉ cắt vùng không chữ, không mặt người.
from PIL import Image
G = 'site/assets/img/'
O = [('hanh-trinh', 'bia/yogi.jpg', (0, 600, 285, 980)),
     ('minh-tam', 'bia-bo-de.jpg', (416, 100, 866, 700))]
for ten, f, c in O:
    im = Image.open(G + f).convert('RGB').crop(c)
    im.save(f'{G}cong-kg/{ten}.webp', quality=82)
    im.save(f'{G}cong-kg/{ten}.jpg', quality=84)
    print(ten, im.size)
