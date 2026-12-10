"""Chấm điểm huyệt lên tranh nhân vật Thầy gửi (3 ô: chính diện, nghiêng, đỉnh đầu).
Chạy: python3 -I anh-goc/huyet/cham_huyet.py  → site/assets/img/huyet/<slug>.webp
Tọa độ tính trên ảnh gốc 2172×724. Đổi tranh thì đo lại DIEM và O."""
import pathlib
from PIL import Image, ImageDraw
GOC = pathlib.Path(__file__).parent
RA = GOC.parent.parent / 'site' / 'assets' / 'img' / 'huyet'
O = {'chinh-dien': (11, 11, 722, 711), 'nghieng': (739, 11, 1439, 711), 'dinh': (1455, 11, 2161, 711)}
# Xen kẽ nữ / nam (Thầy 09/12). Đỉnh đầu dùng ảnh nữ vì thấy rõ đường ngôi giữa.
DIEM = {
    'bach-hoi': ('nu', 'dinh', [(1858, 241)]),
    'tu-than-thong': ('nu', 'dinh', [(1858, 212), (1858, 271), (1829, 241), (1887, 241)]),
    'toan-truc': ('nam', 'chinh-dien', [(333, 276), (417, 274)]),
    'ngu-yeu': ('nu', 'chinh-dien', [(291, 277), (441, 277)]),
    'tinh-minh': ('nam', 'chinh-dien', [(335, 325), (414, 325)]),
    'nghinh-huong': ('nu', 'chinh-dien', [(333, 423), (399, 423)]),
    'nhan-trung': ('nam', 'chinh-dien', [(374, 414)]),
    'thua-tuong': ('nu', 'chinh-dien', [(366, 484)]),
    'dau-duy': ('nam', 'chinh-dien', [(242, 200), (522, 193)]),
    'thai-duong': ('nu', 'nghieng', [(1182, 311)]),
    'thinh-cung': ('nam', 'nghieng', [(1093, 375)]),
    'e-phong': ('nu', 'nghieng', [(1027, 434)]),
}
RONG = 720


def ve(slug, nguon):
    ai, khung, ds = DIEM[slug]
    nguon = nguon[ai]
    x0, y0, x1, y1 = O[khung]
    k = RONG / (x1 - x0)
    im = nguon.crop(O[khung]).resize((RONG, round((y1 - y0) * k)), Image.LANCZOS).convert('RGBA')
    lop = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    for x, y in ds:
        x, y = (x - x0) * k, (y - y0) * k
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(225, 182, 91, 70))
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(255, 255, 255, 255))
        d.ellipse((x - 8.5, y - 8.5, x + 8.5, y + 8.5), fill=(196, 54, 44, 255))
    im = Image.alpha_composite(im, lop).convert('RGB')
    im.save(RA / f'{slug}.webp', quality=86)
    return im


if __name__ == '__main__':
    nguon = {ai: Image.open(GOC / f'nhan-vat-{ai}-goc.png').convert('RGB') for ai in ('nam', 'nu')}
    for s in DIEM:
        ve(s, nguon)
        print('đã chấm', s)
