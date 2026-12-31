"""Ba cổng có người trên trang chủ (Thầy Nhơn góp ý 31/12/2026): lùi khung ra xa cho có tiền cảnh, người, hậu cảnh; màu đưa về tông xanh rêu, gỗ, vàng ấm.

Chạy: python3 anh-goc/trang-chu/cong_nguoi.py   (cần Pillow, numpy)
- Đào tạo: ảnh thật lớp Yoga trị liệu K01, học viên quay lưng ở gần, Thầy Nhơn ngồi giảng ở xa.
- Nhật ký: ảnh thật buổi thiền tại An Bình, Quảng Ngãi.
- Sức khỏe tự thân: người tập tách từ tranh Thầy gửi (cong-nguoi/nguoi-tap-tach-nen.png), đặt nhỏ lại giữa hiên nhà gỗ (kho ảnh Thầy gửi).
Chỉ đổi màu chung của cả tấm, không chỉnh khuôn mặt hay dáng người. Phần dưới ô có chữ: người phải nằm ở nửa trên.
"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

O = pathlib.Path(__file__).resolve().parent
RA = O.parents[1] / 'site/assets/img/trang-chu'
CO = (960, 831)  # tỉ lệ ô lục giác đều


def cat(anh, x, y, rong):
    return anh.crop([round(v) for v in (x, y, x + rong, y + rong / 1.1547)]).resize(CO, Image.LANCZOS)


def tong(anh, bao_hoa=.8, sang=1.0):
    """Dịu màu: bớt bão hòa, riêng tím, hồng, đỏ và xanh chuối bớt nhiều hơn; ngả ấm nhẹ; tối dần ra mép."""
    a = np.asarray(anh, 'float32') / 255
    hsv = np.asarray(anh.convert('HSV'), 'float32')
    h = hsv[..., 0] / 255 * 360
    bot = np.interp(h, [0, 8, 22, 60, 75, 100, 150, 200, 240, 290, 340, 360], [.55, .7, 1, .9, .62, .62, .9, .8, .5, .3, .4, .55])[..., None]
    xam = (a @ np.array([.299, .587, .114], 'float32'))[..., None]
    a = xam + (a - xam) * bao_hoa * bot
    a = a * np.array([1.035, 1.0, .9], 'float32') * sang
    y, x = np.mgrid[-1:1:CO[1] * 1j, -1:1:CO[0] * 1j]
    a = a * (1 - .28 * np.clip(x * x + y * y - .35, 0, 1))[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'))


def luu(anh, ten):
    for r in (300, 640):
        anh.resize((r, round(r * CO[1] / CO[0])), Image.LANCZOS).save(RA / f'{ten}-{r}.webp', quality=84, method=6)


# Đào tạo: màn chiếu dịu bớt để mắt nhìn vào Thầy Nhơn
lop = cat(Image.open(O.parent / 'cong-dong/lop-k01-yoga-tri-lieu-1-goc-thay-gui.jpg').convert('RGB'), 520, 590, 1110)
phu = Image.new('L', CO, 0)
ImageDraw.Draw(phu).rectangle((500, 0, 878, 205), fill=95)
lop = Image.composite(Image.new('RGB', CO, (206, 196, 168)), lop, phu.filter(ImageFilter.GaussianBlur(3)))
lop = np.asarray(lop, 'float32') / 255
lop = np.clip(lop * lop * (3 - 2 * lop) * .55 + lop * .45, 0, 1) * np.array([1.05, .99, .9], 'float32')  # ảnh chụp hơi xám: thêm tương phản, ánh vàng ấm
luu(tong(Image.fromarray((np.clip(lop, 0, 1) * 255).astype('uint8')), 1.05, .98), 'cong-dao-tao-xa')

# Nhật ký: Thầy Nhơn ngồi sát mép trái ảnh, nối thêm nền bên trái để hai cạnh vát của ô không cắt vào người
thien = np.asarray(Image.open(O / 'cong-nguoi/thien-an-binh.jpg'))
them = np.asarray(Image.fromarray(thien[:, :26]).resize((270, thien.shape[0]), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)))
luu(tong(cat(Image.fromarray(np.concatenate([them, thien], 1)), 0, 20, 1449), .9, 1.06), 'cong-nhat-ky-xa')

# Sức khỏe tự thân: hiên gỗ rộng, người tập nhỏ lại ở giữa, bóng đổ trên thảm
hien = Image.open(O.parent / 'kho-anh/cat/san-tap-06.jpg').convert('RGB')
k = 1.5
hien = hien.resize((round(hien.width * k), round(hien.height * k)), Image.LANCZOS)
canh = Image.new('RGB', CO)
canh.paste(hien.crop((40, 170, 1000, hien.height)), (0, 0))
canh.paste(hien.crop((40, hien.height - 4, 1000, hien.height)).resize((960, 200)), (0, hien.height - 170))
nguoi = Image.open(O / 'cong-nguoi/nguoi-tap-tach-nen.png')
nguoi = nguoi.crop(nguoi.getbbox())
nguoi = nguoi.resize((400, round(400 * nguoi.height / nguoi.width)), Image.LANCZOS)
x, day = 265, 478
bong = Image.new('L', CO, 0)
ImageDraw.Draw(bong).ellipse((x - 10, day - 26, x + 400, day + 16), fill=150)
canh = Image.composite(Image.new('RGB', CO, (24, 20, 12)), canh, bong.filter(ImageFilter.GaussianBlur(12)))
canh.paste(nguoi, (x, day - nguoi.height), nguoi)
luu(tong(canh, .92), 'cong-tu-cham-soc-xa')
