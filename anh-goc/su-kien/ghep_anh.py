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
