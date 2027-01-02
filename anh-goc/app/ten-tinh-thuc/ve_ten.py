"""Nét chữ riêng cho tên "Sức khỏe Tỉnh thức Việt" ở cổng chào (Thầy Nhơn giao 02/01/2027, 17:36: tên riêng phải có dấu ấn).
Bốn mẫu: but-long (nét cọ tách từ hình mẫu trang chủ Thầy gửi, net-chu-co.json), nha-chua (Charm), co-trang (Merienda), khac-go (Texturina).
Chạy: python3 ve_ten.py → ten-<mẫu>.svg cùng thư mục. Cần fonttools; phông ở /mnt/project-files/phong-chu-hoai-co/phong/ (OFL)."""
import json, pathlib, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D = pathlib.Path(__file__).resolve().parent
P = pathlib.Path('/mnt/project-files/phong-chu-hoai-co/phong')
X, DO, VANG = '#1D4031', '#963D32', '#B8924E'
sen = ('<g transform="translate({x} {y}) scale({s})" fill="' + DO + '"><path d="M0 0C-9 -8 -9 -20 0 -31C9 -20 9 -8 0 0Z"/>'
       '<path d="M-3 0C-15 -3 -20 -13 -18 -24C-9 -19 -4 -10 -3 0ZM3 0C15 -3 20 -13 18 -24C9 -19 4 -10 3 0Z"/>'
       '<path d="M-7 1C-19 3 -29 -3 -33 -12C-21 -13 -12 -8 -7 1ZM7 1C19 3 29 -3 33 -12C21 -13 12 -8 7 1Z"/></g>')
def khung(ten, vb, ruot):
    x, y, w, h = vb
    (D / f'ten-{ten}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">{ruot}</svg>\n')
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
# chữ Việt (Thầy chốt tên đủ 02/01/2027, 17:54): V vẽ tay cùng độ dày nét; i lấy ở "Tỉnh", ê ở "khỏe" và "Sống", t ở "thức"
import math
def co(ds, day, n=40):                          # quét một nét cọ theo đường cong bezier, bề dày đổi dần
    tr, ph = [], []
    for j, (p0, p1, p2, p3) in enumerate(ds):
        for i in range(n + 1):
            if j and not i: continue
            t = i / n; u = 1 - t; f = lambda k: u**3*p0[k] + 3*u*u*t*p1[k] + 3*u*t*t*p2[k] + t**3*p3[k]; g = lambda k: 3*u*u*(p1[k]-p0[k]) + 6*u*t*(p2[k]-p1[k]) + 3*t*t*(p3[k]-p2[k])
            x, y, dx, dy = f(0), f(1), g(0), g(1); l = math.hypot(dx, dy) or 1; w = day((j + t) / len(ds)) / 2
            tr.append((x - dy/l*w, y + dx/l*w)); ph.append((x + dy/l*w, y - dx/l*w))
    r0, r1 = day(0) / 2, day(1) / 2; q = lambda p: f'{p[0]:.1f} {p[1]:.1f}'
    return 'M' + 'L'.join(map(q, tr)) + f'A{r1:.1f} {r1:.1f} 0 0 0 {q(ph[-1])}L' + 'L'.join(map(q, ph[::-1])) + f'A{r0:.1f} {r0:.1f} 0 0 0 {q(tr[0])}Z'
V1 = co([((3, 15), (6, 5), (15, 2), (16.5, 12)), ((16.5, 12), (18, 24), (13, 44), (15, 56))], lambda t: 5 + 3.4 * min(1, t * 2.2) - 1.2 * max(0, t - .7))
V2 = co([((14.6, 57), (25, 43), (39, 20), (45, 5)), ((45, 5), (47.500, -1), (54, -3), (57, 2))], lambda t: 6.6 + 1.4 * math.sin(math.pi * min(1, t * 1.25)) - 3.2 * max(0, t - .6) / .4)
DUOI = co([((0, 12), (6, 9), (11, 5), (15, 0))], lambda t: 4.2 - 3.4 * t)
def viet(mau_dau): return f'''<path d="{V1}"/><path d="{V2}"/>
<clipPath id="ci"><path d="M34 18H53.500V60H34Z"/></clipPath><clipPath id="ce"><path d="M234.500 26H266V66H234.500Z"/></clipPath><clipPath id="ct"><path d="M128 -5H161V14L165.200 15V21L158 29L153.500 43V60H128Z"/></clipPath>
<g transform="translate(7 0)"><path clip-path="url(#ci)" d="{T[1]}"/><path d="M50.500 21L54.500 14.500" stroke-width="7" stroke-linecap="round"/></g>
<g transform="translate(-174 1)"><path clip-path="url(#ce)" d="{K[4]}{K[9]}"/></g><path transform="translate(-1.500 -.5)" d="{K[12]}" {mau_dau}/><circle cx="72" cy="67" r="4.100" {mau_dau}/>
<g transform="translate(-41 0)"><path clip-path="url(#ct)" d="{uc}"/><path transform="translate(151 37.500)" d="{DUOI}"/></g>'''
def but_long(ten, mau_dau):
    khung(ten, (-3, -3, 396, 180), f'''<clipPath id="c"><path d="M189.500 -5H262V70H189.500Z"/></clipPath>
<g fill="{X}" stroke="{X}" stroke-width="1.100" stroke-linejoin="round"><g transform="scale(1.22)"><path d="{S}"/><g transform="translate(-125.500 6)"><path clip-path="url(#c)" d="{uc}"/><path d="{dau}" {mau_dau}/></g>
<path transform="translate(-21 3)" d="{''.join(K[i] for i in (3,4,6,8,9,11))}"/><path transform="translate(-21 3)" d="{K[13]}" {mau_dau}/></g>
<g transform="translate(2 100)"><path d="{T[0]}{T[1]}{T[2]}"/><path d="{T[3]}{T[4]}" {mau_dau}/><g transform="translate(256 0)">{viet(mau_dau)}</g></g></g>''')
but_long('but-long', f'fill="{DO}" stroke="{DO}"')
# 2. Nhà chùa
a, xa = net('Charm-700', 'Sức khỏe', 106, 0, 88, 1.28, 8); b, xb = net('Charm-700', 'Tỉnh thức Việt', 84, 10, 192, 1.28, 8)
khung('nha-chua', (-6, -6, xb + 14, 214), f'<path fill="{X}" stroke="{X}" stroke-width="2.400" stroke-linejoin="round" d="{a}{b}"/>' + sen.format(x=xa + 50, y=80, s=1.05)); print(xa, xb)
# 3. Cổ trang
a, xa = net('Merienda-800', 'Sức khỏe', 90, 0, 82, 1.25, 6); b, xb = net('Merienda-800', 'Tỉnh thức Việt', 70, 8, 174, 1.25, 6)
khung('co-trang', (-6, -10, xb + 14, 218), f'<path fill="{X}" d="{a}{b}"/>' + vet(90, 197, 370)); print(xa, xb)
# 4. Khắc gỗ
a, xa = net('Texturina-800', 'Sức khỏe', 106, 0, 84, 1.16, 4); b, xb = net('Texturina-800', 'Tỉnh thức Việt', 84, 0, 174, 1.16, 4)
khung('khac-go', (-6, -6, xb + 12, 210), f'<path fill="{X}" d="{a}{b}"/><path d="M0 194H{xb:.0f}M0 199H{xb:.0f}" stroke="{DO}" stroke-width="1.600"/>'); print(xa, xb)
# mẫu đang dùng
import shutil; shutil.copy(D / 'ten-but-long.svg', D.parents[2] / 'site/assets/img/app/ten-tinh-thuc.svg')
