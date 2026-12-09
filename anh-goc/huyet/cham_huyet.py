"""Chấm điểm huyệt lên tranh nhân vật Thầy gửi (3 ô: chính diện, nghiêng, đỉnh đầu).
Chạy: python3 -I anh-goc/huyet/cham_huyet.py  → site/assets/img/huyet/<slug>.webp
Tọa độ tính trên ảnh gốc 2172×724. Đổi tranh thì đo lại DIEM và O."""
import pathlib
from PIL import Image, ImageDraw
GOC = pathlib.Path(__file__).parent
RA = GOC.parent.parent / 'site' / 'assets' / 'img' / 'huyet'
O = {'chinh-dien': (11, 11, 722, 711), 'nghieng': (739, 11, 1439, 711), 'dinh': (1455, 11, 2161, 711)}
DIEM = {
    'bach-hoi': ('dinh', [(1809, 238)]),
    'tu-than-thong': ('dinh', [(1809, 193), (1809, 282), (1764, 238), (1853, 238)]),
    'toan-truc': ('chinh-dien', [(333, 276), (417, 274)]),
    'ngu-yeu': ('chinh-dien', [(287, 262), (457, 261)]),
    'tinh-minh': ('chinh-dien', [(335, 325), (414, 325)]),
    'nghinh-huong': ('chinh-dien', [(336, 399), (411, 399)]),
    'nhan-trung': ('chinh-dien', [(374, 414)]),
    'thua-tuong': ('chinh-dien', [(374, 465)]),
    'dau-duy': ('chinh-dien', [(242, 200), (522, 193)]),
    'thai-duong': ('nghieng', [(1159, 307)]),
    'thinh-cung': ('nghieng', [(1093, 375)]),
    'e-phong': ('nghieng', [(996, 421)]),
}
RONG = 720


def ve(slug, nguon):
    khung, ds = DIEM[slug]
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
    nguon = Image.open(GOC / 'nhan-vat-nam-goc.png').convert('RGB')
    for s in DIEM:
        ve(s, nguon)
        print('đã chấm', s)
