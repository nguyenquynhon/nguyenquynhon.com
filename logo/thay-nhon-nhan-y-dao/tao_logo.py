"""Logo "Thầy Nhơn · Nhân Y Đạo" (Thầy gửi 23/12/2026), thay logo tre + Enso ở mọi chỗ làm logo.
Chạy từ thư mục gốc kho: python3 -I logo/thay-nhon-nhan-y-dao/tao_logo.py
- logo-nyd-{160,320}: logo ĐỦ CHỮ, nền trong suốt, cho nền tối, dùng từ 56px trở lên.
- dau-nyd-{96,192}: DẤU RÚT GỌN (vòng, mầm lá, sen, mặt trời, núi; không chữ) cho chỗ nhỏ dưới 56px.
- *-nen-*: cùng hình trên đĩa tròn xanh đậm, cho trang nền ngà/trắng (chữ kem không đọc được trên nền sáng)."""
import numpy as np
from PIL import Image, ImageDraw
G = 'logo/thay-nhon-nhan-y-dao/'; A = 'site/assets/'
goc = Image.open(G + 'goc-thay-gui.png').convert('RGB')
im = np.asarray(goc).astype(np.float32)
N = im.shape[0]
B = np.median(im[:40].reshape(-1, 3), 0)
NEN = tuple(int(v) for v in B)
# mọi nét đều sáng hơn nền: độ đục nhỏ nhất mà vẫn dựng lại đúng màu gốc khi đặt trên nền xanh đậm
a = ((im - B) / (255 - B)).max(-1)
a = np.clip((a - .045) / (.62 - .045), 0, 1)
C = np.clip(B + (im - B) / np.maximum(a, .02)[..., None], 0, 255)
C = np.where((a > .98)[..., None], im, C)
du = Image.fromarray(np.dstack([C, a * 255]).astype(np.uint8), 'RGBA')

# tách hình giữa (sen, mặt trời, núi, dòng sông) và chữ ra khỏi vòng
Y, X = np.mgrid[:N, :N]
trong = (X - 629) ** 2 + (Y - 601) ** 2 < 446 ** 2     # lòng trong của vòng
giua = trong & ((X - 629) ** 2 + (Y - 601) ** 2 < 432 ** 2) & (((Y >= 160) & (Y < 600) & (X > 268) & (X < 985)) | ((Y >= 600) & (Y < 640) & (X > 480) & (X < 760)))
chu = trong & (Y >= 590) & (Y < 910) & (X > 205) & (X < 1045) & ~giua
la = (X > 990) & (Y < 725)                       # lá mầm nằm sát đuôi chữ "n"
la &= ~((X < 1045) & (Y > 722))
vong_mask = ~giua & (~chu | la)
al = np.asarray(du)[..., 3]
def lop(m):
    d = np.asarray(du).copy(); d[..., 3] = np.where(m, al, 0); return Image.fromarray(d, 'RGBA')
def ghep(m, ti_le, tam):
    v = lop(vong_mask); g = lop(m); h = g.getbbox(); g = g.crop(h)
    g = g.resize((int(g.width * ti_le), int(g.height * ti_le)), Image.LANCZOS)
    v.alpha_composite(g, (int(tam[0] - g.width / 2), int(tam[1] - g.height / 2))); return v
dau = ghep(giua, 1.16, (612, 625))
sen = ghep(giua & (Y < 488) & ((X - 630) ** 2 + (Y - 562) ** 2 > 106 ** 2), 1.28, (598, 612))  # icon trình duyệt: chỉ vòng và sen

def vuong(h):
    h = h.crop(h.getbbox()); S = max(h.size) + 12
    q = Image.new('RGBA', (S, S), (0, 0, 0, 0)); q.paste(h, ((S - h.width) // 2, (S - h.height) // 2)); return q
def dia(h, frac=.9):
    k = 1280; c = Image.new('RGBA', (k, k), (0, 0, 0, 0)); ImageDraw.Draw(c).ellipse([0, 0, k - 1, k - 1], fill=NEN + (255,))
    f = int(k * frac); c.alpha_composite(vuong(h).resize((f, f), Image.LANCZOS), ((k - f) // 2, (k - f) // 2)); return c
def luu(h, ten, z): h.resize((z, z), Image.LANCZOS).save(A + ten, optimize=True)
for z in (160, 320):
    luu(vuong(du), f'logo-nyd-{z}.png', z); luu(dia(du), f'logo-nyd-nen-{z}.png', z)
for z in (96, 192):
    luu(vuong(dau), f'dau-nyd-{z}.png', z); luu(dia(dau), f'dau-nyd-nen-{z}.png', z)
def icon(h, z, ten, frac, bo):
    k = 1280; c = Image.new('RGBA', (k, k), NEN + (255,)); f = int(k * frac)
    c.alpha_composite(vuong(h).resize((f, f), Image.LANCZOS), ((k - f) // 2, (k - f) // 2))
    if bo:
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, k - 1, k - 1], radius=int(k * .22), fill=255); c.putalpha(m)
    else: c = c.convert('RGB')
    luu(c, ten, z)
icon(sen, 64, 'favicon.png', .94, True)
icon(dau, 180, 'apple-touch-icon.png', .86, False)
goc.resize((512, 512), Image.LANCZOS).save(A + 'icon-512.png', optimize=True)
og = Image.new('RGB', (1200, 630), NEN); og.paste(goc.resize((630, 630), Image.LANCZOS), (285, 0))
og.save(A + 'img/og-thay-nhon.jpg', quality=88, optimize=True, progressive=True)
print('xong', NEN)
