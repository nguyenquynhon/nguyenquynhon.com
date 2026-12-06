"""Sửa tranh Lời mở sau khi xóa: viết lại 2 tiêu đề thẻ và đặt logo Hơi thở tỉnh thức.
Dùng: sua_chu_loi_mo.py vao.png ra.png font.ttf logo.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
vao, ra, font, logo = sys.argv[1:5]
im = Image.open(vao).convert('RGBA')
f = ImageFont.truetype(font, 10)
f.set_variation_by_name('Bold')
def co(chu, rong):
    s = 10
    while True:
        g = ImageFont.truetype(font, s); g.set_variation_by_name('Bold')
        if g.getlength(chu) >= rong: return g
        s += 1
g = co('Thắp đèn', 128)
lop = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(lop)
VANG = (242, 214, 142, 255)
for x, y, t in [(260, 931, 'Thắp đèn'), (262, 962, 'Minh tâm'), (248, 1128, 'Ý nghĩa'), (262, 1160, 'logo Thức tỉnh')]:
    d.text((x, y), t, font=g, fill=VANG, anchor='ls')
bong = lop.filter(ImageFilter.GaussianBlur(3)); bong.putalpha(bong.getchannel('A').point(lambda v: v*0.35))
toi = Image.new('RGBA', im.size, (0,0,0,0)); toi.putalpha(lop.getchannel('A').filter(ImageFilter.GaussianBlur(2)).point(lambda v: v*0.5))
im = Image.alpha_composite(im, toi); im = Image.alpha_composite(im, lop)
L = Image.open(logo).convert('RGBA').resize((112, 112), Image.LANCZOS)
im.alpha_composite(L, (148-56, 1165-60))
im.convert('RGB').save(ra)
