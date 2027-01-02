"""Cảnh nền màn Hôm nay do Thầy Nhơn dựng (giao 02/01/2027, 19:10). Thêm cảnh: bỏ hình gốc vào GOC, tên bắt đầu bằng sang, trua, chieu hoặc toi
(ví dụ sang-01.png), chạy tệp này rồi python3 build.py. App tự bốc cảnh theo buổi, đổi cùng với câu; không phải sửa mã.
Quy cách: ngang 3:2, từ 2400×1600; góc trên bên trái trống (lời chào nằm đó); vật chính lệch phải, trong khoảng 50–75% chiều cao tính từ trên
(máy tính bảng nằm ngang cắt bớt trên và dưới); một phần tư dưới bị thẻ che; không chữ, logo, mặt người."""
import pathlib, re
from PIL import Image
GOC = pathlib.Path('/mnt/project-files/canh-hom-nay'); RA = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img/app/canh'; RA.mkdir(parents=True, exist_ok=True)
for f in sorted(GOC.glob('*')) if GOC.exists() else []:
    if f.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp'): continue
    m = re.match(r'(sang|trua|chieu|toi)[-_ ]*(\d+)', f.stem)
    if not m: print('bỏ qua, tên chưa đúng:', f.name); continue
    i = Image.open(f).convert('RGB'); 
    if i.width < 1500 or not 1.4 < i.width / i.height < 1.6: print('xem lại cỡ', f.name, i.size)
    i.thumbnail((1600, 1100), Image.LANCZOS); o = RA / f'{m[1]}-{int(m[2]):02d}.webp'; i.save(o, quality=80, method=6); print(o.name, i.size, o.stat().st_size // 1024, 'KB')
