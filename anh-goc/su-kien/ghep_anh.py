"""Ảnh thật Thầy Nhơn gửi 31/12/2026 cho trang Lễ tốt nghiệp: chỉ cắt khung, ghép, làm rõ màu, nét và sáng cho cả tấm ảnh, không sửa khuôn mặt.
Ảnh gốc có tên học viên trên giấy chứng nhận nên KHÔNG đưa lên kho, nằm ở thư mục tệp của dự án.
python3 -I anh-goc/su-kien/ghep_anh.py <thư mục ảnh gốc>   (cần pillow)"""
import pathlib, sys
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
N, R = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img/su-kien'
def ro(im):
    """Thầy dặn 31/12/2026: ảnh rõ nét, tươi hơn. Chỉnh đều cả tấm."""
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=.5), .5)
    im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.14)
    return im.filter(ImageFilter.UnsharpMask(14, 14, 0)).filter(ImageFilter.UnsharpMask(1.5, 85, 2))
def cat(ten, khung, co, diu=False):
    """khung = trái, trên, phải, dưới theo phần của ảnh gốc; co = kích thước ra."""
    im = ImageOps.exif_transpose(Image.open(N / ten)).convert('RGB')
    w, h = im.size
    x0, y0, x1, y1 = khung[0] * w, khung[1] * h, khung[2] * w, khung[3] * h
    im = ImageOps.fit(im.crop((round(x0), round(y0), round(x1), round(y1))), co, Image.LANCZOS)
    im = ro(im)
    if diu:  # nắng gắt: hạ nhẹ phần quá sáng
        im = im.point([round(255 * (i / 255) ** 1.18 * .97) for i in range(256)] * 3)
    return im
W, H, V = 900, 703, 8
def ghep(ten, *o):
    """Một ảnh lớn ở trên, hai ảnh nhỏ ở dưới, viền ngà."""
    g = Image.new('RGB', (W, H), '#F6EBD2')
    for (nguon, khung), (x, y, w, h) in zip(o, ((0, 0, W, 425), (0, 425 + V, 446, H - 425 - V), (W - 446, 425 + V, 446, H - 425 - V))):
        g.paste(cat(nguon, khung, (w, h)), (x, y))
    g.save(R / ten, quality=82)
ghep('vinh-danh.webp', ('vinh-danh-ao-trang.jpeg', (.055, .255, .985, .915)), ('vinh-danh-ao-cam.jpeg', (.103, .235, .937, .991)), ('vinh-danh-sau-nguoi.jpeg', (.172, .522, .984, .89)))
# Ảnh bàn ăn cắt bên trái để tránh bảng quảng cáo phía sau
ghep('tiec-trua.webp', ('tiec-nhom.jpeg', (0, .15, 1, .78)), ('tiec-ban-2.jpeg', (0, .35, .655, .648)), ('tiec-mon-1.jpeg', (.05, .165, .85, .81)))
cat('an-binh-thien-1.png', (0, .39, 1, .75), (900, 703)).save(R / 'yoga-an-binh.webp', quality=82)
cat('thien-ben-suoi.jpeg', (0, .1, 1, .975), (720, 840)).save(R / 'an-binh-suoi.webp', quality=78)
cat('an-binh-thien-3.jpeg', (0, .15, 1, .69), (720, 840), True).save(R / 'an-binh-2.webp', quality=78)
cat('an-binh-san-gach.jpeg', (0, .15, 1, .75), (1125, 900)).point([round(255 * (i / 255) ** .74) for i in range(256)] * 3).save(R / 'an-binh-san.webp', quality=70)  # sáng nhẹ vùng bóng cây
# Khoảng lặng: bàn tay bên suối, bản ngang cho máy tính, bản đứng cho điện thoại (bàn tay ở nửa dưới)
cat('tay-an-ben-suoi.jpeg', (0, .47, 1, .83), (1500, 720)).save(R / 'lang-ngang.webp', quality=78)
cat('tay-an-ben-suoi.jpeg', (.3, .24, .95, .84), (780, 960)).save(R / 'lang-dung.webp', quality=78)

# Thầy dặn 31/12/2026: bỏ khung, ảnh hòa vào cảnh. Từng ảnh rời, chừa rộng trên dưới để mép tan vào nền (CSS .skn-hoa), người trong ảnh giữ nguyên
def roi(ten, nguon, khung, co, diu=False): cat(nguon, khung, co, diu).save(R / ten, quality=80)
roi('hoa-yoga.webp', 'an-binh-thien-1.png', (0, .33, 1, .80), (1080, 1100))
roi('hoa-vinh-danh.webp', 'vinh-danh-ao-trang.jpeg', (.03, .0, 1, 1), (940, 645))
roi('hoa-vinh-danh-2.webp', 'vinh-danh-ao-cam.jpeg', (.06, .16, .985, 1), (480, 291))
roi('hoa-vinh-danh-3.webp', 'vinh-danh-sau-nguoi.jpeg', (.10, .44, 1, .92), (480, 341))
roi('hoa-tiec.webp', 'tiec-nhom.jpeg', (0, 0, 1, 1), (1360, 1020))
roi('hoa-tiec-2.webp', 'tiec-mon-1.jpeg', (.02, .0, .92, 1), (760, 560))
roi('hoa-tiec-3.webp', 'tiec-ban-2.jpeg', (0, .30, .655, .70), (760, 620))
roi('hoa-san.webp', 'an-binh-san-gach.jpeg', (0, .08, 1, .82), (1200, 1184))
roi('hoa-suoi.webp', 'thien-ben-suoi.jpeg', (0, 0, 1, 1), (900, 1200))
roi('hoa-san-2.webp', 'an-binh-thien-3.jpeg', (0, .12, 1, .75), (900, 1229), True)
roi('hoa-tay.webp', 'tay-an-ben-suoi.jpeg', (0, .30, 1, .92), (1200, 992))

# Ba ảnh nhỏ cho phần "Chuẩn bị cho ngày lễ" ở cuối đơn đăng ký (01/01/2027), cắt từ ảnh đã xuất ở trên
def nho(ten, tu, khung):
    im = Image.open(R / tu).convert('RGB'); w, h = im.size
    ImageOps.fit(im.crop((round(khung[0] * w), round(khung[1] * h), round(khung[2] * w), round(khung[3] * h))), (288, 240), Image.LANCZOS).save(R / ten, quality=82)
nho('cb-yoga.webp', 'hoa-yoga.webp', (.33, .38, 1, .86))
nho('cb-le.webp', 'hoa-vinh-danh-3.webp', (.28, .14, .82, .80))
nho('cb-hinh.webp', 'hoa-tiec.webp', (.14, .14, .84, .92))
