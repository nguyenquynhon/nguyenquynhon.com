# Cắt ảnh cho cánh cổng các menu Thực hành, Học viện, Cộng đồng (11/12/2026). Chỉ cắt vùng không chữ, không thấy rõ mặt người.
from PIL import Image
G = 'site/assets/img/'
O = [('phap-lanh', 'phap-lanh/pl-bia.jpg', (1000, 40, 1600, 722)),
     ('nguyen-lanh', 'bia/loi-nguyen.jpg', (268, 1000, 818, 1448)),
     ('huyet-lanh', 'huyet/bach-hoi.webp', None),
     ('yoga-tri-lieu', 'phap-lanh/pl-cong-tu.jpg', (130, 40, 560, 395)),
     ('yhct', 'bia/nhan-y-dao.jpg', (965, 400, 1199, 770)),
     ('online', 'bia/hoc-online.jpg', (0, 860, 340, 1200)),
     ('sach-san-pham', 'duong-mia-thao-duoc-800.webp', (180, 0, 630, 450)),
     ('cham-soc', 'bia/nhan-y-dao.jpg', (0, 520, 420, 775)),
     ('nhat-ky', 'bia/cong-tu.jpg', (60, 520, 1000, 1000)),
     ('thanh-vien', 'bia/thanh-vien.jpg', (400, 450, 820, 700)),
     ('thu-vien', 'bia/hoc-online.jpg', (820, 1010, 1199, 1312))]
for ten, f, c in O:
    im = Image.open(G + f).convert('RGB')
    if c: im = im.crop(c)
    im.save(f'{G}cong-kg/{ten}.webp', quality=82)
    im.save(f'{G}cong-kg/{ten}.jpg', quality=84)
    print(ten, im.size)

# Menu Sức khỏe (11/12/2026): cổng Sản phẩm = chai Cốt Lạc Dưỡng Sinh.
for ten, f, c in [('san-pham', 'cot-lac-duong-sinh.jpg', (150, 30, 585, 760))]:
    im = Image.open(G + f).convert('RGB').crop(c)
    im.save(f'{G}cong-kg/{ten}.webp', quality=82)
    im.save(f'{G}cong-kg/{ten}.jpg', quality=84)
    print(ten, im.size)

# Cổng Thải độc (11/12/2026): góc thảo dược, nước ép trên poster Thanh lọc Gan – Đường ruột (không có mặt người).
for ten, f, c in [('thai-doc', 'thanh-loc-gan-duong-ruot.jpg', (0, 548, 340, 720))]:
    im = Image.open(G + f).convert('RGB').crop(c)
    im.save(f'{G}cong-kg/{ten}.webp', quality=82)
    im.save(f'{G}cong-kg/{ten}.jpg', quality=84)
    print(ten, im.size)

# Trang Thắp đèn Minh Tâm (Thầy 11/12/2026: ba thẻ sinh động, có chiều sâu): cắt từ tranh Lời Nguyện và tranh 5 bước (không chữ, không thấy mặt).
                  ('mt-tinh-tam', 'bia/minh-tam-5-buoc.jpg', (480, 585, 730, 905)),
                  ('mt-biet-on', 'bia/loi-nguyen.jpg', (300, 1010, 780, 1330))]:
    im = Image.open(G + f).convert('RGB').crop(c)
    im.save(f'{G}cong-kg/{ten}.webp', quality=82)
    im.save(f'{G}cong-kg/{ten}.jpg', quality=84)
    print(ten, im.size)
