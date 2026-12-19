import json, sys, html, base64, pathlib
d = json.load(open(sys.argv[1], encoding='utf-8'))
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
e = html.escape
IC = {
 'yoga': '<circle cx="24" cy="9" r="4"/><path d="M24 14v12M12 22l12 4 12-4M15 40l9-8 9 8M10 40h28"/>',
 'la': '<path d="M38 8C18 8 10 20 10 32c0 4 2 8 2 8s4-2 8-2c12 0 20-10 18-30z"/><path d="M12 40C18 30 26 22 34 14"/>',
 'so': '<rect x="10" y="7" width="28" height="34" rx="3"/><path d="M16 16h16M16 23h16M16 30h10"/>',
 'khien': '<path d="M24 6l15 6v10c0 10-6 17-15 20C15 39 9 32 9 22V12z"/><path d="M17 24l5 5 9-10"/>',
 'lich': '<rect x="8" y="10" width="32" height="30" rx="3"/><path d="M8 18h32M16 6v8M32 6v8"/>',
 'gio': '<circle cx="24" cy="24" r="16"/><path d="M24 14v10l7 5"/>',
 'dia': '<path d="M24 42s13-13 13-23a13 13 0 0 0-26 0c0 10 13 23 13 23z"/><circle cx="24" cy="19" r="5"/>',
}
ic = lambda k, c='': f'<svg class="ic {c}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg>'
o4 = [('yoga', '50H YOGA TRỊ LIỆU', 'Yoga trị liệu và vận động phục hồi'),
      ('la', '50H YHCT ỨNG DỤNG', 'Kỹ năng chăm sóc sức khỏe ứng dụng YHCT'),
      ('so', 'XÂY DỰNG GIÁO ÁN', 'Chú trọng thực hành và kỹ năng hướng dẫn'),
      ('khien', 'AN TOÀN', 'Hướng dẫn phù hợp với từng người')]
