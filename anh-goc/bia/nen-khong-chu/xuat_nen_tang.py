"""Ảnh đầu trang Nền tảng chuyên môn: cắt phần bàn đá (cối thuốc, sách, đồ hình kinh lạc) từ tranh nền không chữ Thầy gửi.
Chạy: python3 -I anh-goc/bia/nen-khong-chu/xuat_nen_tang.py"""
import pathlib
from PIL import Image

D = pathlib.Path(__file__).resolve().parent
RA = D.parents[2] / 'site/assets/img/bia'
im = Image.open(D / 'nhan-y-dao-nen-goc-thay-gui.png').convert('RGB')
im.crop((0, 170, 1200, 770)).save(RA / 'nen-tang-1200.webp', quality=84, method=6)
im.crop((570, 250, 1200, 770)).save(RA / 'nen-tang-dt.webp', quality=84, method=6)  # điện thoại: chỉ sách, đồ hình, hoa sen
