# -*- coding: utf-8 -*-
"""Sinh bản xem trước ngôn ngữ thiết kế "Nhịp Tre" (9 trang tĩnh) vào thiet-ke-ux/xem-truoc/.
Chạy: python3 thiet-ke-ux/tao.py   (không đụng tới site/ hay build.py)"""
import os, random
RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'xem-truoc')

# ---------------- Biểu tượng nét mảnh ----------------
def ic(k):
    p = {
        'tim': '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
        'menu': '<path d="M4 7h16M4 12h16M4 17h10"/>',
        'lich': '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
        'la': '<path d="M5 19c0-8 6-14 14-14 0 8-6 14-14 14Z"/><path d="M5 19 14 10"/>',
        'tho': '<path d="M3 9h11a3 3 0 1 0-3-3M3 14h15a3 3 0 1 1-3 3M3 19h6"/>',
        'trang': '<path d="M12 3.5 3 10v10h6v-6h6v6h6V10Z"/>',
        'dau': '<path d="M8 4c-2 2-2 5 0 7l4 4c2 2 2 5 0 7M16 4c2 2 2 5 0 7"/>',
        'ngu': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/>',
        'tam': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
        'an': '<path d="M5 11h14a7 7 0 0 1-14 0ZM12 4v4M8.5 5.5l1 2M15.5 5.5l-1 2"/>',
        'van': '<circle cx="13" cy="4.5" r="2"/><path d="m7 21 3-7 3 2v5M10 14l1-5 4 3 3-1M8 10l3-1"/>',
        'zalo': '<path d="M4 5h16v11H9l-5 4Z"/>',
        'mui': '<path d="M5 12h14M13 6l6 6-6 6"/>',
        'dong-ho': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
        'nguoi': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 19c0-3.3 2.7-6 6-6s6 2.7 6 6M15 13.5c3 0 6 1.8 6 5.5"/>',
        'sach': '<path d="M4 5.5C7 4 10 4 12 6c2-2 5-2 8-.5V19c-3-1.5-6-1.5-8 .5-2-2-5-2-8-.5Z"/><path d="M12 6v13.5"/>',
    }[k]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

# ---------------- Tranh rừng tre sương (tự vẽ, không dùng ảnh ngoài) ----------------
def rung_tre(w=800, h=1000, seed=11):
    r = random.Random(seed)
    s = [f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rừng tre trong sương sớm (tranh tạm, chờ ảnh A01)">',
         '<defs><linearGradient id="bt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfc9a6"/><stop offset=".5" stop-color="#6d7a52"/><stop offset="1" stop-color="#16211a"/></linearGradient>',
         '<radialGradient id="ns" cx=".45" cy=".22" r=".55"><stop offset="0" stop-color="#fff3cf" stop-opacity=".95"/><stop offset=".5" stop-color="#f3e7b8" stop-opacity=".25"/><stop offset="1" stop-color="#fff3cf" stop-opacity="0"/></radialGradient>',
         '<linearGradient id="su" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6e0c4" stop-opacity="0"/><stop offset=".55" stop-color="#e6e0c4" stop-opacity=".5"/><stop offset="1" stop-color="#e6e0c4" stop-opacity="0"/></linearGradient>',
         '<linearGradient id="dat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16211a" stop-opacity="0"/><stop offset="1" stop-color="#0E1A14"/></linearGradient>',
         '<filter id="mo"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="mo2"><feGaussianBlur stdDeviation="1"/></filter></defs>',
         f'<rect width="{w}" height="{h}" fill="url(#bt)"/><rect width="{w}" height="{h}" fill="url(#ns)"/>']
    for i in range(7):
        x0 = 330 + i * 16; x1 = 120 + i * 95
        s.append(f'<path d="M{x0} 0 L{x1} {h} L{x1+55} {h} Z" fill="#fff6d8" opacity=".05"/>')
    lop = [(0.22, '#8a9670', 3, 6, 'mo'), (0.4, '#5d6c47', 5, 9, 'mo'), (0.65, '#34442b', 8, 14, 'mo2'), (0.95, '#18241a', 13, 24, '')]
    for op, mau, wmin, wmax, f in lop:
        n = {0.22: 34, 0.4: 24, 0.65: 14, 0.95: 8}[op]
        g = [f'<g opacity="{op}"' + (f' filter="url(#{f})"' if f else '') + '>']
        for _ in range(n):
            x = r.uniform(-30, w + 30)
            if op >= .65 and 280 < x < 520: x = r.choice([r.uniform(-30, 260), r.uniform(540, w + 30)])
            ww = r.uniform(wmin, wmax); lean = r.uniform(-30, 30)
            g.append(f'<path d="M{x:.1f} {h+10} C{x+lean*.2:.1f} {h*.6:.0f} {x+lean*.6:.1f} {h*.3:.0f} {x+lean:.1f} -20" stroke="{mau}" stroke-width="{ww:.1f}" fill="none" stroke-linecap="round"/>')
            y = h - r.uniform(30, 140)
            while y > 0:
                t = 1 - y / h; xx = x + lean * t
                g.append(f'<path d="M{xx-ww*.62:.1f} {y:.0f} h{ww*1.24:.1f}" stroke="#0d150f" stroke-opacity=".45" stroke-width="{max(1.2, ww*.16):.1f}"/>')
                y -= r.uniform(120, 190)
            for _k in range(r.randint(1, 4) if op >= .4 else 0):
                yl = r.uniform(40, h * .55); t = 1 - yl / h; xx = x + lean * t; d = r.choice([-1, 1]); L = r.uniform(22, 46) * (ww / 14 + .7)
                for j in range(r.randint(2, 4)):
                    a2 = r.uniform(.15, .55)
                    g.append(f'<path d="M{xx:.0f} {yl:.0f} q{d*L*.5:.0f} {-L*a2*.6:.0f} {d*L:.0f} {L*a2*.4+j*8:.0f} q{-d*L*.55:.0f} {L*.02:.0f} {-d*L:.0f} {-L*a2*.4-j*8:.0f}Z" fill="{mau}"/>')
        g.append('</g>'); s += g
        s.append(f'<rect y="{h*0.3:.0f}" width="{w}" height="{h*0.55:.0f}" fill="url(#su)" opacity="{0.85 - op*0.6:.2f}"/>')
    s.append(f'<rect y="{h*.7:.0f}" width="{w}" height="{h*.3:.0f}" fill="url(#dat)"/></svg>')
    return ''.join(s)

def anh(src, nhan, ti='ti-43', alt=''):
    return f'<div class="anh {ti}" data-nhan="{nhan}"><img src="img/{src}.webp" alt="{alt or nhan}"></div>'

MENU = [('khong-gian', 'Không gian'), ('thuc-hanh', 'Thực hành'), ('suc-khoe', 'Sức khỏe'), ('hoc-vien', 'Học viện'), ('cong-dong', 'Cộng đồng')]
TRANG = [('index', '00 · Ngôn ngữ thiết kế'), ('trang-chu', '01 Trang chủ'), ('khong-gian', '02 Không gian'), ('thuc-hanh', '03 Thực hành'),
         ('suc-khoe', '04 Sức khỏe'), ('hoc-vien', '05 Học viện'), ('cong-dong', '06 Cộng đồng'), ('chi-tiet', '07 Bài chi tiết'), ('phap-lanh', '08 Trang Pháp lành')]

def dau(hien=''):
    li = ''.join(f'<li><a href="{k}.html"{" aria-current=page" if k == hien else ""}>{t}</a></li>' for k, t in MENU)
    return f'''<header class="dau"><div class="khung dau__hang">
<a class="thuong-hieu" href="trang-chu.html"><img src="img/logo-tre-160.png" alt=""><span><b>Đức Nghiêm Trí</b><small>Sức khỏe Tỉnh thức Việt</small></span></a>
<ul class="menu">{li}</ul>
<div class="dau__phai"><button class="nut-tron" aria-label="Tìm kiếm">{ic("tim")}</button>
<a class="nut nut--nho" style="background:var(--dong);color:#1A1810" href="suc-khoe.html#dat-lich">Đặt lịch</a>
<button class="nut-tron nut-menu" aria-label="Mở menu">{ic("menu")}</button></div></div></header>'''

