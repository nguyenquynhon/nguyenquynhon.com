"""Ảnh thẻ bìa mỗi ngày của app (Thầy Nhơn giao 01/01/2027): cắt từ các ảnh Thầy đã gửi, không có chữ in sẵn, không thấy mặt người.
Chạy: python3 -I anh-goc/app/bia.py [thư mục album]  → site/assets/img/app/bia/<số>.webp (900×960) và tờ album để Thầy chọn.
Thêm ảnh: thêm một dòng vào BIA (số không dùng lại), rồi chạy build.py."""
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
GOC = Path(__file__).resolve().parents[2]
K, S = 'anh-goc/kho-anh/cat/', 'site/assets/img/'
# (số, trụ cột, tên, tệp, khung cắt theo phần trăm trái-trên-phải-dưới, tâm ngang và dọc khi cắt về khổ 900×960)
BIA = [
    (1, 'hoi-tho', 'Rừng tre buổi sớm', S + 'rung-tre-sang-960.webp', (0, .12, 1, 1), (.5, .7)),
    (2, 'hoi-tho', 'Núi sương, mặt trời lên', S + 'trang-chu/vuon-dt-tren-1024.webp', (0, .16, 1, 1), (.5, .3)),
    (3, 'hoi-tho', 'Bình minh trên núi', 'anh-goc/bia/nen-khong-chu/hieu-minh-nen-goc-thay-gui.png', (.0, .0, 1, .29), (1, .5)),
    (4, 'hoi-tho', 'Hồ sen trong sương', S + 'trang-chu/vuon-mt-1536.webp', (.1, .3, .97, .87), (.72, .5)),
    (5, 'hoi-tho', 'Lối tre có nắng', K + 'cong-tre-07.jpg', (0, 0, 1, 1), (.5, .4)),
    (6, 'van-dong', 'Hiên tập trong nắng', K + 'san-tap-04.jpg', (0, 0, 1, 1), (.5, .7)),
    (7, 'van-dong', 'Thảm tập bên rừng', K + 'san-tap-03.jpg', (0, 0, 1, 1), (.3, .5)),
    (8, 'van-dong', 'Hiên gỗ, cây xanh', K + 'san-tap-07.jpg', (0, 0, 1, 1), (.5, .8)),
    (9, 'van-dong', 'Đường đá trong vườn tre', K + 'cong-tre-04.jpg', (0, 0, 1, 1), (.5, .8)),
    (10, 'van-dong', 'Lối đi có đèn đá', K + 'cong-tre-03.jpg', (0, 0, 1, 1), (.6, .5)),
    (11, 'van-dong', 'Cổng tre', K + 'cong-tre-01.jpg', (0, 0, 1, 1), (.5, .75)),
    (12, 'an-uong', 'Mẹt gừng, sả, lá xanh', K + 'thao-duoc-02.jpg', (0, 0, 1, 1), (.5, .6)),
    (13, 'an-uong', 'Gừng sả ngoài vườn', K + 'thao-duoc-04.jpg', (0, 0, 1, 1), (.5, .8)),
    (14, 'an-uong', 'Chén trà buổi sớm', S + 'nt/song-tinh-thuc-800.webp', (0, .1, 1, .98), (.5, .6)),
    (15, 'an-uong', 'Mía, gừng và đường mía', S + 'duong-mia-thao-duoc.jpg', (0, 0, 1, 1), (.55, .5)),
    (16, 'an-uong', 'Rau lá thật trong mẹt', K + 'thao-duoc-anh-chup-01.jpg', (0, 0, 1, 1), (.5, .5)),
    (17, 'duong-sinh', 'Ngâm chân buổi tối', S + 'nt/biet-cham-soc-800.webp', (0, .1, 1, 1), (.5, .8)),
    (18, 'duong-sinh', 'Cối thuốc, sen và sách', 'anh-goc/bia/nen-khong-chu/nhan-y-dao-nen-goc-thay-gui.png', (.03, .0, .97, .575), (.75, .5)),
    (19, 'duong-sinh', 'Đèn lồng tre buổi tối', S + 'chin-dong-tac/bia-dt.webp', (0, 0, 1, .4), (.9, .5)),
    (20, 'duong-sinh', 'Lá ngải, gừng, sả', K + 'thao-duoc-06.jpg', (0, 0, 1, 1), (.5, .7)),
    (21, 'duong-sinh', 'Vườn thuốc hồ sen', S + 'su-kien/bia-doc.webp', (0, .42, 1, .95), (.5, .6)),
    (22, 'tam-hon', 'Ngồi yên đón mặt trời', S + 'nt/hieu-minh-800.webp', (0, .1, 1, 1), (.5, .8)),
    (23, 'tam-hon', 'Dưới tán cây lớn', K + 'vong-tron-06.jpg', (0, 0, 1, 1), (.7, .5)),
    (24, 'tam-hon', 'Vòng tròn trong nắng', K + 'vong-tron-09.jpg', (0, 0, 1, 1), (.6, .5)),
    (25, 'tam-hon', 'Trang sách bên đèn', K + 'ban-hoc-10.jpg', (0, 0, 1, 1), (.4, .6)),
    (26, 'tam-hon', 'Bàn gỗ, đèn tre', K + 'ban-hoc-03.jpg', (0, 0, 1, .8), (.5, .3)),
    (27, 'tam-hon', 'Bàn tay thiền bên suối', S + 'su-kien/lang-ngang.webp', (0, 0, 1, 1), (.72, .5)),
]
TEN = {'hoi-tho': 'Hơi thở', 'van-dong': 'Vận động', 'an-uong': 'Ăn uống', 'duong-sinh': 'Tự dưỡng sinh', 'tam-hon': 'Hàm dưỡng tâm hồn'}


