"""Vẽ khối chữ tiêu đề "Giải mã · Bản đồ · Sức khỏe" (Thầy chọn mẫu 3, phông Yeseva One, 30/12/2026).
Bản đồ nhỏ, nằm lọt giữa chữ S đầu và chữ E cuối vươn cao của Sức khỏe. Cần: pip install fonttools; phông YesevaOne.ttf (Google Fonts, OFL).
Chạy: python3 anh-goc/giai-ma/ve_tieu_de.py <đường dẫn YesevaOne.ttf>  → anh-goc/giai-ma/tieu-de.svg (build.py nhúng vào trang)."""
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
def giua(t, cao, y, ho, cach, tam=R / 2):
    return dong(t, cao, tam - dong(t, cao, 0, 0, ho, cach)[1] / 2, y, ho, cach)[0]
CHAN, CAO1, CAO2, CHAN2 = 304, 112, 172, 318      # chân và cao của ỨC KHỎ; cao và chân của S, E
wS, wE = chu('S', CAO2, 0, 0)[1], chu('E', CAO2, 0, 0)[1]
giuaW = dong('ỨC KHỎ', CAO1, 0, 0, 6, 38)[1]
tong = wS + 4 + giuaW + 10 + wE; x = (R - tong) / 2
print('rộng', round(tong))
lon = chu('S', CAO2, x, CHAN2)[0] + dong('ỨC KHỎ', CAO1, x + wS + 4, CHAN, 6, 38)[0] + chu('E', CAO2, x + wS + 14 + giuaW, CHAN2)[0]
tamDo = x + wS + 4 + giuaW / 2 + float(sys.argv[2] if len(sys.argv) > 2 else 12)
nho = giua('BẢN ĐỒ', 60, 172, 6, 24, tamDo)
tren = giua('GIẢI MÃ', 50, 62, 15, 30)
wT = dong('GIẢI MÃ', 50, 0, 0, 15, 30)[1] / 2 + 22
M = R / 2
sen = 'M0 34C-8 24 -8 12 0 0C8 12 8 24 0 34ZM-4 34C-20 32 -26 20 -24 8C-12 12 -6 20 -4 34ZM4 34C20 32 26 20 24 8C12 12 6 20 4 34ZM-8 35C-24 38 -38 32 -44 22C-28 20 -16 24 -8 35ZM8 35C24 38 38 32 44 22C28 20 16 24 8 35Z'
net = (f'<path d="M{M-wT:.0f} 40H{M-wT-150:.0f}M{M+wT:.0f} 40H{M+wT+150:.0f}" stroke-width="3"/>'
       f'<path d="M{x+16:.0f} 332C{x+110:.0f} 366 {M-190:.0f} 352 {M-60:.0f} 366M{R-x-16:.0f} 332C{R-x-110:.0f} 366 {M+190:.0f} 352 {M+60:.0f} 366" stroke-width="3"/>')
svg = (f'<svg class="lt-chu" viewBox="0 -14 {R} 390" aria-hidden="true"><defs><linearGradient id="lt-v" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="372"><stop stop-color="#FFF6D2"/><stop offset=".45" stop-color="#F8DE94"/><stop offset=".72" stop-color="#EDBF55"/><stop offset="1" stop-color="#CF9433"/></linearGradient><linearGradient id="lt-v2" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#FFF3CB"/><stop offset="1" stop-color="#E3AE48"/></linearGradient></defs>'
       f'<g fill="none" stroke="url(#lt-v)" stroke-linecap="round">{net}</g><path fill="url(#lt-v)" d="{tren}"/><path fill="#FFF3CB" d="{nho}"/><path fill="url(#lt-v)" d="{lon}"/><path transform="translate({M:.0f} 336)" fill="url(#lt-v2)" d="{sen}"/></svg>')
(pathlib.Path(__file__).parent / 'tieu-de.svg').write_text(svg, encoding='utf-8')
