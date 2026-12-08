"""Poster chiêu sinh lớp Chăm sóc sức khỏe theo YHCT (KTV xoa bóp bấm huyệt) tại Quảng Ngãi (Thầy gửi 08/12/2026):
đổi logo tre cũ sang logo web "Hơi thở tỉnh thức" (hoa hướng dương). Giữ nguyên chữ "Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt".
Thầy chọn chữ mềm hơn (08/12/2026) thay hai ý khẳng định công dụng:
  "Đả thông kinh lạc" (dòng phụ) → "Kinh lạc YHCT"; "Truyền năng lượng" (dòng phụ) → "Năng lượng tâm pháp";
  "Đả thông kinh lạc, điều hòa khí huyết" → "Bấm huyệt theo hệ thống kinh lạc";
  "Truyền năng lượng hỗ trợ phục hồi" → "Thực hành năng lượng theo tâm pháp".
Địa chỉ (Thầy chốt 08/12/2026): "P. Quảng Ngãi, Tỉnh Quảng Ngãi" → "P. Cẩm Thành, Tỉnh Quảng Ngãi".
Dùng: python3 -I sua_poster_ktv_xoa_bop.py vao.jpg ra.png logo.png serif-dam.ttf(Lora biến thể) sans.ttf(Fira Sans Medium) nghieng.ttf(Fira Sans Italic)"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from PIL import ImageDraw, ImageFont
vao, ra, logo, serif, sans, nghieng = sys.argv[1:7]
im = Image.open(vao).convert('RGB')
a = np.array(im).astype(float)


def xoa(x0, y0, x1, y1, nguong, xanh=False, no=9, sat_day=True):
    """Che nét đậm trong khung rồi vá bằng khuếch tán (mỗi điểm lấy trung bình bốn điểm kề, lặp tới khi mịn)."""
    v = a[y0:y1, x0:x1]
    m = v.mean(2) > -nguong if nguong < 0 else v.mean(2) < nguong  # nguong âm: che nét SÁNG (chữ trắng trên nền xanh)
    if xanh:
        m |= (v[..., 1] - v[..., 2]) > 40
    m = np.array(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(no))) > 0
    m[:3] = False; m[:, :3] = m[:, -3:] = False
    m[-1 if sat_day else -3:] = False
    for _ in range(1500):
        tb = (np.roll(v, 1, 0) + np.roll(v, -1, 0) + np.roll(v, 1, 1) + np.roll(v, -1, 1)) / 4
        v[m] = tb[m]
    a[y0:y1, x0:x1] = v


xoa(246, 4, 376, 115, 205, xanh=True)              # logo tre cũ
xoa(860, 299, 1042, 336, 170, no=5)                 # dòng phụ: Đả thông kinh lạc
xoa(382, 329, 624, 367, 170, no=5)                  # dòng phụ: gạch trái + Truyền năng lượng
xoa(462, 578, 576, 690, 170, no=5)                  # nhãn: Đả thông kinh lạc, điều hòa khí huyết
xoa(628, 578, 762, 690, 170, no=5)                  # nhãn: Truyền năng lượng hỗ trợ phục hồi
xoa(882, 1224, 1166, 1256, -150, no=5)              # địa chỉ: P. Quảng Ngãi, Tỉnh Quảng Ngãi
im = Image.fromarray(a.clip(0, 255).astype('uint8')).convert('RGBA')
hoa = Image.open(logo).convert('RGBA').resize((100, 100), Image.LANCZOS)
im.alpha_composite(hoa, (260, 12))
d = ImageDraw.Draw(im)
MAU = (28, 30, 24, 255)


def lora(co):
    f = ImageFont.truetype(serif, co)
    try:
        f.set_variation_by_axes([700])
    except Exception:
        pass
    return f


d.text((867, 323), 'Kinh lạc YHCT', font=ImageFont.truetype(sans, 23), fill=MAU, anchor='ls')
t = 'Năng lượng tâm pháp'
co = 23
while ImageFont.truetype(sans, co).getlength(t) > 200:
    co -= 1
f = ImageFont.truetype(sans, co)
d.text((617, 355), t, font=f, fill=MAU, anchor='rs')
dau = 617 - f.getlength(t)
d.line([(387, 346), (dau - 10, 346)], fill=(40, 42, 34, 255), width=2)  # vẽ lại gạch trái cho ngắn lại
for cx, dong in ((518, ['Bấm huyệt', 'theo hệ thống', 'kinh lạc']), (694, ['Thực hành', 'năng lượng', 'theo tâm pháp'])):
    for i, s in enumerate(dong):
        d.text((cx, 608 + 24.5 * i), s, font=lora(23), fill=MAU, anchor='ms')
d.text((1158, 1245), 'P. Cẩm Thành, Tỉnh Quảng Ngãi', font=ImageFont.truetype(nghieng, 22), fill=(238, 244, 226, 255), anchor='rs')
im.convert('RGB').save(ra)