CHAN = f'''<footer class="chan"><div class="khung">
<div class="luoi-chan">
<div><img src="img/logo-tre-160.png" alt=""><p style="font:500 italic 22px/1.4 var(--serif);margin:14px 0 6px;color:var(--chu-dem)">Một niệm tỉnh thức – Một hành động lành – Một đời sống an vui.</p>
<p class="mo" style="color:var(--mo-dem);margin:0">Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt</p></div>
<div><h4>Khám phá</h4><ul><li>Không gian</li><li>Thực hành</li><li>Sức khỏe</li><li>Học viện</li><li>Cộng đồng</li></ul></div>
<div><h4>Bắt đầu</h4><ul><li>Hôm nay bạn cần gì?</li><li>Một phút tĩnh tâm</li><li>Đặt lịch chăm sóc</li><li>Người khởi xướng</li></ul></div>
<div><h4>Liên hệ</h4><ul><li>0915.472.315 · Zalo</li><li>ducnghiemtri@gmail.com</li><li>5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi</li></ul></div>
</div>
<p class="cuoi">Nội dung trên website mang tính chia sẻ kiến thức và thực hành, không thay thế chẩn đoán và điều trị y khoa. · Giấy phép hành nghề YHCT số 802/QNG-GPHN</p>
</div></footer>
<nav class="thanh-duoi" aria-label="Lối tắt"><a href="thuc-hanh.html" class="noi">{ic("la")}Thực hành hôm nay</a><a href="#">{ic("tim")}Tìm</a><a href="suc-khoe.html#dat-lich">{ic("lich")}Đặt lịch</a></nav>'''

def thanh_xt(hien):
    l = ' · '.join(f'<a href="{k}.html">{t}</a>' if k != hien else f'<b>{t}</b>' for k, t in TRANG)
    return (f'<div class="xt"><span>BẢN XEM TRƯỚC «Nhịp Tre» · chữ có nhãn <span class="mau">mẫu</span> là ví dụ bố cục, chưa phải nội dung đăng.</span>'
            f'<span>{l}</span><button onclick="document.documentElement.classList.toggle(\'wf\')">Bật/tắt khung (wireframe)</button><button onclick="document.documentElement.classList.toggle(\'phong-b\')">Đổi phông tiêu đề A/B</button></div>')

def trang(ten, tieu_de, than, chan=True, dau_trang=True):
    hien = ten if ten in dict(MENU) else ''
    html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{tieu_de} · Nhịp Tre · Đức Nghiêm Trí</title><meta name="claude:search" content="Bản xem trước ngôn ngữ thiết kế website Nhịp Tre cho một không gian sức khỏe tỉnh thức: chín trang mẫu nền tối và nền giấy ngà, logo tre xanh. Người xem bấm qua trang chủ, các khu và trang thực hành, bật chế độ khung xám (wireframe) và đổi phông tiêu đề. Giống một bộ mockup UX/UI web responsive."><meta name="robots" content="noindex"><link rel="stylesheet" href="nhip-tre.css">
<script>var q=location.search;if(q.indexOf('khung')>-1)document.documentElement.classList.add('wf');if(q.indexOf('phongb')>-1)document.documentElement.classList.add('phong-b');if(q.indexOf('chup')>-1)document.documentElement.classList.add('chup');</script></head>
<body class="{ten}">{thanh_xt(ten)}{dau(hien) if dau_trang else ''}<main>{than}</main>{CHAN if chan else ''}</body></html>'''
    open(os.path.join(RA, ten + '.html'), 'w', encoding='utf-8').write(html)

M = '<span class="mau">mẫu</span>'

# ======================= 01 TRANG CHỦ =======================
trang_chu = f'''
<section class="dem hero"><div class="khung">
<div class="hero__anh" data-nhan="Tranh rừng tre sương sớm (tự vẽ)">{rung_tre()}</div>
<div class="hero__chu"><p class="mat">Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt</p>
<h1>Trở về với<br>chính mình</h1>
<p class="dan mo">Không gian chia sẻ tri thức và thực hành chăm sóc sức khỏe thuận tự nhiên. Không ai cần hoàn hảo mới có thể bắt đầu.</p>
<div class="hero__nut"><a class="nut nut--chinh" href="#can-gi">Hôm nay bạn cần gì?</a><a class="nut nut--phu" href="phap-lanh.html">Một phút tĩnh tâm</a></div></div>
</div></section>

<section class="dem khoi--gon" style="padding-top:8px"><div class="khung">
<div class="dau-khoi"><p class="mat">Ba cánh cửa</p><h2 style="font-size:clamp(26px,5vw,40px)">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</h2></div>
<div class="ba-cua">
<a class="cua" href="khong-gian.html">{anh("mt-tinh-tam","Ảnh: ngồi yên đón bình minh","ti-34")}<b>Hiểu mình</b><span>Nhận biết thân, tâm và cảm xúc đang có mặt.</span></a>
<a class="cua" href="suc-khoe.html">{anh("yoga-tri-lieu","Ảnh: tập cùng nhau ngoài trời","ti-34")}<b>Biết chăm sóc</b><span>Chọn việc phù hợp để chăm sóc sức khỏe.</span></a>
<a class="cua" href="thuc-hanh.html">{anh("thu-vien","Ảnh: chén trà, tấm thảm","ti-34")}<b>Sống tỉnh thức</b><span>Nhận biết trong từng hơi thở, lời nói, việc làm.</span></a>
</div></div></section>

<section class="dem khoi" id="can-gi"><div class="khung">
<div class="hop-can"><div><p class="mat">Bắt đầu từ điều bạn cần</p><h2>Hôm nay bạn cần gì?</h2><p class="mo" style="margin-top:10px">Chọn một điều nhỏ để chăm sóc bản thân. Mỗi lựa chọn dẫn tới vài thực hành ngắn và thông tin chăm sóc phù hợp.</p></div>
<div><div class="chips">
<a class="chip" href="thuc-hanh.html">{ic("dau")}Đau mỏi</a><a class="chip" href="thuc-hanh.html">{ic("ngu")}Giấc ngủ</a><a class="chip" href="thuc-hanh.html">{ic("tho")}Hơi thở</a>
<a class="chip" href="thuc-hanh.html">{ic("tam")}Cảm xúc</a><a class="chip" href="thuc-hanh.html">{ic("an")}Dinh dưỡng</a><a class="chip" href="thuc-hanh.html">{ic("van")}Vận động</a></div>
<p style="margin:18px 0 0;font-size:15px" class="mo">Cần người chăm sóc trực tiếp? <a class="lien" href="suc-khoe.html">Xem cách chăm sóc tại Sức khỏe</a></p></div></div>
</div></section>

<section class="dem khoi" style="padding-top:0"><div class="khung" style="display:grid;gap:40px">
<div style="display:grid;gap:28px" class="th-ngay">
<div><div class="dau-khoi dau-khoi--hang"><div><p class="mat">Thực hành mỗi ngày</p><h2>Một việc nhỏ, làm đều</h2></div><a class="lien" href="thuc-hanh.html">Tất cả thực hành</a></div>
<a class="hang" href="phap-lanh.html">{anh("mt-biet-on","Ảnh: hoa sen sáng")}<div><h3>Một phút tĩnh tâm</h3><p>Dừng lại và nhận biết chính mình.</p></div></a>
<a class="hang" href="phap-lanh.html">{anh("phap-lanh","Ảnh: ngồi thở bên hồ")}<div><h3>Một Pháp lành {M}</h3><p>Một hành động chăm sóc thân tâm, 5–15 phút.</p></div></a>
<a class="hang" href="thuc-hanh.html">{anh("minh-tam","Ảnh: đèn Minh Tâm trên hồ")}<div><h3>Một Nguyện lành {M}</h3><p>Một câu nguyện để mang theo trong ngày.</p></div></a>
</div></div></div></section>

<section class="dem khoi tuyen"><div class="khung">
<div class="dot-tre"><i></i></div>
<p class="mat" style="justify-content:center;margin-top:22px">Tinh thần Đức Nghiêm Trí</p>
<p class="cau">“Chúng ta chia sẻ để cùng học hỏi, thực hành để tự mình trải nghiệm.”</p>
<p class="mo hep" style="margin-inline:auto">Điều gì đã có cơ sở thì trình bày rõ căn cứ. Điều gì thuộc kinh nghiệm thì nói đúng là kinh nghiệm. Điều gì còn cần nghiên cứu thì không vội kết luận.</p>
<a class="lien" href="khong-gian.html">Đọc toàn văn Tinh thần</a>
</div></section>

