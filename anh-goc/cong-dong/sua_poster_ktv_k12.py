"""Poster Nhật ký đào tạo K12 KTV chăm sóc sức khỏe xoa bóp ấn huyệt, Quảng Ngãi (Thầy gửi 08/12/2026):
đổi logo vòng tròn cũ sang logo web "Hơi thở tỉnh thức" (hoa hướng dương), giữ chữ "Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt".
Đổi ba lời khẳng định công dụng sang chữ mềm (đề xuất, chờ Thầy chọn):
  "Hỗ trợ giảm đau, thư giãn, / lưu thông khí huyết" → "Hỗ trợ thư giãn, / giảm căng cơ" (lời trong bài Nhật ký của Thầy);
  "An toàn, hiệu quả, dễ ứng dụng" → "Thực hành an toàn, dễ ứng dụng";
  dải cuối "...ấn huyệt an toàn, tự nhiên, hiệu quả." → "...ấn huyệt an toàn, tự nhiên." (bỏ ", hiệu quả", giữ nét chữ gốc).
Dùng: python3 -I sua_poster_ktv_k12.py vao.png ra.png logo.png chu.ttf(Fira Sans Condensed Medium)"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
vao, ra, logo, chu = sys.argv[1:5]
a = np.array(Image.open(vao).convert('RGB')).astype(float)
goc = a.copy()


def xoa(x0, y0, x1, y1, m, day=True):
    """Vá vùng mặt nạ m bằng khuếch tán (mỗi điểm lấy trung bình bốn điểm kề, lặp tới khi mịn)."""
    v = a[y0:y1, x0:x1]
    m = np.array(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
    m[:2] = False; m[:, :2] = False; m[:, -2:] = False
    if day:
        m[-2:] = False
    for _ in range(1500):
        tb = (np.roll(v, 1, 0) + np.roll(v, -1, 0) + np.roll(v, 1, 1) + np.roll(v, -1, 1)) / 4
        v[m] = tb[m]
    a[y0:y1, x0:x1] = v


def nen_toi(x0, y0, x1, y1, nguong=200):
    """Chỉ lấy nét chữ tối, ít màu; chừa mép ảnh màu bên phải."""
    v = a[y0:y1, x0:x1]
    return (v.mean(2) < nguong) & ((v.max(2) - v.min(2)) < 45)


# 1. Logo vòng tròn cũ (nền kem, nét xanh)
x0, y0, x1, y1 = 336, 6, 426, 83  # dưới y 81 là mũ chữ Ê của "NGHIÊM"
v = a[y0:y1, x0:x1]
m = (v.mean(2) < 238) | ((v[..., 1] - v[..., 2]) > 18)
m[-3:, 70:] = False  # góc dưới phải: mũ chữ Ê
xoa(x0, y0, x1, y1, m, day=False)
# 2. Hai nhãn nội dung đào tạo (chữ tối trên nền kem), cột chữ x 536–872
xoa(536, 826, 874, 892, nen_toi(536, 826, 874, 892))
xoa(536, 986, 874, 1044, nen_toi(536, 986, 874, 1044))
# 3. Dải cuối: chữ trắng trên nền xanh. Bỏ ", hiệu quả" rồi dời dấu chấm lại sau "nhiên".
#    Vùng ", hiệu quả." do dò cột chữ sáng trên dòng 2.
# Đo trên ảnh gốc: chân phải chữ "n" (nhiên) tới x 911; dấu phẩy x 911–916, y 1218–1226; "hiệu quả." từ x 924 tới 1030;
# dấu chấm gốc x 1023–1028, y 1219–1227.
dy0, dy1 = 1194, 1235
v = a[dy0:dy1, 905:1036]
m = v.mean(2) > 120
m = np.array(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
yy, xx = np.mgrid[dy0:dy1, 905:1036]
m &= (xx >= 912) | (yy >= 1223) | ((xx >= 911) & (yy >= 1216))   # chừa chân chữ "n"
m[:2] = False; m[-1:] = False; m[:, -2:] = False
for _ in range(1500):
    tb = (np.roll(v, 1, 0) + np.roll(v, -1, 0) + np.roll(v, 1, 1) + np.roll(v, -1, 1)) / 4
    v[m] = tb[m]
a[dy0:dy1, 905:1036] = v
cham = goc[1216:1230, 1022:1032]
nen = a[1216:1230, 912:922]
w = np.clip((cham.mean(2, keepdims=True) - 110) / 120, 0, 1)
a[1216:1230, 912:922] = nen * (1 - w) + cham * w
im = Image.fromarray(a.clip(0, 255).astype('uint8'))
mem = im.filter(ImageFilter.GaussianBlur(1.2))
for b in [(336, 6, 405, 82)]:
    im.paste(mem.crop(b), b[:2])
im = im.convert('RGBA')
hoa = Image.open(logo).convert('RGBA').resize((78, 78), Image.LANCZOS)
im.alpha_composite(hoa, (342, 8))
d = ImageDraw.Draw(im)
F = ImageFont.truetype(chu, 22)  # Fira Sans Condensed Medium: rộng và đậm gần chữ gốc
MAU = (36, 38, 30, 255)
for y, s in ((857, 'Hỗ trợ thư giãn,'), (884, 'giảm căng cơ'), (1009, 'Thực hành an toàn, dễ ứng dụng'), (1035, 'trong chăm sóc sức khỏe cộng đồng')):
    d.text((541, y), s, font=F, fill=MAU, anchor='ls')
im.convert('RGB').save(ra)
