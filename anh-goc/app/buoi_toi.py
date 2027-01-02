"""Cảnh hồ buổi tối cho màn Hôm nay: chỉnh màu từ hình hơi thở Thầy Nhơn gửi (02/01/2027), không vẽ thêm.
Chạy: python3 anh-goc/app/buoi_toi.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
A = Path(__file__).resolve().parents[2] / 'site/assets/img/app'
(A / 'buoi').mkdir(exist_ok=True)
for so in (1, 3):
    im = Image.open(A / f'tru/hoi-tho-{so}.webp').convert('RGB')
    a = np.asarray(im).astype(float) / 255
    xam = a @ [.3, .59, .11]
    b = a * .30 + xam[..., None] * .70                       # bớt màu
    b = b ** 1.75 * np.array([.50, .68, .86])                # tối, ngả xanh đêm
    sang = np.clip((xam - .88) / .12, 0, 1)                   # mặt trời thành vầng trăng
    q = np.asarray(Image.fromarray((sang * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))) / 255
    b = b + q[..., None] * np.array([.38, .35, .27])
    Image.fromarray((np.clip(b, 0, 1) * 255).astype('uint8')).save(A / f'buoi/toi-{so}.webp', quality=80, method=6)
