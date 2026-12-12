"""Ảnh Góc Hiểu mình (11/12/2026): lấy từ kho ảnh Thầy gửi (anh-goc/kho-anh/cat), không mặt người.
Tên ra theo số bài trong noi-dung/<góc>.txt (site/assets/img/<góc>/bai-01 …). Chạy từ gốc repo: python3 -I anh-goc/hieu-minh/xuat.py"""
from PIL import Image
import pathlib
GOC = pathlib.Path('anh-goc/kho-anh/cat')
BO = {'goc-hieu-minh': ['san-tap-05', 'san-tap-03', 'cong-tre-02', 'san-tap-06', 'san-tap-08', 'cong-tre-05', 'cong-tre-03', 'san-tap-04',
         'cong-tre-07', 'ban-hoc-04', 'ban-hoc-06', 'san-tap-07', 'thao-duoc-02', 'thao-duoc-05', 'cong-tre-08'],
      'goc-duong-sinh': ['san-tap-01', 'san-tap-02', 'san-tap-07', 'cong-tre-01', 'cong-tre-04', 'cong-tre-06', 'san-tap-06', 'san-tap-08', 'cong-tre-05',
                         'thao-duoc-01', 'thao-duoc-03', 'thao-duoc-04', 'thao-duoc-06', 'thao-duoc-07', 'cong-tre-03'],
      'goc-yhct': ['ban-hoc-01', 'cong-tre-02', 'san-tap-03', 'ban-hoc-05', 'thao-duoc-01', 'cong-tre-06', 'ban-hoc-07', 'thao-duoc-anh-chup-01',
                   'san-tap-04', 'ban-hoc-08', 'ban-hoc-09', 'san-tap-05', 'thao-duoc-02', 'ban-hoc-10', 'cong-tre-01'],
      'goc-thien-tap': ['san-tap-05', 'san-tap-06', 'san-tap-01', 'ban-hoc-03', 'san-tap-02', 'san-tap-08', 'san-tap-07', 'san-tap-03',
                        'cong-tre-03', 'cong-tre-04', 'cong-tre-05', 'ban-hoc-06'],
      'goc-doc': ['ban-hoc-02', 'ban-hoc-04', 'cong-tre-07', 'ban-hoc-08', 'thao-duoc-03', 'san-tap-02', 'san-tap-06', 'thao-duoc-04', 'cong-tre-01']}
for goc, NGUON in BO.items():
  RA = pathlib.Path('site/assets/img') / goc
  RA.mkdir(parents=True, exist_ok=True)
  for i, nguon in enumerate(NGUON, 1):
      a = Image.open(GOC / f'{nguon}.jpg').convert('RGB')
      w, h = a.size  # cắt 4:3 giữa ảnh
      nh = min(h, int(w * 3 / 4)); nw = int(nh * 4 / 3)
      a = a.crop(((w - nw) // 2, (h - nh) // 2, (w - nw) // 2 + nw, (h - nh) // 2 + nh)).resize((688, 516), Image.LANCZOS)
      a.resize((480, 360), Image.LANCZOS).save(RA / f'bai-{i:02d}-480.webp', quality=80)
      a.save(RA / f'bai-{i:02d}-720.webp', quality=82)
      a.save(RA / f'bai-{i:02d}-720.jpg', quality=84, optimize=True)
