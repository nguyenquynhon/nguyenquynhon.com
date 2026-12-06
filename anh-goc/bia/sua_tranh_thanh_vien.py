"""Tranh Thành viên (06/12/2026): sau khi xóa câu giới thiệu và 4 ô Yoga/Dưỡng sinh/Thiền/Hơi thở (xoa_vung.py),
viết lời mới và 5 ô danh xưng (biểu tượng lấy từ trang /dang-ky/ đã dựng). Tạo tvov/lop.html để Playwright chụp nền trong suốt.
Dùng: sua_tranh_thanh_vien.py thu-muc-ra duong-dan-phong.ttf"""
import re, sys, pathlib
ra, phong = sys.argv[1:3]
# Biểu tượng lấy từ trang đã dựng (chạy python3 build.py trước): mỗi thẻ .dx-the có một <svg> từ bt().
trang = pathlib.Path('site/dang-ky/index.html').read_text()
BT = dict(zip(['hat', 'nguoi', 'sach', 'ban-tay', 'tim'], re.findall(r'<li class="dx-the[^"]*" id="[^"]+"><details><summary><svg[^>]*>(.*?)</svg>', trang)))
DX = [('hat', 'Sơ duyên', 'Người bắt đầu<br>kết nối'), ('nguoi', 'Thiện hữu', 'Người bạn<br>đồng hành'),
      ('sach', 'Tinh tấn', 'Chủ động học tập<br>và thực hành'), ('ban-tay', 'Hộ trì', 'Chung tay gìn giữ<br>cộng đồng'),
      ('tim', 'Phụng sự', 'Đóng góp năng lực<br>phục vụ cộng đồng')]
X = [8.9, 25.6, 42.3, 59, 75.7]
o = ''.join(f'<div class="o" style="left:{x}%"><svg viewBox="0 0 64 64" fill="none" stroke="#F1D58E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{BT[b]}</svg><b>{t}</b><span>{m}</span></div>' for (b, t, m), x in zip(DX, X))
html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:CG;src:url("file://{phong}")}}
html,body{{margin:0;background:transparent}} .k{{position:relative;width:1199px;height:1312px;font-family:CG}}
.dan{{position:absolute;top:700px;left:0;right:0;text-align:center;color:#F6E7C4;font-size:40px;font-weight:600;letter-spacing:.01em;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.phu{{position:absolute;top:760px;left:0;right:0;text-align:center;color:#E9C977;font-size:23px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;text-shadow:0 2px 8px rgba(0,0,0,.6)}}
.o{{position:absolute;top:852px;width:15.4%;height:150px;box-sizing:border-box;border:1.5px solid rgba(233,201,119,.75);border-radius:18px;background:rgba(10,30,24,.55);display:flex;flex-direction:column;align-items:center;padding-top:12px;text-align:center}}
.o svg{{width:44px;height:44px}} .o b{{color:#F6E7C4;font-size:29px;font-weight:700;line-height:1.1;margin-top:6px}}
.o span{{color:#E6D9B8;font-size:17px;font-weight:600;line-height:1.2;margin-top:5px}}
</style><div class="k"><div class="dan">Gieo duyên · Kết nối · Tinh tấn · Hộ trì · Phụng sự</div><div class="phu">Năm danh xưng thành viên</div>{o}</div>'''
pathlib.Path(ra, 'lop.html').write_text(html)