<section class="dem khoi"><div class="khung">
<div class="dot-tre" style="margin-bottom:34px"><i></i></div>
<div class="dau-khoi"><p class="mat">Năm khu của ngôi nhà</p><h2>Bạn muốn đi đâu?</h2></div>
<div class="nam-khu">
<a class="khu" href="khong-gian.html">{anh("hanh-trinh","Ảnh: đèn đá trong vườn")}<div><b>Không gian</b><small>Hiểu mình, triết lý, Minh Tâm</small></div><em>→</em></a>
<a class="khu" href="thuc-hanh.html">{anh("phap-lanh","Ảnh: ngồi thở")}<div><b>Thực hành</b><small>Pháp lành, Nguyện lành, Huyệt lành</small></div><em>→</em></a>
<a class="khu" href="suc-khoe.html">{anh("cham-soc","Ảnh: thảo dược")}<div><b>Sức khỏe</b><small>Chăm sóc, dưỡng sinh, sản phẩm</small></div><em>→</em></a>
<a class="khu" href="hoc-vien.html">{anh("hoc-vien","Ảnh: đọc sách bên hồ")}<div><b>Học viện</b><small>Khóa học, đào tạo, tài liệu</small></div><em>→</em></a>
<a class="khu" href="cong-dong.html">{anh("nhat-ky","Ảnh: cùng tập ngoài trời")}<div><b>Cộng đồng</b><small>Sinh hoạt, nhật ký, phụng sự</small></div><em>→</em></a>
</div></div></section>

<section class="dem khoi" style="padding-top:0"><div class="khung">
<div class="dau-khoi dau-khoi--hang"><div><p class="mat">Sắp diễn ra</p><h2>Cùng nhau thực hành</h2></div><a class="lien" href="cong-dong.html">Lịch sinh hoạt</a></div>
<div class="bang-giay"><ul class="lich">
<li><div class="ngay"><b>21</b><small>Th 12</small></div><div><h3>Buổi thực hành Hơi thở và thư giãn {M}</h3><p>Trực tuyến · 19:30–20:30 · Miễn phí</p><span class="trang-thai">Đang nhận đăng ký</span></div><a class="nut nut--phu nut--nho" href="cong-dong.html">Xem và đăng ký</a></li>
<li><div class="ngay"><b>04</b><small>Th 01</small></div><div><h3>Workshop Tự chăm sóc cơ xương khớp tại nhà {M}</h3><p>Quảng Ngãi · Sáng Chủ nhật</p><span class="trang-thai trang-thai--cho">Sắp mở đăng ký</span></div><a class="nut nut--phu nut--nho" href="cong-dong.html">Xem chi tiết</a></li>
</ul></div></div></section>

