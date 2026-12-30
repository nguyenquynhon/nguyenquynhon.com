"""Vẽ ba hình chìm cho trang Giải Mã Bản Đồ Sức Khỏe: mandala hoa sen, đài sen, bánh xe Pháp (tự vẽ, 30/12/2026).
Chạy: python3 anh-goc/giai-ma/ve_hinh_chim.py  → site/assets/img/giai-ma/chim-*.svg (một màu, CSS tô màu qua mask)."""
import math, pathlib
RA = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img/giai-ma'

def canh(r1, r2, rong):  # một cánh sen nhọn đầu, từ bán kính r1 tới r2
    a, h = -r1, r2 - r1
    return f'M0 {a}C{-rong} {a - h*.28:.0f} {-rong} {a - h*.66:.0f} 0 {-r2}C{rong} {a - h*.66:.0f} {rong} {a - h*.28:.0f} 0 {a}Z'

def vong(n, d, net, lech=0, them=''):
    return f'<g stroke-width="{net}">' + ''.join(f'<path d="{d}" transform="rotate({360/n*i + lech:g})"{them}/>' for i in range(n)) + '</g>'

def hat(n, r, c, lech=0):
    return '<g fill="#000" stroke="none">' + ''.join(f'<circle cx="{r*math.sin(math.radians(360/n*i+lech)):.1f}" cy="{-r*math.cos(math.radians(360/n*i+lech)):.1f}" r="{c}"/>' for i in range(n)) + '</g>'

tron = lambda r, net=2: f'<circle r="{r}" stroke-width="{net}"/>'
def ghi(ten, ruot, khung='-500 -500 1000 1000'):
    (RA / f'chim-{ten}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{khung}" fill="none" stroke="#000" stroke-linejoin="round">{ruot}</svg>', encoding='utf-8')

ghi('mandala', tron(492, 2) + tron(480, 1) + hat(72, 470, 2.2) + tron(458, 1.5)
    + vong(24, canh(345, 455, 44), 2) + vong(24, canh(345, 420, 24), 1.2) + vong(24, canh(362, 452, 30), 1.2, 7.5)
    + tron(343, 2.5) + tron(333, 1) + hat(48, 324, 2.6, 3.75) + tron(314, 1)
    + vong(16, canh(200, 312, 48), 2.2) + vong(16, canh(200, 280, 26), 1.3) + vong(16, canh(222, 310, 30), 1.2, 11.25)
    + tron(198, 2.5) + tron(188, 1) + hat(32, 179, 2.6) + tron(170, 1)
    + vong(8, canh(62, 168, 46), 2.4) + vong(8, canh(62, 138, 25), 1.4) + vong(8, canh(84, 166, 32), 1.4, 22.5)
    + tron(60, 2.5) + tron(50, 1) + hat(8, 32, 4) + tron(12, 2))

def dai(goc, dai_, rong, net):  # cánh của đài sen nhìn ngang, gốc ở (0,0)
    return f'<path stroke-width="{net}" transform="rotate({goc})" d="M0 0C{-rong} {-dai_*.3:.0f} {-rong} {-dai_*.7:.0f} 0 {-dai_}C{rong} {-dai_*.7:.0f} {rong} {-dai_*.3:.0f} 0 0Z"/>'
sen = ''.join(dai(g, d, r, 3) + dai(g, d * .8, r * .55, 1.5) for g, d, r in [(-78, 400, 92), (78, 400, 92), (-54, 430, 110), (54, 430, 110), (-28, 455, 120), (28, 455, 120), (0, 470, 125)])
song = ''.join(f'<path stroke-width="2" d="M{-r} {40+i*26}Q0 {120+i*34} {r} {40+i*26}"/>' for i, r in enumerate([380, 300, 210]))
hao = ''.join(f'<path stroke-width="1.5" d="M{-r} 0A{r} {r} 0 0 1 {r} 0"/>' for r in (500, 520, 560))
ghi('sen', f'<g transform="translate(0 60)">{sen}{song}{hao}</g>', '-565 -505 1130 730')

nan = ''.join(f'<g transform="rotate({45*i})"><path stroke-width="3" d="M-9 -88L-13 -330H13L9 -88"/><path stroke-width="2.500" d="{canh(330, 388, 26)}"/><circle cy="-210" r="17" stroke-width="2.500"/><path stroke-width="3" d="M0 -462C-26 -478 -18 -492 0 -498C18 -492 26 -478 0 -462Z"/></g>' for i in range(8))
ghi('phap-luan', tron(460, 4) + tron(446, 1.5) + hat(40, 425, 5) + tron(404, 1.5) + tron(390, 4) + tron(88, 4) + tron(76, 1.5) + vong(8, canh(20, 74, 20), 2) + tron(18, 3) + nan)
