"""Hình tròn "sáng và tối" của trang Tự dưỡng sinh, và dải cảnh đêm của bài buổi tối.
Chạy ở gốc kho: python3 -I anh-goc/suc-khoe-tu-than/sang_toi.py (dùng tranh đã tách ở site/assets/img/chin-dong-tac/)"""
from PIL import Image, ImageDraw, ImageFilter

A, RA = 'site/assets/img/chin-dong-tac/', 'site/assets/img/suc-khoe-tu-than/'
mo = lambda t: Image.open(t).convert('RGBA')
nen = mo(RA + 'an-uong.webp')
X, Y, R, S = 316, 313, 260, 3
sang = mo(A + 'bia-sang.webp').crop((10, 20, 650, 660)).resize((R * 2, R * 2), Image.LANCZOS)
toi = mo(A + 'bia-dt.webp').crop((430, 0, 800, 370)).resize((R * 2, R * 2), Image.LANCZOS)
# nửa trái buổi sáng, nửa phải buổi tối, nối bằng đường cong mềm như hình âm dương
m = Image.new('L', (R * 2 * S, R * 2 * S), 0)
d = ImageDraw.Draw(m)
d.rectangle((R * S, 0, R * 2 * S, R * 2 * S), fill=255)
d.ellipse((R * S * .62, 0, R * S * 1.38, R * S), fill=255)
d.ellipse((R * S * .62, R * S, R * S * 1.38, R * 2 * S), fill=0)
m = m.resize((R * 2, R * 2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
hai = Image.composite(toi, sang, m)
tron = Image.new('L', (R * 2 * S,) * 2, 0)
ImageDraw.Draw(tron).ellipse((0, 0, R * 2 * S, R * 2 * S), fill=255)
nen.paste(hai, (X - R, Y - R), tron.resize((R * 2, R * 2), Image.LANCZOS))
nen.save(RA + 'sang-toi.webp', quality=86, method=6)
mo(A + 'bia-dt.webp').convert('RGB').crop((0, 0, 835, 300)).save(RA + 'dem.webp', quality=84, method=6)
mo(A + 'bia.webp').convert('RGB').crop((0, 0, 1619, 260)).save(RA + 'dem-ngang.webp', quality=84, method=6)
