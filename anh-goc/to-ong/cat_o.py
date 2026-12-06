# Cắt 6 ảnh nền cho tổ ong Bản đồ (trang chủ) từ các tranh bìa sẵn có, chỉ lấy phần hình, không lấy chữ.
from PIL import Image
G = 'site/assets/img/'
O = [('khong-gian', 'bia/yogi.jpg', (0, 725, 285, 995)),
     ('phap-lanh', 'phap-lanh/pl-bia.jpg', (920, 22, 1600, 722)),
     ('nhan-y-dao', 'bia/nhan-y-dao.jpg', (560, 528, 1199, 765)),
     ('hoc-vien', 'hoc-vien/hv-bia.jpg', None),
     ('cong-dong', 'bia/cong-tu.jpg', (80, 505, 1000, 960)),
     ('thanh-vien', 'bia/thanh-vien.jpg', (380, 425, 820, 700))]
for ten, f, c in O:
    im = Image.open(G + f).convert('RGB')
    if c is None:
        w, h = im.size; c = (int(w*.45), 0, w, h)
    im = im.crop(c)
    im.thumbnail((480, 480), Image.LANCZOS)
    im.save(f'{G}to-ong/{ten}.webp', quality=80)
    im.save(f'{G}to-ong/{ten}.jpg', quality=82)
    print(ten, im.size)
