"""Cắt ảnh 3:2 cho ba tin nổi ở trang chủ (TIN_NOI trong build.py). Chạy: python3 -I anh-goc/tin-noi/cat.py"""
import pathlib
from PIL import Image, ImageOps
G = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/img'
for ra, vao, tam in [('tot-nghiep-k01', 'cong-dong/lop-k01-yoga-tri-lieu-2.webp', (.5, .6)), ('le-tot-nghiep-2027', 'su-kien/yoga-an-binh.webp', (.5, 0))]:
    ImageOps.fit(Image.open(G / vao).convert('RGB'), (840, 560), Image.LANCZOS, centering=tam).save(G / f'tin-noi/{ra}.webp', quality=80, method=6)