<section class="dem khoi" style="border-top:1px solid var(--dem-vien)"><div class="khung" style="display:grid;gap:22px;text-align:center;justify-items:center">
<h2>Cùng nhau học hỏi và đồng hành</h2><p class="mo hep">Học viện cho người muốn học có lộ trình. Cộng đồng cho người muốn cùng thực hành và phụng sự.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center"><a class="nut nut--chinh" href="hoc-vien.html">Xem lộ trình học</a><a class="nut nut--phu" href="cong-dong.html">Tham gia cộng đồng</a></div>
</div></section>'''
trang('trang-chu', 'Trang chủ', trang_chu)

# ======================= 02 KHÔNG GIAN =======================
def muc(src, ten, mo, nho=False, nhan=''):
    return (f'<li{" class=nho" if nho else ""}><a href="chi-tiet.html"><div><p class="mat" style="margin-bottom:6px">{nhan}</p><h3>{ten}</h3><p>{mo}</p></div>'
            f'{anh(src, "Ảnh: " + ten, "ti-32") if src else ""}</a></li>')
khong_gian = f'''
<section class="dem khoi"><div class="khung" style="display:grid;gap:40px">
<div class="hep"><p class="vet" style="color:var(--mo-dem)">Trang chủ › Không gian</p><p class="mat" style="margin-top:18px">Không gian · Hiểu mình</p>
<h1>Một nơi để dừng lại</h1>
<p class="dan mo" style="margin-top:14px">Đức Nghiêm Trí không hướng đến việc xây dựng một hình tượng cá nhân. Đây là không gian chia sẻ tri thức, những điều chiêm nghiệm và các phương pháp thực hành chăm sóc sức khỏe thuận tự nhiên.</p>
<div class="tho" style="justify-items:start;margin-top:8px"><a class="nut nut--chinh" href="phap-lanh.html">{ic("tho")} Thở cùng nhau 1 phút</a></div></div>
<div class="kg-luoi" style="display:grid;gap:36px">
<ol class="doc-tre">
{muc("hanh-trinh","Hành trình tỉnh thức","Bốn cửa Hiểu · Ngộ · Hành · Thức: đi từ biết đến sống.",nhan="01")}
{muc("mt-tinh-tam","Về nhà – Hiểu mình","Tám cánh cổng quay vào bên trong, mỗi cổng một câu tự soi.",nhan="02")}
{muc("","Triết lý Sức khỏe Tỉnh thức","Bốn trụ: tâm tỉnh thức, vận động dưỡng sinh, ăn uống cân bằng, trị liệu YHCT.",nhan="03")}
{muc("minh-tam","Đèn Minh Tâm","Thắp một ngọn đèn nhỏ trong tâm, năm bước thực hành.",nhan="04")}
{muc("","Chiêm nghiệm","Những trang ngắn để đọc chậm, một ý mỗi lần.",nhan="05")}
{muc("","Biểu tượng và ý nghĩa","Logo tre xanh, vòng Enso, ngọn lửa trên sen: vì sao chọn.",nhan="06")}
{muc("","Người khởi xướng","Đôi dòng về Nguyễn Quý Nhơn, giấy phép hành nghề và các chứng nhận.",nho=True,nhan="07")}
</ol></div></div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:26px">
<div class="dau-khoi"><p class="mat">Ba điều giản dị</p><h2>Bắt đầu từ đâu?</h2></div>
<div class="luoi luoi-3">
<div class="buoi"><small>Hiểu mình</small><h3>Nhận biết</h3><p>Học cách nhận biết cơ thể, tâm trí, cảm xúc và những điều đang ảnh hưởng đến cuộc sống.</p></div>
<div class="buoi"><small>Biết chăm sóc</small><h3>Lựa chọn</h3><p>Học cách lựa chọn những hành động phù hợp để chăm sóc sức khỏe và nuôi dưỡng đời sống.</p></div>
<div class="buoi"><small>Sống tỉnh thức</small><h3>Thực hành</h3><p>Thực hành sự nhận biết trong từng hơi thở, lời nói, hành động và mối quan hệ.</p></div>
</div></div></section>'''
trang('khong-gian', 'Không gian', khong_gian)

# ======================= 03 THỰC HÀNH =======================
thuc_hanh = f'''
<section class="dem khoi--gon"><div class="khung" style="display:grid;gap:18px">
<p class="vet">Trang chủ › Thực hành</p>
<div class="dau-khoi" style="margin:0"><p class="mat">Thực hành · Biết chăm sóc</p><h1 style="font-size:clamp(36px,7vw,60px)">Hôm nay bạn cần gì?</h1>
<p class="dan mo">Chọn điều bạn đang gặp, hoặc thời gian bạn có. Mỗi thực hành đều ghi rõ khi nào không nên làm.</p></div>
<div class="tim">{ic("tim")} Tìm: “đau cổ”, “khó ngủ”, “thở”…</div>
<div class="loc"><button class="chip" aria-pressed="true">{ic("dau")}Đau mỏi</button><button class="chip">{ic("ngu")}Giấc ngủ</button><button class="chip">{ic("tho")}Hơi thở</button><button class="chip">{ic("tam")}Cảm xúc</button><button class="chip">{ic("an")}Dinh dưỡng</button><button class="chip">{ic("van")}Vận động</button></div>
<div class="loc"><button class="chip">{ic("dong-ho")}1 phút</button><button class="chip" aria-pressed="true">{ic("dong-ho")}5–15 phút</button><button class="chip">{ic("dong-ho")}30 phút trở lên</button><button class="chip">Thân</button><button class="chip">Tâm</button></div>
</div></section>
<section class="giay khoi--gon"><div class="khung">
<p class="mo" style="font-size:15px">Đau mỏi · 5–15 phút · 3 thực hành {M}</p>
<div class="luoi luoi-3">
<a class="the" href="phap-lanh.html">{anh("phap-lanh","Ảnh thực hành")}<div class="the__than"><span class="the__nhan">Pháp lành · Thân</span><h3>Thả lỏng cổ vai gáy {M}</h3><p>Bốn động tác nhẹ, làm khi ngồi lâu.</p><div class="the__chan"><span>{ic("dong-ho").replace("<svg","<svg style=width:15px;vertical-align:-2px")} 8 phút</span><span class="xem">Thực hành →</span></div></div></a>
<a class="the" href="phap-lanh.html">{anh("huyet-lanh","Ảnh minh họa huyệt")}<div class="the__than"><span class="the__nhan">Huyệt lành · Minh Đầu</span><h3>Ấn nhẹ vùng thái dương {M}</h3><p>Tự xoa ấn để thư giãn đầu, mắt.</p><div class="the__chan"><span>5 phút</span><span class="xem">Thực hành →</span></div></div></a>
<a class="the" href="phap-lanh.html">{anh("yhct","Ảnh: sách YHCT, hoa sen")}<div class="the__than"><span class="the__nhan">Pháp lành · Thân</span><h3>Sấy ấm gáy {M}</h3><p>Giữ ấm vùng gáy khi trời lạnh.</p><div class="the__chan"><span>10 phút</span><span class="xem">Thực hành →</span></div></div></a>
</div></div></section>
<section class="giay giay-sang khoi"><div class="khung">
<div class="dau-khoi"><p class="mat">Ba kho thực hành</p><h2>108 · 108 · 108</h2></div>
<div class="luoi luoi-3">
<a class="the" href="phap-lanh.html">{anh("phap-lanh","Ảnh kho Pháp lành","ti-32")}<div class="the__than"><h3>108 Pháp lành</h3><p>Việc nhỏ chăm sóc thân tâm, theo Hiểu · Hành · Ngộ.</p></div></a>
<a class="the" href="#">{anh("nguyen-lanh","Ảnh kho Nguyện lành","ti-32")}<div class="the__than"><h3>108 Nguyện lành</h3><p>Lời nguyện ngắn để mang theo trong ngày.</p></div></a>
<a class="the" href="#">{anh("huyet-lanh","Ảnh kho Huyệt lành","ti-32")}<div class="the__than"><h3>108 Huyệt lành</h3><p>Tự xoa ấn an toàn, có hình vị trí huyệt.</p></div></a>
</div></div></section>
<section class="giay khoi"><div class="khung">
<div class="dau-khoi"><p class="mat">Một ngày tỉnh thức</p><h2>Bốn lúc trong ngày</h2></div>
<div class="mot-ngay">
<div class="buoi"><small>Sáng</small><h3>Thức dậy chậm</h3><p>Ba hơi thở trước khi cầm điện thoại. {M}</p></div>
<div class="buoi"><small>Trưa</small><h3>Ăn trong chánh niệm</h3><p>Năm miếng đầu ăn chậm, không màn hình. {M}</p></div>
<div class="buoi"><small>Chiều</small><h3>Đứng dậy, vươn vai</h3><p>Mỗi giờ ngồi, một phút vận động. {M}</p></div>
<div class="buoi"><small>Tối</small><h3>Nhìn lại một ngày</h3><p>Ghi một điều biết ơn trước khi ngủ. {M}</p></div>
</div>
<div class="luu-y" style="margin-top:26px"><b>An toàn khi tự thực hành</b>Người có thai, cao huyết áp, tiểu đường, đau gối hay bệnh mạn tính: xem trang An toàn trước, và hỏi ý kiến thầy thuốc khi cần.</div>
</div></section>'''
trang('thuc-hanh', 'Thực hành', thuc_hanh)

# ======================= 04 SỨC KHỎE =======================
suc_khoe = f'''
<section class="giay khoi--gon"><div class="khung" style="display:grid;gap:26px">
<p class="vet">Trang chủ › Sức khỏe</p>
<div style="display:grid;gap:26px" class="sk-dau">
<div><p class="mat">Sức khỏe · Biết chăm sóc</p><h1 style="font-size:clamp(36px,7vw,60px)">Chăm sóc thuận tự nhiên, nói rõ giới hạn</h1>
<p class="dan mo" style="margin-top:12px">Xoa bóp, bấm huyệt, Yoga trị liệu và hướng dẫn tự chăm sóc tại nhà, theo phạm vi chuyên môn Y học cổ truyền.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px"><a class="nut nut--chinh" href="#dat-lich">{ic("lich")} Đặt lịch</a><a class="nut nut--phu" href="#">{ic("zalo")} Hỏi qua Zalo</a></div></div>
</div></div></section>
<section class="giay khoi--gon" style="padding-top:0"><div class="khung">
<div class="luoi luoi-3">
<a class="the" href="#">{anh("cham-soc","Ảnh: thảo dược, chày cối")}<div class="the__than"><span class="the__nhan">01 · Được chăm sóc</span><h3>Chăm sóc trực tiếp</h3><p>Xoa bóp bấm huyệt, tác động cột sống, Yoga trị liệu cá nhân.</p><div class="the__chan"><span class="xem">Xem dịch vụ →</span></div></div></a>
<a class="the" href="#">{anh("thai-doc","Ảnh: gừng, chanh, rau xanh")}<div class="the__than"><span class="the__nhan">02 · Tự chăm sóc</span><h3>Dưỡng sinh tại nhà</h3><p>Ăn uống, vận động, nghỉ ngơi, thanh lọc nhẹ nhàng.</p><div class="the__chan"><span class="xem">Xem hướng dẫn →</span></div></div></a>
<a class="the" href="#">{anh("san-pham","Ảnh: chai rượu xoa bóp")}<div class="the__than"><span class="the__nhan">03 · Thảo dược</span><h3>Sản phẩm dưỡng sinh</h3><p>Nguồn gốc rõ, công dụng nói vừa đủ, có lưu ý.</p><div class="the__chan"><span class="xem">Xem sản phẩm →</span></div></div></a>
</div></div></section>
<section class="giay giay-sang khoi"><div class="khung">
<div class="dau-khoi"><p class="mat">Dịch vụ</p><h2>Chọn hình thức chăm sóc</h2></div>
<div class="luoi luoi-2">
<div class="the"><div class="the__than"><span class="the__nhan">Trực tiếp · Quảng Ngãi</span><h3>Xoa bóp bấm huyệt cổ vai gáy {M}</h3><div class="thong-so"><span>60 phút</span><span>Tại cơ sở</span><span>Có hướng dẫn tập tại nhà</span></div><p>Dành cho người ngồi nhiều, mỏi cổ vai gáy.</p><div class="the__chan"><b>Giá: liên hệ</b><a class="xem" href="#dat-lich">Đặt lịch →</a></div></div></div>
<div class="the"><div class="the__than"><span class="the__nhan">Trực tiếp / Trực tuyến</span><h3>Yoga trị liệu cá nhân {M}</h3><div class="thong-so"><span>Buổi 75 phút</span><span>Theo thể trạng</span></div><p>Bài tập riêng cho lưng, khớp và tư thế.</p><div class="the__chan"><b>Giá: liên hệ</b><a class="xem" href="#dat-lich">Đặt lịch →</a></div></div></div>
</div>
<div class="luu-y" style="margin-top:22px"><b>Khi nào cần đi khám trước</b>Đau dữ dội, sốt, tê yếu tay chân, chấn thương mới, đau ngực, khó thở. Chăm sóc tại đây không thay thế chẩn đoán và điều trị y khoa.</div>
</div></section>
<section class="giay khoi" id="dat-lich"><div class="khung">
<div class="dau-khoi"><p class="mat">Đặt lịch</p><h2>Bốn bước, không vội</h2></div>
<ol class="buoc buoc--ngang">
<li><div><h3>Liên hệ</h3><p>Gọi hoặc nhắn Zalo 0915.472.315, hay điền phiếu ngắn.</p></div></li>
<li><div><h3>Trao đổi</h3><p>Nói về tình trạng, thời gian, điều bạn mong muốn.</p></div></li>
<li><div><h3>Chăm sóc</h3><p>Buổi chăm sóc theo phạm vi YHCT, có giải thích rõ.</p></div></li>
<li><div><h3>Tự thực hành</h3><p>Nhận một bài tập nhỏ để tự chăm sóc tại nhà.</p></div></li>
</ol>
<div style="margin-top:26px;display:flex;gap:10px;flex-wrap:wrap"><a class="nut nut--chinh" href="#">Điền phiếu đặt lịch</a><a class="nut nut--phu" href="#">{ic("zalo")} Nhắn Zalo</a></div>
</div></section>
<section class="giay giay-sang khoi"><div class="khung">
<div class="dau-khoi dau-khoi--hang"><div><p class="mat">Tri thức sức khỏe</p><h2>Đọc để hiểu, không để tự chẩn đoán</h2></div><a class="lien" href="chi-tiet.html">Thư viện</a></div>
<div class="luoi luoi-3">
<a class="the" href="chi-tiet.html"><div class="the__than"><span class="tin tin--can-cu">Có căn cứ</span><h3>Vì sao ngồi lâu dễ mỏi cổ vai gáy {M}</h3><p>Tư thế, cơ và nhịp nghỉ.</p><div class="the__chan"><span>6 phút đọc</span><span class="xem">Đọc →</span></div></div></a>
<a class="the" href="chi-tiet.html"><div class="the__than"><span class="tin tin--kinh-nghiem">Kinh nghiệm thực hành</span><h3>Ngâm chân nước ấm buổi tối {M}</h3><p>Cách làm, lưu ý cho người tiểu đường.</p><div class="the__chan"><span>4 phút đọc</span><span class="xem">Đọc →</span></div></div></a>
<a class="the" href="chi-tiet.html"><div class="the__than"><span class="tin tin--nghien-cuu">Đang nghiên cứu</span><h3>Atiso đỏ và giấc ngủ {M}</h3><p>Điều đã biết và chưa biết.</p><div class="the__chan"><span>5 phút đọc</span><span class="xem">Đọc →</span></div></div></a>
</div></div></section>'''
trang('suc-khoe', 'Sức khỏe', suc_khoe)

# ======================= 05 HỌC VIỆN =======================
def ct(src, nhan, ten, so, mo, tt='Đang nhận đăng ký', cho=False):
    return (f'<a class="the" href="chi-tiet.html">{anh(src, "Ảnh lớp học / thực hành")}<div class="the__than"><span class="the__nhan">{nhan}</span><h3>{ten}</h3>'
            f'<div class="thong-so">{"".join(f"<span>{x}</span>" for x in so)}</div><p>{mo}</p>'
            f'<div class="the__chan"><span class="trang-thai{" trang-thai--cho" if cho else ""}">{tt}</span><span class="xem">Xem chi tiết →</span></div></div></a>')
hoc_vien = f'''
<section class="giay khoi--gon"><div class="khung" style="display:grid;gap:18px">
<p class="vet">Trang chủ › Học viện</p>
<p class="mat">Học viện Sức khỏe Tỉnh thức</p><h1 style="font-size:clamp(36px,7vw,60px)">Học có đường đi cụ thể</h1>
<p class="dan mo">Từ tự học tại nhà đến đào tạo nghề. Mỗi chương trình ghi rõ thời lượng, hình thức, điều kiện và chứng nhận.</p>
</div></section>
<section class="giay khoi--gon" style="padding-top:0"><div class="khung">
<div class="dau-khoi"><p class="mat">Lộ trình học</p><h2>Ba bậc, đi theo nhịp của bạn</h2></div>
<div class="lo-trinh">
<div class="bac"><small>Bậc 1 · Tự học</small><h3>Bắt đầu ở nhà</h3><p class="mo" style="font-size:15px">Miễn phí, học trực tuyến.</p><ul><li>Hơi thở và thư giãn</li><li>108 Pháp lành</li><li>Tài liệu đọc</li></ul></div>
<div class="bac"><small>Bậc 2 · Khóa ngắn</small><h3>Workshop, khóa cộng đồng</h3><p class="mo" style="font-size:15px">Một ngày đến vài tuần.</p><ul><li>Tự chăm sóc cơ xương khớp tại nhà</li><li>Sức khỏe Tự nhiên Đạo tràng</li><li>Hơi thở và Trị liệu</li></ul></div>
<div class="bac bac--dam"><small>Bậc 3 · Đào tạo nghề</small><h3 style="color:var(--giay)">Người hướng dẫn, kỹ thuật viên</h3><p style="font-size:15px;color:rgba(251,248,241,.78)">Có giáo trình, đánh giá năng lực.</p><ul><li>HLV Yoga trị liệu 100 giờ</li><li>KTV xoa bóp ấn huyệt thực chiến</li></ul></div>
</div></div></section>
<section class="giay giay-sang khoi"><div class="khung" style="display:grid;gap:18px">
<div class="dau-khoi dau-khoi--hang" style="margin:0"><div><p class="mat">Chương trình</p><h2>Đang mở và sắp mở</h2></div></div>
<div class="loc"><button class="chip" aria-pressed="true">Tất cả</button><button class="chip">Đào tạo nghề</button><button class="chip">Cộng đồng</button><button class="chip">Trực tiếp</button><button class="chip">Trực tuyến</button></div>
<div class="luoi luoi-3">
{ct("yoga-tri-lieu","Đào tạo nghề","Đào tạo HLV Yoga trị liệu 100 giờ",["100 giờ","Trực tiếp","Đà Nẵng"],"Đã đào tạo khóa K1. Chuẩn hóa giáo trình và đánh giá.","Sắp mở K2 " ,True)}
{ct("yhct","Đào tạo nghề","KTV xoa bóp ấn huyệt tinh hoa thực chiến",["Thực hành","Quảng Ngãi"],"Kỹ thuật xoa bóp, ấn huyệt, chăm sóc cơ thể.")}
{ct("online","Trực tuyến","Hơi thở và Trị liệu",["Trực tuyến","Có lộ trình"],"Thực hành hơi thở, thư giãn, điều hòa thân tâm.","Sắp mở",True)}
</div></div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:30px">
<div class="luoi luoi-2">
<div class="buoi"><small>Nền tảng nghề</small><h3>Nhân · Y · Đạo</h3><p>Y đức, y thuật, tu dưỡng: phần gốc của người làm nghề chăm sóc.</p><p style="margin-top:10px"><a class="lien" href="#">Đọc nền tảng</a></p></div>
<div class="buoi"><small>Giảng viên</small><h3>Người hướng dẫn</h3><p>Hồ sơ ngắn: chuyên môn, chứng nhận, phạm vi giảng dạy. Ảnh nhỏ, không đặt thành ảnh bìa.</p><p style="margin-top:10px"><a class="lien" href="#">Xem đội ngũ</a></p></div>
</div>
<div class="dau-khoi dau-khoi--hang" style="margin:0"><div><p class="mat">Tài liệu</p><h2>Sách và giáo trình</h2></div><a class="lien" href="#">Tất cả tài liệu</a></div>
<a class="hang" href="#">{anh("sach-san-pham","Ảnh bìa sách")}<div><h3>Âm dương Yoga trị liệu ứng dụng</h3><p>Sách đã ra mắt · tư duy âm dương YHCT trong Yoga trị liệu.</p></div></a>
<div class="hop-can" style="text-align:left"><div><h2 style="font-size:32px">Chưa biết bắt đầu từ đâu?</h2><p class="mo" style="margin-top:8px">Để lại thông tin, Học viện sẽ gợi ý chương trình phù hợp với bạn.</p></div><div><a class="nut nut--chinh nut--rong" href="#">Đăng ký quan tâm</a></div></div>
</div></section>'''
trang('hoc-vien', 'Học viện', hoc_vien)

# ======================= 06 CỘNG ĐỒNG =======================
cong_dong = f'''
<section class="dem khoi--gon"><div class="khung" style="display:grid;gap:22px">
<p class="vet" style="color:var(--mo-dem)">Trang chủ › Cộng đồng</p>
<div style="display:grid;gap:22px" class="cd-dau">
<div><p class="mat">Cộng đồng · Sống tỉnh thức</p><h1 style="font-size:clamp(36px,7vw,60px)">Cùng thực hành, cùng lớn lên</h1>
<p class="dan mo" style="margin-top:12px">Không phải mạng xã hội. Đây là nơi thông báo, chia sẻ và ghi lại những buổi học tập, tu tập, thiện nguyện cùng nhau.</p></div>
{anh("nhat-ky","Ảnh: nhóm người tập ngoài trời (không cần mặt rõ)","ti-169")}
</div></div></section>
<section class="giay khoi"><div class="khung">
<div class="dau-khoi"><p class="mat">Sắp diễn ra</p><h2>Lịch sinh hoạt</h2></div>
<div class="loc" style="margin-bottom:14px"><button class="chip" aria-pressed="true">Tất cả</button><button class="chip">Học tập</button><button class="chip">Tu tập</button><button class="chip">Giao lưu</button><button class="chip">Thiện nguyện</button><button class="chip">Hành pháp</button></div>
<ul class="lich">
<li><div class="ngay"><b>21</b><small>Th 12</small></div><div><h3>Buổi thực hành Hơi thở và thư giãn {M}</h3><p>Trực tuyến · 19:30–20:30 · Miễn phí</p><span class="trang-thai">Đang nhận đăng ký</span></div><a class="nut nut--phu nut--nho" href="#">Đăng ký</a></li>
<li><div class="ngay"><b>28</b><small>Th 12</small></div><div><h3>Sức khỏe Tự nhiên Đạo tràng {M}</h3><p>Tại chùa · Phật tử, cư sĩ</p><span class="trang-thai">Đang nhận đăng ký</span></div><a class="nut nut--phu nut--nho" href="#">Đăng ký</a></li>
<li><div class="ngay"><b>04</b><small>Th 01</small></div><div><h3>Workshop Tự chăm sóc cơ xương khớp {M}</h3><p>Quảng Ngãi · Sáng Chủ nhật</p><span class="trang-thai trang-thai--cho">Sắp mở</span></div><a class="nut nut--phu nut--nho" href="#">Xem</a></li>
</ul></div></section>
<section class="giay giay-sang khoi"><div class="khung">
<div class="dau-khoi dau-khoi--hang"><div><p class="mat">Nhật ký đồng hành</p><h2>Những ngày đã cùng nhau</h2></div><a class="lien" href="#">Xem thêm</a></div>
<div class="luoi luoi-3">
<a class="the" href="chi-tiet.html">{anh("yoga-tri-lieu","Ảnh hoạt động")}<div class="the__than"><span class="the__nhan">Học tập · 11/2026</span><h3>Khóa HLV Yoga trị liệu K1 tại Đà Nẵng {M}</h3><p>Ghi lại những buổi học đầu tiên.</p></div></a>
<a class="the" href="chi-tiet.html">{anh("mt-tinh-tam","Ảnh hoạt động")}<div class="the__than"><span class="the__nhan">Tu tập · 10/2026</span><h3>Sức khỏe Tỉnh thức An cư {M}</h3><p>Vận động dưỡng sinh cùng Quý Tăng Ni.</p></div></a>
<a class="the" href="chi-tiet.html">{anh("thai-doc","Ảnh hoạt động")}<div class="the__than"><span class="the__nhan">Thiện nguyện · 09/2026</span><h3>Buổi chăm sóc cộng đồng {M}</h3><p>Hướng dẫn tự chăm sóc cho người cao tuổi.</p></div></a>
</div></div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:30px">
<div class="dau-khoi" style="margin:0"><p class="mat">Thành viên</p><h2>Năm danh xưng, ngang hàng</h2><p class="mo hep">Không bậc thang. Mỗi danh xưng là một cách đồng hành.</p></div>
<div class="chips"><span class="chip">Sơ duyên</span><span class="chip">Đồng tu {M}</span><span class="chip">Đồng hành {M}</span><span class="chip">Hộ trì {M}</span><span class="chip" style="border-style:dashed">Phụng sự</span></div>
<div class="luoi luoi-2">
<div class="buoi"><small>Đèn Minh Tâm</small><h3>Đóng góp tùy tâm</h3><p>Duy trì không gian chung và các buổi thực hành miễn phí. Nhẹ nhàng, không kêu gọi dồn dập.</p><p style="margin-top:10px"><a class="lien" href="#">Tìm hiểu</a></p></div>
<div class="buoi"><small>Phụng sự</small><h3>Cùng góp sức</h3><p>Hỗ trợ tổ chức, hướng dẫn thực hành, chăm sóc cộng đồng tại đạo tràng.</p><p style="margin-top:10px"><a class="lien" href="#">Đăng ký phụng sự</a></p></div>
</div>
<a class="nut nut--chinh" href="#" style="justify-self:start">Trở thành thành viên</a>
</div></section>'''
trang('cong-dong', 'Cộng đồng', cong_dong)

# ======================= 07 BÀI CHI TIẾT =======================
chi_tiet = f'''
<section class="giay khoi--gon"><div class="khung bai-luoi">
<aside class="muc-luc" style="display:none" id="ml"><b>Trong bài</b><ol><li>Vì sao mỏi</li><li>Điều nên làm</li><li>Khi nào cần đi khám</li><li>Mang về đời sống</li></ol></aside>
<article class="bai">
<p class="vet">Trang chủ › Sức khỏe › Tri thức</p>
<p class="mat" style="margin-top:18px">Tri thức sức khỏe</p>
<h1>Vì sao ngồi lâu dễ mỏi cổ vai gáy {M}</h1>
<p class="dan">Một bài ngắn để hiểu cơ thể mình, và một việc nhỏ để làm ngay hôm nay.</p>
<div class="bai__meta"><span class="tin tin--can-cu">Có căn cứ</span><span class="tin tin--kinh-nghiem">Có phần kinh nghiệm</span><span>6 phút đọc</span><span>Cập nhật 11/12/2026</span></div>
{anh("phap-lanh","Ảnh minh họa: thiên nhiên / thực hành, không chân dung","ti-169")}
<p class="mo" style="font-size:14px;margin-top:8px">Chú thích ảnh: ngồi thở bên hồ buổi sớm.</p>
<div class="bai__than">
<h2>Vì sao mỏi</h2>
<p>Đoạn văn mẫu để xem độ đọc: chữ 18px, dòng 1,8, mỗi dòng khoảng 60–70 ký tự, nền giấy ngà, chữ mực đậm. Bài dài luôn đặt trên nền sáng để mắt đỡ mỏi. {M}</p>
<p>Tiêu đề dùng chữ có chân (Noto Serif), thân bài dùng chữ không chân (Be Vietnam Pro) để dấu tiếng Việt rõ ở cỡ nhỏ.</p>
<blockquote class="trich">Cơ thể không cần ta hoàn hảo. Cơ thể cần ta để ý.</blockquote>
<h2>Điều nên làm</h2>
<p>Mỗi đoạn có nhãn tin cậy: điều có cơ sở nói căn cứ, điều thuộc kinh nghiệm nói đúng là kinh nghiệm, điều còn cần nghiên cứu thì không vội kết luận.</p>
<div class="luu-y"><b>Khi nào cần đi khám</b>Đau lan xuống tay, tê yếu, chóng mặt, đau kèm sốt hoặc sau chấn thương.</div>
<div class="mang-ve"><small>Mang về đời sống</small><h3>Mỗi giờ ngồi, một phút thả vai</h3><p>Hít vào nâng vai, thở ra thả xuống, làm năm lần.</p><p style="margin-top:14px"><a class="nut nut--nho" style="background:var(--vang);color:#1A1810" href="phap-lanh.html">Thực hành cùng Pháp lành</a></p></div>
<p class="mo" style="font-size:14px">Nguồn tham khảo: liệt kê ở cuối bài. Nội dung không thay thế chẩn đoán và điều trị y khoa.</p>
</div>
<div class="dau-khoi" style="margin-top:40px"><p class="mat">Đọc tiếp</p></div>
<a class="hang" href="#">{anh("thai-doc","Ảnh bài liên quan")}<div><h3>Ngâm chân nước ấm buổi tối {M}</h3><p>Kinh nghiệm thực hành · 4 phút đọc</p></div></a>
<a class="hang" href="#">{anh("thu-vien","Ảnh bài liên quan")}<div><h3>Thức dậy chậm {M}</h3><p>Một ngày tỉnh thức · 3 phút đọc</p></div></a>
</article></div></section>
<style>@media(min-width:1100px){{#ml{{display:block!important}}}}</style>'''
trang('chi-tiet', 'Bài chi tiết', chi_tiet)

# ======================= 08 TRANG PHÁP LÀNH =======================
hat = ''.join('<i class="xong"></i>' if i < 11 else ('<i class="nay"></i>' if i == 11 else '<i></i>') for i in range(108))
phap = f'''
<section class="dem phap-dau"><div class="khung">
<div><p class="vet" style="color:var(--mo-dem)">Thực hành › 108 Pháp lành › Thân thông như gió</p>
<p class="mat" style="margin-top:16px">Pháp Lành 12 · Thân</p>
<h1 style="font-size:clamp(36px,8vw,64px)">Thả lỏng cổ vai gáy {M}</h1>
<p class="dan mo" style="margin-top:10px">Bốn động tác nhẹ cho người ngồi lâu.</p>
<div class="dong-ho" style="margin-top:14px"><span>8 phút</span><span>Ngồi ghế</span><span>Không cần dụng cụ</span><span>Sáng · Chiều</span></div>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:20px"><a class="nut nut--chinh" href="#hanh">Bắt đầu thực hành</a><a class="nut nut--phu" href="#khong-nen">Khi nào không nên làm</a></div></div>
<div class="tho"><div class="tho__vong"><img src="img/logo-tre-trang.png" alt=""></div><span class="tho__chu">Hít vào 4 · Thở ra 6</span></div>
</div></section>
<section class="giay khoi--gon"><div class="khung" style="display:grid;gap:22px">
<nav class="tab-hhn"><a href="#hieu" aria-current="true">Hiểu</a><a href="#hanh">Hành</a><a href="#ngo">Ngộ</a></nav>
<div class="hhn">
<section id="hieu"><small>Hiểu · kiến thức</small><h2>Vì sao cần</h2><p>Ngồi lâu làm cơ vùng cổ vai gáy co lâu. Thả lỏng giúp cơ được nghỉ. {M}</p><span class="tin tin--can-cu">Có căn cứ</span></section>
<section id="hanh" class="rong"><small>Hành · thực hành</small><h2>Bốn bước</h2>
<ol class="buoc">
<li><div><h3>Ngồi thẳng, hai chân chạm đất</h3><p>Ba hơi thở chậm, hít 4 thở 6.</p></div></li>
<li><div><h3>Nghiêng đầu sang trái</h3><p>Giữ 5 hơi thở, không ép.</p></div></li>
<li><div><h3>Nghiêng đầu sang phải</h3><p>Giữ 5 hơi thở.</p></div></li>
<li><div><h3>Xoay vai ra sau</h3><p>Năm vòng chậm, thở đều.</p></div></li>
</ol></section>
<section id="ngo"><small>Ngộ · chân lý sống</small><h2>Điều mang theo</h2><p style="font:500 italic 22px/1.45 var(--serif);color:var(--truc)">“Thả vai xuống cũng là thả bớt một gánh lo.” {M}</p></section>
<section id="khong-nen" class="rong" style="background:rgba(156,107,69,.07);border-color:rgba(156,107,69,.3)"><small style="color:var(--dat)">Khi nào không nên làm</small><h2>An toàn trước hết</h2><p>Đau cổ cấp sau chấn thương, chóng mặt khi xoay đầu, tê lan xuống tay: dừng lại và hỏi thầy thuốc. {M}</p></section>
</div>
<div class="dem" style="border-radius:18px;padding:22px"><p class="mat">Chuỗi 108 hạt của bạn</p><p class="mo" style="font-size:15px;margin:0">Đã thực hành 11 pháp. Lưu trên máy của bạn, không cần đăng nhập.</p><div class="chuoi-hat">{hat}</div>
<p style="margin:16px 0 0"><button class="nut nut--chinh nut--nho">Đánh dấu đã thực hành</button></p></div>
<div class="chips"><span class="chip">#đau mỏi</span><span class="chip">#ngồi lâu</span><span class="chip">#5–15 phút</span></div>
<div class="truoc-sau"><a href="#">← Pháp trước<b>Thở bụng 1 phút</b></a><a href="#">Pháp sau →<b>Xoa ấm bàn tay</b></a></div>
</div></section>'''
trang('phap-lanh', 'Trang Pháp lành', phap)

# ======================= 00 NGÔN NGỮ THIẾT KẾ =======================
def o_mau(ma, ten, dung, sang=False):
    c = '#1D2620' if sang else '#EEE7D8'
    return f'<div style="border-radius:14px;overflow:hidden;border:1px solid var(--vien-giay)"><div style="height:84px;background:{ma};color:{c};padding:10px;font-size:13px;font-weight:600">{ma}</div><div style="padding:10px 12px;background:var(--giay);font-size:14px"><b>{ten}</b><br><span class="mo">{dung}</span></div></div>'
ngon_ngu = f'''
<section class="dem khoi"><div class="khung" style="display:grid;gap:26px">
<p class="mat">Ngôn ngữ thiết kế · bản đề xuất 11/12/2026</p>
<h1>Nhịp Tre</h1>
<p class="dan mo">Thiền vị – Tĩnh tại – Thực tiễn. Cây tre thẳng mà mềm, ruột rỗng để chứa, lớn lên từng đốt. Website cũng vậy: rõ ràng, khiêm cung, đi từng nhịp.</p>
<div class="ba-dieu">
<div><b>Đẹp để ở lại</b><p>Nền tối cho khoảnh khắc lắng lại, khoảng trắng rộng, ít hiệu ứng, ảnh thiên nhiên.</p></div>
<div><b>Rõ để tìm thấy</b><p>Năm khu cố định, “Hôm nay bạn cần gì?” ở mọi cửa, thẻ gọn có trạng thái và giá.</p></div>
<div><b>Hữu ích để mang về</b><p>Mỗi trang kết bằng một việc nhỏ làm được ngay: một hơi thở, một pháp, một lịch hẹn.</p></div>
</div>
<p style="margin:0"><a class="nut nut--chinh" href="trang-chu.html">Xem 8 trang mẫu →</a></p>
</div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:22px">
<div class="dau-khoi"><p class="mat">Hai chế độ thị giác (theo đề xuất của Thầy)</p><h2>Night để lắng · Ivory để đọc</h2></div>
<div class="luoi luoi-2">
<div class="dem" style="border-radius:18px;padding:24px"><p class="mat">Night · Không gian tĩnh tại</p><h3 style="font:500 26px/1.2 var(--serif)">Xanh rừng sâu · Trúc · Rêu · Đồng nhạt · Giấy ngà</h3><p class="mo" style="margin-top:8px">Trang chủ, Không gian, Đèn Minh Tâm, đầu trang Thực hành và Pháp lành, chân trang. Nội dung dài trên trang Night đặt trong hộp Ivory.</p></div>
<div class="giay-sang" style="border-radius:18px;padding:24px;border:1px solid var(--vien-giay)"><p class="mat">Ivory · Không gian tri thức</p><h3 style="font:500 26px/1.2 var(--serif)">Giấy ngà · Cát · Gỗ nhạt · Xanh rêu · Xanh trầm</h3><p class="mo" style="margin-top:8px">Tri thức sức khỏe, bài chi tiết, Sức khỏe, Học viện (điểm nhấn xanh trầm), danh mục Thực hành, Cộng đồng (bìa Night, nội dung Ivory).</p></div>
</div></div></section>
<section class="giay giay-sang khoi"><div class="khung" style="display:grid;gap:22px">
<div class="dau-khoi"><p class="mat">Màu sắc</p><h2>Ba màu nhận diện, hai bộ nền</h2><p class="mo hep">Vàng minh tâm chỉ là điểm sáng: viền đang chọn, ngọn lửa, hạt đang thực hành. Không dùng vàng cho mảng lớn.</p></div>
<div class="luoi luoi-4">
{o_mau("#0F3D1F","Xanh trúc","Màu chủ đạo, nút trên nền giấy, chân trang")}{o_mau("#4F8F2E","Xanh lá","Nhãn mắt, đường đốt tre, nhãn “có căn cứ”")}{o_mau("#F7C744","Vàng minh tâm","Điểm nhấn nhỏ, tiêu điểm bàn phím",True)}{o_mau("#C9AE7C","Đồng nhạt","Nút chính trên nền Night",True)}
{o_mau("#0E1A14","Xanh rừng sâu","Nền Night")}{o_mau("#16251D","Rừng 2","Thẻ trên nền Night")}{o_mau("#F3EDE1","Giấy ngà","Nền đọc",True)}{o_mau("#FBF8F1","Giấy sáng","Thẻ, hộp, ô nhập",True)}
{o_mau("#5B6B3C","Rêu","Đường kẻ, chi tiết nhỏ")}{o_mau("#E7DCC6","Cát","Dải nền phụ Ivory",True)}{o_mau("#C8A57A","Gỗ nhạt","Viền ảnh, khung phụ",True)}{o_mau("#1F4A3A","Xanh trầm","Điểm nhấn Học viện")}
{o_mau("#1D2620","Mực","Chữ chính trên giấy")}{o_mau("#55625A","Mực nhạt","Chữ phụ trên giấy")}{o_mau("#9C6B45","Nâu đất","Lưu ý an toàn, “kinh nghiệm”")}{o_mau("#EEE7D8","Chữ ngà","Chữ chính trên nền tối",True)}
</div></div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:22px">
<div class="dau-khoi"><p class="mat">Chữ</p><h2>Tiêu đề có chân, nội dung không chân</h2><p class="mo hep">Tiêu đề, phương án A (đề xuất): <b>Noto Serif</b>. Nét thanh lịch, chắc, không cổ; cùng họ với Noto Serif chữ Hán nên mang chút dáng Á Đông; dấu tiếng Việt rõ trên điện thoại. Phương án B: <b>Cormorant Garamond</b> (đang dùng), đẹp kiểu cổ điển phương Tây, nét mảnh, phải để rất to mới rõ dấu. Bấm “Đổi phông tiêu đề A/B” ở thanh vàng trên cùng để so.</p>
<p class="mo hep">Nội dung: <b>Be Vietnam Pro</b>, phông làm riêng cho tiếng Việt. Không dùng thư pháp cho nội dung. Chữ nhỏ nhất trên điện thoại 15px (nhãn 12.5px chỉ dùng cho chữ in hoa ngắn).</p></div>
<div style="display:grid;gap:14px;background:var(--giay);border:1px solid var(--vien-giay);border-radius:18px;padding:24px">
<div><small class="mo">H1 · Noto Serif 500 · 34→62px</small><h1>Trở về với chính mình</h1></div>
<div><small class="mo">H2 · Noto Serif 500 · 27→42px</small><h2>Hôm nay bạn cần gì?</h2></div>
<div><small class="mo">H3 · Be Vietnam Pro 600 · 19–20px</small><h3>Thả lỏng cổ vai gáy trong tám phút</h3></div>
<div><small class="mo">Thân · Be Vietnam Pro 400 · 17px điện thoại / 18px máy tính · dòng 1,7</small><p style="margin:0">Không ai cần phải hoàn hảo mới có thể bắt đầu. Mỗi người đều có hoàn cảnh, khả năng và nhịp chuyển hóa riêng.</p></div>
<div><small class="mo">Trích dẫn · Noto Serif nghiêng 500 · 22–40px</small><p style="font:500 italic 30px/1.35 var(--serif);margin:0;color:var(--truc)">Một niệm tỉnh thức – Một hành động lành – Một đời sống an vui.</p></div>
<div><small class="mo">Nhãn mắt · Be Vietnam Pro 500 · 12.5px · viết hoa giãn chữ</small><p class="mat" style="margin:6px 0 0">Thực hành mỗi ngày</p></div>
</div></div></section>
<section class="giay giay-sang khoi"><div class="khung" style="display:grid;gap:26px">
<div class="dau-khoi"><p class="mat">Thành phần giao diện</p><h2>Bộ khối dùng chung</h2></div>
<div class="luoi luoi-2" style="align-items:start">
<div style="display:grid;gap:14px"><b>Nút</b><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="nut nut--chinh">Nút chính</a><a class="nut nut--phu">Nút phụ</a><a class="lien" style="align-self:center">Liên kết chữ</a></div>
<b>Chip nhu cầu / bộ lọc</b><div class="chips"><span class="chip" aria-pressed="true">{ic("ngu")}Giấc ngủ</span><span class="chip">{ic("dau")}Đau mỏi</span><span class="chip">5–15 phút</span></div>
<b>Nhãn tin cậy (từ văn bản Tinh thần)</b><div class="chips"><span class="tin tin--can-cu">Có căn cứ</span><span class="tin tin--kinh-nghiem">Kinh nghiệm thực hành</span><span class="tin tin--nghien-cuu">Đang nghiên cứu</span><span class="tin tin--van-hoa">Góc nhìn văn hóa · tâm linh</span></div>
<b>Trạng thái</b><div class="chips"><span class="trang-thai">Đang nhận đăng ký</span><span class="trang-thai trang-thai--cho">Sắp mở</span></div>
<b>Lưu ý an toàn</b><div class="luu-y"><b>Khi nào không nên làm</b>Một đến ba dòng, luôn hiện, không giấu sau nút.</div>
<b>Đốt tre (phân cách)</b><div class="dot-tre" style="color:rgba(79,143,46,.6)"><i></i></div>
</div>
<div style="display:grid;gap:14px"><b>Thẻ gọn</b>
<a class="the">{anh("san-pham","Ảnh sản phẩm / thực hành")}<div class="the__than"><span class="the__nhan">Sản phẩm dưỡng sinh</span><h3>Rượu xoa bóp Cốt Lạc</h3><p>Một dòng mô tả ngắn, chi tiết để sau nút.</p><div class="the__chan"><b>108.000đ</b><span class="xem">Xem chi tiết →</span></div></div></a>
<b>Thẻ hàng</b><a class="hang">{anh("mt-biet-on","Ảnh")}<div><h3>Một phút tĩnh tâm</h3><p>Dừng lại và nhận biết chính mình.</p></div></a>
</div></div>
<div class="luoi luoi-2" style="align-items:center">
<div class="dem" style="border-radius:18px;padding:26px"><div class="tho"><div class="tho__vong"><img src="img/logo-tre-trang.png" alt=""></div><span class="tho__chu">Hít vào 4 · Thở ra 6</span></div></div>
<div><b>Vòng thở</b><p class="mo">Một thành phần duy nhất cho mọi chỗ “thở cùng nhau”. Logo đứng yên, chỉ quầng sáng thở 4 giây / 6 giây. Tắt khi máy đặt “giảm chuyển động”.</p>
<b>Chuyển động</b><p class="mo">Chỉ ba loại: hiện dần khi cuộn (một lần, 400ms), quầng thở, mở/gập “Xem chi tiết”. Không trượt, không xoay, không hoa bay.</p></div>
</div></div></section>
<section class="giay khoi"><div class="khung" style="display:grid;gap:18px">
<div class="dau-khoi"><p class="mat">Định hướng 70 · 20 · 10</p><h2>Học gì, không học gì</h2></div>
<div class="luoi luoi-3">
<div class="buoi"><small>70% · Tinh thần Plum Village</small><h3>Cộng đồng, khiêm cung</h3><p>Giọng mời gọi “cùng nhau”; thực hành miễn phí đặt trước; lịch sinh hoạt rõ ngày, rõ trạng thái; đóng góp tùy tâm nhẹ nhàng.</p></div>
<div class="buoi"><small>20% · Cấu trúc Kripalu</small><h3>Đường đi rõ</h3><p>Menu cố định theo nhu cầu; Học viện chia bậc; thư viện theo chủ đề; lối “người mới bắt đầu”; nút Đặt lịch luôn thấy.</p></div>
<div class="buoi"><small>10% · Hình ảnh Kijani / Breathe</small><h3>Editorial, có nhịp</h3><p>Chữ có chân lớn, khoảng trắng rộng, ảnh thiên nhiên, kể chuyện theo dòng thời gian (một ngày tỉnh thức).</p></div>
</div>
<div class="luu-y"><b>Không học</b>Không ảnh phòng trị liệu, nến, đá, khăn (Spa) · không thuật ngữ, bảng lâm sàng (bệnh viện) · không chỉ thiền mà thiếu thông tin sức khỏe, đào tạo · không chân dung người sáng lập khắp nơi · không tối toàn bộ trang · không giảm giá, banner khuyến mãi.</div>
</div></section>'''
trang('index', 'Ngôn ngữ thiết kế', ngon_ngu)
print('Đã sinh', len(TRANG), 'trang vào', RA)
