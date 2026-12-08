"""Sinh trang HTML 1080×1350 cho hình chia sẻ Đồng hồ sinh học tạng phủ (dùng chung dong_ho_svg() trong build.py).
Chạy từ thư mục gốc kho: python3 anh-goc/dong-ho/tao_html.py && node anh-goc/dong-ho/chup.js"""
import base64, pathlib, sys
GOC = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(GOC))
import build  # noqa: E402

logo = 'data:image/png;base64,' + base64.b64encode((GOC / 'site/assets/hoi-tho-tinh-thuc-160.png').read_bytes()).decode()
svg = build.dong_ho_svg(logo=logo, lien_ket=False)
html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8">{build.FONTS}
<style>html,body{{margin:0;background:#071011}}
.k{{width:1080px;height:1350px;box-sizing:border-box;padding:58px 56px 44px;background:radial-gradient(ellipse at 50% 46%,#123029 0%,#0B1817 52%,#071011 100%);
color:#F4EDDF;font-family:"Be Vietnam Pro",sans-serif;display:flex;flex-direction:column;align-items:center;position:relative;border:0}}
.k::after{{content:"";position:absolute;inset:22px;border:1px solid rgba(225,182,91,.45);border-radius:22px;pointer-events:none}}
.nho{{font-size:15px;letter-spacing:.34em;color:#E1B65B;margin:0}}
h1{{font:600 62px/1.05 "Cormorant Garamond",serif;color:#F3D386;margin:12px 0 6px;letter-spacing:.02em}}
.phu{{font:italic 500 25px/1.3 "Cormorant Garamond",serif;color:rgba(244,237,223,.82);margin:0}}
.dh-svg{{width:930px;height:930px;margin:14px 0 6px}}
.luu{{font-size:15px;color:rgba(244,237,223,.66);text-align:center;margin:0;max-width:980px;line-height:1.5}}
.ky{{display:flex;align-items:center;gap:14px;margin-top:16px}}
.ky img{{width:46px;height:46px}}
.ky b{{display:block;font:600 21px/1.2 "Cormorant Garamond",serif;letter-spacing:.14em;color:#F3D386}}
.ky span{{font:italic 500 17px/1.3 "Cormorant Garamond",serif;color:#E1B65B}}</style></head><body>
<div class="k" id="khung">
<p class="nho">DƯỠNG SINH THEO Y HỌC CỔ TRUYỀN</p>
<h1>Đồng hồ sinh học tạng phủ</h1>
<p class="phu">Hiểu giờ hoạt động tạng phủ để dưỡng sinh đúng cách</p>
{svg}
<p class="luu">Theo lý luận Tý Ngọ lưu chú của YHCT, không phải lịch hoạt động độc quyền của từng cơ quan theo sinh lý học hiện đại.<br>Nội dung mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
<div class="ky"><img src="{logo}" alt=""><div><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Hiểu mình · Biết chăm sóc · Sống tỉnh thức</span></div></div>
</div></body></html>'''
(pathlib.Path(__file__).parent / 'hinh-chia-se.html').write_text(html, encoding='utf-8')
print('đã tạo hinh-chia-se.html')
