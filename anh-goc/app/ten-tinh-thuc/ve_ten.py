"""Nét chữ riêng cho tên "Sức khỏe Tỉnh thức" ở cổng chào (Thầy Nhơn giao 02/01/2027, 17:36: tên riêng phải có dấu ấn).
Bốn mẫu: but-long (nét cọ tách từ hình mẫu trang chủ Thầy gửi, net-chu-co.json), nha-chua (Charm), co-trang (Merienda), khac-go (Texturina).
Chạy: python3 ve_ten.py → ten-<mẫu>.svg cùng thư mục. Cần fonttools; phông ở /mnt/project-files/phong-chu-hoai-co/phong/ (OFL)."""
import json, pathlib, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D = pathlib.Path(__file__).resolve().parent
P = pathlib.Path('/mnt/project-files/phong-chu-hoai-co/phong')
X, XS, DO, VANG = '#1B3A2C', '#28543F', '#963D32', '#B8924E'
sen = ('<g transform="translate({x} {y}) scale({s})" fill="' + DO + '"><path d="M0 0C-9 -8 -9 -20 0 -31C9 -20 9 -8 0 0Z"/>'
       '<path d="M-3 0C-15 -3 -20 -13 -18 -24C-9 -19 -4 -10 -3 0ZM3 0C15 -3 20 -13 18 -24C9 -19 4 -10 3 0Z"/>'
       '<path d="M-7 1C-19 3 -29 -3 -33 -12C-21 -13 -12 -8 -7 1ZM7 1C19 3 29 -3 33 -12C21 -13 12 -8 7 1Z"/></g>')
def khung(ten, vb, ruot):
    x, y, w, h = vb
    (D / f'ten-{ten}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><defs><linearGradient id="m" gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" x2="{x+w*.3}" y2="{y+h}"><stop stop-color="{XS}"/><stop offset=".55" stop-color="{X}"/></linearGradient></defs>{ruot}</svg>\n')
def net(f, t, co, x, y, hoa=1, ha=0):           # chữ đầu to hơn (hoa) và hạ chân (ha)
    f = TTFont(P / f'{f}.ttf'); gs, cm, hm = f.getGlyphSet(), f.getBestCmap(), f['hmtx']; k0 = co / f['head'].unitsPerEm; d = ''
    for i, c in enumerate(t):
        g = cm[ord(c)]; k = k0 * (hoa if i == 0 else 1); p = SVGPathPen(gs, lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y + (ha if i == 0 else 0)))); d += p.getCommands(); x += hm[g][0] * k
    return d, x
vet = lambda x, y, w, h=7: f'<path fill="{VANG}" d="M{x} {y+h*.5}C{x+w*.25} {y-h*.9} {x+w*.6} {y-h} {x+w} {y-h*.2}C{x+w*.62} {y-h*.1} {x+w*.3} {y+h*.1} {x} {y+h*.5}Z"/>'

# 1. Bút lông: nét cọ của trang chủ, ghép chữ Sức từ S của "Sống" và "ức" của "thức"
n = json.load(open(D.parents[1] / 'trang-chu/net-chu-co.json'))
tach = lambda k: [q for q in re.split(r'(?=M)', n[k][4]) if q]
K, T = tach('khoe'), tach('thuc')
khoe = ''.join(K[i] for i in (3, 4, 6, 8, 9, 11, 13)); S = K[2]
uc = T[2]; dau = T[4]
def but_long(ten, mau_dau):
    khung(ten, (-3, -3, 260, 157), f'''<clipPath id="c"><path d="M189.500 -5H262V70H189.500Z"/></clipPath>
<g fill="url(#m)"><path d="{S}"/><g transform="translate(-125.500 6)"><path clip-path="url(#c)" d="{uc}"/><path d="{dau}" {mau_dau}/></g>
<path transform="translate(-21 3)" d="{''.join(K[i] for i in (3,4,6,8,9,11))}"/><path transform="translate(-21 3)" d="{K[13]}" {mau_dau}/>
<g transform="translate(2 80)"><path d="{T[0]}{T[1]}{T[2]}"/><path d="{T[3]}{T[4]}" {mau_dau}/></g></g>''')
but_long('but-long', f'fill="{DO}"')
# 2. Nhà chùa
a, xa = net('Charm-700', 'Sức khỏe', 92, 0, 78, 1.28, 8); b, xb = net('Charm-700', 'Tỉnh thức', 92, 16, 184, 1.28, 8)
khung('nha-chua', (-6, -4, 412, 206), f'<path fill="url(#m)" stroke="url(#m)" stroke-width="2.400" stroke-linejoin="round" d="{a}{b}"/>' + sen.format(x=xa + 40, y=70, s=.9)); print(xa, xb)
# 3. Cổ trang
a, xa = net('Merienda-800', 'Sức khỏe', 80, 0, 74, 1.25, 6); b, xb = net('Merienda-800', 'Tỉnh thức', 80, 14, 168, 1.25, 6)
khung('co-trang', (-6, -8, 424, 210), f'<path fill="url(#m)" d="{a}{b}"/>' + vet(70, 192, 310)); print(xa, xb)
# 4. Khắc gỗ
a, xa = net('Texturina-800', 'Sức khỏe', 92, 0, 74, 1.16, 4); b, xb = net('Texturina-800', 'Tỉnh thức', 92, 0, 164, 1.16, 4)
khung('khac-go', (-6, -6, 420, 200), f'<path fill="url(#m)" d="{a}{b}"/><path d="M0 184H{xb:.0f}M0 189H{xb:.0f}" stroke="{DO}" stroke-width="1.600"/>'); print(xa, xb)
# mẫu đang dùng
import shutil; shutil.copy(D / 'ten-but-long.svg', D.parents[2] / 'site/assets/img/app/ten-tinh-thuc.svg')