def cat(x):
    im = ImageOps.exif_transpose(Image.open(GOC / x[3])).convert('RGB')
    w, h = im.size
    l, t, r, b = x[4]
    return ImageOps.fit(im.crop((int(l * w), int(t * h), int(r * w), int(b * h))), (900, 960), Image.LANCZOS, centering=x[5])


if __name__ == '__main__':
    ra = GOC / S / 'app/bia'
    anh = {x[0]: cat(x) for x in BIA}
    for so, im in anh.items():
        im.save(ra / f'{so}.webp', quality=74, method=6)
    if len(sys.argv) > 1:
        al = Path(sys.argv[1]); al.mkdir(parents=True, exist_ok=True)
        F = lambda n, c: ImageFont.truetype(c, n)
        ch = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'  # phông có dấu tiếng Việt trên máy
        for i, (t, ten) in enumerate(TEN.items(), 1):
            ds = [x for x in BIA if x[1] == t]
            hang = (len(ds) + 1) // 2
            o = Image.new('RGB', (1240, 190 + hang * 690 + 20), '#FBF6E9'); d = ImageDraw.Draw(o)
            f1, f2, f3 = F(70, ch), F(40, ch), F(46, ch)
            d.rectangle((0, 0, 1240, 150), fill='#0F3225'); d.rectangle((0, 150, 1240, 156), fill='#D9AE55')
            d.text((620, 72), f'{ten}', font=f1, fill='#FBE3A2', anchor='mm')
            for j, x in enumerate(ds):
                X, Y = 40 + j % 2 * 600, 190 + j // 2 * 690
                if j == len(ds) - 1 and j % 2 == 0: X = 340
                im = anh[x[0]].resize((560, 597), Image.LANCZOS)
                m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 559, 596), 34, fill=255)
                o.paste(im, (X, Y), m)
                d.ellipse((X + 18, Y + 18, X + 102, Y + 102), fill='#E9BC57'); d.text((X + 60, Y + 57), str(x[0]), font=f3, fill='#1D1606', anchor='mm')
                d.text((X + 280, Y + 630), x[2], font=f2, fill='#1D2B22', anchor='mm')
            o.save(al / f'album-bia-{i}-{t}.jpg', quality=88)
