"""Vẽ khối chữ tiêu đề "Giải mã · Bản đồ · Sức khỏe" (Thầy chọn mẫu 3, 30/12/2026).
Từ 02/01/2027 dùng phông Texturina nét 800 (chữ khắc gỗ, sách in xưa), thay Yeseva One: Thầy Nhơn muốn phần Giải mã mang dấu ấn cổ xưa, không dùng phông hiện đại.
Thầy chỉnh cùng ngày: "Giải mã Bản đồ" chung một dòng, chìa khóa đi xuống giữa hai chữ Sức và Khỏe. Cần: pip install fonttools; phông Texturina-800.ttf (Google Fonts, OFL; có ở /mnt/project-files/phong-chu-hoai-co/).
Chạy: python3 anh-goc/giai-ma/ve_tieu_de.py <đường dẫn Texturina-800.ttf> → anh-goc/giai-ma/tieu-de.svg, rồi chép sang site/assets/img/giai-ma/tieu-de.svg (app dùng).
Thêm chữ than-so-hoc ở cuối lệnh → tieu-de-than-so-hoc.svg (trang web Khám phá thần số học sức khỏe)."""
import pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
f = TTFont(sys.argv[1]); gs, cm = f.getGlyphSet(), f.getBestCmap()
bp = BoundsPen(gs); gs[cm[ord('H')]].draw(bp); CAO = bp.bounds[3]

def chu(c, cao, x, y):  # vẽ chữ c, mép trái nét ở x, chân chữ ở y; trả (đường vẽ, bề rộng nét)
    k = cao / CAO; g = gs[cm[ord(c)]]; b = BoundsPen(gs); g.draw(b); p = SVGPathPen(gs, lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    g.draw(TransformPen(p, (k, 0, 0, -k, x - b.bounds[0] * k, y))); return p.getCommands(), (b.bounds[2] - b.bounds[0]) * k

def dong(t, cao, x, y, ho, cach):  # ho = khe giữa hai chữ, cach = khoảng giữa hai từ; ho có thể là dict theo cặp
    ra, x0 = [], x
    for i, c in enumerate(t):
        if c == ' ': x += cach; continue
        d, w = chu(c, cao, x, y); ra.append(d); x += w + (HO.get(t[i:i+2], 0) * cao + ho if i + 1 < len(t) and t[i+1] != ' ' else 0)
    return ''.join(ra), x - x0
HO = {'ẢN': -.02, 'BẢ': -.04, 'ỨC': -.06, 'ĐỒ': -.02, 'HỎ': 0, 'IẢ': -.03, 'ẢI': -.03, 'MÃ': -.05, 'GI': 0}

R = 860  # bề ngang khung
LE, KHE = 20, 64                                  # lề hai bên; khe giữa SỨC và KHỎE cho chìa khóa đi qua
CHAN, CAO1, CAO2, CAO3, CHAN2 = 292, 134, 204, 178, 304  # chân và cao của ỨC KHỎ; cao của S, của E; chân của S, E
CAOT, CHANT = 51, 86                              # cao và chân của dòng trên
def rong(t, cao, ho): return dong(t, cao, 0, 0, ho, 0)[1]
wS, wE = chu('S', CAO2, 0, 0)[1], chu('E', CAO3, 0, 0)[1]
w1, w2 = wS + 4 + rong('ỨC', CAO1, 12), rong('KHỎ', CAO1, 5) + 6 + wE
k = (R - 2 * LE - KHE) / (w1 + w2); print('co', round(k, 3))
CAO1 *= k; CAO2 *= k; CAO3 *= k; wS *= k; wE *= k; w1 = wS + 4 + rong('ỨC', CAO1, 12); w2 = rong('KHỎ', CAO1, 5) + 6 + wE
x = (R - w1 - w2 - KHE) / 2; K = x + w1 + KHE / 2 + 1; x2 = x + w1 + KHE   # K = trục chìa khóa
lon = (chu('S', CAO2, x, CHAN2)[0] + dong('ỨC', CAO1, x + wS + 4, CHAN, 12, 0)[0]
       + dong('KHỎ', CAO1, x2, CHAN, 5, 0)[0] + chu('E', CAO3, x2 + w2 - wE, CHAN2)[0])
if 'than-so-hoc' in sys.argv:  # trang web: "Khám phá · Thần số · Sức khỏe" (Thầy Nhơn đổi tên 02/01/2027); app giữ "Giải mã Bản đồ"
    TREN, CAOT, CANH, RA = (('KHÁM PHÁ', 5, 20), ('THẦN SỐ', 12, 36)), 37, 46, 'tieu-de-than-so-hoc.svg'
else: TREN, CANH, RA = (('GIẢI MÃ', 7, 24), ('BẢN ĐỒ', 17, 54)), 52, 'tieu-de.svg'
(t1, h1, c1), (t2, h2, c2) = TREN
r1 = dong(t1, CAOT, 0, 0, h1, c1)[1]
tren = dong(t1, CAOT, K - CANH - r1, CHANT, h1, c1)[0] + dong(t2, CAOT, K + CANH + 2, CHANT, h2, c2)[0]
print('trên', round(K - CANH - r1), round(K + CANH + 2 + dong(t2, CAOT, 0, 0, h2, c2)[1]), 'dưới', round(x), round(x2 + w2), 'khóa', round(K))
# chìa khóa: đầu là vòng tròn ôm đài sen, thân đi xuống giữa SỨC và KHỎE, răng ở dưới
sen = 'M0 15C-7 6 -7 -6 0 -17C7 -6 7 6 0 15ZM-4 15C-16 13 -22 3 -20 -7C-11 -4 -6 4 -4 15ZM4 15C16 13 22 3 20 -7C11 -4 6 4 4 15Z'
khoa = (f'<g transform="translate({K:.1f} 60)"><circle r="33" fill="none" stroke="url(#lt-v)" stroke-width="6"/><path fill="#FFF3CB" d="{sen}"/>'
        '<path fill="url(#lt-v)" d="M0 -52L6 -43L0 -34L-6 -43ZM-11 36H11V43H-11ZM-7 47H7V53H-7ZM-4 34H4V252L0 260L-4 252ZM4 196H20V206H13V214H20V224H4ZM4 230H16V240H4Z"/></g>')
d = CHAN2 + 14
net = f'<path d="M{x+14:.0f} {d}C{x+110:.0f} {d+26} {K-150:.0f} {d+14} {K-18:.0f} {d+24}M{x2+w2-14:.0f} {d}C{x2+w2-110:.0f} {d+26} {K+150:.0f} {d+14} {K+18:.0f} {d+24}" stroke-width="3"/>'
svg = (f'<svg class="lt-chu" viewBox="0 0 {R} 352" aria-hidden="true"><defs><linearGradient id="lt-v" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="330"><stop stop-color="#FFF6D2"/><stop offset=".45" stop-color="#F8DE94"/><stop offset=".72" stop-color="#EDBF55"/><stop offset="1" stop-color="#CF9433"/></linearGradient></defs>'
       f'<g fill="none" stroke="url(#lt-v)" stroke-linecap="round">{net}</g><path fill="#FFF3CB" d="{tren}"/><path fill="url(#lt-v)" d="{lon}"/>{khoa}</svg>')
(pathlib.Path(__file__).parent / RA).write_text(svg, encoding='utf-8')
