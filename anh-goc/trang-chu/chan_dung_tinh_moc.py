"""Chân dung trang chủ "Tĩnh Mộc 2027" (Thầy Nhơn giao 02/01/2027): giữ nguyên ảnh và khuôn hình tròn Thầy gửi,
chỉ bỏ vòng khung xanh để ảnh hòa vào nền giấy (viền mảnh màu gỗ làm bằng CSS). KHÔNG chỉnh khuôn mặt, màu hay độ nét."""
from PIL import Image
import pathlib
G = pathlib.Path(__file__).parent; RA = G.parents[1] / 'site/assets/img/trang-chu'
im = Image.open(G / 'chan-dung-khung-tron-goc-thay-gui.jpg').convert('RGB').crop((40, 40, 1214, 1214))  # vuông nội tiếp vành trong, CSS bo tròn
for w in (480, 800, 1174):
    im.resize((w, w), Image.LANCZOS).save(RA / f'thay-nhon-tinh-moc-{w}.webp', quality=88, method=6)