cho = lambda s: f'<span class="cho">{e(s)}</span>' if s.startswith('[') else e(s)
out = f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Cormorant+Garamond:wght@600;700&family=Dancing+Script:wght@600;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--xanh:#0F3D1F;--la:#4F8F2E;--sage:#5d7a4e;--vang:#C9A14A;--kem:#F6F1E6;--chu:#26331f}}
body{{width:1080px;height:1528px;font-family:'Be Vietnam Pro',sans-serif;color:var(--chu);background:var(--kem);overflow:hidden;position:relative}}
.nen{{position:absolute;inset:0;background:radial-gradient(ellipse at 80% 18%,#fffdf6 0,#f6f1e6 45%,#efe7d6 100%)}}
.la-goc{{position:absolute;left:-30px;top:-20px;width:230px;opacity:.55;color:var(--sage)}}
.anh{{position:absolute;right:0;top:0;width:520px;height:800px;overflow:hidden;border-bottom-left-radius:260px 220px}}
.anh img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%}}
.anh:after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,var(--kem) 0,rgba(246,241,230,0) 22%)}}
.ten{{position:absolute;right:40px;top:712px;background:var(--xanh);color:#fff;padding:12px 26px;border-radius:40px;text-align:center;box-shadow:0 6px 18px rgba(0,0,0,.18)}}
.ten b{{display:block;font-family:'Dancing Script';font-size:32px;font-weight:700;color:#F7C744;line-height:1.1}}
.ten small{{font-size:15px;letter-spacing:.06em}}
.huy{{position:absolute;right:430px;top:60px;width:190px;height:190px;border-radius:50%;background:var(--sage);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:3px solid #fff;outline:2px solid var(--sage);font-weight:600;font-size:19px;line-height:1.35;letter-spacing:.04em;z-index:3}}
.huy big{{font-family:'Be Vietnam Pro';font-size:50px;line-height:1;font-weight:700;color:#F7C744}}
.dau{{position:absolute;left:70px;top:50px;width:470px;text-align:center}}
.dau img{{width:96px}}
.dau .tt{{font-size:20px;letter-spacing:.22em;font-weight:600;color:var(--xanh);margin-top:6px}}
.dau .pt{{font-size:16px;letter-spacing:.18em;color:var(--sage);margin-top:6px;display:flex;align-items:center;gap:12px;justify-content:center}}
.dau .pt:before,.dau .pt:after{{content:'';width:46px;height:1.5px;background:var(--sage)}}
.td{{position:absolute;left:64px;top:290px;width:600px}}
.td h1{{white-space:nowrap;font-family:'Cormorant Garamond';font-weight:700;font-size:98px;line-height:.95;color:var(--xanh);letter-spacing:.01em}}
.td .vt{{font-family:'Dancing Script';font-weight:700;font-size:86px;color:var(--la);line-height:1;margin-top:4px;transform:rotate(-4deg);transform-origin:left;white-space:nowrap}}
.td .gach{{width:300px;height:5px;border-radius:5px;background:linear-gradient(90deg,var(--vang),rgba(201,161,74,0));margin:16px 0 0 40px}}
.td .k{{margin-top:26px;font-weight:700;font-size:25px;line-height:1.45;letter-spacing:.03em;color:var(--xanh)}}
.td .dt{{margin-top:14px;display:inline-block;background:var(--xanh);color:#F7C744;font-weight:600;font-size:19px;letter-spacing:.03em;padding:8px 18px;border-radius:30px}}
.td .sen{{display:flex;align-items:center;gap:14px;margin:16px 0;color:var(--vang)}}
.td .sen:before,.td .sen:after{{content:'';flex:1;height:1.5px;background:var(--vang);opacity:.6}}
.td p.m{{font-size:21px;line-height:1.5;max-width:470px;font-style:italic;color:var(--sage)}}
.o4{{position:absolute;left:36px;right:36px;top:836px;display:grid;grid-template-columns:repeat(4,1fr);background:#ebe3d1;border-radius:6px;padding:26px 0}}
.o4>div{{text-align:center;padding:0 18px;border-left:1.5px solid #cfc3a8}}
.o4>div:first-child{{border:0}}
.o4 .ic{{width:54px;height:54px;color:var(--xanh)}}
.o4 b{{display:block;font-size:19px;white-space:nowrap;letter-spacing:.04em;color:var(--xanh);margin:12px 0 8px;line-height:1.3}}
.o4 span{{font-size:16px;line-height:1.45;color:#4a5440}}
.ud{{position:absolute;left:36px;top:1080px;width:350px;height:270px;background:var(--sage);color:#fff;text-align:center;padding:34px 22px;clip-path:polygon(2% 4%,98% 0,100% 50%,97% 97%,3% 100%,0 55%)}}
.ud .t1{{font-size:24px;font-weight:600;letter-spacing:.06em}}
.ud .t2{{font-family:'Be Vietnam Pro';font-weight:700;font-size:54px;color:#F7D78A;line-height:1.05;margin:6px 0}}
.ud .t3{{font-size:21px;font-weight:600;letter-spacing:.03em;line-height:1.35}}
.ud .t4{{font-size:15px;opacity:.85;margin-top:10px}}
.tg{{position:absolute;left:414px;top:1080px;width:400px}}
.tg h3{{font-size:21px;letter-spacing:.08em;color:var(--xanh);margin-bottom:16px}}
.tg li{{list-style:none;display:flex;gap:14px;align-items:center;margin-bottom:12px;font-size:18px;font-weight:500;line-height:1.35}}
.tg .ic{{flex:none;width:44px;height:44px;padding:9px;border-radius:50%;background:var(--xanh);color:#fff}}
.ql{{position:absolute;left:830px;top:1072px;width:226px;border-left:1.5px solid #cfc3a8;padding-left:22px;height:260px}}
.ql h3{{font-family:'Dancing Script';font-size:44px;color:var(--xanh);font-weight:700}}
.ql li{{font-size:16.5px;line-height:1.4;margin:6px 0 0 18px}}
.chan{{position:absolute;left:0;right:0;bottom:0;height:140px;background:var(--xanh);color:#fff;display:grid;grid-template-columns:1.25fr 1fr .8fr;align-items:center;padding:0 46px}}
.chan .a b{{display:block;white-space:nowrap;font-family:'Dancing Script';font-size:29px;color:#F7C744;font-weight:700}}
.chan .a span{{font-size:16px;letter-spacing:.14em}}
.chan .bb{{text-align:center;font-size:17px;line-height:1.6}}
.chan .bb small{{display:block;letter-spacing:.2em;font-size:14px;opacity:.85}}
.chan .bb strong{{font-size:26px;color:#F7C744;letter-spacing:.04em}}
.chan .c{{text-align:center;border-left:1.5px solid rgba(255,255,255,.35);font-size:16px;letter-spacing:.1em;line-height:1.6}}
.cho{{color:#b23b2b;font-style:italic}}
</style></head><body>
<div class="nen"></div>
<svg class="la-goc" viewBox="0 0 200 200" fill="currentColor"><path d="M20 190C60 120 90 70 160 10" stroke="currentColor" stroke-width="3" fill="none"/><ellipse cx="60" cy="140" rx="30" ry="10" transform="rotate(-50 60 140)"/><ellipse cx="90" cy="95" rx="30" ry="10" transform="rotate(-40 90 95)"/><ellipse cx="118" cy="58" rx="28" ry="9" transform="rotate(-35 118 58)"/><ellipse cx="45" cy="105" rx="26" ry="9" transform="rotate(-80 45 105)"/><ellipse cx="80" cy="55" rx="24" ry="8" transform="rotate(-75 80 55)"/></svg>
<div class="anh"><img src="data:image/jpeg;base64,{b64(d['anh'])}"></div>
<div class="ten"><b>Y sĩ YHCT Nguyễn Quý Nhơn</b><small>ĐỨC NGHIÊM TRÍ · GIẢNG DẠY</small></div>
<div class="huy"><span>{d["huy"][0]}</span><big>{d["huy"][1]}</big><span>{d["huy"][2]}</span></div>
<div class="dau"><img src="data:image/png;base64,{b64('logo.png')}"><p class="tt">ĐỨC NGHIÊM TRÍ</p><p class="pt">SỨC KHỎE TỈNH THỨC VIỆT</p></div>
<div class="td"><h1>CHIÊU SINH</h1><p class="vt">Yoga Trị liệu</p><div class="gach"></div>
<p class="k">ĐÀO TẠO HUẤN LUYỆN VIÊN<br>YOGA TRỊ LIỆU 100H · ĐÀ NẴNG</p>
<p class="dt">{e(d["doi_tuong"])}</p><p class="sen">✿</p>
<p class="m">Không chỉ học để làm nghề, mà còn học để hiểu mình, biết chăm sóc và sống tỉnh thức hơn mỗi ngày.</p></div>
<div class="o4">{''.join(f'<div>{ic(k)}<b>{e(t)}</b><span>{e(m)}</span></div>' for k,t,m in o4)}</div>
<div class="ud"><p class="t1">{e(d['uu_dai_tren'])}</p><p class="t2">{cho(d['uu_dai_lon'])}</p><p class="t3">{cho(d['uu_dai_duoi'])}</p><p class="t4">{e(d['uu_dai_ghi'])}</p></div>
<div class="tg"><h3>THÔNG TIN KHÓA HỌC</h3><ul>
<li>{ic('lich')}<span>{cho(d['khai_giang'])}</span></li>
<li>{ic('gio')}<span>{d['lich_hoc']}</span></li>
<li>{ic('dia')}<span>Greenlife Yoga &amp; Thiền<br>52 Hà Văn Tính, Liên Chiểu, Đà Nẵng</span></li></ul></div>
<div class="ql"><h3>Quyền lợi</h3><ul>{''.join(f'<li>{cho(x)}</li>' for x in d['quyen_loi'])}</ul></div>
<div class="chan"><div class="a"><b>Hiểu mình · Biết chăm sóc · Sống tỉnh thức</b><span>ĐỂ YÊU THƯƠNG TIẾP TỤC ĐƯỢC TRAO ĐI</span></div>
<div class="bb"><small>ĐĂNG KÝ QUAN TÂM</small><strong>Hotline/Zalo 0915.472.315</strong><br>nguyenquynhon.com</div>
<div class="c">{d["chan_phai"]}</div></div>
</body></html>'''
open(sys.argv[2], 'w', encoding='utf-8').write(out)
