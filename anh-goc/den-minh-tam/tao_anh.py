"""Ảnh đại diện 50 bài Năm nhóm suy ngẫm (12/12/2026): cắt từ kho ảnh Thầy gửi (không mặt người).
Chạy: python3 -I anh-goc/den-minh-tam/tao_anh.py <thư mục kho-anh> <site/assets/img/den-minh-tam>
Ra: bai-NN-480.webp, bai-NN-720.webp, bai-NN-720.jpg (tỉ lệ 3:2)."""
import sys, pathlib
from PIL import Image
KHO, RA = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
RA.mkdir(parents=True, exist_ok=True)
C, M = 'cat/', 'moi-khong-gian/'
# (file, vùng cắt (x0,y0,x1,y1) hoặc None = cả ảnh)
DS = [(M + 'an-do-goc.png', (860, 800, 1199, 1120)), *[(C + f'ban-hoc-{i:02d}.jpg', None) for i in (1, 2, 4, 5, 6, 7, 8, 9, 10)],
      *[(C + f'cong-tre-{i:02d}.jpg', None) for i in range(1, 9)], (C + 'cong-tre-01.jpg', (0, 800, 1020, 1532)), (C + 'cong-tre-05.jpg', (250, 0, 693, 552)),
      *[(C + f'thao-duoc-{i:02d}.jpg', None) for i in range(1, 8)], (C + 'thao-duoc-anh-chup-01.jpg', None), (C + 'ban-hoc-03.jpg', (0, 560, 758, 1020)), (C + 'ban-hoc-06.jpg', (0, 200, 520, 549)),
      *[(C + f'san-tap-{i:02d}.jpg', None) for i in range(1, 9)], (M + 'nui-suong-goc.png', (100, 760, 420, 980)), (C + 'san-tap-01.jpg', (0, 0, 1020, 760)),
      (M + 'an-do-goc.png', (0, 1040, 660, 1312)), (M + 'an-do-goc.png', (460, 840, 840, 1070)), (M + 'an-do-goc.png', (840, 1040, 1199, 1312)),
      (M + 'nui-suong-goc.png', (0, 1080, 440, 1317)), (M + 'nui-suong-goc.png', (800, 960, 1194, 1317)), (M + 'nui-suong-goc.png', (880, 780, 1120, 990)),
      (M + 'vuon-tre-goc.png', (120, 520, 340, 770)), (M + 'vuon-tre-goc.png', (860, 540, 1100, 730)), (M + 'vuon-tre-goc.png', (0, 1010, 520, 1292)),
      (M + 'vuon-tre-goc.png', (780, 990, 1218, 1292))]
assert len(DS) == 50, len(DS)


def cat32(im):
    w, h = im.size
    if w / h > 1.5:
        nw = int(h * 1.5); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = int(w / 1.5); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))


for i, (f, v) in enumerate(DS, 1):
    im = Image.open(KHO / f).convert('RGB')
    if v:
        im = im.crop(v)
    im = cat32(im)
    for w in (480, 720):
        t = im.resize((w, int(w / 1.5)), Image.LANCZOS)
        t.save(RA / f'bai-{i:02d}-{w}.webp', quality=80)
        if w == 720:
            t.save(RA / f'bai-{i:02d}-720.jpg', quality=82, optimize=True)
print('xong', len(DS))
