"""Hình năm trụ cột Thầy Nhơn gửi 02/01/2027 (15 tấm, mỗi trụ cột 3). Gốc: /mnt/project-files/hinh-nam-tru-cot/ (không đưa vào kho vì nặng).
Xuất site/assets/img/app/tru/<mã>-<1..3>.webp (ngang 900) và -nho.webp (vuông 440, cắt vào điểm chính). Chạy: python3 anh-goc/app/nam_tru_cot.py
Hình minh họa: không dùng như ảnh hoạt động có thật."""
from pathlib import Path
from PIL import Image
GOC = Path('/mnt/project-files/hinh-nam-tru-cot'); RA = Path(__file__).resolve().parents[2] / 'site/assets/img/app/tru'
# mã trong app: (tên tệp gốc, [(trái, trên, cạnh) để cắt hình nhỏ])
CAT = {'hoi-tho': ('hoi-tho', [(449, 230, 750), (430, 330, 769), (0, 560, 700)]), 'van-dong': ('van-dong', [(0, 250, 700), (0, 420, 700), (0, 480, 700)]),
       'an-uong': ('an-uong', [(330, 560, 740), (150, 560, 740), (180, 560, 740)]), 'duong-sinh': ('tu-duong-sinh', [(330, 420, 760), (400, 560, 740), (80, 540, 720)]),
       'tam-hon': ('ham-duong-tam-hon', [(480, 600, 700), (250, 560, 740), (200, 560, 740)])}
if __name__ == '__main__':
    RA.mkdir(parents=True, exist_ok=True)
    for ma, (ten, cat) in CAT.items():
        for i, (x, y, c) in enumerate(cat, 1):
            im = Image.open(GOC / f'{ten}-{i}.png').convert('RGB')
            im.resize((900, round(900 * im.height / im.width)), Image.LANCZOS).save(RA / f'{ma}-{i}.webp', quality=74, method=6)
            im.crop((x, y, x + c, y + c)).resize((440, 440), Image.LANCZOS).save(RA / f'{ma}-{i}-nho.webp', quality=76, method=6)
