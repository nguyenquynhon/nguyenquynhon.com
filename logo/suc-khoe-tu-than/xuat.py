"""Logo "Sức Khỏe Tự Thân" (Thầy Nhơn gửi 02/01/2027): biểu tượng app, logo màn mở đầu, thẻ app ở trang chủ, logo đủ chữ đóng vào tài liệu khóa học.
Chỉ cắt từ hình gốc, không vẽ lại. Chạy: python3 -I logo/suc-khoe-tu-than/xuat.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
D = Path(__file__).parent; AP = D.parents[1] / 'site/assets/img/app'
NGA = (255, 250, 236)
g = Image.open(D / 'goc-thay-gui.png').convert('RGBA')
# viền tách nền của hình gốc còn vụn màu rất mờ: bỏ phần gần như trong suốt
a = np.asarray(g).astype(np.float32); al = np.clip((a[..., 3] - 70) / 150, 0, 1) * 255; g = Image.fromarray(np.dstack([a[..., :3], al]).astype(np.uint8))
hinh = g.crop((250, 98, 984, 806)); du = g.crop((50, 90, 1204, 1120))  # phần hình · đủ chữ
def vuong(co, tile, tron=False):  # hình đặt giữa nền ngà; tron: đĩa ngà viền vàng
    s = co * 2; n = Image.new('RGBA', (s, s), (0, 0, 0, 0) if tron else NGA + (255,)); d = ImageDraw.Draw(n)
    if tron: d.ellipse((1, 1, s - 2, s - 2), NGA + (255,), (216, 166, 62, 255), max(4, s // 60))
    w = int(s * tile); k = hinh.resize((w, int(w * hinh.height / hinh.width)), Image.LANCZOS)
    n.alpha_composite(k, ((s - w) // 2, (s - k.height) // 2)); return n.resize((co, co), Image.LANCZOS)
for co, tile, ten in ((192, .84, '192'), (512, .84, '512'), (180, .84, '180'), (512, .62, '512-tron')):
    vuong(co, tile).convert('RGB').save(AP / f'icon-sktt-{ten}.png', optimize=True)
vuong(344, .76, True).save(AP / 'logo-sktt-dia.webp', quality=92, method=6)
hinh.resize((360, int(360 * hinh.height / hinh.width)), Image.LANCZOS).save(AP / 'logo-sktt-hinh.webp', quality=92, method=6)
du.resize((720, int(720 * du.height / du.width)), Image.LANCZOS).save(AP / 'logo-sktt-du-chu.webp', quality=92, method=6)
