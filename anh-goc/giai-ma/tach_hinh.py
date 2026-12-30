"""Tách hình giao diện Giải Mã Bản Đồ Sức Khỏe Thầy Nhơn gửi 30/12/2026 thành từng mảng không chữ, viền tan dần.
Chạy: python3 -I anh-goc/giai-ma/tach_hinh.py  (tọa độ theo ảnh gốc 1024×1536)"""
import pathlib
from PIL import Image, ImageChops, ImageDraw, ImageFilter
G = pathlib.Path(__file__).resolve().parent
RA = G.parents[1] / 'site/assets/img/giai-ma'
goc = Image.open(G / 'giao-dien-goc-thay-gui.png').convert('RGB')

def mang(ten, khung, vung, mo, tron=False, loc=0, giu=None):
    """khung = ô cắt; vung = các hình giữ lại (đa giác, hoặc ô bao hình tròn); mo = độ tan ở viền."""
    m = Image.new('L', goc.size, 0); d = ImageDraw.Draw(m)
    for v in vung:
        d.ellipse(v, fill=255) if tron else d.polygon(v, fill=255)
    # tan vào phía trong: co vùng lại rồi mới làm mờ, để không dính chữ bên ngoài
    to = Image.new('L', (goc.width + 400, goc.height + 400), 0); to.paste(m, (200, 200))
    if not tron:  # mép trùng mép ảnh thì kéo dài ra, không tan ở đó
        b = m.load(); t = to.load()
        for y in range(goc.height):
            for x in range(200):
                if b[0, y]: t[x, y + 200] = 255
                if b[goc.width - 1, y]: t[x + 200 + goc.width, y + 200] = 255
        hang = to.crop((0, 199 + goc.height, to.width, 200 + goc.height))
        for y in range(200 + goc.height, to.height): to.paste(hang, (0, y))
    m = to.filter(ImageFilter.MinFilter(mo * 2 + 1)).filter(ImageFilter.GaussianBlur(mo / 2)).crop((200, 200, 200 + goc.width, 200 + goc.height))
    if loc:  # nền xanh tối quanh lá, hoa thì cho trong suốt để hòa vào nền trang (giu = phần không đụng tới)
        sang = Image.eval(goc.split()[1], lambda v: max(0, min(255, (v - loc) * 9)))
        if giu: ImageDraw.Draw(sang).ellipse(giu, fill=255)
        m = ImageChops.multiply(m, sang.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1)))
    a = goc.copy(); a.putalpha(m); a.crop(khung).save(RA / f'{ten}.webp', quality=88, method=6)

mang('vong-nam-so', (170, 402, 850, 966), [(218, 402, 800, 966), (172, 800, 420, 950), (620, 815, 848, 950)], 9, True, 58, (218, 402, 800, 966))
mang('tre', (0, 103, 240, 410), [[(0, 80), (240, 80), (240, 200), (196, 212), (130, 300), (130, 410), (0, 410)]], 7, loc=46)
mang('nui', (690, 103, 1024, 205), [[(684, 80), (1024, 80), (1024, 205), (684, 205)]], 3)
mang('da-reu', (0, 1170, 235, 1536), [[(0, 1170), (124, 1200), (126, 1300), (172, 1420), (176, 1464), (235, 1470), (235, 1536), (0, 1536)]], 6, loc=74)
mang('sen', (735, 1165, 1024, 1536), [[(1024, 1165), (930, 1165), (900, 1290), (852, 1330), (848, 1420), (852, 1462), (735, 1466), (735, 1536), (1024, 1536)]], 4, loc=84)
