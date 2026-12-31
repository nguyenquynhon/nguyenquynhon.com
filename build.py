# Tạo các trang HTML cho nguyenquynhon.com từ một khuôn chung (bản 2, bố cục học theo nhịp chuahunglong.com).
# Chạy: python3 build.py  → các file .html nằm trong thư mục site/
# Sửa chữ trong file này rồi chạy lại. Không sửa tay file .html, vì lần chạy sau sẽ ghi đè.
import math
import json
import pathlib
import urllib.parse
import re
from ngat_dong import ngat_dong  # Thầy 12/12/2026: chữ không rớt dòng sai chỗ trên điện thoại

SITE = pathlib.Path(__import__('os').environ.get('NQN_SITE') or pathlib.Path(__file__).parent / 'site')  # NQN_SITE: chỉ dùng khi xem thử bản nháp ngoài thư mục site/
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap">'
         '<link rel="stylesheet" href="/assets/font/noto-serif.css">')  # Tiêu đề Noto Serif (Thầy chọn 11/12/2026, thay Cormorant Garamond)
CONNECTY = 'https://connecty.vn/com/459/discussion'
CONNECTY_HOC = 'https://connecty.vn/com/459/learning'
ZALO = 'https://zalo.me/0915472315'
# Địa chỉ web: đang dùng tên miền tạm của Cloudflare. Khi gắn nguyenquynhon.com chỉ cần đổi dòng này rồi chạy lại build.py.
WEB = 'https://nguyenquynhon.com'  # Tên miền thật chạy từ 17/12/2026 (trước: nguyenquynhon-com.nguyenquynhon.workers.dev)
# Mô tả ảnh (alt) cho máy đọc và Google; ảnh nào có trong đây sẽ tự được điền alt.
ALT_ANH = {
    'chap-tay.jpg': 'Quý Nhơn áo trắng ngồi thiền, hai tay đặt trên gối, bên bình hoa ly trắng',
    'thien-ao-nau.jpg': 'Quý Nhơn áo tràng nâu ngồi thiền bên bình sen hồng',
    'bang-day.jpg': 'Quý Nhơn áo tràng nâu giơ tay ấn quyết trong làn khói hương',
    'ban-tay.jpg': 'Quý Nhơn áo tràng nâu lần tràng hạt bên bàn trà',
    'cham-soc-vai.jpg': 'Quý Nhơn hướng dẫn học viên thực hành xoa bóp lưng trong lớp học',
}
# Ảnh chia sẻ (Open Graph) riêng cho từng trang; trang không có trong đây dùng ảnh chân dung Lời mở.
ANH_OG = {'y-dao.html': 'cham-soc-vai.jpg', 'tinh-thuc.html': 'chap-tay.jpg', 'tinh-thuc/triet-ly.html': 'chap-tay.jpg', 'tinh-thuc/den-minh-tam.html': 'thien-ao-nau.jpg',
          'tinh-thuc/mot-ngay.html': 'bang-day.jpg', 'tinh-thuc/thu-vien.html': 'ban-tay.jpg', 'tinh-thuc/loi-cam-ket.html': 'cham-soc-vai.jpg',
          'hanh-trinh.html': 'chan-dung.jpg', 'y-dao/dong-ho-sinh-hoc.html': 'dong-ho-sinh-hoc-tang-phu-1080.jpg', 'xoa-bop-bam-huyet.html': 'hoc-vien/ktv-xoa-bop-poster.jpg'}
# Đường dẫn "breadcrumb" cho máy tìm kiếm
TEN_SEO = {'tinh-thuc.html': 'Tỉnh Thức', 'tinh-thuc/triet-ly.html': 'Triết lý', 'tinh-thuc/den-minh-tam.html': 'Đèn Minh Tâm',
            'tinh-thuc/mot-ngay.html': 'Một ngày tỉnh thức', 'tinh-thuc/thu-vien.html': 'Thư viện tỉnh thức', 'tinh-thuc/loi-cam-ket.html': 'Lời cam kết'}
GPHN = '802/QNG-GPHN'  # Thầy chốt 10/12/2026 ghi 802/QNG-GPHN trên toàn web (ảnh giấy phép gốc giữ nguyên)

# ===== SEO ĐỊA PHƯƠNG · đồng bộ web – Google – Facebook (Thầy giao 19/12/2026) =====
# Mọi nơi (Trang doanh nghiệp Google, Facebook, web) phải ghi CÙNG tên, địa chỉ, số điện thoại (NAP).
# Thầy gửi link thì điền vào đây rồi chạy build.py: link tự vào dữ liệu cấu trúc (sameAs/hasMap), bản đồ đặt lịch và chân trang.
TEN_GBP = 'Thầy Nhơn Trị Liệu'      # tên đang hiện trên Trang doanh nghiệp Google (ảnh Thầy gửi 19/12/2026)
LINK_GOOGLE_MAPS = 'https://maps.app.goo.gl/vi99T5A6BSpu5reK9'  # Thầy gửi 19/12/2026;             # link "Chia sẻ" của Trang doanh nghiệp trên Google Maps (https://maps.app.goo.gl/...)
LINK_FACEBOOK = 'https://www.facebook.com/thaynhontrilieuyhct'  # trang Facebook của Thầy (link gốc Thầy gửi 19/12/2026)
LINK_TIKTOK = 'https://www.tiktok.com/@thaynhonnhanydao'      # kênh TikTok (Thầy gửi 19/12/2026)
LIEN_KET_KHAC = []                  # YouTube, TikTok... nếu có
DIA_CHI_SEO = {'@type': 'PostalAddress', 'streetAddress': '5/5/3 Lê Lợi, Phường Cẩm Thành', 'addressLocality': 'Quảng Ngãi',
               'addressRegion': 'Quảng Ngãi', 'addressCountry': 'VN'}
BAN_DO_NHUNG = 'https://www.google.com/maps?q=' + __import__('urllib.parse').parse.quote(f'{TEN_GBP}, 5/5/3 Lê Lợi, Quảng Ngãi') + '&output=embed'


def ld_nhan_dien():
    """JSON-LD chung: Website + Người (Nguyễn Quý Nhơn · Thầy Nhơn) + Cơ sở (Trang doanh nghiệp Google). Cùng @id để Google nối lại."""
    lien = [u for u in [LINK_FACEBOOK, LINK_TIKTOK, LINK_GOOGLE_MAPS, *LIEN_KET_KHAC] if u]
    nguoi = {'@type': 'Person', '@id': WEB + '/#nguoi', 'name': 'Nguyễn Quý Nhơn',
             'alternateName': ['Thầy Nhơn', 'Đức Nghiêm Trí', 'Thầy Nhơn Trị Liệu'],
             'jobTitle': 'Y sĩ Y học cổ truyền', 'url': WEB + '/ve-toi/', 'image': WEB + '/assets/img/og-thay-nhon.jpg',
             'description': 'Người thực hành Y học cổ truyền, Yoga trị liệu và chăm sóc sức khỏe tự nhiên tại Quảng Ngãi. Hiểu mình · Biết chăm sóc · Sống tỉnh thức.',
             'knowsAbout': ['Y học cổ truyền', 'Xoa bóp bấm huyệt', 'Yoga trị liệu', 'Dưỡng sinh', 'Hơi thở và thiền'],
             'telephone': '+84915472315', 'email': 'ducnghiemtri@gmail.com', 'address': DIA_CHI_SEO,
             'worksFor': {'@id': WEB + '/#co-so'}}
    co_so = {'@type': ['HealthAndBeautyBusiness', 'LocalBusiness'], '@id': WEB + '/#co-so', 'name': TEN_GBP,
             'alternateName': ['Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt', 'Thầy Nhơn', 'Nguyễn Quý Nhơn'],
             'description': 'Chăm sóc sức khỏe theo Y học cổ truyền: xoa bóp, bấm huyệt, Yoga trị liệu, dưỡng sinh tại Quảng Ngãi. Giấy phép hành nghề ' + GPHN + '.',
             'url': WEB + '/', 'telephone': '+84915472315', 'email': 'ducnghiemtri@gmail.com', 'address': DIA_CHI_SEO,
             'image': WEB + '/assets/img/og-thay-nhon.jpg', 'logo': WEB + '/assets/icon-512.png',
             'openingHours': 'Mo-Su 08:00-19:00', 'priceRange': '150.000đ – 750.000đ',
             'areaServed': 'Quảng Ngãi', 'founder': {'@id': WEB + '/#nguoi'},
             'potentialAction': {'@type': 'ReserveAction', 'target': WEB + '/dat-lich/'}}
    if lien:
        nguoi['sameAs'] = lien
        co_so['sameAs'] = lien
    if LINK_GOOGLE_MAPS:
        co_so['hasMap'] = LINK_GOOGLE_MAPS
    web = {'@type': 'WebSite', '@id': WEB + '/#web', 'url': WEB + '/', 'name': TEN_WEB,
           'alternateName': ['Nguyễn Quý Nhơn', 'Thầy Nhơn', 'Đức Nghiêm Trí', 'nguyenquynhon.com'], 'inLanguage': 'vi',
           'publisher': {'@id': WEB + '/#nguoi'}}
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [web, nguoi, co_so]}, ensure_ascii=False) + '</script>'



def mxh_bieu_tuong():
    """Chân trang: một hàng biểu tượng Facebook · TikTok · Google Maps (Thầy 19/12/2026: cho tinh gọn)."""
    o = [(LINK_FACEBOOK, 'Facebook Thầy Nhơn Trị Liệu', '<path d="M14 8.5V6.8c0-.8.5-1.3 1.3-1.3H17V2.3h-2.6C11.6 2.3 10.5 4 10.5 6.4v2.1H8v3.2h2.5V22H14V11.7h2.7l.4-3.2z" fill="currentColor"/>'),
         (LINK_TIKTOK, 'TikTok @thaynhonnhanydao', '<path d="M16.6 2h-3.3v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.2a6.3 6.3 0 1 0 5.3 6.2V8.6a7.6 7.6 0 0 0 4.4 1.4V6.7a4.4 4.4 0 0 1-4.4-4.4z" fill="currentColor"/>'),
         (LINK_GOOGLE_MAPS, f'{TEN_GBP} trên Google Maps', '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2z" fill="currentColor"/>')]
    nut = ''.join(f'<a class="mxh__nut" href="{u}" target="_blank" rel="noopener me" aria-label="{t}" title="{t}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">{d}</svg></a>' for u, t, d in o if u)
    return f'<dt>Kết nối</dt><dd class="mxh">{nut}</dd>' if nut else ''

# Tên web hiện ở thẻ trình duyệt, Google, khi chia sẻ link, đầu trang (Thầy dặn 23/12/2026)
TEN_WEB = 'Thầy Nhơn – Nhân Y Đạo'


def gon_tieu_de(t, toi_da=65):
    """Google chỉ hiện khoảng 60 ký tự: bỏ bớt nhãn chuyên mục ở giữa (giữ tên bài đầu và tên thương hiệu cuối)."""
    phan = t.split(' · ')
    while len(' · '.join(phan)) > toi_da and len(phan) >= 3 and len(phan[-2]) < max(len(x) for x in phan[:-1]):
        del phan[-2]
    return ' · '.join(phan)


# Bộ biểu tượng chung Đức Nghiêm Trí (06/12/2026): lưới 64, nét vàng mảnh, mảng nhạt _A.
_BA = 'fill="rgba(225,182,91,.18)"'
BT = {
 # Thân · vận động · chăm sóc
 'xoa-bop': f'<path d="M22 6h20v16c0 6-4 10-10 10s-10-4-10-10z" {_BA}/><path d="M27 6v10M32 6v12M37 6v10"/><path d="M6 52c8-12 44-12 52 0" {_BA}/><circle cx="24" cy="44" r="1.8" fill="currentColor"/><circle cx="32" cy="42.5" r="1.8" fill="currentColor"/><circle cx="40" cy="44" r="1.8" fill="currentColor"/><path d="M18 34l-3 3M46 34l3 3" stroke-dasharray="2 3"/>',
 'ngam-chan': f'<path d="M8 34h48l-5 20H13z" {_BA}/><path d="M8 34h48M16 42c4-3 7 3 11 0s7 3 11 0 7 3 10 0"/><path d="M26 34V10M36 34V10"/>',
 'xong-hoi': f'<path d="M12 44h40l-4 12H16z" {_BA}/><path d="M12 44h40M22 36c-5-6 5-9 0-16M32 36c-5-6 5-9 0-16M42 36c-5-6 5-9 0-16"/>',
 'cham-cuu': f'<path d="M20 12l20 32"/><path d="M14 8l8 4-2 4-8-4z" {_BA}/><path d="M6 50c10-8 42-8 52 0" {_BA}/><path d="M44 36l4-4M48 42h5M42 30l1-5" stroke-dasharray="2 3"/>',
 'cot-song': f'<rect x="25" y="6" width="14" height="7" rx="3" {_BA}/><rect x="24" y="16" width="16" height="7" rx="3" {_BA}/><rect x="23" y="26" width="18" height="7" rx="3" {_BA}/><rect x="23" y="36" width="18" height="7" rx="3" {_BA}/><path d="M22 46h20l-4 12H26z" {_BA}/><path d="M20 19h-4M44 19h4M19 29h-5M45 29h5"/>',
 'ban-tay': f'<path d="M20 58V30l-4-10a3 3 0 0 1 5-3l5 9V10a3 3 0 0 1 6 0v14V8a3 3 0 0 1 6 0v16V12a3 3 0 0 1 6 0v22c0 13-6 24-16 24z" {_BA}/>',
 'ban-tay-sang': f'<path d="M24 58V36l-3-8a3 3 0 0 1 5-2l4 7V22a3 3 0 0 1 6 0v10-12a3 3 0 0 1 6 0v12-8a3 3 0 0 1 6 0v18c0 10-5 18-14 18z" {_BA}/><path d="M12 14l5 4M8 26h6M32 4v6M20 6l3 5M44 6l-3 5" stroke-dasharray="2 3"/>',
 'yoga': f'<circle cx="32" cy="11" r="5" {_BA}/><path d="M32 17v20M32 23L19 9M32 23L45 9M32 37l-9 16M32 37l9 16"/><path d="M18 56h28"/>',
 'van-dong': f'<circle cx="36" cy="10" r="5" {_BA}/><path d="M34 16l-6 16 10 8v14M28 32l-8 22M30 22l10 6 8-4M30 22l-10 2-4 8"/>',
 'tho': '<path d="M8 24h26a7 7 0 1 0-7-7"/><path d="M8 34h38a7 7 0 1 1-7 7"/><path d="M8 44h18"/>',
 'thien': f'<circle cx="32" cy="14" r="5"/><path d="M32 20c-6 0-9 6-9 13M32 20c6 0 9 6 9 13M23 33c-4 3-5 7-1 9M41 33c4 3 5 7 1 9"/><path d="M12 47c8-5 32-5 40 0-8 6-32 6-40 0z" {_BA}/><path d="M16 12a18 18 0 0 1 32 0" stroke-dasharray="2 4"/>',
 'ngu': f'<path d="M40 10a22 22 0 1 0 14 32A17 17 0 0 1 40 10z" {_BA}/><path d="M18 12l1.6 3.4 3.4 1.6-3.4 1.6L18 22l-1.6-3.4L13 17l3.4-1.6z"/>',
 'an-uong': f'<path d="M10 34h44a22 22 0 0 1-44 0z" {_BA}/><path d="M24 27c-3-4 3-6 0-11M32 27c-3-4 3-6 0-11"/><path d="M40 30L54 10M45 31L58 13"/>',
 'tra': f'<path d="M12 28h32v8a16 16 0 0 1-32 0z" {_BA}/><path d="M44 30h4a6 6 0 0 1 0 12h-6M8 56h40"/><path d="M24 20c-3-3 3-5 0-9M32 20c-3-3 3-5 0-9"/>',
 'song-lanh': f'<circle cx="32" cy="22" r="14" {_BA}/><path d="M32 54V28M32 38l-8-7M32 33l7-6"/><path d="M32 54c-4 0-8 1-11 4M32 54c4 0 8 1 11 4M14 58h36"/>',
 # Y học · thảo dược
 'am-duong': f'<circle cx="32" cy="32" r="24"/><path d="M32 8a12 12 0 0 1 0 24 12 12 0 0 0 0 24A24 24 0 0 1 32 8z" {_BA}/><circle cx="32" cy="20" r="3"/><circle cx="32" cy="44" r="3" fill="currentColor"/>',
 'la': f'<path d="M14 50C14 26 30 12 54 10c-2 24-16 40-40 40z" {_BA}/><path d="M14 50L42 22M26 38h10M32 32v-10"/>',
 'coi-chay': f'<path d="M10 32h44l-4 14a12 12 0 0 1-12 8H26a12 12 0 0 1-12-8z" {_BA}/><path d="M38 30L52 6l4 2-12 24"/><path d="M18 58h28"/><path d="M22 26c2-4 6-4 6-8" opacity=".7"/>',
 'y-te': f'<circle cx="32" cy="32" r="24"/><path d="M27 18h10v9h9v10h-9v9H27v-9h-9V27h9z" {_BA}/>',
 'nhiet-ke': f'<path d="M28 40V12a4 4 0 0 1 8 0v28a9 9 0 1 1-8 0z"/><circle cx="32" cy="47" r="5" {_BA}/><path d="M32 42V22M40 16h6M40 24h4M40 32h6"/>',
 # Tâm · tu tập
 'sen': f'<path d="M32 50c-7-7-7-19 0-28 7 9 7 21 0 28z" {_BA}/><path d="M32 50c-11-2-17-11-17-21 8 2 15 9 17 21zM32 50c11-2 17-11 17-21-8 2-15 9-17 21z"/><path d="M10 54h44"/>',
 'den': f'<path d="M32 10c-5 6-5 12 0 16 5-4 5-10 0-16z" {_BA}/><path d="M14 32h36c0 10-8 16-18 16s-18-6-18-16z" {_BA}/><path d="M26 48l-4 8h20l-4-8M32 26v6"/><path d="M16 14l-4-3M48 14l4-3M10 26H6M58 26h-4" stroke-dasharray="2 3"/>',
 'hat': f'<circle cx="32" cy="30" r="20" stroke-dasharray="0 6.3" stroke-width="4.4"/><path d="M32 50v6"/><circle cx="32" cy="58" r="3" {_BA}/>',
 'tim': f'<path d="M32 52S12 40 12 25a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 15-20 27-20 27z" {_BA}/>',
 'mat': f'<path d="M6 32s10-16 26-16 26 16 26 16-10 16-26 16S6 32 6 32z"/><circle cx="32" cy="32" r="8" {_BA}/><circle cx="32" cy="32" r="2.5" fill="currentColor"/>',
 'con-duong': '<path d="M12 58c5-14 30-12 24-25s-14-13-7-22"/><path d="M30 58c4-12 22-11 17-23s-11-12-5-19"/><circle cx="34" cy="8" r="3" fill="rgba(225,182,91,.4)"/>',
 'nui': f'<circle cx="45" cy="17" r="6" {_BA}/><path d="M6 46l17-21 10 12 7-7 18 16z"/><path d="M6 53c4-2 8-2 12 0s8 2 12 0 8-2 12 0 8 2 12 0"/>',
 'mat-troi': f'<path d="M8 46h48"/><path d="M18 46a14 14 0 0 1 28 0z" {_BA}/><path d="M32 22v-8M20 27l-5-5M44 27l5-5M13 38H7M57 38h-6"/>',
 # Học · tri thức · nghề
 'sach': f'<path d="M32 18c-6-4-14-5-22-4v34c8-1 16 0 22 4 6-4 14-5 22-4V14c-8-1-16 0-22 4z" {_BA}/><path d="M32 18v34"/>',
 'kinh-lup': f'<circle cx="27" cy="27" r="15" {_BA}/><path d="M38 38l16 16"/><path d="M20 24a8 8 0 0 1 7-5"/>',
 'bang': f'<rect x="10" y="10" width="44" height="32" rx="3" {_BA}/><path d="M18 20h28M18 27h20"/><circle cx="42" cy="44" r="7"/><path d="M38 50l-2 8 6-3 6 3-2-8"/>',
 'banh-rang': f'<circle cx="32" cy="32" r="9" {_BA}/><path d="M32 8v8M32 48v8M8 32h8M48 32h8M15 15l6 6M43 43l6 6M15 49l6-6M43 21l6-6"/><circle cx="32" cy="32" r="17"/>',
 'la-ban': f'<circle cx="32" cy="32" r="24"/><path d="M40 24l-5 11-11 5 5-11z" {_BA}/><path d="M32 6v5M32 53v5M6 32h5M53 32h5"/>',
 'can': f'<path d="M32 10v44M20 56h24M12 18h40"/><path d="M12 18L6 34h12zM52 18l-6 16h12z" {_BA}/><circle cx="32" cy="10" r="3"/>',
 'chim': f'<path d="M6 26c8-6 16-6 24 4 2-12 12-18 26-16-6 4-10 10-10 18 0 10-8 16-18 16-8 0-14-4-16-10l-6-12z" {_BA}/><path d="M30 30c-2 6-8 10-14 10"/><circle cx="44" cy="22" r="1.4" fill="currentColor"/><path d="M10 56h14M30 56h6" opacity=".6"/>',
 'nguoi': f'<circle cx="22" cy="20" r="5"/><circle cx="42" cy="20" r="5"/><circle cx="32" cy="16" r="5" {_BA}/><path d="M10 48c0-9 5-15 12-15M54 48c0-9-5-15-12-15M20 50c0-10 5-17 12-17s12 7 12 17"/>',
 'nhan': f'<circle cx="23" cy="20" r="5"/><circle cx="41" cy="20" r="5"/><path d="M12 50c0-10 5-17 11-17s11 7 11 17M30 50c0-10 5-17 11-17s11 7 11 17"/><path d="M32 13s-5-3-5-6a2.5 2.5 0 0 1 5-1 2.5 2.5 0 0 1 5 1c0 3-5 6-5 6z" {_BA}/>',
 # An toàn · tiện ích
 'khien': f'<path d="M32 6l20 8v14c0 14-9 24-20 30-11-6-20-16-20-30V14z" {_BA}/><path d="M23 32l6 6 12-13"/>',
 'canh-bao': f'<path d="M32 8l26 46H6z" {_BA}/><path d="M32 24v14"/><circle cx="32" cy="45" r="2" fill="currentColor"/>',
 'goi': f'<path d="M18 8l8 12-5 5c3 7 9 13 16 16l5-5 12 8-4 8c-20 2-42-20-40-40z" {_BA}/><path d="M40 8a16 16 0 0 1 16 16M40 16a8 8 0 0 1 8 8"/>',
 'lich': f'<rect x="8" y="12" width="48" height="44" rx="4" {_BA}/><path d="M8 24h48M20 6v12M44 6v12"/><path d="M18 34h6M30 34h6M42 34h4M18 44h6M30 44h6"/>',
 'dong-ho': f'<circle cx="32" cy="32" r="24" {_BA}/><path d="M32 16v16l10 8"/>',
 'ghim': f'<path d="M32 58S14 38 14 26a18 18 0 0 1 36 0c0 12-18 32-18 32z" {_BA}/><circle cx="32" cy="26" r="6"/>',
 'zalo': f'<path d="M10 14h44v30H30l-12 10v-10h-8z" {_BA}/><path d="M20 26h24M20 33h14"/>',
}

def bt(k, lop='bt'):
    return (f'<svg class="{lop}" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{BT[k]}</svg>')

# Gắn biểu tượng cho từng khối (Thầy 06/12/2026: web ưu tiên biểu tượng, ít chữ)
DV_BT = ['xoa-bop', 'cot-song', 'ngam-chan', 'xong-hoi', 'yoga', 'song-lanh']
PP_BT = ['am-duong', 'yoga', 'la', 'van-dong', 'coi-chay', 'tho', 'ban-tay-sang']
DMT_BT = ['den', 'sen', 'am-duong', 'thien', 'con-duong']
GOC_BT = {'hieu-minh': 'mat', 'duong-sinh': 'song-lanh', 'yhct': 'am-duong', 'thien': 'thien', 'doc': 'sach', 'nghien-cuu': 'kinh-lup'}
CK_BT = ['can', 'kinh-lup', 'chim', 'y-te', 'nhan']


# ===== SƠ ĐỒ TRỰC QUAN (Thầy, 06/12/2026: "biến các trang nhiều tab chọn thành sơ đồ trực quan, ít chữ, nhìn một màn là thấy") =====
# Học cách trình bày từ các mẫu infographic Thầy gửi (vòng tròn quanh tâm, chu trình, tổ ong, chuỗi hạt), tự vẽ lại theo màu thương hiệu.
import math as _math
_SO_DO_DEM = 0
CUA_BT = ['sach', 'den', 'yoga', 'mat-troi']  # Hiểu · Ngộ · Hành · Thức


def _hoa_tam(goc=''):
    return f'<img src="{goc}assets/logo-nyd-320.png" alt="" width="96" height="96" loading="lazy">'


def so_do_vong(tam, nut, lop='', goc='', mui_ten=False, nhan=''):
    """Sơ đồ vòng: hoa hướng dương ở tâm, các nút xếp quanh vòng.
    nut = [(đường dẫn, khóa biểu tượng hoặc '' , tên ngắn, một dòng mô tả)].
    mui_ten=True: vẽ mũi tên nối các nút thành một chu trình (Hiểu → Ngộ → Hành → Thức → Hiểu).
    Rê chuột / chạm giữ vào nút: dòng mô tả hiện ở tâm (main.js, data-so-do)."""
    n = len(nut)
    r = 39  # bán kính, % khung
    o = []
    for i, (h, ic, t, m, *phu) in enumerate(nut):
        g = -90 + 360 * i / n
        x, y = 50 + r * _math.cos(_math.radians(g)), 50 + r * _math.sin(_math.radians(g))
        hinh = (bt(ic, 'bt') if ic in BT else f'<img class="so-do__anh" src="{goc}{ic[4:]}" alt="" width="64" height="64" loading="lazy">' if ic.startswith('img:')
                else f'<b class="so-do__chu">{ic}</b>')
        the, mo = (f'a href="{h}"', 'a') if h else ('button type="button"', 'button')
        nho = f'<small class="so-do__phu">{phu[0]}</small>' if phu else ''
        o.append(f'<li style="left:{x:.2f}%;top:{y:.2f}%;--r:{g - 45:.0f}deg"><{the} data-mo="{m}"><span class="so-do__hat">{hinh}</span><span class="so-do__ten">{t}</span>{nho}</{mo}></li>')
    global _SO_DO_DEM
    _SO_DO_DEM += 1
    mid = f'mt-{_SO_DO_DEM}'
    vong = ''
    if mui_ten:
        cung = []
        for i in range(n):
            g1, g2 = -90 + 360 * i / n + 16, -90 + 360 * (i + 1) / n - 16
            x1, y1 = 50 + r * _math.cos(_math.radians(g1)), 50 + r * _math.sin(_math.radians(g1))
            x2, y2 = 50 + r * _math.cos(_math.radians(g2)), 50 + r * _math.sin(_math.radians(g2))
            cung.append(f'<path d="M{x1:.2f} {y1:.2f}A{r} {r} 0 0 1 {x2:.2f} {y2:.2f}" marker-end="url(#{mid})"/>')
        vong = (f'<svg class="so-do__vong" viewBox="0 0 100 100" aria-hidden="true"><defs><marker id="{mid}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
                f'<path d="M1 1L9 5L1 9" fill="none" stroke="currentColor" stroke-width="1.6"/></marker></defs>{"".join(cung)}</svg>')
    else:
        vong = (f'<svg class="so-do__vong" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="{r}"/>'
                f'<circle class="so-do__vong-trong" cx="50" cy="50" r="{r - 14}"/>'
                + ''.join(f'<line x1="50" y1="50" x2="{50 + (r - 7) * _math.cos(_math.radians(-90 + 360 * i / n)):.2f}" y2="{50 + (r - 7) * _math.sin(_math.radians(-90 + 360 * i / n)):.2f}"/>' for i in range(n))
                + '</svg>')
    return (f'<div class="so-do so-do--vong {lop}" data-so-do>{vong}'
            f'<div class="so-do__tam">{_hoa_tam(goc)}<b>{tam}</b><span class="so-do__mo" aria-live="polite">{nhan}</span></div>'
            f'<ul>{"".join(o)}</ul></div>')


# Thanh chuỗi hạt thay cho thanh tab dài (tt-nav, pl-nav): mỗi mục một hạt có biểu tượng + tên ngắn, hiện đủ trên một hàng, không phải kéo.
HAT_NGAN = {  # chữ gốc trên thanh → (biểu tượng, tên ngắn)
    'Tổng quan': ('_hoa', 'Tổng quan'),
    'Triết lý Sức khỏe Tỉnh thức Việt': ('la-ban', 'Triết lý'), 'Đèn Minh Tâm': ('den', 'Minh Tâm'),
    'Một ngày tỉnh thức': ('mat-troi', 'Mỗi ngày'), 'Thư viện tỉnh thức': ('sach', 'Thư viện'), 'Lời cam kết': ('nhan', 'Cam kết'),
    'Nhân Đạo': ('nhan', 'Nhân Đạo'), 'Y Thuật': ('sach', 'Y Thuật'), 'Y Hành': ('xoa-bop', 'Y Hành'),
    'Tu Dưỡng': ('sen', 'Tu Dưỡng'), 'Y Đức': ('tim', 'Y Đức'), 'Nghiên cứu': ('kinh-lup', 'Nghiên cứu'),
    'Đào tạo': ('sach', 'Đào tạo'), 'Cộng đồng': ('nguoi', 'Cộng đồng'), 'Đạo tràng': ('sen', 'Đạo tràng'),
    'Trực tuyến': ('mat', 'Trực tuyến'), 'Sách': ('sach', 'Sách'), 'Sản phẩm': ('la', 'Sản phẩm'), 'Đăng ký': ('ghim', 'Đăng ký'),
    'Thông báo': ('chim', 'Thông báo'), 'Sắp diễn ra': ('lich', 'Sắp tới'), 'Nhật ký hoạt động': ('bang', 'Nhật ký'),
    'Đức': ('_chu:德', 'Đức'), 'Nghiêm': ('_chu:嚴', 'Nghiêm'), 'Trí': ('_chu:智', 'Trí'),
    'Thực hành': ('yoga', 'Thực hành'), 'Tự vấn': ('mat', 'Tự vấn'), 'Ba bước': ('con-duong', 'Ba bước'),
    'Đời sống': ('mat-troi', 'Đời sống'), 'Cùng thở': ('tho', 'Cùng thở'),
    'Vì sao': ('kinh-lup', 'Vì sao'), 'Ba tầng': ('nui', 'Ba tầng'), 'Hơi thở': ('tho', 'Hơi thở'),
    'Lời nhắc': ('chim', 'Lời nhắc'), 'Thông điệp': ('sen', 'Thông điệp'),
    'Trang chủ Pháp Lành': ('_hoa', 'Pháp Lành'), 'Tìm theo nhu cầu': ('kinh-lup', 'Tìm pháp'), 'Tám lối': ('con-duong', 'Tám lối'),
    'Chín nhóm': ('banh-rang', 'Chín nhóm'), 'Bản đồ hành trình': ('la-ban', 'Hành trình'), 'An toàn': ('khien', 'An toàn'),
}


def _hat_hinh(k, goc):
    if k == '_hoa':
        return f'<img src="{goc}assets/dau-nyd-96.png" alt="" width="26" height="26">'
    if k.startswith('_chu:'):
        return f'<b lang="zh">{k[5:]}</b>'
    return bt(k if k in BT else 'hat', 'bt')


def hat_nav(than, goc=''):
    """Đổi mọi <nav class="tt-nav|pl-nav"> trong trang thành thanh chuỗi hạt."""
    def doi(m):
        loai, nhan, ruot = m.group(1), m.group(2), m.group(3)
        hat = []
        for a in re.finditer(r'<a ([^>]*)>(.*?)</a>', ruot, re.S):
            chu = re.sub(r'<span>\d+</span>', '', a.group(2)).strip()
            k, ngan = HAT_NGAN.get(chu, ('hat', chu))
            hat.append(f'<a {a.group(1)} title="{chu}"><span class="hat-nav__hat">{_hat_hinh(k, goc)}</span><span class="hat-nav__ten">{ngan}</span></a>')
        return f'<nav class="hat-nav hat-nav--{len(hat)}" aria-label="{nhan}"><div class="khung">{"".join(hat)}</div></nav>'
    return re.sub(r'<nav class="(tt-nav|pl-nav)" aria-label="([^"]*)"><div class="khung">(.*?)</div></nav>', doi, than, flags=re.S)
NYD_BT = {'01': 'nhan', '02': 'sach', '03': 'xoa-bop', '04': 'sen', '05': 'tim', '06': 'kinh-lup'}
BA_LOI_BT = ['mat', 'tim', 'den']
CC_HINH = {'dau-benh': ('sot', 'Đau bệnh nhiều năm', 'Từ nhỏ đến năm 33 tuổi'), 'ky-su': ('banh-rang', 'Từ kỹ sư sang nghề chăm sóc', 'Năm 2019'),
           'gioi-han': ('khien', 'Biết giới hạn của mình', 'Không cách nào hợp với tất cả'), 'kim-chi-nam': ('la-ban', 'Bác sĩ tốt nhất', 'Trước hết là chính mình'),
           'quy-y': ('sen', 'Quy y Tam Bảo', 'Năm 2025, chùa Hưng Long'), 'gui-nguoi-hoc-nghe': ('sach', 'Gửi người học nghề', 'Lòng tốt cần có kiến thức'),
           'con-duong-phia-truoc': ('nui', 'Đường phía trước', 'Vẫn học, vẫn thực hành')}  # hình + chữ ngắn ngoài mỗi chặng (23/12/2026)

# Menu chính: 4 khu vực (Thầy duyệt phương án tổng thể 04/12/2026, 22:23).
# Không Gian mở bằng cửa Tỉnh thức; Về nhà và các trang Tỉnh thức nằm trong Không Gian.
# Khóa trong MENU/PAGES vẫn là tên file cũ; địa chỉ thật trên web lấy theo DUONG bên dưới.
# 05/12/2026: Thầy tách Pháp Lành khỏi Không gian thành mục đồng cấp → menu 5 mục.
# Nút nhạc nền: hình khóa Sol (Thầy duyệt 09/12/2026, thay ba cột trông như biểu đồ)
KHOA_SOL = ('<svg class="khoa-sol" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M12.5 22.2c-.9.6-2.3.2-2.4-.9-.1-1 1.1-1.5 1.8-.9"/>'
            '<path d="M12 21.5 11 3.5c-.1-1.6 1.4-2.6 2.3-1.4.9 1.3-.4 3.6-2.6 5.6-2.4 2.2-4 4-3.7 6.6.3 2.4 2.6 3.6 4.8 3.3 2.3-.3 3.6-2.2 3.2-4.1-.4-1.9-2.4-2.8-4-2.1-1.5.6-1.8 2.5-.7 3.4"/></svg>')
# 09/12/2026: Thầy chọn phương án A (phản biện menu): tên menu theo nhu cầu khách, tên cũ thành dòng phụ (MENU_PHU).
# Lệnh tinh giản 13/12/2026 (Thầy duyệt GĐ C): menu ngang còn 4 mục; Thực hành ra khỏi menu,
# thành nút nổi bật "Bắt đầu hành trình" ở đầu trang (NUT_HANH_TRINH) dẫn /thuc-hanh/.
MENU = [('tinh-thuc.html', 'Không gian'), ('y-dao.html', 'Sức khỏe'),
        ('thuc-hanh.html', 'Học viện'), ('dong-hanh.html', 'Cộng đồng')]
NUT_HANH_TRINH = ('phap-lanh.html', 'Bắt đầu hành trình')
MENU_PHU = {'tinh-thuc.html': 'Hiểu mình', 'phap-lanh.html': 'Biết chăm sóc · tự thực hành',
            'y-dao.html': 'Biết chăm sóc · được chăm sóc', 'thuc-hanh.html': 'Sống tỉnh thức · học sâu', 'dong-hanh.html': 'Sống tỉnh thức · đồng hành'}  # Cấu trúc V2 (11/12/2026)
# Chân trang: lối vào các trang chính
KHAM_PHA = [('phap-lanh/tim.html', 'Hôm nay bạn cần gì?'), ('tinh-thuc/mot-ngay.html', 'Một ngày tỉnh thức'),
            ('cham-soc.html', 'Chăm sóc sức khỏe'), ('dat-lich.html', 'Đặt lịch chăm sóc'),
            ('dang-ky.html', 'Thành viên'), ('sk-san-pham.html', 'Sản phẩm dưỡng sinh'), ('tim-kiem.html', 'Tìm kiếm')]  # Cấu trúc V2 (11/12/2026); 13/12 Sản phẩm chỉ còn lối nhỏ ở đây

# Địa chỉ dạng thư mục (Thầy đồng ý 04/12/2026). Khóa = tên file cũ, giá trị = địa chỉ mới (không có "/" đầu).
# Địa chỉ cũ tự chuyển sang địa chỉ mới nhờ site/_redirects (sinh ở cuối file này).
DUONG = {
    'index.html': '',
    'tinh-thuc.html': 'khong-gian/',
    've-nha.html': 'khong-gian/ve-nha/',  # 10/12/2026 Thầy đưa Về nhà 8 cổng Yoga về lại Không gian
    'tinh-thuc/triet-ly.html': 'khong-gian/triet-ly/',
    'tinh-thuc/den-minh-tam.html': 'khong-gian/den-minh-tam/',
    'tinh-thuc/mot-ngay.html': 'phap-lanh/moi-ngay/',
    'bai-viet/tho-4-6.html': 'phap-lanh/moi-ngay/tho-4-6/',
    'tinh-thuc/thu-vien.html': 'nhan-y-dao/tri-thuc/',
    'tinh-thuc/loi-cam-ket.html': 'khong-gian/loi-cam-ket/',
    'cham-soc.html': 'nhan-y-dao/cham-soc-suc-khoe/',
    'hanh-trinh.html': 'khong-gian/hanh-trinh/',
    'chung-nhan.html': 'khong-gian/chung-nhan/',
    'giai-ma.html': 'khong-gian/giai-ma-duc-nghiem-tri/',
    'y-nghia-logo.html': 'khong-gian/y-nghia-logo-thuc-tinh/',
    'hoi-tho.html': 'khong-gian/hoi-tho-tinh-thuc/',  # 10/12/2026 về lại Không gian
    'thong-diep.html': 'khong-gian/thong-diep-nhan-sinh/',  # 10/12/2026 nhóm Thông điệp nhân sinh (trước là Thông điệp đẹp)
    'hanh-trinh-tt.html': 'khong-gian/hanh-trinh-tinh-thuc/',  # 10/12/2026 Hành trình tỉnh thức
    'bieu-tuong.html': 'khong-gian/bieu-tuong-y-nghia/',  # Cấu trúc V2 (11/12/2026): Biểu tượng và ý nghĩa
    'hv-tam.html': 'hoc-vien/thu-muc-tam/', 'pl-tam.html': 'phap-lanh/thu-muc-tam/', 'cd-tam.html': 'cong-dong/thu-muc-tam/', 'kg-tam.html': 'khong-gian/thu-muc-tam/',
    'pl-phap.html': 'phap-lanh/phap-lanh-tu-tap/', 'hv-online.html': 'hoc-vien/khoa-hoc-online/', 'hv-sach.html': 'hoc-vien/sach-va-tai-lieu/', 'hv-dang-ky.html': 'hoc-vien/dang-ky-hoc/', 'cd-nhat-ky.html': 'cong-dong/nhat-ky/', 'nyd-gt.html': 'nhan-y-dao/triet-ly-nhan-y-dao/', 'nyd-tam.html': 'nhan-y-dao/thu-muc-tam/', 'sk-cham-soc.html': 'nhan-y-dao/cham-soc-suc-khoe/', 'sk-duong-sinh.html': 'nhan-y-dao/duong-sinh/', 'sk-san-pham.html': 'nhan-y-dao/san-pham/', 'sk-thu-vien.html': 'nhan-y-dao/tri-thuc/', 'sk-thai-doc.html': 'nhan-y-dao/thai-doc/',  # trang con (11/12/2026)  # Thư mục tạm (10/12/2026)
    'phap-lanh.html': 'phap-lanh/',
    'y-dao.html': 'nhan-y-dao/',
    'thuc-hanh.html': 'hoc-vien/',
    'yoga-tri-lieu-100h.html': 'hoc-vien/yoga-tri-lieu-100h/',
    'xoa-bop-bam-huyet.html': 'hoc-vien/xoa-bop-bam-huyet/',
    'dong-hanh.html': 'cong-dong/',
    'cong-dong/bai.html': 'cong-dong/bai',
    'dat-lich.html': 'dat-lich/',
    'dang-ky.html': 'dang-ky/',
    'tim-kiem.html': 'tim-kiem/',
    'quan-tri.html': 'quan-tri/',
}
DUONG['phap-lanh/tim.html'] = 'phap-lanh/tim/'
DUONG['phap-lanh/lo-trinh.html'] = 'phap-lanh/lo-trinh/'
for _c in ('nhan-dao', 'y-thuat', 'y-hanh', 'tu-duong', 'y-duc', 'nghien-cuu'):
    DUONG[f'y-dao/{_c}.html'] = f'nhan-y-dao/{_c}/'
DUONG['y-dao/dong-ho-sinh-hoc.html'] = 'nhan-y-dao/y-thuat/dong-ho-sinh-hoc-tang-phu/'  # bài Thầy gửi 08/12/2026
# Trang đã bỏ: chuyển hướng thẳng
CHUYEN_THEM = {'hoc-vien/sach-va-san-pham/': 'hoc-vien/sach-va-tai-lieu/', 'khong-gian/cau-chuyen/': 'khong-gian/hanh-trinh/', 'khong-gian/thong-diep-dep/': 'khong-gian/thong-diep-nhan-sinh/', 'bai-viet.html': 'nhan-y-dao/tri-thuc/',
               # 09/12/2026 phương án A: trang chuyển sang cửa đúng nhu cầu, địa chỉ cũ tự chuyển
               'phap-lanh/ve-nha/': 'khong-gian/ve-nha/', 'khong-gian/thuc-hanh/': 'phap-lanh/moi-ngay/', 'khong-gian/thuc-hanh/tho-4-6/': 'phap-lanh/moi-ngay/tho-4-6/',
               'khong-gian/tri-thuc/': 'nhan-y-dao/tri-thuc/', 'khong-gian/cham-soc-suc-khoe/': 'nhan-y-dao/cham-soc-suc-khoe/', 'phap-lanh/hoi-tho-tinh-thuc/': 'khong-gian/hoi-tho-tinh-thuc/', 'dang-nhap.html': 'dang-ky/', 'dang-nhap/': 'dang-ky/',
               'khong-gian/phap-lanh/': 'phap-lanh/', '108-phap-lanh/': 'phap-lanh/', '108-phap-lanh.html': 'phap-lanh/',
               # Cấu trúc V2 (Thầy duyệt 11/12/2026): một nội dung một địa chỉ gốc
               'nhan-y-dao/cham-soc/': 'nhan-y-dao/cham-soc-suc-khoe/', 'nhan-y-dao/thu-vien/': 'nhan-y-dao/tri-thuc/'}
# Tên ngắn cho breadcrumb (theo địa chỉ mới)
TEN_DUONG = {
    '': 'Trang chủ', 'khong-gian/': 'Không gian', 'khong-gian/ve-nha/': 'Về nhà · 8 cổng Yoga', 'khong-gian/thong-diep-nhan-sinh/': 'Thông điệp nhân sinh', 'khong-gian/hanh-trinh-tinh-thuc/': 'Hành trình tỉnh thức', 'hoc-vien/thu-muc-tam/': 'Thư mục tạm', 'phap-lanh/thu-muc-tam/': 'Thư mục tạm', 'cong-dong/thu-muc-tam/': 'Thư mục tạm', 'khong-gian/thu-muc-tam/': 'Thư mục tạm', 'phap-lanh/phap-lanh-tu-tap/': 'Pháp lành', 'hoc-vien/khoa-hoc-online/': 'Khóa học online', 'hoc-vien/sach-va-tai-lieu/': 'Sách và tài liệu', 'hoc-vien/dang-ky-hoc/': 'Đăng ký học', 'cong-dong/nhat-ky/': 'Nhật ký', 'nhan-y-dao/triet-ly-nhan-y-dao/': 'Nhân Y Đạo', 'nhan-y-dao/thu-muc-tam/': 'Thư mục tạm', 'nhan-y-dao/cham-soc/': 'Chăm sóc', 'nhan-y-dao/duong-sinh/': 'Dưỡng sinh', 'nhan-y-dao/san-pham/': 'Sản phẩm', 'nhan-y-dao/thu-vien/': 'Thư viện', 'nhan-y-dao/thai-doc/': 'Thải độc', 'khong-gian/triet-ly/': 'Triết lý',
    'khong-gian/den-minh-tam/': 'Đèn Minh Tâm', 'phap-lanh/moi-ngay/': 'Thực hành mỗi ngày', 'phap-lanh/moi-ngay/tho-4-6/': 'Thở 4–6',
    'nhan-y-dao/tri-thuc/': 'Thư viện', 'khong-gian/loi-cam-ket/': 'Lời cam kết', 'nhan-y-dao/cham-soc-suc-khoe/': 'Dịch vụ chăm sóc',
    'khong-gian/hanh-trinh/': 'Hành trình của tôi', 'khong-gian/chung-nhan/': 'Bằng cấp và chứng nhận', 'khong-gian/giai-ma-duc-nghiem-tri/': 'Đức Nghiêm Trí', 'khong-gian/y-nghia-logo-thuc-tinh/': 'Giải mã hoa hướng dương', 'khong-gian/hoi-tho-tinh-thuc/': 'Hơi thở tỉnh thức', 'phap-lanh/': 'Thực hành', 'nhan-y-dao/': 'Sức khỏe', 'hoc-vien/': 'Học viện', 'hoc-vien/yoga-tri-lieu-100h/': 'HLV Yoga trị liệu 100H', 'hoc-vien/xoa-bop-bam-huyet/': 'Xoa bóp bấm huyệt YHCT', 'cong-dong/': 'Cộng đồng',
    'cong-dong/bai': 'Hoạt động', 'dat-lich/': 'Đặt lịch', 'dang-ky/': 'Đăng ký thành viên', 'tim-kiem/': 'Tìm kiếm', 'quan-tri/': 'Quản trị',
    'nhan-y-dao/nhan-dao/': 'Nhân Đạo', 'nhan-y-dao/y-thuat/': 'Y Thuật', 'nhan-y-dao/y-hanh/': 'Y Hành', 'nhan-y-dao/tu-duong/': 'Tu Dưỡng',
    'nhan-y-dao/y-thuat/dong-ho-sinh-hoc-tang-phu/': 'Đồng hồ sinh học tạng phủ',
    'nhan-y-dao/y-duc/': 'Y Đức', 'nhan-y-dao/nghien-cuu/': 'Nghiên cứu',
}


def kim_tu_thap(tang, lop=''):
    """Sơ đồ núi / kim tự tháp (học từ mẫu pyramid): tầng trên hẹp, tầng dưới rộng.
    tang = [(nhãn tầng, [(đường dẫn, khóa biểu tượng hoặc '_hoa', tên)])], từ ĐỈNH xuống CHÂN."""
    n = len(tang)
    o = []
    for i, (nhan, ds) in enumerate(tang):
        nut = ''.join(f'<a href="{h}">{_hat_hinh(ic, "") if ic == "_hoa" else bt(ic, "bt")}<span>{t}</span></a>' for h, ic, t in ds)
        o.append(f'<li class="ktt__tang ktt__tang--{i + 1}" style="--i:{i};--n:{n}"><b class="ktt__nhan">{nhan}</b><div class="ktt__nut">{nut}</div></li>')
    return f'<ol class="ktt {lop}">{"".join(o)}</ol>'


def duong_di(nut, lop=''):
    """Sơ đồ con đường uốn lượn (học từ mẫu timeline lượn sóng): các trạm nối bằng một đường cong.
    nut = [(đường dẫn, khóa biểu tượng, tên, dòng nhỏ)]. Máy tính: đường ngang lượn lên xuống. Điện thoại: đường dọc lượn trái phải."""
    n = len(nut)
    ngang = [(100 * (i + .5) / n, 30 if i % 2 == 0 else 70) for i in range(n)]
    doc = [(28 if i % 2 == 0 else 72, 100 * (i + .5) / n) for i in range(n)]

    def cong(ds, truc):
        d = f'M{ds[0][0]:.1f} {ds[0][1]:.1f}'
        for (x1, y1), (x2, y2) in zip(ds, ds[1:]):
            if truc == 'x':
                m = (x1 + x2) / 2
                d += f' C{m:.1f} {y1:.1f} {m:.1f} {y2:.1f} {x2:.1f} {y2:.1f}'
            else:
                m = (y1 + y2) / 2
                d += f' C{x1:.1f} {m:.1f} {x2:.1f} {m:.1f} {x2:.1f} {y2:.1f}'
        return d
    o = ''.join(
        f'<li style="--x:{x:.1f}%;--y:{y:.1f}%;--xd:{xd:.1f}%;--yd:{yd:.1f}%"><a href="{h}">'
        f'<span class="so-do__hat">{bt(ic, "bt")}</span><span class="so-do__ten">{t}</span><small>{m}</small></a></li>'
        for (h, ic, t, m), (x, y), (xd, yd) in zip(nut, ngang, doc))
    return (f'<div class="duong-di {lop}" style="--n:{n}">'
            f'<svg class="duong-di__ngang" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{cong(ngang, "x")}"/></svg>'
            f'<svg class="duong-di__doc" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{cong(doc, "y")}"/></svg>'
            f'<ol>{o}</ol></div>')


# ================= KHUÔN SƠ ĐỒ TRỰC QUAN · BẢN 2 (Thầy gửi 10 mẫu 08/12/2026, chỉ học bố cục) =================
# Mỗi khuôn một ý nghĩa: hoa sen (nhiều mục song song quanh một ý chủ đạo) · Venn (3 yếu tố giao thoa)
# · dãy núi (lộ trình cao dần) · cửa tròn (một chủ đề hai mặt) · bình phong (ma trận hành động 4 tấm)
# · dải lụa (dòng thời gian theo chặng) · trang kết (một câu lớn khép trang). Màu theo web: nền tối, vàng đèn,
# màu nước trầm (ngọc, đất son, rêu). Chữ lấy nguyên văn có sẵn trên web, không bịa thêm.
_MAU_NUOC = ['#3E8A74', '#B0573F', '#7C9A4E', '#4F7FA6', '#C08A3E', '#8A5E8E']


def hoa_sen_so_do(tam, canh, vong_chu='', nhan='Chạm từng cánh để đọc', goc=''):
    """Hoa sen nhiều cánh quanh tâm tròn. canh = [(khóa biểu tượng, nhãn, câu mô tả)].
    Cánh chỉ ghi nhãn; chạm/rê vào cánh thì câu mô tả hiện ở tâm (dùng chung JS data-so-do)."""
    global _SO_DO_DEM
    _SO_DO_DEM += 1
    n, mid = len(canh), f'hs-{_SO_DO_DEM}'
    w = min(46, 150 / n)
    nen, nut = [], []
    for i, (ic, t, m) in enumerate(canh):
        g = 360 * i / n
        mau = _MAU_NUOC[i % len(_MAU_NUOC)]
        nen.append(f'<path transform="rotate({g + 180 / n:.1f} 100 100)" class="hs__canh-sau" d="M100 74C{100 + w * .7:.1f} 64 {100 + w * .6:.1f} 30 100 22C{100 - w * .6:.1f} 30 {100 - w * .7:.1f} 64 100 74Z"/>')
        nen.append(f'<path transform="rotate({g:.1f} 100 100)" fill="url(#{mid}-{i})" class="hs__canh" d="M100 70C{100 + w:.1f} 60 {100 + w * .95:.1f} 22 100 12C{100 - w * .95:.1f} 22 {100 - w:.1f} 60 100 70Z"/>')
        nen.append(f'<radialGradient id="{mid}-{i}" cx="50%" cy="75%" r="75%"><stop offset="0" stop-color="{mau}" stop-opacity=".95"/><stop offset="1" stop-color="{mau}" stop-opacity=".35"/></radialGradient>')
        x, y = 50 + 31 * _math.sin(_math.radians(g)), 50 - 31 * _math.cos(_math.radians(g))
        nut.append(f'<li style="left:{x:.2f}%;top:{y:.2f}%"><button type="button" data-mo="{m}">{bt(ic, "bt") if ic else ""}<span>{t}</span></button></li>')
    chu = (f'<path id="{mid}-cung" d="M100 100m-93 0a93 93 0 1 1 186 0a93 93 0 1 1 -186 0" fill="none"/>'
           f'<text class="hs__chu-vong"><textPath href="#{mid}-cung" startOffset="2%">{vong_chu}</textPath></text>') if vong_chu else ''
    return (f'<div class="hs hien-dan" data-so-do><svg class="hs__nen" viewBox="0 0 200 200" aria-hidden="true">'
            f'<circle cx="100" cy="100" r="97" class="hs__vong"/><circle cx="100" cy="100" r="88" class="hs__vong hs__vong--trong"/>{chu}{"".join(nen)}'
            f'<circle cx="100" cy="100" r="31" class="hs__tam-nen"/></svg>'
            f'<div class="hs__tam">{_hoa_tam(goc)}<b>{tam}</b></div>'
            f'<ul>{"".join(nut)}</ul><p class="hs__mo so-do__mo" aria-live="polite">{nhan}</p></div>')


def venn3(tam, vong, phu_tam='', hrefs=None, tam_href=''):
    """Ba vòng màu nước giao nhau, vùng giữa sáng vàng. vong = [(chữ lớn, dòng đậm, câu ngắn)] đúng 3 mục.
    hrefs = 3 đường dẫn thì mỗi vòng là một liên kết riêng; tam_href thì vùng giữa là liên kết (Ba ánh sáng, 12/12/2026)."""
    global _SO_DO_DEM
    _SO_DO_DEM += 1
    mid = f'vn-{_SO_DO_DEM}'
    tam_xy = [(37, 39), (63, 39), (50, 62)]
    mau = ['#3E8A74', '#B0573F', '#7C9A4E']
    grad = ''.join(f'<radialGradient id="{mid}-{i}"><stop offset="0" stop-color="{c}" stop-opacity=".2"/><stop offset=".7" stop-color="{c}" stop-opacity=".55"/><stop offset="1" stop-color="{c}" stop-opacity=".85"/></radialGradient>' for i, c in enumerate(mau))
    vt = ''.join(f'<circle cx="{x}" cy="{y}" r="25" fill="url(#{mid}-{i})" filter="url(#{mid}-mn)"/>' for i, (x, y) in enumerate(tam_xy))
    nhan_xy = [(22, 33), (78, 33), (50, 80)]
    hrefs = hrefs or [''] * 3
    the = lambda h, lop, st, nd: (f'<a class="{lop} vn__lk" href="{h}" style="{st}">{nd}</a>' if h else f'<div class="{lop}" style="{st}">{nd}</div>')
    nhan = ''.join(the(h, f'vn__o vn__o--{i}', f'left:{x}%;top:{y}%', f'<b>{c}</b><strong>{d}</strong>{f"<span>{m}</span>" if m else ""}')
                   for i, ((c, d, m), (x, y), h) in enumerate(zip(vong, nhan_xy, hrefs)))
    vung = ''.join(f'<a class="vn__vung" href="{h}" style="left:{x}%;top:{y}%" aria-hidden="true" tabindex="-1"></a>' for (x, y), h in zip(tam_xy, hrefs) if h)
    return (f'<figure class="vn hien-dan"><svg viewBox="0 0 100 100" aria-hidden="true"><defs>{grad}'
            f'<radialGradient id="{mid}-s"><stop offset="0" stop-color="#F3D386" stop-opacity=".95"/><stop offset=".5" stop-color="#E1B65B" stop-opacity=".45"/><stop offset="1" stop-color="#E1B65B" stop-opacity="0"/></radialGradient>'
            f'<filter id="{mid}-mn" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="7"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="2.2"/></filter></defs>{vt}'
            f'<circle cx="50" cy="47" r="15" fill="url(#{mid}-s)" class="vn__sang"/></svg>'
            f'{vung}{nhan}{the(tam_href, "vn__tam", "left:50%;top:47%", f"<b>{tam}</b>" + (f"<span>{phu_tam}</span>" if phu_tam else ""))}</figure>')


def day_nui(dinh):
    """Dãy núi các đỉnh cao dần, mỗi đỉnh có chòi nhỏ + mốc + bài học; đỉnh cuối phát sáng.
    dinh = [(nhãn nhỏ, tên, dòng bài học (HTML được), đường dẫn hoặc '')]."""
    n = len(dinh)
    xs = [100 * (i + .5) / n for i in range(n)]
    hs = [34 + 32 * i / max(n - 1, 1) for i in range(n)]  # % chiều cao
    sau = ''.join(f'<path class="dnui__nui dnui__nui--sau" d="M{x - 30:.1f} 100C{x - 12:.1f} 98 {x - 8:.1f} {100 - h - 6:.1f} {x + 2:.1f} {100 - h - 8:.1f}C{x + 10:.1f} {100 - h - 6:.1f} {x + 16:.1f} 99 {x + 34:.1f} 100Z"/>'
                  for x, h in zip([(a + b) / 2 for a, b in zip(xs, xs[1:])], hs))
    truoc = ''.join(f'<path class="dnui__nui{" dnui__nui--dinh" if i == n - 1 else ""}" d="M{x - 26:.1f} 100C{x - 12:.1f} 99 {x - 6:.1f} {100 - h:.1f} {x:.1f} {100 - h:.1f}C{x + 6:.1f} {100 - h:.1f} {x + 12:.1f} 99 {x + 26:.1f} 100Z"/>'
                    for i, (x, h) in enumerate(zip(xs, hs)))
    choi = ('<svg class="dnui__choi" viewBox="0 0 24 20" aria-hidden="true"><path d="M2 8L12 2l10 6M5 8h14M7 8v9M17 8v9M4 18h16M10 18v-5h4v5"/></svg>')
    o = ''.join(f'<li class="dnui__moc{" dnui__moc--dinh" if i == n - 1 else ""}" style="left:{x:.1f}%;--h:{h:.1f}%">'
                f'{choi}<{"a href=" + chr(34) + l + chr(34) if l else "div"} class="dnui__chu"><small>{a}</small><b>{t}</b><span>{m}</span></{"a" if l else "div"}></li>'
                for i, ((a, t, m, l), x, h) in enumerate(zip(dinh, xs, hs)))
    return (f'<div class="dnui hien-dan"><svg class="dnui__nen" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'
            f'<defs><linearGradient id="dnui-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E8F7E"/><stop offset="1" stop-color="#0D221E" stop-opacity=".2"/></linearGradient></defs>'
            f'{sau}{truoc}<path class="dnui__suong" d="M0 88C20 82 34 92 52 86S84 80 100 86"/></svg>'
            f'<span class="dnui__mat-troi" style="left:{xs[-1]:.1f}%;bottom:{hs[-1]:.1f}%" aria-hidden="true"></span><ol>{o}</ol></div>')


def cua_tron(chu, trai, phai, phu=''):
    """Cửa tròn (nguyệt môn) ở giữa, chữ chủ đề trong cửa; hai bên hai cột: tiêu đề dọc + đoạn ngắn.
    trai, phai = (tiêu đề, đoạn văn)."""
    song = (''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="200"/>' for x in (26, 38, 50, 150, 162, 174))
            + ''.join(f'<line x1="0" y1="{y}" x2="50" y2="{y}"/><line x1="150" y1="{y}" x2="200" y2="{y}"/>' for y in range(30, 180, 16)))
    cua = (f'<div class="ct__cua"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><clipPath id="ct-c"><circle cx="100" cy="100" r="82"/></clipPath>'
           f'<linearGradient id="ct-tr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D4A40"/><stop offset="1" stop-color="#0B1817"/></linearGradient></defs>'
           f'<circle cx="100" cy="100" r="82" fill="url(#ct-tr)"/><g clip-path="url(#ct-c)">'
           f'<path class="ct__nui" d="M0 150C30 120 50 128 70 112S120 96 140 116 180 126 200 118V200H0Z"/>'
           f'<path class="ct__nui ct__nui--gan" d="M0 170C40 150 70 162 100 150S160 146 200 160V200H0Z"/>'
           f'<g class="ct__song">{song}</g><circle class="ct__trang" cx="138" cy="62" r="12"/></g>'
           f'<circle cx="100" cy="100" r="88" class="ct__vien"/><circle cx="100" cy="100" r="82" class="ct__vien ct__vien--trong"/></svg>'
           f'<div class="ct__chu"><b>{chu}</b>{f"<span>{phu}</span>" if phu else ""}</div></div>')
    cot = lambda t, d, lop: f'<div class="ct__cot ct__cot--{lop}"><h3>{t}</h3><p>{d}</p></div>'
    return f'<div class="ct hien-dan">{cot(*trai, "trai")}{cua}{cot(*phai, "phai")}</div>'


def binh_phong(tam, anh=None, goc='../'):
    """Bốn tấm thẻ màu (ma trận hành động). tam = [(id, khóa biểu tượng, tiêu đề, câu, [mục nhỏ], (chữ nút, link))].
    anh = {id: file trong assets/img/} thì thẻ có ảnh trên đầu, mờ dần vào nền màu (mẫu Thầy gửi 12/12/2026)."""
    o = []
    for i, (id_, ic, t, m, ds, (nut, link)) in enumerate(tam):
        a = (anh or {}).get(id_)
        dau = (f'<span class="bp__anh"><img src="{goc}assets/img/{a}" alt="" loading="lazy" width="576" height="300"></span>' if a
               else bt(ic, "bt bp__bt"))
        nut_a = f'<a class="bp__nut" href="{link}">{nut} →</a>'
        if a:
            muc = (f'<details class="bp__mo"><summary>{len(ds)} nội dung <b aria-hidden="true">→</b></summary><ul>{"".join(f"<li>{x}</li>" for x in ds)}</ul>{nut_a}</details>'
                   if ds else nut_a)
            o.append(f'<article class="bp__tam bp__tam--anh bp__tam--{i % 4}" id="{id_}">{dau}<div class="bp__chu"><h3>{t}</h3><i class="bp__vach" aria-hidden="true"></i><p>{m}</p>{muc}</div></article>')
            continue
        muc = (f'<details class="bp__mo"><summary>{len(ds)} nội dung</summary><ul>{"".join(f"<li>{x}</li>" for x in ds)}</ul></details>' if ds else '')
        o.append(f'<article class="bp__tam bp__tam--{i % 4}" id="{id_}">{dau}<h3>{t}</h3><p>{m}</p>{muc}{nut_a}</article>')
    lop = ' bp--anh' if anh else ''
    return f'<div class="bp{lop} hien-dan"><div class="bp__khung">{"".join(o)}</div><span class="bp__chan" aria-hidden="true"></span></div>'


def dai_lua(moc):
    """Dải lụa màu uốn lượn nối các mốc thời gian. moc = [(nhãn mốc, HTML nội dung)].
    Máy tính: dải dọc giữa, mốc so le trái phải. Điện thoại: dải bên trái, mốc bên phải."""
    def song(lech, bien):
        d = f'M{50 + lech} 0'
        for k in range(8):
            y = k * 125
            d += f' C{50 + lech + bien} {y + 40} {50 + lech - bien} {y + 85} {50 + lech} {y + 125}'
        return d
    lua = ''.join(f'<path class="dl__soi dl__soi--{i}" d="{song(l, b)}"/>' for i, (l, b) in enumerate([(-3, 22), (0, 30), (4, 18)]))
    o = ''.join(f'<li class="dl__moc hien-dan"><span class="dl__nut" aria-hidden="true"></span><div class="dl__chu"><b class="dl__nam">{n}</b>{nd}</div></li>' for n, nd in moc)
    return (f'<div class="dl"><svg class="dl__lua" viewBox="0 0 100 1000" preserveAspectRatio="none" aria-hidden="true">{lua}</svg>'
            f'<span class="dl__hoa dl__hoa--dau" aria-hidden="true">{bt("la", "bt")}</span><ol>{o}</ol>'
            f'<span class="dl__hoa dl__hoa--cuoi" aria-hidden="true">{bt("sen", "bt")}</span></div>')


def trang_ket(cau, phu='', ky='', them=''):
    """Trang kết: mặt trời, sóng núi mảnh, đàn chim, một câu lớn, dòng nhỏ, chữ ký."""
    chim = ''.join(f'<path d="M{x} {y}q{s * 4} -{s * 4} {s * 8} 0q{s * 4} -{s * 4} {s * 8} 0"/>' for x, y, s in [(250, 34, 1.3), (282, 24, 1.1), (306, 40, 1), (328, 30, .9), (350, 44, .8), (368, 36, .7)])
    return (f'<div class="tket hien-dan"><svg class="tket__canh" viewBox="0 0 400 120" aria-hidden="true">'
            f'<defs><radialGradient id="tket-g"><stop offset="0" stop-color="#F3D386"/><stop offset=".6" stop-color="#E1B65B" stop-opacity=".8"/><stop offset="1" stop-color="#E1B65B" stop-opacity="0"/></radialGradient></defs>'
            f'<circle class="tket__mat-troi" cx="96" cy="70" r="30"/>'
            f'<path class="tket__song" d="M0 86C60 66 110 92 170 78S290 60 400 80"/><path class="tket__song" d="M0 98C70 84 130 104 200 92S320 80 400 96"/>'
            f'<path class="tket__song tket__song--mo" d="M0 110C80 100 150 116 230 106S340 98 400 108"/><g class="tket__chim">{chim}</g></svg>'
            f'<p class="tket__cau">{cau}</p>{f'<p class="tket__phu">{phu}</p>' if phu else ''}{f'<p class="tket__ky">{ky}</p>' if ky else ''}{them}</div>')



# ===== TÓM GỌN CHỮ (Thầy 08/12/2026: "tôi không thích web mọi người đọc nhiều chữ") =====
# Phần văn đầy đủ của Thầy KHÔNG xóa: cất vào nút "Đọc toàn văn" (doc_them). Bên ngoài chỉ còn sơ đồ, biểu tượng, câu chốt.
def doc_them(noi_dung, nhan='Đọc toàn văn', lop=''):
    return (f'<details class="doc-them{" " + lop if lop else ""}"><summary><span>{nhan}</span></summary>'
            f'<div class="doc-them__than">{noi_dung}</div></details>')


def chip_luoi(ds, lop=''):
    """Lưới biểu tượng nhỏ: ds = [(khóa biểu tượng, chữ ngắn)]."""
    return f'<ul class="chip-luoi{" " + lop if lop else ""}">' + ''.join(f'<li>{bt(ic, "bt")}<span>{t}</span></li>' for ic, t in ds) + '</ul>'


def buoc_ngang(buoc, lop=''):
    """Dải bước nối nhau: buoc = [(tên bước, câu ngắn)]. Máy tính nằm ngang, điện thoại xếp dọc."""
    return f'<ol class="bn{" " + lop if lop else ""}">' + ''.join(
        f'<li><span class="bn__so">{i}</span><b>{t}</b>{f"<span>{m}</span>" if m else ""}</li>' for i, (t, m) in enumerate(buoc, 1)) + '</ol>'


# Cấu trúc V2 (Thầy duyệt 11/12/2026): trang giữ địa chỉ cũ nhưng thuộc nhánh khác trong menu → cha riêng cho breadcrumb.
CHA_RIENG = {
    'nhan-y-dao/triet-ly-nhan-y-dao/': 'hoc-vien/',  # Học viện › Nền tảng nghề
    **{f'nhan-y-dao/{_c}/': 'nhan-y-dao/triet-ly-nhan-y-dao/' for _c in ('nhan-dao', 'y-thuat', 'y-hanh', 'tu-duong', 'y-duc', 'nghien-cuu')},
    'nhan-y-dao/y-thuat/dong-ho-sinh-hoc-tang-phu/': 'nhan-y-dao/tri-thuc/',  # bài tri thức sức khỏe
    'nhan-y-dao/thai-doc/': 'nhan-y-dao/cham-soc-suc-khoe/',
    'khong-gian/chung-nhan/': 'khong-gian/hanh-trinh/', 'khong-gian/loi-cam-ket/': 'khong-gian/hanh-trinh/',
    'khong-gian/hoi-tho-tinh-thuc/': 'khong-gian/thong-diep-nhan-sinh/',
    'khong-gian/y-nghia-logo-thuc-tinh/': 'khong-gian/bieu-tuong-y-nghia/', 'khong-gian/giai-ma-duc-nghiem-tri/': 'khong-gian/bieu-tuong-y-nghia/',
    'dang-ky/': 'cong-dong/', 'dat-lich/': 'cham-soc/', 'cong-dong/bai': 'cong-viec/nhat-ky/',
}


def cha(d):
    """Trang cha theo địa chỉ mới: 'khong-gian/ve-nha/' → 'khong-gian/'; trang cấp một → '' (trang chủ)."""
    if d in CHA_RIENG:
        return CHA_RIENG[d]
    phan = [x for x in d.strip('/').split('/') if x]
    while phan:
        phan.pop()
        c = '/'.join(phan) + ('/' if phan else '')
        if c in TEN_DUONG:
            return c
    return ''


def chuoi_cha(d):
    """Danh sách (địa chỉ, tên) từ trang chủ tới trang hiện tại."""
    ds = [d]
    while ds[-1] != '':
        ds.append(cha(ds[-1]))
    return [(x, TEN_DUONG.get(x, '')) for x in reversed(ds)]


def vet(d):
    """Breadcrumb hiện trên trang + JSON-LD BreadcrumbList."""
    if d == '' or d == 'quan-tri/':
        return ''
    ds = chuoi_cha(d)
    the = ''.join((f'<li><a href="/{x}">{t}</a></li>' if i < len(ds) - 1 else f'<li aria-current="page">{t}</li>') for i, (x, t) in enumerate(ds))
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t, 'item': f'{WEB}/{x}'} for i, (x, t) in enumerate(ds)]}
    return (f'<nav class="vet" aria-label="Bạn đang ở"><div class="khung"><ol>{the}</ol></div></nav>'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


_BO_QUA = ('http:', 'https:', '//', 'mailto:', 'tel:', '#', 'data:', 'javascript:', '/', '{', '?')


def _doi_mot(v, ten):
    """Đổi một đường dẫn tương đối (tính theo vị trí file cũ) sang địa chỉ tuyệt đối theo DUONG."""
    v = v.strip()
    if not v or v.startswith(_BO_QUA):
        return v
    duoi = ''
    m = re.search(r'[?#]', v)
    if m:
        v, duoi = v[:m.start()], v[m.start():]
    tuyet = urllib.parse.urljoin('/' + ten, v)
    khoa = tuyet.lstrip('/')
    if khoa in DUONG:
        tuyet = '/' + DUONG[khoa]
    elif khoa in CHUYEN_THEM:
        tuyet = '/' + CHUYEN_THEM[khoa]
    return tuyet + duoi


def doi_link(html, ten):
    """Mọi href/src/action/srcset/url() tương đối trong trang → địa chỉ tuyệt đối mới."""
    html = re.sub(r'\b(href|src|action|data-am|data-link|poster)="([^"]*)"', lambda m: f'{m.group(1)}="{_doi_mot(m.group(2), ten)}"', html)
    html = re.sub(r'\bsrcset="([^"]*)"', lambda m: 'srcset="' + ', '.join(
        ' '.join([_doi_mot(x.strip().split(' ')[0], ten)] + x.strip().split(' ')[1:]) for x in m.group(1).split(',')) + '"', html)
    html = re.sub(r"url\(([^)#'\"]+)\)", lambda m: f'url({_doi_mot(m.group(1), ten)})', html)
    return html


def tieu_muc(so, nhan, tieu_de, phu='', lop='chu-lon', trai=False, sen=True):
    """Tiêu đề mục kiểu: 01 —— NHÃN / TIÊU ĐỀ LỚN / dòng nghiêng."""
    return (f'<header class="tieu-muc{" trai" if trai else ""} hien-dan">'
            f'<p class="so-muc"><b>{so}</b><i></i>{nhan}</p>'
            f'<h2 class="{lop}">{tieu_de}</h2>'
            + (f'<div class="hoa-sen-nho" aria-hidden="true">✿</div>' if sen else '')
            + (f'<p class="nghieng">{phu}</p>' if phu else '') + '</header>')


# ===== BA NÚT CUỐI BÀI (Thầy 12/12/2026): Yêu thích · Chia sẻ · Lưu để đọc lại, có đếm số người =====
# Một hàm chung cho mọi trang bài viết. JS: assets/tuong-tac.js; máy chủ: worker/tuong-tac.js (Durable Object TuongTac).
# Bài đã lưu xem ở Sổ tay thực hành (#bai-da-luu). Thêm vào khuôn bài mới: đặt {nut_tuong_tac()} ở cuối thân bài.
_TT_SVG = {
    'yeu': '<path d="M12 20.5s-7.5-4.6-9.3-9.4C1.4 7.6 3.6 4.5 6.9 4.5c2 0 3.5 1.1 5.1 3 1.6-1.9 3.1-3 5.1-3 3.3 0 5.5 3.1 4.2 6.6-1.8 4.8-9.3 9.4-9.3 9.4z"/>',
    'chia': '<circle cx="18" cy="5.5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="18.5" r="2.6"/><path d="m8.3 10.8 7.4-4M8.3 13.2l7.4 4"/>',
    'luu': '<path d="M6.5 3.5h11a1 1 0 0 1 1 1v16l-6.5-4.2-6.5 4.2v-16a1 1 0 0 1 1-1z"/>',
}


def _tt_svg(k):
    return f'<svg class="tt-nut__bt" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{_TT_SVG[k]}</svg>'


def nut_tuong_tac(dan='Bài viết có ích cho bạn?'):
    def nut(k, chu, them=''):
        return (f'<button type="button" class="tt-nut__o tt-nut__o--{k}" data-tt="{k}"{them}>{_tt_svg(k)}'
                f'<span>{chu}</span><b class="tt-nut__so" data-tt-so="{k}" hidden></b></button>')
    return f'''<aside class="tt-nut" data-tuong-tac aria-label="Yêu thích, chia sẻ, lưu bài">
  <p class="tt-nut__dan">{dan}</p>
  <div class="tt-nut__hang">
    {nut('yeu', 'Yêu thích', ' aria-pressed="false"')}
    <div class="tt-nut__chia-boc">
      {nut('chia', 'Chia sẻ', ' aria-expanded="false" aria-haspopup="true"').replace('<b class="tt-nut__so" data-tt-so="chia" hidden></b>', '')}
      <div class="tt-nut__bang" data-tt-bang hidden>
        <button type="button" data-chia="facebook">Facebook</button>
        <button type="button" data-chia="zalo">Zalo</button>
        <button type="button" data-chia="chep">Sao chép liên kết</button>
        <button type="button" data-chia="may" hidden>Ứng dụng khác…</button>
      </div>
    </div>
    {nut('luu', 'Lưu bài', ' aria-pressed="false"')}
  </div>
  <p class="tt-nut__bao" data-tt-bao role="status" aria-live="polite"></p>
  <p class="tt-nut__ghi">Con số là số người đã bấm Yêu thích hoặc Lưu bài. <a href="/thuc-hanh/so-tay/#bai-da-luu">Xem bài đã lưu →</a></p>
</aside>
<script src="/assets/tuong-tac.js" defer></script>'''


def schema_trang(ten, tieu_de, mo_ta, url):
    """JSON-LD cho máy tìm kiếm: trang Không gian/Tỉnh thức có WebPage (breadcrumb nằm trong vet())."""
    if ten not in TEN_SEO:
        return ''
    du_lieu = {'@context': 'https://schema.org', '@type': 'CollectionPage' if ten in ('tinh-thuc.html', 'tinh-thuc/thu-vien.html') else 'WebPage',
               '@id': url + '#trang', 'url': url, 'name': tieu_de, 'description': mo_ta, 'inLanguage': 'vi',
               'isPartOf': {'@type': 'WebSite', 'name': 'Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt', 'url': WEB + '/'},
               'about': ['Sức khỏe tỉnh thức', 'Chăm sóc sức khỏe chủ động', 'Sức khỏe tự nhiên']}
    return '<script type="application/ld+json">' + json.dumps(du_lieu, ensure_ascii=False) + '</script>'


def dien_alt(html):
    """Điền alt cho ảnh có mô tả trong ALT_ANH (chỉ thay alt đang để trống)."""
    return re.sub(r'(src="[^"]*assets/img/([^"/]+)"[^>]*?)alt=""', lambda m: m.group(1) + f'alt="{ALT_ANH[m.group(2)]}"' if m.group(2) in ALT_ANH else m.group(0), html)


TRANG_MENU = {h for h, _ in MENU} | {NUT_HANH_TRINH[0]}


def nut_ve_lai(ten, goc):
    """Nút "Trang chủ" ở góc trái đầu mọi trang trong."""
    if ten == 'index.html':
        return ''
    # Thầy 25/12/2026: trang nào cũng có nút về Trang chủ dễ thấy (về trang cha thì dùng đường dẫn đầu trang)
    return f'<a class="dau-ve" href="/" aria-label="Về trang chủ Thầy Nhơn">{_nt_ic("nha")}Trang chủ</a>'


# Nhịp Tre (Thầy duyệt 11/12/2026): hai chế độ thị giác. Night = không gian tĩnh tại; Ivory = không gian tri thức (đọc dài).
# Ivory: khu Sức khỏe, khu Học viện và các bài đọc dài ở Không gian / Thực hành. Còn lại Night. Đầu trang, chân trang luôn Night.
IVORY_KHU = ('y-dao.html', 'thuc-hanh.html')
IVORY_TRANG = {'hanh-trinh.html', 'giai-ma.html', 'y-nghia-logo.html', 'tinh-thuc/triet-ly.html', 'tinh-thuc/loi-cam-ket.html',
               'chung-nhan.html'}
IVORY_BO = {'dat-lich.html'}  # trang có công cụ riêng, giữ Night


def lop_body(ten):
    lop = ['pl-trang'] if ten.startswith('phap-lanh') and not ten.startswith('phap-lanh/84-asana') else ['pl-trang', 'hv-trang'] if ten == 'thuc-hanh.html' else []
    if ten == 'index.html':
        lop.append('trang-nha')
    lop.append('ivory' if ten not in IVORY_BO and (ten in IVORY_TRANG or khu_cua(ten) in IVORY_KHU) else 'night')
    return ' '.join(lop)


def khu_cua(ten):
    """Mục menu chính chứa trang này (để tô sáng)."""
    d = DUONG.get(ten, '')
    if d:  # Cấu trúc V2: theo chuỗi breadcrumb (trang giữ địa chỉ cũ vẫn tô đúng menu)
        goc_khu = chuoi_cha(d)[1][0] if len(chuoi_cha(d)) > 1 else ''
        for h, _ in MENU:
            if DUONG[h] == goc_khu:
                return h
    for h, _ in MENU:
        if d and d.startswith(DUONG[h]):
            return h
    if d in ('khong-gian/', ) or d.startswith('khong-gian/'):
        return 'tinh-thuc.html'
    return ''


KHONG_CHI_MUC = {'quan-tri.html', 'cong-dong/bai.html', 'tim-kiem.html'}  # V2 11/12/2026: phap-lanh/tim.html thành cổng "Hôm nay bạn cần gì?", vào sitemap
# Trang chờ hoàn thiện: không đưa vào sitemap, báo máy tìm kiếm chưa lập chỉ mục (Nhân Y Đạo, 04/12/2026)
CHO_HOAN_THIEN = {'y-dao/nhan-dao.html'}  # 5 chuyên mục kia đã có lời giới thiệu Thầy duyệt 04/12/2026
KHONG_CHI_MUC |= CHO_HOAN_THIEN


# ===== GỠ ẢNH CÓ MẶT THẦY (Thầy dặn 06/12/2026 tối: xóa tất cả hình Thầy Nhơn trên web, chỉ giữ 1 hình trong tranh Lời mở) =====
# Mọi chỗ còn trỏ tới ảnh chụp Thầy được đổi sang tranh/ảnh không mặt người khi xuất trang. File ảnh gốc vẫn giữ (không xóa dữ liệu).
# Bản scan bằng cấp, chứng nhận (có ảnh thẻ) là giấy tờ, chưa gỡ: chờ Thầy quyết.
ANH_THAY_DOI = {
    'chap-tay': 'phap-lanh/loi-tinh-thuc', 'cham-soc-vai': 'bia/nhan-y-dao', 'thien-ao-nau': 'hoc-vien/hv-sen',
    'bang-day': 'phap-lanh/loi-song-lanh', 'ban-tay': 'phap-lanh/loi-dinh-duong', 'nguyen-cau': 'phap-lanh/loi-cam-xuc',
    'lop-thuc-hanh': 'hoc-vien/hv-the-4', 'cham-soc-truc-tiep': 'phap-lanh/loi-the-luc', 'tinh-lang': 'hoc-vien/hv-sen',
    'nguyen-nguyen': 'hoc-vien/hv-sen', 'dang-tram': 'hoc-vien/hv-sen', 'chan-dung': 'bia-bo-de', 'nguyen-quy-nhon-duc-nghiem-tri': 'bia-bo-de'}
ALT_THAY_DOI = {
    'phap-lanh/loi-tinh-thuc': 'Chồng đá cuội cân bằng giữa đồng cỏ xanh dưới nắng sớm',
    'bia/nhan-y-dao': 'Tranh Nhân Y Đạo: cối đá thuốc nam, dược liệu, sách Y học cổ truyền và hoa sen lúc bình minh',
    'hoc-vien/hv-sen': 'Đóa sen trắng tỏa sáng dịu trên mặt hồ',
    'phap-lanh/loi-song-lanh': 'Cây cổ thụ xanh tươi giữa đồi cỏ dưới nắng sớm',
    'phap-lanh/loi-dinh-duong': 'Bát rau củ, hạt và trái cây tươi',
    'phap-lanh/loi-cam-xuc': 'Chiếc lá hình trái tim xanh trong nắng',
    'hoc-vien/hv-the-4': 'Cuốn sách mở bên đóa sen hồng',
    'phap-lanh/loi-the-luc': 'Hai bàn tay nâng chén trà ấm',
    'bia-bo-de': 'Cây bồ đề bên hồ sen, Đèn Minh Tâm trên đài sen, bàn đá có sách và ấm trà lúc bình minh'}
_RE_ANH_THAY = re.compile(r'assets/img/(' + '|'.join(sorted(ANH_THAY_DOI, key=len, reverse=True)) + r')(?:-\d+)?\.(jpg|webp)')


def an_anh_thay(html):
    def the_img(m):
        t = m.group(0)
        moi = _RE_ANH_THAY.search(t)
        if not moi:
            return t
        dich = ANH_THAY_DOI[moi.group(1)]
        t = _RE_ANH_THAY.sub(lambda k: f'assets/img/{ANH_THAY_DOI[k.group(1)]}.{k.group(2)}', t)
        return re.sub(r'alt="[^"]*"', f'alt="{ALT_THAY_DOI[dich]}"', t) if 'alt="' in t else t
    html = re.sub(r'<img\b[^>]*>', the_img, html)
    return _RE_ANH_THAY.sub(lambda k: f'assets/img/{ANH_THAY_DOI[k.group(1)]}.{k.group(2)}', html)


# Trang khóa học đào tạo (Học viện) GIỮ ảnh có mặt Thầy (Thầy chốt 08/12/2026: "các khoá học đào tạo phụng sự luôn giữ có khuôn mặt Thầy Nhơn").
GIU_ANH_THAY = {'thuc-hanh.html', 'yoga-tri-lieu-100h.html', 'xoa-bop-bam-huyet.html'}


def logo_theo_nen(html, ten):
    """Thầy 11/12/2026: trên nền tối dùng logo nền trong; trang nền trắng/ngà (Ivory) dùng logo có đĩa nền xanh đậm trong phần thân."""
    if 'ivory' not in lop_body(ten).split() or '<main>' not in html:
        return html
    dau, _, con = html.partition('<main>')
    than, _, cuoi = con.partition('</main>')
    than = re.sub(r'assets/(logo|dau)-nyd-(?=\d)', r'assets/\1-nyd-nen-', than)  # Thầy 23/12/2026: logo Nhân Y Đạo trên đĩa xanh đậm
    # khối nền tối nằm trong trang ngà (dải chương, tâm sơ đồ hs, bìa sách) giữ logo nền trong
    than = re.sub(r'(class="(?:chuong__hoa|hs__tam|bia-sach)"[^>]*>(?:(?!</(?:span|div)>).)*?(?:logo|dau)-nyd-)nen-', r'\1', than, flags=re.S)
    return dau + '<main>' + than + '</main>' + cuoi


def trang(*a, **k):
    html = logo_theo_nen(_trang(*a, **k), a[0])
    if '<!--TC_HOM_NAY-->' in html:  # widget Thực hành hôm nay (bài gợi ý lấy từ PE_BAI đã duyệt)
        html = html.replace('<!--TC_HOM_NAY-->', doi_link(tc_hom_nay(), a[0]))
    if '<!--TC_BAI-->' in html:  # khối bài thực hành đã duyệt (PE_BAI sinh sau trang chủ nên điền lúc xuất trang)
        html = html.replace('<!--TC_BAI-->', doi_link(tc_bai_noi_bat(), a[0]))
    if '<!--HT_NOI_BAT-->' in html:  # hành trình đã duyệt (trang trung tâm Thực hành)
        html = html.replace('<!--HT_NOI_BAT-->', doi_link(ht_noi_bat(), a[0]))
    if '<!--TIN_MOI-->' in html:
        html = html.replace('<!--TIN_MOI-->', doi_link(tin_moi(), a[0]))
    if DUONG.get(a[0], '').startswith(('hoc-vien/', 'dang-ky/')):  # trang của Học viện: logo Sức khỏe Tỉnh thức Việt (Thầy chốt 31/12/2026)
        i, j = html.find('<main'), html.find('</main>')
        html = html[:i] + re.sub(r'(assets/)dau-nyd-(?:nen-)?96\.png', r'\1logo-sktt-dia-192.webp', html[i:j]) + html[j:]
    if a[0] in SKN or a[0] in SKN_CON:  # trang sự kiện: phông tải sau, chữ hiện ngay (đích Lighthouse 90 trong đặc tả 30/12/2026)
        html = re.sub(r'<link rel="stylesheet" (href="(?:https://fonts\.googleapis\.com/css2|/assets/font/noto-serif\.css)[^"]*")>', '<link rel="stylesheet" \\1 media="print" onload="this.media=&quot;all&quot;">', html)
    if a[0] in SKN or a[0] in SKN_CON:  # Thầy 31/12/2026: trang sự kiện không dùng chữ "miễn phí", kể cả ở chân trang
        html = re.sub(r'(<a [^>]*>[^<]*?) miễn phí', r'\1', html)
    html = html.replace('<!--SKN-->', doi_link(skn_the_trang_chu(), a[0]) if '<!--SKN-->' in html else '')
    if a[0] == 'index.html':  # trang chủ có phần kết nối riêng (vuon__cuoi); tên web nằm trong trang, nhạc và liên hệ vào menu
        html = re.sub(r'<a class="thuonghieu".*?</a>', '', html, flags=re.S)
        html = html.replace('</li></ul>\n      <a class="nut-tron nut-tien"', '</li>' + doi_link(VN_MENU_THEM, a[0]) + '</ul>\n      <a class="nut-tron nut-tien"')
        html = re.sub(r'<footer class="chan2">.*?</footer>\s*<div class="noi".*?</div>', '', html, flags=re.S)
        if 'data-mo-tho' not in html:  # không có nút nào mở hộp thở thì khỏi tải ảnh bìa video
            html = re.sub(r'<div class="hop" id="hop-tho".*?(?=<script|<footer)', '', html, flags=re.S)
    if a[0] in SKN:  # tấm thiệp một màn hình: chân trang nằm ở các trang chi tiết
        html = re.sub(r'<footer class="chan2">.*?</footer>\s*<div class="noi".*?</div>', '', html, flags=re.S)
    html = an_nhan_noi_bo(html, a[0])
    return html if a[0] in GIU_ANH_THAY else an_anh_thay(html)


# Lệnh tinh giản 13/12/2026: không hiện trạng thái nội bộ cho khách. Nhãn "Đang biên soạn" (nhan-bs) bị gỡ khi xuất trang
# (trừ trang quản trị); thẻ chờ (th-the--cho, pl-o-trong) ẩn bằng CSS. Nội dung trong build.py vẫn giữ nguyên.
_NHAN_NOI_BO = re.compile(r'<span class="nhan-bs">[^<]*Đang biên soạn[^<]*</span>|<span class="nnsn-cd__bai"><em>Đang biên soạn</em></span>')


_CHU_DE_CHO = re.compile(r'<li class="kgh-cd--cho"><span>[^<]*</span><em>Đang biên soạn</em></li>')
_CHU_DE_RONG = re.compile(r'(?:<h2 class="hien-dan">Các chủ đề</h2>\s*)?<ol class="kgh-cd"></ol>')


def an_nhan_noi_bo(html, ten):
    # Thầy 17/12/2026: chủ đề chưa có bài thì gỡ hẳn khỏi trang (trước chỉ ẩn bằng CSS); danh sách rỗng thì bỏ cả tiêu đề
    if ten.startswith('quan-tri'):
        return html
    html = _CHU_DE_RONG.sub('', _CHU_DE_CHO.sub('', html))
    return _NHAN_NOI_BO.sub('', html)


def _trang(ten, tieu_de, mo_ta, than, goc=''):
    d = DUONG[ten]
    url = f"{WEB}/{d}"
    than = dien_alt(than)
    khu = khu_cua(ten)
    menu = ''.join(f'<li><a href="{goc}{h}"{" aria-current=page" if h == khu else ""}>{t}</a></li>' for h, t in MENU)  # Thầy 11/12/2026: bỏ dòng chữ nhỏ dưới tên menu (MENU_PHU để dành)
    kham_pha = ''.join(f'<li><a href="{goc}{h}">{t} <i>↗</i></a></li>' for h, t in KHAM_PHA)
    return doi_link(f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{gon_tieu_de(tieu_de)}</title>
<meta name="description" content="{mo_ta}">
{'<meta name="robots" content="noindex, nofollow">' if ten in ('quan-tri.html', 'tim-kiem.html') or ten in CHO_HOAN_THIEN or ten in NOINDEX_THEM else ''}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'website' if ten == 'index.html' else 'article'}">
<meta property="og:site_name" content="{TEN_WEB}">
<meta property="og:locale" content="vi_VN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{tieu_de}">
<meta property="og:description" content="{mo_ta}">
<meta property="og:image" content="{WEB}/assets/img/{ANH_OG.get(ten, 'og-thay-nhon.jpg')}">
{'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if ten != 'cong-dong/bai.html' and ANH_OG.get(ten, 'og/').startswith('og/') else ''}
<meta name="twitter:card" content="summary_large_image">
{schema_trang(ten, tieu_de, mo_ta, url)}{ld_nhan_dien() if ten in ('index.html', 'dat-lich.html', 'cham-soc.html') else ''}
<meta name="theme-color" content="#0F3D1F">
<link rel="icon" href="{goc}assets/favicon.png?v=nyd2">
<link rel="apple-touch-icon" href="{goc}assets/apple-touch-icon.png?v=nyd2">
<meta name="apple-mobile-web-app-title" content="{TEN_WEB}">
<meta name="application-name" content="{TEN_WEB}">
<link rel="manifest" href="/manifest.webmanifest">
{FONTS}
<link rel="stylesheet" href="{goc}assets/style.css">{LN_CSS if ten in LN_TEN else ''}{AS_CSS if ten.startswith('phap-lanh/84-asana') or ten == 'quan-tri.html' else ''}
</head>
<body class="{lop_body(ten)}">
<header class="dau{'' if ten == 'index.html' else ' luon-nen'}">
  <div class="khung">
    {nut_ve_lai(ten, goc) or f'''<a class="thuonghieu" href="{goc}index.html" aria-label="{TEN_WEB}, về trang chủ">
      <img src="{goc}assets/logo-nyd-160.png" alt="" width="64" height="64">
      <span><b>{TEN_WEB}</b></span>
    </a>'''}
    <nav aria-label="Menu chính" class="phai">
      <ul class="menu">{menu}<li class="menu__phu"><a href="{goc}tim-kiem.html">Tìm kiếm</a></li><li class="menu__dn"><a href="{goc}{NUT_HANH_TRINH[0]}">{NUT_HANH_TRINH[1]}</a></li></ul>
      <a class="nut-tron nut-tien" href="{goc}tim-kiem.html" aria-label="Tìm kiếm" title="Tìm kiếm"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></a>
      <a class="nut-cong-dong nut-hanh-trinh" href="{goc}{NUT_HANH_TRINH[0]}"{' aria-current="page"' if ten == NUT_HANH_TRINH[0] else ''}>{NUT_HANH_TRINH[1]}</a>
      <button class="nut-tron nut-am" type="button" aria-pressed="false" aria-label="Bật âm thanh nền" data-am="{goc}assets/am-thanh/nen.mp3">{KHOA_SOL}</button>
      <button class="nut-tron nut-menu" aria-label="Mở menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </nav>
  </div>
</header>
<main>
{vet(d)}
{than}
{truc_di(ten)}
</main>
<footer class="chan2">
  <div class="khung">
    <p class="chan2__cau">Người đồng hành chăm sóc sức khỏe tự nhiên.</p>
    <div class="chan2__luoi">
      <div class="chan2__ten">
        <picture class="chan2__an"><source srcset="{goc}assets/an-trien-120.webp 1x, {goc}assets/an-trien-240.webp 2x" type="image/webp"><img src="{goc}assets/an-trien-120.png" srcset="{goc}assets/an-trien-240.png 2x" alt="Ấn triện 德嚴智 Đức Nghiêm Trí" width="62" height="120" loading="lazy"></picture>
        <div class="chan2__chu"><b>Nguyễn Quý Nhơn</b>
        <small>Pháp danh Đức Nghiêm Trí · Y sĩ Y học cổ truyền</small></div>
      </div>
      <div>
        <h4>Liên hệ</h4>
        <dl>
          <dt>Địa chỉ</dt><dd>5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi · <a href="{LINK_GOOGLE_MAPS or goc + 'dat-lich.html'}"{' target="_blank" rel="noopener"' if LINK_GOOGLE_MAPS else ''}>Xem bản đồ <i>↗</i></a></dd>
          <dt>Điện thoại</dt><dd><a href="tel:0915472315">0915.472.315</a></dd>
          <dt>Email</dt><dd><a href="mailto:ducnghiemtri@gmail.com">ducnghiemtri@gmail.com</a></dd>{mxh_bieu_tuong()}
        </dl>
      </div>
      <div>
        <h4>Khám phá</h4>
        <ul>{kham_pha}</ul>
      </div>
    </div>
    <!-- Lệnh tinh giản 13/12/2026: bỏ bộ đếm lượt truy cập khỏi chân trang (máy chủ LuotXem và số liệu vẫn giữ) -->
    <p class="chan2__cuoi"><a class="chan2__qt" href="{goc}quan-tri.html" rel="nofollow" aria-label="Quản trị">©</a> <span data-nam></span> Nguyễn Quý Nhơn · Giấy phép hành nghề YHCT số {GPHN}</p>
    <p class="chan2__cuoi">Sức khỏe Tỉnh thức Việt, ngôi nhà chung tôi đang xây, sắp ra mắt.</p>
    <p class="chan2__cuoi">Nội dung trên trang mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa. · <a href="{goc}quyen-rieng-tu.html">Quyền riêng tư</a></p>
  </div>
</footer>
<div class="noi" aria-label="Liên hệ nhanh">
  <button class="noi__mo" type="button" aria-expanded="false" aria-label="Liên hệ: Zalo hoặc gọi điện">Liên hệ</button>
  <a class="zalo" href="{ZALO}" target="_blank" rel="noopener" aria-label="Nhắn Zalo">Zalo</a>
  <a class="goi" href="tel:0915472315" aria-label="Gọi 0915.472.315"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg></a>
</div>
<div class="hop" id="hop-tho" role="dialog" aria-modal="true" aria-label="Thở cùng tôi một phút">
  <button class="dong">Đóng ✕</button>
  <div class="tho tho--video">
    <p class="nho">MỘT PHÚT TRỞ VỀ</p>
    <!-- Thầy 14/12/2026: bỏ hoa sáng, thay bằng video thở 1 phút theo kiểu video mẫu Thầy gửi (khuôn anh-goc/video/tao_video_tho.py, đổi số giây bằng --nhip) -->
    <video class="hop__video" src="{goc}assets/video/tho-1-phut.mp4" poster="{goc}assets/video/tho-1-phut.jpg" controls playsinline preload="none" aria-label="Video thở tĩnh tâm 1 phút: hít vào 4 giây, giữ nhẹ 2 giây, thở ra 6 giây, 5 nhịp"></video>
    <a class="hop__tiep" href="{goc}tinh-thuc/den-minh-tam.html#tu-soi-tam" data-tiep-soi hidden>Tiếp tục: Tự soi tâm →</a>
    {HOP_THO_MO_TA}
  </div>
</div>
{''  # Lệnh tinh giản 13/12/2026: bỏ bảng tin tự bật (BANG_TIN để dành, không dùng)
}
<p class="loi-nhan" role="status" aria-live="polite"></p>
<script src="{goc}assets/main.js"></script>
</body>
</html>
''', ten)


# Mô tả hộp "1 phút tĩnh tâm" (Thầy 14/12/2026: viết mô tả theo kiểu phần chú thích một reel Facebook Thầy gửi).
# Thẻ gọn: một câu dẫn, bấm mở mới thấy cách thở, lúc nên thở và lưu ý an toàn.
HOP_THO_MO_TA = '''<details class="hop__mo-ta">
      <summary>Về một phút này</summary>
      <p>Một phút để dừng lại, trở về với hơi thở và thân mình. Năm nhịp thở chậm: hít vào 4 giây, giữ nhẹ 2 giây, thở ra 6 giây. Hơi thở ra dài hơn hơi hít vào, nhiều người thấy thân dịu xuống và tâm lắng lại.</p>
      <p class="hop__mo-ta-nhan">Cách thở</p>
      <ol>
        <li>Ngồi thẳng lưng, thả lỏng vai, có thể đặt một tay lên bụng.</li>
        <li>Hít vào nhẹ bằng mũi khi mặt trời đầy dần ánh vàng.</li>
        <li>Giữ nhẹ 2 giây khi mặt trời đã đầy, thân thả lỏng.</li>
        <li>Thở ra chậm, dài khi ánh vàng cạn dần.</li>
        <li>Hết năm nhịp, ngồi yên vài giây, nhận biết thân mình lúc này.</li>
      </ol>
      <p class="hop__mo-ta-nhan">Lúc nên thở</p>
      <p>Sáng vừa thức dậy, giữa giờ làm việc, trước khi ngủ, hoặc lúc thấy lòng mình căng lên.</p>
      <p class="hop__mo-ta-nhan">Lưu ý</p>
      <p>Thở nhẹ nhàng, không gắng sức. Hai giây giữ chỉ là khoảng lặng nhẹ, không nén hơi; ai thấy khó chịu, đang mang thai hoặc có bệnh tim, huyết áp thì bỏ phần giữ, chỉ hít vào rồi thở ra. Nếu chóng mặt, hãy dừng lại và thở bình thường. Bài thở hỗ trợ thư giãn, không thay thế chẩn đoán và điều trị y khoa.</p>
      <p class="hop__mo-ta-ket">Một phút nhỏ thôi. Đều đặn mỗi ngày, mình sẽ quen dần với việc quay về.<br><span>Nguyễn Quý Nhơn</span></p>
    </details>'''


# Vòng thở "hoa hướng dương" (Thầy chọn phương án 3+1+4, 06/12/2026): hít vào cánh hoa xòe nở, thở ra khép lại;
# nhịp có easing + khẽ lơ lửng cuối hơi hít; mỗi lần thở ra có vòng sóng lan như mặt hồ. JS đặt biến --p (0 khép … 1 nở) trên .vong-tho.
def _hoa_tho():
    import math
    canh = 'M100 77 C86 64 85 42 100 21 C115 42 114 64 100 77 Z'
    ngoai = ''.join(f'<path class="canh" d="{canh}" style="--a:{i * 22.5}deg"/>' for i in range(16))
    trong = ''.join(f'<path class="canh canh--trong" d="{canh}" style="--a:{i * 22.5 + 11.25}deg"/>' for i in range(16))
    hat = ''.join(f'<circle cx="{100 + 2.6 * math.sqrt(k) * math.cos(k * 2.39996):.1f}" cy="{100 + 2.6 * math.sqrt(k) * math.sin(k * 2.39996):.1f}" r="1.25"/>' for k in range(1, 100))
    return ('<svg class="hoa-tho" viewBox="0 0 200 200" aria-hidden="true"><defs>'
            '<linearGradient id="htCanh" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#D9921E"/><stop offset=".55" stop-color="#F6C443"/><stop offset="1" stop-color="#FFE9A6"/></linearGradient>'
            '<linearGradient id="htCanh2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#B8740F"/><stop offset="1" stop-color="#F2B731"/></linearGradient>'
            '<radialGradient id="htNhuy" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#8A5523"/><stop offset=".7" stop-color="#4E2C10"/><stop offset="1" stop-color="#2E190A"/></radialGradient></defs>'
            f'<g class="hoa-tho__ngoai">{ngoai}</g><g class="hoa-tho__trong">{trong}</g>'
            f'<circle cx="100" cy="100" r="27" fill="url(#htNhuy)"/><g class="hoa-tho__hat">{hat}</g></svg>')


VONG_THO_HOA = ('<div class="vong-tho" style="--p:.12"><span class="vien-ngoai"></span><span class="hao-quang"></span>'
                '<span class="song"></span><span class="song song--2"></span>' + _hoa_tho() + '<span class="anh-sang"></span>' + '</div>')


def vong_tho():
    return '''<div class="tho" data-vong-tho>
  ''' + VONG_THO_HOA + '''
  <p class="loi-tho">Ngồi thẳng, thả lỏng vai.</p>
  <p class="dem">Hít vào 4 giây, thở ra 6 giây. Sáu nhịp là một phút.</p>
  <button class="nut" data-bat-dau>Bắt đầu thở</button>
</div>'''


def khung_le(noi_dung, lop=''):
    return f'<div class="khung-le {lop}"><span class="goc tt"></span><span class="goc tp"></span><span class="goc dt"></span><span class="goc dp"></span>{noi_dung}</div>'


# ---------------- Logo lớn ở màn đầu (vòng hơi thở, 5 cánh sen, mặt trời Thức) ----------------
# Logo "Hơi thở tỉnh thức" cho đèn trang chủ: dùng chung dữ liệu với logo/tao_logo.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'logo'))
from tao_logo import CANH as CANH_SEN, CHU as CHU_DUOC_SU, VONG as VONG_LOGO
_sys.path.pop(0)
MARK_LON = ('<svg class="dau-sen" viewBox="0 0 120 120" aria-hidden="true"><defs>'
    '<radialGradient id="vangMT" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF1C1"/><stop offset=".55" stop-color="#E1B65B"/><stop offset="1" stop-color="#9A6F22"/></radialGradient>'
    + ''.join(f'<linearGradient id="hs{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{d}"/><stop offset="1" stop-color="{s}"/></linearGradient>' for k, (_, _, s, d) in enumerate(CANH_SEN))
    + '</defs>'
    f'<path id="hsVong" d="{VONG_LOGO}" fill="none" stroke="#F4EDDF" stroke-opacity=".9" stroke-width="10" stroke-linecap="round"/>'
    '<text font-family="Georgia, serif" font-size="4.6" font-weight="600" fill="#A8946A" letter-spacing=".2">'
    f'<textPath href="#hsVong" startOffset="6" textLength="278" lengthAdjust="spacing" dominant-baseline="central">{CHU_DUOC_SU}</textPath></text>'
    '<circle class="tien-do" cx="60" cy="39" r="14" fill="none" stroke="#F3D386" stroke-width="1.2" stroke-dasharray="87.97" stroke-dashoffset="87.97" transform="rotate(-90 60 39)"/>'
    '<circle class="mat-troi" cx="60" cy="39" r="9.5" fill="url(#vangMT)"/><g class="sen">'
    + ''.join(f'<path d="{d}" fill="url(#hs{k})"' + (' stroke="#A79C80" stroke-width=".6"' if ten == 'Kim' else '') + f'><title>{ten}</title></path>' for k, (d, ten, _, _) in enumerate(CANH_SEN))
    + '</g></svg>')

# ================= VỀ NHÀ: 8 cánh cổng quay về ngôi nhà thân xác này =================
# Nội dung 8 con đường: nguyên văn lời Thầy viết (02/12/2026). (số, tên Phạn, nhãn, nội dung, [các điều nhỏ])
CONG = [
    ('Yama', 'Nguyên tắc đạo đức ứng xử với bên ngoài',
     'Gồm 5 điều kiềm chế: Ahimsa (không bạo lực), Satya (trung thực), Asteya (không trộm cắp), Brahmacharya (tiết chế năng lượng/tình dục) và Aparigraha (không tham lam, chiếm hữu).',
     [('Ahimsa', 'không bạo lực'), ('Satya', 'trung thực'), ('Asteya', 'không trộm cắp'), ('Brahmacharya', 'tiết chế năng lượng/tình dục'), ('Aparigraha', 'không tham lam, chiếm hữu')]),
    ('Niyama', 'Kỷ luật và rèn luyện nội tâm cá nhân',
     'Gồm 5 điều cần thực hành: Saucha (thanh tịnh thân tâm), Santosha (bằng lòng, hài lòng), Tapas (kỷ luật, kiên trì), Svadhyaya (tự học, chiêm nghiệm bản thân) và Ishvara Pranidhana (buông bỏ, phó thác cho Đấng Tối Cao/nguồn năng lượng lớn).',
     [('Saucha', 'thanh tịnh thân tâm'), ('Santosha', 'bằng lòng, hài lòng'), ('Tapas', 'kỷ luật, kiên trì'), ('Svadhyaya', 'tự học, chiêm nghiệm bản thân'), ('Ishvara Pranidhana', 'buông bỏ, phó thác cho Đấng Tối Cao/nguồn năng lượng lớn')]),
    ('Asana', 'Tư thế thể chất',
     'Các tư thế yoga giúp cơ thể dẻo dai, khỏe mạnh và đủ vững vàng để ngồi thiền lâu mà không bị phân tâm.', []),
    ('Pranayama', 'Điều hòa hơi thở và sinh khí',
     'Kiểm soát nhịp thở để điều phối dòng năng lượng sống (prana) và làm dịu hệ thần kinh.', []),
    ('Pratyahara', 'Thu nhiếp giác quan',
     'Rút tâm trí khỏi các kích thích bên ngoài (âm thanh, hình ảnh, cảm xúc bề mặt) để hướng vào bên trong.', []),
    ('Dharana', 'Sự tập trung',
     'Giữ tâm trí tập trung vào một đối tượng duy nhất (như hơi thở, một điểm sáng hoặc câu thần chú).', []),
    ('Dhyana', 'Thiền định',
     'Trạng thái tập trung liên tục, trôi chảy tự nhiên và sâu sắc mà không cần gắng sức.', []),
    ('Samadhi', 'Nhập định / Hợp nhất',
     'Trạng thái tỉnh thức tối cao, vượt qua cái tôi tách biệt để hòa làm một với đối tượng thiền định và bản thể cốt lõi.', []),
]
# Tóm lược 8 cánh cổng: nguyên văn lời Thầy (02/12/2026, bản mới). Hiện trên ảnh Về nhà và đầu mỗi thẻ cổng.
TOM_TAT = [
    ('Đạo đức phổ quát', 'Nguyên tắc ứng xử với thế giới và người khác (như bất bạo động, trung thực, không trộm cắp, tiết chế, không tham lam).'),
    ('Kỷ luật cá nhân', 'Cách rèn luyện và chăm sóc bản thân từ bên trong (như thanh lọc, hài lòng, tinh tấn, tự học hỏi, buông bỏ/gửi gắm niềm tin).'),
    ('Tư thế', 'Các tư thế vận động giúp cơ thể khỏe mạnh, dẻo dai và ổn định để ngồi thiền lâu.'),
    ('Điều hòa hơi thở', 'Kiểm soát nhịp thở và nguồn năng lượng sống (prana) để làm dịu hệ thần kinh.'),
    ('Thu hồi giác quan', 'Tạm tách tâm trí khỏi sự chi phối của các kích thích bên ngoài (như tiếng ồn, màn hình) để hướng vào trong.'),
    ('Tập trung', 'Giữ sự chú ý bền bỉ vào một đối tượng duy nhất (như hơi thở, điểm sáng hoặc một ý niệm).'),
    ('Thiền định', 'Trạng thái tập trung sâu, liên tục và nhẹ nhàng, khi dòng suy nghĩ lắng dịu.'),
    ('Hợp nhất / Giác ngộ', 'Trạng thái an nhiên trọn vẹn, hòa hợp sâu sắc với bản thể và vạn vật.'),
]
# Phần "Tìm hiểu sâu hơn" của từng cổng: nguyên văn lời Thầy (02/12/2026, 13:42). Số cổng → (dòng phụ, Ý nghĩa, Con đường quay vào trong).
# Cổng 1, 2 chưa có bản này nên vẫn dùng lời giải thích cũ trong CONG.
SAU = {
    3: ('Sự vững vàng và an tĩnh của thân thể',
        'Asana là các tư thế vận động giúp cơ thể khỏe mạnh, dẻo dai và ổn định.',
        'Mục đích cao nhất của Asana không phải là thực hiện các tư thế uốn dẻo phức tạp, mà là tạo ra sự vững chãi và thoải mái cho khung xương – cơ bắp. Khi thân thể giải phóng được các đau mỏi và căng cứng, nó sẽ “yên lặng” hoàn toàn, không còn làm tâm trí bị xao nhãng khi ngồi thiền tĩnh lặng.'),
    4: ('Kiểm soát và mở rộng nguồn năng lượng sống',
        'Prana là năng lượng sống vi tế; Ayama là sự mở rộng và kiểm soát.',
        'Hơi thở là chiếc cầu nối kỳ diệu giữa thân thể vật lý và tâm trí. Việc điều hòa nhịp thở chậm, sâu và đều giúp làm dịu hệ thần kinh tự chủ, làm lắng dịu các biến động cảm xúc và tích tụ năng lượng vi tế để chuẩn bị bước vào các tầng thiền sâu.'),
    5: ('Rút nhận thức khỏi sự chi phối bên ngoài',
        'Là khả năng chủ động tạm tách các giác quan (thị giác, thính giác, xúc giác...) khỏi các kích thích ngoại cảnh.',
        'Giống như con rùa rút đầu và bốn chân vào trong mai để bảo vệ mình, Pratyahara giúp bạn ngưng phản ứng với tiếng ồn, ánh sáng hay các màn hình thiết bị. Tâm trí lúc này đóng lại các “cánh cửa” hướng ra bên ngoài để bắt đầu quay ống kính nhận thức vào không gian nội tâm.'),
    6: ('Neo giữ tâm trí vào một điểm duy nhất',
        'Rèn luyện tâm trí hội tụ, giữ sự chú ý bền bỉ vào một đối tượng cố định (như điểm giữa hai lông mày, nhịp phồng xẹp của bụng hoặc ngọn nến).',
        'Tâm trí con người vốn bị phân tán bởi hàng ngàn suy nghĩ hỗn loạn. Dharana giống như việc gom các tia sáng rải rác thành một chùm laser tập trung, dập tắt các xao nhãng và tạo nên nếp gấp định tâm sâu sắc.'),
    7: ('Dòng chảy nhận thức liên tục và nhẹ nhàng',
        'Trạng thái thiền định sâu khi sự tập trung (Dharana) duy trì liên tục, mượt mà mà không còn cần nỗ lực gượng ép.',
        'Nếu Dharana là việc nhỏ từng giọt nước vào ly, thì Dhyana là dòng dầu rót liền mạch không đứt đoạn. Lúc này, các luồng suy nghĩ hoàn toàn lắng dịu, tâm trí trở nên trong trẻo như mặt hồ tĩnh lặng, phản chiếu rõ nét tiềm năng nội tại của bản thân.'),
    8: ('Trạng thái an nhiên trọn vẹn',
        'Đỉnh cao của hành trình Yoga — trạng thái nhận thức thuần khiết, nơi ranh giới giữa “người quan sát” và “đối tượng quan sát” hoàn toàn tan biến.',
        'Đây là điểm quay về trọn vẹn nhất. Người thực hành thoát khỏi mọi dằn xé của cái tôi (Ego), trải nghiệm sự an nhiên, tự do tuyệt đối và cảm nhận sự hòa hợp sâu sắc với bản thể và vạn vật.'),
}

# Ảnh Về nhà do Thầy gửi (02/12/2026) và tâm 8 vòng tròn trên ảnh, tính theo % (ảnh 1448×1086).
ANH_VE_NHA = 'assets/img/ve-nha-tam-canh-cong.jpg'
ANH_VE_NHA_NHO = 'assets/img/ve-nha-tam-canh-cong-900.jpg'
VI_TRI_ANH = [(237, 577), (302, 480), (366, 395), (440, 327), (522, 262), (617, 210), (707, 157), (812, 95)]

# Tranh "Con đường Tỉnh thức Yogi · 8 Nhánh Yoga" (Thầy gửi 06/12/2026, ảnh 1199×1312), thay ảnh Về nhà cũ ở trang Về nhà và trang chủ mục 02.
# YOGI_MO: dòng mô tả ngắn in trên tranh. YOGI_TRON: tâm vòng tròn từng cổng trên con đường (x, y, bán kính, pixel).
YOGI_MO = ['Nền tảng của đời sống hài hòa, thiện lành và tôn trọng sự sống.', 'Nuôi dưỡng những thói quen tốt, thanh lọc và phát triển bản thân.',
           'Rèn luyện thân thể linh hoạt, khỏe mạnh và ổn định.', 'Làm chủ hơi thở, cân bằng thân – tâm – khí.',
           'Biết hướng nội, giảm lệ thuộc vào tác động bên ngoài.', 'Giữ tâm vào một điểm, rèn luyện sự vững chãi.',
           'Duy trì sự chú tâm sâu, nuôi dưỡng tâm an định.', 'Trải nghiệm sự hợp nhất, an lạc và tự do nội tâm.']
YOGI_TRON = [(387, 945, 50), (493, 864, 44), (405, 777, 44), (302, 705, 42), (365, 637, 41), (420, 573, 39), (477, 517, 37), (535, 447, 52)]


def yogi_vung(goc_link='#cong-'):
    """Ô bấm trên tranh Yogi: 8 hàng chữ bên phải + 8 vòng tròn trên con đường."""
    v = []
    for i in range(8):
        yc = 968 - i * 80.2
        nhan = f'Cánh cổng {i+1}: {TOM_TAT[i][0]} ({CONG[i][0]})'
        v.append((f'{goc_link}{i+1}', nhan, 54.2, round((yc - 36) / 1312 * 100, 2), 43.4, round(72 / 1312 * 100, 2)))
        x, y, r = YOGI_TRON[i]
        v.append((f'{goc_link}{i+1}', nhan, round((x - r) / 1199 * 100, 2), round((y - r) / 1312 * 100, 2), round(2 * r / 1199 * 100, 2), round(2 * r / 1312 * 100, 2)))
    return v


def yogi_ds(goc_link='#cong-'):
    """Danh sách 8 cổng viết bằng HTML cho điện thoại (dưới phần đầu tranh)."""
    return ('<p class="bia-tranh__nhan">Giác ngộ tự thân · Mỗi cánh cổng là con đường quay về ngôi nhà tỉnh thức</p><ol class="yogi-ds">'
            + ''.join(f'<li><a href="{goc_link}{i+1}"><img src="assets/img/cong/cong-{i+1}.webp" alt="" width="56" height="56" loading="lazy"><span><small>{i+1:02d}</small><b>{TOM_TAT[i][0]} <i>({CONG[i][0]})</i></b><em>{YOGI_MO[i]}</em></span></a></li>' for i in range(8))
            + '</ol><p class="yogi-ba"><span>Thân khỏe</span><span>Tâm an</span><span>Trí sáng</span></p>')

def yogi_vong(goc_link='#cong-'):
    """Sơ đồ vòng 8 nhánh Yoga đặt ngay dưới tranh: biểu tượng cắt từ chính tranh, chạm để xem ý nghĩa."""
    return ('<p class="bia-tranh__nhan">Giác ngộ tự thân · Mỗi cánh cổng là con đường quay về ngôi nhà tỉnh thức</p>'
            + so_do_vong('Giác ngộ tự thân', [(f'{goc_link}{i+1}', f'img:assets/img/cong/cong-{i+1}.webp', f'{i+1} · {TEN_NGAN[i]}', f'{TOM_TAT[i][0]} ({CONG[i][0]}): {YOGI_MO[i]}') for i in range(8)],
                         'so-do--tam', nhan='Chạm một cánh cổng để xem')
            + '<p class="yogi-ba"><span>Thân khỏe</span><span>Tâm an</span><span>Trí sáng</span></p>')


YOGI_ALT = 'Tranh Con đường Tỉnh thức Yogi, 8 nhánh Yoga, Giác ngộ tự thân: người ngồi thiền quay lưng trước con đường đá uốn lên núi lúc bình minh, tám vòng sáng từ Đạo đức phổ quát (Yama) đến Hợp nhất, Giác ngộ (Samadhi); dưới cùng là Thân khỏe, Tâm an, Trí sáng'

# Vị trí 8 cổng trên mặt đảo (x, z từ -1 đến 1; z dương là phía trước). Con đường đi vòng từ góc trước về gốc cây.
VI_TRI_DAO = [(0.78, 0.80), (0.30, 0.84), (-0.18, 0.80), (-0.62, 0.66), (-0.82, 0.24), (-0.78, -0.22), (-0.50, -0.02), (-0.18, 0.12)]


# ---------------- Màn đầu · Không gian: cây đại thụ bên hồ, 8 cánh cổng Yoga về ngôi nhà chính mình ----------------
# (tên Phạn, tên Việt, một dòng giải thích) — xếp từ gốc (1) lên ngọn (8)
TEN_NGAN = ['Giới', 'Luật', 'Tư thế', 'Hơi thở', 'Thu nhiếp', 'Tập trung', 'Thiền định', 'Hợp nhất']
TAM_CHI = [(p, TEN_NGAN[i], f'{n}. {nd}') for i, (p, n, nd, _) in enumerate(CONG)]
MO_TAM_CHI = 'Tám nhánh Yoga là tám cánh cổng, từ gốc lên ngọn, đưa mỗi người bước về ngôi nhà của chính mình.'

# Vị trí 8 cánh cổng trên cảnh, tính theo % chiều ngang và chiều dọc (gốc → ngọn).
# Nếu sau này thay bằng ảnh Thầy tạo (ANH_KHONG_GIAN), chỉ cần chỉnh lại các con số này cho khớp thân cây trong ảnh.
VI_TRI_CONG = [(42.5, 78), (42, 70), (41.5, 62), (41.5, 54), (41.5, 46), (41.5, 38), (42, 29.5), (42.5, 21)]
# Để trống: dùng tranh vẽ SVG. Muốn dùng ảnh riêng: chép ảnh vào site/assets/img/ rồi ghi tên, ví dụ 'khong-gian.jpg'
# (ảnh nên có tỉ lệ 1000×760, thân cây ở khoảng 42% chiều ngang).
ANH_KHONG_GIAN = ''


def canh_cay():
    """Tranh SVG: trời rạng đông, núi xa, hồ nước, cây đại thụ, rễ, tán lá, mặt trời Thức trên ngọn,
    người ngồi thiền nhìn từ sau lưng bên mép nước, vòng hơi thở và năm cánh sen của logo."""
    import random
    r = random.Random(8)
    # tán lá: ba lớp cụm tròn
    def cum(n, cx, cy, rx, ry, rmin, rmax, mau):
        out = []
        for _ in range(n):
            x = cx + r.uniform(-1, 1) * rx
            y = cy + r.uniform(-1, 1) * ry * (1 - abs(x - cx) / (rx * 1.6))
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(rmin, rmax):.0f}" fill="{r.choice(mau)}"/>')
        return ''.join(out)
    tan = (cum(90, 440, 180, 300, 120, 26, 52, ['#122C24', '#16362B', '#1A3D30'])
           + cum(80, 455, 168, 265, 105, 18, 38, ['#21492F', '#25513A', '#2C5D40'])
           + cum(50, 530, 150, 200, 80, 10, 24, ['#3F6E43', '#4E7F4A', '#5F8F5A'])
           + cum(24, 610, 140, 120, 60, 5, 11, ['#8DB57F', '#A9C86E']))
    # năm cánh sen của logo (Địa, Thủy, Hỏa, Phong, Không), phóng to quanh người ngồi
    sen_logo = ('<g transform="translate(690 548) scale(2.6) translate(-60 -60)" opacity=".95">'
                + ''.join(f'<path d="{d}" fill="{c}"/>' for d, _, c, _ in CANH_SEN) + '</g>')
    sen_ho = ''.join(
        f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="6" rx="34" ry="8" fill="#2C5D40"/>'
        '<path d="M0,0 C-16,-4 -20,-22 -8,-30 C-6,-18 -2,-10 0,0Z M0,0 C16,-4 20,-22 8,-30 C6,-18 2,-10 0,0Z" fill="#E9A9A0"/>'
        '<path d="M0,2 C-8,-10 -6,-28 0,-38 C6,-28 8,-10 0,2Z" fill="#F6D8CF"/></g>'
        for x, y, s in ((120, 712, 1.1), (300, 742, .8), (860, 700, 1), (930, 742, .7), (560, 740, .6)))
    la_ho = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.22:.0f}" fill="#1F4A35" opacity=".9"/>'
                    for x, y, w in ((210, 724, 30), (820, 726, 26), (470, 750, 22), (960, 714, 18), (60, 744, 24)))
    song = ''.join(f'<path d="M{x},{y} h{w}" stroke="#F3D386" stroke-opacity="{o}" stroke-width="1.5" stroke-linecap="round"/>'
                   for x, y, w, o in ((720, 566, 90, .5), (700, 582, 130, .35), (735, 598, 70, .4), (680, 618, 160, .2), (740, 640, 60, .25), (560, 600, 50, .15), (880, 590, 60, .2)))
    re = ''.join(f'<path d="{d}" fill="none" stroke="url(#gThan)" stroke-width="{w}" stroke-linecap="round"/>' for d, w in (
        ('M360,610 C320,630 270,640 210,660', 16), ('M372,620 C340,660 300,680 250,700', 12),
        ('M470,612 C520,628 560,640 600,662', 14), ('M455,622 C490,660 520,680 560,700', 10),
        ('M400,628 C392,660 380,690 360,720', 12), ('M340,600 C300,606 250,610 190,628', 9)))
    return f'''<svg class="canh-thien__svg" viewBox="0 0 1000 760" role="img" aria-labelledby="ct-tieu-de">
  <title id="ct-tieu-de">Cây đại thụ bên hồ lúc rạng đông, tám cánh cổng Yoga dọc thân cây từ gốc lên ngọn, một người ngồi thiền quay lưng bên mép nước trong vòng hơi thở và cánh sen</title>
  <defs>
    <linearGradient id="gTroi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#071011" stop-opacity="0"/><stop offset=".45" stop-color="#14302A"/><stop offset=".72" stop-color="#3E5B45"/><stop offset="1" stop-color="#C9A465"/></linearGradient>
    <radialGradient id="gRang" cx="780" cy="560" r="330" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".9"/><stop offset=".35" stop-color="#E1B65B" stop-opacity=".4"/><stop offset="1" stop-color="#E1B65B" stop-opacity="0"/></radialGradient>
    <linearGradient id="gHo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5D6F52"/><stop offset=".25" stop-color="#28443B"/><stop offset="1" stop-color="#0B1C1A"/></linearGradient>
    <linearGradient id="gVet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".7"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></linearGradient>
    <linearGradient id="gThan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22150C"/><stop offset=".55" stop-color="#4A2F1C"/><stop offset=".85" stop-color="#7A5233"/><stop offset="1" stop-color="#B88A55"/></linearGradient>
    <linearGradient id="gBo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D3B2C"/><stop offset="1" stop-color="#0A1A15"/></linearGradient>
    <linearGradient id="gAo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3B1E13"/><stop offset=".6" stop-color="#5E321F"/><stop offset="1" stop-color="#9A5A37"/></linearGradient>
    <radialGradient id="gDau" cx=".7" cy=".35" r=".8"><stop offset="0" stop-color="#E9B98C"/><stop offset=".6" stop-color="#A8714C"/><stop offset="1" stop-color="#6E4329"/></radialGradient>
    <radialGradient id="gMT" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF1C1"/><stop offset=".55" stop-color="#E1B65B"/><stop offset="1" stop-color="#9A6F22"/></radialGradient>
    <radialGradient id="gHao" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F3D386" stop-opacity=".55"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient>
    <linearGradient id="gMo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".04" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <linearGradient id="gMoN" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <filter id="fLa" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="18"/></filter>
    <mask id="mDoc"><rect width="1000" height="760" fill="url(#gMo)"/></mask><mask id="mNgang"><rect width="1000" height="760" fill="url(#gMoN)"/></mask>
  </defs>
  <g mask="url(#mDoc)"><g mask="url(#mNgang)">
    <rect width="1000" height="560" fill="url(#gTroi)"/>
    <rect width="1000" height="760" fill="url(#gRang)"/>
    <path d="M520,560 C580,520 630,505 690,515 C740,500 790,480 850,492 C910,500 960,520 1000,515 L1000,560Z" fill="#4C6650" opacity=".75"/>
    <path d="M600,560 C660,540 720,535 780,542 C840,536 900,528 1000,540 L1000,560Z" fill="#6E7F5D" opacity=".6"/>
    <rect y="540" width="1000" height="16" fill="#E9D3A0" opacity=".12"/>
    <rect y="556" width="1000" height="204" fill="url(#gHo)"/>
    <path d="M740,560 L820,560 L860,760 L700,760Z" fill="url(#gVet)" opacity=".55"/>
    {song}
    <!-- bờ đất bên trái -->
    <path d="M0,560 C120,555 260,585 360,600 C470,612 560,612 640,632 C700,646 730,668 720,690 C640,700 520,690 400,700 C260,712 120,740 0,742Z" fill="url(#gBo)"/>
    <path d="M0,560 C120,555 260,585 360,600 C470,612 560,612 640,632" fill="none" stroke="#5F8F5A" stroke-opacity=".5" stroke-width="2"/>
    {la_ho}{sen_ho}
    <!-- cây đại thụ -->
    <circle cx="430" cy="190" r="260" fill="url(#gHao)" class="hao-quang"/>
    {re}
    <path d="M330,632 C360,560 382,470 388,380 C392,320 380,270 350,230 C330,205 300,190 260,180 L270,166 C320,170 360,190 392,228 C396,190 392,150 380,110 L398,104 C414,150 420,190 418,232 C440,190 480,160 540,140 L548,154 C500,176 462,210 446,250 C470,232 520,222 600,226 L598,242 C530,242 480,256 452,290 C446,360 452,470 482,560 C492,590 505,615 520,632Z" fill="url(#gThan)"/>
    <path d="M412,300 C408,380 412,470 432,560 M396,420 C394,470 398,520 410,580" fill="none" stroke="#1A0F08" stroke-opacity=".55" stroke-width="3" stroke-linecap="round"/>
    <path d="M445,300 C440,380 450,470 478,560" fill="none" stroke="#D9AE76" stroke-opacity=".35" stroke-width="2.5" stroke-linecap="round"/>
    <g class="tan-la" filter="url(#fLa)">{tan}</g>
    <!-- vòng hơi thở (logo) quanh người ngồi, hở ở phía trên -->
    <path class="vong-tho-logo" d="M714,470 A92,92 0 1,1 666,470" fill="none" stroke="#F4EDDF" stroke-opacity=".75" stroke-width="4" stroke-linecap="round"/>
    {sen_logo}
    <!-- người ngồi thiền, nhìn từ sau lưng -->
    <g class="nguoi-sau">
      <ellipse cx="690" cy="666" rx="74" ry="10" fill="#000" opacity=".35"/>
      <path d="M622,660 C626,628 652,616 690,616 C728,616 754,628 758,660 C740,670 640,670 622,660Z" fill="url(#gAo)"/>
      <path d="M656,620 C650,584 654,556 668,538 C680,530 700,530 712,538 C726,556 730,584 724,620 C712,628 668,628 656,620Z" fill="url(#gAo)"/>
      <path d="M690,540 L690,620" stroke="#2A140C" stroke-opacity=".45" stroke-width="2"/>
      <path d="M722,560 C728,580 730,600 724,620" stroke="#C98A5C" stroke-opacity=".5" stroke-width="2" fill="none"/>
      <rect x="682" y="514" width="16" height="20" rx="6" fill="#8E5A3B"/>
      <ellipse cx="671" cy="502" rx="4" ry="7" fill="#9C6A47"/><ellipse cx="709" cy="502" rx="4" ry="7" fill="#B98058"/>
      <ellipse cx="690" cy="498" rx="20" ry="23" fill="url(#gDau)"/>
    </g>
    <!-- bóng người dưới nước -->
    <g opacity=".18" transform="translate(0 1340) scale(1 -1)"><path d="M622,660 C626,628 652,616 690,616 C728,616 754,628 758,660 C740,670 640,670 622,660Z M656,620 C650,584 654,556 668,538 C680,530 700,530 712,538 C726,556 730,584 724,620Z" fill="#3B1E13"/><ellipse cx="690" cy="498" rx="20" ry="23" fill="#3B1E13"/></g>
  </g></g>
    <!-- mặt trời Thức trên ngọn cây -->
    <circle class="tien-do" cx="425" cy="62" r="36" fill="none" stroke="#F3D386" stroke-width="2" pathLength="94.25" stroke-dasharray="94.25" stroke-dashoffset="94.25" transform="rotate(-90 425 62)"/>
    <circle class="mat-troi" cx="425" cy="62" r="24" fill="url(#gMT)"/>
</svg>'''


def canh_khong_gian():
    nen = (f'<img class="canh-thien__anh" src="assets/img/{ANH_KHONG_GIAN}" alt="Cây đại thụ bên hồ, tám cánh cổng Yoga, người ngồi thiền">'
           if ANH_KHONG_GIAN else canh_cay())
    cong = ''.join(
        f'<button type="button" class="nhanh cong cong--trai" data-chi="{i}" style="left:{x}%;top:{y}%" aria-label="Cổng {i+1}: {p}, {v}">'
        f'<span class="cong__vom"><span>{i+1}</span></span><span class="cong__nhan"><b>{p}</b><small>{v}</small></span></button>'
        for i, ((p, v, _), (x, y)) in enumerate(zip(TAM_CHI, VI_TRI_CONG)))
    return f'<div class="canh-thien" id="khong-gian">{nen}<div class="canh-thien__cong">{cong}</div></div>'


# Cảnh cây đại thụ + 8 cổng (bản 4). Hiện không dùng trên trang chủ; để dành, có thể đặt lại bất cứ đâu.
KHONG_GIAN_CAY = f"""<section class="thap-den" id="thap-den" aria-label="Không gian · Tám cánh cổng về nhà">
  <canvas class="dom-dom" aria-hidden="true"></canvas>
  <div class="chu-doc" aria-hidden="true">德嚴智</div>
  <div class="thap-den__giua">
    <p class="thap-den__phu">Không gian · Sức khỏe tỉnh thức Việt</p>
    <h1>Đức Nghiêm Trí</h1>
    <p class="nghieng">Tám cánh cổng trở về ngôi nhà của chính mình</p>
    {canh_khong_gian()}
    <div class="thap-den__dieu-khien">
      <button class="nut thap-den__nut" type="button" data-thap-den>Chạm và giữ để thắp đèn tâm</button>
      <p class="thap-den__goi-y">Giữ trong một hơi thở vào, tám cánh cổng sẽ sáng dần từ gốc lên ngọn</p>
      <p class="thap-den__chu-thap">Ngọn đèn đã sáng. Chạm từng cánh cổng để đọc.</p>
    </div>
    <nav class="tam-chi" aria-label="Tám cánh cổng Yoga">
      {''.join(f'<button type="button" data-chi="{i}" data-mo="{m}"><span class="so">{i+1}</span><span><b>{p}</b><small>{v}</small></span></button>' for i, (p, v, m) in enumerate(TAM_CHI))}
    </nav>
    <p class="tam-chi__mo" aria-live="polite" data-mac-dinh="{MO_TAM_CHI}">{MO_TAM_CHI}</p>
    <a class="nut vien nho-lai" href="ve-nha.html">Bước vào không gian Về nhà →</a>
  </div>
  <a class="thap-den__xuong" href="#loi-mo">Khám phá</a>
  <button class="nut-tron nut-dung-chuyen-dong" type="button" data-dung-chuyen-dong aria-pressed="false" aria-label="Tạm dừng chuyển động">II</button>
</section>"""


# Màn đầu trang chủ: Thắp đèn tâm (Thầy chốt giữ màn này, 02/12/2026)
THAP_DEN_DEN = f"""<section class="thap-den thap-den--den" id="thap-den" aria-label="Thắp đèn tâm">
  <canvas class="dom-dom" aria-hidden="true"></canvas>
  <div class="chu-doc" aria-hidden="true">德嚴智</div>
  <div class="thap-den__giua">
    <div class="thap-den__den">{MARK_LON}<span class="thap-den__hao-quang" aria-hidden="true"></span></div>
    <h1>Đức Nghiêm Trí</h1>
    <p class="thap-den__phu">Sức khỏe tỉnh thức Việt</p>
    <p class="nghieng">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
    <button class="nut thap-den__nut" type="button" data-thap-den>Chạm và giữ để thắp đèn tâm</button>
    <p class="thap-den__goi-y">Giữ ngón tay hoặc chuột trong một hơi thở vào</p>
    <p class="thap-den__chu-thap">Ngọn đèn đã sáng. Mời bạn <a href="ve-nha.html">bước vào nhà</a>.</p>
  </div>
  <a class="thap-den__xuong" href="#loi-mo">Khám phá</a>
  <button class="nut-tron nut-dung-chuyen-dong" type="button" data-dung-chuyen-dong aria-pressed="false" aria-label="Tạm dừng chuyển động">II</button>
</section>"""
# Trang chủ theo cấu trúc cũ (bản gốc), Thầy chốt 02/12/2026: chỉ có ngọn đèn; tên và lời chào hiện ra sau khi thắp.
THAP_DEN_GOC = f"""<section class="thap-den thap-den--goc" id="thap-den" aria-label="Thắp đèn tâm">
  <canvas class="dom-dom" aria-hidden="true"></canvas>
  <div class="thap-den__giua">
    <p class="nho">Sức khỏe tỉnh thức Việt</p>
    <div class="thap-den__den">{MARK_LON}<span class="thap-den__hao-quang" aria-hidden="true"></span></div>
    <div class="thap-den__chu">
      <h1>Đức Nghiêm Trí</h1>
      <p class="nghieng">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
    </div>
    <button class="nut thap-den__nut" type="button" data-thap-den>Nhấn giữ, bình tâm hơi thở<br>để thắp ngọn đèn tâm</button>
    <p class="thap-den__goi-y">Giữ ngón tay hoặc chuột trong một hơi thở vào, chậm và êm</p>
    <a class="thap-den__vao" href="#loi-mo">Bước vào nhà ↓</a>
  </div>
  <button class="nut-tron nut-dung-chuyen-dong" type="button" data-dung-chuyen-dong aria-pressed="false" aria-label="Tạm dừng chuyển động">II</button>
</section>"""
THAP_DEN = THAP_DEN_GOC  # bản cũ, để dành

# ================= TRANG BÌA · Đèn Minh Tâm (02/12/2026) =================
# Bố cục học theo trang bìa chùa Hưng Long (đèn bên trái, chữ lớn bên phải, chữ dọc bên phải); mã và hình tự vẽ.
# Ngọn đèn chính là logo "Hơi thở tỉnh thức": vòng hơi thở khắc chú Dược Sư ôm lấy bầu đèn,
# năm cánh sen hồng trong bầu kính, mặt trời Thức là ngọn lửa.
def _hoa_sen(cx, cy, s, xoay=0):
    canh = ''
    for goc, dai, rong, mau in [(-62, 58, 22, '#E9E1CC'), (62, 58, 22, '#E9E1CC'), (-34, 70, 24, '#F4EFE2'),
                                (34, 70, 24, '#F4EFE2'), (-12, 80, 25, '#FBF8F0'), (12, 80, 25, '#FBF8F0'), (0, 84, 24, '#FFFFFF')]:
        canh += (f'<path transform="rotate({goc})" d="M0,0 C{-rong},-{dai*.3} {-rong*.9},-{dai*.8} 0,-{dai} '
                 f'C{rong*.9},-{dai*.8} {rong},-{dai*.3} 0,0Z" fill="{mau}" stroke="#CDBF9A" stroke-width="1.2"/>')
    return (f'<g transform="translate({cx} {cy}) rotate({xoay}) scale({s})">{canh}'
            '<ellipse cx="0" cy="-8" rx="16" ry="7" fill="#E2B64F"/><circle cx="0" cy="-10" r="5" fill="#F3D386"/></g>')


def _la_sen(cx, cy, rx, ry, xoay, sang='#3F6B4F', toi='#183526'):
    gan = ''.join(f'<path d="M0,0 L{rx*0.96*__import__("math").cos(a):.1f},{ry*0.96*__import__("math").sin(a):.1f}" />'
                  for a in [i * 0.52 for i in range(12)])
    return (f'<g transform="translate({cx} {cy}) rotate({xoay})">'
            f'<ellipse rx="{rx}" ry="{ry}" fill="url(#bLa)" stroke="#C9A45A" stroke-opacity=".55" stroke-width="2"/>'
            f'<g stroke="#9FC08A" stroke-opacity=".28" stroke-width="1.6" fill="none">{gan}</g>'
            f'<circle r="5" fill="#9FC08A" fill-opacity=".5"/></g>')


def den_minh_tam():
    s = 3.0
    tx, ty = 350 - 60 * s, 590 - 95 * s
    canh = ''.join(
        f'<path d="{d}" fill="url(#bC{k})"' + (' stroke="#A79C80" stroke-width=".6"' if ten == 'Kim' else '') + '/>'
        for k, (d, ten, _, _) in enumerate(CANH_SEN))
    grad_canh = ''.join(
        f'<linearGradient id="bC{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{dd}"/><stop offset="1" stop-color="{sg}"/></linearGradient>'
        for k, (_, _, sg, dd) in enumerate(CANH_SEN))
    bau = 'M282,262 C200,320 186,500 236,590 Q350,640 464,590 C514,500 500,320 418,262Z'
    return f'''<svg class="bia__den" viewBox="0 0 700 1100" aria-hidden="true">
  <defs>
    {grad_canh}
    <linearGradient id="bDong" x1="0" x2="1"><stop offset="0" stop-color="#14261D"/><stop offset=".3" stop-color="#3E6350"/><stop offset=".5" stop-color="#7FA28A"/><stop offset=".68" stop-color="#365A47"/><stop offset="1" stop-color="#11211A"/></linearGradient>
    <linearGradient id="bVang" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DFA0"/><stop offset="1" stop-color="#B98A31"/></linearGradient>
    <radialGradient id="bKinhToi" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#3A4A3D"/><stop offset="1" stop-color="#16231C"/></radialGradient>
    <radialGradient id="bKinhSang" cx=".5" cy=".42" r=".65"><stop offset="0" stop-color="#FFF9E4"/><stop offset=".45" stop-color="#F7E8B8"/><stop offset=".85" stop-color="#D8C07E"/><stop offset="1" stop-color="#B49A5A"/></radialGradient>
    <radialGradient id="bHao" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".9"/><stop offset=".45" stop-color="#F3D386" stop-opacity=".3"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient>
    <radialGradient id="bMT" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF6D6"/><stop offset=".55" stop-color="#F0C25E"/><stop offset="1" stop-color="#A77722"/></radialGradient>
    <linearGradient id="bLua" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#F2B54A"/><stop offset=".6" stop-color="#FFE7A6"/><stop offset="1" stop-color="#FFF8E2" stop-opacity=".9"/></linearGradient>
    <radialGradient id="bLa" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#4C7B5C"/><stop offset=".7" stop-color="#244A35"/><stop offset="1" stop-color="#14301F"/></radialGradient>
  </defs>
  <circle class="bia__hao" cx="350" cy="430" r="360" fill="url(#bHao)"/>
  <!-- quai treo -->
  <path d="M350,-20 V70" stroke="#6F8F7A" stroke-width="4"/>
  <circle cx="350" cy="84" r="16" fill="none" stroke="url(#bVang)" stroke-width="5"/>
  <path d="M262,232 C250,120 300,98 350,98 C400,98 450,120 438,232" fill="none" stroke="url(#bDong)" stroke-width="12" stroke-linecap="round"/>
  <path d="M266,228 C256,126 302,104 350,104 C398,104 444,126 434,228" fill="none" stroke="#F3D386" stroke-opacity=".45" stroke-width="1.5"/>
  <!-- chóp đèn -->
  <path d="M300,160 H400 L418,206 H282Z" fill="url(#bDong)" stroke="#C9A45A" stroke-opacity=".7" stroke-width="1.5"/>
  {''.join(f'<rect x="{x}" y="174" width="7" height="20" rx="3.5" fill="#E8C877" class="bia__khe"/>' for x in (318, 338, 356, 375))}
  <path d="M276,206 H424 Q436,206 436,218 V246 H264 V218 Q264,206 276,206Z" fill="url(#bDong)" stroke="#C9A45A" stroke-opacity=".8" stroke-width="1.5"/>
  <path d="M264,234 H436" stroke="#F3D386" stroke-opacity=".5" stroke-width="1.5"/>
  <!-- bầu kính -->
  <path d="{bau}" fill="url(#bKinhToi)"/>
  <path class="bia__kinh" d="{bau}" fill="url(#bKinhSang)"/>
  <path d="M262,330 C238,400 240,490 262,556" fill="none" stroke="#FFFFFF" stroke-opacity=".22" stroke-width="10" stroke-linecap="round"/>
  <path d="{bau}" fill="none" stroke="#E8D7A8" stroke-opacity=".45" stroke-width="2"/>
  <!-- năm cánh sen hồng + mặt trời Thức (ngọn lửa) -->
  <path class="bia__lua" d="M350,318 C360,346 378,370 375,396 C372,418 328,418 325,396 C322,370 340,346 350,318Z" fill="url(#bLua)"/>
  <circle class="tien-do" cx="350" cy="422" r="44" fill="none" stroke="#F3D386" stroke-width="2.5" stroke-dasharray="276.46" stroke-dashoffset="276.46" transform="rotate(-90 350 422)"/>
  <circle class="mat-troi" cx="350" cy="422" r="28.5" fill="url(#bMT)"/>
  <g transform="translate({tx} {ty}) scale({s})">{canh}</g>
  <!-- cổ và đế đèn -->
  <path d="M312,600 H388 V640 H312Z" fill="url(#bDong)"/>
  <path d="M262,650 H438 L464,706 Q468,720 454,720 H246 Q232,720 236,706Z" fill="url(#bDong)" stroke="#C9A45A" stroke-opacity=".75" stroke-width="1.5"/>
  <g fill="none" stroke="#E8C877" stroke-opacity=".7" stroke-width="1.6">{''.join(f'<path d="M{x-14},704 Q{x},672 {x+14},704"/>' for x in range(276, 440, 28))}</g>
  <path d="M220,722 H480 Q492,722 492,734 V744 Q492,756 480,756 H220 Q208,756 208,744 V734 Q208,722 220,722Z" fill="url(#bDong)" stroke="#C9A45A" stroke-opacity=".75" stroke-width="1.5"/>
  <!-- vòng hơi thở khắc chú Dược Sư, ôm lấy bầu đèn -->
  <path id="bVong" d="M421.2,251.6 A190,190 0 1,1 278.8,251.6" fill="none" stroke="#EFE6D2" stroke-width="30" stroke-linecap="round" class="bia__vong"/>
  <text font-family="Georgia, serif" font-size="15" font-weight="600" fill="#A8946A" letter-spacing="1"><textPath href="#bVong" startOffset="18" textLength="1010" lengthAdjust="spacing" dominant-baseline="central">{CHU_DUOC_SU}</textPath></text>
  <!-- lá sen, hoa sen phía trước -->
  {_la_sen(90, 1010, 230, 110, -14)}
  {_la_sen(640, 1040, 200, 96, 12)}
  {_la_sen(410, 1090, 180, 70, 4)}
  {_hoa_sen(210, 960, 1.35, -6)}
  {_hoa_sen(60, 1060, .95, -18)}
  <g transform="translate(548 930) rotate(10)"><path d="M0,40 V150" stroke="#3E6350" stroke-width="7"/><path d="M0,40 C-26,20 -24,-26 0,-52 C24,-26 26,20 0,40Z" fill="#F4EFE2" stroke="#CDBF9A" stroke-width="1.2"/><path d="M0,40 C-12,14 -10,-20 0,-44" fill="none" stroke="#D9CFB3" stroke-width="1.2"/></g>
</svg>'''


THAP_DEN_BIA = f"""<section class="thap-den bia" id="thap-den" aria-label="Trang bìa · Đèn Minh Tâm">
  <canvas class="dom-dom" aria-hidden="true"></canvas>
  <div class="bia__tia" aria-hidden="true"></div>
  {den_minh_tam()}
  <div class="bia__chu">
    <p class="bia__tren">Đức <i aria-hidden="true"></i></p>
    <h1><span>Nghiêm</span><span class="bia__lui">Trí</span></h1>
    <p class="bia__phu">Đèn Minh Tâm · Hơi Thở Tỉnh Thức</p>
    <i class="bia__vach" aria-hidden="true"></i>
    <button class="nut thap-den__nut bia__nut" type="button" data-thap-den>Nhấn giữ, bình tâm hơi thở<br>để thắp ngọn đèn tâm</button>
    <p class="thap-den__goi-y">Giữ trong một hơi thở vào, chậm và êm</p>
    <a class="bia__vao" href="#loi-mo">Bước vào nhà ↗</a>
  </div>
  <div class="bia__doc" aria-hidden="true"><i></i><b><span>德</span><span>嚴</span><span>智</span></b><small>Đức Nghiêm Trí</small><i></i></div>
  <button class="nut-tron nut-dung-chuyen-dong" type="button" data-dung-chuyen-dong aria-pressed="false" aria-label="Tạm dừng chuyển động">II</button>
</section>"""
THAP_DEN = THAP_DEN_BIA  # bản vẽ SVG, để dành

# Trang bìa bằng ảnh "Không gian Tỉnh thức Việt" Thầy gửi (02/12/2026, 22:26). Ảnh đã có sẵn chữ;
# thanh menu vẽ trong ảnh đã được xoá (logo trên web thay thế). Đèn Minh Tâm tỏa sáng bằng lớp sáng CSS đặt đúng vị trí đèn.
TRU = [('y-dao.html', 'Y Đạo', 'Trị liệu tự nhiên', 62.8),
       ('ve-nha.html', 'Thiền học', 'Tu tập', 74.7),
       ('thuc-hanh.html', 'Dưỡng sinh', 'Sức khỏe toàn diện', 87.1)]
_ICON = {
    'Y Đạo': '<path d="M16 26c-6-2-10-7-10-13 4 1 7 3 9 6M16 26c6-2 10-7 10-13-4 1-7 3-9 6M16 26c-3-4-3-10 0-16 3 6 3 12 0 16Z"/>',
    'Thiền học': '<circle cx="16" cy="7" r="3"/><path d="M16 11v8M10 16l6 3 6-3M6 25c4-3 7-4 10-4s6 1 10 4"/>',
    'Dưỡng sinh': '<circle cx="16" cy="16" r="12"/><path d="M11 22c0-7 4-11 10-12-1 6-4 11-10 12ZM11 22l6-7"/>',
}
THAP_DEN_ANH = f"""<section class="bia-anh" id="bia" aria-label="Trang bìa · Không gian Tỉnh thức Việt">
  <h1 class="an-chu">Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt</h1>
  <div class="bia-anh__khung">
    <picture>
      <source media="(max-width: 760px)" srcset="assets/img/bia-khong-gian-tinh-thuc-dt.jpg" width="840" height="877">
      <img src="assets/img/bia-khong-gian-tinh-thuc.jpg" srcset="assets/img/bia-khong-gian-tinh-thuc-1200.jpg 1200w, assets/img/bia-khong-gian-tinh-thuc.jpg 1794w" sizes="100vw" width="1794" height="877"
        alt="Không gian tỉnh thức: Đèn Minh Tâm treo dưới mái hiên tre, một người áo trắng ngồi viết bên bàn có sách, chén trà và thảo dược, hoa sen phía trước. Chữ: Sức khỏe Tỉnh thức Việt, Đức Nghiêm Trí, Hiểu mình · Biết chăm sóc · Sống tỉnh thức.">
    </picture>
    <span class="bia-anh__den" aria-hidden="true"><i class="tia"></i><i class="loi"></i></span>
    <nav class="bia-anh__tru" aria-label="Ba lối vào">
      {''.join(f'<a href="{h}" style="left:{x}%"><span class="an-chu">{t} · {p}</span></a>' for h, t, p, x in TRU)}
    </nav>
  </div>
  <div class="bia-anh__chu">
    <p class="bia-anh__tren">Sức khỏe tỉnh thức Việt</p>
    <p class="bia-anh__ten" aria-hidden="true">Đức Nghiêm Trí</p>
    <p class="bia-anh__kh">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
    <i class="bia-anh__net" aria-hidden="true"></i>
    <nav class="bia-anh__ba" aria-label="Ba lối vào">
      {''.join(f'<a href="{h}"><svg viewBox="0 0 32 32" aria-hidden="true">{_ICON[t]}</svg><b>{t}</b><small>{p}</small></a>' for h, t, p, _ in TRU)}
    </nav>
  </div>
  <a class="bia-anh__xuong" href="#loi-mo">Khám phá</a>
</section>"""
THAP_DEN = THAP_DEN_ANH  # bìa ảnh, để dành

# Trang bìa tối giản (Thầy, 03/12/2026): theo bố cục bìa chùa Hưng Long, tự vẽ lại.
# Đầu trang gọn, Đèn Minh Tâm ở giữa, chữ dọc 德嚴智 bên phải, tên thương hiệu lớn căn trái, dòng phụ và "Khám phá".
THAP_DEN_GON = f"""<section class="bia bia--gon da-thap" id="bia" aria-label="Trang bìa · Đèn Minh Tâm">
  <div class="bia__tia" aria-hidden="true"></div>
  {den_minh_tam()}
  <div class="bia__doc" aria-hidden="true"><i></i><b><span>德</span><span>嚴</span><span>智</span></b><small>Đức Nghiêm Trí</small><i></i></div>
  <div class="bia__chu">
    <p class="bia__tren" aria-hidden="true">Đức <i></i></p>
    <h1><span class="an-chu">Đức </span><span>Nghiêm</span><span class="bia__lui">Trí</span></h1>
    <p class="bia__phu">Đèn Minh Tâm · Hơi Thở Tỉnh Thức</p>
    <i class="bia__vach" aria-hidden="true"></i>
    <a class="bia__vao" href="#loi-mo">Khám phá ↗</a>
  </div>
</section>"""
THAP_DEN = THAP_DEN_GON  # bìa đèn trên lá sen, để dành

# Trang bìa (Thầy chốt 03/12/2026 tối): giữ ảnh Thầy ngồi soạn bài dưới Đèn Minh Tâm.
# Máy tính dùng bản ảnh đã xoá chữ (bia-khong-gian-sach), chữ viết bằng HTML theo bố cục bìa chùa Hưng Long (tự viết lại):
# "Đức" nhỏ + vạch vàng, "NGHIÊM / TRÍ" lớn căn trái, khẩu hiệu nhỏ, ba lối vào gọn, "Khám phá ↗".
THAP_DEN_ANH_GON = f"""<section class="bia-g" id="bia" aria-label="Trang bìa · Không gian Tỉnh thức Việt">
  <div class="bia-g__anh">
    <picture>
      <source media="(max-width: 760px)" srcset="assets/img/bia-khong-gian-tinh-thuc-dt.jpg" width="840" height="877">
      <img src="assets/img/bia-khong-gian-sach.jpg" srcset="assets/img/bia-khong-gian-sach-1200.jpg 1200w, assets/img/bia-khong-gian-sach.jpg 1794w" sizes="100vw" width="1794" height="877"
        alt="Quý Nhơn ngồi viết bên bàn có sách, chén trà và thảo dược, phía trên là Đèn Minh Tâm treo dưới mái hiên tre, hoa sen phía trước.">
    </picture>
    <span class="bia-anh__den" aria-hidden="true"><i class="loi"></i></span>
  </div>
  <div class="bia-g__chu">
    <p class="bia-g__tren" aria-hidden="true">Đức <i></i></p>
    <h1 class="bia-g__ten"><span class="an-chu">Đức </span><span>Nghiêm</span><span class="bia-g__lui">Trí</span></h1>
    <p class="bia-g__phu">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
    <i class="bia-g__vach" aria-hidden="true"></i>
    <nav class="bia-g__ba" aria-label="Ba lối vào">{' · '.join(f'<a href="{h}">{t}</a>' for h, t, _, _ in TRU)}</nav>
    <a class="bia-g__vao" href="#loi-mo">Khám phá ↗</a>
  </div>
</section>"""
THAP_DEN = THAP_DEN_ANH_GON  # ảnh Thầy ngồi soạn bài, để dành

# Trang bìa MỚI (Thầy gửi 06/12/2026): cây bồ đề, đèn Minh Tâm trên sen giữa hồ, bàn đá có sách và trà lúc bình minh.
# Ảnh cắt từ ảnh chụp màn hình Thầy gửi (anh-goc/bia/hero-bo-de-goc-thay-gui.png, bỏ đầu trang và chữ ghép sẵn).
# Điện thoại: ảnh trên, chữ HTML dưới (như cũ). Máy tính: ảnh bên trái mờ dần sang nền, chữ bên phải.
THAP_DEN_BO_DE = THAP_DEN_ANH_GON.replace('class="bia-g"', 'class="bia-g bia-g--bd"').replace(
    THAP_DEN_ANH_GON[THAP_DEN_ANH_GON.index('<picture>'):THAP_DEN_ANH_GON.index('</picture>') + 10],
    '<picture><source type="image/webp" srcset="assets/img/bia-bo-de.webp"><img src="assets/img/bia-bo-de.jpg" width="956" height="704" fetchpriority="high" '
    'alt="Cây bồ đề cổ thụ bên hồ sen, Đèn Minh Tâm đặt trên đài sen giữa hồ, bàn đá có sách và ấm trà, núi rừng lúc bình minh"></picture>').replace(
    '<span class="bia-anh__den" aria-hidden="true"><i class="loi"></i></span>', '').replace(
    '<a class="bia-g__vao" href="#loi-mo">Khám phá ↗</a>', '<a class="bia-g__vao" href="#ban-do">Khám phá ↓</a>')  # Thầy 11/12/2026: Khám phá xuống Bản đồ không gian
THAP_DEN = THAP_DEN_BO_DE


# ---------------- Năm chương hành trình (sách lật) ----------------
CHUONG = [
    ('01', 'Người kỹ sư', 'bang-day.jpg', 'Nguyễn Quý Nhơn đứng bắt ấn trong khói trầm',
     '<p>Tôi tốt nghiệp kỹ sư Điện công nghiệp tại Đại học Sư phạm Kỹ thuật TP.HCM, làm kỹ sư bảo trì rồi trưởng phòng kỹ thuật trong các công ty vốn Hàn Quốc và Nhật Bản.</p><p>Đó là những năm tháng của máy móc, số liệu và guồng quay không ngừng. Tôi giỏi sửa máy, nhưng chưa biết lắng nghe chính cơ thể mình.</p>'),
    ('02', 'Những ngày bị đau bệnh giam cầm', 'tinh-lang.jpg', 'Nguyễn Quý Nhơn ngồi lặng, nhắm mắt, tay nâng lư trầm',
     '<p class="cho">[Quý Nhơn bổ sung: giai đoạn bị đau bệnh giam cầm, điều gì đã xảy ra, cảm giác khi ấy.]</p><p>Có những lúc cơ thể buộc ta dừng lại, khi tâm trí chưa chịu dừng.</p>'),
    ('03', 'Gặp Y đạo', 'cham-soc-vai.jpg', 'Nguyễn Quý Nhơn hướng dẫn học viên thực hành trị liệu',
     '<p>Từ trải nghiệm ấy, tôi học Y học cổ truyền, tác động cột sống, Yoga trị liệu, thiền và các phương pháp chăm sóc sức khỏe tự nhiên.</p><p>Tôi hiểu rằng cơ thể không chỉ cần được sửa chữa, mà cần được lắng nghe. Mọi phương pháp chỉ là phương tiện.</p>'),
    ('04', 'Đức Nghiêm Trí', 'nguyen-nguyen.jpg', 'Nguyễn Quý Nhơn chắp tay trong áo tràng nâu',
     '<p>Pháp danh là ba điều tôi tự nhắc mỗi ngày. Đức: lấy lòng thương làm gốc. Nghiêm: trang nghiêm, cẩn trọng với từng người. Trí: hiểu thân và tâm bằng trí tuệ.</p><p class="cho">[Quý Nhơn bổ sung: nhân duyên quy y và nhận pháp danh.]</p>'),
    ('05', 'Con đường hôm nay', 'dang-tram.jpg', 'Nguyễn Quý Nhơn đứng dâng trầm',
     '<p>Hơn bảy năm qua, tôi chăm sóc mọi người tại Quảng Ngãi, đứng lớp Yoga trị liệu và xoa bóp ấn huyệt, và chia sẻ cách tự chăm sóc ở các đạo tràng, các buổi workshop tại Đà Nẵng, Quảng Ngãi, Pleiku.</p><p>Ước nguyện của tôi là một Học viện Sức khỏe Tỉnh thức, nơi mỗi người học cách hiểu mình, tự chăm sóc mình, và không cần phụ thuộc vào ai.</p>'),
]


# Bốn cánh cửa Hành trình tỉnh thức (lời Thầy, 03/12/2026). Dùng chung cho trang chủ mục 03 và trang Tỉnh Thức.
CUA_TT = [('Hiểu', 'Tiếp nhận kiến thức đơn giản, đúng đắn và dễ hiểu.', 'tinh-thuc/triet-ly.html'),
          ('Ngộ', 'Tự nhận ra những điều cần thay đổi thông qua quan sát và trải nghiệm.', 'tinh-thuc/den-minh-tam.html'),
          ('Hành', 'Bắt đầu thực hành trong đời sống.', 'tinh-thuc/mot-ngay.html'),
          ('Thức', 'Duy trì khả năng nhận biết, tự điều chỉnh và sống có trách nhiệm.', 'tinh-thuc/thu-vien.html')]


def sach(goc=''):
    trang_html = ''.join(f"""<article class="sach__trang" data-trang="{i}" aria-roledescription="trang" aria-label="Chương {s}: {t}"{'' if i == 0 else ' hidden'}>
      <div class="sach__anh"><img src="{goc}assets/img/{a}" alt="{alt}" loading="lazy"></div>
      <div class="sach__chu"><p class="nho">Chương {s} / 05</p><h3>{t}</h3>{nd}</div>
    </article>""" for i, (s, t, a, alt, nd) in enumerate(CHUONG))
    cham = ''.join(f'<button type="button" aria-label="Chương {s}" data-den="{i}"{" aria-current=true" if i == 0 else ""}></button>' for i, (s, *_) in enumerate(CHUONG))
    return f"""<div class="sach" data-sach tabindex="0" aria-label="Hành trình tỉnh thức, dùng phím mũi tên để lật trang">
    {trang_html}
    <div class="sach__dieu-khien">
      <button class="nut-tron" type="button" data-lat="-1" aria-label="Trang trước">←</button>
      <div class="sach__cham">{cham}</div>
      <button class="nut-tron" type="button" data-lat="1" aria-label="Trang sau">→</button>
    </div>
  </div>"""


# ---------------- Bảng tin (hiện một lần mỗi lượt vào trang chủ) ----------------
BANG_TIN = """<div class="bang-tin" id="bang-tin" role="dialog" aria-modal="true" aria-labelledby="bt-tieu-de" hidden>
  <div class="bang-tin__khung">
    <div class="bang-tin__dau"><p class="nho" id="bt-tieu-de">Thông báo · Đức Nghiêm Trí</p><button class="bang-tin__dong" type="button" aria-label="Đóng bảng tin">✕</button></div>
    <div class="bang-tin__than">
      <a class="bang-tin__chinh" href="hv-dang-ky.html#dang-ky">
        <img src="assets/img/lop-thuc-hanh.jpg" alt="">
        <span class="nhan">Đào tạo</span>
        <h3>Huấn luyện viên Yoga trị liệu 100 giờ</h3>
        <p>Đã đào tạo khóa K1 tại Đà Nẵng. Đăng ký để nhận thông tin khóa tiếp theo.</p>
        <span class="nut">Đăng ký nhận tin</span>
      </a>
      <ul class="bang-tin__ds">
        <li><a href="ve-nha.html"><img src="assets/img/chap-tay.jpg" alt=""><span><small>Về nhà</small>Thở cùng tôi một phút</span></a></li>
        <li><a href="bai-viet/tho-4-6.html"><img src="assets/img/nguyen-cau.jpg" alt=""><span><small>Bài viết mới</small>Thở 4–6: một phút trở về</span></a></li>
        <li><a href="dat-lich.html"><img src="assets/img/cham-soc-vai.jpg" alt=""><span><small>Phòng chăm sóc</small>Đặt lịch qua Zalo 0915.472.315</span></a></li>
      </ul>
    </div>
  </div>
</div>"""

# ---------------- Bài viết ----------------
BAI = [
    ('bai-viet/tho-4-6.html', 'Thở 4–6: một phút trở về với chính mình', 'Tỉnh thức', 'chap-tay.jpg',
     'Một cách thở đơn giản ai cũng làm được, ở bất cứ đâu, để thân và tâm dịu lại.'),
    ('tinh-thuc/thu-vien.html', 'Vì sao cơ thể nhớ những điều tâm trí đã quên', 'Y đạo', 'nguyen-cau.jpg', 'Bài viết sắp ra mắt.'),
    ('tinh-thuc/thu-vien.html', 'Bảy ngày tập ngồi yên: nhật ký của người mới bắt đầu', 'Thực hành', 'thien-ao-nau.jpg', 'Bài viết sắp ra mắt.'),
]


def the_bai(goc=''):
    return ''.join(f'<a class="the anh-tren hien-dan" href="{goc}{h}"><img src="{goc}assets/img/{a}" alt="" loading="lazy"><div class="than"><span class="nhan">{n}</span><h3 style="margin-top:14px">{t}</h3><p>{m}</p></div></a>' for h, t, n, a, m in BAI)


# ---------------- Bốn trụ cột + 2 lối vào = sáu cánh ----------------
# (tên, nhãn nhỏ, ảnh, mô tả, link, chữ trên nút)
CANH = [
    ('Về nhà', 'Thở 1 phút', 'chap-tay.jpg', 'Dừng lại một nhịp. Thở cùng tôi một phút và hỏi thăm chính mình bằng năm câu tự soi.', 've-nha.html', 'Bắt đầu thở →'),
    ('Tâm tỉnh thức', 'Trụ cột 1', 'thien-ao-nau.jpg', 'Quan sát bản thân, thực hành chánh niệm, nuôi dưỡng sự an ổn bên trong. Sống có nhận thức và trách nhiệm.', 'tinh-thuc/triet-ly.html#tam', 'Tìm hiểu →'),
    ('Vận động dưỡng sinh', 'Trụ cột 2', 'bang-day.jpg', 'Yoga trị liệu, khí công, điều hòa hơi thở. Vận động vừa sức để thân thể mềm mại và linh hoạt.', 'thuc-hanh.html', 'Xem lớp thực hành →'),
    ('Ăn uống cân bằng', 'Trụ cột 3', 'ban-tay.jpg', 'Ăn thuận tự nhiên, hiểu âm dương trong thực phẩm, xây thói quen ăn uống hợp với thể trạng mình.', 'tinh-thuc/triet-ly.html', 'Tìm hiểu thêm →'),
    ('Trị liệu YHCT', 'Trụ cột 4', 'cham-soc-vai.jpg', 'Xoa bóp, bấm huyệt, châm cứu trong phạm vi chuyên môn, tác động cột sống, massage trị liệu.', 'dat-lich.html', 'Đặt lịch sức khỏe →'),
    ('108 Pháp Lành', 'Sắp ra mắt', 'nguyen-cau.jpg', 'Một trăm lẻ tám pháp nhỏ để tự chăm sóc thân và tâm mỗi ngày. Đang được biên soạn và duyệt từng pháp.', 'phap-lanh.html', 'Xem Thế giới Pháp Lành →'),
]
VI_TRI = [(50, 19), (76.8, 34.5), (76.8, 65.5), (50, 81), (23.2, 65.5), (23.2, 34.5)]

BANH_XE_NEN = '''<svg class="banh-xe__nen" viewBox="0 0 100 100" aria-hidden="true">
  <defs><radialGradient id="anhSang"><stop offset="0" stop-color="#F3D386" stop-opacity=".22"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient></defs>
  <circle cx="50" cy="50" r="47.5" fill="none" stroke="#E1B65B" stroke-opacity=".55" stroke-width=".25"/>
  <circle cx="50" cy="50" r="45.5" fill="none" stroke="#E1B65B" stroke-opacity=".25" stroke-width=".2" stroke-dasharray=".6 1.2"/>
  <circle cx="50" cy="50" r="18" fill="url(#anhSang)"/>
  <g fill="none" stroke="#E1B65B" stroke-opacity=".45" stroke-width=".22">
    <circle cx="50" cy="50" r="12.5"/>
    ''' + ''.join(f'<ellipse cx="50" cy="38" rx="3.2" ry="8" transform="rotate({k*45} 50 50)"/>' for k in range(8)) + '''
  </g>
</svg>'''


def banh_xe():
    canh = ''.join(
        f'<a class="canh" href="{l}" style="left:{x}%;top:{y}%" aria-pressed="false" data-ten="{t}" data-mota="{m}" data-link="{l}" data-nut="{n}"'
        f'{" target=_blank rel=noopener" if l.startswith("http") else ""}>'
        f'<span class="canh__trong"><img src="assets/img/{a}" alt="" loading="lazy"><span class="canh__chu"><b>{t}</b><small>{s}</small></span></span></a>'
        for (t, s, a, m, l, n), (x, y) in zip(CANH, VI_TRI))
    return f'''<div class="banh-xe hien-dan" data-banh-xe="#chi-tiet-canh">
    {BANH_XE_NEN}
    <span class="mat-troi-tren" aria-hidden="true"></span><span class="mat-trang-duoi" aria-hidden="true"></span>
    <img class="tam-sen" src="assets/logo-nyd-160.png" alt="">
    {canh}
  </div>'''


# ---------------- Chương trình đã và đang triển khai ----------------
# (nhóm, tên, nơi/đã tổ chức, mô tả)
CHUONG_TRINH = [
    ('Đào tạo', 'Huấn luyện viên Yoga trị liệu 100 giờ', 'Khóa K1 khai giảng 16/07/2026 tại Đà Nẵng',
     'Dành cho người đã tốt nghiệp HLV Yoga 200H nền tảng. Tích hợp Y học cổ truyền và Y học tự nhiên: Yoga trị liệu và phục hồi, giải phẫu chức năng, xây dựng lộ trình tập phù hợp từng người.'),
    ('Đào tạo', 'Kỹ thuật viên xoa bóp ấn huyệt tinh hoa thực chiến', 'Đã tổ chức 3 khóa',
     'Kỹ thuật xoa bóp, massage, ấn huyệt và chăm sóc cơ thể, chú trọng thực hành.'),
    ('Cộng đồng', 'Workshop Tự chăm sóc bệnh cơ xương khớp tại nhà', 'Đã tổ chức 4 khóa tại Quảng Ngãi',
     'Nhận biết các vấn đề cơ xương khớp thường gặp, vận động và tự chăm sóc mỗi ngày.'),
    ('Cộng đồng', 'Workshop Sức khỏe Tự nhiên', 'Đã tổ chức 3 workshop tại Đà Nẵng, Quảng Ngãi, Gia Lai',
     'Giáo dục sức khỏe và những cách chăm sóc thuận tự nhiên.'),
    ('Đạo tràng', 'Sức khỏe Tỉnh thức An cư cho Quý Tăng Ni', 'Đã tổ chức 1 khóa',
     'Vận động dưỡng sinh, hơi thở, thư giãn, phù hợp với đời sống tu học và an cư.'),
    ('Đạo tràng', 'Sức khỏe Tự nhiên Đạo tràng cho cư sĩ', 'Đã triển khai tại 3 ngôi chùa',
     'Vận động, dưỡng sinh, dinh dưỡng, hơi thở và thực hành tỉnh thức cho Phật tử.'),
    ('Trực tuyến', 'Hơi thở và Trị liệu', 'Đã triển khai 1 khóa trực tuyến',
     'Thực hành hơi thở, thư giãn, điều hòa thân tâm, học ở nhà.'),
]

NHOM = [  # thẻ khung vàng ở trang chủ
    ('Đào tạo', 'lop-thuc-hanh.jpg', 'Yoga trị liệu · Xoa bóp ấn huyệt', 'thuc-hanh.html'),
    ('Cộng đồng', 'cham-soc-truc-tiep.jpg', 'Workshop tự chăm sóc', 'hv-tam.html#cong-dong'),
    ('Đạo tràng', 'thien-ao-nau.jpg', 'Tăng Ni · Phật tử cư sĩ', 'hv-tam.html#dao-trang'),
    ('Trực tuyến', 'chap-tay.jpg', 'Học ở bất cứ đâu', 'hv-online.html'),
]

SAN_PHAM = ['Cốt Lạc Dưỡng Sinh – Rượu xoa bóp thảo dược', 'Siro Atiso đỏ dưỡng sinh', 'Đường mía thảo dược dưỡng sinh', 'Siro Bưởi dưỡng sinh', 'Cốt Gừng Táo đỏ dưỡng sinh']

# Cốt Lạc Dưỡng Sinh · Rượu xoa bóp thảo dược: bài + poster Thầy gửi 08/12/2026 (nguyên văn, giữ "Thầy Nhơn" như bản gốc).
# Video cũ đã gỡ theo lời Thầy (08/12). Poster đã sửa logo/dấu: anh-goc/san-pham/sua_poster_cot_lac.py.
def _dm_ds(ds):
    return '<ul class="ds">' + ''.join(f'<li>{x}</li>' for x in ds) + '</ul>'

CL_PHAN = [
    ('1. Thông tin sản phẩm Cốt Lạc Dưỡng Sinh', _dm_ds([
        'Tên sản phẩm: Cốt Lạc Dưỡng Sinh.',
        'Phân loại theo tên gọi thông dụng: Rượu xoa bóp thảo dược.',
        'Người bào chế: Y sĩ YHCT Nguyễn Quý Nhơn – Thầy Nhơn.',
        'Thương hiệu: Đức Nghiêm Trí – Sức khỏe Tỉnh thức Việt.',
        'Dạng sản phẩm: Dung dịch dùng ngoài da, chai có đầu xịt.',
        'Đường sử dụng: Chỉ dùng ngoài da, không uống.'])),
    ('2. Định hướng chăm sóc cơ xương khớp theo Y học cổ truyền',
     '<p>Trong Y học cổ truyền, cơ xương khớp có mối liên hệ mật thiết với khí huyết, kinh lạc và sự vận hành của cơ thể.</p>'
     '<p>Khi cơ thể ít vận động, duy trì một tư thế quá lâu hoặc thường xuyên lao động nặng, các nhóm cơ có thể xuất hiện tình trạng căng cứng, mỏi và giảm sự linh hoạt.</p>'
     '<p>Các phương pháp xoa bóp, day ấn và massage được ứng dụng trong chăm sóc sức khỏe nhằm hỗ trợ thư giãn cơ thể và cải thiện cảm giác dễ chịu.</p>'
     '<p>Cốt Lạc Dưỡng Sinh được định hướng sử dụng kết hợp với thao tác xoa bóp ngoài da, đặc biệt trong quy trình chăm sóc cơ thể sau vận động và lao động.</p>'),
    ('3. Đặc điểm và định hướng sử dụng',
     '<p>Sản phẩm được giới thiệu với những mục đích chăm sóc:</p>' + _dm_ds([
        'Hỗ trợ thư giãn các vùng cơ thể căng mỏi.',
        'Kết hợp xoa bóp trong quá trình chăm sóc cơ xương khớp.',
        'Hỗ trợ cảm giác dễ chịu sau lao động và vận động.',
        'Đồng hành cùng các phương pháp dưỡng sinh, massage và chăm sóc cơ thể.'])
     + '<p class="sp-bai__ghi">Hiệu quả thực tế có thể khác nhau tùy cơ địa, tình trạng da, nguyên nhân gây đau mỏi và phương pháp sử dụng.</p>'
     '<p class="sp-bai__ghi">Sản phẩm không thay thế việc thăm khám, chẩn đoán hoặc điều trị các bệnh lý cơ xương khớp.</p>'),
    ('4. Hướng dẫn sử dụng',
     '<p>Theo hướng dẫn trên nhãn sản phẩm:</p><ol class="sp-bai__buoc">'
     '<li><b>Bước 1: Chuẩn bị</b><p>Làm sạch vùng da cần xoa bóp và lau khô.</p></li>'
     '<li><b>Bước 2: Lắc đều sản phẩm</b><p>Lắc đều chai trước khi sử dụng.</p></li>'
     '<li><b>Bước 3: Xoa bóp</b><p>Xịt một lượng vừa đủ lên vùng da cần chăm sóc, sau đó dùng lòng bàn tay thực hiện các thao tác xoa nhẹ nhàng.</p><p>Có thể kết hợp day, vuốt và massage nhẹ tùy theo vùng cơ thể.</p></li>'
     '<li><b>Bước 4: Hoàn tất</b><p>Để sản phẩm khô tự nhiên, rửa tay sau khi sử dụng và đậy kín nắp chai.</p></li></ol>'
     '<p class="sp-bai__ghi">Theo hướng dẫn hiện có trên nhãn, tần suất sử dụng là 2–3 lần/ngày. Không tự ý tăng lượng hoặc tần suất sử dụng.</p>'),
    ('5. Những lưu ý quan trọng khi sử dụng', _dm_ds([
        'Chỉ sử dụng ngoài da, tuyệt đối không uống.',
        'Không sử dụng trên vết thương hở, vùng da viêm hoặc kích ứng.',
        'Tránh tiếp xúc với mắt, miệng và niêm mạc.',
        'Nên thử trên một vùng da nhỏ trước khi sử dụng rộng hơn.',
        'Ngừng sử dụng nếu xuất hiện nóng rát, nổi mẩn hoặc phản ứng bất thường.',
        'Tránh xa nguồn nhiệt và lửa vì sản phẩm có nền rượu.',
        'Bảo quản xa tầm tay trẻ em.'])
     + '<p class="sp-bai__ghi">Nếu đau nhức kéo dài, sưng nóng đỏ, đau dữ dội, tê yếu hoặc hạn chế vận động, cần được thăm khám để xác định nguyên nhân.</p>'),
    ('6. Kết hợp xoa bóp với dưỡng sinh để chăm sóc cơ thể',
     '<p>Một sản phẩm xoa bóp chỉ là một phần trong quá trình chăm sóc sức khỏe. Muốn duy trì sự linh hoạt và khả năng vận động, chúng ta cần quan tâm đến cả những thói quen hằng ngày.</p>'
     '<p>Thầy Nhơn khuyến khích kết hợp:</p>' + _dm_ds([
        '<b>Xoa bóp và massage:</b> Giúp thư giãn các nhóm cơ thường xuyên căng mỏi.',
        '<b>Yoga trị liệu:</b> Lựa chọn những tư thế phù hợp để duy trì biên độ vận động và sự linh hoạt của cơ thể.',
        '<b>Vận động dưỡng sinh:</b> Đi bộ, khí công và các bài tập vận động nhẹ nhàng, đều đặn.',
        '<b>Điều hòa hơi thở:</b> Thực hành thở chậm, thư giãn và hạn chế căng thẳng.',
        '<b>Dinh dưỡng cân bằng:</b> Ăn uống đa dạng, duy trì cân nặng phù hợp và ngủ đủ giấc.'])
     + '<p>Sự phối hợp giữa vận động, nghỉ ngơi, dinh dưỡng và chăm sóc cơ thể mới là nền tảng lâu dài của sức khỏe cơ xương khớp.</p>'),
    ('7. Triết lý bào chế và chăm sóc sức khỏe của Thầy Nhơn',
     '<p>Với kinh nghiệm thực hành Y học cổ truyền, massage trị liệu và Yoga trị liệu, Thầy Nhơn luôn quan tâm đến việc xây dựng những phương pháp chăm sóc sức khỏe có tính ứng dụng trong đời sống.</p>'
     '<p>Cốt Lạc Dưỡng Sinh là một sản phẩm được phát triển trong định hướng ấy, hướng đến việc kết hợp chế phẩm xoa bóp với những thao tác chăm sóc cơ thể truyền thống.</p>'
     '<p>Tại Đức Nghiêm Trí, chúng tôi không xem một sản phẩm là giải pháp duy nhất cho sức khỏe.</p>'
     '<p>Điều quan trọng là hiểu đúng tình trạng cơ thể, lựa chọn phương pháp phù hợp và duy trì thói quen chăm sóc sức khỏe chủ động.</p>'),
]

# Tóm gọn trang sản phẩm (Thầy 08/12/2026: ít chữ): biểu tượng + các bước + lưu ý an toàn LUÔN HIỆN; văn đầy đủ trong "Đọc toàn văn".
def _sp_luu_y(phan, so):
    t, n = next(x for x in phan if x[0].startswith(so))
    return f'<section class="sp-bai__phan sp-bai__phan--than-trong"><h4>{t}</h4>{n}</section>'


# SỔ ĐĂNG cho khối "Thông tin mới" trang chủ (Thầy 11/12/2026: tự động lấy bài/mục mới nhất của Sức khỏe, Học viện, Cộng đồng).
# Mỗi khi thêm bài/mục mới ở Sức khỏe hoặc Học viện, gọi dang(...) ngay dưới phần nội dung đó với ngày đăng.
# Trang chủ tự chọn mục mới nhất mỗi khu (ngày lớn nhất; cùng ngày thì mục ghi sau). Cộng đồng do main.js lấy từ /api/cong-dong/bai.
MOI = []


def dang(khu, ngay, ten, mo, href, webp, jpg):
    """ngay dạng 'YYYY-MM-DD'; webp, jpg = đường dẫn ảnh dưới assets/img/ (ảnh không thấy mặt người)."""
    MOI.append((khu, ngay, len(MOI), ten, mo, href, webp, jpg))


# Sản phẩm GỌN (Thầy 11/12/2026): ngoài chỉ hiện ảnh, tên, giá, MỘT đoạn ngắn công dụng + nút mua;
# thông tin, thành phần, cách dùng, lưu ý và toàn văn nằm trong "Xem chi tiết sản phẩm" để khách tự mở.
SP_NGAN = {'ruou-xoa-bop': 'Xoa ngoài da, chỗ hay mỏi. Không uống.', 'duong-mia': 'Vị ngọt từ mật mía, gừng, Hà thủ ô. Pha với nước nóng.',
           'atiso-do': 'Vị chua thanh. Pha với nước lọc hoặc nước ấm.'}


def sp_gon(ma, lop, anh, so, ten, nghieng, mo_ta, gia, gia_ghi, chi_tiet, ky='', nhan='Sản phẩm', mua='', luu='Trước khi dùng, mời bạn đọc phần lưu ý trong chi tiết sản phẩm.', nut_ct='Xem chi tiết sản phẩm', the=''):
    if ma in SP_NGAN:  # Thầy 23/12/2026: ngoài chỉ một câu ngắn, đoạn giới thiệu đầy đủ nằm trong phần chi tiết
        chi_tiet, mo_ta = f'<p>{mo_ta}</p>' + chi_tiet, SP_NGAN[ma]
    return f"""<article class="khung sp-bai sp-gon{' ' + lop if lop else ''} hien-dan" id="{ma}">
  {anh}
  <div class="sp-bai__than">
    <p class="so-muc"><b>{so}</b><i></i>{nhan}</p>
    <h3>{ten}</h3>
    <p class="nghieng">{nghieng}</p>
    {the}
    <p class="sp-gon__mo">{mo_ta}</p>
    {mua or f"""<div class="sp-bai__mua">
      <p><b>{gia}</b> ({gia_ghi}). <br>Chuyển khoản, hoặc nhận hàng rồi trả tiền.</p>
      <div class="nhom-nut"><a class="nut" href="{ZALO}" target="_blank" rel="noopener">Hỏi mua qua Zalo</a></div>
    </div>"""}
    <p class="sp-gon__luu">{luu}</p>
    {doc_them(chi_tiet + ky, nut_ct, 'sp-gon__ct')}
  </div>
</article>"""


def _sp_toan(phan):
    return ''.join(f'<section class="sp-bai__phan">'
                   f'<h4>{t}</h4>{n}</section>' for t, n in phan)


SP_TOM_RUOU = (chip_luoi([('ban-tay', 'Chỉ dùng ngoài da, không uống'), ('xoa-bop', 'Kết hợp thao tác xoa bóp'),
                          ('dong-ho', '2–3 lần/ngày theo nhãn'), ('la', 'Chai xịt 100 ml')], 'chip-luoi--4')
               + '<h4 class="sp-tom__td">Cách dùng</h4>'
               + buoc_ngang([('Chuẩn bị', 'Làm sạch vùng da, lau khô.'), ('Lắc đều', 'Lắc đều chai trước khi dùng.'),
                             ('Xoa bóp', 'Xịt vừa đủ, xoa nhẹ bằng lòng bàn tay.'), ('Hoàn tất', 'Để khô tự nhiên, rửa tay, đậy kín nắp.')])
               + _sp_luu_y(CL_PHAN, '5.'))

SP_RUOU = sp_gon('ruou-xoa-bop', '', '''<figure class="sp-bai__anh"><picture>
    <source type="image/webp" srcset="assets/img/cot-lac-duong-sinh-800.webp 800w, assets/img/cot-lac-duong-sinh-1536.webp 1536w" sizes="(max-width:1200px) 100vw, 1160px">
    <img src="assets/img/cot-lac-duong-sinh.jpg" width="1536" height="1024" loading="lazy" alt="Chai xịt Cốt Lạc Dưỡng Sinh, rượu xoa bóp thảo dược, bên gừng, quế và túi chườm thảo dược, nền tre trúc"></picture></figure>''', '06.1', 'Cốt Lạc Dưỡng Sinh – Rượu xoa bóp thảo dược',
    'Chăm sóc cơ xương khớp từ đôi bàn tay – Thuận tự nhiên, dưỡng thân mỗi ngày',
    'Rượu xoa bóp thảo dược dùng ngoài da, kết hợp thao tác xoa bóp ở những vùng hay căng mỏi sau lao động, vận động hoặc sinh hoạt hằng ngày, hỗ trợ thư giãn.',
    '108.000 đ', 'chai 100 ml',
    '''<dl class="sp-the__tt sp-bai__cb">
      <dt>Dung tích</dt><dd>100 ml</dd>
      <dt>Giá</dt><dd><b>108.000 đ</b></dd>
    </dl>''' + SP_TOM_RUOU + '''<p>Cốt Lạc Dưỡng Sinh là sản phẩm rượu xoa bóp thảo dược do Thầy Nhơn nghiên cứu và bào chế, dựa trên định hướng chăm sóc sức khỏe theo Y học cổ truyền và kinh nghiệm thực hành xoa bóp, massage trị liệu.</p>
    <p>Sản phẩm được thiết kế để sử dụng ngoài da, kết hợp với thao tác xoa bóp tại những vùng cơ thể thường xuyên xuất hiện cảm giác căng mỏi sau lao động, vận động hoặc sinh hoạt hằng ngày.</p>
    <p>Với định hướng chăm sóc cơ thể thuận tự nhiên, Cốt Lạc Dưỡng Sinh hướng đến việc hỗ trợ thư giãn thông qua sự kết hợp giữa chế phẩm xoa bóp thảo dược và phương pháp tác động bằng đôi bàn tay.</p>''' + _sp_toan([x for x in CL_PHAN if not x[0].startswith('5.')]),
    '<p class="sp-bai__ky"><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</span></p>'
    '<p class="sp-bai__cham">Chăm sóc cơ thể bằng sự hiểu biết. Nuôi dưỡng sức khỏe bằng sự điều độ. Trân trọng từng chuyển động trong hành trình sống khỏe thuận tự nhiên.</p>')
dang('Sức khỏe', '2026-12-08', 'Cốt Lạc Dưỡng Sinh – Rượu xoa bóp thảo dược', 'Dùng ngoài da, kết hợp xoa bóp ở vùng hay căng mỏi. 108.000 đ/chai 100 ml.', 'sk-san-pham.html#ruou-xoa-bop', 'cot-lac-duong-sinh-800.webp', 'cot-lac-duong-sinh.jpg')


# Đường mía thảo dược dưỡng sinh: bài + ảnh Thầy gửi 08/12/2026 (nguyên văn, chỉ sắp trình bày).
# Ảnh gốc anh-goc/san-pham/duong-mia-goc-thay-gui.png (ảnh minh họa, tre trúc làm nền).
DM_PHAN = [
    ('1. Thành phần sản phẩm',
     '<p>Theo thông tin từ nhà cung cấp, sản phẩm gồm các thành phần:</p>' + _dm_ds([
        '<b>Mật mía:</b> Nguyên liệu tạo vị ngọt tự nhiên, có hương vị đặc trưng của mía.',
        '<b>Hà thủ ô:</b> Dược liệu được sử dụng trong Y học cổ truyền, cần được xác định rõ dạng chế biến và tiêu chuẩn an toàn.',
        '<b>Gừng:</b> Nguyên liệu quen thuộc trong ẩm thực và dưỡng sinh truyền thống.',
        '<b>Vỏ sò:</b> Thành phần cần xác minh nguồn gốc, dạng chế biến và tiêu chuẩn dùng trong thực phẩm.',
        '<b>Muối biển thô:</b> Thành phần tạo vị và bổ sung khoáng chất.'])
     + '<p class="sp-bai__ghi"><b>Lưu ý:</b> Thành phần trên được ghi nhận theo thông tin giới thiệu sản phẩm. Hàm lượng từng nguyên liệu, tỷ lệ phối hợp và quy trình chế biến cần được nhà sản xuất xác nhận.</p>'),
    ('2. Giá trị trong thực dưỡng truyền thống',
     '<p>Sản phẩm được giới thiệu dựa trên sự kết hợp giữa nguyên liệu từ mía và thảo dược.</p>'
     '<p>Trong quan niệm dưỡng sinh, việc lựa chọn thực phẩm cần chú trọng sự đa dạng, tính phù hợp với thể trạng và cách sử dụng điều độ.</p>'
     '<p>Một số điểm đáng quan tâm:</p>' + _dm_ds([
        'Mật mía tạo vị ngọt và cung cấp năng lượng.',
        'Gừng là nguyên liệu thường dùng trong các món ăn, thức uống truyền thống.',
        'Hà thủ ô là dược liệu có lịch sử sử dụng trong YHCT nhưng không đồng nghĩa với việc mọi chế phẩm chứa Hà thủ ô đều an toàn.',
        'Vỏ sò và muối biển cần được kiểm soát chất lượng, độ tinh khiết và hàm lượng.'])
     + '<p class="sp-bai__ghi">Sản phẩm không được xem là phương pháp điều trị bệnh lý hoặc sản phẩm thay thế chế độ dinh dưỡng cân bằng.</p>'),
    ('3. Cách sử dụng',
     '<p>Theo hướng dẫn được cung cấp từ nhà sản xuất:</p>' + _dm_ds([
        'Lấy 2–3 viên sản phẩm cho vào cốc.',
        'Thêm nước nóng và khuấy đều.',
        'Sử dụng sau khi đã xác minh liều lượng, thành phần và hướng dẫn an toàn trên nhãn sản phẩm.'])
     + '<p class="sp-bai__ghi">Không tự ý tăng lượng sử dụng hoặc dùng kéo dài chỉ vì quan niệm thảo dược tự nhiên luôn an toàn.</p>'),
    ('4. Những ai cần thận trọng?',
     '<p>Để sử dụng sản phẩm có trách nhiệm, cần lưu ý:</p>' + _dm_ds([
        'Người mắc bệnh đái tháo đường hoặc đang kiểm soát đường huyết cần đặc biệt chú ý lượng đường từ mật mía.',
        'Người mắc bệnh gan hoặc từng có tổn thương gan cần tránh tự ý sử dụng chế phẩm chứa Hà thủ ô.',
        'Người đang dùng thuốc điều trị bệnh mạn tính nên hỏi ý kiến nhân viên y tế trước khi sử dụng.',
        'Phụ nữ mang thai, cho con bú và người có cơ địa dị ứng cần được tư vấn trước khi dùng.',
        'Không sử dụng sản phẩm thay thế thuốc điều trị hoặc chế độ ăn dành riêng cho người bệnh.'])),
    ('5. Bảo quản sản phẩm',
     '<p>Theo thông tin trên tài liệu giới thiệu:</p>' + _dm_ds([
        'Bảo quản trong ngăn mát tủ lạnh.',
        'Thời hạn sử dụng được ghi là 6 tháng kể từ ngày sản xuất.',
        'Kiểm tra bao bì, hạn sử dụng và tình trạng sản phẩm trước khi dùng.'])
     + '<p>Thực hiện theo nhãn chính thức của nhà sản xuất nếu có hướng dẫn khác.</p>'),
    ('6. Quan điểm lựa chọn thực phẩm tại Đức Nghiêm Trí',
     '<p>Chúng tôi tin rằng chăm sóc sức khỏe không bắt đầu từ việc tìm kiếm một sản phẩm có thật nhiều công dụng, mà bắt đầu từ sự hiểu biết về nhu cầu thực sự của cơ thể.</p>'
     '<p>Một sản phẩm có nguồn gốc tự nhiên vẫn cần được đánh giá dựa trên thành phần, chất lượng, liều lượng và mức độ an toàn.</p>'
     '<p>Không phải cứ thảo dược là phù hợp với tất cả mọi người. Không phải cứ thực phẩm truyền thống là có thể sử dụng tùy ý.</p>'
     '<p>Đức Nghiêm Trí hướng đến việc chia sẻ kiến thức thực dưỡng có chọn lọc, khuyến khích mỗi người biết đọc thành phần, hiểu cơ địa và lựa chọn thực phẩm bằng sự tỉnh thức.</p>'
     '<p class="sp-bai__cham">Ăn uống có hiểu biết – Chăm sóc có phương pháp – Sống thuận tự nhiên.</p>'),
]

SP_TOM_DUONG_MIA = ('<h4 class="sp-tom__td">Thành phần</h4>'
                    + chip_luoi([('tra', 'Mật mía'), ('la', 'Hà thủ ô'), ('coi-chay', 'Gừng'), ('hat', 'Vỏ sò'), ('song-lanh', 'Muối biển thô')])
                    + '<h4 class="sp-tom__td">Cách dùng</h4>'
                    + buoc_ngang([('2–3 viên', 'Cho vào cốc.'), ('Nước nóng', 'Thêm nước nóng, khuấy đều.'), ('Theo nhãn', 'Không tự ý tăng lượng.')])
                    + _sp_luu_y(DM_PHAN, '4.'))

SP_DUONG_MIA = sp_gon('duong-mia', '', '''<figure class="sp-bai__anh"><picture>
    <source type="image/webp" srcset="assets/img/duong-mia-thao-duoc-800.webp 800w, assets/img/duong-mia-thao-duoc-1400.webp 1400w" sizes="(max-width:1200px) 100vw, 1160px">
    <img src="assets/img/duong-mia-thao-duoc.jpg" width="1672" height="941" loading="lazy" alt="Đĩa đường mía thảo dược cắt viên, bên cạnh mía, gừng, lát hà thủ ô, vỏ sò và muối biển trên bàn gỗ, nền tre trúc"></picture></figure>''', '06.2', 'Đường mía thảo dược dưỡng sinh Nhà Trúc',
    'Vị ngọt tự nhiên – Gìn giữ nếp sống thuận tự nhiên',
    'Mật mía kết hợp Hà thủ ô, gừng, vỏ sò và muối biển thô theo hướng thực dưỡng truyền thống: một lựa chọn tạo vị ngọt cho người quan tâm đến nguyên liệu tự nhiên và lối sống dưỡng sinh. Pha 2–3 viên với nước nóng.',
    '185.000 đ/kg', 'túi 1 kg',
    '''<dl class="sp-the__tt sp-bai__cb">
      <dt>Khối lượng</dt><dd>1 kg/túi</dd>
      <dt>Hạn sử dụng</dt><dd>6 tháng</dd>
      <dt>Bảo quản</dt><dd>Tốt nhất trong ngăn mát</dd>
      <dt>Giá</dt><dd><b>185.000 đ/kg</b></dd>
    </dl>''' + SP_TOM_DUONG_MIA + '''<p>Đường mía thảo dược dưỡng sinh là sản phẩm kết hợp mật mía cùng một số nguyên liệu có nguồn gốc tự nhiên như Hà thủ ô, gừng, vỏ sò và muối biển thô. Sản phẩm được giới thiệu theo hướng thực dưỡng truyền thống, mang đến một lựa chọn tạo vị ngọt cho những người quan tâm đến nguyên liệu tự nhiên và lối sống dưỡng sinh.</p>
    <p>Trong văn hóa ẩm thực phương Đông, mía và gừng là những nguyên liệu quen thuộc. Khi kết hợp cùng các thành phần thảo dược, chúng tạo nên một sản phẩm có hương vị riêng, gợi nhớ cách chế biến thực phẩm truyền thống.</p>
    <p>Tại Đức Nghiêm Trí, chúng tôi quan tâm không chỉ đến thành phần của một sản phẩm mà còn đến nguồn gốc, cách chế biến, chất lượng và sự phù hợp với người sử dụng.</p>''' + _sp_toan([x for x in DM_PHAN if not x[0].startswith('4.')]),
    '<p class="sp-bai__ky"><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</span></p>')
dang('Sức khỏe', '2026-12-08', 'Đường mía thảo dược dưỡng sinh Nhà Trúc', 'Vị ngọt tự nhiên theo hướng thực dưỡng truyền thống. 185.000 đ/kg.', 'sk-san-pham.html#duong-mia', 'duong-mia-thao-duoc-800.webp', 'duong-mia-thao-duoc.jpg')


# Siro Atiso đỏ dưỡng sinh Nhà Trúc: bài + poster Thầy gửi 11/12/2026 (nguyên văn, chỉ sắp trình bày).
# Ảnh gốc anh-goc/san-pham/siro-atiso-do-goc-thay-gui.png.
AT_PHAN = [
    ('1. Atiso đỏ – Giá trị từ sắc đỏ thiên nhiên',
     '<p>Atiso đỏ (Hibiscus sabdariffa), còn được gọi là bụp giấm, là loại thực vật nhiệt đới được sử dụng phổ biến trong ẩm thực và đồ uống truyền thống.</p>'
     '<p>Đài hoa Atiso đỏ chứa nhiều hợp chất thực vật có giá trị, đáng chú ý là:</p>' + _dm_ds([
        '<b>Anthocyanin:</b> Nhóm sắc tố thực vật tạo nên màu đỏ đặc trưng, có hoạt tính chống oxy hóa.',
        '<b>Polyphenol và flavonoid:</b> Những hợp chất thực vật được quan tâm trong các nghiên cứu về sức khỏe.',
        '<b>Acid hữu cơ:</b> Góp phần tạo nên vị chua thanh tự nhiên đặc trưng của Atiso đỏ.'])
     + '<p class="sp-bai__ghi">Một số nghiên cứu trên người cho thấy chế phẩm Atiso đỏ có tiềm năng hỗ trợ cải thiện một số chỉ số huyết áp và chuyển hóa. Tuy nhiên, bằng chứng còn hạn chế và kết quả nghiên cứu không thể mặc nhiên áp dụng cho mọi sản phẩm siro thủ công.</p>'),
    ('2. Ba nguyên liệu – Một tinh thần thuận tự nhiên', _dm_ds([
        '<b>Atiso đỏ:</b> Nguyên liệu chủ đạo tạo nên sắc đỏ và hương vị đặc trưng.',
        '<b>Đường mía thô:</b> Tạo vị ngọt, cân bằng vị chua của Atiso đỏ.',
        '<b>Muối thô:</b> Thành phần phối hợp trong công thức chế biến, góp phần hoàn thiện hương vị.'])
     + '<p>Ba nguyên liệu được kết hợp theo phương pháp chế biến thủ công của Nhà Trúc.</p>'),
    ('3. Cách thưởng thức',
     '<p>Có thể pha siro với nước lọc hoặc nước ấm tùy sở thích.</p>' + _dm_ds([
        'Pha loãng với nước để tạo thức uống giải khát.',
        'Dùng cùng đá khi muốn thưởng thức vị chua ngọt mát lành.',
        'Có thể kết hợp với một lát chanh hoặc lá bạc hà để tăng hương vị.'])
     + '<p class="sp-bai__ghi">Nên sử dụng lượng vừa phải và tính cả lượng đường từ siro trong khẩu phần ăn hằng ngày.</p>'),
    ('4. Thông tin sản phẩm', _dm_ds([
        'Tên sản phẩm: Siro Atiso đỏ dưỡng sinh Nhà Trúc.',
        'Thương hiệu: Nhà Trúc.',
        'Đơn vị giới thiệu: Đức Nghiêm Trí – Thầy Nhơn.',
        'Thành phần: Atiso đỏ, đường mía thô tự nhiên, muối thô.',
        'Quy cách: Hũ 500g.',
        'Giá bán: 550.000 đồng/hũ.',
        'Phương pháp chế biến: Thủ công.'])),
    ('5. Một lưu ý nhỏ khi sử dụng',
     '<p>Atiso đỏ là thực phẩm có thể sử dụng trong chế độ ăn uống thông thường, nhưng không phải thuốc điều trị bệnh.</p>'
     '<p>Người có huyết áp thấp, người đang sử dụng thuốc điều trị huyết áp hoặc thuốc hạ đường huyết nên tham khảo ý kiến nhân viên y tế nếu muốn sử dụng thường xuyên. Phụ nữ mang thai và cho con bú nên thận trọng.</p>'
     '<p>Sản phẩm có sử dụng đường mía nên người mắc đái tháo đường cần đặc biệt lưu ý lượng đường tiêu thụ.</p>'),
    ('6. Thông điệp từ Đức Nghiêm Trí',
     '<p>Chúng tôi tin rằng chăm sóc sức khỏe không nhất thiết phải bắt đầu từ những điều phức tạp.</p>'
     '<p>Đôi khi, đó là sự lựa chọn một nguyên liệu tốt, một thức uống phù hợp, một bữa ăn cân bằng và sự hiểu biết về chính cơ thể mình.</p>'
     '<p>Nhà Trúc lựa chọn con đường làm sản phẩm thủ công, trân trọng nguyên liệu tự nhiên và gửi gắm sự chỉn chu trong từng hũ siro.</p>'
     '<p class="sp-bai__cham">Nhà Trúc – Chắt lọc từ thiên nhiên, gửi trao sự an lành.</p>'),
]

SP_TOM_ATISO = ('<h4 class="sp-tom__td">Thành phần</h4>'
                + chip_luoi([('sen', 'Atiso đỏ'), ('tra', 'Đường mía thô'), ('song-lanh', 'Muối thô')], 'chip-luoi--3')
                + '<h4 class="sp-tom__td">Cách thưởng thức</h4>'
                + buoc_ngang([('Pha loãng', 'Với nước lọc hoặc nước ấm.'), ('Thêm đá', 'Vị chua ngọt mát lành.'), ('Chanh, bạc hà', 'Một lát chanh hoặc lá bạc hà.')])
                + _sp_luu_y(AT_PHAN, '5.'))

SP_ATISO = sp_gon('atiso-do', 'sp-bai--doc', '''<figure class="sp-bai__anh"><picture>
    <source type="image/webp" srcset="assets/img/siro-atiso-do-600.webp 600w, assets/img/siro-atiso-do-1024.webp 1024w" sizes="(max-width:600px) 100vw, 480px">
    <img src="assets/img/siro-atiso-do.jpg" width="1024" height="1536" loading="lazy" alt="Hũ Siro Atiso đỏ dưỡng sinh Nhà Trúc nắp giấy buộc dây, bên đài hoa Atiso đỏ, khúc mía và bát muối thô trên nia tre"></picture></figure>''', '06.3', 'Siro Atiso đỏ dưỡng sinh Nhà Trúc',
    'Vị chua thanh từ thiên nhiên – Chắt lọc bằng sự tận tâm',
    'Siro thủ công từ đài hoa Atiso đỏ, đường mía thô và muối thô: màu đỏ ruby tự nhiên, vị chua thanh hòa vị ngọt dịu. Pha với nước lọc hoặc nước ấm làm thức uống giải khát.',
    '550.000 đ/hũ', 'hũ 500 g',
    '''<dl class="sp-the__tt sp-bai__cb">
      <dt>Quy cách</dt><dd>Hũ 500 g</dd>
      <dt>Chế biến</dt><dd>Thủ công</dd>
      <dt>Giá</dt><dd><b>550.000 đ/hũ</b></dd>
    </dl>''' + SP_TOM_ATISO + '''<p>Sản phẩm dưỡng sinh thuộc hệ sinh thái Đức Nghiêm Trí.</p>
    <p>Có những giá trị chăm sóc sức khỏe không đến từ sự cầu kỳ, mà bắt đầu từ việc lựa chọn những nguyên liệu tự nhiên và trân trọng từng công đoạn chế biến.</p>
    <p>Siro Atiso đỏ dưỡng sinh Nhà Trúc được hình thành từ tinh thần ấy.</p>
    <p>Sản phẩm được lựa chọn và chế biến hoàn toàn thủ công từ những nguyên liệu thuần tự nhiên, kết hợp giữa đài hoa Atiso đỏ, đường mía thô tự nhiên và muối thô.</p>
    <p>Qua quá trình chế biến tỉ mỉ, những nguyên liệu mộc mạc được kết hợp để tạo nên một sản phẩm siro có màu đỏ ruby tự nhiên, vị chua thanh đặc trưng của Atiso đỏ, hòa quyện cùng vị ngọt dịu của đường mía.</p>
    <p>Đây không đơn thuần là một thức uống giải khát, mà còn là một lựa chọn nhỏ trong lối sống hướng đến thực phẩm tự nhiên và sự chăm sóc sức khỏe có ý thức.</p>''' + _sp_toan([x for x in AT_PHAN if not x[0].startswith('5.')]),
    '<p class="sp-bai__ky"><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Sản phẩm dưỡng sinh trong hệ sinh thái Đức Nghiêm Trí.</span></p>')
dang('Sức khỏe', '2026-12-11', 'Siro Atiso đỏ dưỡng sinh Nhà Trúc', 'Siro thủ công vị chua thanh, màu đỏ ruby tự nhiên. 550.000 đ/hũ 500 g.', 'sk-san-pham.html#atiso-do', 'siro-atiso-do-600.webp', 'siro-atiso-do.jpg')


# Thanh lọc toàn diện: bài + poster Thầy gửi 11/12/2026 (nguyên văn, chỉ sắp trình bày). Poster có ảnh Thầy, Thầy tự gửi.
# Ảnh gốc anh-goc/dich-vu/thanh-loc-toan-dien-goc-thay-gui.png.
def _tl_ds(ds):
    return '<ul class="ds">' + ''.join(f'<li>{x}</li>' for x in ds) + '</ul>'


TL_PHAN = [
    ('I. Thời gian và hình thức', _tl_ds([
        '<b>Thời gian:</b> Từ 7 đến 30 ngày.',
        '<b>Hình thức:</b> Chăm sóc tập trung tại cơ sở hoặc theo dõi có hướng dẫn tùy điều kiện chuyên môn và tình trạng sức khỏe.',
        '<b>Đối tượng:</b> Người trưởng thành có nhu cầu điều chỉnh lối sống, dinh dưỡng, tiêu hóa và phục hồi thể trạng.',
        '<b>Phương pháp:</b> Cá nhân hóa theo thể trạng, tiền sử sức khỏe và khả năng đáp ứng của từng người.'])),
    ('II. Lộ trình 3 giai đoạn',
     '<h5>Giai đoạn 1 – Điều chỉnh và thanh lọc</h5><p><i>Thời gian dự kiến: 1–5 ngày</i></p>'
     '<p>Đây là giai đoạn chuẩn bị và giảm tải cho cơ thể trước khi bước vào chương trình chăm sóc chuyên sâu.</p><p>Các hoạt động gồm:</p>' + _tl_ds([
        'Đánh giá thể trạng, tiền sử bệnh lý và thói quen sinh hoạt.',
        'Điều chỉnh chế độ ăn uống, giảm thực phẩm chế biến sẵn và những yếu tố bất lợi.',
        'Xây dựng chế độ dinh dưỡng phù hợp với khả năng tiêu hóa.',
        'Hướng dẫn uống nước, nghỉ ngơi, vận động nhẹ và điều hòa hơi thở.',
        'Chăm sóc tiêu hóa và hỗ trợ duy trì chức năng sinh lý tự nhiên của cơ thể.'])
     + '<p><b>Mục tiêu:</b> Tạo nền tảng ổn định, giúp cơ thể thích nghi với những thay đổi trước khi chuyển sang giai đoạn tiếp theo.</p>'
     '<h5>Giai đoạn 2 – Chăm sóc và phục hồi chuyên sâu</h5><p><i>Thời gian: Cá nhân hóa theo liệu trình</i></p>'
     '<p>Đây là giai đoạn trọng tâm của chương trình.</p>'
     '<p>Dựa trên kết quả đánh giá sức khỏe, chuyên gia sẽ lựa chọn phương pháp chăm sóc phù hợp. Trong những trường hợp đủ điều kiện, có thể cân nhắc phương pháp nhịn ăn có giám sát chuyên môn.</p>'
     '<p>Chương trình quan tâm đến cơ chế Autophagy (tự thực bào) – một quá trình sinh học giúp tế bào phân giải và tái chế những thành phần bên trong tế bào.</p>'
     '<p>Bên cạnh đó, người tham gia được hướng dẫn:</p>' + _tl_ds([
        'Theo dõi tình trạng sức khỏe và khả năng đáp ứng của cơ thể.',
        'Chăm sóc tiêu hóa và cân bằng dinh dưỡng.',
        'Thực hành thiền, hơi thở và thư giãn.',
        'Vận động dưỡng sinh phù hợp.',
        'Nghỉ ngơi và điều chỉnh nhịp sinh hoạt.'])
     + '<p class="sp-bai__ghi"><b>Lưu ý:</b> Nhịn ăn không phải phương pháp bắt buộc cho tất cả mọi người. Việc áp dụng phải có chỉ định, sàng lọc chống chỉ định và theo dõi y tế phù hợp. Không tự ý nhịn ăn kéo dài tại nhà.</p>'
     '<h5>Giai đoạn 3 – Hòa nhập và tái lập dinh dưỡng</h5><p><i>Thời gian: Theo tình trạng và mức độ phục hồi</i></p>'
     '<p>Sau giai đoạn điều chỉnh ăn uống hoặc nhịn ăn có giám sát, cơ thể cần được đưa trở lại chế độ dinh dưỡng một cách phù hợp.</p>'
     '<p>Đây là giai đoạn rất quan trọng, không đơn thuần là ăn uống trở lại mà còn là quá trình xây dựng nền tảng chăm sóc sức khỏe lâu dài.</p>'
     '<p>Nội dung thực hiện:</p>' + _tl_ds([
        'Hướng dẫn ăn trở lại theo từng bước phù hợp.',
        'Lựa chọn thực phẩm dễ tiêu hóa, cân đối năng lượng và dưỡng chất.',
        'Hướng dẫn chuẩn bị các món ăn dưỡng sinh tại nhà.',
        'Điều chỉnh khẩu phần, thời gian ăn và thói quen tiêu hóa.',
        'Xây dựng chế độ vận động, nghỉ ngơi, thiền và hơi thở.',
        'Hướng dẫn duy trì lối sống thuận tự nhiên sau khi kết thúc chương trình.'])
     + '<p><b>Mục tiêu:</b> Giúp người tham gia từng bước trở lại nhịp sinh hoạt bình thường, xây dựng thói quen ăn uống và chăm sóc sức khỏe bền vững.</p>'),
    ('III. Những giá trị cốt lõi của chương trình',
     '<p>Thanh lọc toàn diện không chỉ tập trung vào chế độ ăn uống mà còn tiếp cận sức khỏe trên nhiều phương diện:</p><ol class="ds">'
     '<li><b>Thân:</b> Dinh dưỡng, tiêu hóa, vận động, nghỉ ngơi và chăm sóc cơ thể.</li>'
     '<li><b>Hơi thở:</b> Thực hành thở tự nhiên, thư giãn và điều hòa nhịp sinh hoạt.</li>'
     '<li><b>Tâm:</b> Thiền định, quan sát thân tâm và giảm căng thẳng.</li>'
     '<li><b>Lối sống:</b> Hình thành thói quen ăn uống, vận động và sinh hoạt phù hợp.</li></ol>'
     '<p>Chúng tôi không hướng đến những lời hứa chữa khỏi bệnh hay kết quả thần kỳ trong vài ngày. Điều quan trọng là giúp mỗi người hiểu cơ thể, biết chăm sóc bản thân và từng bước xây dựng nền tảng sức khỏe chủ động.</p>'),
    ('IV. Đối tượng tham gia',
     '<p>Chương trình có thể được tư vấn cho:</p>' + _tl_ds([
        'Người muốn điều chỉnh chế độ ăn uống và sinh hoạt.',
        'Người có thói quen ăn uống thiếu cân bằng.',
        'Người muốn cải thiện chất lượng giấc ngủ và thể trạng.',
        'Người có vấn đề tiêu hóa cần được đánh giá và chăm sóc phù hợp.',
        'Người mong muốn thực hành dưỡng sinh, thiền và chăm sóc sức khỏe tự nhiên.'])
     + '<p class="sp-bai__ghi">Đối với người có bệnh lý mạn tính, sức khỏe suy yếu, đang sử dụng thuốc hoặc có bệnh lý phức tạp, cần được bác sĩ đánh giá trước khi tham gia. Chương trình không thay thế chẩn đoán, điều trị y khoa hoặc thuốc đang được kê đơn.</p>'),
    ('V. Quy trình tham gia', _tl_ds([
        '<b>Bước 1 – Đăng ký tư vấn:</b> Trao đổi về mục tiêu, nhu cầu và tình trạng sức khỏe.',
        '<b>Bước 2 – Thăm khám, đánh giá:</b> Xem xét tiền sử bệnh lý, thuốc đang sử dụng, thể trạng và các yếu tố nguy cơ.',
        '<b>Bước 3 – Xây dựng liệu trình:</b> Lựa chọn thời gian 7–30 ngày và phương pháp chăm sóc phù hợp.',
        '<b>Bước 4 – Thực hiện chương trình:</b> Theo dõi, hướng dẫn và điều chỉnh trong suốt quá trình.',
        '<b>Bước 5 – Hòa nhập:</b> Hướng dẫn dinh dưỡng, vận động và duy trì thói quen chăm sóc sức khỏe tại nhà.'])),
    ('VI. Chi phí chương trình',
     '<p><b>Trọn gói: 7.500.000 – 10.000.000 VNĐ/người</b></p><p>Mức phí được xác định sau khi tư vấn trực tiếp, căn cứ vào:</p>' + _tl_ds([
        'Thời gian tham gia: 7–30 ngày.',
        'Tình trạng sức khỏe và nhu cầu chăm sóc.',
        'Hình thức theo dõi và chăm sóc phù hợp.'])
     + '<p>Chi phí được thống nhất trước khi bắt đầu liệu trình. Không thu thêm chi phí dịch vụ ngoài gói đã thống nhất.</p>'),
    ('VII. Đăng ký tư vấn',
     '<p>Mỗi cơ thể có một nền tảng sức khỏe và khả năng thích nghi khác nhau. Vì vậy, chúng tôi không áp dụng một công thức thanh lọc chung cho tất cả mọi người.</p>'
     '<p>Hãy bắt đầu bằng việc hiểu rõ tình trạng sức khỏe của mình.</p>'),
]

def goi_tt(ds):
    """Dải 3 thông tin nhận diện gói: [(biểu tượng, nhãn, giá trị)]."""
    return '<ul class="goi__tt">' + ''.join(f'<li>{bt(ic, "bt")}<span><small>{n}</small><b>{v}</b></span></li>' for ic, n, v in ds) + '</ul>'


SP_THANH_LOC = sp_gon('toan-dien', 'sp-bai--poster goi goi--sau', '''<figure class="sp-bai__anh"><picture>
    <source type="image/webp" srcset="assets/img/thanh-loc-toan-dien-600.webp 600w, assets/img/thanh-loc-toan-dien-1199.webp 1199w" sizes="(max-width:760px) 100vw, 720px">
    <img src="assets/img/thanh-loc-toan-dien.jpg" width="1199" height="1312" loading="lazy" alt="Poster chương trình Thanh lọc toàn diện của Đức Nghiêm Trí: lộ trình 3 giai đoạn, thời gian 7–30 ngày, chi phí trọn gói 7.500.000–10.000.000 VNĐ"></picture></figure>''',
    '01', 'Thanh lọc toàn diện',
    'Chương trình chăm sóc – thanh lọc – phục hồi sức khỏe thuận tự nhiên',
    'Chương trình 7–30 ngày, lộ trình 3 giai đoạn: Điều chỉnh và thanh lọc · Chăm sóc và phục hồi chuyên sâu · Hòa nhập và tái lập dinh dưỡng. Kết hợp Y học cổ truyền, Naturopathy, dưỡng sinh, dinh dưỡng, vận động nhẹ nhàng, thiền và hơi thở. Mỗi người được thăm khám, đánh giá và tư vấn trước khi chọn liệu trình.',
    '', '',
    '''<p>Có những lúc cơ thể cần được nghỉ ngơi, điều chỉnh lại nhịp sinh hoạt, dinh dưỡng và những thói quen đã tích tụ qua nhiều năm.</p>
    <p>Thanh lọc toàn diện là chương trình chăm sóc sức khỏe chuyên sâu, được xây dựng theo hướng tiếp cận tự nhiên, kết hợp kiến thức Y học cổ truyền, Naturopathy, dưỡng sinh, dinh dưỡng, vận động nhẹ nhàng và thực hành thiền – hơi thở.</p>
    <p>Chương trình hướng đến việc giảm tải những thói quen sinh hoạt bất lợi, hỗ trợ chức năng tiêu hóa, xây dựng lại nền tảng dinh dưỡng và tạo điều kiện để cơ thể duy trì các cơ chế điều hòa, tái tạo tự nhiên.</p>
    <p>Mỗi người sẽ được thăm khám, đánh giá và tư vấn trước khi lựa chọn thời gian cũng như phương pháp chăm sóc phù hợp.</p>''' + _sp_toan(TL_PHAN),
    '<p class="sp-bai__ky"><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Hướng dẫn: Thầy Nhơn · Điện thoại: 0915.472.315</span><span>Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</span></p>',
    nhan='Gói 1 · Chuyên sâu',
    the=goi_tt([('lich', 'Thời gian', '7–30 ngày'), ('nguoi', 'Hình thức', 'Tại cơ sở hoặc theo dõi'), ('am-duong', 'Trọng tâm', 'Thân · Hơi thở · Tâm · Lối sống')]),
    mua=f'''<div class="sp-bai__mua">
      <p>Chi phí trọn gói <b>7.500.000 – 10.000.000 đ/người</b>, xác định sau khi tư vấn trực tiếp, thống nhất trước khi bắt đầu, không thu thêm ngoài gói.</p>
      <div class="nhom-nut"><a class="nut" href="dat-lich.html">Đăng ký tư vấn</a><a class="nut vien" href="tel:0915472315">Gọi 0915.472.315</a></div>
    </div>''',
    luu='Lưu ý: nhịn ăn không bắt buộc với mọi người, chỉ áp dụng khi có chỉ định, sàng lọc chống chỉ định và theo dõi y tế. Không tự ý nhịn ăn kéo dài tại nhà. Người có bệnh mạn tính hoặc đang dùng thuốc cần được bác sĩ đánh giá trước.',
    nut_ct='Xem chi tiết chương trình')
dang('Sức khỏe', '2026-12-11', 'Thanh lọc toàn diện', 'Gói chuyên sâu 7–30 ngày, lộ trình 3 giai đoạn, cá nhân hóa sau thăm khám.', 'sk-thai-doc.html#toan-dien', 'cong-kg/thai-doc.webp', 'cong-kg/thai-doc.jpg')

# Gói 2 · Thanh lọc Gan – Đường ruột: bài + poster Thầy gửi 11/12/2026 (nguyên văn, chỉ sắp trình bày).
# Ảnh gốc anh-goc/dich-vu/thanh-loc-gan-duong-ruot-goc-thay-gui.png (poster có ảnh Thầy, Thầy tự gửi).
# Nhận diện hai gói (Thầy 11/12): Gói 1 Chuyên sâu = màu vàng (goi--sau), Gói 2 Linh hoạt = màu xanh ngọc (goi--nhe).
GL_PHAN = [
    ('1. Giới thiệu chương trình',
     '<p>Trong cuộc sống hiện đại, thói quen ăn uống thiếu cân bằng, sử dụng nhiều thực phẩm chế biến sẵn, ăn tối muộn, ít vận động và căng thẳng kéo dài có thể ảnh hưởng đến hoạt động của hệ tiêu hóa và sức khỏe chuyển hóa.</p>'
     '<p>Không phải ai cũng có điều kiện dành 7–30 ngày để tham gia một chương trình thanh lọc chuyên sâu. Đặc biệt, với người đang đi làm, việc thay đổi hoàn toàn chế độ sinh hoạt đôi khi rất khó thực hiện.</p>'
     '<p>Xuất phát từ nhu cầu đó, Đức Nghiêm Trí xây dựng chương trình Thanh lọc Gan – Đường ruột, một liệu trình chăm sóc sức khỏe thuận tự nhiên, có thể kết hợp với nhịp sống và công việc hằng ngày.</p>'
     '<p>Chương trình tập trung vào việc điều chỉnh dinh dưỡng ban ngày, tạo khoảng nghỉ ăn uống vào buổi tối, kết hợp sử dụng thức uống thảo dược và nước ép tự nhiên theo hướng dẫn chuyên môn.</p>'
     '<p>Mục tiêu là giúp người tham gia hình thành thói quen ăn uống hợp lý, chăm sóc hệ tiêu hóa và chủ động bảo vệ sức khỏe lâu dài.</p>'),
    ('2. Thời gian thực hiện', _tl_ds([
        '<b>Thời gian:</b> Từ 1–14 ngày.',
        '<b>Hình thức:</b> Chăm sóc và theo dõi theo liệu trình cá nhân.',
        '<b>Phương pháp:</b> Điều chỉnh dinh dưỡng ban ngày kết hợp thức uống thảo dược vào buổi tối.',
        '<b>Đối tượng:</b> Người trưởng thành có nhu cầu điều chỉnh thói quen ăn uống và chăm sóc sức khỏe tiêu hóa.'])),
    ('3. Lộ trình thanh lọc 3 bước',
     '<h5>Bước 1 – Điều chỉnh dinh dưỡng ban ngày</h5>'
     '<p>Buổi sáng và buổi trưa, người tham gia vẫn duy trì chế độ ăn uống phù hợp với nhu cầu năng lượng và công việc.</p><p>Chuyên gia hướng dẫn:</p>' + _tl_ds([
        'Lựa chọn thực phẩm tự nhiên, cân bằng dinh dưỡng.',
        'Hạn chế thực phẩm chế biến sẵn, đồ ăn quá nhiều dầu mỡ và đường bổ sung.',
        'Điều chỉnh lượng thức ăn và thời gian ăn.',
        'Bổ sung nước phù hợp với thể trạng.',
        'Khuyến khích vận động nhẹ và duy trì thói quen sinh hoạt lành mạnh.'])
     + '<h5>Bước 2 – Chăm sóc buổi tối với thức uống tự nhiên</h5>'
     '<p>Lúc 20h30, người tham gia sử dụng thức uống chăm sóc buổi tối theo công thức và hướng dẫn riêng của chuyên gia.</p>'
     '<p>Thức uống được xây dựng từ các nguyên liệu tự nhiên như:</p>' + _tl_ds([
        'Thảo dược phù hợp.', 'Nước ép hoa quả.', 'Các thành phần thực vật được lựa chọn theo công thức của chương trình.'])
     + '<p>Tùy tình trạng sức khỏe, chuyên gia sẽ hướng dẫn thời điểm sử dụng, thành phần và lượng dùng phù hợp.</p>'
     '<p>Người tham gia có thể thực hiện khoảng nghỉ ăn uống vào buổi tối, không sử dụng thêm thức ăn đặc nếu phù hợp với thể trạng và phương án dinh dưỡng đã được tư vấn.</p>'
     '<p>Mục đích:</p>' + _tl_ds([
        'Hạn chế thói quen ăn tối quá muộn.', 'Điều chỉnh thời gian ăn uống.',
        'Hỗ trợ duy trì hoạt động tiêu hóa phù hợp.', 'Tạo điều kiện để cơ thể có khoảng nghỉ giữa các bữa ăn.'])
     + '<h5>Bước 3 – Theo dõi và duy trì</h5>'
     '<p>Trong suốt liệu trình, người tham gia được hướng dẫn theo dõi tình trạng cơ thể và điều chỉnh chế độ chăm sóc.</p><p>Các nội dung bao gồm:</p>' + _tl_ds([
        'Theo dõi khả năng tiêu hóa và đại tiện.', 'Quan sát chất lượng giấc ngủ.', 'Điều chỉnh chế độ ăn uống.',
        'Hướng dẫn lựa chọn thực phẩm phù hợp.', 'Xây dựng thói quen ăn uống và sinh hoạt bền vững sau chương trình.'])),
    ('4. Những ai phù hợp với chương trình?',
     '<p>Chương trình được thiết kế hướng đến:</p>' + _tl_ds([
        'Người đang đi làm, bận rộn và ít thời gian nghỉ dưỡng.', 'Người có thói quen ăn tối muộn.',
        'Người muốn điều chỉnh chế độ ăn uống thiếu cân bằng.', 'Người mong muốn chăm sóc sức khỏe tiêu hóa.',
        'Người muốn xây dựng thói quen ăn uống và sinh hoạt thuận tự nhiên.'])
     + '<p class="sp-bai__ghi">Người mắc bệnh gan, thận, đường tiêu hóa, đái tháo đường, người đang sử dụng thuốc hoặc có thể trạng suy yếu cần được đánh giá y tế trước khi tham gia. Chương trình không thay thế việc chẩn đoán và điều trị bệnh.</p>'),
    ('5. Ưu điểm của chương trình', _tl_ds([
        'Không cần nghỉ làm trong điều kiện sức khỏe cho phép.', 'Không phải thay đổi hoàn toàn chế độ ăn uống ban ngày.',
        'Có hướng dẫn dinh dưỡng và thức uống theo liệu trình.', 'Có chuyên gia theo dõi và tư vấn.',
        'Thời gian linh hoạt từ 1–14 ngày.', 'Hướng đến việc hình thành thói quen chăm sóc sức khỏe lâu dài.'])),
    ('6. Chi phí liệu trình',
     '<p><b>Trọn gói: 3.000.000 – 5.000.000 VNĐ</b></p><p>Chi phí được tư vấn căn cứ vào:</p>' + _tl_ds([
        'Thời gian thực hiện.', 'Tình trạng sức khỏe và nhu cầu chăm sóc.', 'Công thức thức uống và hình thức theo dõi phù hợp.'])
     + '<p>Chi phí được thống nhất trước khi bắt đầu. Không phát sinh thêm chi phí ngoài gói dịch vụ đã thỏa thuận.</p>'),
    ('7. Đăng ký tư vấn',
     '<p>Không nhất thiết phải chờ đến khi sức khỏe có vấn đề mới bắt đầu quan tâm đến cơ thể.</p>'
     '<p>Đôi khi, chăm sóc sức khỏe bắt đầu từ những thay đổi rất nhỏ: ăn uống đúng cách, nghỉ ngơi hợp lý và biết lắng nghe những tín hiệu của cơ thể.</p>'),
]

SP_GAN_RUOT = sp_gon('gan-duong-ruot', 'sp-bai--poster goi goi--nhe', '''<figure class="sp-bai__anh"><picture>
    <source type="image/webp" srcset="assets/img/thanh-loc-gan-duong-ruot-600.webp 600w, assets/img/thanh-loc-gan-duong-ruot-1199.webp 1199w" sizes="(max-width:760px) 100vw, 720px">
    <img src="assets/img/thanh-loc-gan-duong-ruot.jpg" width="1199" height="1312" loading="lazy" alt="Poster chương trình Thanh lọc Gan – Đường ruột của Đức Nghiêm Trí: lộ trình 3 bước, 1–14 ngày, chi phí 3.000.000–5.000.000 VNĐ"></picture></figure>''',
    '02', 'Thanh lọc Gan – Đường ruột',
    'Thanh lọc nhẹ nhàng – Linh hoạt – Phù hợp cho người bận rộn',
    'Ban ngày vẫn ăn uống bình thường theo hướng dẫn dinh dưỡng; buổi tối dùng thức uống thảo dược và nước ép tự nhiên theo công thức của chuyên gia; được theo dõi và điều chỉnh suốt liệu trình. Không cần nghỉ làm.',
    '', '',
    _sp_toan(GL_PHAN),
    '<p class="sp-bai__ky"><b>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</b><span>Hướng dẫn: Thầy Nhơn (Nguyễn Quý Nhơn) · Điện thoại tư vấn: 0915.472.315</span><span>Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</span></p>',
    nhan='Gói 2 · Linh hoạt',
    the=goi_tt([('lich', 'Thời gian', '1–14 ngày'), ('nguoi', 'Hình thức', 'Tại nhà, vẫn đi làm'), ('an-uong', 'Trọng tâm', 'Gan · tiêu hóa')]),
    mua=f'''<div class="sp-bai__mua">
      <p>Chi phí trọn gói <b>3.000.000 – 5.000.000 đ</b>, tư vấn theo thời gian và tình trạng sức khỏe, thống nhất trước khi bắt đầu, không phát sinh thêm.</p>
      <div class="nhom-nut"><a class="nut" href="dat-lich.html">Đăng ký tư vấn</a><a class="nut vien" href="tel:0915472315">Gọi 0915.472.315</a></div>
    </div>''',
    luu='Lưu ý: người mắc bệnh gan, thận, đường tiêu hóa, đái tháo đường, đang dùng thuốc hoặc thể trạng suy yếu cần được đánh giá y tế trước khi tham gia. Chương trình không thay thế chẩn đoán và điều trị bệnh.',
    nut_ct='Xem chi tiết chương trình')
dang('Sức khỏe', '2026-12-11', 'Thanh lọc Gan – Đường ruột', 'Gói linh hoạt 1–14 ngày, không cần nghỉ làm. 3.000.000 – 5.000.000 đ.', 'sk-thai-doc.html#gan-duong-ruot', 'cong-kg/thai-doc.webp', 'cong-kg/thai-doc.jpg')


# Bảng chọn gói đầu trang Thải độc: hai ô nhận diện, bấm xuống đúng gói.
GOI_CHON = f'''<section class="muc goi-chon-muc"><div class="khung"><div class="goi-chon hien-dan">
  <a class="goi-chon__o goi--sau" href="#toan-dien"><small>Gói 1 · Chuyên sâu</small><b>Thanh lọc toàn diện</b><span>7–30 ngày · tại cơ sở hoặc theo dõi có hướng dẫn</span><em>7,5 – 10 triệu đ</em></a>
  <a class="goi-chon__o goi--nhe" href="#gan-duong-ruot"><small>Gói 2 · Linh hoạt</small><b>Thanh lọc Gan – Đường ruột</b><span>1–14 ngày · tại nhà, không cần nghỉ làm</span><em>3 – 5 triệu đ</em></a>
</div></div></section>'''


def the_dien():
    return ''.join(
        f'<a class="the-dien hien-dan" href="{l}"><span class="the-dien__anh"><img src="assets/img/{a}" alt="" loading="lazy"></span>'
        f'<span class="the-dien__chu"><small>{sum(1 for c in CHUONG_TRINH if c[0] == n)} chương trình</small><b>{n}</b><p>{m}</p></span></a>'
        for n, a, m, l in NHOM)


def bia_sach(goc=''):
    return f'<div class="bia-sach" aria-hidden="true"><small>NGUYỄN QUÝ NHƠN</small><b>Âm dương<br>Yoga trị liệu<br>ứng dụng</b><img src="{goc}assets/logo-nyd-160.png" alt=""></div>'


def canh_ve_nha_tc():
    """Ảnh Về nhà trên trang chủ: 8 vòng sáng là liên kết sang trang Về nhà, mở đúng cánh cổng."""
    nut = ''.join(
        f'<a class="vn-nut" href="tam-nhanh-yoga.html#cong-{i+1}" style="--i:{i};left:{x/1448*100:.2f}%;top:{y/1086*100:.2f}%" '
        f'aria-label="Cánh cổng {i+1}: {TOM_TAT[i][0]} ({CONG[i][0]})"><span>{i+1}</span></a>'
        for i, (x, y) in enumerate(VI_TRI_ANH))
    return f'''<div class="vn-canh">
      <a href="ve-nha.html" tabindex="-1" aria-hidden="true"><img src="{ANH_VE_NHA}" srcset="{ANH_VE_NHA_NHO} 900w, {ANH_VE_NHA} 1448w" sizes="(max-width: 1240px) 100vw, 1200px" width="1448" height="1086" loading="lazy" decoding="async"
        alt="Bình minh bên hồ sen: cây đại thụ với tám vòng sáng dọc thân cây, mọi người ngồi thiền hướng về logo Hơi thở tỉnh thức"></a>
      {nut}
    </div>'''


# ================= TRANG CHỦ =================
def bia_tranh(anh, alt, h1, vung=(), them='', goc='', w=1199, h=1312, the='h1', ma='h1-trang', lop='', ca_tranh=False, phu=''):
    """Bìa trang bằng tranh Thầy gửi (tranh có sẵn chữ). Khuôn chung cho các trang con.
    anh: tên gốc trong assets/img/bia/ (cần anh.webp/.jpg, anh-900.webp, anh-dt.webp/.jpg).
    Máy tính: cả tranh, các ô trên tranh là nút bấm (vung = (href, nhãn, trái%, trên%, rộng%, cao%)).
    Điện thoại: phần đầu tranh (bản -dt) + khối them viết bằng HTML cho dễ đọc; trên máy tính khối them chỉ để máy đọc."""
    p = f'{goc}assets/img/bia/{anh}'
    if ca_tranh:  # Thầy 06/12/2026: điện thoại cũng xem CẢ tranh, sơ đồ đặt bổ trợ ngay dưới (hiện cả trên máy tính)
        lop = (lop + ' bia-tranh--ca').strip()
    nut = ''.join(f'<a class="bia-tranh__o" href="{h}" style="left:{x}%;top:{y}%;width:{w}%;height:{c}%"><span class="an-chu">{t}</span></a>' for h, t, x, y, w, c in vung)
    return f'''<section class="bia-tranh{' ' + lop if lop else ''}" aria-labelledby="{ma}">
  <{the} class="an-chu" id="{ma}">{h1}</{the}>
  <div class="bia-tranh__khung">
    <picture>{'' if ca_tranh else f'<source media="(max-width:760px)" type="image/webp" srcset="{p}-dt.webp"><source media="(max-width:760px)" srcset="{p}-dt.jpg">'}<source type="image/webp" srcset="{p}-900.webp 900w, {p}.webp {w}w" sizes="(max-width:1000px) 100vw, 960px"><img src="{p}.jpg" alt="{alt}" width="{w}" height="{h}"{' fetchpriority="high"' if the == 'h1' else ' loading="lazy" decoding="async"'}></picture>
    {nut}{phu}
  </div>
  {f'<div class="bia-tranh__them">{them}</div>' if them else ''}
</section>'''


# Thông tin mới trang chủ (Thầy 11/12/2026): mỗi khu một thẻ, TỰ chọn mục mới nhất từ sổ MOI (dang(...)).
# Trang chủ chỉ đặt chỗ <!--TIN_MOI-->; trang() điền vào lúc xuất trang, khi mọi mục đã đăng xong.
TIN_CD = ('Cộng đồng', '', 'Nhật ký cộng đồng', 'Những buổi học, buổi tu tập và hoạt động phụng sự gần đây.', 'cd-nhat-ky.html', 'cong-kg/nhat-ky.webp', 'cong-kg/nhat-ky.jpg')


def _ngay_vn(n):
    return '/'.join(reversed(n.split('-'))) if n else ''


def tin_moi():
    o = []
    for khu in ('Sức khỏe', 'Học viện', 'Cộng đồng'):
        ds = sorted((m for m in MOI if m[0] == khu), key=lambda m: (m[1], m[2]))
        t = (khu, ds[-1][1], *ds[-1][3:]) if ds else (TIN_CD if khu == 'Cộng đồng' else None)
        if not t:
            continue
        _, ngay, ten, mo, href, webp, jpg = t
        cd = ' data-tin-cd' if khu == 'Cộng đồng' else ''
        o.append(f'<li><a class="tin-moi__the hien-dan" href="{href}"{cd}>'
                 f'<span class="tin-moi__anh"><picture><source type="image/webp" srcset="assets/img/{webp}"><img src="assets/img/{jpg}" alt="" loading="lazy"></picture></span>'
                 f'<span class="tin-moi__chu"><small><b>{khu}</b>{" · " + _ngay_vn(ngay) if ngay else ""}</small><strong>{ten}</strong><span>{mo}</span><em>Xem →</em></span></a></li>')
    return ''.join(o)

LM_O = [('tinh-thuc/den-minh-tam.html', 'Thắp đèn Minh tâm', 2.4, 57.8, 47.1, 11.8),
        ('hoi-tho.html', 'Hơi thở tỉnh thức', 51, 57.8, 46.7, 11.8),
        ('y-nghia-logo.html', 'Giải mã hoa hướng dương', 2.4, 70.8, 47.1, 12),
        ('giai-ma.html', 'Đức Nghiêm Trí', 51, 70.8, 46.7, 12),
        ('phap-lanh.html', '108 Pháp Lành tu tập', 2.4, 84.1, 95.2, 10.3)]

# Tranh "01 · Lời mở · Hiểu mình · Biết chăm sóc · Sống tỉnh thức" (Thầy gửi 06/12/2026): thay đoạn chữ giới thiệu + 3 trụ (cả điện thoại).
# Logo cũ + "Tinh" thiếu dấu đã đổi sang hoa hướng dương (anh-goc/bia/sua_chu_hieu_minh.py). 3 thẻ + ảnh Thầy là nút.
LM_HM_O = [('hanh-trinh.html', 'Nguyễn Quý Nhơn · Đọc hành trình của tôi', 0, 12, 30, 30),
           ('ve-nha.html', 'Hiểu mình · Về nhà, thở và tự soi', 6.6, 43, 27, 36),
           ('phap-lanh.html', 'Biết chăm sóc · Thế giới Pháp Lành', 36, 43, 28, 36),
           ('tinh-thuc/mot-ngay.html', 'Sống tỉnh thức · Một ngày tỉnh thức', 65.3, 43, 28, 36)]
# Thầy 11/12/2026: bỏ logo + "01 · Lời mở" trên tranh, tiêu đề đưa lên cao (anh-goc/bia/nang_tieu_de_hieu_minh.py), tranh rộng hơn.
LM_HM_BIA = bia_tranh('hieu-minh', 'Tranh Lời mở: Nguyễn Quý Nhơn, pháp danh Đức Nghiêm Trí, áo blouse trắng giữa núi rừng lúc bình minh. Qua hơn bảy năm học tập và thực hành Y học cổ truyền, Yoga trị liệu cùng các phương pháp chăm sóc sức khỏe tự nhiên, đồng hành cùng hơn 1.000 người, tôi nhận ra rằng: sức khỏe bền vững bắt đầu từ sự hiểu biết và ý thức chăm sóc chính mình. Ba thẻ: Hiểu mình (hiểu cơ thể, cảm xúc, thói quen và những nhu cầu thật sự của bản thân), Biết chăm sóc (có kiến thức và phương pháp phù hợp để chủ động chăm sóc sức khỏe), Sống tỉnh thức (biết sống chậm lại, lắng nghe, cân bằng và có trách nhiệm với sức khỏe, cuộc sống)',
                      'Lời mở · Hiểu mình · Biết chăm sóc · Sống tỉnh thức', vung=LM_HM_O, the='h2', ma='loi-mo-tieu-de', lop='lm-hm-bia', ca_tranh=True)

# Thầy 11/12/2026: "không cần giữ nguyên tranh, chuyển hóa thành một trang đẹp hơn". Khối Lời mở dựng bằng HTML,
# ảnh cắt từ tranh cũ (anh-goc/bia/cat_loi_mo.py → assets/img/loi-mo/). Tranh LM_HM_BIA để dành, không dùng.
LM_THE = [('ve-nha.html', 'hieu-minh', 'Hiểu mình', 'Hiểu cơ thể, cảm xúc, thói quen và những nhu cầu thật sự của bản thân.', 'Về nhà · thở và tự soi'),
          ('phap-lanh.html', 'cham-soc', 'Biết chăm sóc', 'Có kiến thức và phương pháp phù hợp để chủ động chăm sóc sức khỏe.', 'Thế giới Pháp Lành'),
          ('tinh-thuc/mot-ngay.html', 'tinh-thuc', 'Sống tỉnh thức', 'Biết sống chậm lại, lắng nghe, cân bằng và có trách nhiệm với sức khỏe, cuộc sống.', 'Một ngày tỉnh thức')]

# ===== TRANH NỀN KHÔNG CHỮ + CHỮ HTML (Thầy gửi 18/12/2026) =====
# Tranh nền không chữ (anh-goc/bia/nen-khong-chu/, xuất bằng xuat.py). Chữ viết bằng HTML đặt lên tranh theo % (máy tính);
# điện thoại: dải đầu tranh (-dt) + các khối xếp dọc cho dễ đọc. Vị trí khối: (trái%, trên%, rộng%, cao%) theo tranh 1200×1310.
def _tnc_vt(x, y, w, h):
    return f'style="--x:{x};--y:{y};--w:{w};--h:{h}"'


def _tnc_nen(anh, goc, sizes):
    p = f'{goc}assets/img/bia/{anh}-nen'
    return (f'<picture class="tnc__nen"><source type="image/webp" srcset="{p}-900.webp 900w, {p}.webp 1200w" sizes="{sizes}">'
            f'<img src="{p}.jpg" alt="" width="1200" height="1310" loading="lazy" decoding="async"></picture>')


def _tnc_dt(anh, goc, h):
    p = f'{goc}assets/img/bia/{anh}-nen-dt'
    return (f'<picture class="tnc__dt"><source type="image/webp" srcset="{p}.webp">'
            f'<img src="{p}.jpg" alt="" width="800" height="{h}" loading="lazy" decoding="async"></picture>')


HM_CAU = 'Sức khỏe bền vững bắt đầu từ sự hiểu biết và ý thức chăm sóc chính mình.'
HM_THE_VT = [(4.0, 46.5, 29.7, 29.4), (35.2, 46.5, 29.2, 29.4), (66.2, 46.5, 29.7, 29.4)]


def tnc_hieu_minh(goc=''):
    the = ''.join(
        f'<li class="tnc__o" {_tnc_vt(*vt)}><a class="tnc__the" href="{href}">'
        f'<picture class="tnc__tron"><source type="image/webp" srcset="{goc}assets/img/loi-mo/hm-tron-{i}.webp"><img src="{goc}assets/img/loi-mo/hm-tron-{i}.jpg" alt="" width="160" height="160" loading="lazy" decoding="async"></picture>'
        f'<span class="tnc__chu"><strong>{ten}</strong><span>{mo}</span><em>{nhan} →</em></span></a></li>'
        for i, ((href, _a, ten, mo, nhan), vt) in enumerate(zip(LM_THE, HM_THE_VT), 1))
    return f'''<div class="tnc tnc--hm">
  {_tnc_nen('hieu-minh', goc, '(min-width:761px) 820px, 100vw')}
  <div class="tnc__dau" {_tnc_vt(6, 8, 88, 22)}>{_tnc_dt('hieu-minh', goc, 260)}<h3 class="tnc__ten"><span>Hiểu mình <i>·</i> Biết chăm sóc</span><em>Sống tỉnh thức</em></h3></div>
  <ul class="tnc__ds">{the}</ul>
  <p class="tnc__cau" {_tnc_vt(4.2, 78.6, 91.3, 11.1)}><span>{HM_CAU}</span></p>
</div>'''


NYD_DAN = 'Con đường kết hợp giữa lòng nhân, tri thức y học và đạo sống tỉnh thức, hướng đến chăm sóc sức khỏe toàn diện, tự nhiên và bền vững.'
NYD_GIA_TRI = ['Lấy con người làm trung tâm.', 'Kết hợp y học cổ truyền và phương pháp tự nhiên.', 'Nuôi dưỡng thân – tâm – trí hài hòa, sống khỏe và có ý nghĩa.']
NYD_O_VT = [(3.3, 59.7, 23.9, 10.2), (27.2, 59.7, 23.0, 10.2), (50.2, 59.7, 23.1, 10.2), (73.3, 59.7, 23.4, 10.2)]


def tnc_nhan_y_dao(goc=''):
    o = ''.join(f'<li class="tnc__o" {_tnc_vt(*vt)}><a class="tnc__o4" href="{h}">{t.replace(" & ", "<br>&amp; ").replace("Triết lý ", "Triết lý<br>")}</a></li>'
                for (h, t), vt in zip(NYD_O, NYD_O_VT))
    return f'''<section class="tnc-bia" aria-labelledby="h1-trang"><div class="tnc tnc--nyd">
  {_tnc_nen('nhan-y-dao', goc, '(min-width:761px) 960px, 100vw')}
  <div class="tnc__dau" {_tnc_vt(22, 3, 56, 21)}>{_tnc_dt('nhan-y-dao', goc, 520)}<p class="tnc__mat">Ấn nhân · Hành y · Dưỡng đạo</p><h1 class="tnc__ten" id="h1-trang"><em>Nhân Y Đạo</em></h1></div>
  <p class="tnc__dan" {_tnc_vt(22, 23.5, 52, 10)}>{NYD_DAN}</p>
  <ul class="tnc__ds tnc__ds--4">{o}</ul>
  <div class="tnc__gt" {_tnc_vt(27.5, 72.6, 67.5, 22.6)}><picture class="tnc__gt-anh"><source type="image/webp" srcset="{goc}assets/img/loi-mo/nyd-thien.webp"><img src="{goc}assets/img/loi-mo/nyd-thien.jpg" alt="" width="240" height="257" loading="lazy" decoding="async"></picture>
    <div><h2>Giá trị của Nhân Y Đạo</h2><ul>{''.join(f'<li>{x}</li>' for x in NYD_GIA_TRI)}</ul></div></div>
</div></section>'''



def _lm_anh(ten, alt, lop, w, h):
    return (f'<picture><source type="image/webp" srcset="assets/img/loi-mo/{ten}.webp">'
            f'<img class="{lop}" src="assets/img/loi-mo/{ten}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture>')


LM_KHOI = f'''<div class="lm2">
  <div class="lm2__troi" aria-hidden="true">{_lm_anh('binh-minh', '', 'lm2__troi-anh', 269, 240)}</div>
  <h2 class="lm2__ten" id="loi-mo-tieu-de"><span>Hiểu mình <i>·</i> Biết chăm sóc</span><em>Sống tỉnh thức</em></h2>
  <span class="lm2__luot" aria-hidden="true"></span>
  <div class="lm2__gioi hien-dan">
    <a class="lm2__chan" href="hanh-trinh.html" aria-label="Nguyễn Quý Nhơn · Đọc hành trình của tôi">{_lm_anh('chan-dung', 'Nguyễn Quý Nhơn, pháp danh Đức Nghiêm Trí, áo blouse trắng giữa núi rừng', 'lm2__chan-anh', 568, 880)}<span class="lm2__chan-ten">Nguyễn Quý Nhơn<small>Đọc hành trình của tôi →</small></span></a>
    <div class="lm2__loi">
      <p>Tôi là <b>Nguyễn Quý Nhơn</b>, pháp danh <b>Đức Nghiêm Trí</b>. Qua hơn bảy năm học tập và thực hành <b>Y học cổ truyền</b>, <b>Yoga trị liệu</b> cùng các phương pháp <b>chăm sóc sức khỏe</b> tự nhiên, đồng hành cùng hơn 1.000 người, tôi nhận ra rằng:</p>
      <p class="lm2__nhan">sức khỏe bền vững bắt đầu từ sự hiểu biết và ý thức chăm sóc chính mình.</p>
    </div>
  </div>
  <p class="lm2__goi"><span aria-hidden="true">✦</span> Chạm vào một trong ba thẻ để tìm hiểu chi tiết <span aria-hidden="true">✦</span></p>
  <ul class="lm2__the">{''.join(f"""<li class="hien-dan"><a href="{h}"><span class="lm2__vong">{_lm_anh(a, '', 'lm2__vong-anh', 360, 360)}</span><b>{t}</b><span class="lm2__mo">{m}</span><span class="lm2__toi">{toi} →</span></a></li>""" for h, a, t, m, toi in LM_THE)}</ul>
  <p class="lm2__cau hien-dan"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 19c8 0 14-6 14-14-8 0-14 6-14 14Zm0 0 7-7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg><span>Sức khỏe bền vững bắt đầu từ sự hiểu biết và ý thức chăm sóc chính mình.</span></p>
</div>'''

# Tranh "Lời Nguyện" (Thầy gửi 06/12/2026): thay khối ảnh Thầy ngồi + tên + đoạn "Tôi xây dựng không gian này…" ở Lời mở.
# Hai logo sen nhỏ trên tranh đã đổi sang hoa hướng dương (anh-goc/bia/dan_logo_loi_nguyen.py).
LN_BIA = bia_tranh('loi-nguyen', 'Tranh Lời Nguyện · Đức Nghiêm Trí: Con xin thành tâm dâng trọn vẹn những học tập, thực hành và mọi pháp lành này cúng dường lên Tam Bảo, nguyện cho trí tuệ được khai sáng, thân tâm được an lành, và tất cả chúng sinh cùng tìm thấy con đường sống khỏe, tỉnh thức và an vui. Hoa sen sáng trên mặt hồ, lư hương và đèn lồng đá dưới tán bồ đề.',
                   'Lời Nguyện', the='h3', ma='loi-nguyen', lop='bia-tranh--doc ln-bia', w=1086, h=1448, ca_tranh=True,
                   # Thầy 06/12/2026: nút thở đặt ngay trong tranh Lời Nguyện (bông sen sáng cũng mở hộp thở)
                   phu='<a class="bia-tranh__o" href="#" data-mo-tho style="left:30%;top:70%;width:40%;height:16%"><span class="an-chu">1 phút tĩnh tâm</span></a>'
                       '<a href="#" class="nut ln-tho" data-mo-tho>1 phút tĩnh tâm</a>')

# Icon cho 5 thẻ chủ đề bản điện thoại (Thầy, 06/12/2026: "thay các dòng chữ thành icon sinh động")
LM_ICON = {'tinh-thuc/den-minh-tam.html': ('den', bt('den', 'bt')),
           'hoi-tho.html': ('tho', bt('tho', 'bt')),
           'y-nghia-logo.html': ('hoa', '<img src="assets/hoi-tho-tinh-thuc-96.png" alt="" width="40" height="40">'),
           'giai-ma.html': ('dnt', '<b lang="zh">德嚴智</b>'),
           'phap-lanh.html': ('sen', bt('sen', 'bt') + '<i>108</i>')}
LM_O4 = ''.join(f'<li><a href="{h}" class="o4-{LM_ICON[h][0]}"><span class="o4__bt" aria-hidden="true">{LM_ICON[h][1]}</span><span class="o4__ten">{t}</span></a></li>' for h, t, *_ in LM_O)

# Năm danh xưng thành viên (Đặc tả v2.0 Thầy gửi 04/12/2026, nguyên văn ý nghĩa, điều kiện, quyền lợi).
# Thầy chốt 04/12: trình bày ngang hàng như năm chặng đường, không vẽ bậc thang, không dùng chữ "cấp"; Phụng sự là vai trò riêng.
# 06/12/2026 Thầy bỏ 4 ô Yoga/Dưỡng sinh/Thiền/Hơi thở trên tranh Thành viên, thay bằng năm danh xưng.
DANH_XUNG = [
    ('so-duyen', 'hat', 'Sơ duyên', 'Người bắt đầu kết nối', 'Gieo duyên',
     ['Đăng ký tài khoản hợp lệ', 'Đồng ý với nội quy cộng đồng', 'Có ngay khi đăng ký xong'],
     ['Truy cập nội dung công khai và nội dung mở dành cho thành viên', 'Theo dõi hoạt động cộng đồng', 'Đăng ký tham gia các chương trình mở', 'Quản lý hồ sơ cá nhân']),
    ('thien-huu', 'nguoi', 'Thiện hữu', 'Người bạn đồng hành', 'Kết nối',
     ['Đã có hoạt động tham gia cộng đồng thực tế được ghi nhận', 'Tuân thủ nội quy và nguyên tắc ứng xử'],
     ['Các quyền của Sơ duyên', 'Tham gia hoạt động giao lưu và sinh hoạt cộng đồng', 'Tham gia các chương trình dành cho thành viên đã kết nối', 'Được ghi nhận lịch sử tham gia']),
    ('tinh-tan', 'sach', 'Tinh tấn', 'Người chủ động học tập và thực hành', 'Tinh tấn',
     ['Có hoạt động học tập hoặc thực hành được người phụ trách xác nhận'],
     ['Theo dõi hành trình học tập và thực hành', 'Truy cập tài liệu thuộc chương trình đã đăng ký', 'Tham gia hoạt động học tập chuyên đề', 'Xem lịch sử hoàn thành chương trình']),
    ('ho-tri', 'ban-tay', 'Hộ trì', 'Người chung tay gìn giữ và phát triển cộng đồng', 'Hộ trì',
     ['Có đóng góp thiết thực đã được xác nhận: tài chính, tri thức, thời gian, công sức hoặc nguồn lực', 'Không đặt mức đóng góp tối thiểu'],
     ['Theo dõi lịch sử đóng góp cá nhân', 'Nhận thông tin về hoạt động, chương trình được hỗ trợ', 'Xem báo cáo Minh Tâm theo phạm vi được công khai', 'Tự chọn công khai hoặc ẩn danh']),
    ('phung-su', 'tim', 'Phụng sự', 'Người trực tiếp đóng góp năng lực và trách nhiệm để phục vụ cộng đồng', 'Phụng sự',
     ['Có đơn đăng ký hoặc được đề cử', 'Có nhiệm vụ cụ thể, phạm vi trách nhiệm và thời hạn', 'Được người phụ trách xét duyệt'],
     ['Truy cập khu vực phụng sự, xem nhiệm vụ được giao', 'Nhận tài liệu hướng dẫn và lịch hoạt động', 'Phối hợp với nhóm phụ trách', 'Được ghi nhận nhiệm vụ và kết quả thực hiện']),
]
# Ô bấm trên tranh Thành viên (vẽ lại bằng anh-goc/bia/sua_tranh_thanh_vien.py): 5 danh xưng + nút đăng ký.
TV_O = [(f'#{k}', t, x, 64.9, 15.4, 11.4) for (k, _, t, *_), x in zip(DANH_XUNG, [8.9, 25.6, 42.3, 59, 75.7])]

# ===== TRỤC CHÍNH (Thầy, 06/12/2026): Trang chủ → Lời mở → Không gian → Pháp Lành → Nhân Y Đạo → Học viện → Cộng đồng → Thành viên → chân trang =====
# Mỗi khu: (khóa trang, tên, ảnh bìa máy tính, ảnh bìa điện thoại, chữ thay ảnh, một dòng giới thiệu, chữ nút)
TRUC = [
    ('tinh-thuc.html', 'Không gian', 'bia/tinh-thuc', 'bia/tinh-thuc-dt', 'Tranh Hành Trình Tỉnh Thức: bốn cánh cửa Hiểu, Ngộ, Hành, Thức giữa núi rừng buổi sớm',
     'Thắp đèn Minh Tâm quay về Chân Tánh. Tám cánh cổng về nhà, bốn cánh cửa Hiểu · Ngộ · Hành · Thức.', 'Vào Không gian'),
    ('phap-lanh.html', 'Pháp Lành', 'phap-lanh/pl-bia', 'phap-lanh/pl-bia-dt', 'Người ngồi thiền trên tảng đá bên hồ giữa núi rừng buổi sớm',
     'Nơi bạn tìm thấy những phương pháp chăm sóc bản thân, thực hành mỗi ngày và nuôi dưỡng sức khỏe tỉnh thức.', 'Vào Thế giới Pháp Lành'),
    ('y-dao.html', 'Nhân Y Đạo', 'bia/nhan-y-dao', 'bia/nhan-y-dao-dt', 'Tranh Nhân Y Đạo: cối đá thuốc nam, dược liệu, sách Y học cổ truyền và hoa sen giữa núi rừng lúc bình minh',
     'Lấy nhân làm gốc, lấy y làm phương tiện, lấy đạo làm đường hành.', 'Vào Nhân Y Đạo'),
    ('thuc-hanh.html', 'Học viện', 'hoc-vien/hv-bia', 'hoc-vien/hv-bia-dt', 'Người đọc sách bên hiên nhà gỗ cạnh hồ, núi rừng phía sau',
     'Nơi bạn khám phá, học hỏi và thực hành những giá trị Pháp Lành để chăm sóc sức khỏe toàn diện Thân – Tâm – Trí.', 'Vào Học viện'),
    ('dong-hanh.html', 'Cộng đồng', 'bia/cong-dong', 'bia/cong-dong-dt', 'Tranh Cộng Đồng: thầy trò ngồi thành vòng tròn quanh ngọn đèn hoa sen lúc hoàng hôn',
     'Thông báo, hoạt động sắp diễn ra và nhật ký học tập, tu tập, thiện nguyện của Quý Nhơn và học viên.', 'Vào Cộng đồng'),
    ('dang-ky.html', 'Thành viên', 'bia/thanh-vien', 'bia/thanh-vien-dt', 'Tranh Thành viên Học viện Sức khỏe Tỉnh thức: hoa hướng dương vàng nở trên mặt hồ giữa núi rừng lúc bình minh, năm danh xưng Sơ duyên, Thiện hữu, Tinh tấn, Hộ trì, Phụng sự',
     'Năm danh xưng thành viên, ngang hàng như năm chặng đường đồng hành. Chạm vào từng danh xưng để xem quyền lợi và chọn hướng bạn mong muốn.', 'Xem quyền lợi và đăng ký'),
]
TRUC_KHOA = ['index.html'] + [x[0] for x in TRUC]
TRUC_TEN = {'index.html': 'Trang chủ', **{x[0]: x[1] for x in TRUC}}
TRUC_TEN.update(dict(MENU))  # tên menu mới (09/12/2026)
TRUC_TEN['phap-lanh.html'] = 'Thực hành'  # Thầy 17/12/2026: bỏ tên cũ Pháp Lành ở nút Trang trước/Tiếp theo


def truc_dx():
    # Khối 07 trang chủ: năm danh xưng bấm được, dẫn tới thẻ quyền lợi trên trang Thành viên (Thầy 06/12/2026).
    return ('<ul class="truc-dx hien-dan">' + ''.join(
        f'<li><a href="dang-ky.html#{k}">{bt(b, "bt")}<b>{t}</b><span>{y}</span></a></li>'
        for k, b, t, y, *_ in DANH_XUNG) + '</ul>')


def truc_bia(i, k, ten, anh, anh_dt, alt, dong, nut):
    so = f'{i + 2:02d}'
    if anh:
        hinh = (f'<a class="truc-bia__anh" href="{k}" aria-label="{nut}"><picture>'
                f'<source media="(max-width:760px)" type="image/webp" srcset="assets/img/{anh_dt}.webp">'
                f'<source type="image/webp" srcset="assets/img/{anh}.webp">'
                f'<img src="assets/img/{anh}.jpg" alt="{alt}" loading="lazy" decoding="async"></picture></a>')
    else:
        hinh = (f'<a class="truc-bia__anh truc-bia__anh--logo" href="{k}" aria-label="{nut}">'
                f'<img src="assets/logo-nyd-320.png" alt="" width="120" height="120" loading="lazy">'
                f'<b>Thành viên</b><span>Học viện Sức khỏe Tỉnh thức</span></a>')
    return f'''<section class="truc-bia{' dai-phu' if i % 2 else ''}" id="truc-{so}" aria-labelledby="truc-{so}-ten">
  <div class="khung">
    <header class="truc-bia__dau hien-dan">
      <span class="chuong__hoa" aria-hidden="true"><i></i><b></b><img src="assets/dau-nyd-96.png" alt="" width="34" height="34"><b></b><i></i></span>
      <h2 class="so-muc truc-bia__ten" id="truc-{so}-ten"><b>{so}</b><i></i>{ten}</h2>
    </header>
    {hinh}
    <p class="truc-bia__dong hien-dan">{dong}</p>{truc_dx() if k == 'dang-ky.html' else ''}
    <p class="truc-bia__nut"><a class="nut" href="{k}">{nut} →</a></p>
  </div>
</section>'''


BAN_DO_NUT = [('tinh-thuc.html', 'mat-troi', 'Không gian', 'Bốn cánh cửa Hiểu · Ngộ · Hành · Thức'),
              ('phap-lanh.html', 'sen', 'Pháp Lành', '108 pháp chăm sóc thân tâm mỗi ngày'),
              ('y-dao.html', 'am-duong', 'Nhân Y Đạo', 'Nhân làm gốc · Y làm phương tiện · Đạo làm đường'),
              ('thuc-hanh.html', 'sach', 'Học viện', 'Đào tạo · Workshop · Đạo tràng · Trực tuyến'),
              ('dong-hanh.html', 'nguoi', 'Cộng đồng', 'Thông báo · Sắp tới · Nhật ký hoạt động'),
              ('dang-ky.html', 'tim', 'Thành viên', 'Đăng ký cùng học, cùng thực hành')]
# Bản đồ kiểu tổ ong (Thầy 06/12/2026: học bố cục "Hệ thống Âm Nguyện", tự vẽ lại, ảnh lấy từ tranh bìa của từng khu,
# cắt bằng anh-goc/to-ong/cat_o.py). Ô 1 nền vàng nổi bật; ô tâm là logo Hơi thở tỉnh thức. Vòng sơ đồ cũ (so_do_vong) để dành.
TO_ONG = [('tinh-thuc.html', 'khong-gian', 'Không gian', 'Hành trình · Minh Tâm', 'Người ngồi thiền bên đèn đá giữa núi rừng'),
          ('phap-lanh.html', 'nt/khu-thuc-hanh', 'Thực hành', 'Pháp Lành', 'Người ngồi thiền trên đá bên hồ sương sớm'),
          ('y-dao.html', 'nhan-y-dao', 'Sức khỏe', 'Nhân Y Đạo', 'Sách Y học cổ truyền và hoa sen'),
          ('thuc-hanh.html', 'hoc-vien', 'Học viện', 'Đào tạo', 'Người đọc sách bên hiên nhà gỗ'),
          ('dong-hanh.html', 'cong-dong', 'Cộng đồng', 'Hoạt động', 'Nhóm người ngồi thiền đón bình minh'),
          ('dang-ky.html', 'thanh-vien', 'Thành viên', 'Năm danh xưng', 'Hoa vàng tỏa sáng trên mặt nước')]


def to_ong():
    o = ''.join(f'''<li class="to-ong__o to-ong__o--{i}{' to-ong__o--vang' if i == 1 else ''}"><a href="{k}">
      <span class="to-ong__vien"><span class="to-ong__vien2"><span class="to-ong__anh"><picture><source type="image/webp" srcset="assets/img/to-ong/{a}.webp"><img src="assets/img/to-ong/{a}.jpg" alt="{alt}" loading="lazy" decoding="async"></picture></span></span></span>
      <span class="to-ong__chu"><b>{t}</b><small>{n}</small></span></a></li>''' for i, (k, a, t, n, alt) in enumerate(TO_ONG, 1))
    tam = ('<li class="to-ong__o to-ong__tam" aria-hidden="true"><span class="to-ong__vien"><span class="to-ong__vien2"><span class="to-ong__anh">'
           '<i class="to-ong__cham-vong"></i><img src="assets/logo-nyd-320.png" alt="" width="160" height="160" loading="lazy"></span></span></span></li>')
    return f'<ul class="to-ong hien-dan" role="list">{o}{tam}</ul>'


BAN_DO = f'''<section class="muc ban-do-6 to-ong-muc" id="ban-do" aria-labelledby="ban-do-ten"><div class="khung">
  <header class="ban-do-6__dau ban-do-6__dau--gon hien-dan"><svg class="ban-do-6__mui" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><h2 id="ban-do-ten" class="ban-do-6__nho">Bản đồ không gian</h2></header>
  {to_ong()}
  <p class="to-ong__cau hien-dan">Mỗi cánh cửa là một lối<br>quay về ngôi nhà tỉnh thức</p>
  <a class="to-ong__xuong" href="#thong-tin-moi" aria-label="Xuống phần tiếp theo"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
</div></section>'''


TRUC_TRANG_CHU = '\n'.join(truc_bia(i, *x) for i, x in enumerate(TRUC))


def truc_di(ten):
    """Cuối mỗi trang bìa trên trục: Trang trước / Trang tiếp.
    17/12/2026 (phản biện): bỏ thanh này, vì trang đã có đường dẫn đầu trang, menu và chân trang (ba lớp điều hướng là rối)."""
    if True or ten not in TRUC_KHOA or ten == 'index.html':
        return ''
    i = TRUC_KHOA.index(ten)
    truoc = TRUC_KHOA[i - 1]
    sau = TRUC_KHOA[i + 1] if i + 1 < len(TRUC_KHOA) else 'index.html'
    nhan_sau = 'Tiếp theo'
    return f'''<nav class="truc-di" aria-label="Trục chính các trang bìa"><div class="khung">
  <a class="truc-di__o" href="{truoc}" rel="prev"><small>← Trang trước</small><b>{TRUC_TEN[truoc]}</b></a>
  <ol class="truc-di__cham" aria-hidden="true">{''.join(f'<li{" class=dang" if k == ten else ""}></li>' for k in TRUC_KHOA)}</ol>
  <a class="truc-di__o truc-di__o--sau" href="{sau}" rel="next"><small>{nhan_sau} →</small><b>{TRUC_TEN[sau]}</b></a>
</div></nav>'''


# ================= TRANG CHỦ · NHỊP TRE (Thầy duyệt 11/12/2026) =================
# Bố cục theo bản thiết kế "Nhịp Tre" (thiet-ke-ux/): Night toàn trang, hộp Ivory cho phần chọn/đọc.
# Bản trang chủ cũ (bìa bồ đề + Lời mở + tổ ong) để dành trong TRANG_CHU_CU bên dưới.
def _nt_ic(k):
    p = {'dau': '<path d="M8 4c-2 2-2 5 0 7l4 4c2 2 2 5 0 7M16 4c2 2 2 5 0 7"/>',
         'ngu': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/>',
         'tho': '<path d="M3 9h11a3 3 0 1 0-3-3M3 14h15a3 3 0 1 1-3 3M3 19h6"/>',
         'tam': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
         'an': '<path d="M5 11h14a7 7 0 0 1-14 0ZM12 4v4M8.5 5.5l1 2M15.5 5.5l-1 2"/>',
         'van': '<circle cx="13" cy="4.5" r="2"/><path d="m7 21 3-7 3 2v5M10 14l1-5 4 3 3-1M8 10l3-1"/>',
         # Bộ thêm cho web cá nhân (22/12/2026), tự vẽ nét 24×24
         'tay': '<path d="M3 14l4 4h8l5-5"/><path d="M12 13c-3 0-5-2-5-5 3 0 5 2 5 5Zm0 0c0-3 2-5 5-5 0 3-2 5-5 5Z"/>',
         'la': '<path d="M5 19C5 10 11 5 20 4c0 9-5 15-14 15Z"/><path d="M5 19 14 10"/>',
         'hoc': '<path d="M3 6c3-1 6-1 9 1v13c-3-2-6-2-9-1Z"/><path d="M21 6c-3-1-6-1-9 1v13c3-2 6-2 9-1Z"/>',
         'nhom': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.5c3 0 6 2 6 5"/>',
         'nghe': '<path d="M7 9a5 5 0 0 1 10 0c0 3-3 4-3 7a3 3 0 0 1-6 0"/><path d="M10 9a2 2 0 0 1 4 0c0 1.5-2 2-2 3.5"/>',
         'nha': '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
         'lich': '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
         'giay': '<circle cx="12" cy="9" r="5"/><path d="m9 13-2 8 5-3 5 3-2-8"/>',
         'khien': '<path d="M12 3 5 6v5c0 5 3 8 7 10 4-2 7-5 7-10V6Z"/><path d="m9 12 2 2 4-4"/>',
         'troi': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
         'nguoi': '<circle cx="12" cy="4.5" r="2"/><path d="M12 7v7M7 10l5-1 5 1M9 21l3-7 3 7"/>',
         'yte': '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
         'nhat-ky': '<path d="M6 3h11a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z"/><path d="M8 8h6M8 12h6M8 16h3"/>'}[k]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

NT_CAN = [('dau', 'Đau mỏi', 'đau mỏi'), ('ngu', 'Giấc ngủ', 'ngủ'), ('tho', 'Hơi thở', 'thở'),
          ('tam', 'Cảm xúc', 'cảm xúc'), ('an', 'Dinh dưỡng', 'ăn'), ('van', 'Vận động', 'vận động')]
NT_CUA = [('tinh-thuc.html', 'nt/hieu-minh', 'Hiểu mình', 'Nhận biết thân, tâm và cảm xúc đang có mặt.', 'Người áo ngà ngồi thiền trên hiên tre, nhìn ra bình minh'),
          ('phap-lanh/tim.html', 'nt/biet-cham-soc', 'Biết chăm sóc', 'Chọn việc phù hợp để chăm sóc sức khỏe.', 'Ngâm chân nước gừng ấm trong chậu gỗ, bên cạnh gừng và sả'),
          ('tinh-thuc/mot-ngay.html', 'nt/song-tinh-thuc', 'Sống tỉnh thức', 'Nhận biết trong từng hơi thở, lời nói, việc làm.', 'Rót trà vào chén gốm trên bàn gỗ, nắng in bóng lá tre')]
NT_NGAY = [('#', 'nt/ngay-hoi-tho', 'Một phút tĩnh tâm', 'Dừng lại và nhận biết chính mình.', ' data-mo-tho'),
           ('tinh-thuc/mot-ngay.html', 'nt/ngay-suong-tre', 'Một ngày tỉnh thức', 'Việc nhỏ cho sáng, trưa, chiều, tối.', ''),
           ('phap-lanh/108-loi-nguyen.html', 'nt/ngay-sen', 'Một Nguyện lành', 'Một câu nguyện để mang theo trong ngày.', '')]
NT_KHU = [('tinh-thuc.html', 'nt/khu-khong-gian', 'Không gian', 'Hiểu mình, triết lý, Minh Tâm'),
          ('phap-lanh.html', 'nt/khu-thuc-hanh', 'Thực hành', 'Pháp lành, Nguyện lành, Huyệt lành'),
          ('y-dao.html', 'nt/khu-suc-khoe', 'Sức khỏe', 'Chăm sóc, dưỡng sinh, sản phẩm'),
          ('thuc-hanh.html', 'nt/khu-hoc-vien', 'Học viện', 'Khóa học, đào tạo, tài liệu'),
          ('dong-hanh.html', 'nt/khu-cong-dong', 'Cộng đồng', 'Sinh hoạt, nhật ký, phụng sự')]

def _nt_anh(ten, alt):
    if ten.startswith('nt/khu-'):  # ảnh 3:4 Năm khu (A06, kho ảnh 11/12/2026)
        return (f'<img src="assets/img/{ten}-480.jpg" srcset="assets/img/{ten}-300.webp 300w, assets/img/{ten}-480.webp 480w" '
                f'sizes="(min-width:900px) 240px, 72px" alt="{alt}" loading="lazy" decoding="async">')
    if ten.startswith('nt/ngay-'):  # ảnh vuông nhỏ (A05)
        return (f'<img src="assets/img/{ten}-480.jpg" srcset="assets/img/{ten}-240.webp 240w, assets/img/{ten}-480.webp 480w" '
                f'sizes="120px" alt="{alt}" loading="lazy" decoding="async">')
    if ten.startswith('nt/'):  # ảnh Thầy gửi theo danh sách A01–A15 (11/12/2026)
        return (f'<img src="assets/img/{ten}-800.jpg" srcset="assets/img/{ten}-480.webp 480w, assets/img/{ten}-800.webp 800w" '
                f'sizes="(min-width:900px) 360px, 90vw" alt="{alt}" loading="lazy" decoding="async">')
    return f'<img src="assets/img/cong-kg/{ten}.webp" alt="{alt}" loading="lazy" decoding="async">'

# ===== TRANG CHỦ THEO CHỈ ĐẠO "ĐẠI TÁI KIẾN TẠO" (Thầy duyệt 13/12/2026, Giai đoạn 2) =====
# Thứ tự 9 khối: thương hiệu + lời mở ngắn → nút chính Bắt đầu hành trình → Hôm nay bạn cần gì? (7 nhu cầu dùng chung)
# → 5 lĩnh vực → bài thực hành nổi bật (chỉ bài ĐÃ DUYỆT, chưa có thì ẩn cả khối) → 3 cấp đồng hành (không ghi giá)
# → triết lý → người khởi xướng (tranh Lời mở, ảnh duy nhất được phép có mặt Thầy) → cộng đồng + chân trang.
# Trang chủ cũ (Ba cánh cửa, Thực hành mỗi ngày, Năm khu, Thông tin mới) để dành trong TRANG_CHU_NT_CU.
TC_NHU_CAU = [('cham-soc-co-the', 'dau', 'Chăm sóc cơ thể', 'đau mỏi'), ('giam-cang-thang', 'tam', 'Giảm căng thẳng', 'căng thẳng'),
              ('ngu-nghi', 'ngu', 'Ngủ nghỉ tốt hơn', 'ngủ'), ('van-dong', 'van', 'Vận động đều', 'vận động'),
              ('an-uong', 'an', 'Ăn uống hợp lý', 'ăn'), ('hoi-tho', 'tho', 'Rèn luyện hơi thở', 'thở'),
              ('loi-song-lanh-manh', 'van', 'Lối sống lành mạnh', 'thói quen')]  # khóa = PE_NHU_CAU (7 nhu cầu Thầy chốt 13/12)
TC_LINH_VUC = [('TH', 'Dưỡng Thân', 'Vận động, tư thế, thư giãn, chăm sóc cơ xương khớp, thể lực.', 'vận động'),
               ('KH', 'Dưỡng Khí – Hơi thở', 'Nhận biết hơi thở, điều hòa nhịp thở, thư giãn.', 'thở'),
               ('TU', 'Dưỡng Thực – Dinh dưỡng', 'Ăn uống cân bằng, thói quen ăn, hiểu thực phẩm.', 'ăn'),
               ('TT', 'Dưỡng Tâm – Trí', 'Nhận biết cảm xúc, chú tâm, thiền, tự quan sát.', 'cảm xúc'),
               ('NS', 'Dưỡng Nếp sống', 'Ngủ nghỉ, sinh hoạt, lao động, môi trường, thói quen.', 'ngủ')]
_LV_IC = {'TH': 'van', 'KH': 'tho', 'TU': 'an', 'TT': 'tam', 'NS': 'ngu'}  # Thầy 17/12/2026: biểu tượng thay mã nội bộ TH/KH/TU/TT/NS
TC_BA_CAP = [('Miễn phí', 'Cho mọi người', 'Kiến thức nền tảng, bài thực hành, sổ tay tự theo dõi. Không cần đăng nhập.', 'phap-lanh.html', 'Bắt đầu thực hành'),
             # ('Đồng hành nhóm', …) ẩn 17/12/2026 tới khi mở nhóm đầu tiên (chưa có lịch, học phí)
             ('Hướng dẫn 1:1', 'Khi cần riêng cho mình', 'Trao đổi ban đầu, bài tập phù hợp thể trạng, theo dõi sát hơn.', 'dat-lich.html', 'Gửi nhu cầu')]


# Thực hành hôm nay (Thầy 17/12/2026, bảng P2): chọn cảm giác → thở theo vòng 1 phút (4 giây hít, 6 giây thở, 6 nhịp)
# → ghi một dòng vào Sổ tay (localStorage, assets/so-tay-nhanh.js) → gợi ý một bài đã duyệt hợp cảm giác.
TC_CAM = [('Đang căng thẳng', 'TT-003'), ('Mỏi vai gáy', 'TH-002'), ('Khó ngủ', 'TT-002'), ('Người uể oải', 'NS-001'), ('Chỉ muốn tĩnh lại', 'KH-002')]


def tc_hom_nay():
    try:
        duyet = {b['id']: b for b in PE_BAI if b.get('review_status') == 'da_duyet'}
    except NameError:
        return ''
    cam = [(t, duyet.get(m)) for t, m in TC_CAM]
    nut = ''.join(f'<button type="button" class="nt-chip thn-cam" data-thn-cam="{t}" aria-pressed="false">{t}</button>' for t, _ in cam)
    goi_y = ''.join(f'<a class="nt-lien thn-goi-y" data-thn-cho="{t}" href="/thuc-hanh/bai-thuc-hanh/{b["slug"]}/" hidden>Bài gợi ý: {_pe_e(b["title"])}</a>' for t, b in cam if b)
    return f'''<section class="nt-khoi thn" id="thuc-hanh-hom-nay" aria-labelledby="thn-tde"><div class="khung">
  <div class="thn__hop" data-th-hom-nay data-thn-nhip="6">
    <div class="thn__chu"><p class="nt-mat">Đồng hành mỗi ngày</p><h2 id="thn-tde" class="nt-h2">Thực hành hôm nay · 1 phút</h2>
      <div data-thn-buoc="1"><p class="nt-mo">Lúc này bạn thấy thế nào? Chọn một điều, rồi cùng thở chậm một phút.</p><div class="nt-chips">{nut}</div></div>
      <div data-thn-buoc="2" hidden><p class="nt-mo">Hít vào theo vòng nở ra, thở ra theo vòng thu lại. Không cần cố, thở vừa sức.</p>
        <p class="thn__nut"><button type="button" class="nt-nut nt-nut--phu" data-thn-bo>Dừng</button></p></div>
      <div data-thn-buoc="3" hidden><p class="nt-mo">Cảm ơn bạn đã dành một phút cho chính mình. Ghi một dòng cảm nhận nếu muốn.</p>
        <form class="thn__ghi" data-luu-nhanh data-id="thuc-hanh-hom-nay" data-title="Thực hành hôm nay"><label class="an-chu" for="thn-ghi">Một dòng cảm nhận</label>
          <input id="thn-ghi" name="note" maxlength="200" autocomplete="off" placeholder="Ví dụ: vai nhẹ hơn, đầu bớt căng">
          <button class="nt-nut nt-nut--chinh" type="submit">Lưu vào Sổ tay</button><p class="nt-nho" role="status" aria-live="polite" data-luu-bao></p></form>
        <p class="thn__nut">{goi_y}<button type="button" class="nt-nut nt-nut--phu" data-thn-lai>Thở lại</button></p></div>
      <p class="nt-nho">Dừng ngay nếu chóng mặt, khó thở hay tức ngực. Ghi chép chỉ lưu trên máy của bạn.</p>
    </div>
    <div class="thn__vong" aria-hidden="true"><svg viewBox="0 0 200 200" width="200" height="200"><circle cx="100" cy="100" r="92" fill="none" stroke="currentColor" stroke-opacity=".25"/>
      <circle class="thn__tron" data-thn-vong cx="100" cy="100" r="80"/></svg><p class="thn__nhip" role="status" aria-live="polite"><b data-thn-chu>Sẵn sàng</b><small data-thn-dem>Hít 4 · thở 6</small></p></div>
  </div>
</div></section>
<script src="/assets/so-tay-nhanh.js" defer></script>'''


def tc_bai_noi_bat():
    """Khối 5: chỉ bài thực hành Thầy đã duyệt (review_status da_duyet). Chưa có bài nào thì không hiện khối."""
    try:
        ds = [b for b in PE_BAI if b.get('review_status') == 'da_duyet'][:6]
    except NameError:
        ds = []
    if not ds:
        return ''
    the = ''.join(f'<a class="tc-bai" href="/thuc-hanh/bai-thuc-hanh/{b["slug"]}/"><small>{PE_LINH_VUC.get(b.get("domain"), ("", ""))[1]}</small><b>{_pe_e(b.get("title", ""))}</b><span>{_pe_e(b.get("summary", ""))}</span></a>' for b in ds)
    return f'''<section class="nt-khoi" aria-labelledby="tc-bai"><div class="khung">
  <p class="nt-mat">Bài thực hành</p><h2 id="tc-bai" class="nt-h2">Bắt đầu với một bài</h2>
  <div class="tc-bai-luoi">{the}</div>
</div></section>'''


home = f"""
<div class="nt">
<section class="nt-bia" aria-labelledby="nt-tieu-de">
  <div class="nt-bia__nen" aria-hidden="true"></div>
  <div class="nt-bia__tranh"><div class="nt-bia__mo"><picture><source type="image/webp" srcset="assets/img/rung-tre-sang-640.webp 640w, assets/img/rung-tre-sang-960.webp 960w, assets/img/rung-tre-sang-1200.webp 1200w" sizes="(min-width:900px) 80svh, 100vw"><img src="assets/img/rung-tre-sang-960.jpg" alt="Rừng trúc trong sương sớm, nắng xuyên qua tán lá, lối đất dẫn vào sâu" width="960" height="1200" fetchpriority="high" decoding="async"></picture></div></div>
  <div class="nt-bia__doc" aria-hidden="true"><i></i><b><span>德</span><span>嚴</span><span>智</span></b><small>Nguyễn Quý Nhơn</small><i></i></div>
  <div class="khung nt-bia__chu">
    <div class="nt-bia__khoi">
      <p class="nt-bia__duc">Đức<i></i></p>
      <h1 id="nt-tieu-de" class="nt-bia__ten"><span>Nghiêm</span> <span>Trí</span></h1>
      <p class="nt-bia__phu"><i></i>Sức khỏe Tỉnh thức Việt</p>
    </div>
    <p class="nt-bia__dan">Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</p>
    <p class="tc-mo">Nơi học và thực hành tự chăm sóc sức khỏe mỗi ngày, bằng những việc giản dị, vừa sức.</p>
    <div class="nt-hero__nut"><a class="nt-nut nt-nut--chinh tc-nut-chinh" href="phap-lanh/tim.html">Tìm bài thực hành phù hợp</a><a class="nt-nut nt-nut--phu" href="#can-gi">Hôm nay bạn cần gì?</a></div>
    <p class="tc-mien">Miễn phí, không cần đăng nhập.</p>
  </div>
  <a class="nt-bia__xuong" href="#can-gi">Khám phá <span aria-hidden="true">↓</span></a>
</section>

<!--TC_HOM_NAY-->

<section class="nt-khoi" id="can-gi" aria-labelledby="nt-can-gi"><div class="khung">
  <div class="nt-hop-can">
    <div><p class="nt-mat">Bắt đầu từ điều bạn cần</p><h2 id="nt-can-gi" class="nt-h2">Hôm nay bạn cần gì?</h2>
      <p class="nt-mo">Chọn một điều nhỏ để chăm sóc bản thân. Mỗi lựa chọn dẫn tới những thực hành ngắn, có ghi rõ khi nào không nên làm. Đây không phải trang chẩn đoán bệnh.</p></div>
    <div><div class="nt-chips">{''.join(f'<a class="nt-chip" href="phap-lanh/tim.html#{k}" data-nhu-cau="{k}">{_nt_ic(ic)}{t}</a>' for k, ic, t, q in TC_NHU_CAU)}</div>
      <p class="nt-mo nt-nho">Cần người chăm sóc trực tiếp? <a class="nt-lien" href="y-dao.html">Xem Sức khỏe</a></p></div>
  </div>
</div></section>

<section class="nt-khoi" style="padding-top:0" aria-labelledby="tc-lv"><div class="khung">
  <p class="nt-mat">Thực hành Dưỡng sinh Toàn diện</p><h2 id="tc-lv" class="nt-h2">Năm lĩnh vực chăm sóc</h2>
  <div class="tc-lv">{''.join(f'<a class="tc-lv__o" href="/thuc-hanh/tim/?q={urllib.parse.quote(q)}"><span class="tc-lv__ma">{_nt_ic(_LV_IC[ma])}</span><b>{t}</b><small>{m}</small></a>' for ma, t, m, q in TC_LINH_VUC)}</div>
</div></section>

<!--TC_BAI-->

<section class="nt-khoi" style="padding-top:0" aria-labelledby="tc-cap"><div class="khung">
  <p class="nt-mat">Đồng hành</p><h2 id="tc-cap" class="nt-h2">Tự đi, hay có người cùng đi</h2>
  <div class="tc-cap">{''.join(f'<div class="tc-cap__o"><small>{p}</small><b>{t}</b><p>{m}</p><a class="nt-lien" href="{h}">{n}</a></div>' for t, p, m, h, n in TC_BA_CAP)}</div>
  <p class="nt-mo nt-nho tc-cap__ghi">Kiến thức nền tảng luôn mở cho mọi người.</p>
</div></section>

<section class="nt-khoi nt-tuyen" aria-label="Tinh thần Đức Nghiêm Trí"><div class="khung">
  <div class="nt-dot" aria-hidden="true"><i></i></div>
  <p class="nt-mat">Tinh thần Đức Nghiêm Trí</p>
  <p class="nt-tuyen__cau">“Chúng ta chia sẻ để cùng học hỏi, thực hành để tự mình trải nghiệm.”</p>
  <p class="nt-mo">Điều gì đã có cơ sở thì trình bày rõ căn cứ. Điều gì thuộc kinh nghiệm thì nói đúng là kinh nghiệm. Điều gì còn cần nghiên cứu thì không vội kết luận.</p>
  <a class="nt-lien" href="tinh-thuc/triet-ly.html">Đọc Triết lý Sức khỏe Tỉnh thức</a>
</div></section>

<section class="nt-khoi tc-nguoi" aria-labelledby="tc-nguoi"><div class="khung">
  <h2 id="tc-nguoi" class="an-chu">Người khởi xướng</h2>
  {tnc_hieu_minh()}
  <div class="tc-nguoi__gt">
    <picture class="tc-nguoi__anh"><source type="image/webp" srcset="assets/img/loi-mo/quy-nhon-hieu-minh.webp"><img src="assets/img/loi-mo/quy-nhon-hieu-minh.jpg" alt="Nguyễn Quý Nhơn, pháp danh Đức Nghiêm Trí, áo blouse trắng" width="390" height="400" loading="lazy" decoding="async"></picture>
    <div class="tc-nguoi__loi"><p>Tôi là <b>Nguyễn Quý Nhơn</b>, pháp danh <b>Đức Nghiêm Trí</b>. Qua hơn bảy năm học tập và thực hành <b>Y học cổ truyền</b>, <b>Yoga trị liệu</b> cùng các phương pháp <b>chăm sóc sức khỏe</b> tự nhiên, đồng hành cùng hơn 1.000 người, tôi nhận ra rằng: <em>sức khỏe bền vững bắt đầu từ sự hiểu biết và ý thức chăm sóc chính mình.</em></p>
  <p class="tc-nguoi__ten"><b>Nguyễn Quý Nhơn</b> · Đức Nghiêm Trí<br><small>Y sĩ Y học cổ truyền · Giấy phép hành nghề số {GPHN}</small></p>
  <p class="tc-nguoi__lien"><a class="nt-lien" href="hanh-trinh.html">Đọc hành trình của tôi</a></p>
  </div></div>
</div></section>

<section class="nt-khoi nt-ket" aria-labelledby="nt-ket"><div class="khung">
  <h2 id="nt-ket" class="nt-h2">Cùng nhau thực hành và phụng sự</h2>
  <p class="nt-mo">Sinh hoạt, sự kiện và nhật ký đồng hành của cộng đồng. Học viện dành cho người muốn học có lộ trình.</p>
  <div class="nt-hero__nut" style="justify-content:center"><a class="nt-nut nt-nut--chinh" href="dong-hanh.html">Đến Cộng đồng</a><a class="nt-nut nt-nut--phu" href="thuc-hanh.html">Xem Học viện</a></div>
</div></section>
</div>
"""

TRANG_CHU_NT_CU = None  # bản 11/12/2026 để dành trong git (trước PR Giai đoạn 2)

TRANG_CHU_CU = f'''
{THAP_DEN}

<section class="muc hoa-van loi-mo-tranh" id="loi-mo" aria-labelledby="loi-mo-tieu-de">
  {LM_KHOI}
  {LN_BIA}
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Nguyễn Quý Nhơn","alternateName":"Đức Nghiêm Trí","description":"Người thực hành Y học cổ truyền, Yoga trị liệu và chăm sóc sức khỏe tự nhiên. Hiểu mình · Biết chăm sóc · Sống tỉnh thức.","knowsAbout":["Y học cổ truyền","Yoga trị liệu","Chăm sóc sức khỏe tự nhiên","Dưỡng sinh","Thiền"],"telephone":"+84915472315","address":{{"@type":"PostalAddress","streetAddress":"5/5/3 Lê Lợi, P. Cẩm Thành","addressLocality":"Quảng Ngãi","addressCountry":"VN"}}}}</script>
</section>

{BAN_DO}

<!-- Các khối lối tắt 02–07 (TRUC_TRANG_CHU) bỏ khỏi trang chủ (Thầy 06/12/2026: bản đồ tổ ong đã dẫn tới các khu). -->

<!-- Mục 08 Bài viết đã bỏ khỏi trang chủ (Thầy, 03/12/2026 22:16); bài viết chuyển về Cộng đồng. -->
<p class="cau-noi">Hiểu để thương mình · Thực hành để chuyển hóa · Sống để trở về.</p>

<!-- Thông tin mới (Thầy 11/12/2026): thay khối "Nguyện niệm lành". Ba thẻ mới nhất từ Sức khỏe, Học viện, Cộng đồng (TIN_MOI; Cộng đồng do main.js lấy bài mới nhất). -->
<section class="muc tin-moi" id="thong-tin-moi" aria-labelledby="tin-moi-ten"><div class="khung">
  <h2 class="an-chu" id="tin-moi-ten">Thông tin mới</h2>
  <ul class="tin-moi__ds"><!--TIN_MOI--></ul>
</div></section>
'''

# ================= VỀ NHÀ =================
CAU_HOI = [
    ('Lúc này, hơi thở của bạn đang ở đâu?', 'Ngắn và nằm ở ngực, hay dài và xuống tới bụng? Không cần sửa, chỉ cần biết.'),
    ('Vùng nào trên cơ thể đang căng nhất?', 'Vai, hàm, lưng hay bụng? Đặt tay lên vùng đó và thở ba nhịp chậm.'),
    ('Đêm qua bạn ngủ thế nào?', 'Giấc ngủ là tấm gương phản chiếu ngày hôm trước của bạn.'),
    ('Điều gì đang chiếm nhiều nhất trong tâm trí bạn?', 'Gọi tên nó ra. Thứ được gọi tên thường nhẹ đi một nửa.'),
    ('Hôm nay bạn đã làm gì cho chính mình?', 'Một bữa ăn chậm, mười phút đi bộ, một lần nói không. Việc nhỏ cũng là chăm sóc.'),
]


def dau_trang(so, nhan, tieu_de, phu):
    return f'''<section class="dau-trang"><div class="khung">
  <p class="so-muc"><b>{so}</b><i></i>{nhan}</p>
  <h1 class="chu-lon">{tieu_de}</h1>
  <div class="hoa-sen-nho" aria-hidden="true">✿</div>
  <p class="nghieng">{phu}</p>
</div></section>'''


def du_lieu_cong():
    import json
    return json.dumps([{'ten': p, 'nhan': TOM_TAT[i][0], 'tom': TOM_TAT[i][1]} for i, (p, *_) in enumerate(CONG)], ensure_ascii=False)


def the_sau(so):
    _, y, d = SAU[so]
    return (f'<dl class="the-cong__dl"><dt>Ý nghĩa</dt><dd>{y}</dd>'
            f'<dt>Con đường quay vào trong</dt><dd>{d}</dd></dl>')


def the_cong():
    out = ''
    for i, (p, n, nd, muc) in enumerate(CONG):
        nhan, tom = TOM_TAT[i]
        chip = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in muc)
        sau = (nd.split(':')[0] + ':' if chip else nd) + (f'<ul class="the-cong__muc">{chip}</ul>' if chip else '')
        out += f'''<article class="the-cong hien-dan" id="cong-{i+1}">
      <div class="the-cong__so the-cong__so--anh"><img src="assets/img/cong/cong-{i+1}.webp" width="160" height="160" alt="" loading="lazy"></div>
      <div><p class="nho">Cánh cổng {i+1}</p><h3>{nhan} <small>({p})</small></h3><p>{tom}</p>
      <details class="the-cong__sau"><summary>Tìm hiểu sâu hơn · {SAU[i+1][0] if i+1 in SAU else n}</summary><div>{the_sau(i+1) if i+1 in SAU else ('<p>' + sau.replace('<ul', '</p><ul', 1) if chip else '<p>' + sau + '</p>')}</div></details></div>
    </article>'''
    return out


def canh_ve_nha():
    nut = ''.join(
        f'<button type="button" class="vn-nut" data-cong="{i}" style="--i:{i};left:{x/1448*100:.2f}%;top:{y/1086*100:.2f}%" '
        f'aria-label="Cánh cổng {i+1}: {TOM_TAT[i][0]} ({CONG[i][0]})"><span>{i+1}</span></button>'
        for i, (x, y) in enumerate(VI_TRI_ANH))
    return f'''<div class="vn-canh" data-canh-cong>
      <img src="{ANH_VE_NHA}" srcset="{ANH_VE_NHA_NHO} 900w, {ANH_VE_NHA} 1448w" sizes="(max-width: 1240px) 100vw, 1200px" width="1448" height="1086"
        alt="Bình minh bên hồ sen: cây đại thụ với tám vòng sáng dọc thân cây từ gốc lên ngọn, mọi người ngồi thiền quay lưng hướng về logo Hơi thở tỉnh thức trên đóa sen giữa hồ">
      {nut}
    </div>'''


ve_nha = f'''
{bia_tranh('yogi', YOGI_ALT, 'Về nhà · Con đường Tỉnh thức Yogi · 8 nhánh Yoga', vung=yogi_vung(), them=yogi_vong(), ca_tranh=True)}

<section class="muc" style="padding-top:clamp(60px,8vw,100px)"><div class="khung">
  {tieu_muc('02', 'Tám con đường', 'Bát chi Yoga', 'Từ cách sống với người, với mình, đến thân, hơi thở và tâm. Đi qua từng cánh cổng để trở về.', lop='chu-vua')}
  <div class="ds-cong">{the_cong()}</div>
</div></section>

<section class="muc dai-phu" style="padding-top:clamp(60px,8vw,100px)"><div class="khung" style="max-width:760px">
  {tieu_muc('03', 'Một phút trở về', 'Thở cùng tôi', lop='chu-vua', sen=False)}
  {khung_le(vong_tho())}
</div></section>
<section class="muc"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan">
    <p class="so-muc"><b>04</b><i></i>Năm câu tự soi</p>
    <h2>Hôm nay bạn thế nào?</h2>
    <p class="mo">Mở từng câu, đọc chậm, trả lời trong lòng. Không có câu trả lời đúng hay sai.</p>
    <div class="anh-bo" style="margin-top:28px;aspect-ratio:1"><img src="assets/img/chap-tay.jpg" alt="Nguyễn Quý Nhơn ngồi thiền trong áo lanh trắng" loading="lazy"></div>
  </div>
  <div class="soi hien-dan">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in CAU_HOI)}
    <div class="the" style="margin-top:28px"><h3>Muốn được lắng nghe?</h3><p>Nếu một câu hỏi chạm vào điều bạn đang mang, hãy nhắn cho tôi. Đôi khi chỉ cần có người nghe.</p><div class="nhom-nut" style="margin-top:16px"><a class="nut" href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo</a></div></div>
  </div>
</div></section>
'''

# ================= Y ĐẠO =================
PP = [('Y học cổ truyền Việt Nam', 'Âm dương, ngũ hành, tạng phủ, kinh lạc. Xoa bóp, bấm huyệt, tác động cột sống.', 'gp'),
      ('Yoga trị liệu', 'Bài tập điều chỉnh theo thể trạng: cổ vai gáy, lưng, cơ xương khớp, tư thế. Hơi thở và thư giãn.', 'bt'),
      ('Naturopathy', 'Dinh dưỡng, lối sống, vận động và nghỉ ngơi, hỗ trợ khả năng tự điều hòa của cơ thể.', 'bt'),
      ('Kinesiology', 'Quan sát và đánh giá vận động, mối liên hệ giữa cơ, khớp, tư thế và chức năng.', 'bt'),
      ('Ayurveda', 'Dosha, dinh dưỡng và lối sống theo Ayurveda, Marma và chăm sóc cơ thể.', 'bt'),
      ('Khí công · Thiền · Hơi thở', 'Nền tảng để thân tâm lắng dịu, nghe được tín hiệu của cơ thể.', 'bt'),
      ('Reiki · Năng lượng bàn tay', 'Thực hành nhẹ nhàng để thư giãn. Hỗ trợ thư giãn, không thay thế điều trị.', 'tam-linh')]
# Ba tầng minh bạch (Thầy 17/12/2026, bảng P2): chỉ YHCT là chuyên môn hành nghề có giấy phép; các phương pháp học qua khóa/chứng nhận là thực hành bổ trợ;
# phương pháp năng lượng giữ nhãn "Góc nhìn văn hóa · tâm linh" (quy tắc 10 trong CLAUDE.md).
PP_TANG = {'gp': f'Chuyên môn YHCT được cấp phép · {GPHN}', 'bt': 'Thực hành bổ trợ', 'tam-linh': 'Góc nhìn văn hóa · tâm linh'}
BANG = [f'Giấy phép hành nghề khám bệnh, chữa bệnh số {GPHN}, Sở Y tế Quảng Ngãi, chức danh Y sỹ, phạm vi Y học cổ truyền',
        'Chứng chỉ đào tạo Chăm sóc sức khỏe cộng đồng bằng Tác động cột sống, Trường Trung cấp Y Dược Tuệ Tĩnh Hà Nội (6 tháng, 2022)',
        'Hội viên Hội Đông y thành phố Quảng Ngãi',
        'Chứng nhận đào tạo Giáo viên Yoga Việt Nam, Học viện Yoga Việt Nam (2020)',
        'Chứng nhận tập huấn người hướng dẫn tập luyện Yoga, Liên đoàn Yoga Việt Nam (2022)',
        'Chứng nhận quốc tế (học trực tuyến) Naturopathy, Kinesiology (2025) và Ayurveda (2026)',
        '<a href="chung-nhan.html">Xem ảnh bằng cấp và chứng nhận →</a>']

# ================= BẰNG CẤP VÀ CHỨNG NHẬN (Thầy gửi ảnh 05/12/2026) =================
# Ảnh trong site/assets/img/chung-nhan/ đã che ngày sinh, số căn cước, ngày cấp căn cước và địa chỉ (không đăng ảnh gốc).
# (khóa ảnh, nhãn loại, tên giấy tờ, đơn vị cấp · ngày, ghi chú)
CHUNG_NHAN = [
    ('01', 'Giấy phép hành nghề', 'Được phép hành nghề trong phạm vi Y học cổ truyền.', [
        ('gphn', 'Giấy phép hành nghề', 'Giấy phép hành nghề khám bệnh, chữa bệnh', 'Sở Y tế tỉnh Quảng Ngãi · 27/01/2026',
         'Số 802/QNG-GPHN. Chức danh chuyên môn: Y sỹ. Phạm vi hành nghề: Y học cổ truyền. Có thời hạn đến 27/01/2031.')]),
    ('02', 'Y học cổ truyền và chăm sóc sức khỏe', 'Học để chăm sóc bằng đôi bàn tay, trong khuôn khổ được phép.', [
        ('tac-dong-cot-song', 'Chứng chỉ đào tạo', 'Chăm sóc sức khỏe cộng đồng bằng Tác động cột sống', 'Trường Trung cấp Y Dược Tuệ Tĩnh Hà Nội · 30/11/2022',
         'Khóa học 6 tháng, từ 01/06/2022 đến 30/11/2022, xếp loại Giỏi. Tên đầy đủ ghi trên chứng chỉ: “Chăm sóc sức khỏe cộng đồng (Chữa bệnh không dùng thuốc) bằng Tác động cột sống”.'),
        ('hoi-dong-y', 'Hội viên', 'Hội viên Hội Đông y thành phố Quảng Ngãi', 'Hội Đông y Việt Nam',
         'Trình độ chuyên môn ghi trên thẻ: Y sĩ Y học cổ truyền. Tôi giữ mười tám chữ vàng của Hội làm lời nhắc: “Y đức trong sáng, Y thuật chuyên sâu, Vì sự nghiệp Đông y, Vì sức khỏe nhân dân”.')]),
    ('03', 'Yoga', 'Học để hướng dẫn người khác tập an toàn.', [
        ('yoga-hoc-vien', 'Chứng nhận đào tạo', 'Hoàn thành chương trình đào tạo Giáo viên Yoga Việt Nam', 'Học viện Yoga Việt Nam · Hà Nội, 06/05/2020',
         'Xếp loại Xuất sắc. Số 368/CN-YOGAVN.'),
        ('yoga-lien-doan', 'Chứng nhận tập huấn', 'Tập huấn chuyên môn thể thao đối với người hướng dẫn tập luyện, môn Yoga', 'Liên đoàn Yoga Việt Nam · Hà Nội, 21/11/2022',
         'Khóa tập huấn từ 22/10/2022 đến 20/11/2022. Quyết định số 86/QĐ-LĐYVN.')]),
    ('04', 'Chứng nhận quốc tế', 'Học trực tuyến để hiểu cơ thể từ nhiều góc nhìn. Đây là chứng nhận học tập, không phải giấy phép hành nghề.', [
        ('naturopathy', 'Học trực tuyến', 'Naturopathy Certification', 'Cấp ngày 14/09/2025 · Số 25-13974',
         'Chăm sóc sức khỏe tự nhiên: dinh dưỡng, lối sống, vận động và nghỉ ngơi.'),
        ('kinesiology', 'Học trực tuyến', 'Kinesiology Certification', 'Cấp ngày 14/09/2025 · Số 25-13980',
         'Quan sát vận động, mối liên hệ giữa cơ, khớp, tư thế và chức năng.'),
        ('ayurveda', 'Học trực tuyến', 'Ayurvedic Practitioner Certification', 'Cấp ngày 23/08/2026 · Số 26-24952',
         'Y học cổ truyền Ấn Độ: Dosha, dinh dưỡng và lối sống, Marma.')]),
    ('05', 'Trước khi đến với Y đạo', 'Tôi từng học và làm nghề kỹ thuật.', [
        ('ky-su', 'Bằng đại học', 'Bằng tốt nghiệp Đại học, danh hiệu Kỹ sư', 'Trường Đại học Sư phạm Kỹ thuật TP.HCM · 2009',
         'Ngành Điện khí hóa và Cung cấp điện, hệ chính quy, xếp hạng Khá.'),
        ('su-pham', 'Chứng chỉ', 'Chứng chỉ Sư phạm bậc 2', 'Trường Đại học Sư phạm Kỹ thuật TP.HCM · 10/04/2009',
         'Hoàn thành chương trình Sư phạm bậc 2.')]),
]
_KICH_CN = {}  # (rộng, cao) ảnh 640, đọc khi build để tránh nhảy trang
def _kich_cn(k):
    if k not in _KICH_CN:
        try:
            from PIL import Image
            _KICH_CN[k] = Image.open(SITE / 'assets' / 'img' / 'chung-nhan' / f'{k}-640.webp').size
        except Exception:
            _KICH_CN[k] = (640, 460)
    return _KICH_CN[k]

CN_NGAN = {'gphn': ('Giấy phép hành nghề', 'Y học cổ truyền · 2026'), 'tac-dong-cot-song': ('Tác động cột sống', 'Tuệ Tĩnh Hà Nội · 2022'), 'hoi-dong-y': ('Hội viên Hội Đông y', 'TP Quảng Ngãi'),
           'yoga-hoc-vien': ('Giáo viên Yoga', 'Học viện Yoga Việt Nam · 2020'), 'yoga-lien-doan': ('Người hướng dẫn Yoga', 'Liên đoàn Yoga Việt Nam · 2022'),
           'naturopathy': ('Chăm sóc tự nhiên', 'Naturopathy · 2025'), 'kinesiology': ('Hiểu cơ và vận động', 'Kinesiology · 2025'), 'ayurveda': ('Y học cổ truyền Ấn Độ', 'Ayurveda · 2026'),
           'ky-su': ('Bằng Kỹ sư', 'ĐH Sư phạm Kỹ thuật · 2009'), 'su-pham': ('Sư phạm bậc 2', 'ĐH Sư phạm Kỹ thuật · 2009')}  # tên ngắn cạnh ảnh; tên đúng trên giấy nằm trong "Xem chi tiết"


def the_cn(k, loai, ten, noi, ghi):
    w, h = _kich_cn(k)
    t, m = CN_NGAN[k]
    return (f'<div class="cn2"><a class="cn2__anh" href="assets/img/chung-nhan/{k}.webp" target="_blank" rel="noopener" aria-label="Xem ảnh lớn: {ten}">'
            f'<img src="assets/img/chung-nhan/{k}-640.webp" width="{w}" height="{h}" alt="{ten}, cấp cho Nguyễn Quý Nhơn" loading="lazy"></a>'
            f'<h3>{t}</h3><p>{m}</p>{mo_them("Xem chi tiết", f"<p><b>{ten}</b></p><p>{noi}</p><p>{ghi}</p>")}</div>')

TRU_COT = [('01', 'Tâm tỉnh thức', 'Quan sát bản thân, chánh niệm, quản lý cảm xúc, sống có nhận thức.'),
           ('02', 'Vận động dưỡng sinh', 'Yoga trị liệu, khí công, hơi thở, phục hồi chức năng vận động.'),
           ('03', 'Ăn uống cân bằng', 'Ăn thuận tự nhiên, hiểu âm dương và đặc tính thực phẩm.'),
           ('04', 'Trị liệu YHCT', 'Xoa bóp, bấm huyệt, châm cứu theo phạm vi chuyên môn, massage trị liệu.')]
DAO_DUC = ['Khiêm tốn trong học tập và hành nghề', 'Tôn trọng người bệnh và người học', 'Không hứa chữa khỏi mọi bệnh',
           'Không tạo sự lệ thuộc', 'Không tuyệt đối hóa một trường phái', 'Kết hợp kinh nghiệm truyền thống với tư duy khoa học']

# ================= MENU TỈNH THỨC (03/12/2026, theo master prompt Thầy duyệt) =================
# Trang tổng quan tinh-thuc.html + 5 trang con trong thư mục tinh-thuc/.
# Chữ in nguyên văn từ master prompt ở Triết lý, Lời cam kết, thông điệp Đèn Minh Tâm, Một ngày tỉnh thức.
# Chỗ chưa có nội dung ghi "Đang biên soạn", không đưa nội dung giả.

TT_TRANG = [  # (số, tên, đường dẫn, bước, mô tả ngắn, ảnh)
    ('01', 'Triết lý Sức khỏe Tỉnh thức Việt', 'tinh-thuc/triet-ly.html', 'Hiểu',
     'Ba lời nhắc cốt lõi và bốn trụ cột: nền tảng của Đức Nghiêm Trí.', 'chap-tay.jpg'),
    ('02', 'Đèn Minh Tâm', 'tinh-thuc/den-minh-tam.html', 'Ngộ',
     'Góc suy ngẫm về văn hóa phương Đông, nhân sinh và đời sống tỉnh thức.', 'thien-ao-nau.jpg'),
    ('03', 'Một ngày tỉnh thức', 'tinh-thuc/mot-ngay.html', 'Hành',
     'Những việc nhỏ buổi sáng, trưa, tối, có thể làm ngay tại nhà.', 'bang-day.jpg'),
    ('04', 'Thư viện tỉnh thức', 'tinh-thuc/thu-vien.html', 'Thức',
     'Kho bài viết, bài thiền, sách và tài liệu để học dần, đọc lâu.', 'ban-tay.jpg'),
    ('05', 'Lời cam kết', 'tinh-thuc/loi-cam-ket.html', 'Nền',
     'Năm nguyên tắc Quý Nhơn giữ khi chia sẻ và chăm sóc.', 'cham-soc-vai.jpg'),
]
TT_BUOC = CUA_TT
DANG_BS = '<span class="nhan-bs">Đang biên soạn</span>'


def chuong_dau(so, nhan, ten, dan, phu, goc=''):
    """Màn mở đầu trang con, cùng kiểu màn chương Minh Tâm; tên là H1 duy nhất của trang."""
    return f'''<section class="chuong chuong--dau" aria-labelledby="h1-trang" data-chuong>
  <div class="chuong__dau">
    <span class="chuong__hoa" aria-hidden="true"><i></i><b></b><img src="{goc}assets/dau-nyd-96.png" alt="" width="34" height="34"><b></b><i></i></span>
    {f'<p class="chuong__dan">{dan}</p>' if dan else ''}
  </div>
  <div class="chuong__giua">
    <p class="so-muc"><b>{so}</b><i></i>{nhan}</p>
    <h1 class="chuong__ten" id="h1-trang">{ten}</h1>
    <p class="chuong__phu">{phu}</p>
  </div>
  <span class="chuong__day" aria-hidden="true"></span>
</section>'''


def duong_tt(goc='', hien=''):
    """Thanh nhỏ Tỉnh Thức: 5 chuyên mục, đánh dấu trang đang xem."""
    o = [f'<a href="{goc}tinh-thuc.html"{" aria-current=page" if hien == "tq" else ""}>Tổng quan</a>']
    o += [f'<a href="{goc}{h}"{" aria-current=page" if hien == s else ""}><span>{s}</span>{t}</a>' for s, t, h, *_ in TT_TRANG]
    return f'<nav class="tt-nav" aria-label="Các chuyên mục Tỉnh Thức"><div class="khung">{"".join(o)}</div></nav>'


def buoc_tiep(so_ke, goc='../', loi=''):
    s, t, h, b, m, _ = next(x for x in TT_TRANG if x[0] == so_ke)
    return f'''<section class="muc" style="padding-top:0"><div class="khung">
  <a class="buoc-tiep hien-dan" href="{goc}{h}"><small>Bước tiếp theo · {b}</small><b>{s} · {t} →</b><span>{loi or m}</span></a>
  <p class="tt-cam-ket-nho"><a href="{goc}tinh-thuc/loi-cam-ket.html">Lời cam kết của Quý Nhơn</a> · Nội dung mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>'''


# ---------- Trang tổng quan ----------
# (trang tổng quan Tỉnh Thức nay dựng ở cuối file, sau BA_LOI, BUOI, BO_TH, CAM_KET)

# ---------- 01 Triết lý ----------
BA_LOI = [('Hiểu mình', 'Hiểu cơ thể, cảm xúc, thói quen, giới hạn và nhu cầu của bản thân.', 'Hôm nay cơ thể và tâm trí tôi đang như thế nào?'),
          ('Biết chăm sóc', 'Học cách ăn uống, vận động, nghỉ ngơi và chăm sóc sức khỏe phù hợp với hoàn cảnh của mình.', 'Tôi có thể làm điều gì tốt cho sức khỏe ngay hôm nay?'),
          ('Sống tỉnh thức', 'Biết quan sát, nhận diện và lựa chọn cách sống có ý thức, có trách nhiệm với bản thân và cộng đồng.', 'Tôi đang sống theo thói quen hay đang thực sự hiểu điều mình làm?')]
# (id, tên, ảnh, mô tả, [nội dung], [(bài liên quan, link)], (chữ nút, link))
BON_TRU = [
    ('tam', 'Tâm tỉnh thức', 'thien-ao-nau.jpg', 'Quan sát bản thân, chánh niệm, quản lý cảm xúc, sống có nhận thức.',
     ['Nhận diện cảm xúc', 'Quan sát tâm trí', 'Quản lý căng thẳng', 'Hơi thở và thiền tập', 'Nuôi dưỡng bình an', 'Thực hành chánh niệm trong đời sống'],
     [('Thở 4–6: một phút trở về', 'bai-viet/tho-4-6.html')], ('Đọc Đèn Minh Tâm', 'tinh-thuc/den-minh-tam.html')),
    ('van-dong', 'Vận động dưỡng sinh', 'bang-day.jpg', 'Yoga trị liệu, khí công, hơi thở, phục hồi chức năng vận động.',
     ['Yoga trị liệu', 'Vận động phù hợp', 'Dưỡng sinh', 'Chăm sóc hệ cơ xương khớp', 'Duy trì khả năng vận động', 'Phục hồi và tự chăm sóc tại nhà'],
     [], ('Xem tám cánh cổng Yoga', 'tam-nhanh-yoga.html')),
    ('an-uong', 'Ăn uống cân bằng', 'ban-tay.jpg', 'Ăn thuận tự nhiên, hiểu âm dương và đặc tính thực phẩm.',
     ['Dinh dưỡng căn bản', 'Ăn uống điều độ', 'Thực phẩm tự nhiên', 'Âm dương trong văn hóa dưỡng sinh', 'Ayurveda và thực dưỡng', 'Lựa chọn thực phẩm phù hợp với cá nhân'],
     [], ('Vào góc Dưỡng sinh của thư viện', 'tinh-thuc/thu-vien.html#duong-sinh')),
    ('yhct', 'Trị liệu và chăm sóc YHCT', 'cham-soc-vai.jpg', 'Xoa bóp, bấm huyệt, châm cứu theo phạm vi chuyên môn, massage trị liệu.',
     ['Kiến thức Y học cổ truyền', 'Xoa bóp và bấm huyệt', 'Chăm sóc sức khỏe tự nhiên', 'Nguyên lý âm dương, ngũ hành', 'Dưỡng sinh và phòng bệnh', 'Nhận biết giới hạn của các phương pháp chăm sóc'],
     [], ('Tìm hiểu Nhân Y Đạo', 'nyd-gt.html')),
]

# Ảnh 4 trụ cột: cắt từ ảnh ghép Thầy gửi 12/12/2026 (anh-goc/tru-cot/), không mặt người
TRU_ANH = {k: f'tru-cot/{k}.webp' for k in ('tam', 'van-dong', 'an-uong', 'yhct')}
TRU_BT = {'tam': 'thien', 'van-dong': 'yoga', 'an-uong': 'an-uong', 'yhct': 'xoa-bop'}
# Bốn trụ cột dạng bình phong 4 tấm (08/12/2026): mỗi tấm biểu tượng + tên + câu + nội dung (bấm mở) + nút
TRU_BP = [(id_, TRU_BT[id_], t, m, nd + [f'<a href="../{h}">{x}</a>' for x, h in bai], (nut, f'../{link}'))
          for id_, t, a, m, nd, bai, (nut, link) in BON_TRU]


def tru_cot(goc='../'):
    o = []
    for i, (id_, t, a, m, nd, bai, (nut, link)) in enumerate(BON_TRU, 1):
        lien = ''.join(f'<li><a href="{goc}{h}">{x}</a></li>' for x, h in bai) or f'<li>{DANG_BS}</li>'
        o.append(f'''<article class="tt-tru hien-dan" id="{id_}">
    <img src="{goc}assets/img/{a}" alt="" loading="lazy" width="600" height="600">
    <div>
      <p class="so-muc"><b>{i:02d}</b><i></i>Trụ cột {i}</p>
      <h3>{t}</h3>
      <p class="mo">{m}</p>
      <ul class="tt-chip">{''.join(f'<li>{x}</li>' for x in nd)}</ul>
      <p class="tt-lien"><b>Bài viết liên quan</b></p><ul class="tt-lien-ds">{lien}</ul>
      <a class="nut vien" href="{goc}{link}">{nut} →</a>
    </div>
  </article>''')
    return '\n  '.join(o)


# Tinh thần Đức Nghiêm Trí: nguyên văn Thầy gửi 11/12/2026, không sửa chữ.
TINH_THAN_DNT = [
    'Đức Nghiêm Trí không hướng đến việc xây dựng một hình tượng cá nhân, cũng không đặt ra một khuôn mẫu để mọi người phải noi theo.',
    'Đây là không gian chia sẻ tri thức, những điều chiêm nghiệm và các phương pháp thực hành chăm sóc sức khỏe thuận tự nhiên.',
    'Những nội dung được biên soạn từ quá trình học hỏi, nghiên cứu, thực hành và đối chiếu giữa các nền tảng tri thức phù hợp. Điều gì đã có cơ sở thì trình bày rõ căn cứ. Điều gì thuộc kinh nghiệm thì nói đúng là kinh nghiệm. Điều gì còn cần nghiên cứu thì không vội kết luận.',
    'Chúng ta cùng bắt đầu từ ba điều giản dị:',
]
TINH_THAN_BA = [('Hiểu mình', 'học cách nhận biết cơ thể, tâm trí, cảm xúc và những điều đang ảnh hưởng đến cuộc sống.'),
                ('Biết chăm sóc', 'học cách lựa chọn những hành động phù hợp để chăm sóc sức khỏe và nuôi dưỡng đời sống.'),
                ('Sống tỉnh thức', 'thực hành sự nhận biết trong từng hơi thở, lời nói, hành động và mối quan hệ.')]
TINH_THAN_SAU = ['Không ai cần phải hoàn hảo mới có thể bắt đầu. Không ai phải đi theo cùng một con đường. Mỗi người đều có hoàn cảnh, khả năng và nhịp chuyển hóa riêng.',
                 'Chúng ta chia sẻ để cùng học hỏi, thực hành để tự mình trải nghiệm, lắng nghe để hiểu nhau và đồng hành để những điều lành có thể lan tỏa.']
TINH_THAN_KHOI = f'''<section class="muc tinh-than" id="tinh-than-duc-nghiem-tri"><div class="khung tt-doc hien-dan">
  <h2>Tinh thần Đức Nghiêm Trí</h2>
  <p class="nghieng">Cùng nhau hiểu mình – Biết chăm sóc – Sống tỉnh thức</p>
  {''.join(f'<p>{x}</p>' for x in TINH_THAN_DNT)}
  {''.join(f'<p><b>{t}</b> – {m}</p>' for t, m in TINH_THAN_BA)}
  {''.join(f'<p>{x}</p>' for x in TINH_THAN_SAU)}
  <p class="tinh-than__ket"><b>Một niệm tỉnh thức – Một hành động lành – Một đời sống an vui.</b></p>
</div></section>'''
# Ba lời nhắc = ba cánh cửa vòm (Thầy 12/12/2026: "thiết kế lại 3 ô thành những cánh cửa sinh động"). Chữ giữ nguyên BA_LOI.
# Mỗi cửa: (ảnh trong assets/img/ không đuôi, có .webp + .jpg; href kiểu cũ; tên trang đến). CSS .bln-* cuối style.css.
BA_LOI_CUA = [('goc-hieu-minh/bai-01-720', 've-nha.html', 'Về nhà – Hiểu mình'),
              ('goc-hieu-minh/bai-13-720', 'phap-lanh.html', 'Thực hành'),
              ('goc-hieu-minh/bai-07-720', 'hanh-trinh-tt.html', 'Hành trình tỉnh thức')]


def ba_loi_cua(goc=''):
    o = ''
    for i, ((t, m, q), (anh, h, den)) in enumerate(zip(BA_LOI, BA_LOI_CUA), 1):
        h = goc + h
        o += (f'<article class="bln__o hien-dan">'
              f'<a class="bln__vom" href="{h}" tabindex="-1" aria-hidden="true"><picture><source srcset="{goc}assets/img/{anh}.webp" type="image/webp">'
              f'<img src="{goc}assets/img/{anh}.jpg" alt="" loading="lazy"></picture><span class="bln__sang"></span></a>'
              f'<span class="bln__so">{i:02d}</span>'
              f'<div class="bln__chu"><h3><a href="{h}">{t}</a></h3><p>{m}</p>'
              f'<details class="bln__hoi"><summary>Câu hỏi thực hành</summary><p>{q}</p></details>'
              f'<a class="bln__di" href="{h}">Bước vào {den} <i aria-hidden="true">→</i></a></div></article>')
    return f'<div class="bln">{o}</div>'


triet_ly = f'''
{chuong_dau('01', 'Tỉnh Thức · Hiểu', 'Sức khỏe Tỉnh thức Việt', 'Sức khỏe bắt đầu từ sự hiểu mình.', 'Nền tảng tư tưởng của Đức Nghiêm Trí', '../')}
{TINH_THAN_KHOI}
{duong_tt('../', '01')}
<section class="muc"><div class="khung tt-doc hien-dan">
  <p>Sức khỏe không chỉ là điều chúng ta tìm kiếm khi đau ốm. Đó còn là cách chúng ta lắng nghe cơ thể, chăm sóc tâm trí, điều chỉnh lối sống và chủ động nuôi dưỡng sức khỏe mỗi ngày.</p>
  <p>Sức khỏe Tỉnh thức Việt hướng mỗi người trở về với những điều căn bản: hiểu mình, biết chăm sóc và sống hài hòa với tự nhiên.</p>
</div></section>
<section class="muc dai-phu" style="padding-top:clamp(50px,7vw,90px)"><div class="khung">
  {tieu_muc('·', 'Ba lời nhắc', 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức', lop='chu-vua', sen=False)}
  {ba_loi_cua('../')}
</div></section>
<section class="muc"><div class="khung">
  {tieu_muc('·', 'Bốn trụ cột', 'Sức khỏe Tỉnh thức Việt', 'Đây là mô hình giáo dục và định hướng thực hành của Đức Nghiêm Trí, không phải bốn yếu tố duy nhất quyết định sức khỏe.', lop='chu-vua', sen=False)}
  {binh_phong(TRU_BP, TRU_ANH)}
</div></section>
{buoc_tiep('02')}
'''

# ---------- 02 Đèn Minh Tâm ----------
NHOM_DMT = [('Minh tâm', ['Quan sát tâm', 'Nhận diện tham, sân, si trong đời sống', 'Hiểu cảm xúc và phản ứng của bản thân']),
            ('Đạo sống', ['Lòng biết ơn', 'Sự khiêm cung', 'Nhân ái và trách nhiệm', 'Đạo làm người']),
            ('Văn hóa phương Đông', ['Âm dương', 'Ngũ hành', 'Quan niệm sống thuận tự nhiên', 'Văn hóa dưỡng sinh']),
            ('Thiền trong đời sống', ['Ăn trong tỉnh thức', 'Đi trong tỉnh thức', 'Làm việc trong tỉnh thức', 'Lắng nghe trong tỉnh thức']),
            ('Suy ngẫm nhân sinh', ['Câu chuyện đời sống', 'Những bài học từ thực hành', 'Chiêm nghiệm về thân, tâm và cuộc sống'])]

# Bài "Thắp đèn Minh Tâm" (Thầy gửi 06/12/2026, nguyên văn)
TDMT_DAN = ['Trong cuộc sống, chúng ta thường tìm kiếm ánh sáng từ bên ngoài: một người dẫn đường, một lời khuyên, một phương pháp hay một niềm tin để nương tựa.',
            'Nhưng đã bao giờ chúng ta dành thời gian thắp lên ngọn đèn hiểu biết ngay trong chính mình?',
            'Minh Tâm là hình ảnh biểu trưng cho một tâm trí sáng rõ, biết quan sát, biết phân biệt và biết nhìn lại chính mình. Thắp đèn Minh Tâm không phải là cầu xin một nguồn năng lượng bên ngoài ban phát sự bình an, mà là một lời nhắc nhở mỗi người chủ động nuôi dưỡng sự sáng suốt qua hiểu biết, tự quan sát và hành động đúng đắn.']
TDMT_BIEU = [('den', 'Ngọn đèn', 'tượng trưng cho trí tuệ.'), ('mat-troi', 'Ánh sáng', 'tượng trưng cho sự nhận biết.'),
             ('nui', 'Bóng tối', 'tượng trưng cho những điều ta chưa hiểu, những thói quen vô thức, định kiến, nóng giận và sự thiếu quan sát.')]
TDMT_Y = ['Khi chưa hiểu mình, con người dễ phản ứng theo cảm xúc, chạy theo hoàn cảnh và tìm kiếm sự an ổn từ những điều bên ngoài.',
          'Khi biết dừng lại, quan sát và suy xét, ta có cơ hội nhận ra điều gì đang diễn ra trong thân, tâm và hành vi của mình.',
          'Minh Tâm vì vậy không phải là một trạng thái hoàn hảo, không bao giờ buồn giận hay sai lầm. Đó là quá trình học cách nhận biết những gì đang xảy ra và chịu trách nhiệm với lựa chọn của bản thân.']
TDMT_BA = [('yoga', 'Sáng nơi thân', 'Biết lắng nghe những tín hiệu của cơ thể, nhận ra giới hạn, nhu cầu nghỉ ngơi và chăm sóc sức khỏe.'),
           ('sen', 'Sáng nơi tâm', 'Nhận diện cảm xúc, suy nghĩ và những phản ứng đang chi phối mình.'),
           ('den', 'Sáng nơi trí', 'Biết học hỏi, suy xét, phân biệt điều phù hợp và lựa chọn hành động có trách nhiệm.')]
TDMT_BUOC = ['Dừng lại trong một không gian yên tĩnh.', 'Ngồi thoải mái, nhận biết cơ thể và hơi thở tự nhiên.', 'Nhìn lại một việc đã xảy ra trong ngày.',
             'Tự hỏi: Điều gì đã khiến mình phản ứng như vậy? Mình đã hiểu đúng sự việc chưa?', 'Nhận diện một điều cần điều chỉnh và chọn một hành động cụ thể cho ngày tiếp theo.']
TDMT_HOI = ['Hôm nay tôi đã thực sự hiểu mình chưa?', 'Tôi đang sống bằng sự nhận biết hay chỉ phản ứng theo thói quen?',
            'Có điều gì tôi cần nhìn lại thay vì tiếp tục đổ lỗi cho hoàn cảnh?']

# Tự soi tâm (Thầy gửi 07/12/2026, nguyên văn): 5 thẻ hiện lần lượt, người đọc tự trả lời trong lòng, không nhập liệu, không đăng nhập.
# Mỗi câu tách (câu hỏi chính, phần gợi suy ngẫm). JS: [data-tu-soi] trong main.js. Không có JS thì 5 thẻ hiện thành danh sách.
TSM_HOI = [('Thân tôi hôm nay thế nào?', 'Tôi có đang lắng nghe những tín hiệu của cơ thể, hay vẫn mải miết sống mà quên chăm sóc chính mình?'),
           ('Tâm tôi đang an hay động?', 'Điều gì đang hiện diện trong tôi: bình an, lo lắng, giận hờn hay bất an? Tôi có đủ lặng để nhận biết mà không phán xét?'),
           ('Tôi đang nuôi dưỡng tâm mình bằng điều gì?', 'Những suy nghĩ, lời nói và cảm xúc hôm nay đang giúp tôi khỏe mạnh hơn hay khiến thân tâm thêm mỏi mệt?'),
           ('Tôi đã sống tỉnh thức trong cách ăn, cách thở và cách hành xử chưa?', 'Hay vẫn đang để những thói quen vô thức dẫn dắt đời sống?'),
           ('Ngày mai, tôi có thể thay đổi một điều nhỏ nào để sống khỏe và an lành hơn?', 'Một hơi thở chánh niệm, một bữa ăn điều độ, một lời nói hiền hòa hay một chút vận động cho thân thể?')]
TSM_NHAN = ['Chăm sóc sức khỏe không chỉ là chăm sóc thân thể, mà còn là học cách hiểu tâm mình, nuôi dưỡng trí sáng và điều chỉnh từng thói quen trong đời sống.',
            'Mỗi ngày dành một phút nhìn lại chính mình.<br>Hiểu mình hơn một chút, chăm sóc mình tốt hơn một chút.']


def tu_soi_tam(goc='../'):
    n = len(TSM_HOI)
    the = ''.join(f'<li class="tsm__the" id="soi-{i}" aria-label="Câu {i} trên {n}"><span class="tsm__so">{i:02d}<i>/ 0{n}</i></span>'
                  f'<p class="tsm__hoi">{h}</p><p class="tsm__goi">{g}</p></li>' for i, (h, g) in enumerate(TSM_HOI, 1))
    the += (f'<li class="tsm__the tsm__the--ket" id="soi-loi-nhan" aria-label="Lời nhắn cuối"><img class="tsm__hoa" src="{goc}assets/dau-nyd-96.png" alt="" width="56" height="56" loading="lazy">'
            f'<span class="tsm__so tsm__so--chu">Lời nhắn</span>{"".join(f"<p>{x}</p>" for x in TSM_NHAN)}'
            '<div class="tsm__cuoi"><button type="button" class="nut vien" data-tsm-lai hidden>Soi lại từ đầu</button>'
            '<a href="#" class="nut" data-mo-tho>1 phút tĩnh tâm</a></div></li>')
    cham = ''.join(f'<button type="button" class="tsm__cham" data-tsm-di="{i}" aria-label="{"Lời nhắn cuối" if i == n else f"Câu {i + 1}"}"></button>' for i in range(n + 1))
    return f'''<div class="tsm hien-dan" id="tu-soi-tam" data-tu-soi>
  <img class="tsm__logo" src="{goc}assets/dau-nyd-96.png" alt="" width="48" height="48" loading="lazy">
  <h3 class="tsm__ten">Tự soi tâm</h3>
  <p class="tsm__phu">Phút tĩnh thức – Trở về chăm sóc chính mình</p>
  <p class="tsm__dan">Năm câu hỏi hiện lần lượt. Đọc chậm, dừng lại và tự trả lời trong lòng. Không cần ghi lại, không cần đăng nhập.</p>
  <ol class="tsm__ds" aria-live="polite">{the}</ol>
  <div class="tsm__dieu" hidden>
    <button type="button" class="tsm__lui" data-tsm-lui aria-label="Câu trước">←</button>
    <div class="tsm__chams">{cham}</div>
    <button type="button" class="nut tsm__toi" data-tsm-toi>Câu tiếp</button>
  </div>
</div>'''

# Tranh "Thực hành Thắp Đèn Minh Tâm – 5 bước" (Thầy gửi 06/12/2026): mỗi bước, hình giữa và dải dưới là nút nhảy tới nội dung trong trang.
# Đã đổi logo cũ + dòng thiếu dấu và hoa sen dưới người ngồi thiền sang hoa hướng dương (anh-goc/bia/sua_chu_minh_tam.py).
TDMT_O = [('#buoc-1', 'Bước 1 · Dừng lại', 33.4, 25.5, 33.4, 14), ('#buoc-2', 'Bước 2 · Thư giãn – Nhận biết', 64, 40.3, 33.4, 18.6),
          ('#buoc-3', 'Bước 3 · Nhìn lại', 57.5, 64.5, 33.5, 18.5), ('#buoc-4', 'Bước 4 · Tự hỏi', 9.4, 64.5, 31, 18),
          ('#buoc-5', 'Bước 5 · Điều chỉnh và hành động', 2.6, 40.3, 34, 19), ('#thap-den', 'Thắp đèn Minh Tâm · Lời dẫn', 40, 42, 20, 24),
          ('#thuc-hanh-thap-den', 'Thực hành mỗi ngày', 5.8, 86.1, 27.5, 9.1), ('#y-nghia-den', 'Hiểu mình hơn · Ý nghĩa ngọn đèn', 35.9, 86.1, 17.5, 9.1),
          ('#ba-anh-sang', 'Bình an hơn · Ba ánh sáng', 55.9, 86.1, 18.3, 9.1), ('#tu-van-minh-tam', 'Sống ý thức hơn · Câu hỏi tự vấn', 75.9, 86.1, 20.9, 9.1)]
TDMT_BIA = bia_tranh('minh-tam-5-buoc', 'Tranh Thực hành Thắp Đèn Minh Tâm, 5 bước thực hành đơn giản mỗi ngày quanh người ngồi thiền ngắm bình minh: 1 Dừng lại, 2 Thư giãn – Nhận biết, 3 Nhìn lại, 4 Tự hỏi, 5 Điều chỉnh và hành động; dải dưới: Thực hành mỗi ngày, Hiểu mình hơn, Bình an hơn, Sống ý thức hơn',
                     'Thực hành Thắp Đèn Minh Tâm · 5 bước', vung=TDMT_O, them='<p class="bia-tranh__nhan">Mỗi bước trên tranh là một nút, chạm để đọc phần thực hành</p>',
                     the='h2', ma='h2-minh-tam-5-buoc', lop='mt5-bia', goc='../', ca_tranh=True)


def thap_den_mt():
    return f"""<section class="muc dai-phu" id="thap-den"><div class="khung tt-doc">
  {tieu_muc('·', 'Thắp đèn Minh Tâm', 'Thắp đèn Minh Tâm', 'Thắp sáng sự hiểu biết – soi đường trở về chính mình', lop='chu-vua', sen=False)}
  <div class="hien-dan"><p class="tom-chot">{TDMT_DAN[1]}</p>{doc_them(''.join(f'<p>{p}</p>' for p in TDMT_DAN), 'Đọc lời dẫn')}</div>
</div></section>
<section class="muc" id="y-nghia-den"><div class="khung tt-doc">
  {tieu_muc('·', 'Ý nghĩa', 'Ý nghĩa của ngọn đèn Minh Tâm', lop='chu-vua', sen=False)}
  <div class="dmt-bieu hien-dan">{''.join(f'<div>{bt(b, "bt dmt-bieu__bt")}<b>{t}</b><span>{m}</span></div>' for b, t, m in TDMT_BIEU)}</div>
  <div class="hien-dan"><p class="tom-chot">{TDMT_Y[2].split('. ')[0]}.</p>{doc_them(''.join(f'<p>{p}</p>' for p in TDMT_Y))}</div>
</div></section>
<section class="muc dai-phu" id="ba-anh-sang"><div class="khung">
  <!--BAS_DMT-->
  {doc_them('<div class="luoi luoi-3">' + ''.join(f'<div class="the gm-hanh">{bt(b, "bt gm-hanh__bt")}<h3>{t}</h3><p>{m}</p></div>' for b, t, m in TDMT_BA) + '</div>', 'Đọc ba ánh sáng')}
</div></section>
<section class="muc" id="thuc-hanh-thap-den"><div class="khung tt-doc">
  {tieu_muc('·', 'Thực hành', 'Thực hành thắp đèn Minh Tâm', 'Mỗi ngày, hãy dành một khoảng thời gian ngắn để thực hành:', lop='chu-vua', sen=False)}
  <ol class="dmt-buoc hien-dan">{''.join(f'<li id="buoc-{i}"><span>{i}</span><p>{x}</p></li>' for i, x in enumerate(TDMT_BUOC, 1))}</ol>
  <p class="gm-nhan hien-dan">Có thể thắp một ngọn đèn thật như một nghi thức nhắc nhở, nhưng giá trị cốt lõi không nằm ở ngọn đèn bên ngoài mà ở sự tỉnh táo được nuôi dưỡng trong đời sống.</p>
</div></section>
<section class="muc dai-phu" id="tu-van-minh-tam"><div class="khung tt-doc">
  {tieu_muc('·', 'Câu hỏi tự vấn', 'Câu hỏi tự vấn', lop='chu-vua', sen=False)}
  <ul class="tt-hoi-ds hien-dan">{''.join(f'<li>{x}</li>' for x in TDMT_HOI)}</ul>
  <div class="cc-trich hien-dan"><p>Thắp một ngọn đèn không làm thế giới hết bóng tối. Nhưng nó giúp ta nhìn rõ hơn con đường mình đang đi.</p><cite>THÔNG ĐIỆP MINH TÂM</cite></div>
  {tu_soi_tam()}
  <div class="tt-an-toan hien-dan" id="dong-gop-minh-tam"><b>Đóng góp tùy tâm</b><p>Thực hành Thắp đèn Minh Tâm là bằng sự đóng góp tuỳ tâm để duy trì trang web - chương trình phụng sự cộng đồng ĐỨC NGHIÊM TRÍ.</p><div class="mt-tk">
    <img class="mt-tk__qr" src="../assets/img/minh-tam-vietqr.svg" alt="Mã VietQR tài khoản MB Bank 34175117686688, Nguyen Quy Nhon, nội dung Thap den Minh Tam" width="264" height="264" loading="lazy">
    <dl class="mt-tk__ds">
      <div><dt>Ngân hàng</dt><dd>MB Bank (Ngân hàng Quân đội)</dd></div>
      <div><dt>Số tài khoản</dt><dd><b>34175117686688</b> <button type="button" class="mt-tk__chep" data-chep="34175117686688">Chép số</button></dd></div>
      <div><dt>Chủ tài khoản</dt><dd>NGUYEN QUY NHON</dd></div>
      <div><dt>Nội dung gợi ý</dt><dd>Thap den Minh Tam</dd></div>
    </dl>
  </div>
  <p class="mo" style="margin:14px 0 0">Quét mã bằng ứng dụng ngân hàng, số tiền tùy tâm. Đây là tài khoản riêng cho Đèn Minh Tâm, tách với học phí khóa học. Web không thu tiền trực tuyến và không lưu thông tin chuyển khoản. Cần hỏi thêm, xin nhắn Zalo <a href="{ZALO}" target="_blank" rel="noopener">0915.472.315</a>.</p></div>
</div></section>
"""

# Nội dung bài Thở 4–6 dùng chung: trang bài và mục Phút tĩnh tâm ở Đèn Minh Tâm (Thầy 10/12/2026).
THO_46 = '''
  <p class="nghieng">Bạn không cần một căn phòng yên tĩnh hay một giờ rảnh rỗi. Chỉ cần một phút, và hơi thở bạn vẫn luôn mang theo.</p>
  <h2>Vì sao lại là 4 và 6?</h2>
  <p>Khi thở ra dài hơn hít vào, cơ thể thường dịu lại. Nhịp tim chậm hơn, vai hạ xuống, tâm trí bớt chạy. Hít vào 4 giây, thở ra 6 giây, mỗi phút chừng sáu nhịp, là một nhịp dễ theo với nhiều người.</p>
  <h2>Cách thực hành</h2>
  <ol>
    <li>Ngồi thẳng lưng, hai bàn chân chạm đất, thả lỏng vai và hàm.</li>
    <li>Hít vào bằng mũi, đếm thầm 1, 2, 3, 4. Để bụng phồng nhẹ.</li>
    <li>Thở ra chậm bằng mũi hoặc miệng, đếm 1 đến 6. Để bụng xẹp tự nhiên.</li>
    <li>Lặp lại sáu lần. Nếu tâm trí đi lạc, nhẹ nhàng đưa nó về với con số.</li>
  </ol>
  <p>Nếu thấy hụt hơi, hãy rút ngắn còn 3 và 5. Thở không phải là một bài kiểm tra. Nếu thấy chóng mặt hay khó chịu, hãy dừng lại và thở bình thường.</p>
  <div class="khung-le" style="margin:40px 0">''' + vong_tho() + '''</div>
  <h2>Khi nào nên thở 4–6?</h2>
  <p>Trước một cuộc gọi khó, sau khi đọc một tin làm bạn lo, khi nằm mãi không ngủ được, hoặc đơn giản là giữa hai việc trong ngày. Một phút ngắn ngủi ấy là lúc bạn trở về nhà.</p>
'''


def the_bt(ds):
    """Thẻ lối vào có biểu tượng (Không gian, Thông điệp nhân sinh): ds = [(href, biểu tượng, tên, một dòng)]."""
    return '<div class="kg-cua__luoi kg-bt">' + ''.join(
        f'<a class="kg-cua__the hien-dan" href="{h}"><span class="kg-bt__ic" aria-hidden="true">{ic}</span><b>{t}</b><span>{m}</span></a>' for h, ic, t, m in ds) + '</div>'


# Mô tả ảnh cổng vòm (17/12/2026, bảng P0 SEO): ảnh nào có mô tả thì ghi alt, còn lại là ảnh trang trí cạnh tên thẻ.
CONG_ALT = {'cong-kg/giang-vien': 'Bàn học gỗ bên cửa sổ, đèn bàn, sách mở và bình hoa nhỏ',
            'cong-kg/nen-tang-nghe': 'Sách và sổ ghi chép mở trên bàn gỗ, ánh nắng chiều qua khung cửa tre',
            'cong-kg/hoat-dong': 'Nhóm người ngồi thành vòng tròn dưới gốc cây lớn trên bãi cỏ',
            'cong-kg/phung-su': 'Mọi người ngồi quây quần dưới tán cây cổ thụ trong nắng sớm',
            'cong-kg/nhat-ky-ht': 'Buổi sinh hoạt ngồi vòng tròn dưới tán cây, ánh nắng dịu',
            'cong-kg/yoga-tri-lieu': 'Ba người ngồi tập trên thảm giữa đồi cỏ lúc bình minh',
            'cong-kg/yhct': 'Đóa sen hồng trước tấm tranh kinh lạc cổ',
            'cong-kg/cham-soc': 'Cối đá giã thảo dược, gừng, táo đỏ trên phiến đá',
            'cong-kg/thu-vien': 'Chén trà có hoa vàng cạnh tấm thảm cuộn trên bàn gỗ',
            'cong-kg/online': 'Máy tính xách tay giữa vườn, đóa sen nở phía trước',
            'cong-kg/hanh-trinh': 'Đèn đá sáng giữa vườn, người ngồi quay lưng nhìn về phía nắng',
            'cong-kg/thanh-vien': 'Đóa hoa vàng nở trên mặt nước',
            'cong-kg/mt-biet-on': 'Đóa sen sáng trên mặt nước lặng'}


def cong_vao(ds, nhan='Cổng', goc=''):
    """Cánh cổng hình vòm (Thầy 10/12/2026: trang menu chỉ hiện các cánh cổng, duyệt theo sơ đồ thư mục).
    ds = [(href, ảnh hoặc '', biểu tượng, tên, một dòng)]. Ảnh: đường dẫn trong assets/img/ không đuôi (có .webp + .jpg)."""
    o = ''
    for i, (h, anh, ic, t, m) in enumerate(ds, 1):
        hinh = (f'<picture><source srcset="{goc}assets/img/{anh}.webp" type="image/webp"><img src="{goc}assets/img/{anh}.jpg" alt="{CONG_ALT.get(anh, '')}" loading="lazy" decoding="async"></picture>'
                if anh else f'<span class="cong-vao__ic" aria-hidden="true">{ic}</span>')
        o += (f'<a class="cong-vao__o hien-dan" href="{h}"><span class="cong-vao__vom">{hinh}</span>'
              f'<span class="cong-vao__chu"><b>{t}</b><span>{m}</span><i>Bước vào →</i></span></a>')
    return f'<div class="cong-vao cong-vao--{len(ds)}">{o}</div>'


def cong_trang(nhan, ten, ds, tam, dan='Chọn một cánh cổng để bước vào.', them='', mo=''):
    """Trang menu chính dạng cổng (Thầy 10–11/12/2026): chỉ tên menu + các cánh cổng + lối nhỏ vào Thư mục tạm.
    Thầy 11/12/2026: bỏ dòng "Ba/Bốn/Năm cánh cổng…" và "Chọn một cánh cổng…", chỉ để khung cổng (ten, dan giữ tham số cho khỏi sửa nơi gọi)."""
    return f'''
<section class="muc cong-trang"><div class="khung">
  <h1 class="cong-trang__nhan hien-dan">{nhan}</h1>
  {f'<p class="cong-trang__mo hien-dan">{mo}</p>' if mo else ''}
  {cong_vao(ds)}
  {them}{''  # Lệnh tinh giản 13/12/2026: bỏ lối "Thư mục tạm →" khỏi trang cổng (trang tạm vẫn giữ, noindex, cho quản trị)
}
</div></section>
'''

# Trang Thắp đèn Minh Tâm (Thầy 10/12/2026 tối): ba mục Ý nghĩa · Phút tĩnh tâm (bài thở 4–6) · Biết ơn nhân duyên (thực hành thắp đèn + gieo duyên tùy tâm, TK MB Bank).
MT_BA = [('#y-nghia', bt('den', 'bt'), 'Ý nghĩa', 'Ý nghĩa ngọn đèn Minh Tâm và ba ánh sáng cần nuôi dưỡng.'),
         ('#phut-tinh-tam', bt('tho', 'bt'), 'Phút tĩnh tâm', 'Hít vào 4 giây, thở ra 6 giây: một phút trở về.'),
         ('#biet-on-nhan-duyen', bt('sen', 'bt'), 'Biết ơn nhân duyên', 'Năm bước thắp đèn mỗi ngày và gieo duyên tùy tâm.')]
# Thầy 11/12/2026: ba thẻ quá đơn điệu → cổng vòm có tranh theo ý từng chữ (anh-goc/cong-kg/cat2.py):
# Ý nghĩa = chính Đèn Minh Tâm (SVG) đang sáng; Phút tĩnh tâm = người ngồi thiền quay lưng đón bình minh; Biết ơn nhân duyên = đóa sen sáng trên mặt nước lặng.
MT_ANH = ('', 'cong-kg/mt-tinh-tam', 'cong-kg/mt-biet-on')  # Ý nghĩa: vẽ chính Đèn Minh Tâm (den_minh_tam), đèn sáng, hào quang thở


def _mt_phan(html, ma):
    """Lấy một khối <section> theo id trong thap_den_mt()."""
    for k in html.split('<section ')[1:]:
        if f'id="{ma}"' in k.split('>', 1)[0]:
            return '<section ' + k
    raise KeyError(ma)


def _mt_dau(so, ten, phu, ma):
    return f'''<section class="muc mt-phan" id="{ma}" style="padding-bottom:0"><div class="khung">
  {tieu_muc(so, 'Thắp đèn Minh Tâm', ten, phu, lop='chu-vua')}
</div></section>'''


_MT = thap_den_mt()
den_minh_tam_trang = f'''
{chuong_dau('·', 'Không gian', 'Thắp đèn Minh Tâm', 'Góc nhìn văn hóa · tâm linh', 'Một ngọn đèn không làm thay con đường của người đi, nhưng có thể giúp người ấy nhìn rõ bước chân mình.', '../')}
<section class="muc kg-cua mt-ba" style="padding-top:clamp(24px,3vw,40px)"><div class="khung">{cong_vao([(h, a, den_minh_tam() if not a else ic, t, m) for (h, ic, t, m), a in zip(MT_BA, MT_ANH)], goc='../')}
  <p class="giua mt-chiem"><a href="../phap-lanh/108-loi-nguyen.html">Lời chiêm nghiệm · mỗi ngày một lời nguyện lành →</a></p></div></section>
{_mt_dau('01', 'Ý nghĩa', 'Ý nghĩa của ngọn đèn Minh Tâm', 'y-nghia')}
<section class="muc" style="padding-top:20px"><div class="khung tt-doc hien-dan">
  <span class="nhan tam-linh">Góc nhìn văn hóa · tâm linh</span>
  <p style="margin-top:18px">Đèn Minh Tâm là góc chia sẻ những suy ngẫm về văn hóa, triết lý phương Đông, nhân sinh và đời sống tỉnh thức.</p>
  <p class="mo">Những bài viết ở đây là chiêm nghiệm cá nhân và góc nhìn văn hóa, không phải kết luận khoa học, cũng không thay thế lời khuyên y khoa.</p>
</div></section>
{_mt_phan(_MT, 'thap-den')}{_mt_phan(_MT, 'y-nghia-den')}{_mt_phan(_MT, 'ba-anh-sang')}
<section class="muc" style="padding-top:clamp(50px,7vw,90px)"><div class="khung">
  {tieu_muc('·', 'Năm nhóm suy ngẫm', 'Soi lại bước chân mình', lop='chu-vua', sen=False)}
  {so_do_vong('Năm nhóm suy ngẫm', [('', DMT_BT[i], t, f'{t}: ' + ' · '.join(ds)) for i, (t, ds) in enumerate(NHOM_DMT)], goc='../', nhan='Chạm từng ô để xem các chủ đề')}
  <p style="text-align:center;margin-top:14px">{DANG_BS}</p>
</div></section>
{_mt_dau('02', 'Phút tĩnh tâm', 'Thở 4–6: một phút trở về với chính mình', 'phut-tinh-tam')}
<section class="muc" style="padding-top:20px"><div class="khung bai">
  <p class="nghieng">Bạn không cần một căn phòng yên tĩnh hay một giờ rảnh rỗi. Chỉ cần một phút, và hơi thở bạn vẫn luôn mang theo.</p>
  <p>Bài thở 4–6 có hướng dẫn từng bước, vòng thở và lưu ý an toàn nằm ở mục Thực hành.</p>
  <!-- Thầy 12/12/2026: bài tập thở đặt một bản gốc trong hệ thống thực hành, nơi khác dẫn link sang. -->
  <div class="nhom-nut" style="justify-content:center;margin-top:22px"><a class="nut" href="../bai-viet/tho-4-6.html">Thực hành Thở 4–6 →</a><a href="#" class="nut vien" data-mo-tho>1 phút tĩnh tâm</a></div>
</div></section>
{_mt_dau('03', 'Biết ơn nhân duyên', 'Thực hành và gieo duyên tùy tâm', 'biet-on-nhan-duyen')}
{TDMT_BIA}
{_mt_phan(_MT, 'thuc-hanh-thap-den')}{_mt_phan(_MT, 'tu-van-minh-tam').replace('<b>Đóng góp tùy tâm</b>', '<b>Gieo duyên tùy tâm</b>')}
'''

# ---------- 03 Một ngày tỉnh thức ----------
BUOI = [('Buổi sáng', 'Trở về với thân', '5–15 phút', ['Thức dậy và nhận biết hơi thở', 'Uống nước theo nhu cầu cơ thể', 'Vận động nhẹ', 'Khởi động các khớp', 'Dành vài phút định hướng ngày mới']),
        ('Buổi trưa', 'Nuôi dưỡng thân', '5–10 phút', ['Ăn chậm và chú ý cảm nhận bữa ăn', 'Ngồi đúng tư thế', 'Thay đổi tư thế khi cần', 'Thả lỏng vai gáy', 'Nghỉ ngơi phù hợp']),
        ('Buổi tối', 'Lắng lại với tâm', '5–15 phút', ['Giảm tiếp xúc màn hình trước giờ ngủ', 'Thư giãn cơ thể', 'Thở nhẹ nhàng, không gắng sức', 'Nhìn lại một điều tốt đẹp trong ngày', 'Nhận diện điều cần điều chỉnh ngày mai'])]
BO_TH = ['7 ngày lắng nghe cơ thể', '7 ngày chăm sóc cột sống', '7 ngày thực hành hơi thở', '21 ngày xây dựng thói quen sống tỉnh thức']

# (mot_ngay dời xuống sau khối THỰC HÀNH · GIAI ĐOẠN 1 vì dùng bài các Góc)


# ---------- Các "Góc" bài đọc (Thầy gửi 11/12/2026): Góc Hiểu mình, Góc Dưỡng sinh, Góc YHCT ----------
# Phần "Góc nhìn người thực hành": dòng đó + các đoạn ở CUỐI bài trong txt; chỉ hiện khi Thầy đã gửi câu chuyện thật.
# NỘI DUNG nguyên văn ở noi-dung/<góc>.txt (thêm bài/chủ đề: sửa file đó, chạy lại build.py). Ảnh: anh-goc/hieu-minh/xuat.py.
# Thầy dặn: KHÔNG hiện số thứ tự bài, chỉ tên chủ đề + tên bài. Mỗi bài theo hồ sơ 5 phần:
# Tiêu đề · Lời dẫn (đoạn đầu) · Nội dung chia sẻ · Thực hành hôm nay · Thông điệp cuối bài (câu kết).
# Địa chỉ: /<góc>/ → /<góc>/<chủ đề>/ → /<góc>/<chủ đề>/<bài>/. Thông tin quản trị: noi-dung/<góc>.json (tự sinh).
import unicodedata as _ud_hm
GHM_KHAU = 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức.'
GHM_TINH_THAN = 'Không dạy người khác phải trở thành ai. Chỉ cùng nhau học cách hiểu mình, biết chăm sóc và sống tỉnh thức hơn mỗi ngày.'
# cấu hình từng góc: khóa (tên file nội dung, thư mục ảnh, khóa trang), tên, địa chỉ, nhãn trên tiêu đề, câu dưới tiêu đề, danh mục quản trị, mô tả, chú thích ảnh theo số bài
GOC_DS = [  # Góc Hiểu mình: Thầy 12/12/2026 chuyển từ Sức khỏe › Tri thức sang Không gian › Về nhà (301 trong khối KHÔNG GIAN)
    {'khoa': 'goc-hieu-minh', 'ten': 'Góc Hiểu mình', 'url': 'khong-gian/ve-nha/goc-hieu-minh/', 'nhan': 'Về nhà – Hiểu mình', 'cau': GHM_TINH_THAN,
     'danh_muc': 'Góc hiểu mình', 'mo': 'Những bài đọc ngắn về cơ thể, tâm trí, cảm xúc, thói quen và lối sống, mỗi bài kèm một thực hành hôm nay.',
     'alt': {'01': 'Bồ đoàn thiền trên tấm thảm, sàn gỗ hiên tre buổi sáng', '02': 'Hiên gỗ đón nắng sớm, tấm thảm tập và gối tựa giữa rừng tre',
             '03': 'Lối đá nhỏ xuyên rừng tre dẫn tới cổng gỗ', '04': 'Hiên gỗ giữa rừng cây, tấm thảm tập trải dưới nắng',
             '05': 'Bồ đoàn đặt trên thảm, hiên gỗ yên tĩnh nhìn ra rừng cây', '06': 'Lối đá xuyên rừng tre tới cổng gỗ, ánh nắng dịu',
             '07': 'Cổng gỗ mái ngói giữa rừng tre, đèn đá bên lối đi', '08': 'Hiên gỗ có chậu cây xanh, tấm thảm trải trong nắng chiều',
             '09': 'Lối đá quanh co trong rừng tre dẫn về cổng gỗ', '10': 'Bàn gỗ bên cửa sổ có sách mở, sổ tay và đèn bàn',
             '11': 'Góc bàn học gỗ: sách, sổ tay, bút và chén trà trong nắng', '12': 'Tấm thảm và gối tựa trên sàn gỗ hiên tre',
             '13': 'Mẹt tre đựng gừng, sả và lá thảo dược', '14': 'Gừng tươi, sả và lá xanh bày trên mẹt tre', '15': 'Lối đá trong rừng tre dẫn tới cổng gỗ mái ngói'}},
    {'khoa': 'goc-duong-sinh', 'ten': 'Góc Dưỡng sinh', 'url': 'nhan-y-dao/duong-sinh/goc-duong-sinh/', 'nhan': 'Dưỡng sinh', 'cau': GHM_TINH_THAN,
     'danh_muc': 'Góc dưỡng sinh', 'mo': 'Những bài đọc ngắn về Yoga trị liệu, vận động, hơi thở, tự chăm sóc và dưỡng sinh, mỗi bài kèm một thực hành hôm nay.',
     'alt': {'01': 'Tấm thảm tập trải trên sàn gỗ ngoài vườn, cây xanh và nắng sớm', '02': 'Hiên gỗ có tấm thảm tập và gối tựa, rừng tre phía sau',
             '03': 'Tấm thảm và gối tựa trên sàn gỗ hiên tre', '04': 'Lối đi nhỏ dưới vòm tre dẫn tới cổng gỗ', '05': 'Lối đá thẳng xuyên rừng tre tới cổng gỗ',
             '06': 'Lối đá trong vườn tre có đèn đá, nắng dịu', '07': 'Hiên gỗ giữa rừng cây, tấm thảm tập trải dưới nắng', '08': 'Bồ đoàn đặt trên thảm, hiên gỗ yên tĩnh',
             '09': 'Lối đá xuyên rừng tre tới cổng gỗ, ánh nắng dịu', '10': 'Mẹt tre đựng gừng, sả và lá thảo dược', '11': 'Gừng thái lát, sả và lá xanh trên mẹt tre',
             '12': 'Mẹt tre bày gừng, sả và rau thơm', '13': 'Gừng, sả và lá thảo dược trên mẹt tre, nắng sớm', '14': 'Mẹt thảo dược quen thuộc: gừng, sả, lá xanh',
             '15': 'Cổng gỗ mái ngói giữa rừng tre, đèn đá bên lối đi'}},
    # Góc YHCT (Thầy 11/12/2026): thuộc tính bài và dòng đầu góc theo lời Thầy
    {'khoa': 'goc-yhct', 'ten': 'Góc YHCT', 'url': 'nhan-y-dao/tri-thuc/goc-yhct/', 'nhan': 'Tri thức sức khỏe',
     'phu': 'Y học cổ truyền – Từ hiểu biết đến thực hành', 'cau': 'Hiểu những điều căn bản. Biết cách chăm sóc. Sống hài hòa với tự nhiên.',
     'danh_muc': 'Góc YHCT', 'mo': 'Những bài đọc ngắn về âm dương, ngũ hành, tạng phủ, kinh lạc và chăm sóc sức khỏe theo Y học cổ truyền, mỗi bài kèm một thực hành hôm nay.',
     'nhan_bai': ['Cơ bản', 'Cộng đồng phổ thông', 'Chia sẻ kiến thức – chiêm nghiệm – thực hành'],
     'loai': 'Chia sẻ kiến thức – chiêm nghiệm – thực hành', 'doi_tuong': 'Cộng đồng phổ thông', 'tac_gia': 'Đức Nghiêm Trí',
     'alt': {'01': 'Bàn học gỗ bên cửa sổ rừng tre, sách mở, đèn lồng và ấm trà', '02': 'Lối đá nhỏ xuyên rừng tre dẫn tới cổng gỗ',
             '03': 'Hiên gỗ đón nắng sớm, tấm thảm tập và gối tựa giữa rừng tre', '04': 'Bàn gỗ có sách mở, sổ tay, đèn bàn và bình hoa nhỏ',
             '05': 'Mẹt tre đựng gừng, sả và lá thảo dược', '06': 'Lối đá trong vườn tre có đèn đá, nắng dịu',
             '07': 'Góc bàn học gỗ: sách, sổ tay, bút và đèn bàn bên cửa sổ', '08': 'Rổ tre đầy lá xanh, gừng và sả',
             '09': 'Hiên gỗ có chậu cây xanh, tấm thảm trải trong nắng chiều', '10': 'Bàn gỗ bên cửa sổ có sách mở, sổ tay và chén trà',
             '11': 'Sách mở và sổ tay trên bàn gỗ, rừng tre ngoài cửa sổ', '12': 'Bồ đoàn thiền trên tấm thảm, sàn gỗ hiên tre buổi sáng',
             '13': 'Mẹt tre đựng gừng, sả và lá thảo dược', '14': 'Sách mở, sổ tay và đèn bàn trên bàn gỗ trong nắng chiều',
             '15': 'Lối đi nhỏ dưới vòm tre dẫn tới cổng gỗ'}},
    # Góc Thiền tập (Thầy 11/12/2026): lời dẫn, câu đầu góc, lời kết và Bộ thực hành Tứ oai nghi theo nguyên văn Thầy
    {'khoa': 'goc-thien-tap', 'ten': 'Góc Thiền tập', 'url': 'phap-lanh/goc-thien-tap/', 'nhan': 'Thực hành',
     'phu': 'Thiền không ở đâu xa.', 'cau': 'Khi đi biết mình đang đi. Khi đứng biết mình đang đứng. Khi nằm biết mình đang nằm. Khi ngồi biết mình đang ngồi.',
     'dan': ['Thiền không phải là việc chỉ dành cho người ngồi trên bồ đoàn. Thiền là sự thực tập tỉnh thức trong từng hoạt động của đời sống.',
             'Một người nông dân đang làm ruộng, một người mẹ đang nấu ăn, một người công nhân đang làm việc, một người lái xe đang di chuyển, một người đang chăm sóc gia đình hay một người đang ngồi nghỉ ngơi đều có thể thực tập sự tỉnh thức theo cách phù hợp.',
             'Không cần phải rời bỏ cuộc sống mới có thể tu tập. Cũng không cần đợi đến khi có một không gian thật yên tĩnh mới bắt đầu thực hành.',
             'Điều quan trọng là biết mình đang làm gì, thân đang ở đâu, tâm đang hướng về đâu và có nhận biết được những gì đang diễn ra hay không.'],
     'ket_goc': ['Tôi muốn người đọc khi rời khỏi website không chỉ nhớ một bài viết hay một câu nói, mà có thể bắt đầu thực hành ngay trong ngày hôm ấy.',
                 'Đó mới là giá trị của Góc thiền tập: đưa sự tỉnh thức ra khỏi trang sách, trở về với từng bước chân và cuộc sống thật của mỗi người.'],
     # Tứ oai nghi: (tư thế, lời Thầy, số các bài đã có liên quan). Bài thực hành riêng từng tư thế: Đang biên soạn (chờ Thầy gửi).
     'oai_nghi': [('Thiền trong đi', 'Nhận biết bước chân, chuyển động và không gian xung quanh.', ['11', '10']),
                  ('Thiền trong đứng', 'Nhận biết tư thế, sự thăng bằng và cảm nhận thân thể.', ['10']),
                  ('Thiền trong nằm', 'Nhận biết thân thể, thư giãn và nghỉ ngơi có ý thức.', ['06', '10']),
                  ('Thiền trong ngồi', 'Quan sát thân, hơi thở và những hoạt động của tâm.', ['01', '02', '10'])],
     'danh_muc': 'Góc thiền tập', 'mo': 'Những bài đọc ngắn về ngồi thiền, thiền có hướng dẫn, thực hành hơi thở và chánh niệm trong đời sống, mỗi bài kèm một thực hành.',
     'alt': {'01': 'Bồ đoàn thiền trên tấm thảm, sàn gỗ hiên tre buổi sáng', '02': 'Hiên gỗ giữa rừng cây, tấm thảm tập trải dưới nắng',
             '03': 'Tấm thảm tập trải trên sàn gỗ ngoài vườn, cây xanh và nắng sớm', '04': 'Bàn học gỗ bên cửa sổ rừng tre, sách mở và đèn lồng',
             '05': 'Hiên gỗ có tấm thảm tập và gối tựa, rừng tre phía sau', '06': 'Bồ đoàn đặt trên thảm, hiên gỗ yên tĩnh nhìn ra rừng cây',
             '07': 'Tấm thảm và gối tựa trên sàn gỗ hiên tre', '08': 'Hiên gỗ đón nắng sớm, tấm thảm tập và gối tựa giữa rừng tre',
             '09': 'Cổng gỗ mái ngói giữa rừng tre, đèn đá bên lối đi', '10': 'Lối đá thẳng xuyên rừng tre tới cổng gỗ',
             '11': 'Lối đá xuyên rừng tre tới cổng gỗ, ánh nắng dịu', '12': 'Góc bàn học gỗ: sách, sổ tay, bút và chén trà trong nắng'}},
    # Góc Đọc và suy ngẫm (Thầy 11–12/12/2026): Sách · Bài viết · Câu chuyện; lời mở đầu, dòng tinh thần và lời kết nguyên văn Thầy
    {'khoa': 'goc-doc', 'ten': 'Góc Đọc và suy ngẫm', 'url': 'nhan-y-dao/tri-thuc/goc-doc-va-suy-ngam/', 'nhan': 'Tri thức sức khỏe',
     'phu': 'Đọc để hiểu mình. Suy ngẫm để hiểu đời. Thực hành để sống tốt hơn.',
     'dan': ['Có những điều chúng ta hiểu được qua sách vở. Có những điều chỉ nhận ra sau một chặng đường trải nghiệm. Và cũng có những điều cần thời gian lắng lại mới thật sự thấu hiểu.',
             'Góc đọc và suy ngẫm là nơi chia sẻ những cuốn sách, những câu chuyện, những kiến thức và những chiêm nghiệm về sức khỏe, thân tâm và đời sống.',
             'Không phải để tìm kiếm một chân lý duy nhất, mà để mỗi người có thêm góc nhìn, biết suy xét, biết chọn lọc và tự tìm ra những điều phù hợp với mình.',
             'Đọc một điều hay, hãy suy ngẫm.<br>Hiểu một điều đúng, hãy thực hành.<br>Sống một ngày có ý thức, hãy trân trọng.',
             'Bởi tri thức chỉ thật sự có giá trị khi giúp chúng ta sống tốt hơn mỗi ngày.'],
     'ket_goc': ['Tôi muốn giữ cho chuyên mục này một tinh thần rất riêng: không dạy người khác phải sống thế nào, không cố chứng minh mình hiểu biết nhiều hơn, mà cùng nhau chia sẻ những điều đã học, đã suy ngẫm và thấy có ích.'],
     'th_moc': ['Một chút suy ngẫm sau khi đọc', 'Một chút suy ngẫm', 'Một chút thực hành'],
     'nhan_bai': ['Đọc và suy ngẫm'], 'loai': 'Đọc và suy ngẫm', 'tac_gia': 'Đức Nghiêm Trí',
     'danh_muc': 'Góc đọc và suy ngẫm', 'mo': 'Những trang đọc về sách, góc nhìn sức khỏe toàn diện và câu chuyện đời thường, mỗi bài kèm một chút suy ngẫm.',
     'alt': {'01': 'Bàn học gỗ bên cửa sổ, sách mở, đèn lồng và ấm trà', '02': 'Sách mở, sổ tay và đèn bàn trên bàn gỗ',
             '03': 'Lối đá quanh co trong rừng tre dẫn về cổng gỗ', '04': 'Bàn gỗ bên cửa sổ có sách mở, sổ tay và chén trà',
             '05': 'Gừng thái lát, sả và lá xanh trên mẹt tre', '06': 'Hiên gỗ có tấm thảm tập và gối tựa, rừng tre phía sau',
             '07': 'Hiên gỗ giữa rừng cây, tấm thảm tập trải dưới nắng', '08': 'Mẹt tre bày gừng, sả và rau thơm',
             '09': 'Lối đi nhỏ dưới vòm tre dẫn tới cổng gỗ'}},
]
# Hướng phát triển mỗi chủ đề Góc Hiểu mình thành thư viện thực hành riêng (Thầy 11/12/2026), để dành cho trang chủ đề sau này
GHM_HUONG = {'Cơ thể': 'Kiến thức cơ thể, vận động, hơi thở, giấc ngủ, dinh dưỡng.', 'Tâm trí': 'Quan sát suy nghĩ, tập trung, nhận thức, thiền tập.',
             'Cảm xúc': 'Nhận diện cảm xúc, quản lý căng thẳng, nuôi dưỡng sự bình an.', 'Thói quen': 'Xây dựng nếp sống lành mạnh, thay đổi hành vi.',
             'Lối sống': 'Sống thuận tự nhiên, cân bằng, kết nối cộng đồng và môi trường.'}


def _ghm_slug(t):
    t = _ud_hm.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd'))
    t = ''.join(c for c in t if _ud_hm.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def _goc_doc(g):
    """Đọc noi-dung/<khóa>.txt → [(mã, tên, mô tả, [bài])]."""
    cd, bai, che = [], None, ''
    for d in (pathlib.Path(__file__).parent / 'noi-dung' / f"{g['khoa']}.txt").read_text(encoding='utf-8').splitlines():
        d = d.strip()
        if not d or (d.startswith('#') and not d.startswith('## ')):
            continue
        m = re.match(r'Chủ đề(?: \d+)?:\s*(.+)$', d)
        if m:
            ten = m.group(1).strip().capitalize().replace('y học cổ truyền', 'Y học cổ truyền')
            cd.append([_ghm_slug(ten), ten, '', []]); che = 'mo'; continue
        if che == 'mo' and not d.startswith('Bài '):
            cd[-1][2] = d; che = ''; continue
        m = re.match(r'Bài (\d+)\.\s*(.+)$', d)
        if m:
            bai = {'so': m.group(1).zfill(2), 'ten': m.group(2).strip(), 'than': [], 'th_mo': '', 'th_ds': [], 'th_kieu': 'ul', 'th_ten': '', 'th_h2': '', 'am': [], 'ket': [], 'gn': [], 'cd': cd[-1][1], 'ma_cd': cd[-1][0]}
            cd[-1][3].append(bai); che = 'than'; continue
        m = re.match(r'Thực hành hôm nay(?::\s*(.+))?$', d)
        if m:
            bai['th_ten'] = (m.group(1) or '').strip(); che = 'th'; continue
        m = re.match(r'Bài thực hành:\s*(.+)$', d)
        if (m or d in g.get('th_moc', [])) and bai:  # phần thực hành có tên riêng (Góc Thiền tập, Góc Đọc)
            bai['th_h2'] = d; che = 'th'; continue
        if che == 'than' and d.startswith('## '):  # tiêu đề nhỏ trong bài
            bai['than'].append(('h3', d[3:].strip())); continue
        if d == 'Lời hướng dẫn thu âm:':  # lời đọc cho bản thu âm; mọi dòng sau thuộc lời hướng dẫn
            che = 'am'; continue
        if che == 'am':
            bai['am'].append(d); continue
        if d == 'Góc nhìn người thực hành':  # phần riêng Thầy viết từ trải nghiệm thật; trống thì không hiện
            che = 'gn'; continue
        if che == 'gn':
            bai['gn'].append(d); continue
        m = re.match(r'(\*|\d+\.)\s+(.+)$', d)
        if che == 'th' and not bai['th_mo'] and not m:
            bai['th_mo'] = d; continue
        if che == 'th' and m and not bai['ket']:
            bai['th_ds'].append(m.group(2)); bai['th_kieu'] = 'ol' if m.group(1) != '*' else 'ul'; continue
        if che == 'th' and bai['th_mo'] and not bai['th_ds'] and not bai['ket'] and d.endswith(':'):  # dòng dẫn thứ hai trước danh sách (vd. "Ví dụ:")
            bai['th_mo'] += '</p><p>' + d; continue
        if che == 'than' and m and bai['than']:  # danh sách nằm trong nội dung chia sẻ
            bai['than'].append(('ol' if m.group(1) != '*' else 'ul', m.group(2))); continue
        (bai['than'] if che == 'than' else bai['ket']).append(d)
    for c in cd:
        for b in c[3]:
            b['slug'] = _ghm_slug(b['ten'])
            b['khoa'] = f"{g['khoa']}/{c[0]}/{b['slug']}.html"
            n = 0 if not b['ket'] else 2 if b['ket'][-1] == GHM_KHAU else 1  # bài có câu khẩu hiệu ở cuối: thông điệp gồm cả câu trước nó
            b['thong_diep'], b['ket'] = (b['ket'][-n:], b['ket'][:-n]) if n else ([], b['ket'])
            b['alt'] = g['alt'].get(b['so'], '')
            b['anh'] = f"{g['khoa']}/bai-{b['so']}"
    return [tuple(c) for c in cd]


def _ghm_anh(b, goc, sizes, lazy=True):
    a = f"{goc}assets/img/{b['anh']}"
    return (f'<picture><source type="image/webp" srcset="{a}-480.webp 480w, {a}-720.webp 688w" sizes="{sizes}">'
            f'<img src="{a}-720.jpg" alt="{b["alt"]}" width="688" height="516"{" loading=\"lazy\"" if lazy else ""} decoding="async"></picture>')


def _ghm_the(b, goc, href):
    return (f'<li><a class="ghm-the hien-dan" href="{href}"><span class="ghm-the__anh">{_ghm_anh(b, goc, "(min-width:900px) 340px, 92vw")}</span>'
            f'<span class="ghm-the__chu"><small>{b["cd"]}</small><b>{b["ten"]}</b><span>{b["than"][0]}</span><i>Đọc bài →</i></span></a></li>')


def _ghm_than(ds):
    """Đoạn văn + danh sách (mục danh sách là bộ (kiểu, chữ)) trong nội dung chia sẻ."""
    ra, kieu = [], None
    for x in ds:
        if isinstance(x, tuple) and x[0] == 'h3':
            if kieu:
                ra.append(f'</{kieu}>'); kieu = None
            ra.append(f'<h3 class="ghm-h3">{x[1]}</h3>'); continue
        if isinstance(x, tuple):
            if kieu != x[0]:
                ra.append((f'</{kieu}>' if kieu else '') + f'<{x[0]}>'); kieu = x[0]
            ra.append(f'<li>{x[1]}</li>')
        else:
            if kieu:
                ra.append(f'</{kieu}>'); kieu = None
            ra.append(f'<p>{x}</p>')
    return ''.join(ra) + (f'</{kieu}>' if kieu else '')


# Thầy 12/12/2026: bài tập thở, luyện tập đặt một bản gốc trong hệ thống thực hành; bài đọc ở nơi khác chỉ dẫn link sang.
_TH_LINK = {('goc-duong-sinh', 'hoi-tho'): [('bai-viet/tho-tinh-thuc.html', 'Hơi thở tỉnh thức từng bước'), ('bai-viet/tho-4-6.html', 'Thở 4–6')],
            ('goc-duong-sinh', 'van-dong'): [('phap-lanh/loi-dau-moi.html', 'Đau mỏi và vận động')],
            ('goc-duong-sinh', 'yoga-tri-lieu'): [('phap-lanh/loi-dau-moi.html', 'Đau mỏi và vận động')]}


def _th_link(k, cd):
    ds = _TH_LINK.get((k, cd))
    if not ds:
        return ''
    return ('<p class="ghm-th__lien">Thực hành có hướng dẫn: ' + ' · '.join(f'<a href="../../{h}">{t} →</a>' for h, t in ds) + '</p>')


def _goc_bai(g, ds, i):
    b, k = ds[i], g['khoa']
    truoc = ds[i - 1] if i > 0 else None
    sau = ds[i + 1] if i + 1 < len(ds) else None
    dsl = (f"<{b['th_kieu']}>" + ''.join(f'<li>{x}</li>' for x in b['th_ds']) + f"</{b['th_kieu']}>") if b['th_ds'] else ''
    tep = SITE / 'assets' / 'am-thanh' / 'thien' / f"{b['slug']}.mp3"  # bản thu giọng Thầy: có file thì hiện nút nghe
    am = ((f'<div class="ghm-am"><p class="ghm-am__nhan">Lời hướng dẫn</p>'
           + (f'<audio controls preload="none" src="../../assets/am-thanh/thien/{b["slug"]}.mp3"></audio>' if tep.exists()
              else '')  # Thầy 17/12/2026: không báo trạng thái nội bộ
           + ''.join(f'<p>{x}</p>' for x in b['am']) + '</div>') if b['am'] else '')
    noi = (f'<a class="ghm-noi__o" href="../{truoc["ma_cd"]}/{truoc["slug"]}.html"><small>← Bài trước · {truoc["cd"]}</small><b>{truoc["ten"]}</b></a>' if truoc
           else f'<a class="ghm-noi__o" href="../../{k}.html"><small>← Trở về</small><b>{g["ten"]}</b></a>')
    noi += (f'<a class="ghm-noi__o ghm-noi__o--sau" href="../{sau["ma_cd"]}/{sau["slug"]}.html"><small>Bài tiếp · {sau["cd"]} →</small><b>{sau["ten"]}</b></a>' if sau
            else f'<a class="ghm-noi__o ghm-noi__o--sau" href="../../{k}.html"><small>Trở về →</small><b>{g["ten"]}</b></a>')
    return f'''
<article class="muc ghm-bai"><div class="khung tt-doc">
  <header class="ghm-dau hien-dan">
    <p class="so-muc"><b>·</b><i></i><a href="../../{k}.html">{g['ten']}</a> · <a href="../{b['ma_cd']}.html">{b['cd']}</a></p>
    <h1 class="ghm-ten">{b['ten']}</h1>
    <p class="ghm-nhan">{''.join(f'<span>{x}</span>' for x in g.get('nhan_bai', ['Cơ bản', 'Kiến thức và thực hành']))}</p>
  </header>
  <figure class="ghm-hinh">{_ghm_anh(b, '../../', '(min-width:760px) 688px, 92vw', lazy=False)}</figure>
  <div class="ghm-than">
    <p class="ghm-dan">{b['than'][0]}</p>
    {_ghm_than(b['than'][1:])}
    <section class="ghm-th" aria-labelledby="ghm-th">
      <h2 id="ghm-th">{b['th_h2'] or 'Thực hành hôm nay' + (': ' + b['th_ten'] if b['th_ten'] else '')}</h2>
      {f"<p>{b['th_mo']}</p>" if b['th_mo'] else ''}
      {dsl}{am}
      {''.join(f'<p>{p}</p>' for p in b['ket'])}{_th_link(k, b['ma_cd'])}
    </section>
    {f'<blockquote class="ghm-chot">' + ''.join(f'<p>{p}</p>' for p in b['thong_diep']) + '</blockquote>' if b['thong_diep'] else ''}{(f'<section class="ghm-gn" aria-labelledby="ghm-gn"><h2 id="ghm-gn">Góc nhìn người thực hành</h2>' + ''.join(f'<p>{p}</p>' for p in b['gn']) + '</section>') if b['gn'] else ''}
  </div>
  {nut_tuong_tac()}
  <nav class="ghm-noi" aria-label="Bài trước, bài tiếp">{noi}</nav>
  <p class="giua nho ghm-ve"><a href="../{b['ma_cd']}.html">Các bài chủ đề {b['cd']}</a> · <a href="../../{k}.html">{g['ten']}</a></p>
</div></article>
'''


def _goc_chu_de(g, cds, c):
    m, t, mo, ds = c
    chip = (f'<nav class="ghm-chip" aria-label="Chủ đề khác">' + ''.join(f'<a href="{x}.html"{" aria-current=\"page\"" if x == m else ""}>{y}</a>' for x, y, _, _ in cds) + '</nav>') if len(cds) > 1 else ''
    return f'''
<section class="muc ghm-goc"><div class="khung">
  <header class="ghm-goc__dau hien-dan">
    <p class="so-muc"><b>·</b><i></i><a href="../{g['khoa']}.html">{g['ten']}</a></p>
    <h1 class="ghm-goc__ten">{t}</h1>
    <p class="nghieng">{mo}</p>
  </header>
  <ul class="ghm-ds">{''.join(_ghm_the(b, '../', f"{m}/{b['slug']}.html") for b in ds)}</ul>
  {chip}
</div></section>
'''


def _goc_trang(g, cds):
    return f'''
<section class="muc ghm-goc"><div class="khung">
  <header class="ghm-goc__dau hien-dan">
    <p class="so-muc"><b>·</b><i></i>{g['nhan']}</p>
    <h1 class="ghm-goc__ten">{g['ten']}</h1>{f'<p class="ghm-goc__phu">{g["phu"]}</p>' if g.get('phu') else ''}
    {f'<p class="nghieng">{g["cau"]}</p>' if g.get('cau') else ''}
  </header>{('<div class="ghm-goc__dan tt-doc hien-dan">' + ''.join(f'<p>{x}</p>' for x in g['dan']) + '</div>') if g.get('dan') else ''}
  <ul class="ghm-cds">{''.join(f"""<li><a class="ghm-cd hien-dan" href="{g['khoa']}/{m}.html"><span class="ghm-cd__anh">{_ghm_anh(ds[0], '', '(min-width:900px) 240px, 40vw')}</span><span class="ghm-cd__chu"><b>{t}</b><span>{mo}</span><small>{len(ds)} bài</small></span></a></li>""" for m, t, mo, ds in cds)}</ul>{_goc_oai_nghi(g, cds) if g.get('oai_nghi') else ''}{('<blockquote class="ghm-chot ghm-goc__ket tt-doc hien-dan">' + ''.join(f'<p>{x}</p>' for x in g['ket_goc']) + '</blockquote>') if g.get('ket_goc') else ''}
</div></section>
'''


def _goc_oai_nghi(g, cds):
    """Bộ thực hành Tứ oai nghi (Thầy 11/12/2026): 4 tư thế, mỗi tư thế dẫn về các bài đã có; bài riêng đang biên soạn."""
    bs = {b['so']: b for c in cds for b in c[3]}
    o = ''.join(f'<li class="ghm-on hien-dan"><b>{t}</b><span>{y}</span><small>Bài liên quan</small><ul>'
                + ''.join(f'<li><a href="{g["khoa"]}/{bs[x]["ma_cd"]}/{bs[x]["slug"]}.html">{bs[x]["ten"]}</a></li>' for x in ds)
                + f'</ul><span class="nhan-bs">Bài thực hành riêng · Đang biên soạn</span></li>' for t, y, ds in g['oai_nghi'])
    return (f'<section class="ghm-oai" id="tu-oai-nghi" aria-labelledby="ghm-oai"><p class="so-muc"><b>·</b><i></i>Đi · Đứng · Nằm · Ngồi</p>'
            f'<h2 id="ghm-oai">Bộ thực hành Tứ oai nghi</h2><ul class="ghm-oai__ds">{o}</ul></section>')


GOC_PAGES, GOC_BAI = [], {}
for _g in GOC_DS:
    _k, _cds = _g['khoa'], _goc_doc(_g)
    _ds = [b for c in _cds for b in c[3]]  # thứ tự đọc
    _g['cds'], GOC_BAI[_k] = _cds, _ds
    DUONG[f'{_k}.html'] = _g['url']
    TEN_DUONG[_g['url']] = _g['ten']
    for _m, _t, _, _bs in _cds:
        DUONG[f'{_k}/{_m}.html'] = f"{_g['url']}{_m}/"
        TEN_DUONG[f"{_g['url']}{_m}/"] = _t
        for _b in _bs:
            DUONG[_b['khoa']] = f"{_g['url']}{_m}/{_b['slug']}/"
            TEN_DUONG[DUONG[_b['khoa']]] = _b['ten']
    IVORY_TRANG |= {f'{_k}.html'} | {f'{_k}/{c[0]}.html' for c in _cds} | {b['khoa'] for b in _ds}
    GOC_PAGES += ([(f'{_k}.html', f"{_g['ten']} · {', '.join(c[1] for c in _cds)} · Đức Nghiêm Trí", f"{_g['ten']}: {_g['mo'][0].lower()}{_g['mo'][1:]}", _goc_trang(_g, _cds), '')]
                  + [(f'{_k}/{c[0]}.html', f"{c[1]} · {_g['ten']} · Đức Nghiêm Trí", c[2], _goc_chu_de(_g, _cds, c), '../') for c in _cds]
                  + [(b['khoa'], f"{b['ten']} · {b['cd']} · {_g['ten']} · Đức Nghiêm Trí", b['than'][0][:158], _goc_bai(_g, _ds, i), '../../') for i, b in enumerate(_ds)])
    for _b in _ds:
        ANH_OG[_b['khoa']] = f"{_b['anh']}-720.jpg"
    for _c in _cds:
        ANH_OG[f'{_k}/{_c[0]}.html'] = f"{_c[3][0]['anh']}-720.jpg"
    ANH_OG[f'{_k}.html'] = f"{_ds[0]['anh']}-720.jpg"
GHM_BAI = GOC_BAI['goc-hieu-minh']
# Địa chỉ cũ của 15 bài Góc Hiểu mình (khóa 'hieu-minh/...') giữ nguyên vì khóa chỉ dùng trong mã; địa chỉ web không đổi.
dang('Sức khỏe', '2026-12-11', 'Góc Hiểu mình', '15 bài nền tảng về cơ thể, tâm trí, cảm xúc, thói quen và lối sống, mỗi bài kèm một thực hành hôm nay.',
     'goc-hieu-minh.html', 'goc-hieu-minh/bai-01-480.webp', 'goc-hieu-minh/bai-01-720.jpg')
dang('Sức khỏe', '2026-12-11', 'Góc Dưỡng sinh', '15 bài nền tảng về Yoga trị liệu, vận động, hơi thở, tự chăm sóc và dưỡng sinh, mỗi bài kèm một thực hành hôm nay.',
     'goc-duong-sinh.html', 'goc-duong-sinh/bai-01-480.webp', 'goc-duong-sinh/bai-01-720.jpg')
dang('Sức khỏe', '2026-12-11', 'Góc YHCT', '15 bài nền tảng về âm dương, ngũ hành, tạng phủ, kinh lạc và chăm sóc sức khỏe theo Y học cổ truyền.',
     'goc-yhct.html', 'goc-yhct/bai-01-480.webp', 'goc-yhct/bai-01-720.jpg')
dang('Sức khỏe', '2026-12-11', 'Góc Thiền tập', '12 bài về ngồi thiền, thiền có hướng dẫn, thực hành hơi thở và chánh niệm trong đời sống.',
     'goc-thien-tap.html', 'goc-thien-tap/bai-01-480.webp', 'goc-thien-tap/bai-01-720.jpg')
dang('Sức khỏe', '2026-12-12', 'Góc Đọc và suy ngẫm', 'Sách, bài viết và câu chuyện về sức khỏe, thân tâm và đời sống, mỗi bài kèm một chút suy ngẫm.',
     'goc-doc.html', 'goc-doc/bai-01-480.webp', 'goc-doc/bai-01-720.jpg')
# Lối vào Góc Dưỡng sinh trên trang Dưỡng sinh
GDS_LOI = (f'<section class="muc" style="padding:clamp(24px,3vw,40px) 0"><div class="khung"><a class="ghm-loi hien-dan" href="goc-duong-sinh.html">'
           f'<span class="ghm-loi__anh">{_ghm_anh(GOC_BAI["goc-duong-sinh"][0], "", "160px")}</span>'
           f'<span><small>Góc Dưỡng sinh · bài đọc và thực hành</small><b>{" · ".join(c[1] for c in GOC_DS[1]["cds"])}</b>'
           f'<span>{GOC_DS[1]["mo"]}</span><i>Vào Góc Dưỡng sinh →</i></span></a></div></section>')


# ================= BẢN ĐỒ NĂNG LƯỢNG NHÂN SINH (Thầy gửi 12/12/2026, nguyên văn) =================
# Trang giới thiệu công trình, trong Tri thức sức khỏe · Công trình nghiên cứu. Nội dung chuyên sâu (chỉ số, ma trận 9 ô) chưa đăng: "Đang biên soạn".
# BDN_BSN: câu nhắc BSN Method™ đang chờ Thầy quyết giữ hay bỏ (hồ sơ dặn không dùng tên BSN). Thầy đồng ý giữ thì điền vào đây.
BDN_TEN = 'ban-do-nlns.html'  # địa chỉ thật /nhan-y-dao/tri-thuc/ban-do-nang-luong-nhan-sinh/
DUONG[BDN_TEN] = 'nhan-y-dao/tri-thuc/ban-do-nang-luong-nhan-sinh/'
TEN_DUONG[DUONG[BDN_TEN]] = 'Bản đồ năng lượng nhân sinh'
IVORY_TRANG |= {BDN_TEN}
ANH_OG[BDN_TEN] = 'ban-do-nlns/bia-720.jpg'
# Lệnh tinh giản 13/12/2026 (Thầy duyệt): tạm ẩn Bản đồ năng lượng khỏi tri thức sức khỏe và trang chủ.
# Trang vẫn giữ địa chỉ, chỉ noindex, không vào sitemap, tìm kiếm; mở lại khi Thầy duyệt.
CHO_HOAN_THIEN.add(BDN_TEN)
KHONG_CHI_MUC.add(BDN_TEN)
BDN_BSN = ''
BDN_DAN = ['Mỗi người sinh ra đều có một hành trình riêng. Nhưng liệu chúng ta đã thực sự hiểu mình, hiểu những khuynh hướng bên trong và biết cách chăm sóc bản thân phù hợp chưa?',
           'Trong quá trình học tập, nghiên cứu và thực hành chăm sóc sức khỏe, tôi luôn quan tâm đến một câu hỏi: Vì sao cùng sống trong một môi trường, cùng trải qua những áp lực tương tự nhưng mỗi người lại có những phản ứng, cảm xúc và cách biểu hiện sức khỏe rất khác nhau?',
           'Có người thường xuyên sống trong căng thẳng, có người dễ lo âu, có người luôn ôm đồm trách nhiệm, cũng có người thích tĩnh lặng và hướng nội.',
           'Từ những quan sát đó, tôi bắt đầu tìm hiểu sâu hơn về mối liên hệ giữa con người, ngày tháng năm sinh, họ tên, các khuynh hướng tâm lý và cách mỗi người chăm sóc sức khỏe của mình.',
           'Bản đồ Năng lượng Nhân sinh là công trình nghiên cứu và tổng hợp đang được tôi tiếp tục hoàn thiện' + (', ' + BDN_BSN if BDN_BSN else '') + '.']
BDN_BON = [('la-ban', 'Số học', 'Khám phá các chỉ số hình thành từ ngày sinh và họ tên, giúp mỗi người có thêm góc nhìn về khuynh hướng cá nhân.'),
           ('am-duong', 'Ngũ hành', 'Sử dụng học thuyết Âm dương – Ngũ hành để tìm hiểu những nguyên lý cân bằng và vận hành của sự sống.'),
           ('thien', 'Hệ thống luân xa', 'Một góc nhìn về các trung tâm năng lượng trong truyền thống Yoga và phương Đông.'),
           ('tim', 'Tạng phủ Y học cổ truyền', 'Tìm hiểu mối liên hệ giữa thân thể, khí huyết, cảm xúc và những nguyên lý chăm sóc sức khỏe theo YHCT.')]
BDN_DAU_VAO = ['Trong hệ thống nghiên cứu này, ngày tháng năm sinh và họ tên được sử dụng như những dữ liệu đầu vào để xây dựng bản đồ cá nhân.',
               'Từ ngày sinh, chúng ta có thể tính toán chỉ số Đường đời và xây dựng ma trận 9 ô năng lượng.',
               'Từ họ tên, thông qua bảng quy đổi chữ cái Pythagoras, có thể tìm hiểu ba chỉ số: Linh hồn, Nhân cách và Định mệnh.',
               'Mỗi chỉ số mang một ý nghĩa diễn giải riêng:']
BDN_CHI_SO = [('Đường đời', 'Góc nhìn về khuynh hướng và hành trình phát triển cá nhân.'),
              ('Linh hồn', 'Khám phá những mong muốn, nhu cầu và thế giới cảm xúc bên trong.'),
              ('Nhân cách', 'Quan sát cách mỗi người thể hiện bản thân và phản ứng với môi trường.'),
              ('Định mệnh', 'Chiêm nghiệm về định hướng, khả năng phát triển và những giá trị muốn xây dựng trong cuộc đời.')]
BDN_CHI_SO_KET = 'Khi đặt những chỉ số này cạnh nhau, chúng ta có một bản đồ tham chiếu để nhìn nhận bản thân từ nhiều góc độ thay vì chỉ dựa vào một con số đơn lẻ.'
BDN_CS_MO = ['Điều tôi quan tâm trong công trình này không chỉ là giải nghĩa các con số, mà còn là tìm cách đưa những nhận thức ấy trở về đời sống thực tế.',
             'Thông qua lăng kính Thân – Tâm – Trí, mỗi người có thể tự đặt ra những câu hỏi:']
BDN_HOI = ['Tôi thường phản ứng như thế nào khi gặp áp lực?', 'Những cảm xúc nào thường xuyên lặp lại trong cuộc sống?',
           'Tôi có đang duy trì những thói quen sinh hoạt phù hợp không?', 'Tôi cần quan tâm hơn đến chế độ ăn uống, vận động, nghỉ ngơi hay đời sống tinh thần?',
           'Tôi có đang dành đủ thời gian để lắng nghe và chăm sóc chính mình?']
BDN_CS_KET = ['Từ đó, bản đồ hướng người thực hành đến những lựa chọn chăm sóc bản thân phù hợp hơn: ăn uống cân bằng, vận động điều độ, thực hành hơi thở, Yoga, thiền tập và nuôi dưỡng đời sống tinh thần.',
              'Tôi mong muốn mỗi người khi tiếp cận công trình này không chỉ dừng lại ở việc biết mình mang con số nào, mà quan trọng hơn là hiểu thêm về bản thân và biết sống có ý thức hơn mỗi ngày.']
BDN_KHONG = ['Tôi muốn nhấn mạnh rằng Bản đồ Năng lượng Nhân sinh không nhằm dự đoán tương lai hay đóng khung một con người trong những con số.',
             'Các mối liên hệ giữa chỉ số số học, Ngũ hành, luân xa, tạng phủ và sức khỏe trong công trình là hệ thống diễn giải đang được nghiên cứu, không phải những mối quan hệ nhân quả đã được khoa học y học xác lập.',
             'Bản đồ không thể xác định cơ quan nào đang mắc bệnh, không thay thế việc thăm khám, chẩn đoán và điều trị y khoa.',
             'Mỗi người vẫn cần được nhìn nhận qua thể trạng thực tế, tiền sử sức khỏe, môi trường sống và nhiều yếu tố khác.']
BDN_KHONG_CHOT = 'Con số không quyết định cuộc đời bạn. Điều quan trọng là cách bạn hiểu mình và lựa chọn sống như thế nào.'
BDN_HANH = ['Bản đồ Năng lượng Nhân sinh là một công trình dài hạn, được tổng hợp từ quá trình học tập, nghiên cứu và thực hành của Nguyễn Quý Nhơn trong các lĩnh vực Số học, Y học cổ truyền, Yoga trị liệu, Naturopathy, Ayurveda và thiền tập.',
            'Hiện nay, công trình đang tiếp tục được chuẩn hóa về hệ thống chỉ số, nguyên lý diễn giải, bản đồ liên kết và phương pháp ứng dụng thực tế.',
            'Những nội dung chuyên sâu sẽ được giới thiệu thông qua tài liệu sách, cẩm nang thực hành và các chương trình đào tạo riêng.',
            'Đây sẽ là hành trình dành cho những ai mong muốn tìm hiểu sâu hơn về bản thân, khám phá những góc nhìn mới và chủ động xây dựng một đời sống cân bằng.']
# Hai tầng (Thầy 12/12/2026): trang giới thiệu + 4 bản đồ chuyên sâu (Đang biên soạn) + Phát triển sau. Không tự viết bảng quy chiếu số ↔ tạng phủ.
BDN_SAU = [('01', 'lich', 'Bản đồ ngày sinh', 'Ma trận 9 ô và chỉ số Đường đời.'),
           ('02', 'sach', 'Bản đồ họ tên', 'Linh hồn, Nhân cách và Định mệnh.'),
           ('03', 'am-duong', 'Bản đồ Ngũ hành', 'Các nguyên lý tương sinh, tương khắc và cân bằng.'),
           ('04', 'thien', 'Bản đồ Thân – Tâm', 'Luân xa, tạng phủ, cảm xúc và chăm sóc bản thân.')]
BDN_PHAT_TRIEN = [('Sách và tài liệu chuyên sâu', ''),
                  ('Khóa học giải mã Bản đồ Năng lượng Nhân sinh', 'Dành cho người muốn học cách lập bản đồ, hiểu nguyên lý và thực hành có hệ thống.')]
BDN_RANH_GIOI = ['Số học là công cụ tham chiếu để tự khám phá, không phải xét nghiệm sức khỏe.',
                 'Ngũ hành, luân xa và tạng phủ là các hệ thống lý luận được đặt cạnh nhau để nghiên cứu, không mặc nhiên xem là tương đương về mặt khoa học.',
                 'Mọi hướng dẫn chăm sóc sức khỏe phải dựa trên tình trạng thực tế và nguyên tắc an toàn, không áp dụng máy móc theo con số.']
BDN_RANH_KET = 'Điều tôi muốn công trình này hướng đến không phải là khiến mọi người tin vào con số, mà là dùng con số như một điểm khởi đầu để mỗi người học cách quan sát, hiểu và chăm sóc chính mình.'
_BDN_ANH = {'anh': 'ban-do-nlns/bia', 'alt': 'Góc bàn học tre bên cửa sổ, đèn lồng, sách mở và ấm trà'}

ban_do_nlns = f'''
<article class="muc ghm-bai bdn"><div class="khung tt-doc">
  <header class="ghm-dau hien-dan">
    <p class="so-muc"><b>·</b><i></i><a href="tinh-thuc/thu-vien.html">Tri thức sức khỏe</a> · <a href="tinh-thuc/thu-vien.html#nghien-cuu">Công trình nghiên cứu</a></p>
    <h1 class="ghm-ten">Bản đồ năng lượng nhân sinh</h1>
    <p class="nghieng">Giải mã bản đồ sức khỏe toàn diện – Từ con số đến sự thấu hiểu chính mình</p>
    <p class="ghm-nhan"><span class="nhan tam-linh">Góc nhìn văn hóa · tâm linh</span><span>Đang hoàn thiện</span><span>Mô hình tổng hợp riêng</span></p>
  </header>
  <figure class="ghm-hinh"><picture><source type="image/webp" srcset="assets/img/ban-do-nlns/bia-480.webp 480w, assets/img/ban-do-nlns/bia-960.webp 756w" sizes="(min-width:760px) 688px, 92vw"><img src="assets/img/ban-do-nlns/bia-720.jpg" alt="{_BDN_ANH['alt']}" width="756" height="567" decoding="async"></picture></figure>
  <div class="ghm-than">
    <p class="ghm-dan">{BDN_DAN[0]}</p>
    {doc_them(''.join(f'<p>{p}</p>' for p in BDN_DAN[1:]), 'Đọc tiếp')}

    <section aria-labelledby="bdn-bon"><h2 id="bdn-bon">Bốn hệ thống tham chiếu</h2>
      <p>Công trình tiếp cận con người qua sự kết hợp của bốn hệ thống tham chiếu:</p>
      <ul class="bdn-o">{''.join(f'<li>{bt(ic, "bt")}<b>{t}</b><span>{m}</span></li>' for ic, t, m in BDN_BON)}</ul>
    </section>

    <section aria-labelledby="bdn-ten"><h2 id="bdn-ten">Họ tên và ngày tháng năm sinh nói lên điều gì?</h2>
      <p>{BDN_DAU_VAO[0]}</p>
      {doc_them(''.join(f'<p>{p}</p>' for p in BDN_DAU_VAO[1:3]), 'Đọc tiếp')}
      <p>{BDN_DAU_VAO[3]}</p>
      <ul class="bdn-o bdn-o--chi-so">{''.join(f'<li><b>{t}</b><span>{m}</span></li>' for t, m in BDN_CHI_SO)}</ul>
      <p>{BDN_CHI_SO_KET}</p>
    </section>

    <section aria-labelledby="bdn-cs"><h2 id="bdn-cs">Từ hiểu mình đến biết chăm sóc sức khỏe</h2>
      <p>{BDN_CS_MO[0]}</p>
      {doc_them(f'<p>{BDN_CS_MO[1]}</p><ul>' + ''.join(f'<li>{x}</li>' for x in BDN_HOI) + '</ul>' + ''.join(f'<p>{p}</p>' for p in BDN_CS_KET), 'Đọc tiếp')}
    </section>

    <section class="ghm-th bdn-khong" id="khong-phai-dinh-menh" aria-labelledby="bdn-khong"><h2 id="bdn-khong">Đây không phải là một công cụ định mệnh</h2>
      {''.join(f'<p>{p}</p>' for p in BDN_KHONG)}
      <h3 class="bdn-rg__ten">Ba ranh giới tôi giữ khi phát triển công trình</h3>
      <ol class="bdn-rg">{''.join(f'<li>{x}</li>' for x in BDN_RANH_GIOI)}</ol>
      <p>{BDN_RANH_KET}</p>
    </section>
    <blockquote class="ghm-chot"><p>{BDN_KHONG_CHOT}</p></blockquote>

    <section aria-labelledby="bdn-hanh"><h2 id="bdn-hanh">Hành trình nghiên cứu và thực hành</h2>
      <p>{BDN_HANH[0]}</p>
      {doc_them(''.join(f'<p>{p}</p>' for p in BDN_HANH[1:]), 'Đọc tiếp')}
    </section>

    <section id="noi-dung-chuyen-sau" aria-labelledby="bdn-sau"><h2 id="bdn-sau">Các nội dung chuyên sâu</h2>
      <ul class="bdn-o bdn-o--sau">{''.join(f'<li id="ban-do-{so}">{bt(ic, "bt")}<small>{so}</small><b>{t}</b><span>{m}</span><span class="nhan-bs">Đang biên soạn</span></li>' for so, ic, t, m in BDN_SAU)}</ul>
    </section>

    <section id="phat-trien-sau" aria-labelledby="bdn-pt"><h2 id="bdn-pt">Phát triển sau</h2>
      <ul class="bdn-pt">{''.join(f'<li><b>{t}</b>' + (f'<span>{m}</span>' if m else '') + '<span class="nhan-bs">Sắp ra mắt</span></li>' for t, m in BDN_PHAT_TRIEN)}</ul>
    </section>

    <p class="bdn-khau">Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</p>
    <p class="giua nghieng">Bản đồ Năng lượng Nhân sinh – Một hành trình khám phá con người, bắt đầu từ sự thấu hiểu chính mình.</p>
    <p class="bdn-ky">Biên soạn và nghiên cứu: Nguyễn Quý Nhơn<br>Đức Nghiêm Trí – Sức khỏe Tỉnh thức Việt</p>
  </div>
  {nut_tuong_tac()}
  <p class="giua nho ghm-ve"><a href="tinh-thuc/thu-vien.html">← Tri thức sức khỏe</a></p>
</div></article>
'''
BDN_TIN = ('Sức khỏe', '2026-12-12', 'Bản đồ năng lượng nhân sinh', 'Từ con số đến sự thấu hiểu chính mình. Công trình nghiên cứu đang hoàn thiện, góc nhìn văn hóa · tâm linh.',
     BDN_TEN, 'ban-do-nlns/bia-480.webp', 'ban-do-nlns/bia-720.jpg')  # 13/12/2026: tạm không dang() lên "mới cập nhật"


# ---------- 04 Thư viện tỉnh thức ----------
GOC_TV = [('hieu-minh', 'Góc hiểu mình', ['Cơ thể', 'Tâm trí', 'Cảm xúc', 'Thói quen', 'Lối sống']),
          ('duong-sinh', 'Góc dưỡng sinh', ['Yoga trị liệu', 'Vận động', 'Hơi thở', 'Tự chăm sóc', 'Dưỡng sinh']),
          ('yhct', 'Góc YHCT', ['Âm dương', 'Ngũ hành', 'Tạng phủ', 'Kinh lạc', 'Chăm sóc sức khỏe theo YHCT']),
          ('thien-tap', 'Góc thiền tập', ['Bài thiền', 'Audio hướng dẫn', 'Thực hành hơi thở', 'Chánh niệm trong đời sống']),
          ('doc', 'Góc đọc và suy ngẫm', ['Sách', 'Bài viết', 'Câu chuyện', 'Ghi chép', 'Tài liệu học tập']),
          ]  # 13/12/2026: tạm ẩn góc Công trình nghiên cứu (chỉ có Bản đồ năng lượng)
# Bài trong thư viện: (tiêu đề, góc, loại, link, mô tả). Thêm bài mới: thêm một dòng vào đây.
BAI_TV = [('Đồng hồ sinh học cơ thể: hiểu giờ hoạt động tạng phủ', 'yhct', 'Bài viết', 'y-dao/dong-ho-sinh-hoc.html', '12 khung giờ theo Tý Ngọ lưu chú và cách dưỡng sinh thuận nhịp ngày đêm.'),
          ('Thở 4–6: một phút trở về với chính mình', 'thien-tap', 'Bài viết', 'bai-viet/tho-4-6.html', 'Một cách thở đơn giản ai cũng làm được, ở bất cứ đâu, để thân và tâm dịu lại.'),
          ('Âm dương Yoga trị liệu ứng dụng', 'doc', 'Sách', 'hv-sach.html#sach', 'Tư duy âm dương của Y học cổ truyền gặp thực hành Yoga trị liệu.'),
          ] + [  # 13/12/2026: tạm bỏ Bản đồ năng lượng nhân sinh khỏi thư viện
          (b['ten'], 'hieu-minh', b['cd'], b['khoa'], b['than'][0]) for b in GHM_BAI] + [(b['ten'], 'duong-sinh', b['cd'], b['khoa'], b['than'][0]) for b in GOC_BAI['goc-duong-sinh']] + [(b['ten'], 'yhct', b['cd'], b['khoa'], b['than'][0]) for b in GOC_BAI['goc-yhct']] + [(b['ten'], 'thien-tap', b['cd'], b['khoa'], b['than'][0]) for b in GOC_BAI['goc-thien-tap']] + [(b['ten'], 'doc', b['cd'], b['khoa'], b['than'][0]) for b in GOC_BAI['goc-doc']]
TRANG_THAI = ['Đã chuẩn hóa', 'Đang nghiên cứu', 'Đang hoàn thiện', 'Chờ xác nhận']
TEN_GOC = {k: t for k, t, _ in GOC_TV}

thu_vien = f'''
{chuong_dau('04', 'Sức khỏe · Tri thức', 'Tri thức sức khỏe', 'Đọc chậm, học dần, thực hành lâu.', 'Kho tri thức của Đức Nghiêm Trí, được bổ sung dần theo thời gian.', '../')}
{duong_tt('../', '04')}
<section class="muc"><div class="khung" data-thu-vien>
  <div class="tv-loc hien-dan">
    <label class="tv-tim"><span class="an-chu">Tìm trong thư viện</span><input type="search" placeholder="Tìm bài viết, chủ đề…" data-tv-tim></label>
    <div class="tv-chip" role="group" aria-label="Lọc theo góc"><button type="button" aria-pressed="true" data-tv-goc="">Tất cả</button>{''.join(f'<button type="button" aria-pressed="false" data-tv-goc="{k}">{t}</button>' for k, t, _ in GOC_TV[:5])}</div>
  </div>
  <div class="tv-ds">{''.join(f'<a class="tv-bai hien-dan" href="../{h}" data-goc="{g}"><small>{TEN_GOC[g]} · {l}</small><b>{t}</b><span>{m}</span></a>' for t, g, l, h, m in BAI_TV)}</div>
  <p class="mo" data-tv-trong hidden style="text-align:center">Chưa có bài trong mục này. Các bài mới đang được biên soạn.</p>
</div></section>
<section class="muc dai-phu" style="padding-top:clamp(50px,7vw,90px)"><div class="khung">
  {tieu_muc('·', 'Năm góc', 'Các góc của thư viện', lop='chu-vua', sen=False)}
  <div class="tt-nhom">{''.join(f'<div class="the hien-dan" id="{k}">{bt(GOC_BT.get(k, "sach"), "bt bt-the")}<h3>{t}</h3><ul class="ds">{"".join(f"<li>{x}</li>" for x in ds)}</ul>' + (f'<span class="nhan-bs">{sum(1 for b in BAI_TV if b[1] == k)} bài</span>' if any(b[1] == k for b in BAI_TV) else DANG_BS) + (('<p><a href="../goc-hieu-minh.html">Vào Góc Hiểu mình →</a></p>' if k == 'hieu-minh' else '<p><a href="../goc-duong-sinh.html">Vào Góc Dưỡng sinh →</a></p>' if k == 'duong-sinh' else '<p><a href="../goc-yhct.html">Vào Góc YHCT →</a></p>' if k == 'yhct' else '<p><a href="../goc-thien-tap.html">Vào Góc Thiền tập →</a></p>' if k == 'thien-tap' else '<p><a href="../goc-doc.html">Vào Góc Đọc và suy ngẫm →</a></p>' if k == 'doc' else '')) + '</div>' for k, t, ds in GOC_TV)}</div>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung tt-doc hien-dan">
  <div class="tt-an-toan"><b>Cách đọc nhãn trong thư viện</b><p>Mỗi tài liệu được ghi rõ là <i>kiến thức truyền thống</i>, <i>nghiên cứu khoa học hiện đại</i>, <i>mô hình tổng hợp riêng</i> hay <i>giả thuyết đang nghiên cứu</i>, cùng trạng thái: {' · '.join(TRANG_THAI)}.</p></div>
</div></section>
{buoc_tiep('05')}
'''

# ---------- 05 Lời cam kết ----------
CAM_KET = [('Trung thực trong chia sẻ', 'Không thổi phồng công dụng, không hứa hẹn chữa khỏi bệnh và không biến kinh nghiệm cá nhân thành chân lý tuyệt đối.'),
           ('Tôn trọng khoa học và y đạo', 'Phân biệt kiến thức truyền thống, kinh nghiệm thực hành và bằng chứng khoa học; luôn ý thức về giới hạn chuyên môn.'),
           ('Không tạo sự lệ thuộc', 'Không khiến người học hay người được chăm sóc phải phụ thuộc vào cá nhân mình. Điều quan trọng là giúp họ có thêm kiến thức và năng lực tự chăm sóc.'),
           ('Không thay thế y khoa', 'Những phương pháp chăm sóc tự nhiên không thay thế chẩn đoán, điều trị hoặc chỉ định của người hành nghề y tế có thẩm quyền.'),
           ('Lấy con người làm gốc', 'Tôn trọng sự khác biệt, hoàn cảnh và quyền tự quyết của mỗi người.')]

loi_cam_ket = f'''
{chuong_dau('05', 'Tỉnh Thức · Nền', 'Lời cam kết', 'Của Quý Nhơn · Đức Nghiêm Trí', 'Năm nguyên tắc tôi nguyện giữ khi chia sẻ và chăm sóc.', '../')}
{duong_tt('../', '05')}
<section class="muc"><div class="khung tt-doc hien-dan">
  <p>Tôi tin rằng mỗi người đều cần được tôn trọng, lắng nghe và trao cơ hội để hiểu rõ hơn về sức khỏe của chính mình.</p>
  <p>Vì vậy, tôi nguyện giữ những nguyên tắc:</p>
  <ol class="tt-cam-ket">{''.join(f'<li>{bt(ic, "bt bt-ck")}<h2>{t}</h2><span>{m}</span></li>' for (t, m), ic in zip(CAM_KET, CK_BT))}</ol>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung" style="max-width:900px">{trang_ket('Tôi không mong trở thành người quyết định sức khỏe thay bạn.', 'Tôi mong được đồng hành để bạn hiểu mình hơn, biết chăm sóc mình tốt hơn và sống tỉnh thức hơn mỗi ngày.', 'QUÝ NHƠN · ĐỨC NGHIÊM TRÍ')}</div></section>
<section class="muc" style="padding-top:0"><div class="khung" style="text-align:center">
  <a class="buoc-tiep hien-dan" href="../dang-ky.html"><small>Tiếp tục cùng nhau</small><b>Học viện Sức khỏe Tỉnh thức →</b><span>Đăng ký thành viên để cùng học và thực hành, tham gia miễn phí.</span></a>
  <p class="tt-cam-ket-nho"><a href="../tinh-thuc.html">← Về trang Tỉnh Thức</a></p>
</div></section>
'''

# Trang Bài viết cũ gộp vào Thư viện (Thầy chốt 03/12/2026): giữ đường dẫn, chuyển sang Thư viện.
bai_viet = '''
<section class="muc" style="padding-top:160px;text-align:center"><div class="khung tt-doc">
  <h1 class="chu-vua">Bài viết đã chuyển vào Thư viện tỉnh thức</h1>
  <p><a class="nut" href="tinh-thuc/thu-vien.html">Mở Thư viện tỉnh thức →</a></p>
</div></section>
<script>location.replace('tinh-thuc/thu-vien.html')</script>
'''


DV_NGAN = ['Bấm huyệt', 'Kinh lạc', 'Ngâm chân', 'Xông hơi', 'Yoga trị liệu', 'Lối sống']
PP_NGAN = ['YHCT', 'Yoga trị liệu', 'Naturopathy', 'Kinesiology', 'Ayurveda', 'Khí công · Thiền', 'Reiki']
DICH_VU = [('Xoa bóp · bấm huyệt', 'Thư giãn cơ, giảm mỏi theo nguyên lý kinh lạc của Y học cổ truyền.'),
           ('Đả thông kinh lạc', 'Chăm sóc toàn thân bằng đôi tay, theo đường kinh lạc của Y học cổ truyền.'),
           ('Ngâm chân', 'Ngâm chân ấm với lá tự nhiên để thả lỏng, thư giãn. Theo Y học cổ truyền, hơi ấm giúp khí huyết lưu thông. Có tiểu đường hoặc chân tê, xin báo trước.'),
           ('Xông hơi', 'Xông lá tự nhiên, làm ấm người, thư giãn. Đang mang thai, có bệnh tim mạch hay huyết áp, xin báo trước.'),
           ('Yoga trị liệu', 'Bài tập điều chỉnh theo thể trạng, hướng dẫn để tự tập tại nhà.'),
           ('Hướng dẫn lối sống', 'Ăn uống, vận động, nghỉ ngơi và hơi thở, phù hợp với hoàn cảnh mỗi người.')]

# Giá và giờ làm việc: Thầy chốt 22/12/2026. Đổi giá thì chỉ sửa ở đây.
GIO_LAM = '8:00 – 19:00 hằng ngày'
KHACH_NGAY = 3
GIA_DV = [('Chăm sóc một vùng', '400.000đ', '45–55 phút', 'Chọn chỗ bạn mỏi nhất'),
          ('Chăm sóc toàn thân', '750.000đ', '75–90 phút', 'Đả thông kinh lạc'),
          ('Ngâm chân', '150.000đ', 'mỗi lần', 'Lá tự nhiên, tính riêng'),
          ('Xông hơi', '150.000đ', 'mỗi lần', 'Lá tự nhiên, tính riêng')]
GIA_HINH = ['mot-vung', 'toan-than', 'ngam-chan', 'xong-hoi']


# HÌNH THAY CHỮ (Thầy dặn 23/12/2026: người trung niên nhìn là hiểu). Hình màu ở assets/img/hinh/, sinh bằng anh-goc/hinh/tao_hinh.py.
def hinh(ten, co=96):
    return f'<img class="hinh" src="assets/img/hinh/{ten}.svg" alt="" width="{co}" height="{co}" loading="lazy" decoding="async">'


def luoi_hinh(ds, lop='', co=96):
    """Lưới ô hình: ds = [(hình, tên ngắn, dòng phụ hoặc '', cấm=False)]. Ô cấm có dấu chéo đỏ."""
    return (f'<ul class="lh {lop}">' + ''.join(
        f'<li{" class=lh__cam" if cam and cam[0] else ""}><span>{hinh(h, co)}</span><b>{t}</b>{f"<small>{m}</small>" if m else ""}</li>' for h, t, m, *cam in ds) + '</ul>')


def mo_them(nhan, ruot, ma=''):
    return f'<details class="mo-them"{f" id={ma}" if ma else ""}><summary>{nhan}</summary><div>{ruot}</div></details>'


def the_tab(ds, nhan='Chọn một mục'):
    """Thẻ chọn (Thầy 23/12/2026: mỗi nội dung gọn trong một màn hình). ds = [(hình, tên ngắn, ruột, id)]; hình là tên hình hoặc sẵn <img>.
    Mở sẵn thẻ đầu; vào bằng #id (của thẻ hoặc của khối nằm trong thẻ) thì main.js mở đúng thẻ. Tắt JavaScript thì hiện hết."""
    nut = ''.join(f'<button type="button" role="tab" id="{k}-nut" aria-controls="{k}" aria-selected="{"false" if i else "true"}"{" tabindex=-1" if i else ""}>'
                  f'{h if h.startswith("<") else hinh(h, 48)}<b>{t}</b></button>' for i, (h, t, _, k) in enumerate(ds))
    o = ''.join(f'<div class="the-tab__o" role="tabpanel" id="{k}" aria-labelledby="{k}-nut"{" hidden" if i else ""}>{r}</div>' for i, (_, _, r, k) in enumerate(ds))
    return (f'<div class="the-tab the-tab--{len(ds)}" data-the><div class="the-tab__nut" role="tablist" aria-label="{nhan}">{nut}</div>{o}'
            '<noscript><style>.the-tab__o[hidden]{display:block!important}</style></noscript></div>')


# Gói định kỳ: Thầy chốt 23/12/2026. Đổi giá thì sửa cả GOI_DK_DONG.
GOI_DK = ('Gói chăm sóc định kỳ', '500.000đ', 'mỗi buổi toàn thân · mỗi tháng 1 buổi, 12 buổi trong 1 năm')
GOI_DK_DONG = 'Đóng một lần 12 buổi: <b>6.000.000đ</b>. Hoặc chia hai lần, mỗi lần 6 buổi: <b>3.000.000đ</b>.'
GOI_DK_KHOI = f'''<div class="gia__goi">{hinh('lich', 64)}<b>{GOI_DK[0]}</b><strong>{GOI_DK[1]}</strong><span>mỗi buổi toàn thân</span>
    <ul class="gia__3"><li><b>12</b>buổi</li><li><b>1</b>năm</li><li><b>1</b>buổi mỗi tháng</li></ul>
    {mo_them('Cách đóng tiền', f'<p>{GOI_DK_DONG}</p><p>Mấy buổi đầu tính theo giá lẻ. Khi người đã nhẹ hơn, bạn chuyển sang gói này để giữ sức. Phòng bệnh hơn chữa bệnh.</p>')}</div>'''
# Thầy chốt 23/12/2026: người khó khăn miễn phí, quý Tăng Ni tùy hỷ.
GIA_PHUNG_SU = [('Người có hoàn cảnh khó khăn', f'Miễn phí. <a href="{ZALO}" target="_blank" rel="noopener">Nhắn riêng cho tôi</a>.'),
                ('Quý Tăng Ni, quý Sư cô', 'Tùy hỷ.')]
GIA_KHOI = f'''<section class="muc gia" id="gia"><div class="khung">
  <h2 class="gia__ten">Bảng giá chăm sóc</h2>
  <p class="gia__dan"><b>Tư vấn, kiểm tra miễn phí.</b> Bạn đồng ý mới tính phí.</p>
  {the_tab([
    ('xoa-bop', 'Từng lần', f'<ul class="lh lh--gia">{"".join(f"<li><span>{hinh(h)}</span><b>{t}</b><strong>{g}</strong><em>{tg}</em><small>{m}</small></li>" for h, (t, g, tg, m) in zip(GIA_HINH, GIA_DV))}</ul>', 'gia-tung-lan'),
    ('lich', 'Gói 12 buổi', GOI_DK_KHOI, 'gia-goi'),
    ('yeu-thuong', 'Phụng sự', f'<ul class="lh lh--gia lh--ps">{"".join(f"<li><span>{hinh(h, 64)}</span><b>{t}</b><small>{m}</small></li>" for h, (t, m) in zip(("yeu-thuong", "chap-tay"), GIA_PHUNG_SU))}</ul>', 'gia-phung-su')], 'Chọn cách tính')}
  <p class="gia__gio">{hinh('dong-ho', 40)}<span><b>{GIO_LAM}</b><br>Mỗi ngày {KHACH_NGAY} khách, xin đặt trước.</span></p>
  <div class="nhom-nut" style="justify-content:center"><a class="nut" href="dat-lich.html">Đặt lịch</a></div>
</div></section>'''
# Một buổi gồm gì + hướng dẫn trước và sau: nội dung hai hình Thầy gửi 22/12/2026, rút ngắn và thay bằng hình 23/12/2026.
# Con thêm: dòng báo trước bệnh nền, dời lịch, gọi 115, lưu ý nhiệt. "Kiêng nước 8 giờ" trên hình = kiêng tắm, ngâm nước (vẫn uống nước).
BUOI_GOM = [('xoa-bop', 'Massage thư giãn', 'Xoa mềm người'), ('trai-co', 'Trải cơ, giải cơ', 'Miết chỗ căng'),
            ('cot-song', 'Tác động cột sống', 'Ấn dọc sống lưng'), ('kinh-lac', 'Đả thông kinh lạc', 'Vuốt lưng xuống chân'),
            ('bam-huyet', 'Bấm huyệt đồng ứng', 'Ấn điểm liên quan'), ('dien-chan', 'Diện chẩn', 'Ấn điểm trên mặt')]
BUOI_NANG_LUONG = ['Truyền năng lượng thanh tẩy', 'Gia hộ từ trường Tâm pháp']  # quy tắc 10 trong CLAUDE.md: phải gắn nhãn
BUOI_VE = [('com', 'Ăn uống', ''), ('di-bo', 'Vận động', ''), ('tho-bung', 'Hít thở', '')]
HD_TRUOC = [('tam', 'Tắm trước ở nhà', ''), ('ao-am', 'Mang áo ấm', 'Có mũ che gió'), ('thu-gian', 'Thong thả, không vội', '')]
HD_BAO = [('thai', 'Đang mang thai', ''), ('tim', 'Bệnh tim, huyết áp', ''), ('mau', 'Tiểu đường, tê chân tay', ''),
          ('xuong', 'Loãng xương', ''), ('thuoc', 'Đang uống thuốc', 'Nhất là chống đông máu'), ('vet-thuong', 'Mới mổ, mới chấn thương', '')]
HD_DOI = [('sot', 'Đang sốt', ''), ('vet-thuong', 'Có vết thương hở', ''), ('sung-do', 'Chỗ sưng, nóng, đỏ', ''), ('chan-sung', 'Một bên chân sưng đau', '')]
HD_SAU = [('nghi', 'Nghỉ 1 giờ', ''), ('tam', '8 giờ chưa tắm', 'Không ngâm nước', True), ('nuoc-am', 'Uống nước ấm', ''), ('gian-co', 'Tập bài đã chỉ', '')]
HD_NEN = [('com', 'Món ấm, nấu chín', ''), ('sang-som', 'Sáng, trưa ăn nhiều hơn', ''), ('trang', 'Tối ăn nhẹ', 'Trước 19 giờ')]
HD_TRANH = [('da-lanh', 'Nước đá, đồ lạnh', '', True), ('nuoc-ngot', 'Nước ngọt', '', True), ('dua', 'Nước dừa', '', True), ('mang', 'Măng tre', '', True),
            ('ca-tim', 'Cà pháo, cà tím', '', True), ('rau', 'Rau muống', '', True), ('ca-phe', 'Cà phê', '', True), ('sua', 'Sữa', '', True)]
HD_NGAY = [('khan', 'Ra ngoài giữ ấm', 'Cổ, vai, lưng, chân'), ('ngu', 'Ngủ đắp ấm', 'Nhất là lưng, chân'), ('lua', 'Tối sưởi ấm lưng, chân', 'Ấm vừa, tránh bỏng'),
           ('tam', 'Không tắm sau 18 giờ', 'Cần thì lau nước ấm', True), ('ban-tay', 'Không tự nắn chỗ đau', '', True)]
BUOI_KHOI = f'''<section class="muc" id="mot-buoi"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Một buổi toàn thân gồm gì?</h2>
  {luoi_hinh(BUOI_GOM, 'lh--ba3', 96)}
  <p class="buoi-ve">{hinh('nha', 48)}<span><b>Cuối buổi, tôi chỉ bạn tự làm ở nhà:</b> ăn uống, vận động, hít thở.</span></p>
  <div class="buoi-nl"><small>Góc nhìn văn hóa · tâm linh</small><b>{' · '.join(BUOI_NANG_LUONG)}</b><p>Để thư giãn, tĩnh tâm. Không thay thế điều trị.</p></div>
</div></section>'''
# Lời dặn an toàn (báo trước, dời lịch, 115) luôn hiện sẵn, không nằm trong thẻ bấm.
HUONG_DAN_KHOI = f'''<section class="muc dai-phu" id="bao-truoc"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Báo tôi trước, nếu bạn</h2>
  {luoi_hinh(HD_BAO, 'lh--ba3', 64)}
  <h3 class="lh-ten lh-ten--do">Dời lịch và đi khám, nếu bạn</h3>
  {luoi_hinh(HD_DOI, 'lh--ngang', 52)}
  <a class="goi-115" href="tel:115">{hinh('goi', 48)}<span>Đau ngực, khó thở, yếu liệt, méo miệng đột ngột<b>Gọi 115 ngay</b></span></a>
</div></section>
<section class="muc" id="huong-dan"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Trước và sau buổi</h2>
  {the_tab([
    ('ao-am', 'Trước', luoi_hinh(HD_TRUOC, 'lh--ba3', 64), 'truoc-buoi'),
    ('nghi', 'Sau buổi', luoi_hinh(HD_SAU, 'lh--hai', 64), 'sau-buoi'),
    ('com', 'Ăn uống', '<h3 class="lh-ten">Nên</h3>' + luoi_hinh(HD_NEN, 'lh--ba3', 56) + '<h3 class="lh-ten">Hạn chế</h3>' + luoi_hinh(HD_TRANH, 'lh--bon4', 52) + '<p class="the-tab__ghi">Theo kinh nghiệm Y học cổ truyền. Bác sĩ đã dặn thì theo bác sĩ.</p>', 'an-uong'),
    ('khan', 'Mỗi ngày', luoi_hinh(HD_NGAY, 'lh--ba3', 64) + '<p class="the-tab__ghi">Tiểu đường hoặc chân tay tê: hỏi tôi trước khi sưởi.</p>', 'moi-ngay')], 'Chọn lúc')}
  <p class="gia__dan lh-nhac">Đau tăng, tê, bầm lan rộng: <b>nhắn tôi và đi khám</b>. Không tự bỏ thuốc bác sĩ kê.</p>
</div></section>'''
# Phương pháp + nền tảng chuyên môn, bản hình (23/12/2026): chữ đầy đủ nằm sau nút bấm.
CS_PP = [('bam-huyet', 'Y học cổ truyền', f'Có giấy phép {GPHN}'), ('gian-co', 'Yoga trị liệu', 'Tập theo sức mình'), ('com', 'Ăn uống, lối sống', 'Naturopathy, Ayurveda'),
         ('di-bo', 'Xem dáng đi, thế đứng', 'Kinesiology'), ('tho-bung', 'Hơi thở, thiền', 'Khí công'), ('nang-luong', 'Reiki', 'Góc nhìn văn hóa · tâm linh')]
CHUYEN_MON_KHOI = f'''<section class="muc" id="phuong-phap"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Tôi chăm sóc bằng gì?</h2>
  {luoi_hinh(CS_PP, 'lh--ba3', 64)}
  {mo_them('Hiểu thêm từng cách', ''.join(f'<p><b>{t}.</b> {m}</p>' for t, m, _ in PP) + '<p>Naturopathy, Kinesiology, Ayurveda là chứng nhận học trực tuyến, không phải giấy phép hành nghề. Mọi cách đều không thay thế chẩn đoán và điều trị y khoa.</p>')}
  {mo_them('Tôi đã học ở đâu', '<ul class="ds">' + ''.join(f'<li>{b}</li>' for b in BANG) + '</ul>', 'chuyen-mon')}
  <p class="gia__dan lh-nhac">Tôi không hứa chữa khỏi mọi bệnh. Khi bạn cần bác sĩ, tôi sẽ nói rõ.</p>
</div></section>'''

# Dịch vụ chăm sóc (chuyển từ trang Y Đạo cũ sang Đào tạo & Dịch vụ, 04/12/2026, nội dung giữ nguyên)
DICH_VU_KHOI = f'''<section class="muc" id="dich-vu"><div class="khung">
  {tieu_muc('01', 'Dịch vụ', 'Chăm sóc trực tiếp', 'Tại phòng chăm sóc sức khỏe 5/5/3 Lê Lợi, Quảng Ngãi. Lắng nghe trước, rồi mới chọn cách chăm sóc phù hợp.', lop='chu-vua', sen=False)}
  {so_do_vong('Chăm sóc', [('', ic, ngan, f'{t}: {m}') for (t, m), ic, ngan in zip(DICH_VU, DV_BT, DV_NGAN)], 'so-do--canh', nhan='Chạm từng cách chăm sóc để xem')}
  <div class="tt-doc hien-dan"><div class="tt-an-toan"><b>Trước khi đến</b><p>Tôi không hứa chữa khỏi mọi bệnh. Với những bệnh cần can thiệp y khoa, tôi luôn khuyên bạn gặp bác sĩ chuyên khoa. Nếu bạn đang mang thai, có bệnh tim mạch, huyết áp hay vừa chấn thương, xin báo trước để tôi cân nhắc cách chăm sóc an toàn.</p></div></div>
</div></section>
<section class="muc dai-phu" id="dat-lich"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan">
    <p class="so-muc"><b>·</b><i></i>Đặt lịch</p><h2>Phòng chăm sóc sức khỏe</h2>
    <ul class="ds"><li>5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi</li><li>Điện thoại: <a href="tel:0915472315">0915.472.315</a> · <a href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo</a></li><li>Email: <a href="mailto:ducnghiemtri@gmail.com">ducnghiemtri@gmail.com</a></li><li>Giờ làm việc: {GIO_LAM}, xin đặt lịch trước</li></ul>
    <div class="nhom-nut"><a class="nut" href="{ZALO}" target="_blank" rel="noopener">Đặt lịch qua Zalo</a><a class="nut vien" href="tel:0915472315">Gọi 0915.472.315</a></div>
  </div>
  <iframe class="ban-do hien-dan" title="Bản đồ đến phòng chăm sóc sức khỏe" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{BAN_DO_NHUNG}"></iframe>
</div></section>
<section class="muc" id="phuong-phap"><div class="khung">
  {tieu_muc('02', 'Phương pháp', 'Những phương tiện tôi sử dụng', lop='chu-vua', sen=False)}
  {so_do_vong('Phương pháp', [('', ic, ngan, f'{t} ({PP_TANG[k].split(" · ")[0]}): {m}', *(['Góc nhìn văn hóa · tâm linh'] if k == 'tam-linh' else [])) for (t, m, k), ic, ngan in zip(PP, PP_BT, PP_NGAN)], 'so-do--luc', nhan='Chạm từng phương pháp để xem')}
  <ul class="pp-tang hien-dan" aria-label="Phân tầng các phương pháp">{''.join(f'<li><span class="pp-tang__nhan pp-tang__nhan--{k}">{PP_TANG[k]}</span>{", ".join(t for t, _, kk in PP if kk == k)}</li>' for k in PP_TANG)}</ul>
  <p class="nho giua" style="text-transform:none;letter-spacing:.02em">Chứng nhận Naturopathy, Kinesiology, Ayurveda là chứng nhận học trực tuyến, không phải giấy phép hành nghề. Mọi phương pháp đều không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
<section class="muc dai-phu" id="chuyen-mon"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan"><p class="so-muc"><b>03</b><i></i>Học tập và giấy phép</p><h2>Nền tảng chuyên môn</h2><p class="mo">Hành nghề có giấy phép, học tập liên tục và thực hành mỗi ngày.</p></div>
  <ul class="ds hien-dan">{''.join(f'<li>{b}</li>' for b in BANG)}</ul>
</div></section>
'''

# Thầy chốt 04/12/2026 22:23 (phương án tổng thể): dịch vụ chăm sóc nằm ở Không Gian, đặt lịch là trang tiện ích riêng.
_MOC_DL = '<section class="muc dai-phu" id="dat-lich">'
_MOC_PP = '<section class="muc" id="phuong-phap">'
DAT_LICH_KHOI = DICH_VU_KHOI[DICH_VU_KHOI.index(_MOC_DL):DICH_VU_KHOI.index(_MOC_PP)]
CHAM_SOC_KHOI = DICH_VU_KHOI.replace(DAT_LICH_KHOI, '')

cham_soc = f'''
{chuong_dau('·', 'Sức khỏe · Chăm sóc sức khỏe', 'Chăm sóc sức khỏe', 'Lắng nghe trước, rồi mới chọn cách chăm sóc phù hợp.', 'Dịch vụ chăm sóc trực tiếp tại Quảng Ngãi, những phương pháp tôi sử dụng và nền tảng chuyên môn.')}
{CHAM_SOC_KHOI}
<section class="muc"><div class="khung"><div class="luoi luoi-2">
  <a class="buoc-tiep hien-dan" href="dat-lich.html"><small>Phòng chăm sóc sức khỏe · Quảng Ngãi</small><b>Đặt lịch sức khỏe →</b><span>Hỏi giờ hẹn và chi phí qua Zalo trước khi đến.</span></a>
  <a class="buoc-tiep hien-dan" href="tinh-thuc/mot-ngay.html"><small>Thực hành</small><b>Tự chăm sóc tại nhà →</b><span>Những việc nhỏ buổi sáng, trưa, tối bạn tự làm được.</span></a>
  <a class="buoc-tiep hien-dan" href="sk-thai-doc.html"><small>Chăm sóc sức khỏe</small><b>Thải độc · Thanh lọc cơ thể →</b><span>Thanh lọc toàn diện · Thanh lọc Gan – Đường ruột.</span></a>
  <a class="buoc-tiep hien-dan" href="phap-lanh/an-toan.html"><small>An toàn</small><b>An toàn khi thực hành →</b><span>Khi nào nên dừng, khi nào cần gặp thầy thuốc.</span></a>
</div>
<p class="giua nho" style="text-transform:none;margin-top:24px"><a href="chung-nhan.html">Bằng cấp và chứng nhận</a> · <a href="tinh-thuc/loi-cam-ket.html">Lời cam kết</a></p>
</div></section>
'''

# ================= MODULE ĐẶT LỊCH SỨC KHỎE (Thầy gửi đặc tả 11/12/2026) =================
# TỪ 22/12/2026 (Thầy giao): đơn LƯU trên máy chủ (worker/dat-lich.js, Durable Object ThucHanh), khách đăng nhập một lần thì
# tên + tình trạng sức khỏe tự điền sẵn lần sau; tối đa 3 khách mỗi ngày (KHACH_MOI_NGAY trong worker, KHACH_NGAY ở đây);
# Thầy xem đơn ở /quan-tri/#dat-lich (chỉ Admin). Cách Zalo dưới đây chỉ còn là đường dự phòng khi máy chủ lỗi.
# (Cũ) Một kênh duy nhất: Zalo. Form 6 bước A–E + Xem lại. Bấm "GỬI ĐĂNG KÝ QUA ZALO": kiểm tra ô bắt buộc,
# soạn tin nhắn theo mẫu của Thầy, chép vào bộ nhớ tạm, mở Zalo. Web KHÔNG lưu dữ liệu (không máy chủ,
# không localStorage, không công cụ phân tích). Đường dẫn Zalo đặt riêng ở site/assets/dat-lich-cau-hinh.json
# (sửa file này là đổi, không cần sửa mã). Mã chạy: site/assets/dat-lich.js. CSS: khối .dl cuối style.css.
DL_NHU_CAU = ['Đau cổ vai gáy', 'Đau lưng, cột sống, thần kinh tọa', 'Đau nhức cơ xương khớp', 'Mất ngủ, căng thẳng, mệt mỏi',
              'Rối loạn tiêu hóa', 'Phục hồi vận động', 'Chăm sóc sức khỏe tổng thể', 'Dưỡng sinh, phòng bệnh', 'Chưa rõ, cần tư vấn', 'Khác']
DL_PHUONG_PHAP = ['Xoa bóp, bấm huyệt', 'Đả thông kinh lạc', 'Ngâm chân', 'Xông hơi', 'Yoga trị liệu', 'Dưỡng sinh và điều hòa hơi thở',
                  'Chăm sóc sức khỏe thuận tự nhiên', 'Tư vấn chế độ ăn uống và sinh hoạt', 'Chưa rõ phương pháp, mong muốn được tư vấn']
DL_BAO_LAU = ['Dưới 1 tuần', '1–4 tuần', '1–6 tháng', 'Trên 6 tháng', 'Không nhớ rõ']
DL_GIO = ['Sáng (8:00–12:00)', 'Chiều (12:00–17:00)', 'Chiều tối (17:00–19:00)', 'Giờ nào cũng được']
DL_HINH_THUC = ['Trực tiếp tại phòng', 'Trực tuyến', 'Cần tư vấn thêm']
DL_CAP_CUU = ('<div class="dl-cap-cuu" role="note"><b>Nguy hiểm thì đừng chờ đặt lịch</b>'
              '<p>Đau ngực, khó thở, méo miệng, nói khó, yếu nửa người, ngất, co giật, chấn thương nặng, đau bụng dữ dội: '
              '<a href="tel:115">gọi 115 ngay</a>.</p></div>')
DL_BUOC = ['Nhu cầu', 'Giờ hẹn', 'Gửi đơn']  # 17/12/2026: rút từ 6 bước còn 3 (bảng P1), các ô phụ gom vào mục mở thêm


DL_HINH = ['mot-vung', 'dau-lung', 'dau-goi', 'mat-ngu', 'bung', 'di-bo', 'toan-than', 'thien', 'hoi', 'noi-chuyen']  # hình cho từng nhu cầu, cùng thứ tự DL_NHU_CAU


def _dl_chon_hinh(ten, ds, hs):
    return '<div class="dl-chon dl-hinh">' + ''.join(f'<label class="chip"><input type="checkbox" name="{ten}" value="{v}"><span>{hinh(h, 60)}{v}</span></label>' for v, h in zip(ds, hs)) + '</div>'


def _dl_chon(ten, ds, kieu='checkbox'):
    return '<div class="chips dl-chon">' + ''.join(f'<label class="chip"><input type="{kieu}" name="{ten}" value="{v}"><span>{v}</span></label>' for v in ds) + '</div>'


def _dl_o(nhan, ruot, phu='', lop=''):
    return f'<label class="dl-o{(" " + lop) if lop else ""}"><span class="dl-o__nhan">{nhan}{f" <small>{phu}</small>" if phu else ""}</span>{ruot}</label>'


def _dl_nhom(nhan, ruot, phu=''):
    return f'<fieldset class="dl-nhom"><legend class="dl-o__nhan">{nhan}{f" <small>{phu}</small>" if phu else ""}</legend>{ruot}</fieldset>'


def _dl_trang(so, ten, dan, ruot, bo_qua=False):
    return (f'<section class="dl-buoc" data-buoc="{so}" aria-labelledby="dl-b{so}">'
            f'<h2 class="dl-buoc__ten" id="dl-b{so}" tabindex="-1"><b>{so}</b>{ten}</h2><p class="dl-buoc__dan">{dan}</p>{ruot}'
            f'{"<p class=dl-bo-qua><button type=button class=nut-chu data-dl-toi>Không có hoặc không nhớ · bỏ qua bước này →</button></p>" if bo_qua else ""}</section>')


_DL_NGAY = '<select name="sinh_ngay" aria-label="Ngày sinh"><option value="">Ngày</option>' + ''.join(f'<option>{i:02d}</option>' for i in range(1, 32)) + '</select>'
_DL_THANG = '<select name="sinh_thang" aria-label="Tháng sinh"><option value="">Tháng</option>' + ''.join(f'<option>{i:02d}</option>' for i in range(1, 13)) + '</select>'
_DL_NAM = '<select name="sinh_nam" aria-label="Năm sinh"><option value="">Năm</option>' + ''.join(f'<option>{i}</option>' for i in range(2026, 1919, -1)) + '</select>'

DL_FORM = f'''<form class="dl-form the hien-dan" data-dat-lich novalidate>
  <div class="dl-tk" data-dl-tk hidden></div>
  <div class="dl-tien" aria-hidden="true"><ol>{''.join(f'<li data-dl-moc="{i}"><b>{i}</b><span>{t}</span></li>' for i, t in enumerate(DL_BUOC, 1))}</ol><div class="dl-tien__thanh"><i data-dl-thanh></i></div></div>
  <p class="dl-tien__chu" data-dl-chu aria-live="polite">Bước 1 / {len(DL_BUOC)}</p>
  {_dl_trang(1, 'Bạn cần chăm sóc điều gì?', 'Chọn một hoặc nhiều điều.',
             _dl_nhom('Chạm vào hình', _dl_chon_hinh('nhu_cau', DL_NHU_CAU, DL_HINH))
             + _dl_nhom('Hình thức', _dl_chon('hinh_thuc', DL_HINH_THUC, 'radio'))
             + _dl_o('Vài dòng về tình trạng hiện tại', '<textarea name="mo_ta" rows="3" maxlength="800" placeholder="Ví dụ: mỏi cổ vai gáy khi ngồi máy tính lâu, tê tay phải về đêm…"></textarea>', 'không bắt buộc')
             + DL_CAP_CUU)}
  {_dl_trang(2, 'Giờ hẹn và cách liên lạc', 'Chỉ họ tên và số điện thoại là bắt buộc. Tôi sẽ nhắn lại để chốt giờ.',
             '<div class="dl-hai">' + _dl_o('Họ và tên <em>*</em>', '<input name="ho_ten" required autocomplete="name" maxlength="80">')
             + _dl_o('Số điện thoại (Zalo) <em>*</em>', '<input name="dien_thoai" type="tel" required autocomplete="tel" inputmode="tel" maxlength="15" pattern="(\\+?84|0)[0-9 .]{8,12}">') + '</div>'
             + _dl_nhom('Ngày mong muốn', '<div class="dl-ngay" data-dl-ngay-ds hidden></div><label><span class="dl-o__nhan"><small>Hoặc chọn ngày khác</small></span><input type="date" name="ngay" data-dl-ngay></label><p class="dl-ngay__bao" data-dl-ngay-bao role="status"></p>', f'mỗi ngày tối đa {KHACH_NGAY} khách')
             + _dl_nhom('Khung giờ', _dl_chon('khung_gio', DL_GIO, 'radio'))
             + '<details class="dl-them-tt"><summary>Thêm thông tin để tôi chuẩn bị tốt hơn <small>(không bắt buộc)</small></summary>'
             + _dl_nhom('Ngày tháng năm sinh', f'<div class="dl-ba">{_DL_NGAY}{_DL_THANG}{_DL_NAM}</div>')
             + _dl_nhom('Giới tính', _dl_chon('gioi_tinh', ['Nam', 'Nữ', 'Không muốn nêu'], 'radio'))
             + _dl_o('Địa chỉ hiện tại', '<input name="dia_chi" autocomplete="street-address" maxlength="160" placeholder="Phường/xã, tỉnh/thành">')
             + _dl_nhom('Tình trạng xuất hiện bao lâu?', _dl_chon('bao_lau', DL_BAO_LAU, 'radio'))
             + _dl_o('Bệnh lý đã được chẩn đoán', '<input name="chan_doan" maxlength="200" placeholder="Nếu có">')
             + '<div class="dl-hai">' + _dl_o('Đã từng điều trị ở đâu', '<input name="noi_dieu_tri" maxlength="160">')
             + _dl_o('Phương pháp đã điều trị', '<input name="pp_dieu_tri" maxlength="160">') + '</div>'
             + _dl_nhom('Hiện có dùng thuốc hoặc đang điều trị y tế không?', _dl_chon('dung_thuoc', ['Không', 'Có', 'Không rõ'], 'radio')
                        + '<input class="dl-them" name="thuoc" maxlength="200" placeholder="Nếu có: tên thuốc hoặc nơi đang điều trị" data-dl-hien="dung_thuoc=Có" hidden>')
             + _dl_o('Thông tin bổ sung', '<textarea name="bo_sung" rows="2" maxlength="500" placeholder="Ví dụ: đang mang thai, huyết áp, tim mạch, vừa chấn thương…"></textarea>')
             + _dl_nhom('Phương pháp bạn mong muốn', _dl_chon('phuong_phap', DL_PHUONG_PHAP))
             + _dl_o('Mong muốn và kỳ vọng', '<textarea name="ky_vong" rows="2" maxlength="500" placeholder="Ví dụ: ngủ sâu hơn, bớt đau lưng để đi bộ được…"></textarea>')
             + '</details>')}
  {_dl_trang(3, 'Xem lại và gửi đơn', 'Đọc lại nội dung. Muốn sửa, bấm Quay lại.',
             '<div class="dl-xem"><pre data-dl-xem></pre></div>'
             '<label class="dl-dong-y"><input type="checkbox" name="dong_y" required><span>Tôi đồng ý gửi và lưu các thông tin trên, gồm thông tin sức khỏe, để Thầy Nhơn tư vấn và sắp xếp lịch chăm sóc. <em>*</em></span></label>'
             '<div class="dl-nho" data-dl-nho><label class="dl-dong-y"><input type="checkbox" name="nho"><span><b>Nhớ thông tin cho lần sau.</b> Tôi đồng ý lưu tên và tình trạng sức khỏe vào tài khoản của tôi, lần sau đặt lịch khỏi điền lại.</span></label>'
             '<div class="dl-nho__mk" data-dl-mk hidden><label><span class="dl-o__nhan">Đặt một mật khẩu <small>(ít nhất 8 ký tự)</small></span><input type="password" name="mat_khau_moi" autocomplete="new-password" maxlength="200"></label><p>Tên đăng nhập là số điện thoại của bạn. Trên máy này bạn chỉ cần làm một lần.</p></div></div>'
             '<input class="dl-bay" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
             '<p class="dl-luu">Chỉ tài khoản quản trị của tôi mở được đơn này, trợ lý không xem được. Bạn có thể nhắn tôi để xóa bất cứ lúc nào. <a href="quyen-rieng-tu.html">Quyền riêng tư</a>. Đây là đăng ký nhu cầu chăm sóc, không thay thế chẩn đoán và điều trị y khoa.</p>'
             '<button class="nut dl-gui" type="submit">GỬI ĐƠN ĐẶT LỊCH</button>'
             '<div class="dl-sau" data-dl-sau hidden role="status" tabindex="-1"></div>')}
  <div class="dl-dieu-huong"><button type="button" class="nut vien" data-dl-lui>← Quay lại</button><button type="button" class="nut" data-dl-toi>Tiếp tục →</button></div>
  <p class="dl-loi" data-dl-loi role="alert" hidden></p>
</form>
<noscript><p class="dl-luu">Trình duyệt đang tắt JavaScript. Xin nhắn Zalo trực tiếp: <a href="{ZALO}">0915.472.315</a>.</p></noscript>'''

dat_lich = f'''
{chuong_dau('·', 'Gặp tôi', 'Đặt lịch chăm sóc', '', 'Ba bước ngắn. Tôi nhắn lại để xác nhận.')}
<section class="muc dl" id="dat-lich"><div class="khung dl__luoi">
  {DL_FORM}
  <aside class="dl__ben hien-dan">
    <p class="so-muc"><b>·</b><i></i>Phòng chăm sóc sức khỏe</p>
    <ul class="dl-tt"><li>{hinh('ban-do', 40)}<span><b>5/5/3 Lê Lợi</b>P. Cẩm Thành, Quảng Ngãi</span></li><li>{hinh('dong-ho', 40)}<span><b>{GIO_LAM}</b>Mỗi ngày chỉ {KHACH_NGAY} khách</span></li><li>{hinh('goi', 40)}<span><b><a href="tel:0915472315">0915.472.315</a></b>Vội thì gọi hoặc <a href="{ZALO}" target="_blank" rel="noopener">nhắn Zalo</a></span></li><li>{hinh('noi-chuyen', 40)}<span><b>Chờ tôi nhắn lại</b>Tôi xác nhận thì lịch mới chính thức</span></li></ul>
    {mo_them('Xem giá', f'<p><b>Tư vấn, kiểm tra miễn phí.</b> Bạn đồng ý mới tính phí.</p><ul class="dl-gia gia-gon">' + ''.join(f'<li>{hinh(h, 44)}<span>{t}<small>{tg}</small></span><b>{g}</b></li>' for h, (t, g, tg, m) in zip(GIA_HINH, GIA_DV)) + f'<li>{hinh("lich", 44)}<span>{GOI_DK[0]}<small>{GOI_DK[2]}</small></span><b>{GOI_DK[1]}</b></li></ul><p>{GOI_DK_DONG}</p>' + ''.join(f'<p><b>{t}:</b> {m}</p>' for t, m in GIA_PHUNG_SU))}
    <p class="dl-hd"><a class="nut vien" href="cham-soc.html#huong-dan">Cần chuẩn bị gì trước khi đến?</a></p>
    <iframe class="ban-do" title="Bản đồ đến phòng chăm sóc sức khỏe" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{BAN_DO_NHUNG}"></iframe>
    <p class="kh-nhac">{hinh('canh-bao', 40)}<span><b>Xin báo trước</b> nếu mang thai, bệnh tim, huyết áp, mới chấn thương.</span></p>
  </aside>
</div></section>
<script src="assets/dat-lich.js" defer></script>
'''

# ================= NHÂN Y ĐẠO (Thầy giao 04/12/2026: đổi tên trang Y Đạo thành Nhân Y Đạo) =================
# Chữ trên trang lấy nguyên văn bản chỉ dẫn dự án Nhân Y Đạo của Thầy (04/12/2026): định vị, thông điệp,
# hai phương diện, hai nhóm đối tượng, sáu chuyên mục, nguyên tắc nội dung, tinh thần xuyên suốt.
# Sáu trang chuyên mục (y-dao/*.html) chưa có bài: hiện "Đang biên soạn", không đưa vào sitemap, noindex.
# Dịch vụ, Đặt lịch, Phương pháp, Nền tảng chuyên môn đã chuyển sang trang Đào tạo & Dịch vụ (thuc-hanh.html).
NYD_DINH_VI = 'Lấy nhân làm gốc · Lấy y làm phương tiện · Lấy đạo làm đường hành.'
NYD_THONG_DIEP = 'Hiểu người để chăm sóc. Hiểu y để hành nghề. Tu dưỡng để phụng sự.'
# Ba nền tảng: mỗi chữ ghép một vế định vị + một câu thông điệp + một câu tinh thần xuyên suốt (đều là lời Thầy)
NYD_BA = [('Nhân', 'Lấy nhân làm gốc', 'Hiểu người để chăm sóc.', 'Có lòng nhân để biết trân trọng con người.'),
          ('Y', 'Lấy y làm phương tiện', 'Hiểu y để hành nghề.', 'Có tri thức để biết cách chăm sóc.'),
          ('Đạo', 'Lấy đạo làm đường hành', 'Tu dưỡng để phụng sự.', 'Có tu dưỡng để biết soi lại chính mình.')]
# (số, tên, dòng phụ, đường dẫn, [5 chuyên mục con])
NYD_CM = [
    ('01', 'Nhân Đạo', 'Con người là gốc', 'y-dao/nhan-dao.html',
     ['Con người và sức khỏe', 'Lòng nhân trong chăm sóc', 'Thấu hiểu người bệnh', 'Tôn trọng sự sống', 'Đạo lý phụng sự']),
    ('02', 'Y Thuật', 'Tri thức chuyên môn', 'y-dao/y-thuat.html',
     ['Y học cổ truyền', 'Kinh lạc và huyệt đạo', 'Cơ xương khớp và vận động', 'Phương pháp chăm sóc bổ trợ', 'Thảo dược và dưỡng sinh']),
    ('03', 'Y Hành', 'Thực hành chăm sóc', 'y-dao/y-hanh.html',
     ['Tiếp nhận và đánh giá', 'Xoa bóp và bấm huyệt', 'Chăm sóc cơ xương khớp', 'Yoga trị liệu và vận động', 'Quy trình và an toàn thực hành']),
    ('04', 'Tu Dưỡng', 'Tu thân dưỡng tâm', 'y-dao/tu-duong.html',
     ['Tu thân', 'Dưỡng tâm', 'Thiền và hơi thở', 'Tu dưỡng người làm nghề', 'Sống và hành nghề bằng lòng nhân']),
    ('05', 'Y Đức', 'Trách nhiệm người hành nghề', 'y-dao/y-duc.html',
     ['Phẩm chất người hành nghề', 'Giao tiếp và lắng nghe', 'Giới hạn chuyên môn', 'Đạo đức và trách nhiệm', 'Mười nguyên tắc Nhân Y Đạo']),
    ('06', 'Nghiên cứu', 'Học hỏi và kế thừa', 'y-dao/nghien-cuu.html',
     ['Nghiên cứu YHCT', 'Đối chiếu YHCT và khoa học', 'Nghiên cứu phương pháp chăm sóc', 'Tài liệu và giáo trình', 'Công trình nghiên cứu riêng']),
]
NYD_CHO_DUYET = set()  # Mười nguyên tắc Thầy duyệt 04/12/2026
NYD_NHOM = [('Cộng đồng', 'Giúp người đọc hiểu cơ thể, nâng cao nhận thức sức khỏe, biết chăm sóc bản thân và gia đình, thực hành dưỡng sinh an toàn, biết khi nào cần tìm đến cơ sở y tế.'),
            ('Người học nghề và hành nghề', 'Cung cấp kiến thức chuyên môn, tư duy thực hành, quy trình chăm sóc, y đức, giới hạn nghề nghiệp, phương pháp tự học và nghiên cứu.')]
NYD_CAM_KET = ['Lấy con người làm trung tâm, không lấy kỹ thuật hay phương pháp làm trung tâm.',
               'Tri thức phải đi cùng trách nhiệm.',
               'Lòng nhân không thay thế chuyên môn.',
               'Chuyên môn không thể thiếu đạo đức.',
               'Không tạo sự lệ thuộc vào người trị liệu.',
               'Khuyến khích năng lực tự chăm sóc phù hợp, không cổ súy tự điều trị bệnh nguy hiểm.',
               'Không hứa hẹn chữa khỏi, không thần bí hóa năng lượng, thiền hoặc tâm linh.',
               'Không biến triết lý Nhân Y Đạo thành công cụ quảng cáo dịch vụ.']
NYD_KET = 'Có tri thức để biết cách chăm sóc. Có lòng nhân để biết trân trọng con người. Có tu dưỡng để biết soi lại chính mình.'


def nyd_nav(goc='', hien=''):
    """Thanh nhỏ Nhân Y Đạo: tổng quan + 6 chuyên mục, đánh dấu trang đang xem."""
    o = [f'<a href="{goc}nyd-gt.html"{" aria-current=page" if hien == "tq" else ""}>Tổng quan</a>']
    o += [f'<a href="{goc}{h}"{" aria-current=page" if hien == s else ""}><span>{s}</span>{t}</a>' for s, t, _, h, _ in NYD_CM]
    return f'<nav class="tt-nav" aria-label="Các chuyên mục Nhân Y Đạo"><div class="khung">{"".join(o)}</div></nav>'


def nyd_con(c):
    return f'<li>{c}' + (' <span class="nhan">Chờ duyệt</span>' if c in NYD_CHO_DUYET else '') + '</li>'


def loi_nhanh(so, nhan, tieu_de, phu, ds, id_=''):
    """Khối lối vào nhanh dạng thẻ (dùng chung kiểu .kg-cua): ds = [(href, tên, một dòng, thuộc tính thêm)]."""
    the = ''.join(f'<a class="kg-cua__the hien-dan" href="{h}"{f" {x}" if x else ""}><b>{t}</b><span>{m}</span></a>' for h, t, m, x in ds)
    return (f'<section class="muc dai-phu kg-cua"{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}><div class="khung">'
            f'{tieu_muc(so, nhan, tieu_de, phu, lop="chu-vua", sen=False)}<div class="kg-cua__luoi">{the}</div></div></section>')


# Lối vào nhanh ở đầu cửa Thực hành và cửa Chăm sóc (09/12/2026)
PL_BAT_DAU = loi_nhanh('', 'Thực hành', 'Bắt đầu từ việc nhỏ', 'Chọn một việc vừa sức hôm nay.', [
    ('#', 'Thở cùng tôi 1 phút', 'Hít vào 4 giây, thở ra 6 giây, sáu nhịp.', 'data-mo-tho'),
    ('tinh-thuc/mot-ngay.html', 'Thực hành mỗi ngày', 'Việc nhỏ buổi sáng, trưa, tối và 7 ngày.', ''),
    ('phap-lanh/108-loi-nguyen.html', 'Nguyện lành', 'Mỗi ngày một lời nguyện lành.', ''),
    ('phap-lanh/an-toan.html', 'An toàn khi thực hành', 'Khi nào nên dừng, khi nào cần gặp thầy thuốc.', '')], id_='bat-dau')
NYD_CHAM_SOC = loi_nhanh('', 'Chăm sóc', 'Chăm sóc sức khỏe', 'Dịch vụ trực tiếp tại Quảng Ngãi và kiến thức Y học cổ truyền.', [
    ('cham-soc.html', 'Dịch vụ chăm sóc', 'Xoa bóp, bấm huyệt, Yoga trị liệu, tư vấn.', ''),
    ('dat-lich.html', 'Đặt lịch', 'Chọn dịch vụ, chọn ngày còn chỗ, Thầy Nhơn gọi lại.', ''),
    ('sk-san-pham.html', 'Sản phẩm dưỡng sinh', 'Thảo dược quen thuộc, làm thủ công.', ''),
    ('tinh-thuc/thu-vien.html', 'Tri thức sức khỏe', 'Bài viết, tài liệu, học dần.', ''),
    ('y-dao/dong-ho-sinh-hoc.html', 'Đồng hồ sinh học', 'Mười hai canh giờ của tạng phủ.', '')], id_='cham-soc-nhanh')

NYD_O = [('#ba-nen-tang', 'Triết lý Nhân Y Đạo'), ('y-dao/y-thuat.html', 'Kiến thức & Chia sẻ'), ('y-dao/y-hanh.html', 'Thực hành & Ứng dụng'), ('dong-hanh.html', 'Hoạt động & Lan tỏa')]

# 11/12/2026: Chăm sóc dạng trang cổng; nội dung Nhân Y Đạo cũ sang trang con nyd-gt.html, khối lối nhanh vào Thư mục tạm.
nyd_gt = f'''
{tnc_nhan_y_dao()}
{nyd_nav('', 'tq')}
<section class="muc" id="gioi-thieu"><div class="khung">
  <div class="hien-dan tt-doc" style="margin:0 auto">
    <p class="so-muc"><b>01</b><i></i>Giới thiệu</p>
    <h2>Nhân Y Đạo là gì</h2>
    <p>Nhân Y Đạo là triết lý định hướng riêng của thương hiệu Đức Nghiêm Trí, kết hợp hai phương diện:</p>
    <ul class="ds"><li>Xây dựng nhận thức và năng lực chăm sóc sức khỏe cho cộng đồng.</li><li>Bồi dưỡng tri thức, phẩm chất, y đức và trách nhiệm cho người hành nghề chăm sóc sức khỏe.</li></ul>
  </div>
  {cua_tron('Nhân Y Đạo', *[(f'Dành cho {t[0].lower() + t[1:]}', m) for t, m in NYD_NHOM], phu='Hai phương diện')}
</div></section>
<section class="muc dai-phu" id="ba-nen-tang"><div class="khung">
  {tieu_muc('02', 'Ba nền tảng', 'Nhân · Y · Đạo', lop='chu-vua', sen=False)}
  {venn3('Nhân Y Đạo', [(c, v, td) for c, v, td, tt in NYD_BA], 'Ấn nhân · Hành y · Dưỡng đạo')}
</div></section>
<section class="muc" id="chuyen-muc"><div class="khung">
  {tieu_muc('03', 'Sáu chuyên mục', 'Không gian Nhân Y Đạo', '', lop='chu-vua', sen=False)}
  {so_do_vong('Nhân Y Đạo', [(h, NYD_BT[s], t, p) for s, t, p, h, con in NYD_CM], 'so-do--luc', nhan='Sáu chuyên mục')}
</div></section>
<section class="muc dai-phu" id="loi-cam-ket"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan"><p class="so-muc"><b>04</b><i></i>Lời cam kết</p><h2>Những điều Nhân Y Đạo giữ gìn</h2>
    <p class="mo">Khi chia sẻ tri thức và chăm sóc con người. Xem thêm <a href="tinh-thuc/loi-cam-ket.html">Lời cam kết của Quý Nhơn</a> ở trang Tỉnh Thức.</p></div>
  <ul class="ds hien-dan">{''.join(f'<li>{c}</li>' for c in NYD_CAM_KET)}</ul>
</div></section>
<section class="muc" id="loi-ket"><div class="khung" style="max-width:900px">
  {trang_ket('<br>'.join(x + '.' for x in NYD_KET.rstrip('.').split('. ')), ky='NHÂN Y ĐẠO · ĐỨC NGHIÊM TRÍ')}
  <nav class="nhom-nut nyd-di" aria-label="Đi tiếp">
    <a class="nut" href="y-dao/nhan-dao.html">Bắt đầu từ Nhân Đạo</a>
    <a class="nut vien" href="thuc-hanh.html">Đào tạo &amp; Dịch vụ</a>
    <a class="nut vien" href="tinh-thuc.html">Tự chăm sóc mỗi ngày ở Tỉnh Thức</a>
  </nav>
</div></section>
'''



# Lời giới thiệu, ranh giới và câu mở từng chuyên mục con: Thầy duyệt 04/12/2026 (bản nháp Giai đoạn 2).
# Nhân Đạo đổi mục con theo chỉ dẫn mới nên chưa có chữ, chờ biên soạn.
NYD_GT = {
    'y-thuat': ('Hiểu cơ thể là nền của mọi cách chăm sóc. Ở đây tôi chia sẻ tri thức Y học cổ truyền và các phương pháp tôi đã học, mỗi phương pháp được giới thiệu đúng nguồn gốc, nguyên lý và giới hạn của nó.',
                'Không trộn Y học cổ truyền, Yoga, Ayurveda và khoa học hiện đại thành một hệ thống. Mỗi bài có nhãn nguồn gốc. Không đưa liều lượng hay công thức thảo dược để tự dùng.',
                ['Âm dương, ngũ hành, tạng phủ, khí huyết: những khái niệm nền, giải thích để hiểu chứ không để thần bí hóa.',
                 'Đường kinh, huyệt đạo, nguyên lý và cách ứng dụng có kiểm soát.',
                 'Cơ, khớp, tư thế và chức năng vận động, nhìn theo cả Y học cổ truyền lẫn giải phẫu hiện đại.',
                 'Yoga trị liệu, Naturopathy, Kinesiology, Ayurveda, khí công: mỗi phương pháp một trang giới thiệu riêng.',
                 'Hiểu tính vị thảo dược và cách ăn uống dưỡng sinh theo Y học cổ truyền.']),
    'y-hanh': ('Hiểu rồi phải làm cho đúng và an toàn. Chuyên mục này nói về nguyên tắc thực hành, cách tiếp nhận người được chăm sóc và những lúc cần dừng tay.',
               'Trang chỉ nêu nguyên tắc và cách tự chăm sóc an toàn. Kỹ thuật nghề (bấm huyệt chuyên sâu, châm cứu, tác động cột sống) chỉ dạy trong khóa học có người hướng dẫn trực tiếp. Mỗi bài gồm: Mục đích · Đối tượng phù hợp · Nguyên lý · Các bước · Lưu ý an toàn · Chống chỉ định · Khi nào cần tìm nhân viên y tế.',
               ['Lắng nghe trước khi chạm tay: hỏi, quan sát và biết điều gì nằm ngoài phạm vi của mình.',
                'Nguyên tắc chung và các động tác tự xoa bóp đơn giản, an toàn tại nhà.',
                'Tự chăm sóc vùng cổ vai gáy, lưng, gối trong đời sống hằng ngày.',
                'Bài tập nhẹ, vừa sức, có ghi rõ ai nên và ai không nên tập.',
                'Những dấu hiệu cảnh báo cần ngừng lại và đi khám, và cách chuyển người bệnh đến cơ sở y tế.']),
    'tu-duong': ('Người chăm sóc người khác cũng cần được chăm sóc từ bên trong. Ở đây tôi chia sẻ những gì mình đang tập: quan sát chính mình, giữ tâm bình tĩnh và nuôi lòng cảm thông.',
                 'Có tinh thần Phật học nhẹ nhàng nhưng đây không phải trang tôn giáo. Không thần bí hóa thiền định, không xem tu tập là điều kiện để được chữa lành. Bài có yếu tố tâm linh mang nhãn "Góc nhìn văn hóa · tâm linh".',
                 ['Quan sát hành vi của mình, điều chỉnh và chịu trách nhiệm với lựa chọn.',
                  'Nhận biết cảm xúc, nuôi sự bình tĩnh và lòng cảm thông.',
                  'Thiền và hơi thở như phương pháp chánh niệm và thư giãn. Bài tập thở có ở trang <a href="../ve-nha.html">Về Nhà</a>.',
                  'Giữ tỉnh táo để cái tôi, thành kiến hay lợi ích không chi phối việc chăm sóc.',
                  'Trách nhiệm với bản thân, gia đình, cộng đồng và người được chăm sóc.']),
    'y-duc': ('Kỹ thuật có thể học trong vài tháng, nhưng cách đối xử với người bệnh phải giữ suốt đời. Chuyên mục này bàn về chuẩn mực ứng xử và trách nhiệm nghề nghiệp.',
              'Đây là chuẩn mực riêng của Đức Nghiêm Trí, không thay thế quy định pháp luật về hành nghề. <a href="../tinh-thuc/loi-cam-ket.html">Lời cam kết</a> là lời hứa với người được chăm sóc; Mười nguyên tắc Nhân Y Đạo là chuẩn mực cho người làm nghề.',
              ['Trung thực, khiêm tốn, kiên nhẫn và tôn trọng sự sống.',
               'Nói đúng, nói đủ, không làm người bệnh sợ hãi hay hy vọng sai.',
               'Biết việc gì mình được làm, việc gì phải nhường cho bác sĩ.',
               'Bảo mật thông tin, không lợi dụng nỗi đau hay niềm tin, dám nhận sai.',
               'Bộ nguyên tắc định hướng của Đức Nghiêm Trí, đọc ngay dưới đây.']),
    'nghien-cuu': ('Kế thừa tri thức xưa cần cả lòng kính trọng lẫn tư duy phản biện. Đây là nơi tôi đối chiếu, ghi chép và hệ thống hóa những gì đang tìm hiểu.',
                   'Mỗi công trình ghi rõ trạng thái nghiên cứu. Không trình bày mô hình riêng như hệ thống đã được kiểm chứng.',
                   ['Đọc lại lý luận Y học cổ truyền bằng tư duy phản biện, bắt đầu từ sách kinh điển như <i>Hải Thượng y tông tâm lĩnh</i>.',
                    'Điều truyền thống nói gì, bằng chứng hiện có nói gì, chỗ nào còn chưa rõ.',
                    'Ghi chép kinh nghiệm thực hành, phân biệt rõ với bằng chứng khoa học.',
                    'Sách Âm dương Yoga trị liệu ứng dụng, giáo trình các khóa và tài liệu tham khảo.',
                    'Các công trình tổng hợp riêng chỉ công bố khi đã hoàn thiện và được rà soát.']),  # 13/12/2026: tạm bỏ liên kết Bản đồ năng lượng
}
MUOI_NT = [('Trung thực', 'Tôi nói đúng điều mình biết, nói rõ điều mình chưa biết, trong cả tư vấn lẫn thực hành.'),
           ('Tôn trọng', 'Người được chăm sóc là một con người trọn vẹn, không phải một ca bệnh hay một vùng đau.'),
           ('Không lợi dụng', 'Tôi không dùng nỗi đau, sự sợ hãi hay niềm tin của người bệnh để giữ họ lại hay bán thêm điều gì.'),
           ('Không hứa chữa khỏi', 'Tôi không cam kết kết quả khi không có cơ sở. Điều tôi hứa được là sự tận tâm và cẩn trọng.'),
           ('Đúng phạm vi', 'Tôi chỉ làm trong năng lực đã được đào tạo và phạm vi giấy phép hành nghề.'),
           ('Bảo mật', 'Câu chuyện, bệnh tình và hình ảnh của người được chăm sóc chỉ được chia sẻ khi họ đồng ý.'),
           ('Tôn trọng quyền quyết định', 'Tôi giải thích đủ để người bệnh tự chọn, kể cả khi họ chọn khác lời khuyên của tôi.'),
           ('Biết chuyển tuyến', 'Khi vượt quá khả năng, tôi giới thiệu người bệnh tới bác sĩ hoặc cơ sở y tế phù hợp, không giữ lại.'),
           ('Học suốt đời', 'Tôi liên tục học và cập nhật, sẵn sàng bỏ điều cũ khi có hiểu biết đúng hơn.'),
           ('Tự soi và chịu trách nhiệm', 'Tôi tự đánh giá việc mình làm, dám nhận sai, sửa sai và chịu trách nhiệm.')]
MUOI_NT_KET = 'Mười điều này không phải để tôi tự khen, mà để tự soi mỗi ngày. Nếu bạn thấy tôi chưa giữ được điều nào, xin nói với tôi.'


def nyd_muoi_nt():
    return f'''<section class="muc dai-phu" id="muoi-nguyen-tac"><div class="khung tt-doc">
  {tieu_muc('05.5', 'Y Đức', 'Mười nguyên tắc Nhân Y Đạo', lop='chu-vua', sen=False)}
  <ol class="tt-cam-ket hien-dan">{''.join(f'<li><h3>{t}</h3><span>{m}</span></li>' for t, m in MUOI_NT)}</ol>
  <p class="nghieng hien-dan" style="text-align:center;margin-top:28px">{MUOI_NT_KET}</p>
</div></section>'''


# Bài đã đăng trong từng chuyên mục Nhân Y Đạo: (link kiểu cũ, nhãn, tên, mô tả). Thêm bài: thêm một dòng.
NYD_BAI = {'y-thuat': [('y-dao/dong-ho-sinh-hoc.html', 'Dưỡng sinh · Tý Ngọ lưu chú', 'Đồng hồ sinh học cơ thể',
                        'Hiểu giờ hoạt động tạng phủ để dưỡng sinh đúng cách: 12 khung giờ, giấc ngủ, sáu nguyên tắc và lịch một ngày.')]}


def nyd_trang_con(i):
    s, t, p, h, con = NYD_CM[i]
    slug = h.split('/')[1][:-5]
    gt = NYD_GT.get(slug)
    truoc, sau = NYD_CM[i - 1] if i else None, NYD_CM[i + 1] if i + 1 < len(NYD_CM) else None
    di = ''.join(f'<a class="buoc-tiep" href="../{x[3]}"><small>{nhan}</small><b>{x[0]} · {x[1]} →</b><span>{x[2]}</span></a>'
                 for nhan, x in (('Chuyên mục trước', truoc), ('Chuyên mục tiếp', sau)) if x)
    if gt:
        mo = f'''<section class="muc"><div class="khung tt-doc hien-dan">
  <p>{gt[0]}</p>
  <div class="tt-an-toan"><b>Phạm vi và giới hạn</b><p>{gt[1]}</p></div>
</div></section>'''
    else:
        mo = f'''<section class="muc"><div class="khung tt-doc hien-dan" style="text-align:center">
  <p>Chuyên mục <b>{t}</b> đang được biên soạn. Bài viết sẽ được đăng dần sau khi Quý Nhơn duyệt.</p>
  <span class="nhan-bs">Đang biên soạn</span>
</div></section>'''
    bai = NYD_BAI.get(slug)
    if bai:
        mo += f'''<section class="muc" id="bai-viet" style="padding-top:0"><div class="khung">
  {tieu_muc(s, 'Bài viết', 'Bài đã đăng', lop='chu-vua', sen=False)}
  <div class="luoi luoi-2">{''.join(f'<a class="buoc-tiep hien-dan" href="../{h}"><small>{n}</small><b>{t} →</b><span>{m}</span></a>' for h, n, t, m in bai)}</div>
</div></section>'''
    the = ''.join(f'<div class="the hien-dan"><span class="so">{s}.{k}</span><h2 class="nyd-con">{c}</h2>'
                  + (f'<p>{gt[2][k - 1]}</p>' if gt else '') + ('<a class="kham-pha" href="#muoi-nguyen-tac">Đọc mười nguyên tắc ↓</a>' if c == 'Mười nguyên tắc Nhân Y Đạo' else DANG_BS) + '</div>' for k, c in enumerate(con, 1))
    return f'''
{chuong_dau(s, 'Nhân Y Đạo', t, NYD_DINH_VI, p, '../')}
{nyd_nav('../', s)}
{mo}
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="luoi luoi-3">{the}</div>
</div></section>
{nyd_muoi_nt() if slug == 'y-duc' else ''}
<section class="muc"><div class="khung"><div class="luoi luoi-2 nyd-di-tiep">{di}</div>
  <p class="tt-cam-ket-nho"><a href="../nyd-gt.html">← Về Nhân Y Đạo</a> · Nội dung mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
'''


# ================= THỰC HÀNH =================
TEN_NHOM = {'Đào tạo': 'Đào tạo chuyên môn', 'Cộng đồng': 'Workshop cộng đồng', 'Trực tuyến': 'Học trực tuyến'}
CT_TRANG = {'Huấn luyện viên Yoga trị liệu 100 giờ': 'yoga-tri-lieu-100h.html', 'Kỹ thuật viên xoa bóp ấn huyệt tinh hoa thực chiến': 'xoa-bop-bam-huyet.html'}  # chương trình có trang riêng
NHOM_ID = {'Đào tạo': 'dao-tao', 'Cộng đồng': 'cong-dong', 'Đạo tràng': 'dao-trang', 'Trực tuyến': 'truc-tuyen'}


LOI_DAO_TRANG = f'<p class="mo hien-dan" style="margin:4px 0 0">Chùa và đạo tràng muốn mời chương trình, xin nhắn Zalo <a href="{ZALO}" target="_blank" rel="noopener">0915.472.315</a>. Hình ảnh các buổi đã tổ chức có trong <a href="cd-nhat-ky.html#nhat-ky">Nhật ký hoạt động</a>.</p>'


# Ảnh Thầy đứng lớp, đào tạo, phụng sự: khung vàng nổi bật + chú thích (Thầy dặn 08/12/2026 "làm hình ảnh Thầy nổi bật và có chiều sâu hơn").
CHU_ANH_NHOM = {'Đào tạo': ('Đứng lớp', 'Hướng dẫn học viên thực hành xoa bóp ấn huyệt'),
                'Cộng đồng': ('Đồng hành', 'Chia sẻ cách tự chăm sóc với cộng đồng'),
                'Đạo tràng': ('Phụng sự', 'Thực hành tỉnh thức cùng đạo tràng'),
                'Trực tuyến': ('Hướng dẫn', 'Hơi thở và thiền, học ở bất cứ đâu')}


def anh_thay(anh, nhan, chu, lop=''):
    return (f'<figure class="anh-thay {lop}"><div class="anh-thay__khung"><img src="assets/img/{anh}" alt="Nguyễn Quý Nhơn (Đức Nghiêm Trí): {chu.lower()}" loading="lazy"></div>'
            f'<figcaption><small>{nhan}</small><b>Nguyễn Quý Nhơn</b><span>{chu}</span></figcaption></figure>')


def nhom_chuong_trinh():
    out = ''
    for i, (nhom, anh, phu, _) in enumerate(NHOM):
        ds = ''.join(f'<div class="the hien-dan"><span class="nhan">{noi}</span><h3 style="margin-top:14px">{t}</h3><p>{m}</p>{f'<a class="kham-pha" href="{CT_TRANG[t]}">Xem chương trình →</a><br>' if t in CT_TRANG else ''}<a class="kham-pha" href="#dang-ky" data-chon-ct="{t}">Đăng ký quan tâm →</a></div>'
                     for n, t, noi, m in CHUONG_TRINH if n == nhom)
        out += f'''<section class="muc{' dai-phu' if i % 2 else ''}" id="{NHOM_ID[nhom]}"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan"><p class="so-muc"><b>0{i+1}</b><i></i>{phu}</p><h2>{TEN_NHOM.get(nhom, nhom)}</h2>
    {anh_thay(anh, *CHU_ANH_NHOM[nhom])}</div>
  <div class="luoi" style="gap:16px">{ds}{LOI_DAO_TRANG if nhom == 'Đạo tràng' else ''}</div>
</div></section>'''
    return out


PL_LA = ('<svg class="pl-la" viewBox="0 0 32 24" aria-hidden="true"><path d="M16 22C15 12 9 5 2 4c0 9 6 16 14 18z" fill="#6E9F4F"/>'
         '<path d="M16 22c1-10 7-17 14-18 0 9-6 16-14 18z" fill="#8DBA62"/><path d="M16 22V10" stroke="#4E7F3A" stroke-width="1.2"/></svg>')
PL_GACH = ('<svg class="pl-gach" viewBox="0 0 300 20" aria-hidden="true"><path d="M4 14C80 2 220 2 296 14" fill="none" stroke="#C99A3F" stroke-width="2.4" stroke-linecap="round"/></svg>')
PL_SEN = ('<svg class="pl-sen" viewBox="0 0 120 60" aria-hidden="true" fill="none" stroke="#C99A3F" stroke-width="2">'
          '<path d="M60 56C50 44 50 22 60 6c10 16 10 38 0 50z"/><path d="M60 56C44 52 32 38 30 20c16 4 28 18 30 36z"/>'
          '<path d="M60 56c16-4 28-18 30-36-16 4-28 18-30 36z"/><path d="M60 56C40 58 22 50 12 36c18-2 36 6 48 20z"/>'
          '<path d="M60 56c20 2 38-6 48-20-18-2-36 6-48 20z"/></svg>')


HV_ICON = {
    'he-thong': '<path d="M32 50c-7-7-7-19 0-28 7 9 7 21 0 28z"/><path d="M32 50c-11-2-17-11-17-21 8 2 15 9 17 21zM32 50c11-2 17-11 17-21-8 2-15 9-17 21z"/><path d="M12 52h40"/>',
    'thuc-hanh': '<circle cx="32" cy="14" r="5"/><path d="M32 20c-6 0-9 6-9 13M32 20c6 0 9 6 9 13M23 33c-4 3-5 7-1 9M41 33c4 3 5 7 1 9"/><path d="M12 47c8-5 32-5 40 0-8 6-32 6-40 0z"/>',
    'dong-hanh': '<circle cx="22" cy="20" r="5"/><circle cx="42" cy="20" r="5"/><circle cx="32" cy="16" r="5"/><path d="M10 48c0-9 5-15 12-15M54 48c0-9-5-15-12-15M20 50c0-10 5-17 12-17s12 7 12 17"/>',
    'toan-dien': '<path d="M32 52S12 40 12 25a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 15-20 27-20 27z"/>',
    'lan-toa': '<path d="M32 54V26"/><path d="M32 34c-10 0-16-6-16-16 10 0 16 6 16 16zM32 28c0-10 6-16 16-16 0 10-6 16-16 16z"/>',
    'sach': '<path d="M32 18c-6-4-14-5-22-4v34c8-1 16 0 22 4 6-4 14-5 22-4V14c-8-1-16 0-22 4zM32 18v34"/>',
    'tim': '<path d="M32 52S12 40 12 25a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 15-20 27-20 27z"/>',
}
HV_GIA_TRI = [('he-thong', 'Học tập có hệ thống', 'Theo lộ trình khóa học'), ('thuc-hanh', 'Thực hành thực tế', 'Dễ hiểu, dễ áp dụng'),
              ('dong-hanh', 'Đồng hành cùng bạn', 'Cộng đồng tích cực'), ('toan-dien', 'Phát triển toàn diện', 'Thân – Tâm – Trí'),
              ('lan-toa', 'Lan tỏa giá trị', 'Sống khỏe, sống thiện')]
# 10/12/2026 Thầy: Học viện chỉ hiện 4 mục chính; các mục khác vào Thư mục tạm (hv-tam.html).
HV_THE = [('hv-the-1', 'Đào tạo Yoga trị liệu', 'Huấn luyện viên Yoga trị liệu 100H', 'yoga-tri-lieu-100h.html'),
          ('hv-the-3', 'Đào tạo chăm sóc sức khỏe YHCT', 'Xoa bóp bấm huyệt Y học cổ truyền', 'xoa-bop-bam-huyet.html'),
          ('hv-the-2', 'Khóa học online', 'Học mọi lúc, ở bất cứ đâu', 'hv-online.html'),
          ('hv-the-4', 'Sách và tài liệu', 'Sách, giáo trình, tài liệu', 'hv-sach.html')]


def hv_icon(k):
    return f'<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{HV_ICON[k]}</svg>'


def hv_anh(ten, alt='', rong='640', cao='156', lop=''):
    return (f'<picture><source type="image/webp" srcset="assets/img/hoc-vien/{ten}.webp">'
            f'<img class="{lop}" src="assets/img/hoc-vien/{ten}.jpg" alt="{alt}" width="{rong}" height="{cao}" loading="lazy" decoding="async"></picture>')


HV_BIA = f'''<section class="pl-bia hv-bia">
  <picture class="pl-bia__anh"><source media="(max-width:760px)" type="image/webp" srcset="assets/img/hoc-vien/hv-bia-dt.webp"><source media="(max-width:760px)" srcset="assets/img/hoc-vien/hv-bia-dt.jpg"><source type="image/webp" srcset="assets/img/hoc-vien/hv-bia.webp"><img src="assets/img/hoc-vien/hv-bia.jpg" alt="Người đọc sách bên hiên nhà gỗ cạnh hồ, núi xa mờ sương" width="1800" height="478" fetchpriority="high"></picture>
  <div class="khung pl-bia__chu">
    {PL_SEN}
    <h1 class="pl-bia__ten hv-bia__ten">Học viện<span class="an"> Sức khỏe Tỉnh thức</span></h1>
    <p class="hv-bia__ba">Tri thức tỉnh thức · Thực hành sâu sắc · Chuyển hóa bền vững</p>
    {PL_GACH}
    <p class="pl-bia__dan">Nơi bạn khám phá, học hỏi và thực hành những giá trị Pháp Lành để chăm sóc sức khỏe toàn diện Thân – Tâm – Trí.</p>
    <div class="pl-bia__nut"><a class="pl-nut pl-nut--xanh" href="#kham-pha-hv">{hv_icon('sach')}Khám phá các khóa học <span aria-hidden="true">→</span></a></div>
  </div>
</section>
<section class="khung hv-gia-tri">{''.join(f'<div class="hv-gia-tri__o">{hv_icon(k)}<b>{t}</b><small>{m}</small></div>' for k, t, m in HV_GIA_TRI)}</section>
<section class="pl-band" id="kham-pha-hv"><div class="khung">
  <h2 class="pl-tieu"><i></i>Khám phá Học viện<i></i></h2><p class="pl-dan giua">Nhiều hình thức học tập, phù hợp với mỗi nhu cầu.</p>
  <div class="hv-the">{''.join(f'<a class="hv-the__o" href="{h}">{hv_anh(a)}<span class="hv-the__chu"><b>{t}</b><small>{m}</small><i aria-hidden="true">→</i></span></a>' for a, t, m, h in HV_THE)}</div>
</div></section>
<section class="pl-band" style="padding-top:0"><div class="khung"><div class="hv-loi">
  <blockquote class="hv-loi__cau"><p>“Học để hiểu, thực hành để chuyển hóa, và lan tỏa để cùng sống an lành.”</p><footer>— Đức Nghiêm Trí —</footer></blockquote>
  <div class="hv-loi__bon">{''.join(f'<span>{hv_icon(k)}<b>{t}</b></span>' for k, t in [('sach', 'Học hỏi'), ('he-thong', 'Thực hành'), ('tim', 'Chuyển hóa'), ('dong-hanh', 'Lan tỏa')])}</div>
  {hv_anh('hv-sen', '', '520', '237', 'hv-loi__sen')}
</div></div></section>'''


import os as _os_as
AS_DIR = pathlib.Path(__file__).parent / 'noi-dung' / '84-asana'


def as_thieu(a):
    """84 Asana: phần còn thiếu để hồ sơ được công khai (an toàn trước tiên). Rỗng = đủ điều kiện. Xem HUONG-DAN.md."""
    t = []
    for k, ten in (('slug', 'slug'), ('sanskrit_name', 'tên Sanskrit chuẩn hóa'), ('vietnamese_name', 'tên tiếng Việt')):
        if not (a.get(k) or '').strip():
            t.append(ten)
    if a.get('reconstruction_status') != 'verified':
        t.append('reconstruction_status = verified (hình thái)')
    if a.get('classification_status') != 'verified' or not a.get('primary_domain') or not a.get('levels'):
        t.append('phân loại đã xác minh (classification_status, primary_domain, levels)')
    xm = a.get('verification') or {}
    for k in ('b1_ten_goc', 'b2_mo_ta_van_ban', 'b4_hinh_thai', 'b5_yeu_cau_van_dong', 'b6_cap_do', 'b7_than_tam_tri', 'b8_an_toan', 'b9_bien_tap_duyet'):
        if not xm.get(k):
            t.append(f'bước xác minh {k}')
    at = a.get('safety') or {}
    if not (at.get('contraindications') or at.get('precautions')):
        t.append('chống chỉ định / thận trọng')
    if not at.get('stop_signs'):
        t.append('dấu hiệu cần dừng')
    if not (a.get('review') or {}).get('reviewer'):
        t.append('người duyệt')
    return t


def _AS_CO_CONG():
    """84 Asana: chỉ mở cổng ở Thực hành, Học viện và cho Google vào khi đã có ít nhất một hồ sơ được công khai (đặc tả kiểm toán của Thầy 11/12/2026)."""
    if _os_as.environ.get('NQN_XEM_THU') == '1':
        return False
    d = json.loads((AS_DIR / 'asana.json').read_text(encoding='utf-8'))
    return any(a.get('publication_status') == 'published' and not as_thieu(a) for a in d['asana'])


HV_PHAP_LY = 'Chương trình giáo dục sức khỏe của Đức Nghiêm Trí, không phải cơ sở giáo dục nghề nghiệp hay đại học được cấp phép.'  # câu Thầy chốt 04/12/2026
# 11/12/2026 Thầy: Học viện dạng trang cổng. Bìa + giá trị cũ (HV_BIA) vào Thư mục tạm; Khóa học online, Sách và sản phẩm, Đăng ký học thành trang con.
# Cấu trúc V2 (Thầy duyệt 11/12/2026): Học viện = trụ Sống tỉnh thức (học sâu). Giới thiệu là đoạn mở đầu trang;
# Chương trình = hai khóa đào tạo; Nền tảng nghề = Nhân Y Đạo (giữ địa chỉ /nhan-y-dao/…); Giảng viên dẫn tới bằng cấp, chứng nhận.
# "Lộ trình học" chưa có nội dung Thầy duyệt nên chưa hiện cổng (không để trang rỗng công khai).
HV_CONG = [('yoga-tri-lieu-100h.html', 'cong-kg/yoga-tri-lieu', '', 'Yoga trị liệu 100H', 'Đào tạo huấn luyện viên Yoga trị liệu'),
           ('xoa-bop-bam-huyet.html', 'cong-kg/yhct', '', 'Xoa bóp bấm huyệt', 'Đào tạo kỹ thuật viên theo Y học cổ truyền'),
           # ('hv-online.html', ...) Khóa học online: ẩn tới khi có lớp thật (Thầy 17/12/2026)
           ('nyd-gt.html', 'cong-kg/nen-tang-nghe', '', 'Nền tảng nghề', 'Nhân Y Đạo · Y Đức · Mười nguyên tắc'),
           ('chung-nhan.html', 'cong-kg/giang-vien', '', 'Giảng viên', 'Học tập, chứng chỉ, giấy phép hành nghề'),
           ('hv-sach.html', 'cong-kg/thu-vien', '', 'Tài liệu học tập', 'Sách, giáo trình, tài liệu đồng hành'),
           ('hv-dang-ky.html', 'cong-kg/online', '', 'Đăng ký khóa học', 'Giữ chỗ cho khóa học bạn quan tâm')]
if _AS_CO_CONG():  # Thầy giao 11/12/2026: lối vào 84 Asana, chỉ mở khi đã có tư thế được duyệt
    HV_CONG.insert(6, ('phap-lanh/84-asana.html', 'asana/cong', '', 'Nền tảng 84 Asana', 'Góc nghiên cứu tư thế cổ điển cho HLV'))
thuc_hanh = cong_trang('Học viện Sức khỏe Tỉnh thức', 'Học viện', HV_CONG, 'hv-tam.html',
    mo=f'Mỗi chương trình đều đã tổ chức thực tế. Lịch, học phí báo theo từng khóa · Zalo <a href="{ZALO}" target="_blank" rel="noopener">0915.472.315</a>',
    them=f'<p class="nho giua" style="text-transform:none;letter-spacing:.04em;margin-top:28px">{HV_PHAP_LY}</p>\n  ')
hv_online = f'''
{chuong_dau('·', 'Học viện', 'Khóa học online', 'Học mọi lúc, ở bất cứ đâu', 'bài học theo lộ trình, hỏi đáp, tài liệu đồng hành.')}
<section class="muc" id="hoc-online" style="padding-top:20px"><div class="khung">
  {bia_tranh('hoc-online', 'Tranh Học trực tuyến: Học mọi lúc, ở bất cứ đâu. Góc học bên hiên tre với laptop, sách, cốc trà và thảm tập, đèn lồng sen, núi rừng lúc bình minh; ba biểu tượng Bài học theo lộ trình, Hỏi đáp trực tiếp, Tài liệu đồng hành và nút Đăng ký thành viên', 'Học trực tuyến · Học mọi lúc, ở bất cứ đâu',
    vung=[('hv-tam.html#truc-tuyen', 'Bài học theo lộ trình', 26.5, 51.8, 14.5, 14.5), (ZALO, 'Hỏi đáp trực tiếp', 44.5, 51.8, 14.5, 14.5), ('hv-sach.html#sach', 'Tài liệu đồng hành', 62.5, 51.8, 14.5, 14.5), ('dang-ky.html', 'Đăng ký thành viên', 30, 69.2, 42, 7.2)],
    them=f"""<p class="mo">Lớp học trực tuyến của Học viện Sức khỏe Tỉnh thức đang được chuẩn bị: bài học theo lộ trình, hỏi đáp, tài liệu. Bạn đăng ký thành viên để nhận tin khi lớp mở.</p>
      <ul class="ho-ba">{''.join(f'<li><a href="{h}"{x}>{bt(b, "bt")}<span>{t}</span></a></li>' for h, b, t, x in [('hv-tam.html#truc-tuyen', 'sach', 'Bài học theo lộ trình', ''), (ZALO, 'zalo', 'Hỏi đáp trực tiếp', ' target="_blank" rel="noopener"'), ('hv-sach.html#sach', 'sach', 'Tài liệu đồng hành', '')])}</ul>
      <div class="nhom-nut" style="justify-content:center"><a class="nut" href="dang-ky.html">Đăng ký thành viên →</a></div>""",
    the='h2', ma='hoc-online-tieu-de', lop='bia-tranh--trong')}
</div></section>
'''
dang('Học viện', '2026-12-11', 'Sách và tài liệu', 'Sách Âm dương Yoga trị liệu ứng dụng, giáo trình và tài liệu đồng hành cùng người học.', 'hv-sach.html', 'cong-kg/thu-vien.webp', 'cong-kg/thu-vien.jpg')
hv_sach = f'''
{chuong_dau('·', 'Học viện', 'Tài liệu học tập', 'Học để hiểu', 'sách, giáo trình và tài liệu đồng hành cùng người học.')}
<section class="muc dai-phu" id="sach"><div class="khung hai-cot" style="align-items:center">
  <div class="hien-dan"><div class="the-sach">{bia_sach()}<div><p class="so-muc"><b>02</b><i></i>Sách</p><h2 style="font-size:clamp(26px,3vw,36px)">Âm dương Yoga trị liệu ứng dụng</h2><p class="mo">Tư duy âm dương của Y học cổ truyền gặp thực hành Yoga trị liệu.</p></div></div></div>
  <div class="hien-dan"><p>Cuốn sách đầu tay của Quý Nhơn, đã ra mắt, cũng là tài liệu nền cho các khóa Yoga trị liệu. Sách, tài liệu và ghi chép khác được sắp xếp dần trong <a href="tinh-thuc/thu-vien.html">Thư viện tỉnh thức</a>.</p><div class="nhom-nut"><a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi mua sách qua Zalo</a></div></div>
</div></section>
'''
hv_dang_ky = f'''
{chuong_dau('·', 'Học viện', 'Đăng ký khóa học', 'Giữ chỗ cho bạn', 'Điền vài dòng, tôi sẽ liên hệ lại.')}
<section class="muc dai-phu" id="dang-ky"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan">
    <p class="so-muc"><b>·</b><i></i>Đăng ký</p><h2>Để lại số điện thoại, tôi gọi lại</h2>
    <p class="mo">Điền vài dòng, tôi sẽ liên hệ lại để trao đổi về chương trình phù hợp với thể trạng và thời gian của bạn.</p>
  </div>
  <form class="form the hien-dan" data-dang-ky-hoc>
    <label>Họ và tên<input name="ho_ten" required maxlength="80" autocomplete="name"></label>
    <label>Số điện thoại / Zalo<input name="dien_thoai" type="tel" inputmode="tel" required maxlength="20" autocomplete="tel"></label>
    <label>Chương trình quan tâm<select name="chuong_trinh" required><option value="">Chọn chương trình</option>{''.join(f'<option>{t}</option>' for n, t, noi, m in CHUONG_TRINH)}<option>Chưa biết, cần tư vấn</option></select></label>
    <label>Lời nhắn (không bắt buộc)<textarea name="ghi_chu" rows="3" maxlength="300" placeholder="Xin không ghi bệnh lý ở đây"></textarea></label>
    <input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" hidden>
    <label class="dk__dong-y"><input type="checkbox" name="dong_y" required><span>Tôi đồng ý để Nguyễn Quý Nhơn lưu các thông tin trên và liên hệ lại với tôi. <a href="quyen-rieng-tu.html">Quyền riêng tư</a></span></label>
    <button class="nut" type="submit">Gửi đăng ký</button>
    <p class="thong-bao" role="status"></p>
    <p>Hoặc <a href="{ZALO}" target="_blank" rel="noopener">nhắn Zalo</a> · <a href="tel:0915472315">gọi 0915.472.315</a></p>
  </form>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung tt-doc" style="text-align:center">
  <p class="nho" style="letter-spacing:.08em;text-transform:none">{HV_PHAP_LY}</p>
</div></section>
'''

# ================= THƯ MỤC TẠM (Thầy 10/12/2026) =================
# Mỗi menu chỉ hiện các mục chính; những mục khác gom vào một trang "Thư mục tạm" để Thầy xem xét.
# Trang tạm giữ nguyên nội dung cũ, không đưa vào sitemap và tìm kiếm (noindex).
def dau_tam(khu):
    return chuong_dau('·', khu, 'Thư mục tạm', 'Những mục đang chờ Quý Nhơn xem xét', 'Nội dung vẫn giữ nguyên, tạm chưa hiện ở menu chính.')


# 11/12/2026 Thầy: menu Chăm sóc đổi tên "Sức khỏe", 5 cổng Chăm sóc · Dưỡng sinh · Sản phẩm · Thư viện · Thải độc.
# Sản phẩm lấy nội dung cũ (phần chính + "Đọc toàn văn"); mục chưa có nội dung ghi "Đang biên soạn", không viết thay Thầy.
# Nhân Y Đạo (nyd-gt.html) không còn là cổng, vẫn mở từ "Hành trình Y Đạo" ở Không gian và từ Thư mục tạm.
# Cấu trúc V2 (Thầy duyệt 11/12/2026): Sức khỏe = trụ Biết chăm sóc (được chăm sóc). Hai trang Chăm sóc gộp làm một
# (cham-soc.html là gốc, sk-cham-soc chuyển 301); Thải độc nằm trong Chăm sóc sức khỏe; Thư viện bài thuốc gộp vào Tri thức sức khỏe.
# Lệnh tinh giản 13/12/2026 (Thầy duyệt GĐ C): Sản phẩm và Thải độc rời cổng Sức khỏe (trang vẫn giữ, Sản phẩm có lối nhỏ ở chân trang,
# Thải độc là dịch vụ có điều kiện bên trong Chăm sóc sức khỏe). Bốn cổng theo chỉ đạo Đại tái kiến tạo: Kiến thức · Nhân Y Đạo · Chăm sóc trực tiếp · Đặt lịch.
# Dưỡng sinh (kệ đường mía, atiso…) cũng rời cổng; các bài dưỡng sinh sẽ vào Thư viện thực hành ở giai đoạn di chuyển nội dung.
SK_CONG = [('tinh-thuc/thu-vien.html', 'cong-kg/thu-vien', '', 'Thư viện', 'Mọi bài đọc ở một nơi'),
           ('nyd-gt.html', 'cong-kg/hanh-trinh', '', 'Nhân Y Đạo', 'Triết lý và đạo đức nghề chăm sóc'),
           ('cham-soc.html', 'cong-kg/cham-soc', '', 'Chăm sóc trực tiếp', 'Xoa bóp bấm huyệt · Yoga trị liệu'),
           ('dat-lich.html', 'cong-kg/yhct', '', 'Đặt lịch', 'Gửi nhu cầu qua Zalo, hẹn giờ trước khi đến')]
SK_CONG_CU = []  # (để dành) Dưỡng sinh sk-duong-sinh.html, Thảo dược và sản phẩm sk-san-pham.html
y_dao = cong_trang('Sức khỏe', 'Bốn cánh cổng sức khỏe', SK_CONG, 'nyd-tam.html', mo='Biết chăm sóc · hiểu đúng và được chăm sóc khi cần.')


def sk_muc(ds):
    """Thanh mục nhỏ đầu trang con Sức khỏe: ds = [(id, tên)]."""
    return '<nav class="tt-nav" aria-label="Các mục trong trang"><div class="khung">' + ''.join(f'<a href="#{k}"><span>{i:02d}</span>{t}</a>' for i, (k, t) in enumerate(ds, 1)) + '</div></nav>'


def sk_cho(ma, so, ten, dong=''):
    """Mục chưa có nội dung Thầy duyệt: tên + Đang biên soạn."""
    return (f'<section class="muc{" dai-phu" if int(so) % 2 == 0 else ""}" id="{ma}"><div class="khung tt-doc hien-dan" style="text-align:center">'
            f'<p class="so-muc" style="justify-content:center"><b>{so}</b><i></i>{ten}</p><h2>{ten}</h2>'
            + (f'<p class="mo">{dong}</p>' if dong else '') + f'{DANG_BS}</div></section>')


def sk_sp(the, so):
    """Sản phẩm cũ đặt vào trang Sức khỏe: đổi số mục cũ (06.x) thành số trong trang."""
    return '<section class="muc sp-muc"><div class="khung">' + re.sub(r'<p class="so-muc"><b>06\.\d</b><i></i>Sản phẩm</p>', f'<p class="so-muc"><b>{so}</b><i></i>Sản phẩm</p>', the) + '</div></section>'


SK_AN_TOAN = ('<section class="muc"><div class="khung tt-doc hien-dan"><div class="tt-an-toan"><b>Lưu ý</b><p>Nội dung mang tính chia sẻ, '
              'không thay thế chẩn đoán và điều trị y khoa. Người đang mang thai, có bệnh mạn tính hoặc đang dùng thuốc, xin hỏi ý kiến thầy thuốc trước.</p></div></div></section>')

sk_cham_soc = f'''
{chuong_dau('·', 'Sức khỏe', 'Chăm sóc', 'Lắng nghe trước, rồi mới chọn cách chăm sóc phù hợp.', 'Chăm sóc trực tiếp tại phòng 5/5/3 Lê Lợi, Quảng Ngãi.')}
{sk_muc([('da-thong-kinh-lac', 'Đả thông kinh lạc'), ('xoa-bop-bam-huyet', 'Xoa bóp bấm huyệt')])}
{sk_cho('da-thong-kinh-lac', '01', 'Đả thông kinh lạc')}
{sk_cho('xoa-bop-bam-huyet', '02', 'Xoa bóp bấm huyệt', DICH_VU[0][1])}
<section class="muc"><div class="khung"><div class="luoi luoi-2">
  <a class="buoc-tiep hien-dan" href="dat-lich.html"><small>Phòng chăm sóc sức khỏe · Quảng Ngãi</small><b>Đặt lịch sức khỏe →</b><span>Hỏi giờ hẹn và chi phí qua Zalo trước khi đến.</span></a>
  <a class="buoc-tiep hien-dan" href="cham-soc.html"><small>Dịch vụ</small><b>Các cách chăm sóc khác →</b><span>Đả thông kinh lạc, ngâm chân, xông hơi, Yoga trị liệu, hướng dẫn lối sống.</span></a>
</div></div></section>
{SK_AN_TOAN}
'''
sk_duong_sinh = f'''
{chuong_dau('·', 'Sức khỏe', 'Dưỡng sinh', 'Ăn uống có hiểu biết', 'chăm sóc có phương pháp, sống thuận tự nhiên.')}
{GDS_LOI}
{sk_muc([('duong-mia', 'Đường mía'), ('ha-thu-o', 'Hà thủ ô'), ('atiso-do', 'Atiso đỏ')])}
{sk_sp(SP_DUONG_MIA, '01')}
{sk_cho('ha-thu-o', '02', 'Hà thủ ô')}
{sk_sp(SP_ATISO, '03')}
{SK_AN_TOAN}
'''
sk_san_pham = f'''
{chuong_dau('·', 'Sức khỏe', 'Thảo dược và sản phẩm', 'Từ thảo dược quen thuộc', 'dùng trong chăm sóc hằng ngày, không phải thuốc chữa bệnh.')}
{sk_muc([('ruou-xoa-bop', 'Rượu xoa bóp'), ('duong-mia', 'Đường mía'), ('atiso-do', 'Siro Atiso đỏ')])}
{sk_sp(SP_RUOU, '01')}
{sk_sp(SP_DUONG_MIA, '02')}
{sk_sp(SP_ATISO, '03')}
{SK_AN_TOAN}
'''
sk_thu_vien = f'''
{chuong_dau('·', 'Sức khỏe', 'Thư viện', 'Bài thuốc Y học cổ truyền', 'để hiểu và tham khảo, dùng thuốc cần có thầy thuốc chỉ định.')}
{sk_muc([('bo-khi-quyet', 'Bổ khí quyết'), ('dau-da-day', 'Hỗ trợ đau dạ dày')])}
{sk_cho('bo-khi-quyet', '01', 'Bài thuốc Bổ khí quyết')}
{sk_cho('dau-da-day', '02', 'Bài thuốc hỗ trợ các chứng đau dạ dày')}
{SK_AN_TOAN}
'''
sk_thai_doc = f'''
{chuong_dau('·', 'Sức khỏe', 'Thải độc', 'Thanh lọc nhẹ nhàng', 'thuận theo cơ thể, không ép buộc.')}
{GOI_CHON}
{sk_sp(SP_THANH_LOC, '01')}
{sk_sp(SP_GAN_RUOT, '02')}
{SK_AN_TOAN}
'''
SK_SP_DS = f'''<section class="muc" id="san-pham"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan"><p class="so-muc"><b>·</b><i></i>Sản phẩm dưỡng sinh</p><h2>Từ thảo dược quen thuộc</h2><p class="mo">Sản phẩm dùng trong chăm sóc hằng ngày, không phải thuốc chữa bệnh. Xin hỏi trực tiếp về thành phần và cách dùng.</p></div>
  <div class="hien-dan"><ul class="ds">{''.join(f'<li><a href="sk-san-pham.html#ruou-xoa-bop">{t} · xem chi tiết ↓</a></li>' if t.startswith('Cốt Lạc') else f'<li><a href="sk-san-pham.html#duong-mia">{t} · xem chi tiết ↓</a></li>' if t.startswith('Đường mía') else f'<li><a href="sk-san-pham.html#atiso-do">{t} · xem chi tiết ↓</a></li>' if t.startswith('Siro Atiso') else f'<li>{t}</li>' for t in SAN_PHAM)}</ul><div class="nhom-nut"><a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi qua Zalo</a></div></div>
</div>
</section>
'''
nyd_tam = f'''
{dau_tam('Sức khỏe')}
{loi_nhanh('', 'Sức khỏe', 'Các mục cũ', 'Nhân Y Đạo, dịch vụ, đặt lịch và kiến thức Y học cổ truyền.', [
    ('nyd-gt.html', 'Nhân Y Đạo', 'Lấy nhân làm gốc, lấy y làm phương tiện, lấy đạo làm đường hành.', ''),
    ('y-dao/y-thuat.html', 'Kiến thức Y học cổ truyền', 'Kinh lạc, huyệt đạo, đồng hồ sinh học.', '')])}
{NYD_CHAM_SOC}
{SK_SP_DS}
'''


hv_tam = f'''
{dau_tam('Học viện')}
{HV_BIA}
<nav class="tt-nav" aria-label="Các nhóm chương trình"><div class="khung">{''.join(f'<a href="#{NHOM_ID[n]}"><span>{i:02d}</span>{n}</a>' for i, (n, *_ ) in enumerate(NHOM, 1))}</div></nav>
<section class="muc" style="padding-bottom:0"><div class="khung tt-doc" style="text-align:center;max-width:1000px">
  <h2 class="hien-dan" style="font-size:clamp(26px,3.4vw,38px);margin:0">Bốn con đường học</h2>
  {duong_di([(f'#{NHOM_ID[n]}', ic, TEN_NHOM.get(n, n), phu) for (n, _, phu, _), ic in zip(NHOM, ['sach', 'nguoi', 'sen', 'mat'])])}
  <p class="mo">Mỗi chương trình đều đã tổ chức thực tế. Lịch, học phí báo theo từng khóa · Zalo <a href="{ZALO}" target="_blank" rel="noopener">0915.472.315</a></p>
  <p class="nho" style="margin-top:18px;letter-spacing:.08em;text-transform:none">{HV_PHAP_LY}</p>
</div></section>
{nhom_chuong_trinh().replace('href="#dang-ky"', 'href="hv-dang-ky.html#dang-ky"')}
'''

# ================= KHÓA HLV YOGA TRỊ LIỆU 100H (Thầy gửi 08/12/2026, nguyên văn bài "Nhật ký đào tạo") =================
# Trang riêng /hoc-vien/yoga-tri-lieu-100h/. Ảnh đầu trang là nguyên poster (đã thay huy hiệu BSN), có mặt Thầy (Thầy chốt 08/12/2026 cho trang khóa học).
# Đổi duy nhất: "Giảng dạy và hướng dẫn: Thầy Nhơn" ghi theo tên trên web "Nguyễn Quý Nhơn (Đức Nghiêm Trí)".
YT_TEN = 'yoga-tri-lieu-100h.html'  # địa chỉ thật /hoc-vien/yoga-tri-lieu-100h/
YT_CT = 'Huấn luyện viên Yoga trị liệu 100H'
YT_DAN = ['Từ HLV Yoga nền tảng đến người đồng hành hỗ trợ chăm sóc và phục hồi sức khỏe.',
          'Ngày 16/07/2026, tại Đà Nẵng, chương trình đào tạo Huấn luyện viên Yoga trị liệu 100 giờ – tích hợp Y học cổ truyền và Y học tự nhiên được triển khai với định hướng nâng cấp năng lực chuyên môn cho những người đã tốt nghiệp chương trình HLV Yoga 200H nền tảng.',
          'Đây không đơn thuần là một khóa học bổ sung thêm các tư thế Yoga hay kỹ thuật hướng dẫn vận động. Chương trình hướng đến một cách tiếp cận sâu hơn: hiểu cơ thể, nhận diện những giới hạn chức năng, xây dựng phương pháp vận động phù hợp và biết cách đồng hành hỗ trợ sức khỏe cho từng đối tượng.']
YT_VI_SAO = ['Yoga ngày càng được ứng dụng rộng rãi trong chăm sóc sức khỏe. Tuy nhiên, giữa việc hướng dẫn một lớp Yoga thông thường và việc đồng hành với người có vấn đề về sức khỏe là hai phạm vi chuyên môn khác nhau.',
             'Một HLV Yoga có thể hướng dẫn tốt các tư thế, nhưng khi gặp học viên có đau cổ vai gáy, hạn chế vận động, đau lưng, mất cân bằng cơ thể hoặc thể trạng đặc biệt, người hướng dẫn cần có thêm kiến thức về giải phẫu chức năng, đánh giá vận động và nguyên tắc điều chỉnh bài tập.',
             'Vì vậy, việc nâng cấp từ HLV Yoga 200H lên hướng chuyên sâu Yoga trị liệu là một bước phát triển chuyên môn đáng quan tâm đối với những người muốn đi xa hơn trong lĩnh vực chăm sóc sức khỏe.']
YT_DINH_HUONG = [
    ('Yoga trị liệu và phục hồi', ['Hiểu nguyên tắc vận động an toàn.', 'Ứng dụng Yoga trong hỗ trợ các vấn đề cơ xương khớp.',
                                   'Điều chỉnh tư thế và bài tập theo khả năng của từng người.', 'Xây dựng lộ trình thực hành phù hợp với thể trạng.']),
    ('Y học cổ truyền ứng dụng', ['Nhận thức về kinh lạc và khí huyết.', 'Nguyên lý âm dương trong chăm sóc sức khỏe.',
                                  'Dưỡng sinh và vận động theo quan điểm Y học cổ truyền.', 'Kết hợp các nguyên tắc chăm sóc cơ thể thuận tự nhiên.']),
    ('Y học tự nhiên – Naturopathy', ['Dinh dưỡng và lối sống lành mạnh.', 'Vai trò của nghỉ ngơi, vận động và phục hồi tự nhiên.',
                                      'Hướng dẫn những thói quen chăm sóc sức khỏe chủ động.', 'Nhận thức về sự phối hợp giữa thân thể, tinh thần và môi trường sống.']),
    ('Giải phẫu chức năng ứng dụng', ['Hiểu cấu trúc và chức năng vận động của cơ thể.', 'Nhận biết những hạn chế vận động cơ bản.',
                                      'Hiểu mối liên hệ giữa cơ, khớp và tư thế.', 'Thiết kế bài tập phù hợp, có kiểm soát và có mục tiêu.']),
    ('Phương pháp huấn luyện và xây dựng lộ trình', ['Quan sát và đánh giá khả năng vận động.', 'Lựa chọn bài tập phù hợp.',
                                                    'Thiết kế chương trình Yoga cá nhân và nhóm.', 'Theo dõi tiến trình và điều chỉnh thực hành.']),
]
YT_KHAC = ['Hiểu cơ thể trước khi lựa chọn bài tập.', 'Hiểu nguyên nhân và giới hạn vận động trước khi điều chỉnh.',
           'Biết lựa chọn phương pháp phù hợp thay vì áp dụng một bài tập cho tất cả mọi người.',
           'Biết khi nào có thể hướng dẫn vận động và khi nào cần chuyển người tập đến cơ sở y tế hoặc chuyên gia phù hợp.']
YT_DOI_TUONG = ['Người đã tốt nghiệp HLV Yoga 200H nền tảng.', 'HLV Yoga đang giảng dạy và muốn nâng cấp kiến thức chuyên môn.',
                'Người có định hướng phát triển Yoga trị liệu và phục hồi chức năng vận động.',
                'Người muốn tích hợp kiến thức Y học cổ truyền và chăm sóc sức khỏe tự nhiên vào hoạt động hướng dẫn Yoga.',
                'Người mong muốn phát triển con đường nghề nghiệp theo hướng chăm sóc sức khỏe chuyên sâu.']
YT_NANG_LUC = ['Hiểu và vận dụng kiến thức giải phẫu chức năng trong hướng dẫn Yoga.', 'Thiết kế bài tập phù hợp với thể trạng và khả năng vận động.',
               'Ứng dụng nguyên tắc Yoga trị liệu trong chăm sóc sức khỏe.', 'Kết hợp kiến thức Y học cổ truyền và Y học tự nhiên trong tư vấn lối sống.',
               'Xây dựng chương trình thực hành cá nhân hóa.', 'Nhận biết giới hạn chuyên môn và phối hợp với nhân viên y tế khi cần thiết.']
YT_LUU_Y = 'Những năng lực này là định hướng đào tạo; phạm vi hành nghề thực tế phụ thuộc vào trình độ, chứng chỉ, quy định chuyên môn và điều kiện pháp lý tương ứng. Yoga trị liệu không thay thế chẩn đoán hoặc điều trị y khoa.'
YT_THONG_TIN = [('Tên chương trình', 'Huấn luyện viên Yoga trị liệu 100H.'), ('Định hướng', 'Tích hợp Y học cổ truyền và Y học tự nhiên.'),
                ('Giảng dạy và hướng dẫn', 'Nguyễn Quý Nhơn (Đức Nghiêm Trí).'),
                ('Thời gian khai giảng', 'K01: 16/07/2026 · K02: tháng 01/2027.'), ('Lịch học K02', 'Lý thuyết online buổi tối, thực hành ngày Chủ nhật.'), ('Học phí K02', 'Chỉ từ 14 triệu đồng/học viên · tối đa 7 học viên.'), ('Nơi học', 'Greenlife Yoga &amp; Thiền, 52 Hà Văn Tính, Liên Chiểu, Đà Nẵng.'), ('Đối tượng', 'Học viên đã tốt nghiệp HLV Yoga 200H nền tảng.'),
                ('Chương trình', '50 giờ Yoga trị liệu và vận động phục hồi, 50 giờ kỹ năng chăm sóc sức khỏe ứng dụng Y học cổ truyền.'), ('Quyền lợi', 'Chứng nhận hoàn thành khóa học của Học viện Sức khỏe Tỉnh thức. Chứng nhận Yoga Alliance 100H cấp riêng. Lớp nhỏ. Thực hành trực tiếp có hướng dẫn. Lý thuyết online, học tại nhà.'),
                ('Định hướng chứng nhận', 'Chương trình gắn với hệ thống đào tạo Yoga Alliance 100H; phạm vi và loại chứng nhận cụ thể thực hiện theo hồ sơ đăng ký và quy định của đơn vị cấp chứng nhận.')]
YT_CON_DUONG = ['Đào tạo Yoga trị liệu không nên được hiểu đơn giản là học thêm một số kỹ thuật để có thể gọi mình là chuyên gia trị liệu.',
                'Giá trị thực sự nằm ở quá trình học tập nghiêm túc, hiểu biết cơ thể, khả năng quan sát, tư duy phản biện và trách nhiệm đối với sức khỏe của người được hướng dẫn.',
                'Tôi hướng đến việc phát triển những người hướng dẫn không chỉ có khả năng truyền đạt kỹ thuật Yoga, mà còn biết lắng nghe, thấu hiểu thể trạng và đồng hành cùng cộng đồng trên hành trình chăm sóc sức khỏe chủ động.']
# Bản hình thay chữ (23/12/2026): ngoài là hình + vài chữ, bài đầy đủ của Thầy nằm sau nút bấm.
YT_NHANH = [('lich', 'Tháng 01/2027', 'Khai giảng khóa K02'), ('ban-do', '52 Hà Văn Tính', 'Greenlife, Liên Chiểu, Đà Nẵng'),
            ('dong-ho', '100 giờ', 'Tối học online, Chủ nhật tập'), ('tien', 'Từ 14 triệu', 'Tối đa 7 học viên')]
YT_AI = [('thien', 'Đã học Yoga 200H', 'Bắt buộc có'), ('nhom', 'Đang dạy Yoga', 'Muốn giỏi nghề hơn'), ('yeu-thuong', 'Muốn chăm sóc người khác', 'Bằng Yoga')]
YT_HOC = [('thien', 'Yoga trị liệu', '50 giờ, vận động phục hồi'), ('am-duong', 'Y học cổ truyền', '50 giờ, kỹ năng chăm sóc'),
          ('la', 'Sống thuận tự nhiên', 'Ăn, nghỉ, vận động'), ('xuong', 'Hiểu cơ và khớp', 'Biết chỗ nào tập được'),
          ('dieu-khac', 'Cách dạy, soạn bài', 'Cho một người và cả lớp')]
YT_DUOC = [('gian-co', 'Chọn bài hợp từng người', ''), ('dieu-khac', 'Soạn chương trình tập riêng', ''), ('com', 'Gợi ý ăn, ngủ, vận động', ''),
           ('benh-vien', 'Biết khi nào cần bác sĩ', '')]
GV_YT = [('bang', 'Y sĩ Y học cổ truyền', 'Giấy phép 802/QNG-GPHN'), ('thien', 'Yoga Therapy 100 giờ', 'Hệ thống IYA'), ('giang-vien', 'Hơn 7 năm', 'Chăm sóc và đứng lớp')]
GV_XB = [('bang', 'Y sĩ Y học cổ truyền', 'Giấy phép 802/QNG-GPHN'), ('cot-song', 'Tác động cột sống', 'Học tại Tuệ Tĩnh'), ('giang-vien', 'Đã dạy 3 khóa', 'Hơn 7 năm làm nghề')]


def khoi_hinh(ma, ten, ruot, phu=False, dan=''):
    """Một mục của trang khóa học: tên ngắn, lưới hình, phần bấm mới mở."""
    return (f'<section class="muc kh-muc{" dai-phu" if phu else ""}" id="{ma}"><div class="khung" style="max-width:900px"><h2 class="gia__ten" style="text-align:center">{ten}</h2>'
            + (f'<p class="gia__dan" style="text-align:center">{dan}</p>' if dan else '') + ruot + '</div></section>')


def nguoi_day(anh, ds):
    return (f'<div class="kh-day">{anh_thay(*anh, "anh-thay--lon")}<div><h3>Nguyễn Quý Nhơn</h3><ul class="dl-tt">' + "".join(f'<li>{hinh(h, 56)}<span><b>{t}</b>{m}</span></li>' for h, t, m in ds) + '</ul>'
            + f'<div class="nhom-nut" style="justify-content:center"><a class="nut vien" href="chung-nhan.html">Xem giấy phép, chứng nhận</a></div></div></div>')


def _yt_ds(ds):
    return '<ul class="ds">' + ''.join(f'<li>{x}</li>' for x in ds) + '</ul>'


yoga_tri_lieu = f"""
<section class="yt-dau"><div class="khung yt-dau__luoi">
  <div class="yt-dau__chu">
    <p class="so-muc"><b>·</b><i></i>Đào tạo chuyên môn</p>
    <h1>Học Yoga trị liệu 100 giờ</h1>
    <p class="yt-dau__phu">Khóa huấn luyện viên K02 · Đà Nẵng</p>
    {luoi_hinh(YT_NHANH, 'kh-nhanh', 64)}
    <div class="nhom-nut"><a class="nut" href="hv-dang-ky.html#dang-ky">Đăng ký học</a><a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi qua Zalo</a></div>
  </div>
  <div class="yt-dau__anh"><a href="assets/img/hoc-vien/yoga-tri-lieu-100h-poster.jpg" target="_blank" title="Xem poster cỡ lớn"><picture><source type="image/webp" srcset="assets/img/hoc-vien/yoga-tri-lieu-100h-poster.webp"><img src="assets/img/hoc-vien/yoga-tri-lieu-100h-poster.jpg" alt="Poster chiêu sinh khóa K02 Huấn luyện viên Yoga trị liệu 100H tại Đà Nẵng: khai giảng tháng 01/2027, học phí chỉ từ 14 triệu đồng, tối đa 7 học viên, lý thuyết online buổi tối, thực hành Chủ nhật tại Greenlife, 52 Hà Văn Tính, Liên Chiểu" width="1199" height="1312" fetchpriority="high"></picture></a></div>
</div></section>
{khoi_hinh('khoa-hoc', 'Xem nhanh khóa học', the_tab([
  ('nhom', 'Ai học', luoi_hinh(YT_AI, 'lh--ba3', 80) + mo_them('Đọc rõ hơn', _yt_ds(YT_DOI_TUONG)), 'doi-tuong'),
  ('sach', 'Học gì', luoi_hinh(YT_HOC, 'lh--ba3 lh--giua', 80) + mo_them('Xem chi tiết năm phần', ''.join(f'<h3 class="lh-ten">{t}</h3>{_yt_ds(ds)}' for t, ds in YT_DINH_HUONG)), 'dinh-huong'),
  ('tot-nghiep', 'Làm được', luoi_hinh(YT_DUOC, 'lh--hai', 80) + mo_them('Đọc rõ hơn', _yt_ds(YT_NANG_LUC) + f'<p>{YT_LUU_Y}</p>'), 'nang-luc'),
  ('giang-vien', 'Ai dạy', nguoi_day(('lop-thuc-hanh.jpg', 'Trực tiếp đứng lớp', 'Chỉnh tay cho từng học viên'), GV_YT), 'giang-day')], 'Xem nhanh khóa học')
  + f'<p class="kh-nhac">{hinh("canh-bao", 40)}<span>Yoga trị liệu <b>không thay thế</b> khám và chữa bệnh. Muốn hành nghề phải đủ bằng cấp theo quy định.</span></p>')}
{khoi_hinh('chung-nhan', 'Hai giấy chứng nhận', '''<figure class="kh-cn"><a href="assets/img/hoc-vien/chung-nhan-yoga-tri-lieu.jpg" target="_blank" title="Xem ảnh cỡ lớn"><picture><source type="image/webp" srcset="assets/img/hoc-vien/chung-nhan-yoga-tri-lieu.webp"><img src="assets/img/hoc-vien/chung-nhan-yoga-tri-lieu.jpg" alt="Mẫu chứng nhận Huấn luyện viên Yoga trị liệu 100H do Thầy Nhơn, Học viện Sức khỏe Tỉnh thức Việt cấp" width="785" height="930" loading="lazy"></picture></a><figcaption><b>Huấn luyện viên Yoga trị liệu 100H</b>Mẫu giấy của Học viện, do Thầy Nhơn cấp</figcaption></figure>''' + luoi_hinh([('tot-nghiep', 'Giấy của Học viện', 'Hoàn thành khóa học'), ('bang', 'Giấy của Yoga Alliance', 'Alliance cấp riêng')], 'lh--hai', 64))}
{khoi_hinh('thong-tin', 'Thông tin khóa học', mo_them('Lịch học, học phí, chứng nhận', '<dl class="yt-tt">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in YT_THONG_TIN) + '</dl>')
  + mo_them('Đọc bài giới thiệu đầy đủ', ''.join(f'<p>{p}</p>' for p in YT_DAN) + '<h3 class="lh-ten">Vì sao nên học thêm?</h3>' + ''.join(f'<p>{p}</p>' for p in YT_VI_SAO)
    + '<h3 class="lh-ten">Học để hiểu, thực hành và ứng dụng</h3><p>Một định hướng quan trọng của chương trình là không dừng lại ở việc ghi nhớ lý thuyết.</p><p>Người học cần từng bước hình thành khả năng kết nối kiến thức với thực hành.</p>' + _yt_ds(YT_KHAC)
    + '<p>Đó là nền tảng để phát triển năng lực của một người hướng dẫn Yoga trị liệu có trách nhiệm.</p><h3 class="lh-ten">Con đường có trách nhiệm</h3><p>Từ người hướng dẫn Yoga đến người đồng hành chăm sóc sức khỏe – đó không chỉ là sự nâng cấp về kỹ năng, mà còn là sự trưởng thành về nhận thức và trách nhiệm nghề nghiệp.</p>'
    + ''.join(f'<p>{p}</p>' for p in YT_CON_DUONG) + '<p>Nguyện đem kiến thức đã học, kinh nghiệm đã thực hành và những giá trị tốt đẹp của sức khỏe tự nhiên để tiếp tục trao truyền, phụng sự cộng đồng.</p>', 'con-duong')
  + f'<p class="kh-phap">{HV_PHAP_LY}</p><div class="nhom-nut" style="justify-content:center"><a class="nut" href="hv-dang-ky.html#dang-ky">Đăng ký học</a><a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi qua Zalo</a></div>'
  + '<p class="kh-xem"><a href="cd-nhat-ky.html#nhat-ky">Xem hình khóa K1 tại Đà Nẵng →</a></p>')}
"""


# ================= CHIÊU SINH LỚP CHĂM SÓC SỨC KHỎE THEO YHCT · XOA BÓP BẤM HUYỆT (Thầy gửi 08/12/2026) =================
# Trang riêng /hoc-vien/xoa-bop-bam-huyet/ (khóa YHCT-01 · KTV xoa bóp ấn huyệt). Chữ nguyên văn bài chiêu sinh của Thầy, bỏ biểu tượng cảm xúc và hashtag.
# Đổi theo quy ước web: "Thầy Nhơn" → "tôi" / "Nguyễn Quý Nhơn". Poster đã đổi logo tre sang hoa hướng dương và hai ý
# "Đả thông kinh lạc", "Truyền năng lượng hỗ trợ phục hồi" sang chữ mềm hơn (Thầy chọn 08/12/2026), mã: anh-goc/hoc-vien/sua_poster_ktv_xoa_bop.py.
XB_TEN = 'xoa-bop-bam-huyet.html'  # địa chỉ thật /hoc-vien/xoa-bop-bam-huyet/
XB_HOI = ['Bạn muốn biết cách chăm sóc sức khỏe cho cha mẹ, người thân khi đau nhức, mỏi cổ vai gáy, đau lưng, căng cơ?',
          'Bạn muốn học xoa bóp bấm huyệt, massage theo Y học cổ truyền để tự chăm sóc bản thân và gia đình?',
          'Hay bạn đang tìm một khóa học thực hành về chăm sóc sức khỏe tự nhiên tại Đà Nẵng hoặc Quảng Ngãi?']
XB_NOI_DUNG = ['Nhận diện thể trạng, quan sát biểu hiện và dấu hiệu sức khỏe thường gặp.', 'Kỹ thuật xoa bóp, massage thư giãn.',
               'Bấm huyệt và chăm sóc theo hệ thống kinh lạc YHCT.', 'Kỹ thuật thư giãn cơ, hỗ trợ cân bằng vận động.',
               'Phương pháp dưỡng sinh và chăm sóc thân tâm.', 'Thực hành truyền năng lượng theo định hướng tâm pháp.',
               'Hướng dẫn ăn uống, vận động, hít thở và chăm sóc sức khỏe chủ động.',
               'Tặng kèm khóa Y học tự nhiên (Naturopathy): ăn uống, vận động, hơi thở.']
XB_GIA_TRI = ['Chứng nhận nghề Kỹ thuật viên xoa bóp ấn huyệt. Chi tiết Thầy Nhơn tư vấn riêng.', 'Tặng khóa Y học tự nhiên (Naturopathy).', 'Lớp nhỏ, tối đa 10 học viên.', 'Được cầm tay chỉ việc, hướng dẫn từng kỹ thuật.',
              'Thực hành trực tiếp dưới sự giám sát.', 'Tặng trọn bộ tài liệu học tập.',
              'Hướng dẫn ứng dụng chăm sóc bản thân và gia đình.',
              'Rèn luyện kỹ năng để có thể tham gia công việc chăm sóc sức khỏe phù hợp với năng lực và điều kiện pháp lý.']
# HAI LỚP ĐANG CHIÊU SINH (Thầy 23/12/2026): lớp Quảng Ngãi nội dung, học phí, quyền lợi như khóa K2 Đà Nẵng,
# chỉ khác nơi thực hành và ngày khai giảng (01/2027; Đà Nẵng 03/2027). Đổi giá hay quyền lợi thì cả hai cùng đổi.
def _xb_lop(id, nut, ten, anh, thang, dia_chi, khu):
    return dict(id=id, nut=nut, ten=ten, anh=anh,
                alt=f'Poster chiêu sinh Kỹ thuật Xoa bóp Ấn huyệt tại {nut}: khai giảng tháng {thang}, học 3 tháng, ưu đãi 10 triệu đồng cho 7 học viên đầu, giảm từ 25 triệu, tối đa 10 học viên, thực hành tại {dia_chi}',
                nhanh=[('lich', f'Tháng {thang}', 'Khai giảng, học 3 tháng'), ('ban-do', dia_chi, khu),
                       ('may-tinh', 'Tối học online', f'Thực hành tại {nut}'), ('tien', '10 triệu', '7 người đầu, giảm từ 25 triệu')],
                tin=[('Số lượng', 'Tối đa 10 học viên.'), ('Dành cho', 'Tất cả mọi người hữu duyên.'), ('Chứng nhận', 'Chứng nhận nghề Kỹ thuật viên xoa bóp ấn huyệt. Chi tiết Thầy Nhơn tư vấn riêng.'),
                     ('Quà tặng', 'Khóa Y học tự nhiên (Naturopathy): ăn uống, vận động, hơi thở.'),
                     ('Cách học', f'Lý thuyết online buổi tối. Thực hành trực tiếp tại {dia_chi}, {khu}, cầm tay chỉ việc từng kỹ thuật.')])


XB_LOP = [_xb_lop('quang-ngai', 'Quảng Ngãi', 'Lớp Quảng Ngãi', 'hoc-vien/ktv-xoa-bop-quang-ngai', '01/2027', '5/5/3 Lê Lợi', 'P. Cẩm Thành, Quảng Ngãi'),
          _xb_lop('da-nang', 'Đà Nẵng', 'Lớp Đà Nẵng · Khóa K2', 'hoc-vien/ktv-xoa-bop-poster', '03/2027', '62 Nguyễn Thuật', 'Hòa Khánh, Đà Nẵng')]


def xb_lop(l):
    return (f'''<div class="yt-dau__luoi"><div class="yt-dau__chu"><h2 class="xb-lop__ten">{l['ten']}</h2>{luoi_hinh(l['nhanh'], 'kh-nhanh', 64)}
    <div class="nhom-nut"><a class="nut" href="tel:0915472315">Gọi 0915 472 315</a><a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi qua Zalo</a></div>
    ''' + mo_them('Xem thêm về lớp này', '<dl class="yt-tt">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in l['tin']) + '</dl>')
            + f'''</div><div class="yt-dau__anh"><a href="assets/img/{l['anh']}.jpg" target="_blank" title="Xem poster cỡ lớn"><picture><source type="image/webp" srcset="assets/img/{l['anh']}.webp"><img src="assets/img/{l['anh']}.jpg" alt="{l['alt']}" width="1199" height="1312"></picture></a></div></div>''')


XB_LOI_NHAN = ['Một người biết chăm sóc sức khỏe cho chính mình sẽ có thêm khả năng chăm sóc những người thân yêu.',
               'Một đôi bàn tay được rèn luyện đúng cách có thể trở thành phương tiện mang lại sự thư giãn, nâng đỡ và sẻ chia.',
               'Học chăm sóc sức khỏe không chỉ là học vài động tác xoa bóp hay bấm huyệt, mà còn là học cách hiểu cơ thể, biết quan sát, biết lắng nghe và tôn trọng giới hạn của mỗi người.',
               'Tôi mong muốn truyền lại những kiến thức và kỹ năng thực hành đã tích lũy, để ngày càng có thêm nhiều người biết chăm sóc sức khỏe chủ động, an toàn và có trách nhiệm.']
XB_LUU_Y = ('Khóa học trang bị kỹ năng chăm sóc sức khỏe theo Y học cổ truyền, không thay thế chẩn đoán và điều trị y khoa. '
            'Phần thực hành năng lượng thuộc góc nhìn văn hóa · tâm linh, hỗ trợ thư giãn, không thay thế điều trị.')
XB_AI = [('yeu-thuong', 'Chăm sóc cha mẹ', 'Đau lưng, mỏi vai gáy'), ('nha', 'Chăm sóc gia đình', 'Và chính mình'), ('ban-tay', 'Muốn học nghề', 'Xoa bóp bấm huyệt')]
XB_HOC = [('tho-bung', 'Nhìn ra thể trạng', 'Dấu hiệu sức khỏe thường gặp'), ('xoa-bop', 'Xoa bóp thư giãn', ''), ('bam-huyet', 'Bấm huyệt', 'Theo kinh lạc'),
          ('trai-co', 'Thư giãn cơ', 'Dễ cử động hơn'), ('thien', 'Dưỡng sinh', 'Chăm thân và tâm'), ('com', 'Ăn, tập, hít thở', 'Tự chăm sóc mỗi ngày')]
XB_DUOC = [('ban-tay', 'Cầm tay chỉ việc', 'Từng động tác'), ('xoa-bop', 'Thực hành thật', 'Tôi đứng bên xem'), ('nhom', 'Lớp nhỏ', 'Tối đa 10 học viên'), ('bang', 'Có giấy chứng nhận', 'Khi học xong')]

xoa_bop = f"""
<section class="yt-dau xb-dau"><div class="khung">
  <h1>Học xoa bóp bấm huyệt</h1>
  <p class="yt-dau__phu">Hai lớp đang nhận học viên. Bấm chọn nơi học.</p>
  {the_tab([('ban-do', l['nut'], xb_lop(l), l['id']) for l in XB_LOP], 'Chọn nơi học')}
</div></section>
{khoi_hinh('khoa-hoc', 'Cả hai lớp đều học', the_tab([
  ('nhom', 'Ai học', luoi_hinh(XB_AI, 'lh--ba3', 80), 'gioi-thieu'),
  ('sach', 'Học gì', luoi_hinh(XB_HOC, 'lh--ba3', 80) + f'<div class="buoi-nl"><small>Góc nhìn văn hóa · tâm linh</small><p>Có phần thực hành năng lượng: để thư giãn, không thay thế điều trị.</p></div>'
    + mo_them('Đọc rõ hơn', _yt_ds(XB_NOI_DUNG) + f'<p>{XB_LUU_Y}</p>'), 'noi-dung'),
  ('bang', 'Nhận được', luoi_hinh(XB_DUOC, 'lh--hai', 80) + mo_them('Đọc rõ hơn', _yt_ds(XB_GIA_TRI)), 'gia-tri'),
  ('giang-vien', 'Ai dạy', nguoi_day(('cham-soc-vai.jpg', 'Kèm cặp trực tiếp', 'Chỉ từng động tác xoa bóp'), GV_XB), 'giang-day')], 'Xem nhanh khóa học')
  + f'<p class="kh-nhac">{hinh("canh-bao", 40)}<span>Lớp dạy chăm sóc sức khỏe, <b>không thay thế</b> khám và chữa bệnh.</span></p>')}
{khoi_hinh('thong-tin', 'Lời nhắn và đăng ký', mo_them('Lời nhắn gửi người học', ''.join(f'<p>{p}</p>' for p in XB_HOI + XB_LOI_NHAN) + '<p><b>Học một kỹ năng – Trao một giá trị – Gieo một duyên lành.</b></p>', 'loi-nhan')
  + f'<p class="kh-phap">{HV_PHAP_LY} Không thanh toán trực tuyến.</p>'
  + '<div class="nhom-nut" style="justify-content:center"><a class="nut" href="tel:0915472315">Gọi 0915 472 315</a><a class="nut vien" href="hv-dang-ky.html#dang-ky">Để lại số, tôi gọi lại</a></div>'
  + '<p class="kh-xem"><a href="cd-nhat-ky.html#nhat-ky">Xem hình khóa đã học tại Quảng Ngãi →</a></p>')}
"""

# ================= ĐỒNG HÀNH =================
HOC_VIEN = [('Cộng đồng miễn phí', 'Bảng tin, hỏi đáp, chia sẻ kinh nghiệm thực hành cùng nhau.'),
            ('Hội viên đồng hành', 'Đi cùng nhau đều đặn theo lộ trình, có người nhắc và người nghe.'),
            ('Khóa học chuyên sâu', 'Bài học theo lộ trình, tài liệu và thực hành tại nhà.'),
            ('Mạng lưới phụng sự', 'Kết nối những người muốn lan tỏa sức khỏe tỉnh thức đến cộng đồng.')]

# Cộng đồng bản gọn (Thầy chốt 03/12/2026 22:24): chỉ thông báo, hoạt động sắp diễn ra và nhật ký hoạt động.
# Bài lấy từ /api/cong-dong/bai (worker/cong-dong.js), vẽ bằng assets/cong-dong.js. Thầy và 2 trợ lý đăng ở quan-tri.html.
# Đạo tràng, Sách, Sản phẩm chuyển sang trang Đào tạo (Thầy dặn).
LOAI_HD = ['Học tập', 'Workshop', 'Giao lưu', 'Tu tập', 'Ngoại khóa', 'Thiện nguyện', 'Hành pháp']



# 10/12/2026 Thầy: Cộng đồng hiện 4 mục chính; Thông báo và Sắp diễn ra vào Thư mục tạm (cd-tam.html).
CD_CHINH = [('cham-soc.html', bt('ban-tay', 'bt'), 'Dịch vụ chăm sóc sức khỏe', 'Xoa bóp, bấm huyệt, Yoga trị liệu, tư vấn tại Quảng Ngãi.'),
            ('cd-nhat-ky.html', bt('lich', 'bt'), 'Nhật ký', 'Những việc thầy trò đã cùng nhau làm.'),
            ('dang-ky.html', bt('nguoi', 'bt'), 'Thành viên', 'Năm danh xưng, đăng ký thành viên Học viện.'),
            ('tinh-thuc/thu-vien.html', bt('sach', 'bt'), 'Thư viện tỉnh thức', 'Bài viết, tài liệu sức khỏe, học dần đọc lâu.')]
CD_CHINH_KHOI = f'''<section class="muc kg-cua kg-chinh" id="cong-dong-chinh"><div class="khung">
  {the_bt(CD_CHINH)}
</div></section>'''

# 11/12/2026 Thầy: Cộng đồng dạng trang cổng. Bìa tranh cũ vào Thư mục tạm; Nhật ký thành trang con cd-nhat-ky.html.
# Cấu trúc V2 (Thầy duyệt 11/12/2026): Cộng đồng = trụ Sống tỉnh thức (đồng hành). Chăm sóc sức khỏe và Tri thức về Sức khỏe.
# Hoạt động (Thông báo + Sắp diễn ra) đặt ngay trong trang; Đóng góp Minh Tâm và Phụng sự dẫn về nội dung gốc (không chép lại).
CD_CONG = [('dang-ky.html', 'cong-kg/thanh-vien', '', 'Thành viên', 'Năm danh xưng, đăng ký thành viên'),
           ('cd-nhat-ky.html', 'cong-kg/nhat-ky-ht', '', 'Nhật ký đồng hành', 'Những việc thầy trò đã cùng nhau làm'),
           ('#hoat-dong', 'cong-kg/hoat-dong', '', 'Hoạt động', 'Thông báo và hoạt động sắp diễn ra'),
           ('tinh-thuc/den-minh-tam.html#dong-gop-minh-tam', 'cong-kg/mt-biet-on', '', 'Đóng góp Minh Tâm', 'Gieo duyên tùy tâm, duy trì chương trình phụng sự'),
           ('cd-nhat-ky.html#phung-su-tam-bao', 'cong-kg/phung-su', '', 'Phụng sự', 'Nhật ký phụng sự Tam Bảo và cộng đồng')]
CD_CHO = '<div class="cd-cho" role="status" aria-label="Đang tải bài"><i></i><i></i><i></i></div>'  # khung chờ (17/12/2026) thay chữ "Đang tải…"
CD_HOAT_DONG = f'''<div data-cong-dong data-goc="/" id="hoat-dong">
<section class="muc cd-muc" id="thong-bao"><div class="khung">
  <p class="so-muc hien-dan"><b>01</b><i></i>Thông báo</p>
  <div class="cd-thong-bao" data-cd-thong-bao>{CD_CHO}</div>
</div></section>
<section class="muc cd-muc dai-phu" id="sap-dien-ra"><div class="khung">
  <p class="so-muc hien-dan"><b>02</b><i></i>Sắp diễn ra</p>
  <div class="cd-sap" data-cd-sap>{CD_CHO}</div>
</div></section>
</div>
<script src="assets/cong-dong.js" defer></script>'''
dong_hanh = cong_trang('Cộng đồng', 'Cộng đồng', CD_CONG, 'cd-tam.html',
    mo='Chúng ta chia sẻ để cùng học hỏi, thực hành để tự mình trải nghiệm, lắng nghe để hiểu nhau và đồng hành để những điều lành có thể lan tỏa.') + CD_HOAT_DONG
cd_nhat_ky = f'''
{chuong_dau('·', 'Cộng đồng', 'Nhật ký đồng hành', '', 'Những việc thầy trò đã cùng nhau làm.')}
<div data-cong-dong data-goc="/">
<section class="muc cd-muc dai-phu" id="nhat-ky"><div class="khung">
  <h2 class="gia__ten" style="text-align:center">Lớp học, workshop</h2>
  <div class="cd-loc hien-dan" role="group" aria-label="Lọc theo loại hoạt động"><button type="button" class="chip-loc" aria-pressed="true" data-loai="">Tất cả</button>{''.join(f'<button type="button" class="chip-loc" aria-pressed="false" data-loai="{x}">{x}</button>' for x in LOAI_HD)}</div>
  <div class="cd-luoi" data-cd-nhat-ky>{CD_CHO}</div>
  <div class="nhom-nut" style="justify-content:center;margin-top:28px"><button class="nut vien" type="button" data-cd-them hidden>Xem thêm</button></div>
</div></section>
<section class="muc cd-muc" id="phung-su-tam-bao"><div class="khung">
  <h2 class="gia__ten" style="text-align:center">Phụng sự Tam Bảo</h2>
  <p class="gia__dan" style="text-align:center">Chăm sóc sức khỏe tại các chùa.</p>
  <div class="cd-luoi" data-cd-tam-bao>{CD_CHO}</div>
</div></section>
</div>
<section class="muc dai-phu"><div class="khung">
  <div class="luoi luoi-2">
    <a class="buoc-tiep hien-dan" href="dang-ky.html"><small>Học viện Sức khỏe Tỉnh thức</small><b>Đăng ký thành viên →</b><span>Để lại vài dòng, tôi nhắn Zalo cho bạn khi có hoạt động mới.</span></a>
    <a class="buoc-tiep hien-dan" href="{ZALO}" target="_blank" rel="noopener"><small>Điện thoại · Zalo</small><b>0915.472.315 →</b><span>Hỏi lịch hoạt động, mời workshop, đạo tràng.</span></a>
  </div>
</div></section>
<script src="assets/cong-dong.js" defer></script>
'''

cd_tam = f'''
{dau_tam('Cộng đồng')}
{bia_tranh('cong-dong', 'Tranh Cộng Đồng: thầy trò ngồi thành vòng tròn quanh ngọn đèn hoa sen trên sân gỗ giữa núi rừng lúc hoàng hôn', 'Cộng Đồng',
    vung=[('#thong-bao', '01 · Thông báo', 6.5, 62, 28.5, 7), ('#sap-dien-ra', '02 · Sắp diễn ra', 38.3, 62, 28.5, 7), ('cd-nhat-ky.html#nhat-ky', '03 · Nhật ký hoạt động', 70, 62, 25.5, 7)],
    them='<p class="bia-tranh__dan">Không ai phải đi một mình. Thông báo, hoạt động sắp diễn ra và nhật ký những việc thầy trò đã cùng nhau làm.</p>'
         + '<p class="bia-tranh__ghi"><b>Trang Cộng đồng đã mở.</b> Nơi tôi và các học viên ghi lại những buổi học, buổi tu tập, những chuyến thiện nguyện và hoạt động đã cùng nhau đi qua.</p>')}
<div data-cong-dong data-goc="/">
<section class="muc cd-muc" id="thong-bao"><div class="khung">
  <p class="so-muc hien-dan"><b>01</b><i></i>Thông báo</p>
  <div class="cd-thong-bao" data-cd-thong-bao>{CD_CHO}</div>
</div></section>
<section class="muc cd-muc dai-phu" id="sap-dien-ra"><div class="khung">
  {tieu_muc('02', 'Sắp diễn ra', 'Hoạt động sắp tới', 'Hoạt động nào mở đăng ký, bạn bấm vào để xem chi tiết và đăng ký tham gia.', lop='chu-vua', sen=False)}
  <div class="cd-sap" data-cd-sap>{CD_CHO}</div>
</div></section>
</div>
<script src="assets/cong-dong.js" defer></script>
'''

# Biểu tượng cho sơ đồ trong bài (danh sách "* Nhãn: lời" ở phần tóm lược), JS chọn theo từ khóa nhãn (BT_TU trong cong-dong.js).
CD_SODO_BT = ['van-dong', 'cot-song', 'xoa-bop', 'cham-cuu', 'ban-tay', 'khien', 'sach', 'sen', 'tim', 'song-lanh', 'tho', 'thien', 'yoga', 'an-uong', 'la']
cd_bai = f'''
<article class="muc cd-bai" data-cong-dong data-goc="/"><div class="khung bai" data-cd-bai>
  {CD_CHO}
</div><div class="khung bai">{nut_tuong_tac()}</div></article>
<template data-cd-bt>{''.join(bt(k, 'bt cd-sodo__bt').replace('<svg ', f'<svg data-k="{k}" ', 1) for k in CD_SODO_BT)}</template>
<script src="../assets/cong-dong.js" defer></script>
'''

quan_tri = f'''
<section class="muc qt" data-quan-tri><div class="khung">
  <p class="so-muc"><b>·</b><i></i>Một đăng nhập cho cả web</p>
  <h1 class="qt__h1">Trang quản trị</h1>
  <form class="form the qt__dn" data-qt-dang-nhap hidden>
    <label>Tài khoản<select name="tai_khoan"><option value="thay">Admin</option><option value="tro-ly-1">Support1</option><option value="tro-ly-2">Support2</option></select></label>
    <label>Mật khẩu<input name="mat_khau" type="password" required autocomplete="current-password"></label>
    <button class="nut" type="submit">Đăng nhập</button>
    <p class="thong-bao" role="status"></p>
  </form>
  <div class="qt__thanh" data-qt-thanh hidden><span>Xin chào <b data-qt-ten></b></span>
    <span class="qt__tab" role="tablist"><button type="button" role="tab" data-qt-tab="dl" hidden>Đặt lịch</button><button type="button" role="tab" data-qt-tab="cd">Cộng đồng</button><button type="button" role="tab" data-qt-tab="pl">Pháp Lành</button><button type="button" role="tab" data-qt-tab="as" hidden>84 Asana</button></span>
    <button class="nut vien" type="button" data-qt-thoat>Đăng xuất</button></div>
  <div data-qt-chinh hidden>
    <section class="the qt__hoc" data-qt-le hidden></section>
    <section class="the qt__hoc" data-qt-hoc hidden></section>
    <div class="qt__thanh"><span class="qt__nut"><a class="nut vien" href="dong-hanh.html" target="_blank">Xem trang Cộng đồng ↗</a><button class="nut" type="button" data-qt-moi>+ Bài mới</button></span></div>
    <div data-qt-ds></div>
  </div>
  <div data-pl-qt hidden></div>
  <div data-as-qt hidden></div>
  <div data-dl-qt hidden></div>
  <form class="form the qt__sua" data-qt-sua hidden>
    <h2 data-qt-sua-tieu-de>Bài mới</h2>
    <div class="hai">
      <label>Loại <em>*</em><select name="loai" required><option value="">Chọn loại</option></select></label>
      <label>Tiêu đề <em>*</em><input name="tieu_de" required maxlength="160"></label>
    </div>
    <div class="ba">
      <label>Ngày diễn ra<input name="ngay" type="date"></label>
      <label>Giờ<input name="gio" maxlength="60" placeholder="7:30 – 11:00"></label>
      <label>Địa điểm<input name="dia_diem" maxlength="120"></label>
    </div>
    <label>Tóm tắt <small>(hai, ba câu hiện ở danh sách)</small><textarea name="tom_tat" rows="2" maxlength="400"></textarea></label>
    <label>Nội dung <small>(cách một dòng trống để sang đoạn mới)</small><textarea name="noi_dung" rows="12"></textarea></label>
    <fieldset><legend>Ảnh <small>(ảnh đầu tiên là ảnh bìa; tối đa 10 ảnh, tự thu nhỏ trước khi tải lên)</small></legend>
      <div class="qt__anh" data-qt-anh></div>
      <label class="nut vien qt__chon-anh">Chọn ảnh<input type="file" accept="image/*" multiple data-qt-file hidden></label>
    </fieldset>
    <div class="chips">
      <label class="chip"><input type="checkbox" name="ghim"><span>Ghim lên mục Thông báo</span></label>
      <label class="chip"><input type="checkbox" name="dang_ky"><span>Mở đăng ký tham gia</span></label>
      <label class="chip"><input type="checkbox" name="hien" checked><span>Hiện trên web</span></label>
    </div>
    <div class="nhom-nut"><button class="nut" type="submit">Lưu bài</button><button class="nut vien" type="button" data-qt-huy>Hủy</button></div>
    <p class="thong-bao" role="status"></p>
  </form>
  <div class="the qt__dk" data-qt-dk hidden></div>
</div></section>
<script src="assets/quan-tri.js" defer></script>
<script src="assets/quan-tri-pl.js" defer></script>
<script src="assets/quan-tri-asana.js" defer></script>
<script src="assets/quan-tri-dl.js" defer></script>
<p class="giua nho"><a href="pe/soan.html">Soạn bài thực hành (Practice Engine) →</a></p>
'''

# ================= BÀI VIẾT =================
bai_mau = '''
<article class="muc" style="padding-top:130px"><div class="khung bai">
  <p class="nho"><a href="../tinh-thuc/thu-vien.html" style="text-decoration:none;color:inherit">← Thư viện</a> · Tỉnh thức</p>
  <h1 style="font-size:clamp(36px,5vw,54px)">Thở 4–6: một phút trở về với chính mình</h1>
  <p class="meta">Nguyễn Quý Nhơn · 4 phút đọc</p>
  <img src="../assets/img/chap-tay.jpg" alt="Nguyễn Quý Nhơn ngồi thiền trong áo lanh trắng">
''' + THO_46 + nut_tuong_tac() + '''  <p class="mo">Bạn muốn thực hành đều đặn cùng cộng đồng? Mời bạn ghé <a href="../thuc-hanh.html">Đào tạo &amp; Dịch vụ</a> hoặc <a href="../dang-ky.html">đăng ký thành viên</a>.</p>
</div></article>
'''

# ---------- Trang tổng quan Tỉnh Thức · 6 phần theo 6 mục tiêu Thầy đặt (03/12/2026) ----------
HOI_VAI_TRO = ['Hôm nay cơ thể tôi đang nói điều gì?', 'Thói quen nào đang giúp tôi, thói quen nào đang làm tôi mệt?', 'Một việc nhỏ nào tôi có thể tự làm cho mình ngay hôm nay?']
_VIEC_NHO = khung_le('''<div class="trich hien-dan"><blockquote>Dừng lại một phút. Hít vào 4 nhịp, thở ra 6 nhịp, sáu lần.</blockquote>
  <div class="nhom-nut" style="justify-content:center;margin-top:20px"><a href="#" class="nut" data-mo-tho>Thở cùng tôi 1 phút</a></div></div>''')
# Các cửa của Không Gian (Thầy duyệt 04/12/2026: Tỉnh thức là cửa đầu tiên)
# 09/12/2026 phương án A: cửa này chỉ còn câu chuyện, triết lý, biểu tượng của Quý Nhơn; thực hành sang Thực hành, dịch vụ sang Chăm sóc.
# 10/12/2026 Thầy sắp lại Không gian: 4 mục chính (KG_CHINH); Hành trình, Giải mã, Ý nghĩa logo vào nhóm Thông điệp đẹp (TD_DEP).
KG_CUA = [('tinh-thuc/loi-cam-ket.html', 'Lời cam kết', 'Năm nguyên tắc khi chia sẻ và chăm sóc.'),
          ('chung-nhan.html', 'Bằng cấp và chứng nhận', 'Giấy phép hành nghề, chứng nhận đào tạo.')]
_HOA = '<img src="assets/hoi-tho-tinh-thuc-96.png" alt="" width="44" height="44">'
# 10/12/2026 tối Thầy: Không gian còn 3 mục con. Hành trình tỉnh thức = Triết lý · Hành trình Yogi (8 nhánh Yoga) · Hành trình Y Đạo (Nhân Y Đạo).
KG_CHINH = [('hanh-trinh-tt.html', bt('con-duong', 'bt'), 'Hành trình tỉnh thức', 'Triết lý, hành trình Yogi và hành trình Y Đạo.'),
            ('tinh-thuc/den-minh-tam.html', bt('den', 'bt'), 'Thắp đèn Minh Tâm', 'Ý nghĩa ngọn đèn và năm bước thắp đèn.'),
            ('thong-diep.html', _HOA, 'Thông điệp nhân sinh', 'Logo tre tỉnh thức và Đức Nghiêm Trí.')]
HT_TT = [('tinh-thuc/triet-ly.html', bt('la-ban', 'bt'), 'Triết lý', 'Sức khỏe Tỉnh thức Việt: ba lời nhắc, bốn trụ cột.'),
         ('ve-nha.html', bt('yoga', 'bt'), 'Hành trình Yogi', 'Tám nhánh Yoga, tám cánh cổng quay về ngôi nhà tỉnh thức.'),
         ('nyd-gt.html', bt('sen', 'bt'), 'Hành trình Y Đạo', 'Nhân Y Đạo: lấy nhân làm gốc, lấy y làm phương tiện, lấy đạo làm đường hành.')]
# 10/12/2026 tối Thầy: Thông điệp nhân sinh có 2 mục con; Hành trình của tôi để lối nhỏ cuối trang.
TD_DEP = [('bieu-tuong/logo.html', '<img src="assets/logo-tre-96.png" alt="" width="44" height="44">', 'Logo tre tỉnh thức', 'Dấu hiệu nhận diện của hành trình trở về với sự hiểu biết và tỉnh thức.'),  # Thầy 12/12/2026: thay hoa hướng dương
          ('giai-ma.html', '<span class="kg-bt__chu" lang="zh">德嚴智</span>', 'Đức Nghiêm Trí', 'Đức làm gốc, Nghiêm để tự rèn, Trí để soi đường.'),
          ('hoi-tho.html', bt('tho', 'bt'), 'Hơi thở tỉnh thức', 'Một hơi thở, một lần trở về với sự sống đang hiện diện.')]  # Thầy 11/12/2026


KG_CHINH_KHOI = f'''<section class="muc kg-cua kg-chinh kg-ba" id="khong-gian-chinh"><div class="khung">
  {tieu_muc('·', 'Không gian', 'Ba cánh cửa trở về', 'Hành trình tỉnh thức, ngọn đèn Minh Tâm và những thông điệp nhân sinh.', lop='chu-vua', sen=False)}
  {the_bt(KG_CHINH)}
</div></section>'''

# Thông điệp nhân sinh (Thầy 10/12/2026, trước gọi Thông điệp đẹp): nhóm ba bài Giải mã Đức Nghiêm Trí, Ý nghĩa logo hoa hướng dương, Hành trình của tôi.
# Cấu trúc V2 (11/12/2026): trang Thông điệp nhân sinh (giữ địa chỉ) thành "Chiêm nghiệm"; hai bài giải mã sang "Biểu tượng và ý nghĩa".
CN_CONG = [('hoi-tho.html', '', bt('tho', 'bt'), 'Hơi thở tỉnh thức', 'Một hơi thở, một lần trở về với sự sống đang hiện diện.'),
           ('tinh-thuc/den-minh-tam.html#tu-soi-tam', '', bt('sen', 'bt'), 'Tự soi tâm', 'Năm câu hỏi hiện lần lượt, đọc chậm và tự trả lời trong lòng.')]
thong_diep = f'''
{chuong_dau('·', 'Không gian', 'Chiêm nghiệm', 'Dừng lại, nhìn vào trong', 'một hơi thở, vài câu hỏi tự soi.')}
<section class="muc kg-cua" style="padding-top:clamp(24px,3vw,40px)"><div class="khung">
  {cong_vao(CN_CONG)}
</div></section>
'''
bieu_tuong = f'''
{chuong_dau('·', 'Không gian', 'Biểu tượng và ý nghĩa', 'Những điều tôi muốn gửi gắm', 'qua một biểu tượng và một pháp danh.')}
<section class="muc kg-cua" style="padding-top:clamp(24px,3vw,40px)"><div class="khung">
  {cong_vao([(h, '', ic, t, m) for h, ic, t, m in TD_DEP[:2]])}
</div></section>
'''

# Hành trình tỉnh thức (Thầy 10/12/2026 tối): ba hành trình.
hanh_trinh_tt = f'''
{chuong_dau('·', 'Không gian', 'Hành trình tỉnh thức', 'Ba con đường quay về', 'hiểu triết lý, đi qua tám nhánh Yoga, sống với Nhân Y Đạo.')}
<section class="muc kg-cua" style="padding-top:clamp(24px,3vw,40px)"><div class="khung">
  {cong_vao([(h, '', ic, t, m) for h, ic, t, m in HT_TT])}
</div></section>
'''


KG_CUA_KHOI = loi_nhanh('KG', 'Không gian', 'Tìm hiểu thêm', 'Câu chuyện, triết lý và những điều Quý Nhơn giữ gìn.', [(h, t, m, '') for h, t, m in KG_CUA])


kg_tam = f'''
{dau_tam('Không gian')}
{bia_tranh('tinh-thuc', 'Tranh Hành Trình Tỉnh Thức: bốn cánh cửa Hiểu, Ngộ, Hành, Thức trên tảng đá giữa núi rừng buổi sớm, bên hoa sen và chuông xoay', 'Tỉnh Thức · Hành trình tỉnh thức',
    vung=[(h, f'{s:02d} · {t}', x, 43.4, 22.4, 31.8) for s, (t, m, h), x in zip(range(1, 5), CUA_TT, (4.2, 27.4, 50.5, 73.7))],
    them='<p class="bia-tranh__dan">Bốn cánh cửa cho người đọc và học viên trên con đường chăm sóc chính mình.</p>'
         + so_do_vong('Tỉnh thức', [(h, ic, t, m) for (t, m, h), ic in zip(CUA_TT, CUA_BT)], 'so-do--bon', mui_ten=True, nhan='Một vòng thực hành mỗi ngày')
         + '<p class="bia-tranh__ghi"><b>Hiểu → Ngộ → Hành → Thức</b> là một vòng thực hành trong đời sống hằng ngày. Đây không phải cấp bậc giác ngộ hay một trạng thái tâm linh đặc biệt.</p>')}
<section class="muc tt-phan" id="la-gi"><div class="khung">
  {tieu_muc('01', 'Sức khỏe tỉnh thức', 'Sức khỏe tỉnh thức là gì?', lop='chu-vua', sen=False)}
  <div class="tt-doc hien-dan">
    <p class="tom-chot">Sức khỏe Tỉnh thức Việt hướng mỗi người trở về với những điều căn bản: hiểu mình, biết chăm sóc và sống hài hòa với tự nhiên.</p>
    {doc_them('<p>Sức khỏe không chỉ là điều chúng ta tìm kiếm khi đau ốm. Đó còn là cách chúng ta lắng nghe cơ thể, chăm sóc tâm trí, điều chỉnh lối sống và chủ động nuôi dưỡng sức khỏe mỗi ngày.</p>', 'Đọc tiếp')}
  </div>
  <div class="tt-ba-loi">{''.join(f'<div class="hien-dan">{bt(ic, "bt bt-the")}<b>{t}</b><p>{m}</p><small>{h}</small></div>' for (t, m, h), ic in zip(BA_LOI, BA_LOI_BT))}</div>
</div></section>
<section class="muc tt-phan dai-phu" id="vai-tro"><div class="khung tt-doc">
  {tieu_muc('02', 'Vai trò của bạn', 'Người chăm sóc bạn mỗi ngày là chính bạn', lop='chu-vua', sen=False)}
  <p class="hien-dan">Người thầy thuốc, người hướng dẫn có thể đồng hành một đoạn đường. Nhưng những bữa ăn, giấc ngủ, hơi thở và thói quen mỗi ngày là do chính bạn lựa chọn. Tỉnh thức bắt đầu khi mình chịu dừng lại và hỏi:</p>
  <ul class="tt-hoi-ds hien-dan">{''.join(f'<li>{x}</li>' for x in HOI_VAI_TRO)}</ul>
  <p class="hien-dan"><a href="ve-nha.html">Hỏi thăm mình bằng năm câu tự soi ở Về Nhà →</a></p>
</div></section>
<section class="muc tt-phan" id="viec-nho"><div class="khung">
  {tieu_muc('03', 'Bắt đầu từ việc nhỏ', 'Một việc nhỏ hôm nay', 'Không cần thay đổi cuộc sống quá lớn.', lop='chu-vua', sen=False)}
  <div style="max-width:760px;margin:0 auto">{_VIEC_NHO}</div>
  <div class="tt-ba-buoi">{''.join(f'<a class="hien-dan" href="tinh-thuc/mot-ngay.html"><small>{b} · {g}</small><b>{t}</b><span>{ds[0]}</span></a>' for b, t, g, ds in BUOI)}</div>
</div></section>
<section class="muc tt-phan dai-phu" id="he-thong"><div class="khung">
  {tieu_muc('04', 'Học có hệ thống', 'Hiểu · Ngộ · Hành · Thức', 'Bốn bước nhỏ, đi lại nhiều lần trong đời sống hằng ngày. Không phải cấp bậc giác ngộ, cũng không phải trạng thái tâm linh đặc biệt.', lop='chu-vua', sen=False)}
  {so_do_vong('Tỉnh thức', [(h, ic, t, m) for (t, m, h), ic in zip(TT_BUOC, CUA_BT)], 'so-do--bon', mui_ten=True, nhan='Rê chuột vào từng bước')}
  <div class="tt-the" style="margin-top:clamp(36px,5vw,60px)">{''.join(f'<a class="the anh-tren hien-dan" href="{h}"><img src="assets/img/{a}" alt="" loading="lazy" width="600" height="400"><div class="than"><span class="so">{s} · {b}</span><h3>{t}</h3><p>{m}</p><span class="kham-pha">Khám phá →</span></div></a>' for s, t, h, b, m, a in TT_TRANG)}</div>
</div></section>
<section class="muc tt-phan" id="giu-thoi-quen"><div class="khung tt-doc">
  {tieu_muc('05', 'Giữ thói quen', 'Bảy ngày, mỗi ngày một việc nhỏ', 'Đánh dấu khi bạn đã làm. Dấu chỉ lưu trên máy của bạn, không gửi đi đâu.', lop='chu-vua', sen=False)}
  <div class="chuoi-7 hien-dan" data-chuoi-7>
    <ol>{''.join(f'<li><span>{i}</span></li>' for i in range(1, 8))}</ol>
    <button type="button" class="nut" data-danh-dau>Hôm nay tôi đã làm một việc nhỏ</button>
    <p class="chuoi-7__loi" aria-live="polite"></p>
  </div>
  <h3 class="dnui-tieu hien-dan">Lộ trình thực hành</h3>
  {day_nui([(' '.join(x.split()[:2]), x.split(maxsplit=2)[2][0].upper() + x.split(maxsplit=2)[2][1:], DANG_BS, '') for x in BO_TH])}
</div></section>
<section class="muc tt-phan dai-phu" id="dong-hanh"><div class="khung tt-doc">
  {tieu_muc('06', 'Đồng hành', 'Đi cùng nhau, tôn trọng và chân thành', lop='chu-vua', sen=False)}
  {hoa_sen_so_do('Lời cam kết', [(ic, t, f'{t}: {m}') for (t, m), ic in zip(CAM_KET, CK_BT)], 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức', 'Chạm từng cánh sen để đọc')}
  <p class="hien-dan"><a href="tinh-thuc/loi-cam-ket.html">Đọc lời cam kết đầy đủ →</a></p>
  <div class="nhom-nut hien-dan" style="justify-content:center;margin-top:22px">
    <a class="nut" href="dang-ky.html">Đăng ký thành viên</a>
    <a class="nut vien" href="{ZALO}" target="_blank" rel="noopener">Hỏi Quý Nhơn qua Zalo</a>
  </div>
</div></section>
{KG_CUA_KHOI}
'''

# Không gian dạng trang cổng (Thầy 10/12/2026 22:35): vào menu chỉ thấy ba cánh cổng, bấm cổng mở trang con.
# Nội dung tổng quan cũ (bìa bốn cửa, sáu phần Sức khỏe tỉnh thức, Tìm hiểu thêm) chuyển nguyên vào Thư mục tạm (kg-tam.html).
# Cấu trúc V2 (Thầy duyệt 11/12/2026): Không gian = trụ Hiểu mình, 7 cổng. Địa chỉ các trang giữ nguyên.
KG_CONG = [('hanh-trinh-tt.html', 'cong-kg/hanh-trinh', '', 'Hành trình tỉnh thức', 'Triết lý · Hành trình Yogi · Hành trình Y Đạo'),
           ('ve-nha.html', 'bia/yogi', '', 'Về nhà – Hiểu mình', 'Tám nhánh Yoga, tám cánh cổng quay về'),
           ('tinh-thuc/triet-ly.html', 'bia/tinh-thuc', '', 'Triết lý Sức khỏe Tỉnh thức Việt', 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức'),
           ('tinh-thuc/den-minh-tam.html', 'cong-kg/minh-tam', '', 'Đèn Minh Tâm', 'Ý nghĩa · Phút tĩnh tâm · Biết ơn nhân duyên'),
           ('thong-diep.html', 'cong-kg/mt-tinh-tam', '', 'Chiêm nghiệm', 'Hơi thở tỉnh thức · Tự soi tâm'),
           ('bieu-tuong.html', '', '<img src="assets/logo-tre-96.png" alt="" width="96" height="96">', 'Biểu tượng và ý nghĩa', 'Biểu tượng · Đức Nghiêm Trí'),
           ('hanh-trinh.html', 'bia/hanh-trinh', '', 'Người khởi xướng', 'Hành trình · Chứng nhận · Lời cam kết')]
tinh_thuc = cong_trang('Không gian', 'Bảy cánh cổng trở về', KG_CONG, 'kg-tam.html', mo='Hiểu mình · nhận biết thân, tâm và cảm xúc đang có mặt.')

# Dấu ấn hành trình (Thầy gửi infographic 05/12/2026). Con số và mốc theo lời Thầy.
# Mốc có giấy tờ đã đăng thì trỏ tới mục tương ứng (#cn-xx); mốc chưa có ảnh giấy tờ thì ghi "Giấy tờ đang bổ sung".
CAP_CN = 'Tất cả khóa học và workshop của tôi đều có cấp giấy chứng nhận. Chi tiết Thầy Nhơn tư vấn riêng.'  # không ghi đơn vị cấp trên web (Thầy 23/12/2026); Thầy chốt 23/12/2026, thay số "8 khóa học có cấp chứng nhận"
DAU_SO = [('Trên', '300', 'học viên tham gia Yoga'), ('Trên', '1.000', 'người từng được chăm sóc sức khỏe'),
          ('Gần', '100', 'học viên đào tạo nghề'),
          ('Trên', '10.000', 'giờ trực tiếp đứng lớp giảng dạy (2020 đến nay)'), ('', '4', 'tỉnh, thành đã tổ chức hoạt động đào tạo'),
          ('', '3', 'chương trình đào tạo đã hoàn thành')]
# (năm, việc, neo giấy tờ hoặc '', nhãn tâm linh)
MOC_HT = [('2018', 'Thực hành Đồng ứng liệu pháp Việt Nam', '', False),
          ('2020', 'Hoàn thành chương trình đào tạo Giáo viên Yoga, Học viện Yoga Việt Nam', 'cn-03', False),
          ('2022', 'Hoàn thành khóa Chăm sóc sức khỏe cộng đồng bằng Tác động cột sống, Trường Trung cấp Y Dược Tuệ Tĩnh Hà Nội', 'cn-02', False),
          ('2022', 'Tập huấn người hướng dẫn tập luyện Yoga, Liên đoàn Yoga Việt Nam', 'cn-03', False),
          ('2023', 'Hoàn thành khóa Yoga trị liệu Master Karmal', '', False),
          ('2023', 'Hoàn thành chứng chỉ Huấn luyện viên Yin Yoga', '', False),
          ('2024', 'Tốt nghiệp Trung cấp Y sĩ Y học cổ truyền', '', False),
          ('2024', 'Hoàn thành chứng chỉ Nhà trị liệu Reiki (cấp cơ bản và nâng cao)', '', True),
          ('2024', 'Hoàn thành chứng chỉ Nhà trị liệu Reiki và Luân xa', '', True),
          ('2025', 'Hoàn thành chứng nhận Naturopathy và Kinesiology (học trực tuyến)', 'cn-04', False),
          ('01/2026', 'Được cấp giấy phép hành nghề Y học cổ truyền, Sở Y tế Quảng Ngãi', 'cn-01', False),
          ('2026', 'Hoàn thành chứng nhận Ayurveda (học trực tuyến)', 'cn-04', False)]

DAU_NGAN = [('gian-co', 'Trên 300', 'người học Yoga'), ('ban-tay', 'Trên 1.000', 'người được chăm sóc'), ('hoc-vien', 'Gần 100', 'người học nghề'),
            ('giang-vien', 'Trên 10.000', 'giờ đứng lớp'), ('ban-do', '4', 'tỉnh, thành đã dạy'), ('tot-nghiep', '3', 'chương trình đã dạy xong')]  # cùng số với DAU_SO, viết ngắn


def dau_an_ht():
    nam = list(dict.fromkeys(n for n, *_ in MOC_HT))
    moc = [(y, ''.join(f'<div class="moc"><p>{v}</p>'
                       + ('<span class="nhan tam-linh">Góc nhìn văn hóa · tâm linh</span> ' if tl else '')
                       + (f'<a class="moc__xem" href="#{neo}">Xem giấy tờ</a>' if neo else '<span class="moc__bs">Giấy tờ đang bổ sung</span>')
                       + '</div>' for n, v, neo, tl in MOC_HT if n == y)) for y in nam]
    return khoi_hinh('dau-an', 'Những năm làm nghề', luoi_hinh(DAU_NGAN, 'lh--ba lh--so', 64) + f'<p class="kh-nhac">{hinh("bang", 40)}<span>{CAP_CN}</span></p>'
                     + mo_them('Xem từng năm 2018–2026', '<ol class="cn-nam">' + ''.join(f'<li><b>{y}</b><div>{m}</div></li>' for y, m in moc) + '</ol>'), True)


CN_NHOM = [('the-ten', 'Giấy phép hành nghề', 'Sở Y tế cấp. Được làm nghề Y học cổ truyền.'), ('ban-tay', 'Y học cổ truyền', ''), ('thien', 'Yoga', ''),
           ('dia-cau', 'Chứng nhận quốc tế', 'Học trực tuyến. Không phải giấy phép hành nghề.'), ('banh-rang', 'Trước khi làm nghề này', 'Tôi từng là kỹ sư.')]
chung_nhan = f'''
{chuong_dau('·', 'Không gian', 'Bằng cấp và chứng nhận', '', 'Bấm vào ảnh để xem lớn.')}
<section class="muc kh-muc" style="padding-bottom:0"><div class="khung" style="max-width:900px">
  {luoi_hinh([('the-ten', 'Giấy phép', 'Được phép làm nghề'), ('bang', 'Chứng nhận', 'Đã học xong một lớp')], 'lh--ngang lh--hai', 52)}
  {mo_them('Vì sao tôi để giấy tờ ở đây?', '''<p>Tôi chia sẻ những giấy tờ dưới đây không phải để kể thành tích. Người tìm đến để được chăm sóc hay để học có quyền biết tôi được phép hành nghề trong phạm vi nào và đã học ở đâu.</p><p>Giấy phép hành nghề do Sở Y tế cấp, cho phép tôi hành nghề trong phạm vi Y học cổ truyền. Các chứng chỉ, chứng nhận còn lại ghi nhận quá trình học tập, không mở rộng phạm vi hành nghề.</p><p>Trên ảnh, tôi đã che ngày sinh, số căn cước và địa chỉ.</p>''')}
</div></section>
<section class="muc kh-muc" id="giay-to"><div class="khung" style="max-width:900px">
''' + the_tab([(ic, ngan, f'<h2 class="lh-ten">{nhan}</h2>' + (f'<p class="the-tab__ghi">{phu}</p>' if phu else '')
                + f'<div class="cn2-luoi cn2-luoi--{len(ds)}">' + ''.join(the_cn(*x) for x in ds) + '</div>', f'cn-{so}')
               for (so, _, _, ds), (ic, nhan, phu), ngan in zip(CHUNG_NHAN, CN_NHOM, ('Giấy phép', 'Đông y', 'Yoga', 'Quốc tế', 'Kỹ sư'))], 'Chọn loại giấy tờ') + '</div></section>' + dau_an_ht() + '''<section class="muc kh-muc"><div class="khung nhom-nut" style="justify-content:center">
  <a class="nut" href="dat-lich.html">Đặt lịch gặp</a><a class="nut vien" href="cham-soc.html">Xem cách tôi chăm sóc</a>
</div></section>
'''

# ================= ĐĂNG KÝ THÀNH VIÊN (Thầy giao 03/12/2026 21:50) =================
TINH_THANH = ['Hà Nội', 'Huế', 'Hải Phòng', 'Đà Nẵng', 'TP. Hồ Chí Minh', 'Cần Thơ',
              'An Giang', 'Bắc Ninh', 'Cà Mau', 'Cao Bằng', 'Đắk Lắk', 'Điện Biên', 'Đồng Nai', 'Đồng Tháp',
              'Gia Lai', 'Hà Tĩnh', 'Hưng Yên', 'Khánh Hòa', 'Lai Châu', 'Lâm Đồng', 'Lạng Sơn', 'Lào Cai',
              'Nghệ An', 'Ninh Bình', 'Phú Thọ', 'Quảng Ngãi', 'Quảng Ninh', 'Quảng Trị', 'Sơn La', 'Tây Ninh',
              'Thái Nguyên', 'Thanh Hóa', 'Tuyên Quang', 'Vĩnh Long']
# Thầy 11/12/2026: xếp theo nhóm cho gọn mắt; "Đạo tràng" đổi thành "Workshop".
QUAN_TAM_NHOM = [('Tự thực hành', ['Yoga trị liệu', 'Thiền và hơi thở', 'Dưỡng sinh, khí công', 'Ăn uống cân bằng']),
                 ('Chăm sóc và sản phẩm', ['Xoa bóp, bấm huyệt (YHCT)', 'Sản phẩm dưỡng sinh']),
                 ('Học tập và cộng đồng', ['Khóa đào tạo HLV / KTV', 'Workshop, sinh hoạt cộng đồng'])]
QUAN_TAM = [x for _, ds in QUAN_TAM_NHOM for x in ds]
BIET_QUA = ['Facebook', 'Zalo', 'Người quen giới thiệu', 'Chùa, đạo tràng', 'Tìm trên Google', 'Khác']

def _chon(ten, ds, kieu='checkbox'):
    return ''.join(f'<label class="chip"><input type="{kieu}" name="{ten}" value="{x}"><span>{x}</span></label>' for x in ds)



# Thầy 11/12/2026: năm danh xưng KHÔNG liệt kê sẵn. Dưới tranh là 5 nút to (kèm lời "Chạm vào từng danh xưng để tìm hiểu");
# bấm nút nào mở thẻ đó (kiểu flashcard): bấm lại thì đóng, bấm nút khác thì thẻ cũ đóng, cuộn ra khỏi thẻ hoặc rời trang thì tự đóng.
# JS: khối "Thành viên · thẻ danh xưng" trong main.js. Không có JS thì các thẻ hiện sẵn.
DX_GHI = ['Danh xưng ghi nhận mức độ gắn kết và cách bạn tham gia cộng đồng, không đánh giá đạo hạnh, trình độ tu tập hay giá trị con người.',
          'Mỗi danh xưng được người phụ trách xét duyệt, không tự nâng theo thời gian, số tiền hay lượt tương tác. Bạn không cần tự xin.',
          '<b>Phụng sự</b> là vai trò riêng, có thể đi cùng bất kỳ danh xưng nào. Đóng góp Minh Tâm và học phí là hai việc tách riêng.']
DX_MOI = ('Mời đăng ký thành viên', 'Đồng hành cùng Đức Nghiêm Trí: nhận thông tin lớp học, workshop, sinh hoạt cộng đồng và những chương trình dành riêng cho thành viên.')


def danh_xung_khoi():
    nut = ''.join(
        f'<button type="button" class="dx-nut{" dx-nut--ps" if k == "phung-su" else ""}" data-dx="{k}" aria-expanded="false" aria-controls="{k}">'
        f'{bt(b, "bt")}<b>{t}</b><span>{y}</span></button>' for k, b, t, y, *_ in DANH_XUNG)
    the = ''.join(
        f'<article class="dx-the{" dx-the--ps" if k == "phung-su" else ""}" id="{k}" data-dx-the aria-label="Danh xưng {t}">'
        f'<header class="dx-the__dau">{bt(b, "bt")}<div><h3>{t}</h3><p>{y}</p></div><button type="button" class="dx-dong" data-dx-dong aria-label="Đóng thẻ {t}">×</button></header>'
        f'<div class="dx-the__hai"><div><h4>Quyền lợi</h4><ul>{"".join(f"<li>{q}</li>" for q in ql)}</ul></div>'
        f'<div><h4>Được ghi nhận khi</h4><ul>{"".join(f"<li>{d}</li>" for d in dk)}</ul></div></div>'
        f'<a class="nut dx-chon" href="#form-dang-ky" data-chon-dx="{t}">Tôi mong muốn trở thành {t} →</a>'
        f'<ul class="dx-ghi">{"".join(f"<li>{g}</li>" for g in DX_GHI)}</ul></article>'
        for k, b, t, y, _, dk, ql in DANH_XUNG)
    return f'''<section class="muc dx" id="danh-xung"><div class="khung">
  <p class="dx__goi"><span aria-hidden="true">✦</span> Chạm vào từng danh xưng để tìm hiểu <span aria-hidden="true">✦</span></p>
  <div class="dx-nuts">{nut}</div>
  <div class="dx-mo-the">{the}</div>
  <div class="dx-moi">
    <a class="dx-moi__nut" href="#form-dang-ky"><span class="dx-moi__hoa" aria-hidden="true"><img src="assets/dau-nyd-96.png" alt="" width="36" height="36"></span>{DX_MOI[0]} <i aria-hidden="true">→</i></a>
    <p class="dx-moi__loi">{DX_MOI[1]} Đăng ký xong, bạn là <b>Sơ duyên</b> ngay.</p>
  </div>
</div></section>'''


dang_ky = f'''
{bia_tranh('thanh-vien', 'Tranh Thành viên Học viện Sức khỏe Tỉnh thức: hoa hướng dương vàng nở trên mặt hồ giữa núi rừng lúc bình minh; năm danh xưng Sơ duyên, Thiện hữu, Tinh tấn, Hộ trì, Phụng sự và nút Đăng ký thành viên', 'Thành viên · Học viện Sức khỏe Tỉnh thức',
    vung=[(h, t, x, y, w, c) for h, t, x, y, w, c in TV_O], ca_tranh=True, lop='tv-bia',
    phu='<a class="tv-bia__moi" href="#form-dang-ky" style="left:26%;top:78.6%;width:47%;height:8.4%">Mời đăng ký thành viên <i aria-hidden="true">→</i></a>')}
{danh_xung_khoi()}
<section class="muc dk" id="dang-ky-form"><div class="khung dk__luoi">
  <div class="dk__gioi-thieu hien-dan">
    <p class="so-muc"><b>·</b><i></i>Đơn đăng ký thành viên</p>
    <p class="mo">Bạn điền vài dòng, tôi sẽ liên hệ qua Zalo để mời bạn vào cộng đồng và gợi ý lộ trình phù hợp.</p>

  </div>
  <form class="form the dk__form hien-dan" id="form-dang-ky" data-dang-ky="Đăng ký thành viên · Học viện Sức khỏe Tỉnh thức" data-gui="sheet" novalidate>
    <label class="dk__bay" aria-hidden="true">Bỏ trống ô này<input name="website" tabindex="-1" autocomplete="off"></label>
    <label>Họ và tên <em>*</em><input name="Họ tên" required autocomplete="name"></label>
    <div class="hai">
      <label>Ngày tháng năm sinh <em>*</em><input name="Ngày sinh" type="date" required autocomplete="bday" min="1920-01-01"></label>
      <label>Số điện thoại Zalo <em>*</em><input name="Điện thoại Zalo" type="tel" required autocomplete="tel" inputmode="tel" pattern="[0-9 .+]{{9,15}}" placeholder="09xx xxx xxx"></label>
    </div>
    <div class="hai">
      <label>Tỉnh, thành đang sống <em>*</em><select name="Tỉnh thành" required><option value="">Chọn tỉnh, thành</option>{''.join(f'<option>{t}</option>' for t in TINH_THANH)}<option>Ngoài Việt Nam</option></select></label>
      <label>Email <small>(không bắt buộc)</small><input name="Email" type="email" autocomplete="email"></label>
    </div>
    <fieldset class="dk__dx"><legend>Danh xưng bạn mong muốn</legend><div class="chips">{_chon('Danh xưng mong muốn', [t for _, _, t, *_ in DANH_XUNG], 'radio').replace('value="Sơ duyên"', 'value="Sơ duyên" checked', 1)}</div><small class="dk__goi-y">Đăng ký xong bạn là Sơ duyên ngay. Các danh xưng khác được ghi nhận dần theo hoạt động thực tế. <a href="#danh-xung">Xem quyền lợi</a></small></fieldset>
    <fieldset data-it-nhat-mot class="dk-qt"><legend>Mối quan tâm <em>*</em> <small>(chọn một hoặc nhiều)</small></legend>{''.join(f'<div class="dk-qt__nhom"><p class="dk-qt__ten">{n}</p><div class="dk-qt__o">{_chon("Mối quan tâm", ds)}</div></div>' for n, ds in QUAN_TAM_NHOM)}</fieldset>
    <fieldset><legend>Bạn muốn tham gia theo cách nào?</legend><div class="chips">{_chon('Hình thức', ['Trực tuyến', 'Trực tiếp tại Quảng Ngãi', 'Cả hai'], 'radio')}</div></fieldset>
    <label>Bạn biết đến Quý Nhơn qua đâu?<select name="Biết đến qua"><option value="">Chọn một</option>{''.join(f'<option>{t}</option>' for t in BIET_QUA)}</select></label>
    <label>Điều bạn mong muốn <small>(không bắt buộc)</small><textarea name="Mong muốn" rows="3" maxlength="500"></textarea><small class="dk__goi-y">Xin đừng ghi chi tiết bệnh lý ở đây. Khi cần, tôi sẽ hỏi trực tiếp khi trao đổi.</small></label>
    <label class="dk__dong-y"><input type="checkbox" name="Đồng ý lưu và liên hệ" value="Có" required><span>Tôi đồng ý để Đức Nghiêm Trí lưu các thông tin trên và liên hệ với tôi qua Zalo hoặc điện thoại về hoạt động của Học viện. Tôi có thể yêu cầu xóa thông tin bất cứ lúc nào qua Zalo 0915.472.315. <em>*</em></span></label>
    <div class="nhom-nut" style="margin-top:6px"><button class="nut" type="submit">Gửi đăng ký</button><button class="nut vien" type="button" data-gui-zalo>Gửi qua Zalo</button></div>
    <p class="thong-bao" role="status"></p>
  </form>
</div></section>
'''


# ================= CỔNG ĐĂNG NHẬP (Thầy giao 03/12/2026 21:55) =================
# Cộng đồng trực tuyến ngay trên web đang được xây dựng (Thầy bỏ Connecty 03/12/2026 21:58).
BUOC_TV = [('Đăng ký', 'Điền đơn thành viên trên web này.'),
           ('Quý Nhơn duyệt', 'Tôi đọc đơn và nhắn Zalo để làm quen.'),
           ('Nhận lời mời', 'Khi cộng đồng trên web mở, bạn nhận lời mời qua Zalo.'),
           ('Đăng nhập', 'Bạn đăng nhập ngay tại cổng này để cùng học và thực hành.')]
# Cổng đăng nhập thành viên đã bỏ (Thầy 03/12/2026 22:24: người xem không cần đăng nhập). Trang cũ chuyển sang Đăng ký.
dang_nhap = '''
<section class="muc dn"><div class="khung dn__khung">
  <h1>Đăng ký thành viên</h1>
  <p class="mo">Trang này đã chuyển. <a href="dang-ky.html">Mời bạn sang trang Đăng ký thành viên →</a></p>
</div></section>
<script>location.replace('dang-ky.html')</script>
'''

tim_kiem = '''
<section class="muc tk"><div class="khung tt-doc">
  <p class="so-muc"><b>·</b><i></i>Tiện ích</p>
  <h1 class="chu-vua tk__h1">Tìm kiếm</h1>
  <form class="tk__o" role="search" action="" data-tk-form><label class="an" for="tk-o">Tìm trong web</label>
    <input id="tk-o" name="q" type="search" placeholder="Ví dụ: vai gáy, hơi thở, Yoga trị liệu" autocomplete="off" enterkeyhint="search"></form>
  <p class="tk__dem" role="status" aria-live="polite"></p>
  <div class="tk__kq" data-tk-kq></div>
</div></section>
<script src="assets/tim-kiem.js" defer></script>
'''

# ---------- Thế giới Pháp Lành (mục menu riêng từ 05/12/2026; Thầy duyệt bản bấm thử và cho đưa lên web 05/12/2026) ----------
# Bản P1: khung công khai. Chưa có pháp nào được đăng (cả 108 pháp chờ Thầy viết theo mẫu và duyệt).
# Thêm pháp sau này: dữ liệu pháp sẽ nằm trong cơ sở dữ liệu (D1) và trang quản trị, không viết cứng ở đây.
_A = 'fill="rgba(225,182,91,.18)"'
PL_LOI = [  # (địa chỉ, tên, mô tả, nhu cầu thường gặp, từ khóa tìm)
    ('dau-moi', 'Đau mỏi và phục hồi cơ thể', 'Cổ vai gáy, lưng, khớp cứng sau ngày dài.', ['Đau mỏi cổ vai gáy', 'Đau lưng, cứng cơ', 'Cứng khớp, mỏi cơ', 'Ngồi lâu, ít vận động'], 'vai gay co lung khop moi co cung co van dong ngoi lau'),
    ('the-luc', 'Mệt mỏi và nuôi dưỡng thể lực', 'Khi thân thể thiếu năng lượng, cần nạp lại từ từ.', ['Mệt mỏi, thiếu năng lượng', 'Muốn khỏe lên từ từ'], 'met moi thieu nang luong duoi suc the luc'),
    ('hoi-tho', 'Hơi thở và điều hòa cơ thể', 'Học thở chậm, thở sâu, trở về với nhịp của mình.', ['Muốn học cách thở và thư giãn', 'Hồi hộp, thở gấp'], 'hoi tho tho thu gian hoi hop'),
    ('giac-ngu', 'Giấc ngủ và phục hồi', 'Dịu thân, lắng tâm trước khi ngủ.', ['Khó ngủ', 'Ngủ không sâu'], 'kho ngu mat ngu giac ngu nghi ngoi'),
    ('dinh-duong', 'Dinh dưỡng và tiêu hóa', 'Ăn chậm, ăn thuận tự nhiên, hiểu thực phẩm.', ['Ăn uống thất thường', 'Muốn cải thiện thói quen ăn uống'], 'an uong dinh duong tieu hoa thuc pham'),
    ('cam-xuc', 'Cảm xúc và cân bằng nội tâm', 'Nhận biết, ôm ấp và chuyển hóa cảm xúc.', ['Căng thẳng', 'Lo lắng', 'Buồn giận'], 'cang thang lo lang buon gian cam xuc stress ap luc'),
    ('tinh-thuc', 'Tâm trí và tỉnh thức', 'Tập trung, chánh niệm, sống có mặt.', ['Khó tập trung', 'Muốn sống tỉnh thức hơn'], 'tap trung thien tinh thuc chanh niem'),
    ('song-lanh', 'Sống lành và phát triển toàn diện', 'Xây thói quen tốt, sống hài hòa với thiên nhiên.', ['Chăm sóc sức khỏe chủ động', 'Thói quen sống lành'], 'song lanh thoi quen chu dong thien nhien'),
]
PL_NHOM = [  # (mã nhóm, tên, mô tả). Tên và thứ tự theo đặc tả Thực hành (Thầy duyệt bảng ghép 12/12/2026); mã nhóm và chữ mã pháp giữ như cũ
    ('tri-phap', 'Trở về với chính mình', 'Nhận thức, tự quan sát, minh triết.'),        # trước: Trí Pháp
    ('khi-phap', 'Hơi thở tỉnh thức', 'Hơi thở, thư giãn, nhận biết hơi thở.'),         # Khí Pháp
    ('than-phap', 'Thân thể tỉnh thức', 'Vận động, tư thế, cơ xương khớp, phục hồi.'),  # Thân Pháp
    ('duong-phap', 'Ăn uống tỉnh thức', 'Dinh dưỡng, dưỡng sinh, thảo mộc.'),           # Dưỡng Pháp
    ('nghi-phap', 'Nghỉ ngơi và tái tạo', 'Giấc ngủ, nghỉ ngơi, phục hồi.'),            # Nghỉ Pháp
    ('tam-phap', 'Tâm thức và cảm xúc', 'Thiền, cảm xúc, an trú.'),                      # Tâm Pháp
    ('nhan-phap', 'Lời nói và quan hệ', 'Tình thương, giao tiếp, kết nối.'),            # Nhân Pháp
    ('sinh-phap', 'Sống tỉnh thức mỗi ngày', 'Môi trường, thiên nhiên, nhịp sinh học.'),  # Sinh Pháp
    ('dao-phap', 'Biết ơn và phụng sự', 'Đạo đức, từ ái, nghệ thuật sống tỉnh thức.'),  # Đạo Pháp
]
# Mã pháp = chữ cái của nhóm + 2 số (GĐ C, Thầy đồng ý 05/12/2026): T01, K01…
PL_CHU = {'than-phap': 'T', 'khi-phap': 'K', 'duong-phap': 'D', 'nghi-phap': 'G', 'tam-phap': 'M', 'tri-phap': 'R', 'nhan-phap': 'N', 'sinh-phap': 'S', 'dao-phap': 'O'}
PL_LO_TRINH = ['Chăm sóc cổ vai gáy', 'Nuôi dưỡng giấc ngủ', 'Thư giãn và cân bằng nội tâm', 'Nuôi dưỡng thể lực', 'Chăm sóc sức khỏe chủ động']
PL_BIEU_HIEN = ['Đau cổ vai gáy', 'Đau lưng', 'Cứng khớp', 'Mỏi cơ', 'Khó ngủ', 'Mệt mỏi', 'Căng thẳng', 'Lo lắng', 'Ăn uống thất thường', 'Khó tập trung', 'Ít vận động']
# Từ đồng nghĩa cho ô tìm (không dấu): người gõ → từ khóa trong PL_LOI
PL_DONG_NGHIA = {'tho dung': 'hoi tho', 'mat ngu': 'kho ngu', 'ngu khong duoc': 'kho ngu', 'moi co': 'vai gay', 'dau co': 'vai gay', 'cung co': 'vai gay', 'dau vai': 'vai gay',
                 'stress': 'cang thang', 'ap luc': 'cang thang', 'lo au': 'lo lang', 'met': 'met moi', 'duoi suc': 'met moi', 'an uong': 'dinh duong',
                 'tieu hoa': 'dinh duong', 'thien': 'tinh thuc', 'tap trung': 'tinh thuc', 'van dong': 'van dong', 'tho': 'hoi tho', 'hit tho': 'hoi tho'}
# Dấu hiệu cần đi khám ngay: ô tìm hiện nhắc gọi 115 (Thầy xem trong bản bấm thử 05/12/2026)
PL_CO_DO = ['dau nguc', 'tuc nguc', 'kho tho du doi', 'yeu liet', 'te nua nguoi', 'meo mieng', 'sot cao', 'dau dau du doi', 'ngat', 'co giat']
PL_ICON_LOI = {
 'dau-moi': f'<circle cx="32" cy="15" r="7" {_A}/><path d="M12 52c0-13 9-21 20-21s20 8 20 21"/><path d="M20 30l-5-6M44 30l5-6M24 26l-2-6M40 26l2-6"/><circle cx="32" cy="37" r="1.6" fill="currentColor"/><circle cx="32" cy="43" r="1.6" fill="currentColor"/><circle cx="32" cy="49" r="1.6" fill="currentColor"/>',
 'the-luc': f'<path d="M8 46h48"/><path d="M18 46a14 14 0 0 1 28 0z" {_A}/><path d="M32 22v-8M20 27l-5-5M44 27l5-5M13 38H7M57 38h-6"/><path d="M14 54h36" opacity=".6"/>',
 'hoi-tho': '<path d="M8 24h26a7 7 0 1 0-7-7"/><path d="M8 34h38a7 7 0 1 1-7 7"/><path d="M8 44h18"/>',
 'giac-ngu': f'<path d="M40 10a22 22 0 1 0 14 32A17 17 0 0 1 40 10z" {_A}/><path d="M18 12l1.6 3.4 3.4 1.6-3.4 1.6L18 22l-1.6-3.4L13 17l3.4-1.6z"/><path d="M50 52l1 2 2 1-2 1-1 2-1-2-2-1 2-1z"/>',
 'dinh-duong': f'<path d="M10 34h44a22 22 0 0 1-44 0z" {_A}/><path d="M24 27c-3-4 3-6 0-11M32 27c-3-4 3-6 0-11"/><path d="M40 30L54 10M45 31L58 13"/>',
 'cam-xuc': f'<path d="M32 52S12 40 12 25a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 15-20 27-20 27z" {_A}/><path d="M22 31c3-3 6-3 10 0s7 3 10 0"/>',
 'tinh-thuc': f'<circle cx="32" cy="14" r="5"/><path d="M32 20c-6 0-9 6-9 13M32 20c6 0 9 6 9 13M23 33c-4 3-5 7-1 9M41 33c4 3 5 7 1 9"/><path d="M12 47c8-5 32-5 40 0-8 6-32 6-40 0z" {_A}/><path d="M16 12a18 18 0 0 1 32 0" stroke-dasharray="2 4"/>',
 'song-lanh': f'<circle cx="32" cy="22" r="14" {_A}/><path d="M32 54V28M32 38l-8-7M32 33l7-6"/><path d="M32 54c-4 0-8 1-11 4M32 54c4 0 8 1 11 4M14 58h36"/>',
}
PL_ICON_NHOM = {
 'than-phap': f'<circle cx="32" cy="11" r="5" {_A}/><path d="M32 17v20M32 23L19 9M32 23L45 9M32 37l-9 16M32 37l9 16"/><path d="M18 56h28"/>',
 'khi-phap': '<circle cx="32" cy="32" r="6" fill="rgba(225,182,91,.25)"/><circle cx="32" cy="32" r="14" stroke-dasharray="30 8"/><circle cx="32" cy="32" r="23" stroke-dasharray="44 14" opacity=".7"/>',
 'duong-phap': f'<path d="M14 32h30v5a15 15 0 0 1-30 0z" {_A}/><path d="M44 34h4a5 5 0 0 1 0 10h-6M10 54h40"/><path d="M29 24c-7-4-7-12 2-17 6 6 4 13-2 17zM30 23l2-12"/>',
 'nghi-phap': '<path d="M12 36c4 5 12 5 16 0M36 36c4 5 12 5 16 0M14 40l-2 3M26 40l2 3M38 40l-2 3M50 40l2 3"/><path d="M38 12h8l-8 9h8M48 4h5l-5 6h5"/>',
 'tam-phap': f'<path d="M32 50c-7-7-7-19 0-28 7 9 7 21 0 28z" {_A}/><path d="M32 50c-11-2-17-11-17-21 8 2 15 9 17 21zM32 50c11-2 17-11 17-21-8 2-15 9-17 21z"/><path d="M10 54h44"/>',
 'tri-phap': f'<path d="M32 30c-6-5-4-13 0-20 4 7 6 15 0 20z" {_A}/><path d="M14 36c4 7 32 7 36 0z"/><path d="M22 44h20l-3 8H25z" {_A}/><path d="M19 18l-4-4M45 18l4-4M32 6V3"/>',
 'nhan-phap': f'<circle cx="23" cy="20" r="5"/><circle cx="41" cy="20" r="5"/><path d="M12 50c0-10 5-17 11-17s11 7 11 17M30 50c0-10 5-17 11-17s11 7 11 17"/><path d="M32 13s-5-3-5-6a2.5 2.5 0 0 1 5-1 2.5 2.5 0 0 1 5 1c0 3-5 6-5 6z" {_A}/>',
 'sinh-phap': f'<circle cx="45" cy="17" r="6" {_A}/><path d="M6 46l17-21 10 12 7-7 18 16z"/><path d="M6 53c4-2 8-2 12 0s8 2 12 0 8-2 12 0 8 2 12 0"/>',
 'dao-phap': '<path d="M12 58c5-14 30-12 24-25s-14-13-7-22"/><path d="M30 58c4-12 22-11 17-23s-11-12-5-19"/><path d="M21 56c4-12 26-11 20-24s-12-12-6-20" stroke-dasharray="2 4" opacity=".7"/><circle cx="34" cy="8" r="3" fill="rgba(225,182,91,.4)"/>',
}
PL_DEN = ('<svg viewBox="0 0 64 64" fill="none" stroke="#E1B65B" stroke-width="2" aria-hidden="true"><circle cx="32" cy="32" r="28" stroke-dasharray="150 26" transform="rotate(-62 32 32)"/>'
          '<circle cx="32" cy="24" r="7" fill="#F3D386" stroke="none"/><path d="M32 46c-4-3-4-9 0-13 4 4 4 10 0 13z" fill="#E393A1" stroke="none"/>'
          '<path d="M32 47c-6-1-9-5-9-10 4 1 8 5 9 10zM32 47c6-1 9-5 9-10-4 1-8 5-9 10z" fill="#EBB3BC" stroke="none"/></svg>')


def pl_icon(inner):
    return f'<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'


def pl_cham12(n):
    import math
    return '<svg class="pl-cham" viewBox="0 0 106 106" aria-hidden="true">' + ''.join(
        f'<circle cx="{53 + 49 * math.cos(i / 12 * 2 * math.pi - math.pi / 2):.1f}" cy="{53 + 49 * math.sin(i / 12 * 2 * math.pi - math.pi / 2):.1f}" r="2.6" fill="{"#F3D386" if i < n else "rgba(244,237,223,.22)"}"/>'
        for i in range(12)) + '</svg>'


def pl_huy(inner, n=None):
    return f'<span class="pl-huy">{pl_icon(inner)}{pl_cham12(n) if n is not None else ""}</span>'


def pl_so_nhom(k):
    return 0  # số pháp đã đăng của nhóm; sẽ đọc từ dữ liệu khi có pháp được duyệt


PL_CANH = '''<svg class="pl-hero__tranh" viewBox="0 0 600 420" role="img" aria-label="Tranh vẽ: lối đá bên hồ, rặng tre và ngọn đèn Minh Tâm"><defs><linearGradient id="plTr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16382F"/><stop offset="1" stop-color="#0A1A16"/></linearGradient><radialGradient id="plDen" cx=".72" cy=".28" r=".35"><stop offset="0" stop-color="#F3D386" stop-opacity=".55"/><stop offset="1" stop-color="#F3D386" stop-opacity="0"/></radialGradient><linearGradient id="plNuoc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D4A40"/><stop offset="1" stop-color="#0C2621"/></linearGradient></defs>
<rect width="600" height="420" fill="url(#plTr)"/><rect width="600" height="420" fill="url(#plDen)"/>
<g stroke="#2E5E4F" stroke-width="7" stroke-linecap="round">''' + ''.join(f'<line x1="{x}" y1="420" x2="{x + (6 if i % 2 else -4)}" y2="{20 + i * 12}"/>' for i, x in enumerate([40, 78, 112, 520, 556])) + '''</g>
<g fill="#2E5E4F">''' + ''.join(f'<ellipse cx="{x + (18 if i % 2 else -18)}" cy="{y}" rx="22" ry="5" transform="rotate({-25 if i % 2 else 25} {x} {y})"/>' for i, (x, y) in enumerate([(40, 90), (78, 140), (112, 70), (520, 110), (556, 60), (42, 200), (110, 230)])) + '''</g>
<g stroke="#4A7A6A" stroke-width="1.5" opacity=".6">''' + ''.join(f'<line x1="{x - 5}" y1="{y}" x2="{x + 5}" y2="{y}"/>' for x in [40, 78, 112, 520, 556] for y in [90, 170, 250, 330]) + '''</g>
<path d="M0 300C120 280 220 290 300 300S480 310 600 296V420H0z" fill="url(#plNuoc)"/>
<g stroke="#F3D386" stroke-opacity=".35">''' + ''.join(f'<line x1="{370 - i * 10}" y1="{y}" x2="{470 + i * 10}" y2="{y}"/>' for i, y in enumerate([318, 334, 350, 366])) + '''</g>
<g fill="#C9BFA8">''' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}"/><ellipse cx="{x}" cy="{y - 3}" rx="{w}" ry="{h}" fill="#E2D9C3"/>' for x, y, w, h in [(300, 410, 70, 16), (340, 372, 54, 12), (372, 344, 42, 10), (398, 322, 32, 8)]) + '''</g>
<g transform="translate(430 120)"><circle r="46" fill="none" stroke="#E1B65B" stroke-width="5" stroke-dasharray="250 40" transform="rotate(-70)"/><circle r="14" fill="#F3D386"/>
<g opacity=".9"><ellipse cx="0" cy="22" rx="9" ry="16" fill="#E393A1"/><ellipse cx="-16" cy="26" rx="8" ry="14" transform="rotate(-35 -16 26)" fill="#EBB3BC"/><ellipse cx="16" cy="26" rx="8" ry="14" transform="rotate(35 16 26)" fill="#EBB3BC"/></g></g>
<g fill="#E2D9C3" opacity=".9"><ellipse cx="250" cy="250" rx="34" ry="12"/><ellipse cx="190" cy="262" rx="22" ry="9"/></g></svg>'''

PL_CONG_TU = ('<svg class="pl-cong-tu__hinh" viewBox="0 0 300 300" role="img" aria-label="Hình vẽ: mọi người ngồi quanh ngọn đèn"><circle cx="150" cy="150" r="140" fill="#123B32"/>'
              '<circle cx="150" cy="150" r="96" fill="none" stroke="#E1B65B" stroke-opacity=".25" stroke-dasharray="3 7"/><circle cx="150" cy="150" r="58" fill="#F3D386" opacity=".12"/>'
              + ''.join(
                  '<g transform="translate({:.1f} {:.1f})" fill="none" stroke="#F3D386" stroke-width="2" stroke-linecap="round"><circle cy="-13" r="5" fill="#0E241D"/>'
                  '<path d="M-8 6c0-8 3-12 8-12s8 4 8 12" fill="#0E241D"/><path d="M-15 9c5-4 25-4 30 0-5 5-25 5-30 0z" fill="#1E4A3E"/></g>'.format(
                      150 + 96 * __import__('math').cos(i / 8 * 2 * __import__('math').pi - __import__('math').pi / 2),
                      150 + 96 * __import__('math').sin(i / 8 * 2 * __import__('math').pi - __import__('math').pi / 2)) for i in range(8))
              + PL_DEN.replace('<svg ', '<svg x="110" y="110" width="80" height="80" ') + '</svg>')


def pl_ban_do(tram, dich, phu_dich):
    """Bản đồ leo núi: tram = [(tên, dòng phụ, trạng thái 'dang'|'toi'|'cho', nhãn vùng hay '')], từ chân núi lên."""
    n = len(tram)
    def day(x1, x2, net=True):
        return (f'<svg class="pl-day" viewBox="0 0 100 34" preserveAspectRatio="none" aria-hidden="true"><path d="M{x1} 0C{x1} 17 {x2} 17 {x2} 34" fill="none" '
                f'stroke="rgba(244,237,223,.35)" stroke-width="2" stroke-dasharray="5 6" vector-effect="non-scaling-stroke"/></svg>')
    h = day(50, 75 if (n - 1) % 2 else 25)
    for i in range(n - 1, -1, -1):
        ten, phu, tt, vung = tram[i]
        if i < n - 1:
            h += day(75 if (i + 1) % 2 else 25, 75 if i % 2 else 25)
        h += (f'<div class="pl-tram pl-tram--{tt}"><div class="pl-tram__nut{" phai" if i % 2 else ""}"><span class="pl-tram__cham">{i + 1}</span>'
              f'<span class="pl-tram__chu">{ten}<small>{phu}</small>{"<span class=pl-o-day>Bắt đầu từ đây</span>" if tt == "dang" else ""}</span></div></div>')
        if vung:
            h += f'<p class="pl-vung">{vung}</p>'
    nui = ('<svg class="pl-ban-do__nui" viewBox="0 0 400 900" preserveAspectRatio="none" aria-hidden="true"><path d="M0 330L90 190 150 260 230 120 300 210 400 90V900H0z" fill="#1F5144" opacity=".35"/>'
           '<path d="M0 560L120 430 210 520 300 400 400 480V900H0z" fill="#16392F" opacity=".5"/></svg>')
    return (f'<div class="pl-ban-do hien-dan">{nui}<div class="pl-dich">{PL_DEN}<b>{dich}</b><small>{phu_dich}</small></div>{h}<p class="pl-vung">Điểm khởi hành</p></div>'
            '<div class="pl-chu-giai"><span><i class="g1"></i>Đã đi qua</span><span><i class="g2"></i>Đang ở đây</span><span><i class="g3"></i>Phía trước</span></div>')


PL_BAN_DO = pl_ban_do([('Pháp đầu tiên', 'một pháp bất kỳ', 'dang', 'Chân núi · Cấp 1')]
                      + [(t, 'đang biên soạn', 'cho', 'Sườn núi · Cấp 2 · chọn lộ trình hợp với mình' if i == 0 else '') for i, t in enumerate(PL_LO_TRINH)],
                      'Hành trình Thân – Tâm – Trí', 'Cấp 3 · đích đến dài hạn')

# Tranh "Hành Trình Tỉnh Thức" Thầy gửi 06/12/2026 thay bản đồ vẽ tay (PL_BAN_DO để dành).
# Ảnh gốc + mã xóa logo sen cũ, đặt logo Hơi thở tỉnh thức: anh-goc/bia/ (xoa_vung.py, sua_chu_hanh_trinh.py, xuat.py).
# Lộ trình chưa có trang riêng: mỗi chặng tạm dẫn tới lối chăm sóc gần nhất.
PL_HT_O = [('phap-lanh/tim.html', 'Cấp 1 · Pháp đầu tiên', 'Một pháp bất kỳ để khởi hành trên hành trình của riêng bạn.', 28.3, 72.3, 41, 9.1),
           ('phap-lanh/loi-dau-moi.html', 'Chăm sóc cổ vai gáy', 'Giải tỏa căng cứng, phòng ngừa và cải thiện các vấn đề thường gặp.', 18.1, 62.8, 39.6, 7.8),
           ('phap-lanh/loi-giac-ngu.html', 'Nuôi dưỡng giấc ngủ', 'Ngủ sâu, đủ và chất lượng để phục hồi thân – tâm.', 22.5, 54.4, 37.6, 6.8),
           ('phap-lanh/loi-cam-xuc.html', 'Thư giãn và cân bằng nội tâm', 'Giải tỏa căng thẳng, ổn định cảm xúc, an trú hiện tại.', 32.2, 45.6, 38.1, 7.8),
           ('phap-lanh/loi-the-luc.html', 'Nuôi dưỡng thể lực', 'Vận động phù hợp, tăng sức bền và năng lượng.', 45.9, 38.4, 35.2, 6.2),
           ('phap-lanh/loi-song-lanh.html', 'Chăm sóc sức khỏe chủ động', 'Làm chủ sức khỏe, sống bền vững.', 59.6, 29.9, 34.7, 7.5),
           ('phap-lanh/lo-trinh.html', 'Cấp 3 · Hành trình Thân – Tâm – Trí', 'Đích đến dài hạn.', 2, 26.7, 39, 15),
           ('phap-lanh/lo-trinh.html', 'Sườn núi · Cấp 2', 'Chọn lộ trình phù hợp với mình.', 74.5, 49.8, 24, 7.4),
           ('phap-lanh/tim.html', 'Chân núi · Cấp 1', 'Điểm khởi hành.', 73.8, 73.6, 23.5, 5.4)]


def pl_hanh_trinh(goc):
    o = PL_HT_O
    li = lambda x, so='': f'<li><a href="{goc}{x[0]}">{f"<i>{so}</i>" if so else ""}<b>{x[1].split(" · ")[-1]}</b><span>{x[2]}</span></a></li>'
    ic = ['con-duong', 'cot-song', 'ngu', 'thien', 'van-dong', 'song-lanh', '_hoa']
    ngan = ['Pháp đầu tiên', 'Cổ vai gáy', 'Giấc ngủ', 'Nội tâm', 'Thể lực', 'Chủ động', 'Thân – Tâm – Trí']
    nut = [(goc + x[0], k, t) for x, k, t in zip(o, ic, ngan)]
    # Thầy bỏ biểu đồ tháp (06/12/2026: "xấu quá") và muốn chính tranh là các nút nhấn: điện thoại xem cả tranh, chạm từng chặng.
    them = ('<p class="bia-tranh__nhan">Mỗi chặng trên tranh là một nút, chạm để mở</p>'
            + '<p class="pl-ghi giua">Các lộ trình đang được biên soạn; trong lúc chờ, mỗi chặng dẫn tới lối chăm sóc gần nhất.</p>'
            '<p class="pl-ht__ba">Thân khỏe · Tâm an · Trí sáng</p>')
    return bia_tranh('hanh-trinh', 'Tranh Hành Trình Tỉnh Thức: con đường sáng uốn từ chân núi lên đỉnh núi lúc bình minh; Cấp 1 Pháp đầu tiên, Cấp 2 năm lộ trình Chăm sóc cổ vai gáy, Nuôi dưỡng giấc ngủ, Thư giãn và cân bằng nội tâm, Nuôi dưỡng thể lực, Chăm sóc sức khỏe chủ động, Cấp 3 Hành trình Thân – Tâm – Trí; Thân khỏe, Tâm an, Trí sáng',
                     'Hành Trình Tỉnh Thức · Biết mình đang ở đâu, đi về đâu',
                     vung=[(goc + h, t, x, y, w, c) for h, t, _, x, y, w, c in o], them=them, goc=goc,
                     w=1024, h=1536, the='h2', ma='h2-hanh-trinh', lop='bia-tranh--doc pl-ht-bia', ca_tranh=True)


# Tranh "Ba Không Gian Thực Hành" (Thầy gửi 06/12/2026) thay 3 thẻ chờ cũ: cả thẻ trên tranh là nút (biểu tượng nhỏ và nút "Sắp mở" nằm trong thẻ),
# dẫn tới lời ghi "Sắp mở" ngay dưới tranh vì ba không gian chưa có trang. Logo cũ trên tranh đã thay bằng hoa hướng dương (anh-goc/bia/).
PL_BKG = [('hoc-ma-vui', 'Góc trắc nghiệm và trò chơi', 'Học mà vui', 'Trắc nghiệm nhanh, đúng hay sai, ghép đôi, tình huống, vòng quay khám phá.', 18.4, 20.5),
          ('nhat-ky-tinh-thuc', 'Nhật ký tỉnh thức', 'Ghi lại điều bạn nhận ra', 'Cảm nhận sau thực hành, thói quen mới, thay đổi theo thời gian. Mặc định riêng tư.', 41.3, 21.3),
          ('hanh-trinh-cua-toi', 'Hành trình Pháp Lành của tôi', 'Theo dõi việc thực hành', 'Số lượt hoàn thành, pháp đã thực hành, lộ trình đang đi. Cần tài khoản thành viên.', 65, 22.4)]
PL_BA_KG = bia_tranh('ba-khong-gian', 'Tranh Ba Không Gian Thực Hành: Trải nghiệm, Ghi nhận, Theo dõi hành trình. Góc trắc nghiệm và trò chơi · Học mà vui; Nhật ký tỉnh thức · Ghi lại điều bạn nhận ra; Hành trình Pháp Lành của tôi · Theo dõi việc thực hành; Thân khỏe, Tâm an, Trí sáng',
                     'Ba không gian thực hành', vung=[('#' + k, f'{n} · {t} · Sắp mở', 9, y, 84.8, c) for k, n, t, _, y, c in PL_BKG],
                     them='<div class="pl-bkg-ghi">' + ''.join(f'<p id="{k}"><b>{n}</b> · {m} <span class="nhan-bs">Sắp mở</span></p>' for k, n, _, m, _, _ in PL_BKG) + '</div>',
                     w=1024, h=1536, the='h2', ma='h2-ba-khong-gian', lop='bia-tranh--doc pl-bkg-bia', ca_tranh=True)

# Tranh "Pháp Lành Cộng Tu" (Thầy gửi 06/12/2026) thay khung ảnh + chữ cũ; 3 biểu tượng và nút "Đăng ký nhận tin" là ô bấm.
PL_CONG_TU_BIA = bia_tranh('cong-tu', 'Tranh Pháp Lành Cộng Tu: Cùng nhau thực hành, lan tỏa Pháp Lành. Nhóm người ngồi trên đồi cỏ giơ tay đón bình minh; Thực hành cùng nhau, Nuôi dưỡng thói quen lành, Lan tỏa giá trị tốt đẹp; Đăng ký nhận tin',
                           'Pháp Lành cộng tu · Cùng nhau thực hành, lan tỏa Pháp Lành',
                           vung=[('dong-hanh.html', 'Thực hành cùng nhau · Hoạt động cộng đồng', 68.5, 24, 26, 12),
                                 ('phap-lanh/lo-trinh.html', 'Nuôi dưỡng thói quen lành · Bản đồ hành trình', 68.5, 37.8, 26, 12),
                                 ('tinh-thuc/den-minh-tam.html', 'Lan tỏa giá trị tốt đẹp · Đèn Minh Tâm', 68.5, 51.6, 26, 12),
                                 ('dang-ky.html', 'Đăng ký nhận tin', 66.8, 71.6, 28.6, 11)],
                           them='<p class="pl-ghi giua">Một pháp, cùng một giờ, mỗi người một nơi, hoặc ngồi chung tại đạo tràng. Lịch cộng tu trực tuyến và tại đạo tràng đang chuẩn bị.</p>',
                           w=1536, h=1024, the='h2', ma='h2-cong-tu', lop='pl-cong-tu-bia', ca_tranh=True)


def pl_o_tim(q_mau=True):
    return ('<form class="pl-tim" role="search" action="phap-lanh/tim.html" data-pl-tim><label class="an" for="pl-q">Tìm bài thực hành</label>'
            '<input id="pl-q" name="q" type="search" placeholder="Ví dụ: mỏi vai gáy, khó ngủ" autocomplete="off" enterkeyhint="search">'
            '<button class="nut" type="submit">Tìm</button></form>')


def pl_chip(t, goc):
    return f'<a class="pl-chip" href="{goc}phap-lanh/tim.html?q={urllib.parse.quote(t)}">{t}</a>'


def pl_luoi_loi(goc):
    return '<div class="pl-loi-luoi">' + ''.join(
        f'<a class="pl-o pl-loi-the" href="{goc}phap-lanh/loi-{k}.html">{pl_huy(PL_ICON_LOI[k])}<h3>{t}</h3><p>{m}</p></a>' for k, t, m, _, _ in PL_LOI) + '</div>'


def pl_luoi_nhom(goc):
    return ('<div class="pl-nhom-luoi">' + ''.join(
        f'<a class="pl-o pl-nhom-o" href="{goc}phap-lanh/nhom-{k}.html" title="{m}" style="--m:{PL_MAU[k]}">{pl_huy(PL_ICON_NHOM[k], pl_so_nhom(k))}<b>{t}</b><small>{pl_so_nhom(k)}/12</small></a>' for k, t, m in PL_NHOM)
        + '</div><p class="pl-ghi" style="text-align:center">Mỗi chấm quanh biểu tượng là một pháp; chấm sáng là pháp đã đăng.</p>')


# Ba mục con của Thực hành (Thầy dặn 10/12/2026 tối, không ghi "108"): Pháp lành · Nguyện lành · Huyệt lành (108 huyệt đạo; Thầy chốt tên "Huyệt lành" 10/12 tối).
PL_TAB_GOC = [('pl-phap.html', 'Pháp lành', 'Chín nhóm, mỗi pháp một trang'),
          ('phap-lanh/108-loi-nguyen.html', 'Nguyện lành', 'Mỗi ngày một lời nguyện'),
          ('phap-lanh/108-huyet.html', 'Huyệt lành', 'Huyệt đạo, mỗi huyệt một trang')]


def pl_nav(goc, dang=''):
    # Lệnh tinh giản 13/12/2026: Huyệt lành ẩn chờ rà soát, chỉ hiện tab khi đang ở chính phân hệ đó
    PL_TAB = [x for x in PL_TAB_GOC if x[0] != 'phap-lanh/108-huyet.html' or dang.startswith('phap-lanh/108-huyet')]
    # 17/12/2026: 108 Pháp lành chưa có pháp nào đăng → bỏ tab (trừ khi đang ở chính trang đó); còn một tab thì không vẽ thanh tab
    PL_TAB = [x for x in PL_TAB if x[0] != 'pl-phap.html' or dang == 'pl-phap.html']
    # Trang Hỗ trợ của Thực hành (đặc tả 12/12/2026): không tô tab thư viện nào, thanh dưới là bốn lối Thực hành
    TH_HO_TRO = [('phap-lanh/tim.html', 'Hôm nay bạn cần gì?'), ('tinh-thuc/mot-ngay.html', 'Một ngày tỉnh thức'),
                 ('phap-lanh/an-toan.html', 'An toàn thực hành')]  # 17/12/2026: bỏ Bản đồ thực hành (trùng Năm bước ở /thuc-hanh/)
    if dang in dict(TH_HO_TRO):
        tabs = ''.join(f'<a class="pl-tab" href="{goc}{h}"><b>{t}</b><small>{m}</small></a>' for h, t, m in PL_TAB)
        phu = '<div class="khung pl-nav__phu">' + ''.join(f'<a href="{goc}{h}"{" aria-current=page" if h == dang else ""}>{t}</a>' for h, t in TH_HO_TRO) + '</div>'
        return f'<nav class="pl-nav" aria-label="Thực hành">{f"<div class=\"khung pl-tabs\">{tabs}</div>" if len(PL_TAB) > 1 else ""}{phu}</nav>'
    tab = ('phap-lanh/108-loi-nguyen.html' if dang.startswith('phap-lanh/108-loi-nguyen') else
           'phap-lanh/108-huyet.html' if dang.startswith('phap-lanh/108-huyet') else 'pl-phap.html')
    tabs = ''.join(f'<a class="pl-tab" href="{goc}{h}"{" aria-current=page" if h == tab else ""}><b>{t}</b><small>{m}</small></a>' for h, t, m in PL_TAB)
    phu = ''
    if tab == 'pl-phap.html':  # hai tab kia có thanh riêng của phân hệ
        ds = [('pl-phap.html#chin-nhom', 'Chín nhóm'), ('phap-lanh/an-toan.html', 'An toàn')]  # 13/12/2026: bỏ lối Thư mục tạm  # Thầy 10/12/2026: mục khác vào Thư mục tạm
        phu = '<div class="khung pl-nav__phu">' + ''.join(f'<a href="{goc}{h}"{" aria-current=page" if h == dang else ""}>{t}</a>' for h, t in ds) + '</div>'
    if len(PL_TAB) <= 1 and not phu:
        return ''
    return f'<nav class="pl-nav" aria-label="Thế giới Pháp Lành">{f"<div class=\"khung pl-tabs\">{tabs}</div>" if len(PL_TAB) > 1 else ""}{phu}</nav>'


PL_MAU = {'than-phap': '#D9824A', 'khi-phap': '#5B8FC9', 'duong-phap': '#D2A03A', 'nghi-phap': '#7A7FC4', 'tam-phap': '#4E9A6B',
          'tri-phap': '#8E877C', 'nhan-phap': '#CF7A88', 'sinh-phap': '#6E9F4F', 'dao-phap': '#B98A33'}
def pl_anh(ten, alt, lop='', rong='560', cao='249', tai='lazy'):
    return (f'<picture><source type="image/webp" srcset="assets/img/phap-lanh/{ten}.webp">'
            f'<img class="{lop}" src="assets/img/phap-lanh/{ten}.jpg" alt="{alt}" width="{rong}" height="{cao}" loading="{tai}" decoding="async"></picture>')


def pl_vong9():
    import math
    h = ''
    for i, (k, t, m) in enumerate(PL_NHOM):
        g = i / 9 * 2 * math.pi - math.pi / 2
        x, y = 50 + 40 * math.cos(g), 50 + 40 * math.sin(g)
        h += (f'<a class="pl-v9__o" href="phap-lanh/nhom-{k}.html" style="left:{x:.1f}%;top:{y:.1f}%;--m:{PL_MAU[k]}" title="{t}: {m}">'
              f'{pl_icon(PL_ICON_NHOM[k])}<span class="an">{t}</span></a>')
    return f'<div class="pl-v9">{h}<div class="pl-v9__tam">{PL_SEN}<b>108</b><small>Pháp Lành</small></div></div>'


# ===== 108 HUYỆT ĐẠI ĐẠO (Thầy giao 09/12/2026): phân hệ trong menu Pháp Lành =====
# Nội dung nằm NGOÀI mã: noi-dung/108-huyet-dai-dao/dao.json (9 đạo) + huyet/<slug>.json (mỗi huyệt một file, mẫu MAU-HUYET.json).
# Chỉ huyệt có review_status = "published" VÀ đủ điều kiện hdd_thieu() mới được sinh trang công khai. Nháp không ra web.
# Xem thử bản nháp trên máy (KHÔNG đưa lên web): cp -r site /tmp/xt && NQN_SITE=/tmp/xt NQN_XEM_THU=1 python3 build.py
# Tiến độ học lưu trên thiết bị (localStorage 'hdd-v1'), không cần đăng nhập. JS: site/assets/huyet-dai-dao.js. CSS: .hdd-* cuối style.css.
import os as _os
HDD_DIR = pathlib.Path(__file__).parent / 'noi-dung' / '108-huyet-dai-dao'
HDD_XEM_THU = _os.environ.get('NQN_XEM_THU') == '1'
HDD_GOC = 'phap-lanh/108-huyet-dai-dao/'
HDD_TRANG_CO_DINH = {'danh-sach', 'the-nho', 'tien-do'}
HDD_DAO = json.loads((HDD_DIR / 'dao.json').read_text(encoding='utf-8'))['dao']
HDD_DAO_ID = {d['id']: d for d in HDD_DAO}
HDD_HUYET = sorted((json.loads(p.read_text(encoding='utf-8')) for p in (HDD_DIR / 'huyet').glob('*.json')),
                   key=lambda h: (HDD_DAO_ID[h['dao']]['number'] if h.get('dao') in HDD_DAO_ID else 99, h.get('number', 999)))
HDD_TRANG_THAI = {'draft': 'Bản nháp', 'reviewing': 'Đang thẩm định', 'approved': 'Đã duyệt', 'published': 'Đã xuất bản'}
HDD_BANG_CHUNG = {'truyen-thong': 'Chủ yếu theo kinh nghiệm truyền thống YHCT', 'so-bo': 'Có nghiên cứu sơ bộ, số lượng ít',
                  'tong-quan': 'Có tổng quan nghiên cứu, kết quả còn hạn chế', 'chua-ro': 'Chưa đủ dữ liệu để đánh giá'}
HDD_AN_TOAN = {'thuong': ('', ''), 'than-trong': ('than-trong', 'Cần thận trọng'), 'chi-quan-sat': ('chi-quan-sat', 'Chỉ quan sát, không tự day ấn')}
HDD_GOC_NHIN = {'dinh': 'Nhìn từ đỉnh đầu', 'truoc': 'Nhìn chính diện', 'chinh-dien': 'Nhìn chính diện', 'nghieng': 'Nhìn nghiêng', 'sau': 'Nhìn từ sau'}
# Tám cửa tri thức (tên + câu ngắn theo bản Thầy giao) và lớp kiến thức của từng cửa (không trộn 4 lớp)
HDD_CUA = [('danh', 'Danh', 'Hiểu tên', 'sach'), ('hinh', 'Hình', 'Hiểu vị trí', 'ghim'), ('y', 'Y', 'Hiểu công năng', 'am-duong'),
           ('cam', 'Cảm', 'Nhận biết cơ thể', 'mat'), ('cham', 'Chạm', 'Pháp chăm sóc', 'ban-tay'), ('quan', 'Quán', 'Thiền quán', 'thien'),
           ('ngo', 'Ngộ', 'Bài học nhận thức', 'den'), ('hanh', 'Hành', 'Ứng dụng đời sống', 'mat-troi')]
HDD_LOP = {'giai-phau': 'Giải phẫu · Y học hiện đại', 'yhct': 'Lý luận và ứng dụng YHCT', 'bieu-tuong': 'Diễn giải biểu tượng',
           'dnt': 'Thực hành do Đức Nghiêm Trí biên soạn'}


def _hdd_r(v):
    """Giá trị rỗng (chuỗi, danh sách, từ điển toàn ô trống) → True."""
    if isinstance(v, dict):
        return all(_hdd_r(x) for x in v.values())
    if isinstance(v, list):
        return all(_hdd_r(x) for x in v)
    return v in (None, '', 0)


def hdd_thieu(h):
    """Những phần còn thiếu để được xuất bản (an toàn trước tiên). Danh sách rỗng = đủ điều kiện."""
    def g(*k):
        v = h
        for x in k:
            v = v.get(x) if isinstance(v, dict) else None
        return v
    thieu = []
    for k, ten in [(('name_vi',), 'tên Việt'), (('name_han',), 'chữ Hán'), (('code',), 'mã quốc tế'), (('meridian',), 'kinh lạc'),
                   (('location', 'description'), 'vị trí giải phẫu'), (('location', 'how_to_find'), 'cách xác định'),
                   (('evidence_level',), 'mức bằng chứng'), (('evidence', 'limits'), 'giới hạn bằng chứng'),
                   (('safety', 'level'), 'mức an toàn'), (('contemplation', 'script'), 'lời dẫn thiền'),
                   (('reflection_question',), 'câu hỏi tự vấn'), (('daily_action', 'action'), 'hành động trong ngày'),
                   (('flashcard', 'front_question'), 'thẻ nhớ mặt trước'), (('flashcard', 'back_answer'), 'thẻ nhớ mặt sau'),
                   (('review', 'reviewer'), 'người thẩm định'), (('review', 'date'), 'ngày thẩm định')]:
        if _hdd_r(g(*k)):
            thieu.append(ten)
    s = h.get('safety') or {}
    if _hdd_r(s.get('contraindications')) and _hdd_r(s.get('warnings')):
        thieu.append('chống chỉ định / cảnh báo')
    p = h.get('practice') or {}
    if p.get('self_touch') and s.get('level') != 'chi-quan-sat' and (_hdd_r(p.get('steps')) or _hdd_r(p.get('duration'))):
        thieu.append('các bước và thời lượng chăm sóc')
    if not [r for r in h.get('references') or [] if (r.get('title') or '').strip()]:
        thieu.append('nguồn tham khảo')
    anh = (h.get('image') or {}).get('file', '')
    if h.get('illustration_status') != 'da-duyet' or not anh or not (SITE / 'assets' / 'img' / 'huyet' / anh).exists():
        thieu.append('hình minh họa đã duyệt')
    return thieu


def hdd_cong_khai(h):
    return h.get('review_status') == 'published' and not hdd_thieu(h)


# Kiểm tra dữ liệu khi build: trùng địa chỉ, đạo lạ, huyệt "published" mà thiếu điều kiện (giữ ẩn và báo)
_hdd_slug = set()
for _h in HDD_HUYET:
    assert _h.get('dao') in HDD_DAO_ID, f"108 Huyệt: {_h.get('slug')} có đạo lạ '{_h.get('dao')}'"
    assert re.fullmatch(r'[a-z0-9-]+', _h.get('slug', '')), f"108 Huyệt: slug sai '{_h.get('slug')}'"
    assert _h['slug'] not in _hdd_slug and _h['slug'] not in HDD_DAO_ID and _h['slug'] not in HDD_TRANG_CO_DINH, f"108 Huyệt: trùng địa chỉ '{_h['slug']}'"
    assert _h.get('review_status') in HDD_TRANG_THAI, f"108 Huyệt: {_h['slug']} trạng thái lạ '{_h.get('review_status')}'"
    _hdd_slug.add(_h['slug'])
    if _h.get('review_status') == 'published' and hdd_thieu(_h):
        print(f"[108 Huyệt] {_h['slug']} ghi published nhưng còn thiếu: {', '.join(hdd_thieu(_h))} → CHƯA đăng")
HDD_HIEN = [h for h in HDD_HUYET if hdd_cong_khai(h) or HDD_XEM_THU]  # huyệt có trang riêng
HDD_HIEN_SLUG = {h['slug'] for h in HDD_HIEN}

DUONG['phap-lanh/108-huyet.html'] = HDD_GOC
TEN_DUONG[HDD_GOC] = 'Huyệt lành'
for _k, _t in (('danh-sach', 'Danh sách huyệt'), ('the-nho', 'Thẻ nhớ'), ('tien-do', 'Tiến độ của tôi')):
    DUONG[f'phap-lanh/108-huyet/{_k}.html'] = f'{HDD_GOC}{_k}/'
    TEN_DUONG[f'{HDD_GOC}{_k}/'] = _t
for _d in HDD_DAO:
    DUONG[f"phap-lanh/108-huyet/{_d['id']}.html"] = f"{HDD_GOC}{_d['id']}/"
    TEN_DUONG[f"{HDD_GOC}{_d['id']}/"] = f"Đạo {_d['name_vi']}"
for _h in HDD_HIEN:
    DUONG[f"phap-lanh/108-huyet/{_h['slug']}.html"] = f"{HDD_GOC}{_h['slug']}/"
    TEN_DUONG[f"{HDD_GOC}{_h['slug']}/"] = _h['name_vi']
KHONG_CHI_MUC |= {'phap-lanh/108-huyet/the-nho.html', 'phap-lanh/108-huyet/tien-do.html'}
# Đạo chưa có huyệt công khai: noindex, không vào sitemap (như các trang chờ khác)
for _d in HDD_DAO:
    if not any(h['dao'] == _d['id'] for h in HDD_HIEN) or HDD_XEM_THU:
        CHO_HOAN_THIEN.add(f"phap-lanh/108-huyet/{_d['id']}.html")
if not HDD_HIEN or HDD_XEM_THU:
    CHO_HOAN_THIEN.add('phap-lanh/108-huyet/danh-sach.html')
KHONG_CHI_MUC |= CHO_HOAN_THIEN
HAT_NGAN.update({'108 Huyệt': ('_chu:穴', '108 Huyệt'), 'Chín đạo': ('con-duong', 'Chín đạo'), 'Danh sách huyệt': ('kinh-lup', 'Tra cứu'),
                 'Thẻ nhớ': ('sach', 'Thẻ nhớ'), 'Tiến độ': ('la-ban', 'Tiến độ'), 'An toàn huyệt': ('khien', 'An toàn')})


def hdd_nav(goc, dang=''):
    ds = [('phap-lanh/108-huyet.html', '108 Huyệt'), ('phap-lanh/108-huyet.html#chin-dao', 'Chín đạo'), ('phap-lanh/108-huyet/danh-sach.html', 'Danh sách huyệt'),
          ('phap-lanh/108-huyet/the-nho.html', 'Thẻ nhớ'), ('phap-lanh/108-huyet/tien-do.html', 'Tiến độ'), ('phap-lanh/an-toan.html#huyet-vi', 'An toàn huyệt')]
    return pl_nav(goc, 'phap-lanh/108-huyet.html') + '<nav class="pl-nav" aria-label="108 Huyệt Đại Đạo"><div class="khung">' + ''.join(
        f'<a href="{goc}{h}"{" aria-current=page" if h == dang else ""}>{t}</a>' for h, t in ds) + '</div></nav>'


def hdd_bs(v, the='p'):
    """Ô chữ: có nội dung thì in, chưa có thì nhãn 'Đang biên soạn'."""
    if _hdd_r(v):
        return '<span class="nhan-bs">Đang biên soạn</span>'
    ten = the.split(' ')[0]
    if isinstance(v, list):
        ten = ten if ten in ('ul', 'ol') else 'ul'
        return f'<{ten} class="hdd-ds">' + ''.join(f'<li>{x}</li>' for x in v if x) + f'</{ten}>'
    return f'<{the}>{v}</{ten}>'


def hdd_hinh_nguoi(vung=(), lop=''):
    """Hình người giản lược (tự vẽ) tô sáng vùng của một đạo. Chỉ là sơ đồ vùng, KHÔNG dùng để định vị huyệt."""
    s = lambda k: ' hdd-vung--sang' if k in vung else ''
    return (f'<svg class="hdd-nguoi {lop}" viewBox="0 0 120 250" aria-hidden="true">'
            f'<g class="hdd-vung{s("tay")}"><path d="M34 66 L18 120 L14 150 M86 66 L102 120 L106 150"/><circle cx="13" cy="157" r="5"/><circle cx="107" cy="157" r="5"/></g>'
            f'<g class="hdd-vung{s("chan")}"><path d="M48 148 L44 200 L42 232 M72 148 L76 200 L78 232"/></g>'
            f'<g class="hdd-vung{s("ban-chan")}"><path d="M42 234 l-10 6 M78 234 l10 6"/></g>'
            f'<g class="hdd-vung{s("nguc")}"><path d="M38 66 Q60 60 82 66 L80 98 Q60 104 40 98 Z"/></g>'
            f'<g class="hdd-vung{s("bung")}"><path d="M40 100 Q60 106 80 100 L78 146 Q60 152 42 146 Z"/></g>'
            f'<g class="hdd-vung{s("lung")}"><path d="M60 64 V146" stroke-dasharray="3 4"/></g>'
            f'<g class="hdd-vung{s("co")}"><path d="M54 50 V60 Q44 62 34 66 M66 50 V60 Q76 62 86 66"/></g>'
            f'<g class="hdd-vung{s("dau")}"><ellipse cx="60" cy="30" rx="16" ry="20"/></g>'
            f'<g class="hdd-vung hdd-khop{s("khop")}"><circle cx="34" cy="66" r="3"/><circle cx="86" cy="66" r="3"/><circle cx="22" cy="110" r="3"/><circle cx="98" cy="110" r="3"/><circle cx="45" cy="196" r="3"/><circle cx="75" cy="196" r="3"/></g>'
            '</svg>')


def hdd_url(h):
    return f"/{HDD_GOC}{h['slug']}/"


def hdd_anh(h, lop='hdd-anh'):
    im = h.get('image') or {}
    if im.get('file') and (SITE / 'assets' / 'img' / 'huyet' / im['file']).exists():
        return (f'<figure class="{lop}"><img src="/assets/img/huyet/{im["file"]}" alt="{im.get("alt") or "Vị trí huyệt " + h["name_vi"]}" loading="lazy" decoding="async">'
                + (f'<figcaption>{im["credit"]}</figcaption>' if im.get('credit') else '') + '</figure>')
    return (f'<figure class="{lop} {lop}--cho">{hdd_hinh_nguoi(HDD_DAO_ID[h["dao"]]["vung"], "hdd-nguoi--mo")}'
            f'<figcaption>Hình minh họa vị trí đang được vẽ và thẩm định</figcaption></figure>')


def hdd_du_lieu():
    """Dữ liệu cho JS (tra cứu, thẻ nhớ, tiến độ). Huyệt chưa công khai chỉ có tên, mã, đạo: không lộ nội dung nháp."""
    ds = []
    for h in HDD_HUYET:
        o = {'s': h['slug'], 'n': h['name_vi'], 'm': h['code'], 'w': h.get('code_who', ''), 'd': h['dao'], 'so': h.get('number', 0)}
        if h['slug'] in HDD_HIEN_SLUG:
            f = h.get('flashcard') or {}
            im = (h.get('image') or {}).get('file', '')
            o.update(u=hdd_url(h), h=h.get('name_han', ''), k=h.get('meridian', ''), q=f.get('front_question', ''), a=f.get('back_answer', ''),
                     y=f.get('back_meaning', ''), t=f.get('back_practice', ''), i=(f'/assets/img/huyet/{im[:-4]}-the.svg' if im.endswith('.svg') and (SITE / 'assets' / 'img' / 'huyet' / f'{im[:-4]}-the.svg').exists() else f'/assets/img/huyet/{im}') if im else '',
                     at=HDD_AN_TOAN.get((h.get('safety') or {}).get('level', 'thuong'), ('', ''))[1])
        ds.append(o)
    return json.dumps({'dao': [[d['id'], d['name_vi'], d['number']] for d in HDD_DAO], 'huyet': ds}, ensure_ascii=False, separators=(',', ':'))


def hdd_script(goc):
    return f'<script>window.HDD={hdd_du_lieu()};</script><script src="{goc}assets/huyet-dai-dao.js" defer></script>'


def hdd_nhap_bao():
    return '<p class="hdd-xem-thu">BẢN XEM THỬ TRÊN MÁY · có cả nội dung nháp · không đưa lên web</p>' if HDD_XEM_THU else ''


def hdd_the_dao(d, goc):
    n_cong = sum(1 for h in HDD_HIEN if h['dao'] == d['id'])
    return (f'<a class="hdd-dao" href="{goc}phap-lanh/108-huyet/{d["id"]}.html" data-hdd-dao="{d["id"]}">'
            f'<span class="hdd-dao__so">{d["number"]}</span>{hdd_hinh_nguoi(d["vung"])}'
            f'<b>{d["name_vi"]}</b><small>{d["vung_mo_ta"] or "Đang biên soạn"}</small>'
            f'<span class="hdd-dao__dem"><span data-hdd-dem="{d["id"]}">0</span>/12<i> đã học · {n_cong} bài đã mở</i></span></a>')


# --- Trang tổng quan ---
_HDD_HTT = [('Hiểu thân', 'Hiểu cơ thể qua hệ thống huyệt vị YHCT. Biết quan sát cảm giác và trạng thái thân thể.', 'mat'),
            ('An tâm', 'Biết thực hành tự chăm sóc an toàn. Biết thư giãn, quan sát cảm xúc và hơi thở.', 'tho'),
            ('Sáng trí', 'Chiêm nghiệm ý nghĩa tên huyệt để phát triển nhận thức. Hình thành thói quen sống khỏe mạnh, bình an và tỉnh thức.', 'den')]
_HDD_DEM_CU = _SO_DO_DEM  # giữ số đếm id sơ đồ của các trang khác không đổi
hdd_tong_quan = f'''
<div class="pl-dem"></div>
{hdd_nav('../', 'phap-lanh/108-huyet.html')}
{hdd_nhap_bao()}
<section class="pl-band hdd-mo"><div class="khung pl-hep" style="text-align:center">
  <p class="so-muc" style="justify-content:center"><b>穴</b><i></i>Pháp Lành</p>
  <h1 class="pl-h2">108 Huyệt Đại Đạo</h1>
  <p class="hdd-phu">Hành trình hiểu thân, an tâm, sáng trí</p>
  <p class="hdd-tuyen-ngon">108 huyệt – 108 bài học – Một hành trình tỉnh thức.</p>
  <div class="hdd-tien-do-nho" data-hdd-tong hidden><span class="hdd-vach"><i data-hdd-vach></i></span><small><b data-hdd-so-hoc>0</b>/108 huyệt đã học · <b data-hdd-so-on>0</b> cần ôn</small></div>
  <div class="nhom-nut" style="justify-content:center">
    <a class="nut" href="108-huyet/minh-dau.html" data-hdd-tiep>Bắt đầu hành trình</a>
    <a class="nut vien" href="108-huyet/the-nho.html">Ôn bằng thẻ nhớ</a>
  </div>
  <p class="pl-ghi">Đây không phải nơi dạy bấm huyệt chữa bệnh. Đây là chương trình giáo dục sức khỏe tỉnh thức. Học cơ bản không cần đăng nhập.</p>
</div></section>
<section class="pl-band pl-rung"><div class="khung">
  <h2 class="pl-tieu"><i></i>Thân · Tâm · Trí<i></i></h2>
  <div class="hdd-ba">{''.join(f'<div class="hdd-ba__o">{bt(k)}<b>{t}</b><p>{m}</p></div>' for t, m, k in _HDD_HTT)}</div>
</div></section>
<section class="pl-band" id="chin-dao"><div class="khung">
  <h2 class="pl-tieu"><i></i>Chín đạo · mỗi đạo 12 huyệt<i></i></h2>
  <div class="hdd-luoi-dao">{''.join(hdd_the_dao(d, '../') for d in HDD_DAO)}</div>
</div></section>
<section class="pl-band pl-rung"><div class="khung">
  <h2 class="pl-tieu"><i></i>Tám cửa của một huyệt<i></i></h2>
  {so_do_vong('8 cửa', [('', k, t, m) for _, t, m, k in HDD_CUA], lop='hdd-vong', goc='../', mui_ten=True, nhan='Chạm một cửa')}
  <h2 class="pl-tieu" style="margin-top:44px"><i></i>Cách học<i></i></h2>
  {buoc_ngang([('Chọn một đạo', 'Bắt đầu từ Minh Đầu'), ('Đọc tám cửa', 'Mỗi ngày một huyệt'), ('Thực hành', 'Quán và Hành trong ngày'), ('Ôn thẻ nhớ', 'Đánh dấu nhớ / chưa nhớ')])}
  <p class="pl-ghi giua">Tiến độ lưu ngay trên điện thoại hoặc máy tính của bạn. Đổi máy hay xóa dữ liệu trình duyệt thì tiến độ bắt đầu lại.</p>
</div></section>
<section class="pl-band pl-band--cuoi"><div class="khung pl-hep">
  <div class="pl-canh-bao"><b>Thực hành an toàn.</b> Day ấn nhẹ, dừng khi đau. Vùng mắt, mặt, tai, cổ cần đặc biệt nhẹ tay. Mỗi huyệt có mục chống chỉ định riêng. Nội dung không thay thế chẩn đoán và điều trị y khoa. <a href="an-toan.html">Đọc trang An toàn →</a></div>
</div></section>
{hdd_script('../')}
'''
_SO_DO_DEM = _HDD_DEM_CU


def hdd_trang_dao(d):
    ds = [h for h in HDD_HUYET if h['dao'] == d['id']]
    o = []
    for i in range(12):
        h = ds[i] if i < len(ds) else None
        if h and h['slug'] in HDD_HIEN_SLUG:
            o.append(f'<li><a class="hdd-huyet" href="{h["slug"]}.html" data-hdd-h="{h["slug"]}"><span class="hdd-huyet__so">{i + 1:02d}</span>'
                     f'<b>{h["name_vi"]}</b><small>{h["code"]}</small><i class="hdd-dau" aria-hidden="true"></i></a></li>')
        elif h:
            o.append(f'<li><div class="hdd-huyet hdd-huyet--cho"><span class="hdd-huyet__so">{i + 1:02d}</span><b>{h["name_vi"]}</b><small>{h["code"]}</small><em>Đang biên soạn</em></div></li>')
        else:
            o.append(f'<li><div class="hdd-huyet hdd-huyet--cho"><span class="hdd-huyet__so">{i + 1:02d}</span><b>·</b><em>Đang biên soạn</em></div></li>')
    khac = ''.join(f'<a class="pl-chip" href="{x["id"]}.html">{x["number"]}. {x["name_vi"]}</a>' for x in HDD_DAO if x['id'] != d['id'])
    return f'''
<div class="pl-dem"></div>
{hdd_nav('../../')}
{hdd_nhap_bao()}
<section class="pl-band"><div class="khung hdd-dao-dau">
  {hdd_hinh_nguoi(d['vung'], 'hdd-nguoi--lon')}
  <div>
    <p class="so-muc"><b>{d['number']}</b><i></i>Đạo</p>
    <h1 class="pl-h2">{d['name_vi']}</h1>
    <p class="hdd-phu">{d['vung_mo_ta'] or ''}</p>
    {hdd_bs(d.get('intro'), 'p class="pl-dan"')}
    <p class="pl-ghi"><b data-hdd-dem="{d['id']}">0</b>/12 huyệt bạn đã học</p>
    <div class="nhom-nut"><a class="nut nho-lai" href="the-nho.html?dao={d['id']}">Thẻ nhớ đạo này</a></div>
  </div>
</div></section>
<section class="pl-band pl-rung"><div class="khung">
  <h2 class="pl-tieu"><i></i>12 huyệt<i></i></h2>
  <ol class="hdd-ds-huyet">{''.join(o)}</ol>
  <h2 class="pl-h3" style="margin-top:40px;text-align:center">Các đạo khác</h2><div class="pl-chips" style="justify-content:center">{khac}</div>
</div></section>
{hdd_script('../../')}
'''


def _hdd_nguon(r):
    t = (r.get('author') + '. ' if r.get('author') else '') + f'<i>{r["title"]}</i>'
    t += (', ' + r['publisher'] if r.get('publisher') else '') + (', ' + str(r['year']) if r.get('year') else '')
    if r.get('url'):
        t += f' · <a href="{r["url"]}" rel="noopener" target="_blank">Xem nguồn</a>'
    return f'<li>{t}</li>'


def _hdd_lop(k):
    return f'<span class="hdd-lop hdd-lop--{k}">{HDD_LOP[k]}</span>'


def _hdd_muc(nhan, v, the='p'):
    return f'<div class="hdd-muc"><h3>{nhan}</h3>{hdd_bs(v, the)}</div>'


def hdd_trang_huyet(h):
    d = HDD_DAO_ID[h['dao']]
    g = lambda a, b='': ((h.get(a) or {}).get(b) if b else h.get(a)) or ('' if b != 'script' else [])
    nm = h.get('name_meaning') or {}
    chu = ''.join(f'<span><b lang="zh">{c.get("han", "")}</b><i>{c.get("am", "")}</i><small>{c.get("nghia", "")}</small></span>'
                  for c in nm.get('characters') or [] if c.get('han') or c.get('am'))
    loc = h.get('location') or {}
    nham = ''.join(f'<li><b>{x.get("name_vi", "")} {x.get("code", "")}</b> {x.get("note", "")}</li>' for x in loc.get('confusable') or [] if x.get('name_vi') or x.get('code'))
    s = h.get('safety') or {}
    lv_lop, lv_ten = HDD_AN_TOAN.get(s.get('level', 'thuong'), ('', ''))
    p = h.get('practice') or {}
    ct = h.get('contemplation') or {}
    rf = h.get('reflection') or {}
    da = h.get('daily_action') or {}
    ev = h.get('evidence') or {}
    nguon = ''.join(_hdd_nguon(r) for r in h.get('references') or [] if (r.get('title') or '').strip())
    cung = [x for x in HDD_HIEN if x['dao'] == h['dao']]
    i = cung.index(h)
    truoc = f'<a class="nut vien nho-lai" href="{cung[i - 1]["slug"]}.html">← {cung[i - 1]["name_vi"]}</a>' if i > 0 else ''
    sau = f'<a class="nut vien nho-lai" href="{cung[i + 1]["slug"]}.html">{cung[i + 1]["name_vi"]} →</a>' if i < len(cung) - 1 else ''
    au = h.get('audio') or {}
    audio = (f'<div class="hdd-audio"><p class="nho">Nghe lời dẫn</p><audio controls preload="none" src="/assets/am-thanh/huyet/{au["file"]}" data-am-rieng="nghe"></audio></div>'
             if au.get('file') and (SITE / 'assets' / 'am-thanh' / 'huyet' / au['file']).exists() else '')
    an_toan_ds = (s.get('contraindications') or []) + (s.get('warnings') or [])
    cua = {
        'danh': _hdd_lop('yhct') + f'<div class="hdd-chu-han">{chu or hdd_bs("")}</div>'
                + _hdd_muc('Nguồn gốc tên gọi', nm.get('origin')) + _hdd_lop('bieu-tuong') + _hdd_muc('Ý nghĩa biểu tượng', nm.get('symbolic'))
                + (f'<p class="hdd-ghi">{nm["interpretation_note"]}</p>' if nm.get('interpretation_note') else ''),
        'hinh': _hdd_lop('giai-phau') + hdd_anh(h) + _hdd_muc('Vị trí', loc.get('description')) + _hdd_muc('Cách xác định', loc.get('how_to_find'))
                + (f'<div class="hdd-muc"><h3>Huyệt lân cận dễ nhầm</h3><ul class="hdd-ds">{nham}</ul></div>' if nham else ''),
        'y': _hdd_lop('yhct') + _hdd_muc('Đặc tính theo YHCT', g('indication', 'tcm_properties')) + _hdd_muc('Ứng dụng truyền thống', g('indication', 'traditional_uses'), 'ul')
             + _hdd_lop('giai-phau') + f'<div class="hdd-muc"><h3>Bằng chứng nghiên cứu</h3><p class="hdd-bang-chung">{HDD_BANG_CHUNG.get(h.get("evidence_level"), "")}</p>{hdd_bs(ev.get("summary"))}</div>'
             + _hdd_muc('Giới hạn của bằng chứng', ev.get('limits')),
        'cam': _hdd_lop('dnt') + _hdd_muc('Vùng cơ thể', g('sensation', 'region')) + _hdd_muc('Có thể quan sát', g('sensation', 'observations'), 'ul')
               + _hdd_muc('Nhận biết không phán xét', g('sensation', 'guide')),
        'cham': _hdd_lop('dnt') + (f'<div class="hdd-an-toan hdd-an-toan--{lv_lop}"><b>{lv_ten}</b></div>' if lv_lop else '')
                + (_hdd_muc('Cách chăm sóc', p.get('method')) + _hdd_muc('Các bước', p.get('steps'), 'ol') + _hdd_muc('Thời lượng', p.get('duration'))
                   if p.get('self_touch', True) and s.get('level') != 'chi-quan-sat' else '<p class="hdd-ghi">Huyệt này không hướng dẫn tự day ấn. Bạn chỉ cần biết vị trí và quan sát.</p>')
                + f'<div class="hdd-muc hdd-muc--canh-bao"><h3>Chống chỉ định và cảnh báo</h3>{hdd_bs(an_toan_ds, "ul")}</div>'
                + _hdd_muc('Không nên tự tác động khi', s.get('do_not_self'), 'ul'),
        'quan': _hdd_lop('dnt') + f'<p class="hdd-chu-de">{ct.get("topic") or ""}</p>'
                + f'<dl class="hdd-dl"><dt>Tư thế</dt><dd>{ct.get("posture") or "Đang biên soạn"}</dd><dt>Hơi thở</dt><dd>{ct.get("breath") or "Đang biên soạn"}</dd><dt>Chú tâm</dt><dd>{ct.get("attention") or "Đang biên soạn"}</dd></dl>'
                + f'<div class="hdd-loi-dan"><p class="nho">Lời dẫn · khoảng {ct.get("minutes") or 3} phút</p>{"".join(f"<p>{x}</p>" for x in ct.get("script") or [] if x) or hdd_bs("")}</div>'
                + _hdd_muc('Kết thúc', ct.get('closing'))
                + '<p class="hdd-ghi">Thiền quán là thực hành chú tâm và thư giãn, không phải cách khai thông năng lượng hay chữa bệnh.</p>',
        'ngo': _hdd_lop('dnt') + _hdd_muc('Bài học', rf.get('lesson')) + f'<blockquote class="hdd-hoi">{h.get("reflection_question") or "Đang biên soạn"}</blockquote>'
               + _hdd_muc('Thông điệp', rf.get('message')),
        'hanh': _hdd_lop('dnt') + _hdd_muc('Hôm nay, một việc nhỏ', da.get('action')) + _hdd_muc('Thói quen cần điều chỉnh', da.get('habit'))
                + _hdd_muc('Tự quan sát', da.get('self_observation')) + _hdd_muc('Lời nhắc cuối ngày', da.get('evening_reminder')) + (_hdd_muc('Một hành động lành', da.get('kind_act')) if da.get('kind_act') else ''),
    }
    cua_html = ''.join(f'<section class="hdd-cua" id="{k}" data-hdd-cua><h2><span>{j:02d}</span> {t} <small>· {m}</small></h2>{cua[k]}</section>'
                       for j, (k, t, m, _) in enumerate(HDD_CUA, 1))
    chips = ''.join(f'<a href="#{k}" data-hdd-chip="{k}">{bt(ic)}<span>{t}</span></a>' for k, t, _, ic in HDD_CUA)
    canh_bao_dau = (f'<div class="hdd-an-toan hdd-an-toan--{lv_lop}"><b>{lv_ten}.</b> Đọc kỹ cửa Chạm trước khi thực hành.</div>' if lv_lop else '')
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f"{h['name_vi']} ({h['code']})", 'inLanguage': 'vi',
          'learningResourceType': 'Bài học', 'educationalLevel': 'Người mới bắt đầu',
          'isPartOf': {'@type': 'Course', 'name': '108 Huyệt Đại Đạo', 'url': f'{WEB}/{HDD_GOC}',
                       'provider': {'@type': 'Organization', 'name': 'Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt', 'url': WEB + '/'}},
          'about': {'@type': 'Thing', 'name': f"Huyệt {h['name_vi']}", 'alternateName': [x for x in (h.get('name_han'), h['code']) if x]},
          'url': f'{WEB}{hdd_url(h)}'}
    return f'''
<div class="pl-dem"></div>
{hdd_nav('../../')}
{hdd_nhap_bao()}
{'<p class="hdd-xem-thu">Trạng thái: ' + HDD_TRANG_THAI[h['review_status']] + ('' if hdd_cong_khai(h) else ' · còn thiếu: ' + ', '.join(hdd_thieu(h))) + '</p>' if HDD_XEM_THU else ''}
<article class="hdd-trang" data-hdd-trang="{h['slug']}">
<div class="pl-band hdd-tieu-de"><div class="khung pl-hep">
  <p class="so-muc"><b>{h.get('number', '')}</b><i></i><a href="{d['id']}.html">Đạo {d['name_vi']}</a></p>
  <h1 class="pl-h2">{h['name_vi']} <span class="hdd-han" lang="zh">{h.get('name_han') or ''}</span></h1>
  <p class="hdd-ma"><span>{h['code']}</span>{f'<span title="Mã theo WHO 2008">WHO {h["code_who"]}</span>' if h.get('code_who') and h['code_who'] != h['code'] else ''}{h.get('meridian') or ''}{' · ' + h['pinyin'] if h.get('pinyin') else ''}</p>
  {f'<p class="hdd-phu">{h["theme"]}</p>' if h.get('theme') else ''}
  {canh_bao_dau}
</div></div>
<nav class="hdd-chips" aria-label="Tám cửa"><div class="khung">{chips}</div></nav>
<div class="hdd-giay"><div class="khung pl-hep">
  {audio}
  {cua_html}
  <div class="hdd-cua-di" data-hdd-cua-di hidden><button class="nut vien nho-lai" type="button" data-hdd-lui>← Cửa trước</button><button class="nut nho-lai" type="button" data-hdd-toi>Cửa tiếp →</button></div>
  {f'<p class="hdd-ghi-nho">{h["memory_line"]}</p>' if h.get('memory_line') else ''}
  <div class="hdd-xong"><button class="nut" type="button" data-hdd-xong>Tôi đã học xong huyệt này</button><p class="hdd-ghi" data-hdd-da-xong hidden>Đã ghi trên thiết bị của bạn.</p></div>
  <details class="hdd-nguon"><summary>Nguồn tham khảo và thẩm định</summary><ol>{nguon or '<li>Đang biên soạn</li>'}</ol>
  <p class="hdd-ghi">Thẩm định: {(h.get('review') or {}).get('reviewer') or '…'} · {(h.get('review') or {}).get('date') or '…'}</p></details>
  <div class="hdd-di">{truoc}<a class="nut vien nho-lai" href="{d['id']}.html">Đạo {d['name_vi']}</a>{sau}</div>
</div></div>
</article>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{hdd_script('../../')}
'''


hdd_danh_sach = f'''
<div class="pl-dem"></div>
{hdd_nav('../../', 'phap-lanh/108-huyet/danh-sach.html')}
{hdd_nhap_bao()}
<section class="pl-band"><div class="khung pl-hep">
  <h1 class="pl-h2" style="text-align:center">Danh sách huyệt</h1>
  <form class="pl-tim" role="search" data-hdd-tim onsubmit="return false"><label class="an" for="hdd-q">Tìm theo tên hoặc mã huyệt</label>
    <input id="hdd-q" type="search" placeholder="Tên hoặc mã huyệt, ví dụ: bach hoi, GV20" autocomplete="off" data-hdd-q></form>
  <div class="pl-chips hdd-loc" role="group" aria-label="Lọc theo đạo"><button class="pl-chip" type="button" data-hdd-loc="" aria-pressed="true">Tất cả</button>{''.join(f'<button class="pl-chip" type="button" data-hdd-loc="{d["id"]}" aria-pressed="false">{d["name_vi"]}</button>' for d in HDD_DAO)}</div>
  <p class="pl-ghi" data-hdd-dem-kq aria-live="polite"></p>
  <ol class="hdd-ds-huyet hdd-ds-huyet--mot" data-hdd-kq><noscript><li>Trang tra cứu cần bật JavaScript.</li></noscript></ol>
</div></section>
{hdd_script('../../')}
'''

hdd_the_nho = f'''
<div class="pl-dem"></div>
{hdd_nav('../../', 'phap-lanh/108-huyet/the-nho.html')}
{hdd_nhap_bao()}
<section class="pl-band"><div class="khung pl-hep hdd-tn" data-hdd-tn>
  <h1 class="pl-h2" style="text-align:center">Thẻ nhớ</h1>
  <div class="hdd-tn__chon">
    <label>Đạo <select data-hdd-tn-dao><option value="">Tất cả các đạo</option>{''.join(f'<option value="{d["id"]}">{d["number"]}. {d["name_vi"]}</option>' for d in HDD_DAO)}</select></label>
    <div class="pl-chips" role="group" aria-label="Cách học">
      <button class="pl-chip" type="button" data-hdd-che="tuan-tu" aria-pressed="true">Tuần tự</button>
      <button class="pl-chip" type="button" data-hdd-che="ngau-nhien" aria-pressed="false">Ngẫu nhiên</button>
      <button class="pl-chip" type="button" data-hdd-che="kiem-tra" aria-pressed="false">Kiểm tra</button>
      <button class="pl-chip" type="button" data-hdd-che="on-lai" aria-pressed="false">Ôn huyệt chưa nhớ</button>
    </div>
  </div>
  <p class="pl-ghi giua" data-hdd-tn-vi aria-live="polite"></p>
  <div class="hdd-the" data-hdd-the hidden>
    <button class="hdd-the__lat" type="button" data-hdd-lat aria-label="Lật thẻ">
      <span class="hdd-the__mat hdd-the__truoc" data-hdd-truoc></span>
      <span class="hdd-the__mat hdd-the__sau" data-hdd-sau></span>
    </button>
  </div>
  <div class="hdd-tn__nut" data-hdd-tn-nut hidden>
    <button class="nut vien nho-lai" type="button" data-hdd-truoc-the>← Thẻ trước</button>
    <button class="nut vien nho-lai" type="button" data-hdd-chua>Chưa nhớ</button>
    <button class="nut nho-lai" type="button" data-hdd-nho>Đã nhớ</button>
    <button class="nut vien nho-lai" type="button" data-hdd-sau-the>Thẻ tiếp →</button>
  </div>
  <p class="pl-ghi giua">Chạm vào thẻ để lật. Trên máy tính: phím cách để lật, mũi tên trái/phải để chuyển thẻ.</p>
  <div class="hdd-trong" data-hdd-tn-trong hidden><p>Chưa có thẻ nào ở đây. Các huyệt đang được biên soạn và thẩm định trước khi đăng.</p><span class="nhan-bs">Đang biên soạn</span></div>
</div></section>
{hdd_script('../../')}
'''

hdd_tien_do = f'''
<div class="pl-dem"></div>
{hdd_nav('../../', 'phap-lanh/108-huyet/tien-do.html')}
<section class="pl-band"><div class="khung pl-hep" data-hdd-td>
  <h1 class="pl-h2" style="text-align:center">Tiến độ của tôi</h1>
  <div class="hdd-so"><div><b data-hdd-so-hoc>0</b><span>huyệt đã học</span></div><div><b data-hdd-so-nho>0</b><span>đã nhớ</span></div><div><b data-hdd-so-on>0</b><span>cần ôn</span></div></div>
  <h2 class="pl-h3">Từng đạo</h2>
  <ul class="hdd-td-dao">{''.join(f'<li><a href="{d["id"]}.html">{d["number"]}. {d["name_vi"]}</a><span class="hdd-vach"><i data-hdd-vach-dao="{d["id"]}"></i></span><small><b data-hdd-dem="{d["id"]}">0</b>/12</small></li>' for d in HDD_DAO)}</ul>
  <h2 class="pl-h3">Lịch sử học trên thiết bị này</h2>
  <ol class="hdd-ls" data-hdd-ls><li class="pl-ghi">Chưa có.</li></ol>
  <div class="nhom-nut"><a class="nut nho-lai" href="the-nho.html?che=on-lai">Ôn huyệt chưa nhớ</a><button class="nut vien nho-lai" type="button" data-hdd-xoa>Xóa tiến độ trên máy này</button></div>
  <p class="pl-ghi">Tiến độ chỉ lưu trên trình duyệt của thiết bị này, không gửi đi đâu. Khi có tài khoản thành viên, tôi sẽ mở thêm đồng bộ giữa các thiết bị.</p>
</div></section>
{hdd_script('../../')}
'''

HDD_PAGES = [
    ('phap-lanh/108-huyet.html', '108 Huyệt Đại Đạo · Hiểu thân, an tâm, sáng trí · Pháp Lành · Đức Nghiêm Trí',
     '108 huyệt, 108 bài học, một hành trình tỉnh thức: chín đạo, mỗi đạo 12 huyệt, mỗi huyệt tám cửa Danh, Hình, Y, Cảm, Chạm, Quán, Ngộ, Hành. Giáo dục sức khỏe, không phải dạy bấm huyệt chữa bệnh.', hdd_tong_quan, '../'),
    ('phap-lanh/108-huyet/danh-sach.html', 'Danh sách huyệt · 108 Huyệt Đại Đạo · Đức Nghiêm Trí', 'Tra cứu 108 Huyệt Đại Đạo theo tên, mã huyệt quốc tế và chín đạo.', hdd_danh_sach, '../../'),
    ('phap-lanh/108-huyet/the-nho.html', 'Thẻ nhớ · 108 Huyệt Đại Đạo · Đức Nghiêm Trí', 'Học và ôn huyệt bằng thẻ nhớ: tuần tự, ngẫu nhiên, kiểm tra, ôn huyệt chưa nhớ.', hdd_the_nho, '../../'),
    ('phap-lanh/108-huyet/tien-do.html', 'Tiến độ của tôi · 108 Huyệt Đại Đạo · Đức Nghiêm Trí', 'Số huyệt đã học, cần ôn và tiến độ từng đạo, lưu trên thiết bị của bạn.', hdd_tien_do, '../../'),
] + [(f"phap-lanh/108-huyet/{d['id']}.html", f"Đạo {d['name_vi']} · 108 Huyệt Đại Đạo · Đức Nghiêm Trí",
      f"Đạo {d['number']} {d['name_vi']} trong 108 Huyệt Đại Đạo: 12 huyệt{', vùng ' + d['vung_mo_ta'].lower() if d['vung_mo_ta'] else ''}, học theo tám cửa.", hdd_trang_dao(d), '../../') for d in HDD_DAO
] + [(f"phap-lanh/108-huyet/{h['slug']}.html", f"Huyệt {h['name_vi']} ({h['code']}) · Đạo {HDD_DAO_ID[h['dao']]['name_vi']} · 108 Huyệt Đại Đạo",
      ((h.get('theme') or '') + ' ' if h.get('theme') else '') + f"Huyệt {h['name_vi']} {h['code']}: tên gọi, vị trí, công năng theo YHCT, thực hành tự chăm sóc an toàn, thiền quán và bài học đời sống.",
      hdd_trang_huyet(h), '../../') for h in HDD_HIEN]

HDD_BAND = '''
<section class="pl-band pl-rung"><div class="khung pl-hep" style="text-align:center">
  <h2 class="pl-tieu"><i></i>108 Huyệt Đại Đạo<i></i></h2>
  <p class="hdd-tuyen-ngon">108 huyệt – 108 bài học – Một hành trình tỉnh thức.</p>
  <p class="pl-dan giua">Chín đạo, mỗi đạo 12 huyệt. Hiểu thân, an tâm, sáng trí qua tám cửa của mỗi huyệt.</p>
  <a class="nut" href="phap-lanh/108-huyet.html">Vào hành trình 108 huyệt</a>
</div></section>'''


# 11/12/2026 Thầy: Thực hành dạng trang cổng; nội dung Pháp lành (bìa, giới thiệu, chín nhóm) sang trang con pl-phap.html.
pl_phap = f'''
<section class="pl-bia">
  <picture class="pl-bia__anh"><source media="(max-width:760px)" type="image/webp" srcset="assets/img/phap-lanh/pl-bia-dt.webp"><source media="(max-width:760px)" srcset="assets/img/phap-lanh/pl-bia-dt.jpg"><source type="image/webp" srcset="assets/img/phap-lanh/pl-bia.webp"><img src="assets/img/phap-lanh/pl-bia.jpg" alt="Người ngồi thiền trên tảng đá bên hồ, núi rừng mờ sương buổi sớm" width="1600" height="722" fetchpriority="high"></picture>
  <div class="khung pl-bia__chu">
    {PL_SEN}
    <h1 class="pl-bia__ten"><small>Thế giới</small>Pháp Lành</h1>
    {PL_GACH}
    <p class="pl-bia__dan">Nơi bạn tìm thấy những phương pháp chăm sóc bản thân, thực hành mỗi ngày và nuôi dưỡng sức khỏe tỉnh thức.</p>
    <p class="pl-bia__ba">{PL_LA}Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
    <div class="pl-bia__nut"><a class="pl-nut pl-nut--vang" href="#gioi-thieu">Khám phá Pháp Lành <span aria-hidden="true">→</span></a><a class="pl-nut pl-nut--vien" href="phap-lanh/108-loi-nguyen.html">Nguyện lành</a></div>
  </div>
</section>
{pl_nav('', 'pl-phap.html')}
<section class="pl-band pl-gt" id="gioi-thieu"><div class="khung pl-hep" style="text-align:center">
  <h2 class="pl-tieu"><i></i>Pháp Lành tu tập<i></i></h2>
  <p class="pl-gt__phu">108 thực hành nhỏ – Nuôi dưỡng thân khỏe, tâm an và trí sáng</p>
  <p class="pl-dan giua">Đây là 108 gợi ý thực hành để mỗi người chủ động chăm sóc thân, nuôi dưỡng tâm và phát triển trí tuệ trong đời sống.</p>
  <div class="pl-gt__ba">
    <div><span class="pl-gt__icon">{pl_icon('<path d="M14 26v12M22 20v24M30 14v36M38 20v24M46 26v12" />')}</span><b>Audio Postcard</b><small>Lời nhắn tỉnh thức</small></div>
    <div><span class="pl-gt__icon">{pl_icon(PL_ICON_NHOM['tri-phap'])}</span><b>Ý nghĩa</b><small>Hiểu điều mình đang thực hành</small></div>
    <div><span class="pl-gt__icon">{pl_icon(PL_ICON_NHOM['than-phap'])}</span><b>Bài thực hành</b><small>Biến hiểu biết thành hành động</small></div>
  </div>
  <p class="pl-gt__qua">{PL_LA}Mở miễn phí cho cộng đồng</p>
  <details class="pl-gt__them"><summary>Đọc thêm</summary><div>
    <h3>Lời dẫn</h3>
    <p>Đôi khi, con người không thiếu những lời khuyên tốt đẹp. Điều còn thiếu là một phương pháp đơn giản để biến hiểu biết thành hành động trong đời sống hằng ngày.</p>
    <p>108 Pháp lành được hình thành với mong muốn đó.</p>
    <p>Đây là bộ sưu tập những thực hành thiết thực, được chọn lọc và đúc kết từ các lĩnh vực mà tôi nghiên cứu, học tập và thực hành như Yoga trị liệu, Y học cổ truyền, dưỡng sinh, Naturopathy, Ayurveda, Kinesiology và các phương pháp chăm sóc bổ trợ phù hợp.</p>
    <p>108 Pháp lành không phải là 108 phương thuốc, không phải 108 nghi thức bắt buộc và cũng không phải một hệ thống cấp bậc tu tập.</p>
    <p>Đây là 108 gợi ý thực hành để mỗi người chủ động chăm sóc thân, nuôi dưỡng tâm và phát triển trí tuệ trong đời sống.</p>
    <h3>Vì sao là 108 Pháp lành?</h3>
    <p>Con số 108 được lựa chọn như một biểu tượng gợi nhắc về sự thực hành và tu dưỡng trong nhiều truyền thống phương Đông.</p>
    <p>Trong hệ thống Đức Nghiêm Trí, 108 là một cấu trúc để tổ chức các chủ đề thực hành thành một hành trình có hệ thống, dễ tìm hiểu và dễ ứng dụng.</p>
    <p>Giá trị không nằm ở việc hoàn thành đủ 108 pháp, mà ở một hành động lành có thể được thực hiện đều đặn và phù hợp với đời sống của mỗi người.</p>
    <h3>Chín nhóm thực hành</h3>
    <p>108 Pháp lành được tổ chức thành 9 nhóm, mỗi nhóm gồm 12 pháp:</p>
    <ol>{''.join(f'<li><b>{t}:</b> {m}</li>' for k, t, m in PL_NHOM)}</ol>
    <h3>Mỗi Pháp lành có ba thành phần</h3>
    <p><b>1. Audio Postcard – Lời nhắn tỉnh thức.</b> Một đoạn âm thanh ngắn của tôi, dự kiến khoảng 60–120 giây, mở ra một góc nhìn hoặc lời nhắc để người nghe kết nối với chính mình. Đây không đơn thuần là đọc lại nội dung bài viết, mà là một lời chia sẻ gần gũi, có chiều sâu và gợi mở hành động.</p>
    <p><b>2. Ý nghĩa – Hiểu điều mình đang thực hành.</b> Giải thích vì sao thực hành này có giá trị, liên quan thế nào đến thân – tâm – trí và có thể ứng dụng trong hoàn cảnh nào. Nội dung cần phân biệt rõ kiến thức khoa học, lý luận truyền thống, kinh nghiệm thực hành và quan điểm cá nhân.</p>
    <p><b>3. Bài thực hành ứng dụng – Biến hiểu biết thành hành động.</b> Hướng dẫn cụ thể từng bước để người đọc có thể tự thực hành. Mỗi bài nêu rõ:</p>
    <ul><li>Mục đích thực hành.</li><li>Đối tượng phù hợp.</li><li>Thời lượng và tần suất gợi ý.</li><li>Các bước thực hiện.</li><li>Câu hỏi tự quan sát.</li><li>Lưu ý an toàn và trường hợp cần tránh.</li></ul>
    <h3>Nguyên tắc thực hành 108 Pháp lành</h3>
    <ul><li>Không cần thực hành tất cả cùng lúc.</li><li>Chọn pháp phù hợp với thể trạng, hoàn cảnh và nhu cầu.</li><li>Bắt đầu từ việc nhỏ, duy trì đều đặn.</li><li>Không ép buộc cơ thể hoặc tâm trí.</li><li>Không biến thực hành thành áp lực thành tích.</li><li>Không thay thế chẩn đoán, điều trị y khoa hoặc hướng dẫn của người có chuyên môn.</li></ul>
    <h3>108 Pháp lành dành cho ai?</h3>
    <p>Dành cho người muốn hiểu mình và chăm sóc sức khỏe chủ động; người đang tìm kiếm những thực hành đơn giản để nuôi dưỡng thân tâm; người học Yoga, dưỡng sinh, thiền và chăm sóc sức khỏe tự nhiên; người muốn xây dựng nếp sống lành mạnh cho bản thân và gia đình.</p>
    <h3>Một món quà dành cho cộng đồng</h3>
    <p>108 Pháp lành được mở miễn phí cho cộng đồng.</p>
    <p>Không cần trở thành hội viên, không cần đóng góp Minh Tâm và không cần mua khóa học để tiếp cận bộ thực hành này.</p>
    <p>Các chương trình đào tạo chuyên sâu, workshop hoặc dịch vụ chăm sóc cá nhân có thể có học phí riêng, nhưng không phải điều kiện để tiếp cận 108 Pháp lành.</p>
    <p>Đừng đợi đến khi có thật nhiều thời gian mới bắt đầu chăm sóc bản thân. Hãy bắt đầu từ một việc nhỏ, phù hợp và có thể thực hiện ngay hôm nay.</p>
  </div></details>
  <p class="pl-gt__thong-diep">Một niệm tỉnh thức – Một hành động lành – Một đời sống an vui.</p>
</div></section>
<section class="pl-band" id="chin-nhom"><div class="khung">
  <h2 class="pl-tieu"><i></i>Chín nhóm pháp<i></i></h2><p class="pl-dan giua">Hệ tri thức 108 Pháp Lành, mỗi nhóm dự kiến 12 pháp.</p>
  {pl_luoi_nhom('')}
</div></section>
<section class="pl-band pl-band--sat"><div class="khung pl-hep" style="text-align:center">
  <h2 class="pl-tieu"><i></i>Pháp Lành nổi bật<i></i></h2>
  <div data-pl-ds="moi"><p class="pl-dan giua">Những pháp đầu tiên đang được biên soạn. Mỗi pháp sẽ được tôi đọc, thực hành và duyệt trước khi đăng.</p>
  <span class="nhan-bs">Đang biên soạn</span></div>
  <a class="pl-o pl-cho-tho" href="bai-viet/tho-4-6.html"><small>Trong lúc chờ, mời bạn thực hành</small><b>Thở 4–6: một phút trở về với chính mình →</b></a>
</div></section>
<!-- 13/12/2026 tinh giản: bỏ lối Thư mục tạm -->
<script src="assets/phap-lanh.js" defer></script>
'''


# Cấu trúc V2 (Thầy duyệt 11/12/2026): Thực hành = trụ Biết chăm sóc (tự mình), 7 cổng, cổng đầu theo nhu cầu.
PL_CONG = [('phap-lanh/tim.html', 'phap-lanh/pl-tra-cuu', '', 'Hôm nay bạn cần gì?', 'Đau mỏi, giấc ngủ, hơi thở, cảm xúc…'),
           ('pl-phap.html', 'cong-kg/phap-lanh', '', '108 Pháp lành', 'Chín nhóm thực hành, mỗi pháp một trang'),
           ('phap-lanh/108-loi-nguyen.html', 'cong-kg/nguyen-lanh', '', '108 Nguyện lành', 'Mỗi ngày một lời nguyện lành'),
           ('phap-lanh/108-huyet.html', 'cong-kg/huyet-lanh', '', '108 Huyệt lành', 'Huyệt đạo, mỗi huyệt một trang'),
           ('tinh-thuc/mot-ngay.html', 'phap-lanh/loi-tinh-thuc', '', 'Một ngày tỉnh thức', 'Việc nhỏ cho sáng, trưa, chiều, tối'),
           ('phap-lanh/an-toan.html', '', bt('khien', 'bt'), 'An toàn thực hành', 'Khi nào nên dừng, khi nào cần gặp thầy thuốc'),
           ('phap-lanh/lo-trinh.html', 'phap-lanh/pl-bia', '', 'Bản đồ thực hành', 'Biết mình đang ở đâu, đi tiếp thế nào')]
if _AS_CO_CONG():  # Thầy giao 11/12/2026: cổng 84 Asana, chỉ mở khi đã có tư thế được duyệt
    PL_CONG.append(('phap-lanh/84-asana.html', 'asana/cong', '', '84 Asana Yoga', 'Thư viện tư thế Yoga cổ điển · Thân – Tâm – Trí'))
# (cũ, để dành) phap_lanh = cong_trang('Thực hành', 'Bảy cánh cổng thực hành', PL_CONG, 'pl-tam.html', mo=…) — thay bằng trang bốn cụm bên dưới (12/12/2026)
# ===== THỰC HÀNH · GIAI ĐOẠN 1 (đặc tả Thầy gửi 12/12/2026) =====
# Trang chính Thực hành theo bốn cụm Bắt đầu · Thư viện · Nuôi dưỡng · Hỗ trợ. Địa chỉ vẫn /phap-lanh/… (đổi sang /thuc-hanh/ chờ Thầy duyệt).
# Chữ in hoa nguyên văn đặc tả; bài gợi ý chỉ lấy bài Thầy đã viết (Góc Dưỡng sinh, Thiền tập, Hiểu mình, YHCT) và Thở 4–6.
TH_THONG_DIEP = 'Biết chăm sóc – Tự mình thực hành mỗi ngày, an toàn và vừa sức.'
TH_GIOI_THIEU = ['Sức khỏe không chỉ được nuôi dưỡng bằng những điều chúng ta hiểu, mà còn bằng những việc nhỏ được thực hiện đều đặn mỗi ngày.',
                 'Thực hành là nơi bạn tìm thấy những phương pháp chăm sóc thân thể, nuôi dưỡng tâm trí và xây dựng lối sống lành mạnh phù hợp với khả năng của mình.',
                 'Không cần bắt đầu bằng những điều lớn lao. Hãy bắt đầu từ một việc nhỏ, vừa sức và có thể duy trì.']
TH_TUYEN_NGON = ('Không cần bắt đầu bằng điều lớn lao.<br>Hãy bắt đầu bằng một việc nhỏ, hiểu điều mình đang làm và thực hành trong khả năng của mình.',
                 'Một hành động lành mỗi ngày – Một hành trình chăm sóc chính mình.')
TH_NAM_BUOC = [('Nhận biết nhu cầu', 'Hôm nay tôi đang cần điều gì?', 'phap-lanh/tim.html'),
               ('Chọn thực hành', 'Tìm một pháp lành, tư thế, nội dung dưỡng sinh hoặc bài thực hành phù hợp.', 'pl-phap.html'),
               ('Thực hành an toàn', 'Đọc hướng dẫn, kiểm tra điều kiện, điều chỉnh theo khả năng.', 'phap-lanh/an-toan.html'),
               ('Duy trì mỗi ngày', 'Đưa một hành động lành vào nhịp sống sáng, trưa, chiều và tối.', 'tinh-thuc/mot-ngay.html'),
               ('Nhìn lại hành trình', 'Nhận biết sự thay đổi trong thói quen, cảm nhận và khả năng chăm sóc bản thân.', 'phap-lanh/lo-trinh.html')]
TH_KHAN = 'Đau ngực, khó thở nghiêm trọng, ngất, yếu liệt đột ngột, méo miệng hoặc nói khó cần được đánh giá y tế khẩn cấp.'


def _th_bai_goc():
    d = {}
    for g in ('goc-hieu-minh', 'goc-duong-sinh', 'goc-thien-tap', 'goc-yhct'):
        for b in GOC_BAI.get(g, []):
            d[(g[4:], b['so'])] = (b['ten'], b['khoa'], b['cd'], 'Cơ bản')
    return d


_TH_BAI = _th_bai_goc()
_TH_GOC_TEN = {'hieu-minh': 'Góc Hiểu mình', 'duong-sinh': 'Góc Dưỡng sinh', 'thien-tap': 'Góc Thiền tập', 'yhct': 'Góc YHCT'}
# (mã, chữ, tên nhóm, ảnh lối, một dòng dẫn, nhu cầu nguyên văn đặc tả, bài gợi ý [(góc, số)], lối thêm [(href, tên)], neo An toàn, cần chuyên môn?)
TH_NHU_CAU = [
    ('dau-moi', 'A', 'Đau mỏi và vận động', 'loi-dau-moi', 'Vận động nhẹ, vừa sức cho cổ, vai, lưng và các khớp.',
     ['Căng mỏi cổ vai gáy.', 'Mỏi lưng và vùng thắt lưng.', 'Cứng khớp, hạn chế vận động.', 'Cơ thể ít vận động.', 'Muốn cải thiện sự linh hoạt.', 'Muốn duy trì vận động nhẹ nhàng.'],
     [('duong-sinh', '04'), ('duong-sinh', '05'), ('duong-sinh', '06'), ('duong-sinh', '12')], [], 'yoga', True),
    ('hoi-tho', 'B', 'Hơi thở và thư giãn', 'loi-hoi-tho', 'Trở về với hơi thở tự nhiên, cho thân và tâm được nghỉ.',
     ['Muốn học cách quan sát hơi thở.', 'Cảm thấy căng thẳng.', 'Muốn thư giãn sau một ngày làm việc.', 'Muốn có thời gian tĩnh lặng.', 'Muốn xây dựng thói quen nghỉ ngơi.'],
     [('duong-sinh', '08'), ('thien-tap', '07'), ('thien-tap', '08'), ('thien-tap', '09')], [('bai-viet/tho-4-6.html', 'Thở 4–6: một phút trở về với chính mình')], 'hoi-tho', False),
    ('giac-ngu', 'C', 'Giấc ngủ và nghỉ ngơi', 'loi-giac-ngu', 'Chậm lại cuối ngày, chuẩn bị cho một giấc nghỉ trọn vẹn.',
     ['Khó thư giãn trước khi ngủ.', 'Thói quen ngủ chưa điều độ.', 'Muốn xây dựng nghi thức buổi tối.', 'Muốn cải thiện chất lượng nghỉ ngơi.'],
     [('thien-tap', '06'), ('hieu-minh', '05'), ('yhct', '03')], [('tinh-thuc/mot-ngay.html#buoi-toi', 'Một ngày tỉnh thức · Buổi tối')], 'dung-ngay', False),
    ('cam-xuc', 'D', 'Tâm và cảm xúc', 'loi-cam-xuc', 'Nhận biết cảm xúc, quan sát thay vì phản ứng.',
     ['Muốn nhận biết cảm xúc.', 'Dễ phản ứng khi căng thẳng.', 'Muốn tập trung hơn.', 'Muốn nuôi dưỡng sự bình tĩnh.', 'Muốn thực hành biết ơn và tự soi chiếu.'],
     [('hieu-minh', '06'), ('hieu-minh', '07'), ('hieu-minh', '08'), ('hieu-minh', '09')], [('phap-lanh/108-loi-nguyen.html', '108 Nguyện lành')], 'dung-ngay', False),
    ('dinh-duong', 'E', 'Ăn uống và tiêu hóa', 'loi-dinh-duong', 'Ăn chậm, quan sát thói quen ăn uống của chính mình.',
     ['Muốn xây dựng thói quen ăn uống lành mạnh.', 'Muốn thực hành ăn uống chánh niệm.', 'Muốn tìm hiểu nguyên tắc dinh dưỡng cân bằng.', 'Muốn quan sát thói quen ăn uống của bản thân.'],
     [('duong-sinh', '14'), ('yhct', '08'), ('hieu-minh', '14'), ('thien-tap', '12')], [], 'benh-nen', False),
    ('the-luc', 'F', 'Thể lực và dưỡng sinh', 'loi-the-luc', 'Bắt đầu vận động và duy trì sức bền theo nhịp của mình.',
     ['Muốn bắt đầu vận động.', 'Muốn duy trì sức bền.', 'Muốn tập luyện nhẹ nhàng.', 'Muốn chăm sóc sức khỏe tuổi trung niên.', 'Muốn vận động phù hợp với tuổi cao.'],
     [('duong-sinh', '04'), ('duong-sinh', '03'), ('duong-sinh', '13'), ('duong-sinh', '15')], [], 'cao-tuoi', True),
    ('song-lanh', 'G', 'Thói quen sống lành', 'loi-song-lanh', 'Những điều nhỏ lặp lại mỗi ngày làm nên nếp sống.',
     ['Muốn xây dựng nếp sinh hoạt điều độ.', 'Muốn giảm thời gian ngồi lâu.', 'Muốn dành thời gian chăm sóc bản thân.', 'Muốn cân bằng làm việc và nghỉ ngơi.', 'Muốn hình thành thói quen tốt mỗi ngày.'],
     [('hieu-minh', '10'), ('hieu-minh', '11'), ('hieu-minh', '12'), ('hieu-minh', '13')], [('tinh-thuc/mot-ngay.html', 'Một ngày tỉnh thức')], 'nguyen-tac', False),
    ('tinh-thuc', 'H', 'Tỉnh thức và tự quan sát', 'loi-tinh-thuc', 'Một phút tĩnh tâm, quan sát thân và tâm đang có mặt.',
     ['Muốn bắt đầu hành trình tỉnh thức.', 'Muốn học cách quan sát thân và tâm.', 'Muốn có một phút tĩnh tâm.', 'Muốn thực hành mỗi ngày.', 'Muốn tìm hiểu các pháp lành.'],
     [('thien-tap', '01'), ('thien-tap', '03'), ('thien-tap', '10'), ('hieu-minh', '15')], [('hoi-tho.html', 'Hơi thở tỉnh thức')], 'nguyen-tac', False),
]
TH_AT_NEO = {'yoga': 'Lưu ý khi tập Yoga', 'hoi-tho': 'Lưu ý khi thực hành hơi thở', 'dung-ngay': 'Khi nào cần dừng ngay?',
             'benh-nen': 'Phụ nữ mang thai và người có bệnh nền', 'cao-tuoi': 'Người cao tuổi và người hạn chế vận động', 'nguyen-tac': 'Nguyên tắc an toàn trước khi thực hành'}


def th_nhu_cau_khoi(goc):
    """Tám nhóm nhu cầu A–H (trang Hôm nay bạn cần gì?): bấm mở từng nhóm."""
    o = ''
    for k, c, t, anh, dan, ds, bai, them, neo, cm in TH_NHU_CAU:
        b = ''.join(f'<li><a href="{goc}{_TH_BAI[x][1]}"><b>{_TH_BAI[x][0]}</b><small>{_TH_GOC_TEN[x[0]]} · {_TH_BAI[x][2]} · Cấp độ: {_TH_BAI[x][3] or "đang biên soạn"} · kèm thực hành hôm nay</small></a></li>'
                    for x in bai if x in _TH_BAI)
        b += ''.join(f'<li><a href="{goc}{h}"><b>{n}</b><small>Thực hành</small></a></li>' for h, n in them)
        o += f'''<details class="th-nc" id="nhom-{k}"><summary>
    <span class="th-nc__anh"><img src="{goc}assets/img/phap-lanh/{anh}.webp" alt="" width="560" height="249" loading="lazy"></span>
    <span class="th-nc__chu"><small>Nhóm {c}</small><b>{t}</b><span>{dan}</span></span><i aria-hidden="true">+</i></summary>
  <div class="th-nc__noi">
    <h3>Bạn đang…</h3><ul class="th-nc__can">{''.join(f'<li>{x}</li>' for x in ds)}</ul>
    <h3>Bài đọc và thực hành phù hợp</h3><ul class="th-nc__bai">{b}</ul>
    <p class="th-nc__dong"><b>Thời lượng tham khảo:</b> theo từng bài; bộ thực hành có thời lượng riêng {DANG_BS}</p>
    <p class="th-nc__dong"><b>Lưu ý an toàn:</b> làm nhẹ, vừa sức, dừng lại khi đau tăng hoặc chóng mặt. <a href="{goc}phap-lanh/an-toan.html#{neo}">{TH_AT_NEO[neo]} →</a></p>
    {f'<p class="th-nc__dong"><b>Cần người có chuyên môn?</b> <a href="{goc}cham-soc.html">Chăm sóc sức khỏe</a> · <a href="{goc}dat-lich.html">Đặt lịch</a></p>' if cm else ''}
  </div></details>'''
    return f'<div class="th-nc-ds">{o}</div>'


# 7 nhu cầu dùng chung (Thầy chốt 13/12/2026, khóa = TC_NHU_CAU/PE_NHU_CAU) gom từ 8 nhóm A–H cũ; trang /thuc-hanh/loi/ vẫn dùng TH_NHU_CAU.
TH_BAY = [('cham-soc-co-the', ['dau-moi']), ('giam-cang-thang', ['cam-xuc']), ('ngu-nghi', ['giac-ngu']), ('van-dong', ['the-luc']),
          ('an-uong', ['dinh-duong']), ('hoi-tho', ['hoi-tho']), ('loi-song-lanh-manh', ['song-lanh', 'tinh-thuc'])]


def th_bay_khoi(goc):
    """Bảy nhu cầu (trang Hôm nay bạn cần gì?): bấm mở từng nhu cầu; giữ neo #nhom-<cũ> cho liên kết cũ."""
    nc = {x[0]: x for x in TH_NHU_CAU}
    ten = {k: t for k, ic, t, q in TC_NHU_CAU}
    o = ''
    for k7, cu in TH_BAY:
        ds_nc = [nc[c] for c in cu]
        anh, dan = ds_nc[0][3], ds_nc[0][4]
        can, bai, neo = [], '', []
        for k, c, t, a, d, ds, bs, them, n, cm in ds_nc:
            can += ds
            bai += ''.join(f'<li><a href="{goc}{_TH_BAI[x][1]}"><b>{_TH_BAI[x][0]}</b><small>{_TH_GOC_TEN[x[0]]} · {_TH_BAI[x][2]}</small></a></li>' for x in bs if x in _TH_BAI)
            bai += ''.join(f'<li><a href="{goc}{h}"><b>{m}</b><small>Thực hành</small></a></li>' for h, m in them if 'pl-phap' not in h)
            neo.append(n)
        cm = any(x[9] for x in ds_nc)
        moc = ''.join(f'<span id="nhom-{c}" class="th-nc__neo"></span>' for c in cu)
        o += f'''<details class="th-nc" id="{k7}">{moc}<summary>
    <span class="th-nc__anh"><img src="{goc}assets/img/phap-lanh/{anh}.webp" alt="" width="560" height="249" loading="lazy"></span>
    <span class="th-nc__chu"><b>{ten[k7]}</b><span>{dan}</span></span><i aria-hidden="true">+</i></summary>
  <div class="th-nc__noi">
    <h3>Bạn đang…</h3><ul class="th-nc__can">{''.join(f'<li>{x}</li>' for x in can)}</ul>
    <h3>Bài đọc và thực hành phù hợp</h3><ul class="th-nc__bai">{bai}</ul>
    <p class="th-nc__dong"><b>Lưu ý an toàn:</b> làm nhẹ, vừa sức, dừng lại khi đau tăng hoặc chóng mặt. <a href="{goc}phap-lanh/an-toan.html#{neo[0]}">{TH_AT_NEO[neo[0]]} →</a></p>
    {f'<p class="th-nc__dong"><b>Cần người có chuyên môn?</b> <a href="{goc}cham-soc.html">Chăm sóc sức khỏe</a> · <a href="{goc}dat-lich.html">Đặt lịch</a></p>' if cm else ''}
  </div></details>'''
    return f'<div class="th-nc-ds">{o}</div>'

def th_the(h, anh, t, m, nhan='', goc=''):
    """Thẻ cổng ngang (ảnh + tên + một dòng). h = '' → thẻ chưa mở, ghi nhãn."""
    hinh = f'<span class="th-the__anh"><img src="{goc}assets/img/{anh}.webp" alt="" loading="lazy"></span>' if anh else ''
    if not h:
        return f'<div class="th-the th-the--cho">{hinh}<span class="th-the__chu"><b>{t}</b><span>{m}</span><em>{nhan or "Đang biên soạn"}</em></span></div>'
    return f'<a class="th-the hien-dan" href="{goc}{h}">{hinh}<span class="th-the__chu"><b>{t}</b><span>{m}</span><i>Bước vào →</i></span></a>'


_TH_ASANA = (('phap-lanh/84-asana.html', 'asana/cong', '84 Asana Yoga', 'Hệ thống tư thế Yoga cổ điển được tổ chức và hướng dẫn theo cấu trúc Thân – Tâm – Trí.')
             if _AS_CO_CONG() else ('', 'asana/cong', '84 Asana Yoga', 'Hệ thống tư thế Yoga cổ điển được tổ chức và hướng dẫn theo cấu trúc Thân – Tâm – Trí.'))
TH_CUM = [
    ('thu-vien', 'Thư viện', 'Tra cứu và học từng bước', [
        ('pl-phap.html', 'cong-kg/phap-lanh', '108 Pháp lành', 'Thư viện thực hành cộng đồng, miễn phí.'),
        # 13/12/2026 lệnh tinh giản: 84 Asana và 108 Huyệt lành ẩn chờ rà soát (trang vẫn giữ, noindex)
        ]),
    ('nuoi-duong', 'Nuôi dưỡng', 'Ý hướng sống và nhịp sống mỗi ngày', [
        # 13/12/2026: 108 Nguyện lành chuyển sang Minh Tâm thành "Lời chiêm nghiệm" (giữ địa chỉ)
        ('tinh-thuc/mot-ngay.html', 'phap-lanh/loi-tinh-thuc', 'Một ngày tỉnh thức', 'Gợi ý cách đưa thực hành vào bốn thời điểm trong ngày.'),
        ('pe/index.html', 'thuc-hanh/cong', 'Chương trình thực hành', 'Thử thách 7 ngày, nhật ký, đồng hồ và tiến trình của riêng bạn.')]),
    ('ho-tro', 'Hỗ trợ', 'Thực hành vừa sức, biết bước tiếp theo', [
        ('phap-lanh/an-toan.html', 'phap-lanh/pl-bia', 'An toàn thực hành', 'Nền tảng an toàn trước khi áp dụng bất cứ phương pháp nào.'),
        ('phap-lanh/lo-trinh.html', 'cong-kg/hanh-trinh', 'Bản đồ thực hành', 'Giúp người dùng nhìn lại và tiếp tục hành trình.')]),
]


def th_nam_buoc(goc=''):
    return ('<ol class="th-buoc">' + ''.join(f'<li><a href="{goc}{h}"><span>{i}</span><b>{t}</b><small>{m}</small></a></li>' for i, (t, m, h) in enumerate(TH_NAM_BUOC, 1))
            + '</ol><p class="th-buoc__ghi">Không bắt buộc đi theo thứ tự. Bạn có thể vào thẳng bất cứ nội dung nào phù hợp.</p>')


def th_khan(goc=''):
    return (f'<aside class="th-khan" role="note"><b>Khi cần cấp cứu</b><p>{TH_KHAN} Hãy gọi <a href="tel:115">115</a>, '
            f'không thực hành lúc này. <a href="{goc}phap-lanh/an-toan.html#goi-115">Xem dấu hiệu cảnh báo →</a></p></aside>')


# (cũ) trang Thực hành 4 cụm (PR 112) thay bằng trang trung tâm Hành trình tự chăm sóc bên dưới (13/12/2026); bản cũ còn trong git.
# ===== HÀNH TRÌNH TỰ CHĂM SÓC · PR 1 (Thầy duyệt bản thiết kế 13/12/2026) =====
# /thuc-hanh/ là trang trung tâm, 8 khu theo thứ tự Thầy chốt: giới thiệu + BẮT ĐẦU HÀNH TRÌNH → khám phá nhu cầu
# → hành trình nổi bật (chỉ hành trình đã duyệt, chưa có thì ẩn) → phương pháp năm bước → lối phụ thực hành đơn lẻ
# → Sổ tay → an toàn → hình thức đồng hành. Thiết kế: https://claude.ai/artifact/3tsdXzHnnKeZcaoZ1U2LYr
# Nút BẮT ĐẦU HÀNH TRÌNH tạm dẫn tới /thuc-hanh/tim/ cho tới khi có luồng /thuc-hanh/bat-dau/ (PR 3).
HT_BAT_DAU = 'phap-lanh/tim.html'
HT_DA_DUYET = []  # (khóa trang, tên, lĩnh vực, phút/ngày, mức độ, một dòng mục đích) — chỉ hành trình Thầy đã duyệt
HT_NAM_BUOC = [('Nhận biết', 'Hôm nay thân và tâm mình đang cần điều gì?'),
               ('Hiểu đúng', 'Thực hành này giúp được gì, và giới hạn của nó ở đâu.'),
               ('Chọn phù hợp', 'Chọn việc vừa sức, vừa thời gian, đọc lưu ý an toàn trước.'),
               ('Thực hành', 'Làm từng bước, nhẹ nhàng, dừng lại khi thấy không ổn.'),
               ('Quan sát và điều chỉnh', 'Ghi lại cảm nhận, giữ điều hợp, đổi điều chưa hợp.')]
HT_DUNG = ['Đau tăng lên, đau nhói hoặc tê lan.', 'Chóng mặt, khó thở, tim đập dồn.', 'Thấy bất an, hoảng sợ hay mệt lả.']
HT_DONG_HANH = [('Tự thực hành', 'Miễn phí', 'Kiến thức nền tảng, bài thực hành, hành trình 7 ngày và sổ tay. Không cần đăng nhập.'),
                # ('Đồng hành nhóm', 'Có phí', …) ẩn 17/12/2026 tới khi mở nhóm đầu tiên
                ('Hướng dẫn 1:1', 'Riêng cho bạn', 'Trao đổi ban đầu, bài tập phù hợp thể trạng, theo dõi sát hơn.')]


def ht_noi_bat(goc=''):
    if not HT_DA_DUYET:
        return ''
    the = ''.join(f'<a class="nt-hang" href="{goc}{h}"><span class="ht-so">7</span><span><b>{t}</b>'
                  f'<small>{lv} · 7 ngày · {p} phút/ngày · {md}</small><small>{mt}</small></span></a>' for h, t, lv, p, md, mt in HT_DA_DUYET)
    return f'''<section class="nt-khoi" style="padding-top:0" aria-labelledby="ht-noi-bat"><div class="khung">
  <p class="nt-mat">Hành trình 7 ngày</p><h2 id="ht-noi-bat" class="nt-h2 nt-h2--vua">Hành trình nổi bật</h2>{the}
</div></section>'''


phap_lanh = f'''
<div class="nt ht">
<section class="nt-khoi ht-bia" aria-labelledby="ht-tieu-de"><div class="khung">
  <p class="nt-mat">Thực hành Dưỡng sinh Toàn diện</p>
  <h1 id="ht-tieu-de">Hành trình tự chăm sóc</h1>
  <p class="nt-dan">Mỗi ngày một việc nhỏ, vừa sức và an toàn. Bạn chọn điều mình cần, thực hành, rồi tự quan sát sự thay đổi của chính mình.</p>
  <div class="nt-hero__nut"><a class="nt-nut nt-nut--chinh" href="{HT_BAT_DAU}" data-ht-bat-dau>Tìm bài thực hành phù hợp</a><a class="nt-nut nt-nut--phu" href="#" data-mo-tho>Mở 1 phút tĩnh tâm</a></div>
  <p class="tc-mien">Miễn phí, không cần đăng nhập.</p>
</div></section>

<section class="nt-khoi" style="padding-top:0" id="nhu-cau" aria-labelledby="ht-nhu-cau"><div class="khung">
  <div class="nt-hop-can">
    <div><p class="nt-mat">Khám phá nhu cầu</p><h2 id="ht-nhu-cau" class="nt-h2">Bạn muốn chăm sóc điều gì?</h2>
      <p class="nt-mo">Chọn một điều. Mỗi lựa chọn dẫn tới bài đọc và thực hành phù hợp, có ghi rõ khi nào không nên làm. Đây không phải trang chẩn đoán bệnh.</p></div>
    <div class="nt-chips">{''.join(f'<a class="nt-chip" href="{HT_BAT_DAU}#{k}" data-nhu-cau="{k}">{_nt_ic(ic)}{t}</a>' for k, ic, t, q in TC_NHU_CAU)}</div>
  </div>
</div></section>

<!--HT_NOI_BAT-->

<section class="nt-khoi" style="padding-top:0" aria-labelledby="ht-phuong-phap"><div class="khung">
  <p class="nt-mat">Phương pháp</p><h2 id="ht-phuong-phap" class="nt-h2 nt-h2--vua">Năm bước tự chăm sóc</h2>
  <ol class="ht-buoc">{''.join(f'<li><span>{i}</span><b>{t}</b><small>{m}</small></li>' for i, (t, m) in enumerate(HT_NAM_BUOC, 1))}</ol>
</div></section>

<section class="nt-khoi nt-khoi--gon ht-phu" aria-labelledby="ht-don-le"><div class="khung">
  <h2 id="ht-don-le" class="ht-h3">Đã biết mình muốn tập gì?</h2>
  <p class="nt-mo">Tìm một bài thực hành đơn lẻ theo năm lĩnh vực.</p>
  <div class="ht-lv">{''.join(f'<a href="/phap-lanh/tim/?q={q}"><span>{_nt_ic(_LV_IC[ma])}</span>{t}</a>' for ma, t, m, q in TC_LINH_VUC)}</div>
  <p class="nt-mo nt-nho"><a class="nt-lien" href="{HT_BAT_DAU}">Tìm bài thực hành</a> · <a class="nt-lien" href="tinh-thuc/mot-ngay.html">Một ngày tỉnh thức</a> · <a class="nt-lien" href="goc-thien-tap.html">Góc Thiền tập</a></p>
</div></section>

<section class="nt-khoi nt-khoi--gon" aria-labelledby="ht-so-tay"><div class="khung ht-hai">
  <div class="ht-o">
    <p class="nt-mat">Sổ tay cá nhân</p><h2 id="ht-so-tay" class="ht-h3">Ghi lại hành trình của bạn</h2>
    <p class="nt-mo">Bài đã lưu, những buổi đã thực hành, thời lượng và cảm nhận. Sổ tay lưu ngay trên máy của bạn; muốn dùng trên nhiều máy thì đăng nhập.</p>
    <a class="nt-lien" href="pe/so-tay.html">Mở sổ tay</a>
  </div>
  <div class="ht-o" id="an-toan">
    <p class="nt-mat">Hướng dẫn an toàn</p><h2 class="ht-h3">Dừng lại khi</h2>
    <ul class="ht-dung">{''.join(f'<li>{x}</li>' for x in HT_DUNG)}</ul>
    <a class="nt-lien" href="phap-lanh/an-toan.html">Đọc an toàn thực hành</a>
  </div>
</div></section>

<section class="nt-khoi" aria-labelledby="ht-dong-hanh"><div class="khung">
  <p class="nt-mat">Hình thức đồng hành</p><h2 id="ht-dong-hanh" class="nt-h2 nt-h2--vua">Đi một mình hay có người cùng đi</h2>
  <div class="tc-cap">{''.join(f'<div class="tc-cap__o"><small>{p}</small><b>{t}</b><p>{m}</p></div>' for t, p, m in HT_DONG_HANH)}</div>
  <p class="nt-mo nt-nho"><a class="nt-lien" href="phap-lanh/dong-hanh.html">Xem các hình thức đồng hành</a></p>
  {th_khan()}
</div></section>
</div>
'''

ht_dong_hanh = f'''
<div class="nt ht">
<section class="nt-khoi ht-bia" aria-labelledby="dh-tieu-de"><div class="khung">
  <p class="nt-mat">Hành trình tự chăm sóc</p>
  <h1 id="dh-tieu-de">Hình thức đồng hành</h1>
  <p class="nt-dan">Kiến thức nền tảng và thực hành phổ cập luôn mở cho mọi người. Đồng hành có phí là có thêm người cùng đi, không phải mua kiến thức.</p>
</div></section>
<section class="nt-khoi" style="padding-top:0"><div class="khung">
  <div class="ht-dh">
    <article class="tc-cap__o" id="tu-thuc-hanh"><small>Miễn phí</small><b>Tự thực hành</b>
      <p>Dành cho mọi người muốn tự chăm sóc mỗi ngày.</p>
      <ul class="ht-dung"><li>Bài thực hành có hướng dẫn từng bước và lưu ý an toàn.</li><li>Hành trình 7 ngày theo nhu cầu.</li><li>Sổ tay ghi buổi tập và cảm nhận, lưu trên máy của bạn.</li><li>Không cần đăng nhập.</li></ul>
      <a class="nt-lien" href="../phap-lanh.html">Bắt đầu hành trình</a></article>
    <!-- Đồng hành nhóm: ẩn 17/12/2026 tới khi mở nhóm đầu tiên -->
    <article class="tc-cap__o" id="huong-dan-1-1"><small>Riêng cho bạn</small><b>Hướng dẫn 1:1</b>
      <p>Dành cho người cần bài tập riêng theo thể trạng.</p>
      <ul class="ht-dung"><li>Trao đổi ban đầu về nhu cầu và sức khỏe hiện tại.</li><li>Bài tập phù hợp thể trạng, điều chỉnh theo từng buổi.</li><li>Chăm sóc theo phương pháp Y học cổ truyền và dưỡng sinh.</li></ul>
      <a class="nt-lien" href="../dat-lich.html">Gửi nhu cầu</a></article>
  </div>
  <p class="nt-mo nt-nho">Cần hỏi thêm? Nhắn Zalo <a class="nt-lien" href="{ZALO}">0915.472.315</a>. Các hình thức đồng hành hỗ trợ tự chăm sóc, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
</div>
'''
DUONG['phap-lanh/dong-hanh.html'] = 'phap-lanh/dong-hanh/'
TEN_DUONG['phap-lanh/dong-hanh/'] = 'Hình thức đồng hành'


# Một ngày tỉnh thức (đặc tả Thực hành, Thầy gửi 12/12/2026): bốn thời điểm, chữ nguyên văn; "một việc nhỏ" chọn từ chính danh sách, bài đọc kèm là bài Góc Thiền tập của Thầy.
MNTT = [('buoi-sang', 'Buổi sáng', 'Khởi đầu tỉnh thức', ['Thức dậy và nhận biết cơ thể.', 'Một khoảng dừng quan sát hơi thở tự nhiên.', 'Vận động nhẹ phù hợp.', 'Uống nước và chuẩn bị ngày mới.', 'Khởi đầu bằng một ý hướng tốt lành.'], 1, ('thien-tap', '05')),
        ('buoi-trua', 'Buổi trưa', 'Dừng lại và quan sát', ['Nhận biết tư thế và trạng thái cơ thể.', 'Nghỉ ngơi ngắn nếu có thể.', 'Ăn uống chánh niệm.', 'Nhận biết sự mệt mỏi.', 'Điều chỉnh nhịp làm việc.'], 2, ('thien-tap', '12')),
        ('buoi-chieu', 'Buổi chiều', 'Vận động và tái tạo', ['Đi bộ hoặc vận động phù hợp.', 'Thư giãn sau công việc.', 'Quan sát hơi thở.', 'Dành thời gian cho thiên nhiên.', 'Kết nối với gia đình và người thân.'], 0, ('thien-tap', '11')),
        ('buoi-toi', 'Buổi tối', 'Nhìn lại và biết ơn', ['Giảm kích thích trước giờ ngủ.', 'Nhận biết cảm xúc trong ngày.', 'Tự soi chiếu những việc đã làm.', 'Ghi nhận điều đáng biết ơn.', 'Chuẩn bị giấc ngủ.'], 3, ('thien-tap', '06'))]


def _mn_the(k, b, t, ds, viec, bai):
    x = _TH_BAI.get(bai)
    doc = f'<p class="mn-the__doc">Đọc thêm: <a href="../{x[1]}">{x[0]}</a></p>' if x else ''
    return (f'<article class="the mn-the hien-dan" id="{k}"><span class="so">{b}</span><h2 class="chu-vua">{t}</h2>'
            f'<p class="mn-the__viec"><small>Một việc nhỏ gợi ý</small>{ds[viec]}</p><ul class="ds">{"".join(f"<li>{y}</li>" for i, y in enumerate(ds) if i != viec)}</ul>'
            f'<p class="tt-gio">Thời lượng: <b>linh hoạt</b>, vài phút cũng đủ.</p>{doc}</article>')


mot_ngay = f'''
{chuong_dau('·', 'Thực hành', 'Một ngày tỉnh thức', 'Những khoảng dừng nhỏ trong ngày.', 'Một hành trình thực hành đơn giản, giúp mỗi người dành những khoảng dừng nhỏ để nhận biết và chăm sóc bản thân trong ngày.', '../')}
{pl_nav('../', 'tinh-thuc/mot-ngay.html')}
<section class="muc"><div class="khung">
  <p class="mo tt-doc giua hien-dan">Không cần làm hết. Mỗi thời điểm, chọn một việc nhỏ mà bạn làm được hôm nay.</p>
  <div class="mn-bon">{''.join(_mn_the(*x) for x in MNTT)}</div>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung tt-doc hien-dan">
  <div class="tt-an-toan"><b>Điều chỉnh theo nhịp sống của bạn</b><p>Đây không phải lịch cứng cho mọi người. Người làm ca đêm, người cao tuổi, người bệnh hoặc người có lịch sinh hoạt khác hãy điều chỉnh thời điểm và mức độ cho phù hợp với mình.</p>
  <p>Các gợi ý trên dành cho việc tự chăm sóc mỗi ngày. Nếu bạn đang mang thai, có bệnh tim mạch, huyết áp, chấn thương hay đau kéo dài, hãy hỏi ý kiến người hành nghề y tế trước khi tập. Dừng lại khi thấy đau, chóng mặt hay khó thở. <a href="../phap-lanh/an-toan.html">An toàn thực hành →</a></p></div>
</div></section>
<section class="muc dai-phu" style="padding-top:clamp(50px,7vw,90px)"><div class="khung">
  {tieu_muc('·', 'Bộ thực hành', 'Từng bước, đều đặn', 'Mỗi bài có mục đích, hướng dẫn từng bước, thời lượng, lưu ý an toàn và đối tượng cần thận trọng.', lop='chu-vua', sen=False)}
  <div class="luoi luoi-4">{''.join(f'<div class="the hien-dan"><h3>{t}</h3>{DANG_BS}</div>' for t in BO_TH)}</div>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="th-tiep"><a href="../phap-lanh/tim.html"><small>Bắt đầu</small><b>Hôm nay bạn cần gì? →</b></a><a href="../phap-lanh/lo-trinh.html"><small>Nhìn lại</small><b>Bản đồ thực hành →</b></a></div>
  <p class="tt-cam-ket-nho">Nội dung mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
'''

pl_tam = f'''
{dau_tam('Thực hành')}
{HDD_BAND}
<section class="pl-band"><div class="khung">
  <h2 class="pl-tieu"><i></i>Hành trình thực hành<i></i></h2>
  {pl_hanh_trinh('')}
  <p class="giua" style="margin-top:18px"><a href="phap-lanh/lo-trinh.html">Xem bản đồ hành trình →</a></p>
</div></section>
<section class="pl-tim-the khung" id="tim-pl">
  <h2 class="pl-tim-the__hoi">{PL_LA}Hôm nay, bạn muốn dành sự quan tâm cho điều gì nơi chính mình?</h2>
  {pl_o_tim().replace('>Tìm</button>', '>Tìm ngay</button>')}
  <!--PL_CHIPS::Đau vai gáy|Mất ngủ|Căng thẳng|Thở đúng|Vận động nhẹ|Đau lưng|Thư giãn|Dinh dưỡng|Thiền định|Mệt mỏi-->
  <p class="pl-ghi">Gợi ý hướng chăm sóc, không phải công cụ chẩn đoán. <a href="phap-lanh/an-toan.html">An toàn khi thực hành →</a></p>
</section>
{PL_BAT_DAU}
<section class="pl-band" id="tam-loi"><div class="khung">
  <h2 class="pl-tieu"><i></i>Khám phá Tám lối chăm sóc<i></i></h2>
  <div class="pl-loi-anh">{''.join(f'<a class="pl-o pl-loi-a" href="phap-lanh/loi-{k}.html">{pl_anh("loi-" + k, "")}<span class="pl-loi-a__chu"><b>{t}</b><i aria-hidden="true">→</i></span></a>' for k, t, m, _, _ in PL_LOI)}</div>
</div></section>
<section class="pl-band pl-band--sat"><div class="khung pl-doi">
  <div class="pl-the-lon">
    <div><h2 class="pl-the-lon__ten">Khám phá 9 nhóm pháp</h2><p>108 Pháp Lành, hành trang cho một cuộc sống khỏe mạnh, an vui và tỉnh thức.</p>
    <a class="pl-nut pl-nut--xanh" href="pl-phap.html#chin-nhom">Khám phá ngay <span aria-hidden="true">→</span></a></div>
    {pl_vong9()}
  </div>
  <div class="pl-the-lon pl-the-lon--nhat">
    <div><h2 class="pl-the-lon__ten">Tra cứu theo triệu chứng và trạng thái</h2><p>Tìm pháp phù hợp với nhu cầu của bạn.</p>
    <a class="pl-nut pl-nut--vien" href="phap-lanh/tim.html">Bắt đầu tra cứu <span aria-hidden="true">→</span></a></div>
    {pl_anh('pl-tra-cuu', '', 'pl-the-lon__hinh', '320', '409')}
  </div>
</div></section>
<section class="pl-band"><div class="khung">
  {PL_BA_KG}
</div></section>
<section class="pl-band pl-band--cuoi"><div class="khung">
  {PL_CONG_TU_BIA}
</div></section>
<script src="assets/phap-lanh.js" defer></script>
'''

pl_tim = f'''
<div class="pl-dem"></div>
{pl_nav('../', 'phap-lanh/tim.html')}
<section class="pl-band"><div class="khung pl-hep">
  <p class="so-muc"><b>·</b><i></i>Cánh cổng đầu tiên</p>
  <h1 class="pl-h2">Hôm nay bạn cần gì?</h1>
  <p class="pl-dan">Chọn một nhu cầu bên dưới, hoặc gõ tự nhiên, có dấu hay không dấu đều được: "mỏi cổ", "mat ngu", "căng thẳng".</p>
  <p class="pl-ghi">Đây là công cụ tìm thực hành theo nhu cầu, không phải trang chẩn đoán bệnh. Lựa chọn của bạn không dùng để kết luận bệnh lý và không được lưu lại.</p>
  {pl_o_tim().replace('action="phap-lanh/tim.html"', 'action="tim.html"')}
  <!--PL_CHIPS:../:Đau vai gáy|Mất ngủ|Căng thẳng|Thở đúng|Vận động nhẹ|Mệt mỏi|Đau lưng|Thiền|Dinh dưỡng-->
  <div class="pl-kq" data-pl-kq aria-live="polite"><noscript><p class="pl-ghi">Ô tìm cần bật JavaScript. Bạn có thể chọn một trong bảy nhu cầu bên dưới.</p></noscript></div>
</div></section>
<section class="pl-band th-nc-band" id="bay-nhu-cau"><span id="tam-nhom"></span><div class="khung pl-hep">
  <h2 class="pl-h3">Bảy nhu cầu chăm sóc</h2>
  <p class="pl-dan">Bấm vào một nhu cầu để xem bài đọc và thực hành phù hợp, lưu ý an toàn và nội dung liên quan.</p>
  {th_bay_khoi('../')}
  {th_khan('../')}
</div></section>
<script>(function(){{function m(){{var d=document.getElementById(decodeURIComponent(location.hash.slice(1)));d=d&&d.closest('details');if(d){{d.open=true;d.scrollIntoView({{block:'start'}});}}}}m();addEventListener('hashchange',m);}})();</script>
{''.join(f'<template data-pl-huy="{k}">{pl_huy(PL_ICON_LOI[k])}</template>' for k, *_ in PL_LOI)}
<script>window.PL_DU_LIEU={json.dumps({"loi": [[k, t, m, n, tu] for k, t, m, n, tu in PL_LOI], "dong_nghia": PL_DONG_NGHIA, "co_do": PL_CO_DO, "phap": [], "bai": "__PL_BAI__"}, ensure_ascii=False)};</script>
<script src="../assets/phap-lanh.js" defer></script>
'''


def pl_trang_loi(i):
    k, t, m, nhu_cau, _ = PL_LOI[i]
    khac = ''.join(f'<a class="pl-chip" href="loi-{x[0]}.html">{x[1]}</a>' for x in PL_LOI if x[0] != k)
    return f'''
<div class="pl-dem"></div>
{pl_nav('../')}
<section class="pl-band"><div class="khung pl-hep" style="text-align:center">
  {pl_huy(PL_ICON_LOI[k])}
  <p class="so-muc" style="justify-content:center"><b>{i + 1}</b><i></i>Lối chăm sóc</p>
  <h1 class="pl-h2">{t}</h1><p class="pl-dan">{m}</p>
</div></section>
<section class="pl-band pl-rung"><div class="khung pl-hep">
  <h2 class="pl-h3">Nhu cầu thường gặp</h2>
  <div class="pl-chips">{''.join(pl_chip(x, '../') for x in nhu_cau)}</div>
  <h2 class="pl-h3" style="margin-top:34px">Pháp phù hợp</h2>
  <div data-pl-ds="loi:{k}"><p class="pl-dan">Các pháp cho lối này đang được biên soạn và sẽ được duyệt trước khi đăng.</p><span class="nhan-bs">Đang biên soạn</span></div>
  <h2 class="pl-h3" style="margin-top:34px">Các lối khác</h2><div class="pl-chips">{khac}</div>
</div></section>
<script src="../assets/phap-lanh.js" defer></script>
'''


def pl_trang_nhom(i):
    k, t, m = PL_NHOM[i]
    n = pl_so_nhom(k)
    o = ''.join(f'<div class="pl-o-trong"><span>{t} {j:02d}</span><small>Đang biên soạn</small></div>' for j in range(n + 1, 13))
    khac = ''.join(f'<a class="pl-chip" href="nhom-{x[0]}.html">{x[1]}</a>' for x in PL_NHOM if x[0] != k)
    return f'''
<div class="pl-dem"></div>
{pl_nav('../')}
<section class="pl-band"><div class="khung pl-hep" style="text-align:center;--m:{PL_MAU[k]}">
  {pl_huy(PL_ICON_NHOM[k], n)}
  <p class="so-muc" style="justify-content:center"><b>{i + 1}</b><i></i>Nhóm pháp</p>
  <h1 class="pl-h2">{t}</h1><p class="pl-dan">{m}</p><p class="pl-ghi"><span data-pl-dem="{k}">{n}</span>/12 pháp đã đăng</p>
</div></section>
<section class="pl-band pl-rung"><div class="khung">
  <div class="pl-luoi-phap" data-pl-ds="nhom:{k}"></div>
  <div class="pl-luoi-trong">{o}</div>
  <h2 class="pl-h3" style="margin-top:34px;text-align:center">Các nhóm khác</h2><div class="pl-chips" style="justify-content:center">{khac}</div>
</div></section>
<script src="../assets/phap-lanh.js" defer></script>
'''


# Bản đồ thực hành (đặc tả Thực hành 12/12/2026): năm phần A–E, chữ nguyên văn; trang hướng dẫn trực quan, không đăng nhập, không lưu dữ liệu sức khỏe.
BD_PHAN = [('A', 'Bắt đầu', ['Tôi muốn chăm sóc điều gì?', 'Tôi đang ở mức độ nào?', 'Tôi có thể dành bao nhiêu thời gian?', 'Tôi có giới hạn sức khỏe nào cần lưu ý?'],
            [('phap-lanh/tim.html', 'Hôm nay bạn cần gì?')]),
           ('B', 'Lựa chọn', ['Chọn nhóm nhu cầu.', 'Chọn pháp lành hoặc phương pháp phù hợp.', 'Chọn thời lượng vừa sức.', 'Đọc lưu ý an toàn.'],
            [('phap-lanh/tim.html#tam-nhom', 'Tám nhóm nhu cầu')]),  # 13/12/2026: Huyệt lành ẩn chờ rà soát
           ('C', 'Thực hành', ['Thực hiện theo hướng dẫn.', 'Điều chỉnh theo khả năng.', 'Ghi nhận cảm nhận sau thực hành.'],
            [('phap-lanh/an-toan.html', 'An toàn thực hành')]),
           ('D', 'Duy trì', ['Chọn một thói quen nhỏ.', 'Lặp lại khi phù hợp.', 'Thay đổi khi cơ thể hoặc hoàn cảnh thay đổi.'],
            [('tinh-thuc/mot-ngay.html', 'Một ngày tỉnh thức'), ('phap-lanh/108-loi-nguyen.html', '108 Nguyện lành')]),
           ('E', 'Nhìn lại', ['Tôi có duy trì được không?', 'Điều gì phù hợp với mình?', 'Điều gì cần điều chỉnh?', 'Khi nào cần hỗ trợ chuyên môn?'],
            [('y-dao.html', 'Sức khỏe'), ('dat-lich.html', 'Đặt lịch chăm sóc')])]
pl_lo_trinh = f'''
<div class="pl-dem"></div>
{pl_nav('../', 'phap-lanh/lo-trinh.html')}
<section class="pl-band"><div class="khung pl-hep" style="text-align:center">
  <p class="so-muc" style="justify-content:center"><b>·</b><i></i>Thực hành · Hỗ trợ</p>
  <h1 class="pl-h2">Bản đồ thực hành</h1>
  <p class="pl-dan">Giúp mỗi người biết mình đang bắt đầu từ đâu, đã lựa chọn điều gì và có thể tiếp tục như thế nào.</p>
</div></section>
<section class="pl-band pl-rung"><div class="khung">
  <ol class="bd-so-do">{''.join(f'<li class="bd-buoc hien-dan"><span class="bd-buoc__chu">{c}</span><h2>{t}</h2><ul>{"".join(f"<li>{x}</li>" for x in ds)}</ul><p class="bd-buoc__toi">{" · ".join(f'<a href="../{h}">{n} →</a>' for h, n in lk)}</p></li>' for c, t, ds, lk in BD_PHAN)}</ol>
  <p class="pl-ghi giua" style="margin-top:24px">Đi theo nhịp của mình, không chạy theo thành tích. Bản đồ này không yêu cầu đăng nhập và không lưu dữ liệu sức khỏe của bạn.</p>
</div></section>
<section class="pl-band"><div class="khung pl-hep">{th_khan('../')}</div></section>
<script src="../assets/phap-lanh.js" defer></script>
'''



# Trang An toàn (nháp con soạn, Thầy duyệt 4 ý 05/12/2026: phần hỏi bác sĩ là lời khuyên, không phải chỉ định;
# giữ câu chờ 1–2 giờ sau ăn no; sấy, xông thuộc nhóm Hơi thở tỉnh thức (Khí Pháp cũ); không thêm số đường dây hỗ trợ tâm lý)
PL_AN_TOAN_NHOM = [
    ('than-phap', 'Vận động chậm, khởi động trước. Có bệnh khớp, cột sống thì làm biên độ nhỏ.'),
    ('khi-phap', 'Thở nhẹ, không gắng. Chóng mặt thì trở về thở tự nhiên. Pháp sấy, xông nóng (sấy chân, sấy gáy): cẩn thận bỏng, nhất là người tê bì chân tay.'),
    ('duong-phap', 'Thảo mộc và món ăn dưỡng sinh không thay thuốc. Tiểu đường, bệnh thận, có thai, đang dùng thuốc: hỏi bác sĩ trước khi nhịn ăn hay dùng thảo mộc.'),
    ('nghi-phap', 'Mất ngủ kéo dài trên vài tuần, ngáy to kèm ngưng thở: nên đi khám.'),
    ('tam-phap', 'Thiền không thay điều trị trầm cảm, lo âu. Cảm xúc dâng mạnh thì dừng và tìm người hỗ trợ.'),
    ('tri-phap', 'Thực hành quan sát và suy ngẫm, không có lưu ý thể chất riêng.'),
    ('nhan-phap', 'Thực hành tình thương và kết nối; tôn trọng ranh giới của mình và người khác.'),
    ('sinh-phap', 'Ra nắng tránh giờ nắng gắt; đi bộ ngoài trời cần chỗ an toàn.'),
    ('dao-phap', 'Pháp mang tính văn hóa, tâm linh được gắn nhãn "Góc nhìn văn hóa · tâm linh", hỗ trợ thư giãn, không phải cách chữa bệnh.'),
]
_li = lambda ds: '<ul>' + ''.join(f'<li><b>{a}</b>{b}</li>' if b else f'<li>{a}</li>' for a, b in ds) + '</ul>'
# An toàn thực hành (đặc tả Thực hành 12/12/2026): 12 nhóm nội dung. Câu chữ lấy từ trang An toàn Thầy đã duyệt (05/12/2026)
# và nguyên tắc bắt buộc trong đặc tả; nhóm chưa có nội dung duyệt ghi "Đang biên soạn".
AT_NHOM = [('nguyen-tac', 'Nguyên tắc an toàn trước khi thực hành'), ('danh-gia', 'Đánh giá khả năng vận động'), ('giam-cuong-do', 'Khi nào nên giảm cường độ?'),
           ('dung-ngay', 'Khi nào cần dừng ngay?'), ('goi-115', 'Những dấu hiệu cảnh báo cần khám y tế'), ('yoga', 'Lưu ý khi tập Yoga'),
           ('hoi-tho', 'Lưu ý khi thực hành hơi thở'), ('huyet-vi', 'Lưu ý khi tự chăm sóc bằng huyệt vị'), ('cao-tuoi', 'Người cao tuổi và người hạn chế vận động'),
           ('benh-nen', 'Phụ nữ mang thai và người có bệnh nền'), ('tre-em', 'Trẻ em và nhóm cần giám sát phù hợp'), ('hieu-lam', 'Những hiểu lầm nguy hiểm trong tự chăm sóc sức khỏe')]
AT_BAT_BUOC = ['Không cố tập khi đau tăng hoặc chóng mặt.', 'Không ép biên độ khớp.', 'Không nín thở hoặc ép thở sâu khi chưa có hướng dẫn phù hợp.',
               'Không tự châm cứu hoặc tác động mạnh vào vùng nguy hiểm.', 'Không tự ý ngừng thuốc hoặc thay thế điều trị.',
               'Đau ngực, khó thở nghiêm trọng, ngất, yếu liệt đột ngột, méo miệng hoặc nói khó cần được đánh giá y tế khẩn cấp.']


def _at_h(i):
    k, t = AT_NHOM[i - 1]
    return f'<h2 class="pl-h3 at-h" id="{k}"><span>{i:02d}</span>{t}</h2>'


_li = lambda ds: '<ul>' + ''.join(f'<li><b>{a}</b>{b}</li>' if b else f'<li>{a}</li>' for a, b in ds) + '</ul>'
pl_an_toan = f"""
<div class="pl-dem"></div>
{pl_nav('../', 'phap-lanh/an-toan.html')}
<section class="pl-band"><div class="khung pl-hep pl-at">
  <p class="so-muc"><b>·</b><i></i>Thực hành · Hỗ trợ</p>
  <h1 class="pl-h2">An toàn thực hành</h1>
  <p class="pl-dan">Hiểu giới hạn của bản thân, thực hành vừa sức và biết khi nào cần dừng lại hoặc tìm kiếm sự hỗ trợ y tế. Mời bạn đọc trang này một lần trước khi bắt đầu.</p>
  {th_khan('../').replace('phap-lanh/an-toan.html#goi-115', '#goi-115')}
  <nav class="at-muc-luc" aria-label="Mười hai nhóm nội dung"><ol>{''.join(f'<li><a href="#{k}">{t}</a></li>' for k, t in AT_NHOM)}</ol></nav>

  <div class="at-bat-buoc"><h2>Nguyên tắc an toàn bắt buộc</h2><ul>{''.join(f'<li>{x}</li>' for x in AT_BAT_BUOC)}</ul></div>

  {_at_h(1)}
  {_li([('Lắng nghe cơ thể.', ' Pháp lành làm trong sự dịu dàng. Cơ thể báo gì, mình lắng nghe điều đó.'),
        ('Chọn chỗ an toàn:', ' sàn không trơn, đủ chỗ xung quanh, không quá nóng, có nước uống.'),
        ('Sau khi ăn no:', ' chờ khoảng 1 đến 2 giờ trước các pháp vận động.'),
        ('Đang có bệnh hoặc đang điều trị:', ' đọc mục 10 và hỏi ý kiến bác sĩ đang theo dõi mình trước.')])}

  {_at_h(2)}
  <p class="pl-dan">{DANG_BS}</p>

  {_at_h(3)}
  {_li([('Không so sánh với hình mẫu.', ' Làm tới mức cơ thể mình cho phép hôm nay.'),
        ('Vận động chậm, khởi động trước.', ' Có bệnh khớp, cột sống thì làm biên độ nhỏ.'),
        ('Cảm giác căng nhẹ là bình thường; đau thì không.', '')])}

  {_at_h(4)}
  {_li([('Dừng ngay khi đau nhói, đau tăng dần hay khó chịu.', ''),
        ('Không cố tập khi đau tăng hoặc chóng mặt.', ''),
        ('Chóng mặt khi tập thở:', ' trở về thở tự nhiên, ngồi hoặc nằm nhắm mắt vài phút. Mở mắt, thấy ổn rồi mới từ từ đứng dậy.'),
        ('Pháp khiến cảm xúc dâng mạnh:', ' dừng lại, trở về với hơi thở và bàn chân chạm đất. Nếu nỗi buồn, lo âu kéo dài, hãy tìm gặp bác sĩ hoặc chuyên gia tâm lý.')])}

  {_at_h(5).replace('id="goi-115"', 'id="canh-bao"')}
  <div class="pl-canh-bao" id="goi-115"><h3 class="at-h3">Gọi 115 ngay khi có một trong các dấu hiệu sau</h3>
  <p>Đây không phải lúc thực hành pháp lành. Hãy gọi <a href="tel:115">115</a> hoặc nhờ người đưa đến cơ sở y tế có cấp cứu gần nhất.</p>
  <p><b>Dấu hiệu đột quỵ (nhớ BE FAST):</b></p>
  {_li([('Thăng bằng: ', 'đột ngột chóng mặt, mất thăng bằng, đi đứng loạng choạng.'), ('Mắt: ', 'đột ngột mờ mắt, mất thị lực hoặc nhìn đôi.'),
        ('Mặt: ', 'một bên mặt xệ xuống, méo miệng khi cười.'), ('Tay chân: ', 'yếu hoặc tê một bên, không giơ được hai tay lên.'),
        ('Lời nói: ', 'nói ngọng, nói khó, lời nói lẫn lộn.'), ('Thời gian: ', 'gọi 115 ngay, kể cả khi các dấu hiệu đã tự hết sau ít phút.')])}
  <p><b>Dấu hiệu khác cần cấp cứu:</b></p>
  {_li([('Đau ngực kiểu bó chặt, đè ép, có thể lan ra tay, cổ hoặc hàm.', ''), ('Khó thở dữ dội, thở hổn hển, không nói được thành câu.', ''),
        ('Môi hoặc da tái, xanh, xám.', ''), ('Ngất, lơ mơ, gọi không tỉnh hẳn; co giật.', ''), ('Đau đầu dữ dội đột ngột, khác hẳn mọi lần.', '')])}
  <p>Khi đau ngực, không tự lái xe đến bệnh viện.</p></div>

  {_at_h(6)}
  {_li([('Không ép biên độ khớp.', ''),
        ('Người mới bắt đầu:', ' chưa làm các tư thế đứng bằng đầu, trồng chuối vai, ngồi kiết già khi chưa có người hướng dẫn trực tiếp.'),
        ('Có bệnh khớp, cột sống:', ' làm biên độ nhỏ; cao huyết áp chưa ổn định, bệnh tim, tăng nhãn áp: một số tư thế cần thay đổi (xem mục 10).')])}

  {_at_h(7)}
  {_li([('Không nín thở hoặc ép thở sâu khi chưa có hướng dẫn phù hợp.', ''),
        ('Thở nhẹ, không gắng.', ' Không thở mạnh và nhanh nếu bài không hướng dẫn như vậy. Chóng mặt thì trở về thở tự nhiên.'),
        ('Bệnh hô hấp', ' (hen, phổi tắc nghẽn): hỏi bác sĩ trước các pháp thở.'),
        ('Pháp sấy, xông nóng', ' (sấy chân, sấy gáy): cẩn thận bỏng, nhất là người tê bì chân tay.')])}

  {_at_h(8)}
  <p>108 Huyệt lành là thư viện kiến thức Y học cổ truyền, không phải công cụ hướng dẫn tự bấm huyệt để chữa bệnh.</p>
  {_li([('Không khuyến khích người dùng tự châm cứu.', ''),
        ('Không tác động sâu hoặc mạnh tại vùng nguy hiểm.', ''),
        ('Không khẳng định một huyệt có thể chữa khỏi bệnh.', ''),
        ('Phân biệt kiến thức huyệt vị truyền thống với bằng chứng nghiên cứu hiện đại.', ''),
        ('Kỹ thuật tác động chuyên sâu', ' thuộc chương trình đào tạo phù hợp và phạm vi chuyên môn.'),
        ('Đang dùng thuốc chống đông, có rối loạn đông máu, từng bị huyết khối:', ' hỏi bác sĩ trước các pháp xoa bóp, ấn huyệt.'),
        ('Đang điều trị ung thư:', ' vùng bệnh và vùng xạ trị cần tránh ấn mạnh.')])}

  {_at_h(9)}
  {_li([('Hay chóng mặt, dễ mất thăng bằng', ', hoặc từ 65 tuổi trở lên: nên hỏi ý kiến bác sĩ trước và thường cần điều chỉnh cách làm.'),
        ('Loãng xương', ' hoặc từng gãy xương do va chạm nhẹ.'),
        ('Vừa chấn thương, vừa mổ, đang đau cột sống hoặc khớp', ' (gối, háng, lưng).')])}

  {_at_h(10)}
  <p>Đây là lời khuyên và hướng dẫn chung từ kinh nghiệm làm nghề, không phải chỉ định y khoa. Những trường hợp dưới đây vẫn có thể thực hành, nhưng nên hỏi bác sĩ đang theo dõi mình trước, và thường cần điều chỉnh cách làm.</p>
  {_li([('Đang mang thai', ' hoặc vừa sinh: tránh môi trường nóng, tránh nằm ngửa lâu.'),
        ('Cao huyết áp chưa ổn định, bệnh tim, tăng nhãn áp:', ' một số tư thế và cách thở cần thay đổi.'),
        ('Tiểu đường đang dùng thuốc hoặc tiêm insulin:', ' hỏi bác sĩ trước mọi pháp có nhịn ăn hay thay đổi bữa ăn, vì dễ bị hạ đường huyết.'),
        ('Đang dùng thuốc điều trị:', ' hỏi bác sĩ hoặc dược sĩ trước khi dùng thảo mộc, vì một số vị có thể tương tác với thuốc.'),
        ('Không tự ý ngừng thuốc hoặc thay thế điều trị.', ' Không ngừng hay giảm thuốc bác sĩ đã kê vì đang thực hành.')])}

  {_at_h(11)}
  <p class="pl-dan">{DANG_BS}</p>

  {_at_h(12)}
  {_li([('Thực hành không thay thế việc đi khám.', ' Đừng dùng pháp lành để trì hoãn việc đi khám khi cơ thể có dấu hiệu bất thường.'),
        ('Ô tìm theo nhu cầu không chẩn đoán.', ' Nó chỉ gợi ý hướng chăm sóc, không cho biết bạn mắc bệnh gì.')])}
  <p class="pl-dan">Phần đầy đủ {DANG_BS}</p>

  <h2 class="pl-h3" id="theo-nhom">Lưu ý theo nhóm pháp</h2>
  <div class="pl-at__bang">{''.join(f'<div style="--m:{PL_MAU[k]}">{pl_icon(PL_ICON_NHOM[k])}<b>{dict((x[0], x[1]) for x in PL_NHOM)[k]}</b><p>{v}</p></div>' for k, v in PL_AN_TOAN_NHOM)}</div>

  <h2 class="pl-h3">Pháp Lành là gì, không là gì</h2>
  <p>Pháp Lành là những cách tự chăm sóc hằng ngày mà tôi đã học, thực hành và duyệt trước khi đăng. Chúng giúp bạn hiểu cơ thể mình hơn và chủ động giữ gìn sức khỏe.</p>
  <p>Pháp Lành không chẩn đoán bệnh, không kê đơn và không thay thế chẩn đoán và điều trị y khoa. Ô tìm theo biểu hiện chỉ gợi ý hướng chăm sóc, không cho biết bạn mắc bệnh gì. Đừng dùng pháp lành để trì hoãn việc đi khám khi cơ thể có dấu hiệu bất thường.</p>
  <p>Nếu còn băn khoăn một pháp có hợp với mình không, bạn có thể hỏi bác sĩ đang theo dõi mình, hoặc nhắn tôi qua Zalo <a href="https://zalo.me/0915472315">0915.472.315</a>.</p>

  <h2 class="pl-h3">Nguồn tham khảo</h2>
  <ul class="pl-at__nguon">
    <li><a href="https://tamanhhospital.vn/be-fast/" rel="noopener" target="_blank">Quy tắc BE FAST nhận biết đột quỵ</a>, Bệnh viện Đa khoa Tâm Anh</li>
    <li><a href="https://www.nhs.uk/conditions/stroke/symptoms" rel="noopener" target="_blank">Stroke: symptoms</a>, NHS (Anh)</li>
    <li><a href="https://www.nhs.uk/conditions/heart-attack/symptoms/" rel="noopener" target="_blank">Heart attack: symptoms</a>, NHS (Anh)</li>
    <li><a href="https://www.nccih.nih.gov/health/yoga-effectiveness-and-safety" rel="noopener" target="_blank">Yoga: Effectiveness and Safety</a>, NCCIH, Viện Y tế Quốc gia Hoa Kỳ</li>
    <li><a href="https://www.nccih.nih.gov/health/massage-therapy-what-you-need-to-know" rel="noopener" target="_blank">Massage Therapy: What You Need To Know</a>, NCCIH</li>
    <li><a href="https://www.nhsinform.scot/healthy-living/mental-wellbeing/breathing-and-relaxation-exercises/tips-for-doing-breathing-and-relaxation-exercises" rel="noopener" target="_blank">Tips for doing breathing and relaxation exercises</a>, NHS Inform (Scotland)</li>
    <li><a href="https://www.diabetes.org.uk/living-with-diabetes/eating/fasting" rel="noopener" target="_blank">Fasting and diabetes</a>, Diabetes UK</li>
  </ul>
</div></section>
<script src="../assets/phap-lanh.js" defer></script>
"""
DUONG['phap-lanh/an-toan.html'] = 'phap-lanh/an-toan/'
TEN_DUONG['phap-lanh/an-toan/'] = 'An toàn'

# Khuôn trang một pháp: worker điền nội dung pháp đã đăng vào [data-pl-phap] (worker/phap-lanh.js veTrangPhap)
pl_phap_khuon = f'''
<div class="pl-dem"></div>
{pl_nav('../')}
<section class="pl-band"><div class="khung pl-hep" data-pl-phap>
  <h1 class="pl-h2">Không tìm thấy pháp này</h1>
  <p class="pl-dan">Pháp bạn tìm chưa được đăng hoặc đã đổi mã. Mời bạn <a href="tim.html">tìm theo nhu cầu</a> hoặc xem <a href="../pl-phap.html#chin-nhom">Chín nhóm pháp</a>.</p>
</div></section>
<script src="../assets/phap-lanh.js" defer></script>
'''
DUONG['phap-lanh/phap.html'] = 'phap-lanh/phap/'
TEN_DUONG['phap-lanh/phap/'] = 'Pháp'
CHO_HOAN_THIEN.add('phap-lanh/phap.html')
KHONG_CHI_MUC.add('phap-lanh/phap.html')

for _x in PL_LOI:
    DUONG[f'phap-lanh/loi-{_x[0]}.html'] = f'phap-lanh/loi/{_x[0]}/'
    TEN_DUONG[f'phap-lanh/loi/{_x[0]}/'] = _x[1]
for _x in PL_NHOM:
    DUONG[f'phap-lanh/nhom-{_x[0]}.html'] = f'phap-lanh/nhom/{_x[0]}/'
    TEN_DUONG[f'phap-lanh/nhom/{_x[0]}/'] = _x[1]
TEN_DUONG['phap-lanh/tim/'] = 'Tìm theo nhu cầu'
TEN_DUONG['phap-lanh/lo-trinh/'] = 'Bản đồ thực hành'
# Trang lối/nhóm chưa có pháp: không lập chỉ mục cho tới khi có pháp được duyệt
_PL_CHO = {f'phap-lanh/loi-{x[0]}.html' for x in PL_LOI} | {f'phap-lanh/nhom-{x[0]}.html' for x in PL_NHOM}
CHO_HOAN_THIEN |= _PL_CHO
KHONG_CHI_MUC |= _PL_CHO

# ================= CÂU CHUYỆN CỦA TÔI (Thầy giao 04/12/2026) =================
# Bài kể chuyện nguyên văn của Thầy (bản Tellstory 04/12/2026). Chỉ chia đoạn, đặt tiêu đề phần và khối trích dẫn,
# không đổi lời. Thay cho trang Hành trình cũ (sách lật CHUONG, để dành).
CC_TEN = 'hanh-trinh.html'  # khóa cũ; địa chỉ thật /khong-gian/hanh-trinh/ (Thầy đổi tên 05/12/2026) (DUONG)


def cc_anh(ten, rong_webp, w, h, alt, chu_thich, lop=''):
    """Ảnh minh họa trong bài: WebP + JPG dự phòng, tải lười, có chú thích.
    06/12/2026 Thầy dặn gỡ mọi ảnh có mặt Thầy: không còn hiện ảnh trong bài Hành trình."""
    return ''
    return (f'<figure class="cc-anh {lop}"><picture><source type="image/webp" srcset="assets/img/{ten}-{rong_webp}.webp">'
            f'<img src="assets/img/{ten}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}"></picture>'
            f'<figcaption>{chu_thich}</figcaption></figure>')


def cc_trich(cau, nguon=''):
    return f'<blockquote class="cc-trich"><p>{cau}</p>' + (f'<cite>{nguon}</cite>' if nguon else '') + '</blockquote>'


# (id, số, tiêu đề phần, nội dung HTML)
CC_PHAN = [
    ('dau-benh', '01', 'Đã có một thời, tôi sống cùng bệnh tật nhiều hơn những gì mình mong muốn', f'''
<p>Từ nhỏ, tôi đã có thể trạng gầy yếu, sức đề kháng không tốt, thường xuyên cảm sốt.</p>
<p>Khoảng 8–9 tuổi, tôi bắt đầu bị đau đầu thường xuyên. Tình trạng này kéo dài đến năm 33 tuổi, trong nhiều năm tôi phải sử dụng thuốc để kiểm soát những cơn đau.</p>
<p>Đến khoảng 15–16 tuổi, tôi tiếp tục gặp vấn đề về dạ dày kéo dài. Khoảng 16–17 tuổi, những triệu chứng viêm họng, amidan thường xuyên xuất hiện. Đến khoảng 19–20 tuổi, tôi lại phải đối mặt với tình trạng viêm xoang, đa xoang kéo dài.</p>
<p>Khi trưởng thành hơn, những vấn đề sức khỏe khác tiếp tục xuất hiện. Khoảng 24–25 tuổi, tôi được chẩn đoán thiểu năng tuần hoàn não. Đến khoảng 27–28 tuổi, tôi thường xuyên đau vai cổ gáy, đau lưng và gặp những vấn đề liên quan đến thoái hóa.</p>
<p>Có những bệnh đã được chẩn đoán y khoa, cũng có những triệu chứng kéo dài theo trải nghiệm của bản thân. Nhưng dù ở dạng nào, chúng đều khiến cuộc sống của tôi trở nên nặng nề.</p>
{cc_anh('tinh-lang', 720, 1000, 1500, 'Nguyễn Quý Nhơn mặc áo tràng nâu ngồi lặng trong phòng tối, bên bình sen hồng và ngọn nến', 'Có những lúc cơ thể buộc mình dừng lại.', 'cc-anh--doc')}
<p>Tôi thường xuyên phải xin nghỉ làm để đi khám ở nhiều nơi. Có những thời điểm, vừa đi làm vừa lo chữa bệnh. Tiền bạc tích lũy được phần lớn dành cho thuốc men và khám chữa bệnh.</p>
<p>Thuốc có thể giúp tôi giảm đau, cải thiện triệu chứng trong một khoảng thời gian, nhưng rồi những vấn đề sức khỏe lại tiếp tục quay trở lại. Cứ hết vấn đề này đến vấn đề khác, cơ thể mệt mỏi, tinh thần bất an, còn bản thân thì ngày càng nản lòng.</p>
<p>Có những lúc nằm trên giường, tôi chỉ biết lo lắng và tự hỏi không biết bao giờ mình mới thực sự khỏe mạnh.</p>
<p>Công việc vốn đã có nhiều áp lực, cộng thêm những cơn đau kéo dài khiến cuộc sống càng trở nên khó khăn.</p>
<p>Tôi từng tự hỏi:</p>
<p class="cc-tu-hoi">Người thường xuyên đau bệnh, kiếm tiền rồi lại dành phần lớn số tiền ấy để mua thuốc và đi khám bệnh. Vậy rốt cuộc mình đi làm để làm gì? Liệu có một con đường nào khác giúp mình hiểu cơ thể và chủ động chăm sóc sức khỏe tốt hơn không?</p>
<p>Đó không phải là suy nghĩ phủ nhận y học hay thuốc men. Đó là câu hỏi của một người đã quá mệt mỏi với tình trạng sức khỏe của mình và mong muốn tìm hiểu sâu hơn về nguyên nhân, lối sống cũng như những khả năng chăm sóc sức khỏe khác.</p>
<p>Khoảng năm 33 tuổi, tôi bắt đầu có một sự chuyển biến lớn. Đó vừa là dấu mốc nhận thức của tôi về sức khỏe và cuộc sống, vừa là giai đoạn sức khỏe có những thay đổi rõ rệt theo trải nghiệm cá nhân.</p>
<p>Từ đây, một hành trình mới bắt đầu.</p>'''),
    ('ky-su', '02', 'Từ nghề kỹ sư đến con đường chăm sóc sức khỏe', '''
<p>Trước khi bước vào lĩnh vực chăm sóc sức khỏe, tôi từng học chuyên ngành Điện công nghiệp tại Trường Đại học Sư phạm Kỹ thuật TP. Hồ Chí Minh.</p>
<p>Sau khi tốt nghiệp, tôi làm kỹ sư dự án, kỹ sư bảo trì công nghiệp và từng đảm nhiệm vị trí Phó phòng Kỹ thuật tại một công ty FDI ở khu vực Đà Nẵng – Quảng Ngãi.</p>
<p>Đó là một con đường nghề nghiệp tương đối rõ ràng, có công việc, có thu nhập và có những cơ hội phát triển.</p>
<p>Nhưng những áp lực công việc, cuộc sống và đặc biệt là những vấn đề sức khỏe kéo dài khiến tôi bắt đầu suy nghĩ nghiêm túc về hướng đi của mình.</p>
<p>Tôi nhận ra rằng mình cần dành nhiều thời gian hơn để tìm hiểu cơ thể, nghiên cứu những phương pháp chăm sóc sức khỏe và tự thực hành những điều phù hợp.</p>
<p>Năm 2019, tôi quyết định chuyển hướng nghề nghiệp. Từ công việc toàn thời gian, tôi chuyển sang làm bán thời gian để có thêm thời gian học hỏi, nghiên cứu và thực hành chăm sóc sức khỏe tự nhiên.</p>
<p>Tôi bắt đầu tìm hiểu nhiều lĩnh vực khác nhau như <a href="y-dao/y-thuat.html">Y học cổ truyền</a>, vận động trị liệu, Yoga, dưỡng sinh, dinh dưỡng, hơi thở, thiền và những phương pháp chăm sóc sức khỏe có nguồn gốc từ truyền thống lẫn hiện đại.</p>
<p>Càng học, tôi càng nhận ra cơ thể con người không đơn giản chỉ là một tập hợp các cơ quan riêng biệt.</p>
<p>Sức khỏe chịu ảnh hưởng từ nhiều yếu tố: thể chất, tinh thần, dinh dưỡng, vận động, giấc ngủ, môi trường sống và những thói quen được hình thành qua nhiều năm.</p>
<p>Một vấn đề sức khỏe đôi khi không thể được nhìn nhận đầy đủ nếu chỉ quan tâm đến triệu chứng trước mắt.</p>
<p>Tôi bắt đầu hiểu rằng muốn chăm sóc một con người, cần nhìn nhận họ một cách toàn diện hơn.</p>
<p>Và cũng từ đó, việc học tập không còn đơn thuần là tìm một phương pháp giúp giảm đau hay cải thiện triệu chứng. Tôi muốn hiểu sâu hơn về cơ thể, về cơ chế vận hành của sức khỏe và về cách con người có thể chủ động chăm sóc chính mình.</p>'''),
    ('gioi-han', '03', 'Những giới hạn trong hành trình chăm sóc – bài học về sự khiêm tốn', f'''
<p>Những ngày đầu học hỏi và thực hành, mọi thứ không dễ dàng như tôi từng nghĩ.</p>
<p>Tôi mong muốn sức khỏe của mình cải thiện nhanh chóng, nhưng thực tế lại cần nhiều thời gian và sự kiên trì. Có những lúc cơ thể mệt mỏi, những triệu chứng chưa cải thiện như mong muốn, tôi không tránh khỏi cảm giác nản lòng.</p>
<p>Tôi từng so sánh tốc độ giảm đau của những phương pháp mình đang tìm hiểu với tác dụng của thuốc Tây. Có những lúc tôi hoài nghi về lựa chọn của bản thân.</p>
<p>Nhưng nhớ lại những tháng năm đã sống trong đau bệnh, tôi tiếp tục học, tiếp tục tìm hiểu và điều chỉnh cách chăm sóc mình.</p>
<p>Dần dần, tôi có những trải nghiệm tích cực hơn. Điều đó giúp tôi có thêm động lực, nhưng đồng thời cũng dạy tôi một điều: mỗi cơ thể là một cá thể khác nhau, không có một phương pháp nào phù hợp với tất cả mọi người.</p>
<p>Một trải nghiệm khác khiến tôi suy nghĩ rất nhiều là khi con còn nhỏ, khoảng 1–2 tuổi, bị sốt và cảm.</p>
<p>Là một người cha, tôi lo lắng. Là người đang học về chăm sóc sức khỏe, tôi cũng tự hỏi liệu những kiến thức mình có đã đủ để chăm sóc con hay chưa.</p>
<p>Tôi tìm hiểu thêm tài liệu y khoa, học hỏi từ nhiều nguồn chuyên môn, cố gắng hiểu tình trạng của con, theo dõi diễn biến và tìm hiểu những phương pháp đánh giá phù hợp, trong đó có cả việc sàng lọc và xét nghiệm khi cần thiết.</p>
<p>Trải nghiệm ấy giúp tôi nhận thức rõ hơn về trách nhiệm của người chăm sóc: tình thương thôi chưa đủ, cần có kiến thức, sự thận trọng và khả năng nhận biết giới hạn chuyên môn.</p>
<p>Trẻ nhỏ, đặc biệt khi sốt hoặc có dấu hiệu bất thường, cần được đánh giá y tế đúng lúc. Không thể lấy một trải nghiệm cá nhân để khẳng định rằng chỉ cần chăm sóc tự nhiên là có thể xử lý mọi tình trạng bệnh.</p>
{cc_anh('lop-thuc-hanh', 1000, 1400, 933, 'Nguyễn Quý Nhơn áo trắng hướng dẫn học viên thực hành xoa bóp lưng trên thảm tập', 'Trong lớp thực hành xoa bóp: học kỹ thuật, và học cả sự thận trọng.')}
<p>Trong quá trình thực hành, tôi cũng gặp nhiều người có hoàn cảnh khó khăn, sức khỏe yếu, mang trong mình nhiều vấn đề kéo dài. Tôi luôn mong muốn họ sớm khỏe mạnh, nhưng không phải ai cũng có đủ niềm tin, thời gian hoặc sự kiên trì để duy trì những thay đổi cần thiết.</p>
<p>Có những người bắt đầu rất quyết tâm nhưng sau đó bỏ dở. Có người mong muốn kết quả nhanh chóng nhưng chưa sẵn sàng thay đổi thói quen sống. Cũng có những trường hợp tình trạng sức khỏe vượt quá khả năng hỗ trợ của một phương pháp chăm sóc bổ trợ.</p>
<p>Tôi từng buồn và trăn trở vì không thể giúp tất cả mọi người đạt được kết quả như mình mong muốn.</p>
<p>Nhưng theo thời gian, tôi hiểu ra một điều:</p>
<p class="cc-nhan">Người chăm sóc không thể sống thay, thực hành thay hay quyết định thay cho người được chăm sóc.</p>
<p>Mỗi người đều có hoàn cảnh, nhận thức, thể trạng và khả năng thay đổi khác nhau.</p>
<p>Có người cần được hỗ trợ chuyên môn. Có người cần được lắng nghe và chia sẻ. Có người cần được hướng dẫn cách tự chăm sóc. Và cũng có người cần được giới thiệu đến cơ sở y tế hoặc chuyên gia phù hợp hơn.</p>
<p>Tôi không còn cố chấp rằng ai đến với mình cũng phải đi hết một hành trình trị liệu.</p>
<p>Người đến là một nhân duyên, nhưng không phải nhân duyên nào cũng cần dẫn đến một quá trình đồng hành dài lâu.</p>
<p>Đôi khi, điều người ta cần chỉ là một lời giải thích đúng, một sự lắng nghe chân thành hay một hướng đi phù hợp.</p>
<p>Tôi dần hiểu rằng:</p>
{cc_trich('Làm nghề chăm sóc không chỉ là học cách giúp người khác, mà còn là học cách hiểu giới hạn của chính mình.')}
<p>Không chấp vào một phương pháp. Không xem bản thân là người có thể giải quyết mọi vấn đề sức khỏe. Không lấy mong muốn giúp người làm lý do để vượt quá năng lực và trách nhiệm chuyên môn.</p>
<p>Đó là bài học tôi luôn muốn nhắc mình trên con đường hành nghề.</p>'''),
    ('kim-chi-nam', '04', 'Một niềm tin làm kim chỉ nam: Bác sĩ tốt nhất trước hết là chính mình', f'''
<p>Tôi muốn nhấn mạnh rằng câu chuyện của tôi là một câu chuyện thật, được hình thành từ trải nghiệm cá nhân, quá trình học hỏi và những chiêm nghiệm của chính mình.</p>
<p><strong>Đây không phải là một phương pháp chữa bệnh. Cũng không phải là công thức để bất kỳ ai áp dụng và mong đợi sẽ có kết quả giống tôi.</strong></p>
<p>Nhưng hành trình ấy đã giúp tôi hình thành một niềm tin, một kim chỉ nam cho con đường chăm sóc sức khỏe mà tôi đang theo đuổi:</p>
{cc_trich('Bác sĩ tốt nhất, trước hết, là chính mình.')}
<p>Cơ thể con người là một hệ thống sống vô cùng kỳ diệu. Sự phức tạp và khả năng thích nghi của nó vượt xa những cỗ máy do con người tạo ra.</p>
<p>Trong mỗi cơ thể đều tồn tại những cơ chế tự điều hòa, bảo vệ, sửa chữa và phục hồi. Cơ thể không ngừng điều chỉnh để thích nghi với môi trường và duy trì sự sống.</p>
<p>Thế nhưng, chúng ta thường có thói quen tìm kiếm sự cứu chữa từ bên ngoài mà đôi khi quên mất việc tìm hiểu, lắng nghe và chăm sóc chính cơ thể mình.</p>
<p>Chúng ta chưa thực sự hiểu những nguyên tắc vận hành của cơ thể. Chưa biết cách nhận diện những tín hiệu mà cơ thể gửi đến. Chưa biết nuôi dưỡng sức khỏe bằng những thói quen phù hợp. Và đôi khi, chúng ta cũng chưa đủ niềm tin để chủ động thay đổi chính mình.</p>
<p>Tôi gọi đó là hành trình học cách hiểu và đánh thức khả năng tự chăm sóc của mỗi người.</p>
<p>Tôi tin rằng sức khỏe không chỉ là việc tìm cách xử lý khi cơ thể đã xuất hiện bệnh tật, mà còn là quá trình chủ động nuôi dưỡng thân thể, điều hòa tinh thần và xây dựng một lối sống lành mạnh mỗi ngày.</p>
<p>Tuy nhiên, tin vào khả năng phục hồi tự nhiên không có nghĩa là phủ nhận vai trò của y học hiện đại, thuốc men hay sự can thiệp của bác sĩ.</p>
<p class="cc-nhan">Tự hiểu cơ thể không đồng nghĩa với tự chẩn đoán. Tự chăm sóc không đồng nghĩa với tự điều trị mọi bệnh. Biết chủ động với sức khỏe cũng bao gồm cả việc biết khi nào cần tìm đến sự hỗ trợ chuyên môn.</p>
<p>Tôi không mong muốn con người lệ thuộc vào một phương pháp, một người trị liệu hay một lời hứa chữa lành nào đó.</p>
<p>Điều tôi mong muốn là mỗi người có thể hiểu mình hơn, biết chăm sóc bản thân và có trách nhiệm hơn với sức khỏe của chính mình.</p>
<p>Bởi người đồng hành tốt nhất với sức khỏe của chúng ta, trước hết phải là chính chúng ta.</p>'''),
    ('quy-y', '05', 'Nhân duyên quy y – pháp danh Đức Nghiêm Trí và hành trình tìm về bên trong', f'''
<p>Không chỉ sức khỏe thể chất, những biến động trong cuộc sống cũng khiến tôi có nhiều thời gian suy ngẫm về chính mình.</p>
<p>Sau những khó khăn, những tháng năm đau bệnh và những câu hỏi chưa có lời giải, tôi bắt đầu tìm hiểu sâu hơn về Phật pháp.</p>
<p>Tôi suy ngẫm về nhân quả, vô thường, về những điều đến và đi trong cuộc đời. Tôi tự nhìn lại những gì mình đã trải qua và xem đó như những cơ hội để học hỏi, sửa mình và trưởng thành.</p>
<p>Tôi hiểu rằng nhân quả là một vấn đề sâu sắc, không thể đơn giản dùng để quy kết bệnh tật hay nghịch cảnh của một người là do họ đã làm điều gì sai trong quá khứ.</p>
<p>Với riêng tôi, việc chiêm nghiệm về nhân quả giúp bản thân sống có trách nhiệm hơn với từng suy nghĩ, lời nói và hành động của mình.</p>
<p>Năm 2025, tôi có duyên quy y Tam Bảo tại chùa Hưng Long, dưới sự hướng dẫn của Thầy Thích Nhuận Hiếu.</p>
<p>Đó là một dấu mốc có ý nghĩa trong hành trình tìm về sự bình an bên trong.</p>
<p>Tôi nhìn nhận Đức Phật là bậc giác ngộ, người chỉ ra con đường để mỗi người tự quan sát, nhận diện và chuyển hóa khổ đau nơi chính mình.</p>
<p>Tôi không xem việc tu tập là tìm kiếm một phép màu để cuộc sống không còn khó khăn, mà là học cách nhìn sâu vào bản chất của cuộc sống, hiểu về vô thường và nuôi dưỡng sự an nhiên trước những biến động.</p>
{cc_anh('nguyen-nguyen', 720, 1000, 1500, 'Nguyễn Quý Nhơn mặc áo tràng nâu ngồi thiền chắp tay, bên bình sen hồng và khói trầm', 'Đức Nghiêm Trí: ba chữ nhắc mình soi lại chính mình.', 'cc-anh--doc cc-anh--phai')}
<p>Pháp danh tôi được nhận là Đức Nghiêm Trí.</p>
<p>Với tôi, ba chữ ấy mang một ý nghĩa rất riêng:</p>
<ul class="cc-ba-chu">
  <li><b>Đức</b> là gốc con người, là nền tảng đạo đức cần được nuôi dưỡng trong mỗi suy nghĩ và hành động.</li>
  <li><b>Nghiêm</b> là kỷ luật, thanh tịnh; là sự nghiêm túc trong tu dưỡng và giữ gìn chính mình.</li>
  <li><b>Trí</b> là trí tuệ, là ánh sáng giúp con người nhìn nhận sự việc sáng rõ hơn, không bị cuốn theo vô minh và những định kiến của bản thân.</li>
</ul>
<p>Tôi cảm nhận pháp danh ấy như một ngọn <a href="tinh-thuc/den-minh-tam.html">đèn Minh Tâm</a>, nhắc mình luôn biết soi sáng lại chính mình trước khi muốn soi sáng hay dẫn dắt người khác.</p>
<p>Tôi hiểu rằng học hỏi có thể giúp mình tích lũy kiến thức, nhưng tu dưỡng mới giúp mình biết sử dụng kiến thức ấy như thế nào cho đúng.</p>
<p>Có chuyên môn mà thiếu lòng nhân thì dễ trở nên lạnh lùng. Có lòng tốt mà thiếu hiểu biết thì đôi khi lại vô tình gây ra những điều không mong muốn.</p>
<p>Vì vậy, tôi mong muốn tiếp tục học tập, rèn luyện cả thân và tâm, lấy sự khiêm cung làm nền tảng, lấy trí tuệ làm phương hướng và lấy lòng nhân làm động lực để phụng sự.</p>
<p>Tôi cũng dần nhận ra rằng chăm sóc sức khỏe không đơn thuần là cố gắng sống thật lâu hay tìm mọi cách để thân thể không mắc bệnh.</p>
<p>Thân thể có sinh có diệt, cuộc sống luôn vận hành trong quy luật vô thường. Điều quan trọng là biết trân trọng thân thể khi còn có thể chăm sóc, hiểu rõ những giới hạn của nó và không quên nuôi dưỡng đời sống tinh thần.</p>
<p>Sức khỏe thể chất là điều quý giá, nhưng sự an nhiên, trí tuệ và khả năng sống tỉnh thức cũng là những giá trị không thể thiếu trên hành trình làm người.</p>'''),
    ('gui-nguoi-hoc-nghe', '06', 'Điều tôi muốn gửi gắm đến những người đang học nghề chăm sóc sức khỏe', f'''
<p>Sau những năm tháng học tập, thực hành và đồng hành cùng nhiều người, có một điều tôi luôn muốn nhắn nhủ đến những ai đang lựa chọn con đường chăm sóc sức khỏe:</p>
<p class="cc-nhan">Hãy học cho vững chuyên môn, giữ cho sáng cái tâm và luôn nhớ rằng người trước mặt mình không phải là một căn bệnh, mà là một con người cần được thấu hiểu và tôn trọng.</p>
<p>Người làm nghề chăm sóc sức khỏe không chỉ cần biết kỹ thuật, mà còn cần hiểu rõ lợi ích, giới hạn và nguy cơ của những phương pháp mình sử dụng.</p>
<p>Không phải cứ có lòng tốt là có thể giúp được người khác. Không phải cứ có kiến thức là có thể hiểu hết một con người.</p>
<p>Cần biết lắng nghe trước khi đưa ra lời khuyên. Biết đánh giá trước khi thực hành. Biết nhận ra giới hạn trước khi can thiệp. Và quan trọng hơn, phải biết khi nào cần giới thiệu người được chăm sóc đến bác sĩ hoặc cơ sở y tế phù hợp.</p>
{cc_trich('Đừng để lòng tốt thay thế kiến thức. Cũng đừng để kiến thức làm mất đi lòng nhân.')}
<p>Tôi mong những người đang học nghề không chỉ học để có một kỹ năng kiếm sống, mà còn học để trở thành người có trách nhiệm với sức khỏe, niềm tin và sự an toàn của người khác.</p>
<p>Hãy giúp người được chăm sóc hiểu cơ thể họ hơn, biết tự chăm sóc tốt hơn và từng bước làm chủ những lựa chọn liên quan đến sức khỏe của mình.</p>
<p>Đừng tạo ra sự lệ thuộc. Đừng hứa hẹn những điều vượt quá khả năng. Và đừng bao giờ quên rằng phía sau mỗi người tìm đến mình là một cuộc đời, một hoàn cảnh và một câu chuyện rất riêng.</p>
<p class="cc-lien-ket">Đọc thêm: <a href="y-dao/y-duc.html#muoi-nguyen-tac">Mười nguyên tắc Nhân Y Đạo →</a></p>'''),
    ('con-duong-phia-truoc', '07', 'Con đường phía trước – Hiểu mình, biết chăm sóc, sống tỉnh thức', f'''
<p>Nhìn lại chặng đường đã qua, tôi không cho rằng mình đã đi đến đích hay đã hiểu hết những điều kỳ diệu của cơ thể và cuộc sống.</p>
<p>Tôi vẫn đang học. Vẫn đang thực hành. Vẫn còn nhiều điều cần nghiên cứu, điều chỉnh và hoàn thiện.</p>
<p>Từ một người từng đau bệnh, từng loay hoay đi tìm sức khỏe, tôi có duyên bước vào con đường chăm sóc sức khỏe cho bản thân và đồng hành cùng những người hữu duyên.</p>
<p>Từ một người kỹ sư quen với những nguyên lý vận hành của máy móc, tôi có cơ hội tìm hiểu một hệ thống sống phức tạp và kỳ diệu hơn rất nhiều: cơ thể con người.</p>
<p>Từ những trải nghiệm cá nhân, tôi học được sự khiêm tốn trước bệnh tật, sự thận trọng trước chuyên môn và lòng biết ơn đối với những người đã đồng hành cùng mình.</p>
<p>Ngày hôm nay, tôi chọn tiếp tục con đường ấy với một tâm nguyện giản dị:</p>
<p class="cc-nhan">Chia sẻ những kiến thức và kinh nghiệm chăm sóc sức khỏe có trách nhiệm. Giúp mọi người hiểu cơ thể, biết lắng nghe bản thân, chủ động chăm sóc sức khỏe và biết tìm kiếm sự hỗ trợ y tế phù hợp khi cần thiết.</p>
<p>Tôi mong muốn xây dựng một cộng đồng nơi mọi người không chỉ học cách chăm sóc thân thể, mà còn biết nuôi dưỡng tâm trí, rèn luyện trí tuệ và sống có trách nhiệm với chính mình, gia đình và xã hội.</p>
<p>Tôi gọi đó là hành trình <a href="tinh-thuc/triet-ly.html">Sức khỏe Tỉnh thức Việt</a>.</p>
<p>Và sâu xa hơn, đó cũng là tinh thần mà tôi muốn gửi gắm qua triết lý <a href="nyd-gt.html">Nhân Y Đạo</a>:</p>
<ul class="cc-ba-chu">
  <li>Lấy <b>Nhân</b> làm gốc – biết thấu hiểu và tôn trọng con người.</li>
  <li>Lấy <b>Y</b> làm phương tiện – không ngừng học hỏi và thực hành chuyên môn có trách nhiệm.</li>
  <li>Lấy <b>Đạo</b> làm đường hành – tu dưỡng bản thân, giữ gìn y đức và sống có trí tuệ.</li>
</ul>
<p>Tôi không mong mọi người phải tin vào những gì tôi nói. Tôi mong mỗi người biết tìm hiểu, suy xét, thực hành phù hợp và tự nhận ra điều gì thực sự có ích cho mình.</p>
<p>Bởi hành trình tỉnh thức không phải là đi tìm một người có thể sống thay mình, chữa lành thay mình hay quyết định thay mình.</p>
<p>Đó là hành trình mỗi người tự quay về hiểu chính mình, biết chăm sóc chính mình và từng bước sống có ý thức hơn.</p>
{cc_anh('nguyen-cau', 1000, 1400, 932, 'Nguyễn Quý Nhơn mặc áo trắng, đeo tràng hạt, bên bình hoa ly trắng', 'Tôi vẫn đang đi trên con đường ấy.')}
<p>Tôi vẫn đang đi trên con đường ấy.</p>
<p>Với lòng biết ơn những người đã đến, những người đã đồng hành và cả những trải nghiệm đã giúp tôi trưởng thành.</p>
<p>Nếu có thể dùng những điều mình đã học hỏi và trải nghiệm để giúp thêm một người biết chăm sóc sức khỏe tốt hơn, hiểu cuộc sống sâu sắc hơn và sống an nhiên hơn, với tôi, đó đã là một điều đáng quý.</p>'''),
]

# Liên kết cuối trang: chỉ tới những trang đã có thật trên web.
CC_DI_TIEP = [('chung-nhan.html', 'Bằng cấp và chứng nhận', 'Học tập, chứng chỉ và giấy phép hành nghề.'),  # Cấu trúc V2: trang con của Người khởi xướng
              ('tinh-thuc/loi-cam-ket.html', 'Lời cam kết', 'Những nguyên tắc khi chia sẻ và chăm sóc.'),
              ('tinh-thuc/triet-ly.html', 'Sức khỏe Tỉnh thức Việt', 'Ba lời nhắc và bốn trụ cột chăm sóc chính mình.'),
              ('nyd-gt.html', 'Nhân Y Đạo', 'Lấy nhân làm gốc, lấy y làm phương tiện, lấy đạo làm đường hành.'),
              ('thuc-hanh.html', 'Học viện', 'Đào tạo, workshop, đạo tràng và học trực tuyến.'),
              ('dong-hanh.html', 'Chia sẻ cộng đồng', 'Thông báo và nhật ký hoạt động của học viên.')]

CC_MO_TA = 'Hành trình thật của Nguyễn Quý Nhơn (Đức Nghiêm Trí): từ người kỹ sư nhiều năm đau bệnh đến Y học cổ truyền, Yoga trị liệu và chăm sóc sức khỏe tỉnh thức.'
CC_TIEU_DE = 'Hành trình của tôi · Nguyễn Quý Nhơn (Đức Nghiêm Trí)'
CC_NGAY = '2026-12-04'


def cc_schema():
    url = f'{WEB}/{DUONG[CC_TEN]}'
    nguoi = {'@type': 'Person', '@id': f'{WEB}/#nguyen-quy-nhon', 'name': 'Nguyễn Quý Nhơn', 'alternateName': 'Đức Nghiêm Trí',
             'jobTitle': 'Y sĩ Y học cổ truyền', 'url': url,
             'telephone': '+84915472315', 'email': 'ducnghiemtri@gmail.com',
             'address': {'@type': 'PostalAddress', 'streetAddress': '5/5/3 Lê Lợi, P. Cẩm Thành', 'addressLocality': 'Quảng Ngãi', 'addressCountry': 'VN'},
             'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Trường Đại học Sư phạm Kỹ thuật TP. Hồ Chí Minh'},
             'knowsAbout': ['Y học cổ truyền', 'Yoga trị liệu', 'Naturopathy', 'Dưỡng sinh', 'Thiền', 'Chăm sóc sức khỏe chủ động'],
             'hasCredential': {'@type': 'EducationalOccupationalCredential', 'name': f'Giấy phép hành nghề Y học cổ truyền số {GPHN}', 'credentialCategory': 'license'}}
    du_lieu = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'ProfilePage', '@id': url + '#trang', 'url': url, 'name': CC_TIEU_DE, 'headline': 'Con đường tỉnh thức của tôi',
         'description': CC_MO_TA, 'inLanguage': 'vi', 'dateCreated': CC_NGAY, 'datePublished': CC_NGAY, 'dateModified': CC_NGAY,
         'image': f'{WEB}/assets/img/chan-dung.jpg', 'author': {'@id': nguoi['@id']}, 'mainEntity': nguoi,
         'isPartOf': {'@type': 'WebSite', 'name': 'Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt', 'url': WEB + '/'}}]}
    return '<script type="application/ld+json">' + json.dumps(du_lieu, ensure_ascii=False) + '</script>'


cau_chuyen = f'''
<section class="cc-dau" aria-labelledby="h1-trang">
  <div class="khung cc-dau__luoi cc-dau__luoi--mot">
    <div class="cc-dau__chu">
      <p class="so-muc"><b>·</b><i></i>Hành trình của tôi</p>
      <h1 id="h1-trang">Con đường<br><em>tỉnh thức</em> của tôi</h1>
      <p class="cc-dau__phu">Từ một kỹ sư đau bệnh đến người chăm sóc sức khỏe</p>
      <p class="cc-tac-gia"><b>Nguyễn Quý Nhơn</b> · pháp danh Đức Nghiêm Trí<br><span>Y sĩ Y học cổ truyền · Giấy phép hành nghề số {GPHN}</span></p>
    </div>
  </div>
</section>

<article class="muc cc-bai" id="cau-chuyen">
  <div class="khung">
    <div class="cc-doc cc-doc--gon">
      <p class="gia__dan" style="text-align:center">Bấm vào từng chặng để đọc.</p>
      <details class="mo-them ch7"><summary>{hinh('noi-chuyen', 72)}<span><b>Lời mở</b><small>Bắt đầu từ khó khăn</small></span></summary><div>
        <p>Có những hành trình không bắt đầu bằng một ước mơ lớn lao, mà bắt đầu từ chính những khó khăn trong cuộc sống.</p>
        <p>Với tôi, hành trình đến với Y học cổ truyền, Yoga trị liệu, chăm sóc sức khỏe tự nhiên và con đường tỉnh thức cũng bắt đầu như thế.</p>
        <p>Tôi từng là một người thường xuyên đau bệnh. Tôi từng đi tìm sức khỏe ở nhiều nơi, từng hy vọng vào những phương pháp điều trị khác nhau và từng có những lúc cảm thấy bất lực trước chính cơ thể mình.</p>
        <p>Nhưng cũng từ những tháng năm ấy, tôi bắt đầu đặt ra những câu hỏi sâu sắc hơn về sức khỏe, về cuộc sống và về trách nhiệm của mỗi người đối với chính bản thân mình.</p>
        <p>Đến hôm nay, nhìn lại hành trình đã qua, tôi hiểu rằng điều quý giá nhất mình nhận được không chỉ là những kiến thức hay phương pháp chăm sóc sức khỏe, mà còn là sự thay đổi trong nhận thức, cách sống và cách nhìn về con người.</p></div></details>
      {''.join(f"""<details class="mo-them ch7" id="{i}"><summary>{hinh(CC_HINH[i][0], 72)}<span><b>{CC_HINH[i][1]}</b><small>{CC_HINH[i][2]}</small></span></summary><div>
        <h2>{t}</h2>{nd}</div></details>""" for i, s, t, nd in CC_PHAN)}
      <footer class="cc-ky">
        {cc_trich('Hiểu mình · Biết chăm sóc · Sống tỉnh thức.')}
        <p class="cc-ky__ten"><b>Đức Nghiêm Trí – Nguyễn Quý Nhơn</b><span>Người sáng lập Đức Nghiêm Trí – Sức khỏe Tỉnh thức Việt</span></p>
      </footer>
      {nut_tuong_tac('Câu chuyện có chạm đến bạn?')}
      <aside class="cc-luu-y" aria-label="Lưu ý về nội dung">
        <p><b>Về câu chuyện này.</b> Đây là trải nghiệm cá nhân của người viết, không phải phương pháp chữa bệnh hay lời khuyên điều trị. Khi có vấn đề sức khỏe, xin hãy thăm khám tại cơ sở y tế. Trang đăng ngày <time datetime="{CC_NGAY}">04/12/2026</time>.</p>
      </aside>
    </div>
  </div>
</article>

<section class="muc dai-phu cc-tiep" aria-labelledby="cc-tiep-td"><div class="khung">
  <p class="so-muc"><b>·</b><i></i>Đi tiếp</p>
  <h2 id="cc-tiep-td" class="chu-vua">Tìm hiểu thêm</h2>
  <ul class="cc-tiep__ds">{''.join(f'<li><a href="{h}"><b>{t} →</b><span>{m}</span></a></li>' for h, t, m in CC_DI_TIEP)}</ul>
</div></section>
{cc_schema()}
'''


# ================= GIẢI MÃ ĐỨC NGHIÊM TRÍ (Thầy gửi 06/12/2026, nguyên văn) =================
GM_TEN = 'giai-ma.html'  # địa chỉ thật /khong-gian/giai-ma-duc-nghiem-tri/
GM_DAN = ['Đức Nghiêm Trí là pháp danh của Thầy Nhơn, đồng thời là tên gọi đại diện cho con đường phụng sự sức khỏe tỉnh thức Việt.',
          'Ba chữ Đức – Nghiêm – Trí không được đặt ra để tôn vinh một cá nhân hay tạo nên một danh xưng cao quý. Đó là ba giá trị mà người mang tên ấy tự nhắc mình cần học hỏi, tu dưỡng và thực hành mỗi ngày.']
GM_BA = [
    ('duc', 'Đức', 'Gốc của con người', 'tim', [
        'Đức là nền tảng của cách sống và cách đối đãi với người khác.',
        'Đức thể hiện qua lòng nhân ái, sự chân thành, biết tôn trọng sự sống, biết lắng nghe và không lợi dụng sự khó khăn của người khác.',
        'Trong chăm sóc sức khỏe, lòng nhân không chỉ nằm ở mong muốn giúp đỡ mà còn ở cách tôn trọng người được chăm sóc, tôn trọng giới hạn chuyên môn và không đưa ra những lời hứa vượt quá khả năng.']),
    ('nghiem', 'Nghiêm', 'Kỷ luật và sự thanh tịnh', 'sen', [
        'Nghiêm là biết giữ mình, giữ nguyên tắc và rèn luyện sự kỷ luật trong đời sống.',
        'Nghiêm không đồng nghĩa với khắt khe, phán xét hay ép buộc người khác. Đó là khả năng tự quan sát, tự điều chỉnh và kiên trì với những điều đúng đắn.',
        'Trong thực hành sức khỏe, Nghiêm thể hiện qua việc học tập nghiêm túc, làm đúng quy trình, giữ vệ sinh, tôn trọng an toàn và không tùy tiện vượt quá năng lực.']),
    ('tri', 'Trí', 'Ánh sáng của sự hiểu biết', 'den', [
        'Trí là khả năng học hỏi, quan sát, suy xét và phân biệt.',
        'Trí không phải là biết thật nhiều hay nói những điều cao siêu. Trí thể hiện ở việc hiểu đúng bản chất, biết điều gì mình đã biết, điều gì chưa biết và khi nào cần tìm đến sự hỗ trợ của người có chuyên môn.',
        'Trong chăm sóc sức khỏe, trí tuệ giúp ta biết kết hợp kiến thức truyền thống với hiểu biết khoa học, phân biệt kinh nghiệm với bằng chứng và lựa chọn phương pháp phù hợp.']),
]
GM_THIEU = ['Có Đức mà thiếu Trí, lòng tốt đôi khi có thể dẫn đến giúp đỡ sai cách.',
            'Có Trí mà thiếu Đức, kiến thức có thể trở thành công cụ để phô trương hoặc áp đặt.',
            'Có Đức và Trí mà thiếu Nghiêm, những điều tốt đẹp khó duy trì thành hành động bền vững.']
GM_HANH = [('Với Đức', 'Làm một việc tử tế mà không mong cầu được ghi nhận.', 'tim'),
           ('Với Nghiêm', 'Giữ một nguyên tắc tốt mà mình đã lựa chọn.', 'sen'),
           ('Với Trí', 'Dành thời gian học hỏi, suy xét và nhìn lại một điều mình từng hiểu chưa đúng.', 'den')]
GM_HOI = ['Tôi đã đối xử với người khác bằng lòng nhân và sự tôn trọng chưa?',
          'Tôi có đủ kỷ luật để thực hành những điều mình cho là đúng không?',
          'Tôi có dám thừa nhận điều mình chưa biết không?']

giai_ma = f"""
{chuong_dau('·', 'Không gian', 'Đức Nghiêm Trí', 'Pháp danh · tên gọi · con đường', 'Đức là gốc con người – Nghiêm là kỷ luật thanh tịnh – Trí là trí tuệ')}
<nav class="tt-nav" aria-label="Các phần của bài"><div class="khung">{''.join(f'<a href="#{m}"><span>0{i}</span>{t}</a>' for i, (m, t, *_) in enumerate(GM_BA, 1))}<a href="#thuc-hanh"><span>04</span>Thực hành</a><a href="#tu-van"><span>05</span>Tự vấn</a></div></nav>
<section class="muc" id="loi-dan" style="padding-top:clamp(30px,4vw,60px)"><div class="khung tt-doc hien-dan">
  <p class="so-muc"><b>·</b><i></i>Lời dẫn</p>
  <p class="mo">{GM_DAN[0]}</p>{doc_them(f'<p>{GM_DAN[1]}</p>', 'Đọc tiếp')}
  <div class="gm-ba">{''.join(f'<a href="#{m}">{bt(b, "bt gm-ba__bt")}<b>{t}</b><small>{c}</small></a>' for m, t, c, b, _ in GM_BA)}</div>
</div></section>
""" + ''.join(f"""<section class="muc{' dai-phu' if i % 2 else ''} gm-chu" id="{m}"><div class="khung tt-doc">
  <header class="gm-chu__dau hien-dan">{bt(b, 'bt gm-chu__bt')}<p class="so-muc"><b>0{i + 1}</b><i></i>{t}</p><h2 class="chu-vua">{t.upper()} <span>– {c}</span></h2></header>
  <div class="hien-dan"><p class="tom-chot" style="text-align:left;margin-left:0">{ds[0]}</p>{doc_them(''.join(f'<p>{p}</p>' for p in ds[1:]), 'Đọc tiếp')}</div>
</div></section>
""" for i, (m, t, c, b, ds) in enumerate(GM_BA)) + f"""<section class="muc" id="ba-gia-tri"><div class="khung tt-doc">
  {tieu_muc('·', 'Ba giá trị', 'Ba giá trị – Một con đường thực hành', lop='chu-vua', sen=False)}
  {venn3('Song hành', [(t, c, '') for m, t, c, b, _ in GM_BA], 'Đức · Nghiêm · Trí')}
  <ul class="gm-thieu hien-dan">{''.join(f'<li>{x}</li>' for x in GM_THIEU)}</ul>
  <p class="gm-nhan hien-dan">Đức, Nghiêm và Trí cần được nuôi dưỡng song hành.</p>
</div></section>
<section class="muc dai-phu" id="thuc-hanh"><div class="khung">
  {tieu_muc('04', 'Thực hành', 'Thực hành Đức Nghiêm Trí mỗi ngày', lop='chu-vua', sen=False)}
  <div class="luoi luoi-3">{''.join(f'<div class="the gm-hanh hien-dan">{bt(b, "bt gm-hanh__bt")}<h3>{t}</h3><p>{m}</p></div>' for t, m, b in GM_HANH)}</div>
</div></section>
<section class="muc" id="tu-van"><div class="khung tt-doc">
  {tieu_muc('05', 'Câu hỏi tự vấn', 'Câu hỏi tự vấn', lop='chu-vua', sen=False)}
  <ul class="tt-hoi-ds hien-dan">{''.join(f'<li>{x}</li>' for x in GM_HOI)}</ul>
  <div class="cc-trich hien-dan" id="thong-diep"><p>Lấy Đức làm gốc, lấy Nghiêm để tự rèn, lấy Trí để soi đường. Đó không phải là đích đến để tự hào, mà là con đường cần thực hành suốt đời.</p><cite>THÔNG ĐIỆP ĐỨC NGHIÊM TRÍ</cite></div>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="luoi luoi-2">
    <a class="buoc-tiep hien-dan" href="hanh-trinh.html#quy-y"><small>Hành trình của tôi</small><b>Nhân duyên quy y và pháp danh →</b><span>Câu chuyện phía sau tên gọi Đức Nghiêm Trí.</span></a>
    <a class="buoc-tiep hien-dan" href="nyd-gt.html"><small>Nhân Y Đạo</small><b>Lấy nhân làm gốc →</b><span>Con đường kết hợp lòng nhân, tri thức y học và đạo sống tỉnh thức.</span></a>
  </div>
</div></section>
"""

# ================= HƠI THỞ TỈNH THỨC (Thầy gửi 06/12/2026, nguyên văn) =================
HT_TEN = 'hoi-tho.html'  # địa chỉ thật /khong-gian/hoi-tho-tinh-thuc/
HT_DAN = ['Ta có thể quên nhiều điều trong cuộc sống, nhưng hơi thở vẫn âm thầm diễn ra từng khoảnh khắc.',
          'Khi vui, khi buồn, khi căng thẳng hay khi bình yên, hơi thở đều phản ánh phần nào trạng thái của cơ thể và tâm trí.',
          'Hơi thở tỉnh thức là thực hành đưa sự chú ý trở về với hơi thở đang diễn ra, nhận biết mà không vội vàng phán xét, không cố gắng kiểm soát mọi thứ.',
          'Đây là một trong những cánh cửa giản dị để con người bắt đầu quan sát chính mình.']
HT_Y = ['Hơi thở là một chức năng sinh lý thiết yếu, đồng thời cũng là điểm tựa thuận tiện cho việc thực hành chú tâm.',
        'Khi lo lắng, một số người nhận thấy nhịp thở thay đổi. Khi thư giãn, hơi thở có thể trở nên nhẹ nhàng hơn. Việc quan sát hơi thở giúp ta nhận biết trạng thái hiện tại và có cơ hội lựa chọn phản ứng phù hợp hơn.']
HT_Y_LUU = 'Tuy nhiên, không phải mọi cảm xúc đều được giải quyết chỉ bằng hơi thở. Hơi thở là một phương tiện thực hành, không phải phương thuốc chữa mọi vấn đề sức khỏe.'
HT_BA = [('mat', 'Nhận biết', 'Biết mình đang hít vào và thở ra.'),
         ('kinh-lup', 'Quan sát', 'Nhận ra hơi thở nhanh hay chậm, nhẹ hay rõ, tự nhiên hay đang bị ảnh hưởng bởi cảm xúc.'),
         ('thien', 'Hiện diện', 'Trở về với việc đang làm, với cơ thể và hoàn cảnh hiện tại.')]
HT_BAI = ['Chọn tư thế ngồi hoặc nằm thoải mái.', 'Thả lỏng vai, mặt và cơ thể.', 'Nhẹ nhàng nhận biết luồng không khí khi hít vào và thở ra.',
          'Không cố hít thật sâu, không ép thở chậm và không nín thở.', 'Khi tâm trí đi nơi khác, nhẹ nhàng đưa sự chú ý trở lại hơi thở.',
          'Kết thúc bằng việc nhận biết toàn thân và tiếp tục công việc.']
HT_AN_TOAN = 'Nếu cảm thấy chóng mặt, khó thở hoặc khó chịu, hãy dừng thực hành và trở lại nhịp thở bình thường. Người có vấn đề hô hấp hoặc bệnh lý liên quan nên lựa chọn phương pháp phù hợp với hướng dẫn chuyên môn.'
HT_DOI = [('tho', 'Trước khi nói, nhận biết một hơi thở.'), ('tim', 'Khi nóng giận, tạm dừng và quan sát phản ứng của mình.'),
          ('con-duong', 'Khi đi bộ, cảm nhận nhịp bước chân và hơi thở.'), ('la', 'Khi ăn, dành sự chú ý cho món ăn và cảm giác của cơ thể.'),
          ('nui', 'Trước khi ngủ, nhẹ nhàng nhận biết hơi thở tự nhiên.')]
HT_HOI = ['Tôi có thường xuyên nhận biết hơi thở của mình không?', 'Khi căng thẳng, tôi có nhận ra sự thay đổi của cơ thể?',
          'Tôi có thể dừng lại một chút trước khi phản ứng không?']

hoi_tho_trang = f"""
{chuong_dau('·', 'Không gian', 'Hơi thở tỉnh thức', 'Một hơi thở · một lần trở về', 'Trở về với hơi thở – trở về với sự sống đang hiện diện')}
<nav class="tt-nav" aria-label="Các phần của bài"><div class="khung"><a href="#ba-buoc"><span>01</span>Ba bước</a><a href="#bai-thuc-hanh"><span>02</span>Thực hành</a><a href="#doi-song"><span>03</span>Đời sống</a><a href="#tu-van"><span>04</span>Tự vấn</a><a href="#cung-tho"><span>05</span>Cùng thở</a></div></nav>
<section class="muc" id="loi-dan" style="padding-top:clamp(30px,4vw,60px)"><div class="khung tt-doc hien-dan">
  <p class="so-muc"><b>·</b><i></i>Lời dẫn</p>
  <p class="tom-chot" style="text-align:left;margin-left:0">{HT_DAN[0]}</p>
  {doc_them(''.join(f'<p>{p}</p>' for p in HT_DAN[1:]), 'Đọc lời dẫn')}
  <div class="nhom-nut" style="margin-top:22px"><a href="#" class="nut" data-mo-tho>Thở cùng tôi 1 phút</a></div>
</div></section>
<section class="muc dai-phu" id="y-nghia"><div class="khung tt-doc">
  {tieu_muc('·', 'Ý nghĩa', 'Hơi thở có ý nghĩa gì trong hành trình tỉnh thức?', lop='chu-vua', sen=False)}
  <p class="tom-chot hien-dan">{HT_Y[0]}</p>
  {doc_them(f'<p>{HT_Y[1]}</p>')}
  <p class="gm-nhan hien-dan">{HT_Y_LUU}</p>
</div></section>
<section class="muc" id="ba-buoc"><div class="khung">
  {tieu_muc('01', 'Ba bước', 'Ba bước trở về với hơi thở', lop='chu-vua', sen=False)}
  {buoc_ngang([(t, m) for b, t, m in HT_BA], 'bn--3 hien-dan')}
</div></section>
<section class="muc dai-phu" id="bai-thuc-hanh"><div class="khung tt-doc">
  {tieu_muc('02', 'Thực hành', 'Bài thực hành hơi thở tỉnh thức', 'Thời lượng gợi ý: 1–3 phút khi mới bắt đầu.', lop='chu-vua', sen=False)}
  <ol class="dmt-buoc hien-dan">{''.join(f'<li><span>{i}</span><p>{x}</p></li>' for i, x in enumerate(HT_BAI, 1))}</ol>
  <div class="tt-an-toan hien-dan" style="margin-top:22px">{bt('canh-bao', 'bt ht-canh-bao')}<b>Lưu ý an toàn</b><p>{HT_AN_TOAN}</p></div>
</div></section>
<section class="muc" id="doi-song"><div class="khung tt-doc">
  {tieu_muc('03', 'Hơi thở trong đời sống', 'Hơi thở trong đời sống', 'Không nhất thiết phải ngồi thiền mới thực hành được.', lop='chu-vua', sen=False)}
  <ul class="ht-doi hien-dan">{''.join(f'<li>{bt(b, "bt ht-doi__bt")}<span>{x}</span></li>' for b, x in HT_DOI)}</ul>
</div></section>
<section class="muc dai-phu" id="tu-van"><div class="khung tt-doc">
  {tieu_muc('04', 'Câu hỏi tự vấn', 'Câu hỏi tự vấn', lop='chu-vua', sen=False)}
  <ul class="tt-hoi-ds hien-dan">{''.join(f'<li>{x}</li>' for x in HT_HOI)}</ul>
  <div class="cc-trich hien-dan"><p>Hơi thở không đưa ta đến một nơi xa. Hơi thở nhắc ta nhận biết nơi mình đang hiện diện.</p><cite>THÔNG ĐIỆP HƠI THỞ TỈNH THỨC</cite></div>
</div></section>
<section class="muc" id="cung-tho"><div class="khung tt-doc">
  <div class="ht-cung hien-dan">
    {bt('tho', 'bt ht-cung__bt')}
    <p>Sự tỉnh thức bắt đầu đơn giản nhất từ hơi thở: nhận biết hơi thở này, không phải điều gì to lớn, sâu xa. Tôi tin ai cũng có thể làm được, thực hành được.</p>
    <p class="ht-cung__moi">Hãy cùng nhau thở tỉnh thức.</p>
    <a href="#" class="nut ht-cung__nut" data-mo-tho>Chạm để cùng thở 1 phút</a>
    <small>Hít vào 4 giây, thở ra 6 giây. Sáu nhịp là một phút. Thấy khó chịu thì dừng, trở lại nhịp thở bình thường.</small>
  </div>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="luoi luoi-2">
    <a class="buoc-tiep hien-dan" href="tam-nhanh-yoga.html#cong-4"><small>Tám nhánh Yoga · Cánh cổng 4</small><b>Điều hòa hơi thở (Pranayama) →</b><span>Hơi thở là chiếc cầu nối giữa thân thể và tâm trí.</span></a>
    <a class="buoc-tiep hien-dan" href="tinh-thuc/den-minh-tam.html#thap-den"><small>Đèn Minh Tâm</small><b>Thắp đèn Minh Tâm →</b><span>Thắp sáng sự hiểu biết, soi đường trở về chính mình.</span></a>
  </div>
</div></section>
"""

# ================= Ý NGHĨA LOGO THỨC TỈNH (Thầy gửi 06/12/2026, nguyên văn) =================
YN_TEN = 'y-nghia-logo.html'  # địa chỉ thật /khong-gian/y-nghia-logo-thuc-tinh/
YN_DAN = ['Trong hành trình xây dựng Đức Nghiêm Trí, Thầy Nhơn lựa chọn hình ảnh hoa hướng dương màu vàng đang vươn lên làm biểu tượng cho tinh thần Thức Tỉnh.',
          'Đó không chỉ là lựa chọn về hình thức hay màu sắc. Đằng sau hình ảnh ấy là một cách nhìn về con người và cuộc sống: dù đang ở hoàn cảnh nào, mỗi người vẫn có thể học hỏi, thay đổi, nuôi dưỡng những điều tốt đẹp và hướng mình đến một đời sống sáng rõ hơn.',
          'Hoa hướng dương không khép mình trong bóng tối. Hình ảnh bông hoa vươn lên, hướng về ánh sáng gợi nhắc con người đừng ngừng tìm kiếm sự hiểu biết, đừng đánh mất niềm tin và đừng từ bỏ khả năng phát triển của chính mình.',
          'Đó cũng là tinh thần mà Thầy Nhơn muốn gửi gắm qua biểu tượng này.']
YN_BON = [('mat-troi', 'Hướng về ánh sáng', 'Tinh thần tỉnh thức',
           ['Hoa hướng dương gợi hình ảnh luôn hướng về ánh sáng. Trong ngôn ngữ biểu tượng của Đức Nghiêm Trí, ánh sáng đại diện cho sự hiểu biết, nhận thức và trí tuệ.',
            'Con người cũng vậy, khi thiếu hiểu biết, ta dễ bị dẫn dắt bởi thói quen, cảm xúc và những nhận định chưa được soi xét. Khi biết học hỏi, quan sát và nhìn lại chính mình, ta có thêm khả năng lựa chọn con đường phù hợp.',
            'Hướng về ánh sáng không có nghĩa là cuộc đời sẽ không còn khó khăn. Đó là thái độ không ngừng tìm hiểu, nhận diện và bước qua những điều mình chưa hiểu.']),
          ('la', 'Sắc vàng', 'Ánh sáng, sự sống và niềm hy vọng',
           ['Màu vàng của hoa hướng dương gợi liên tưởng đến ánh mặt trời, sự ấm áp, niềm vui và sức sống.',
            'Đó là sắc màu Thầy Nhơn muốn gửi đến cộng đồng: một tinh thần tích cực nhưng không hời hợt, một niềm tin nhưng không mù quáng, một sự lạc quan được nuôi dưỡng bằng hiểu biết và hành động thực tế.',
            'Sắc vàng còn nhắc chúng ta biết trân trọng sự sống, chăm sóc thân thể và nuôi dưỡng những giá trị tốt đẹp mỗi ngày.']),
          ('nui', 'Vươn lên', 'Chủ động chuyển hóa bản thân',
           ['Hình ảnh hoa hướng dương vươn lên mang ý nghĩa về sự phát triển và nỗ lực không ngừng.',
            'Tỉnh thức không phải ngồi chờ một phép màu xảy đến. Hiểu biết cần được chuyển thành hành động; nhận ra điều chưa phù hợp cần đi cùng sự điều chỉnh; mong muốn sống khỏe cần được nuôi dưỡng bằng những thói quen lành mạnh.',
            'Mỗi người có hoàn cảnh, thể trạng và nhịp phát triển riêng. Vươn lên không phải là so sánh mình với người khác, mà là từng bước trở nên hiểu biết và có trách nhiệm hơn so với chính mình hôm qua.']),
          ('ban-tay-sang', 'Những cánh hoa hướng ra ngoài', 'Tinh thần mở lòng và phụng sự',
           ['Những cánh hoa hướng dương xòe nở gợi hình ảnh của sự cởi mở, đón nhận và lan tỏa.',
            'Đó cũng là tinh thần của Đức Nghiêm Trí: học hỏi không phải để tích lũy kiến thức cho riêng mình, mà để biết ứng dụng, chia sẻ và đồng hành cùng cộng đồng.',
            'Khi mỗi người biết chăm sóc bản thân, biết quan tâm đến gia đình và sống có trách nhiệm với cộng đồng, những điều tốt đẹp có thể được lan tỏa từ một người đến nhiều người.'])]
YN_BA = [('mat', 'Nhận biết', 'Hướng về ánh sáng', 'Dừng lại để quan sát thân, tâm và những điều đang diễn ra trong cuộc sống. Học cách nhận ra điều mình chưa hiểu, thay vì vội vàng phán xét.'),
         ('sen', 'Chuyển hóa', 'Vươn lên từ chính mình', 'Biến hiểu biết thành hành động. Chăm sóc sức khỏe, điều chỉnh thói quen, nuôi dưỡng cảm xúc và rèn luyện trí tuệ bằng những việc nhỏ, phù hợp với khả năng.'),
         ('tim', 'Lan tỏa', 'Sống có ích cho cộng đồng', 'Không chỉ hướng đến sự phát triển của bản thân, mà còn biết yêu thương, chia sẻ, tôn trọng sự sống và phụng sự bằng năng lực thực tế.')]
YN_HOI = ['Tôi đang hướng tâm trí về điều gì?', 'Điều tôi đang nghĩ và làm có thực sự tốt cho mình không?', 'Hôm nay tôi có thể làm một việc gì lành mạnh hơn?']
YN_NHAC = [('mat-troi', 'Buổi sáng', 'Nhìn hoa hướng dương và nhắc mình bắt đầu ngày mới bằng một tâm thế sáng rõ, tích cực.'),
           ('la-ban', 'Trong ngày', 'Khi gặp khó khăn, nhớ rằng mình vẫn có thể học hỏi, điều chỉnh và tìm hướng giải quyết phù hợp.'),
           ('den', 'Buổi tối', 'Nhìn lại một điều đã làm tốt, một điều cần thay đổi và một việc lành muốn thực hiện vào ngày mai.')]
YN_THONG = ['Hoa hướng dương không tượng trưng cho một cuộc đời không có bóng tối. Nó nhắc ta đừng quên hướng về ánh sáng, ngay cả khi cuộc sống còn nhiều điều chưa thuận lợi.',
            'Mỗi người đều có khả năng học hỏi, chăm sóc và chuyển hóa bản thân. Không cần trở thành một ai khác, cũng không cần chạy theo một trạng thái hoàn hảo.',
            'Hãy bắt đầu từ sự hiểu biết, nuôi dưỡng bằng hành động và lan tỏa bằng lòng nhân ái.']

def _yn_bon(i, b, t, p, ds):
    return f"""<li class="yn-ly hien-dan">
  <div class="yn-ly__dau"><span class="yn-ly__so">{i}</span>{bt(b, 'bt yn-ly__bt')}<h3>{t}<span>{p}</span></h3></div>
  <p>{ds[0]}</p>
  <details class="yn-them"><summary>Đọc tiếp</summary>{''.join(f'<p>{x}</p>' for x in ds[1:])}</details>
</li>"""

y_nghia_logo = f"""
{chuong_dau('·', 'Không gian', 'Giải mã hoa hướng dương', 'Một biểu tượng · một lời nhắc · một hành trình trở về', 'Hoa Hướng Dương Vàng – Hướng về ánh sáng, vươn lên từ sự sống')}
<nav class="tt-nav" aria-label="Các phần của bài"><div class="khung"><a href="#bon-ly-do"><span>01</span>Vì sao</a><a href="#ba-tang"><span>02</span>Ba tầng</a><a href="#hoi-tho"><span>03</span>Hơi thở</a><a href="#loi-nhac"><span>04</span>Lời nhắc</a><a href="#thong-diep"><span>05</span>Thông điệp</a></div></nav>
<section class="muc" id="loi-dan" style="padding-top:clamp(30px,4vw,60px)"><div class="khung yn-mo">
  <figure class="yn-logo hien-dan"><img src="assets/hoi-tho-tinh-thuc-420.webp" alt="Logo Hơi thở tỉnh thức: hoa hướng dương vàng nhiều cánh, nhụy nâu" width="420" height="420"><figcaption>Hoa hướng dương vàng · Hơi thở tỉnh thức</figcaption></figure>
  <div class="tt-doc hien-dan">
    <p class="so-muc"><b>·</b><i></i>Lời dẫn</p>
    <p class="tom-chot" style="text-align:left;margin-left:0">Hoa hướng dương không khép mình trong bóng tối.</p>
    {doc_them(''.join(f'<p>{p}</p>' for p in YN_DAN), 'Đọc lời dẫn')}
  </div>
</div></section>
<section class="muc dai-phu" id="bon-ly-do"><div class="khung">
  {tieu_muc('01', 'Vì sao', 'Vì sao chọn hoa hướng dương màu vàng?', lop='chu-vua', sen=False)}
  {hoa_sen_so_do('Hướng dương', [(b, ngan, f'{t} · {p}: {ds[0]}') for (b, t, p, ds), ngan in zip(YN_BON, ['Hướng về ánh sáng', 'Sắc vàng', 'Vươn lên', 'Mở lòng'])], 'Ánh sáng · Sắc vàng · Vươn lên · Mở lòng', 'Chạm từng cánh để đọc')}
  {doc_them('<ol class="yn-bon">' + ''.join(_yn_bon(i, *x) for i, x in enumerate(YN_BON, 1)) + '</ol>', 'Đọc chi tiết bốn lý do')}
</div></section>
<section class="muc" id="ba-tang"><div class="khung">
  {tieu_muc('02', 'Ba tầng ý nghĩa', 'Ba tầng ý nghĩa của biểu tượng Thức Tỉnh', lop='chu-vua', sen=False)}
  {day_nui([(f'Tầng {i}', t, p, '') for i, (b, t, p, m) in enumerate(YN_BA, 1)])}
  {doc_them('<ol class="luoi luoi-3 ht-ba yn-ba">' + ''.join(f'<li class="the gm-hanh"><span class="ht-ba__so">{i}</span>{bt(b, "bt gm-hanh__bt")}<h3>{t}</h3><small>{p}</small><p>{m}</p></li>' for i, (b, t, p, m) in enumerate(YN_BA, 1)) + '</ol>', 'Đọc ba tầng ý nghĩa')}
</div></section>
<section class="muc dai-phu" id="hoi-tho"><div class="khung tt-doc">
  {tieu_muc('03', 'Hơi thở', 'Hoa hướng dương và hơi thở tỉnh thức', lop='chu-vua', sen=False)}
  <p class="tom-chot hien-dan">Nhìn thấy biểu tượng: dừng lại, cảm nhận hơi thở và tự hỏi:</p>
  <ul class="tt-hoi-ds hien-dan">{''.join(f'<li>{x}</li>' for x in YN_HOI)}</ul>
  <div class="nhom-nut hien-dan" style="justify-content:center;margin-top:22px"><a href="#" class="nut" data-mo-tho>Dừng lại, thở 1 phút</a><a href="hoi-tho.html" class="nut vien">Đọc Hơi thở tỉnh thức</a></div>
  {doc_them('<p>Hoa hướng dương là biểu tượng nhắc ta hướng về ánh sáng. Hơi thở tỉnh thức là một phương tiện giúp ta quay về nhận biết chính mình.</p><p>Khi nhìn thấy biểu tượng, mỗi người có thể dừng lại trong giây lát, cảm nhận hơi thở tự nhiên, nhận biết trạng thái thân tâm và tự hỏi những câu trên.</p><p>Không cần một nghi thức phức tạp. Một khoảnh khắc biết dừng lại và một hành động có ý thức cũng có thể trở thành sự thực hành tỉnh thức.</p>')}
</div></section>
<section class="muc" id="loi-nhac"><div class="khung">
  {tieu_muc('04', 'Mỗi ngày', 'Sử dụng biểu tượng như một lời nhắc mỗi ngày', lop='chu-vua', sen=False)}
  <ul class="dmt-bieu yn-nhac">{''.join(f'<li class="hien-dan">{bt(b, "bt dmt-bieu__bt")}<b>{t}</b><span>{m}</span></li>' for b, t, m in YN_NHAC)}</ul>
</div></section>
<section class="muc dai-phu" id="thong-diep"><div class="khung tt-doc">
  {tieu_muc('05', 'Thông điệp', 'Thông điệp của hoa hướng dương vàng', lop='chu-vua', sen=False)}
  <div class="cc-trich hien-dan"><p>Hướng về ánh sáng – Vươn lên từ sự sống – Lan tỏa điều lành.</p><cite>ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT</cite></div>
  {doc_them(''.join(f'<p>{p}</p>' for p in YN_THONG))}
  <p class="yn-khau hien-dan">Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</p>
</div></section>
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="luoi luoi-2">
    <a class="buoc-tiep hien-dan" href="hoi-tho.html"><small>Không gian</small><b>Hơi thở tỉnh thức →</b><span>Trở về với hơi thở, trở về với sự sống đang hiện diện.</span></a>
    <a class="buoc-tiep hien-dan" href="giai-ma.html"><small>Không gian</small><b>Đức Nghiêm Trí →</b><span>Lấy Đức làm gốc, lấy Nghiêm để tự rèn, lấy Trí để soi đường.</span></a>
  </div>
</div></section>
"""

# ================= ĐỒNG HỒ SINH HỌC TẠNG PHỦ (Thầy gửi 08/12/2026, nguyên văn) =================
# Bài nằm trong Nhân Y Đạo · Y Thuật. Hình đồng hồ 12 thời thần vẽ lại bằng SVG theo đúng bảng trong bài
# (ảnh Thầy gửi kèm ghi sai giờ Gan/Mật và dùng chữ "thải độc", nên không dùng).
DH_TEN = 'y-dao/dong-ho-sinh-hoc.html'  # địa chỉ thật /nhan-y-dao/y-thuat/dong-ho-sinh-hoc-tang-phu/
DH_TIEU_DE = 'Đồng hồ sinh học cơ thể: Hiểu giờ hoạt động tạng phủ để dưỡng sinh đúng cách'
DH_MO = ['Đồng hồ sinh học cơ thể là một trong những chủ đề quan trọng khi tìm hiểu về dưỡng sinh và chăm sóc sức khỏe chủ động. Theo Y học cổ truyền, mỗi thời điểm trong ngày có sự tương ứng với hoạt động của các kinh mạch và tạng phủ. Hiểu được quy luật này giúp chúng ta hình thành thói quen ăn uống, vận động, nghỉ ngơi phù hợp, nuôi dưỡng cơ thể và duy trì sự cân bằng thân tâm.',
         'Vậy đồng hồ sinh học tạng phủ là gì? Các cơ quan trong cơ thể hoạt động như thế nào theo từng khung giờ? Làm thế nào để ứng dụng kiến thức này vào đời sống hằng ngày?']
DH_1_DAN = 'Đồng hồ sinh học là hệ thống điều hòa nhịp hoạt động tự nhiên của cơ thể theo chu kỳ thời gian, đặc biệt là chu kỳ ngày và đêm.'
DH_1_DS = ['Chu kỳ thức – ngủ.', 'Sự tiết hormone.', 'Nhiệt độ cơ thể.', 'Hoạt động tiêu hóa và chuyển hóa.', 'Huyết áp và nhịp tim.', 'Hoạt động của hệ miễn dịch.']
DH_1_SAU = ['Trong khi đó, Y học cổ truyền có học thuyết Tý Ngọ lưu chú, mô tả sự luân phiên thịnh suy của khí huyết qua 12 kinh mạch trong 24 giờ.',
            'Mỗi kinh mạch tương ứng với một thời thần kéo dài hai giờ. Đây là cơ sở hình thành quan niệm về giờ hoạt động của tạng phủ trong dưỡng sinh phương Đông.']
DH_1_KET = ('Hai hệ thống kiến thức này có cách tiếp cận khác nhau, nhưng đều gợi mở một nguyên tắc đáng quan tâm:',
            'Cơ thể có những nhịp vận hành tự nhiên và việc chăm sóc sức khỏe cần tôn trọng các nhịp sinh học ấy.')
# (mã, chi, giờ, tên kinh, tên thường, chữ trên đồng hồ, lời trong bài). Thứ tự bắt đầu từ giờ Tý, đúng bảng của Thầy.
DH_GIO = [
    ('ty', 'Tý', '23h – 1h', 'Kinh Đởm', 'Mật', 'Nghỉ ngơi',
     'Đây là thời điểm kinh Đởm được xem là vượng khí theo lý luận YHCT. Dưỡng sinh khuyến khích nghỉ ngơi, hạn chế thức khuya, tránh làm việc căng thẳng kéo dài.'),
    ('suu', 'Sửu', '1h – 3h', 'Kinh Can', 'Gan', 'Ngủ ổn định',
     'Kinh Can được xem là vượng trong khoảng thời gian này. Theo YHCT, Can chủ sơ tiết và tàng huyết. Duy trì giấc ngủ ổn định giúp cơ thể có điều kiện phục hồi và hỗ trợ các hoạt động chuyển hóa bình thường.'),
    ('dan', 'Dần', '3h – 5h', 'Kinh Phế', 'Phổi', 'Phòng ngủ thoáng',
     'Phế chủ khí, chủ hô hấp và có vai trò điều hòa khí trong cơ thể theo YHCT. Đây là thời điểm nên duy trì không gian ngủ thông thoáng, trong lành và hạn chế những yếu tố gây kích ứng đường hô hấp.'),
    ('mao', 'Mão', '5h – 7h', 'Kinh Đại trường', 'Ruột già', 'Dậy, vận động nhẹ',
     'Đây là khung giờ thường được khuyến khích hình thành thói quen thức dậy, vận động nhẹ và đi vệ sinh khi có nhu cầu. Việc uống nước phù hợp và bổ sung chất xơ giúp hỗ trợ hoạt động đường ruột.'),
    ('thin', 'Thìn', '7h – 9h', 'Kinh Vị', 'Dạ dày', 'Ăn sáng',
     'Theo quan niệm dưỡng sinh cổ truyền, đây là thời điểm thích hợp để ăn sáng. Một bữa sáng cân bằng giúp cung cấp năng lượng và dưỡng chất cho các hoạt động trong ngày.'),
    ('ti', 'Tỵ', '9h – 11h', 'Kinh Tỳ', '', 'Ăn uống điều độ',
     'Trong YHCT, Tỳ chủ vận hóa thủy cốc, có vai trò quan trọng trong việc chuyển hóa và phân bố dinh dưỡng. Dưỡng sinh chú trọng ăn uống điều độ, lựa chọn thực phẩm phù hợp và duy trì hoạt động thể chất vừa sức.'),
    ('ngo', 'Ngọ', '11h – 13h', 'Kinh Tâm', 'Tim', 'Ăn trưa, nghỉ ngắn',
     'Tâm chủ huyết mạch và tàng thần theo YHCT. Đây là khoảng thời gian nên ăn trưa hợp lý, tránh làm việc quá sức và dành thời gian nghỉ ngơi ngắn nếu có điều kiện.'),
    ('mui', 'Mùi', '13h – 15h', 'Kinh Tiểu trường', 'Ruột non', 'Tiêu hóa, hấp thu',
     'Tiểu trường có chức năng phân thanh biệt trọc trong lý luận YHCT. Trong sinh lý học hiện đại, ruột non là cơ quan quan trọng trong quá trình tiêu hóa và hấp thu chất dinh dưỡng.'),
    ('than', 'Thân', '15h – 17h', 'Kinh Bàng quang', '', 'Uống nước đủ',
     'Theo YHCT, Bàng quang có chức năng khí hóa và bài tiết nước tiểu. Nên duy trì thói quen uống nước phù hợp với nhu cầu cơ thể, tránh nhịn tiểu kéo dài.'),
    ('dau', 'Dậu', '17h – 19h', 'Kinh Thận', '', 'Giảm cường độ',
     'Thận chủ tàng tinh, chủ thủy và nạp khí theo YHCT. Đây là thời điểm thích hợp để giảm dần cường độ hoạt động, tránh làm việc quá sức và chú trọng phục hồi thể lực.'),
    ('tuat', 'Tuất', '19h – 21h', 'Kinh Tâm bào', '', 'Thư giãn, thiền, thở',
     'Tâm bào có quan hệ biểu lý với Tam tiêu. Dưỡng sinh khuyến khích thư giãn, giảm căng thẳng, thực hành thiền định hoặc các bài tập thở nhẹ nhàng.'),
    ('hoi', 'Hợi', '21h – 23h', 'Kinh Tam tiêu', '', 'Chuẩn bị ngủ',
     'Tam tiêu là một khái niệm đặc thù trong YHCT, liên quan đến sự thông điều khí hóa và thủy dịch. Đây là khoảng thời gian phù hợp để giảm kích thích, chuẩn bị cho giấc ngủ và đưa cơ thể vào trạng thái nghỉ ngơi.'),
]
DH_2_DAN = 'Theo học thuyết kinh lạc, 24 giờ được phân thành 12 thời thần, tương ứng với 12 kinh mạch.'
DH_2_LUU = 'Bảng thời gian trên phản ánh lý luận Tý Ngọ lưu chú của YHCT, không phải lịch hoạt động độc quyền của từng cơ quan theo sinh lý học hiện đại.'
DH_3_MO = ['Giấc ngủ không đơn thuần là trạng thái nghỉ ngơi. Đây là một quá trình sinh lý thiết yếu, giúp cơ thể duy trì và phục hồi nhiều chức năng.',
           'Trong Y học cổ truyền, giấc ngủ có mối liên hệ với âm dương, khí huyết và thần chí. Ngủ đầy đủ giúp dưỡng âm, tàng thần và hỗ trợ sự cân bằng của cơ thể.']
DH_3_DS = [('Gan', 'Tham gia chuyển hóa chất dinh dưỡng, xử lý thuốc và chuyển hóa nhiều chất cần được đào thải.'),
           ('Thận', 'Lọc máu, điều hòa nước, điện giải và bài tiết các sản phẩm chuyển hóa.'),
           ('Não bộ', 'Củng cố trí nhớ, điều hòa cảm xúc và hỗ trợ các quá trình phục hồi thần kinh.'),
           ('Hệ miễn dịch', 'Điều hòa đáp ứng miễn dịch và hỗ trợ cơ thể chống lại các tác nhân gây bệnh.'),
           ('Hệ tiêu hóa', 'Điều hòa nhu động, tiêu hóa và hấp thu dinh dưỡng theo nhịp sinh học.')]
DH_3_SAU = ['Một người thường xuyên thức khuya, ngủ không đủ hoặc thay đổi giờ ngủ thất thường có thể gặp tình trạng mệt mỏi, giảm tập trung, rối loạn chuyển hóa và ảnh hưởng đến sức khỏe lâu dài.',
            'Người trưởng thành thường cần khoảng 7–9 giờ ngủ mỗi đêm. Việc duy trì giờ ngủ và giờ thức tương đối ổn định là một trong những nguyên tắc chăm sóc sức khỏe đơn giản nhưng có giá trị lâu dài.']
DH_4_DAN = 'Hiểu về đồng hồ sinh học chỉ thực sự có giá trị khi chúng ta biết ứng dụng vào cuộc sống.'
# (số, tên, biểu tượng, đoạn trước danh sách, danh sách, đoạn sau)
DH_4 = [
    ('4.1', 'Ngủ đúng giờ và đủ giấc', 'ngu', [], ['Duy trì giờ đi ngủ và thức dậy ổn định.', 'Hạn chế thức khuya kéo dài.', 'Giảm ánh sáng mạnh và thiết bị điện tử trước khi ngủ.', 'Giữ phòng ngủ yên tĩnh, thông thoáng.'], []),
    ('4.2', 'Ăn uống thuận theo nhịp sinh học', 'an-uong', [], ['Duy trì các bữa ăn tương đối đều đặn.', 'Ưu tiên thực phẩm tự nhiên, đa dạng.', 'Ăn sáng đầy đủ, ăn tối vừa phải.', 'Hạn chế ăn quá no hoặc sử dụng nhiều chất kích thích vào buổi tối.'], []),
    ('4.3', 'Vận động phù hợp với thể trạng', 'van-dong', ['Đi bộ, Yoga trị liệu, khí công và dưỡng sinh là những hình thức vận động có thể được lựa chọn tùy theo tuổi tác và thể trạng.',
                                                     'Không nhất thiết phải tập luyện cường độ cao. Điều quan trọng là duy trì vận động đều đặn, an toàn và phù hợp với khả năng của cơ thể.'], [], []),
    ('4.4', 'Chăm sóc hệ tiêu hóa', 'la', ['Hệ tiêu hóa khỏe mạnh là nền tảng quan trọng của sức khỏe tổng thể.', 'Hãy tập thói quen:'],
     ['Ăn chậm, nhai kỹ.', 'Bổ sung rau xanh và chất xơ.', 'Uống đủ nước.', 'Không nhịn đại tiện khi có nhu cầu.', 'Duy trì vận động nhẹ sau bữa ăn.'], []),
    ('4.5', 'Điều hòa cảm xúc và giữ tâm an định', 'tho', ['Căng thẳng kéo dài có thể ảnh hưởng đến giấc ngủ, tiêu hóa và hệ thần kinh.', 'Mỗi ngày hãy dành thời gian cho:'],
     ['Thiền định.', 'Thực hành hơi thở.', 'Đi bộ trong thiên nhiên.', 'Thư giãn thân thể.', 'Hạn chế những kích thích tinh thần không cần thiết.'], []),
    ('4.6', 'Không chạy theo các phương pháp thải độc cực đoan', 'can', ['Gan, thận, phổi và hệ tiêu hóa vốn có những chức năng xử lý và đào thải tự nhiên.',
     'Không có bằng chứng đáng tin cậy cho thấy các phương pháp nhịn ăn cực đoan, uống nước thải độc hoặc thanh lọc cấp tốc có thể làm sạch độc tố tích tụ trong cơ thể một cách thần kỳ.',
     'Chăm sóc các cơ quan này bằng dinh dưỡng cân bằng, ngủ đủ, vận động và tránh các chất gây hại mới là hướng tiếp cận bền vững.'], [], []),
]
DH_5_DAN = 'Để dễ dàng ứng dụng, bạn có thể tham khảo lịch sinh hoạt sau:'
DH_5 = [('5h30 – 6h30', 'Thức dậy, uống nước, vệ sinh cá nhân, vận động nhẹ'), ('6h30 – 7h30', 'Ăn sáng'), ('8h00 – 11h00', 'Làm việc, học tập'),
        ('11h30 – 13h00', 'Ăn trưa, nghỉ ngơi'), ('13h00 – 17h00', 'Làm việc, vận động xen kẽ'), ('17h00 – 19h00', 'Đi bộ, Yoga hoặc dưỡng sinh'),
        ('18h00 – 19h30', 'Ăn tối vừa phải'), ('19h30 – 21h00', 'Thư giãn, đọc sách, thiền định'), ('21h00 – 22h30', 'Chuẩn bị nghỉ ngơi, đi ngủ')]
DH_5_LUU = 'Lịch trình này mang tính tham khảo, không phải quy định bắt buộc. Người làm việc theo ca, người cao tuổi hoặc người có bệnh lý nền cần điều chỉnh phù hợp với tình trạng sức khỏe.'
DH_6 = ['Có một điều đáng suy ngẫm: Chúng ta thường dành rất nhiều thời gian để chăm lo công việc, gia đình và những mục tiêu bên ngoài, nhưng đôi khi lại quên lắng nghe chính cơ thể mình.',
        'Chỉ khi mất ngủ kéo dài, đau nhức, tiêu hóa kém hoặc sức khỏe suy giảm, chúng ta mới bắt đầu quan tâm đến việc chăm sóc bản thân.',
        'Dưỡng sinh không phải là chờ đến khi bệnh mới tìm cách phục hồi. Dưỡng sinh là quá trình chủ động nuôi dưỡng sức khỏe mỗi ngày.',
        'Đồng hồ sinh học tạng phủ là một góc nhìn giúp chúng ta hiểu thêm về mối quan hệ giữa thời gian và sự vận hành của cơ thể. Nhưng điều quan trọng hơn cả không phải là cố gắng tuân thủ từng khung giờ một cách máy móc, mà là hình thành lối sống điều độ, phù hợp với thể trạng và hoàn cảnh của mình.']
DH_6_THO = ['Ăn uống có chừng mực.', 'Vận động có điều độ.', 'Nghỉ ngơi có thời gian.', 'Hơi thở có tỉnh thức.', 'Tâm trí có an yên.']
DH_6_KET = 'Đó chính là những nền tảng giản dị nhưng thiết thực của sức khỏe thuận tự nhiên.'
DH_LOI_KET = 'Chăm sóc sức khỏe không chỉ là phương pháp, mà còn là một thái độ sống có hiểu biết, có trách nhiệm và có tỉnh thức với chính thân tâm mình.'
DH_MUC = [('dong-ho-la-gi', 'Đồng hồ sinh học cơ thể là gì?'), ('muoi-hai-khung-gio', 'Bảng 12 khung giờ hoạt động tạng phủ theo Y học cổ truyền'),
          ('giac-ngu', 'Vì sao giấc ngủ ban đêm quan trọng đối với sức khỏe?'), ('sau-nguyen-tac', 'Sáu nguyên tắc dưỡng sinh giúp điều hòa đồng hồ sinh học'),
          ('lich-mot-ngay', 'Gợi ý lịch sinh hoạt dưỡng sinh trong một ngày'), ('ton-trong-co-the', 'Dưỡng sinh đúng nghĩa là hiểu và tôn trọng cơ thể')]
DH_1_BT = ['ngu', 'la', 'nhiet-ke', 'an-uong', 'tim', 'khien']  # biểu tượng cho 6 chức năng (tóm gọn 08/12)
DH_3_BT = ['la', 'can', 'mat', 'khien', 'an-uong']
DH_4_NGAN = ['Ngủ đúng giờ', 'Ăn thuận nhịp', 'Vận động', 'Tiêu hóa', 'Tâm an định', 'Không cực đoan']  # tên ngắn trên cánh sen, rút từ tên nguyên tắc
DH_ANH = 'dong-ho-sinh-hoc-tang-phu'  # assets/img/{DH_ANH}-1080.jpg/.webp: hình chia sẻ, chụp từ dong_ho_svg() bằng anh-goc/dong-ho/chup.py


def dong_ho_svg(logo='/assets/logo-nyd-160.png', lien_ket=True):
    """Đồng hồ 12 thời thần: giờ Tý ở đỉnh, Ngọ ở đáy, đi theo chiều kim đồng hồ.
    Màu ô đi từ tối (đêm, âm) sang sáng (ngày, dương), viền vàng thương hiệu."""
    import math
    R1, R2 = 178, 446
    o = []
    def diem(r, goc):
        a = math.radians(goc)
        return r * math.cos(a), r * math.sin(a)
    def tron(v):
        return f'{v:.1f}'
    for i, (ma, chi, gio, kinh, thuong, goi_y, _) in enumerate(DH_GIO):
        g0, g1, gm = -90 + i * 30 - 15, -90 + i * 30 + 15, -90 + i * 30
        # sáng nhất ở giờ Ngọ (i=6), tối nhất ở giờ Tý (i=0)
        t = (1 - math.cos(math.radians(i * 30))) / 2
        mau = tuple(round(a + (b - a) * t) for a, b in zip((8, 20, 19), (34, 66, 55)))
        x0, y0 = diem(R1, g0); x1, y1 = diem(R2, g0); x2, y2 = diem(R2, g1); x3, y3 = diem(R1, g1)
        duong = (f'M{tron(x0)} {tron(y0)}L{tron(x1)} {tron(y1)}A{R2} {R2} 0 0 1 {tron(x2)} {tron(y2)}'
                 f'L{tron(x3)} {tron(y3)}A{R1} {R1} 0 0 0 {tron(x0)} {tron(y0)}Z')
        cx, cy = diem(318, gm)
        dong = goi_y.split('|')
        chu = (f'<text x="{tron(cx)}" y="{tron(cy - 50)}" class="dh-chi">GIỜ {chi.upper()}</text>'
               f'<text x="{tron(cx)}" y="{tron(cy - 20)}" class="dh-gio">{gio.replace(" ", "")}</text>'
               f'<text x="{tron(cx)}" y="{tron(cy + 14)}" class="dh-kinh">{kinh.replace("Kinh ", "")}</text>'
               + (f'<text x="{tron(cx)}" y="{tron(cy + 36)}" class="dh-thuong">({thuong})</text>' if thuong else '')
               + ''.join(f'<text x="{tron(cx)}" y="{tron(cy + (60 if thuong else 44) + k * 20)}" class="dh-goi">{d}</text>' for k, d in enumerate(dong)))
        khoi = f'<path d="{duong}" fill="rgb{mau}" class="dh-o"/>{chu}'
        o.append(f'<a href="#gio-{ma}" aria-label="Giờ {chi}, {gio}: {kinh}">{khoi}</a>' if lien_ket else f'<g>{khoi}</g>')
    # vạch chia và số giờ ở ranh giới
    vach = []
    for i in range(12):
        g = -90 + i * 30 - 15
        x0, y0 = diem(R1, g); x1, y1 = diem(R2 + 14, g); xs, ys = diem(R2 + 30, g)
        vach.append(f'<line x1="{tron(x0)}" y1="{tron(y0)}" x2="{tron(x1)}" y2="{tron(y1)}"/>')
        vach.append(f'<text x="{tron(xs)}" y="{tron(ys + 7)}" class="dh-so">{(23 + 2 * i) % 24}h</text>')
    return f'''<svg class="dh-svg" viewBox="-500 -500 1000 1000" role="img" aria-labelledby="dh-svg-ten" xmlns="http://www.w3.org/2000/svg">
<title id="dh-svg-ten">Đồng hồ sinh học tạng phủ: 12 thời thần theo Tý Ngọ lưu chú, từ giờ Tý kinh Đởm đến giờ Hợi kinh Tam tiêu</title>
<style>.dh-svg text{{text-anchor:middle;fill:#F4EDDF;font-family:"Be Vietnam Pro",system-ui,sans-serif}}
.dh-chi{{font-size:13px;letter-spacing:.22em;fill:#E1B65B!important;font-weight:500}}
.dh-gio{{font:600 27px "Cormorant Garamond",Georgia,serif;fill:#F3D386!important}}
.dh-kinh{{font:600 30px "Cormorant Garamond",Georgia,serif!important}}
.dh-thuong{{font-size:16px;fill:rgba(244,237,223,.75)!important}}
.dh-goi{{font-size:14.5px;fill:rgba(244,237,223,.82)!important;font-style:italic}}
.dh-so{{font:500 21px "Cormorant Garamond",Georgia,serif;fill:#E1B65B!important}}
.dh-o{{stroke:rgba(225,182,91,.55);stroke-width:1.4;transition:filter .25s}}
.dh-svg a:hover .dh-o,.dh-svg a:focus .dh-o{{filter:brightness(1.45)}}</style>
<circle r="{R2 + 50}" fill="none" stroke="rgba(225,182,91,.35)" stroke-width="1"/>
<circle r="{R2 + 6}" fill="none" stroke="#E1B65B" stroke-width="2"/>
{''.join(o)}
<g stroke="#E1B65B" stroke-width="2">{''.join(x for x in vach if x.startswith('<line'))}</g>
{''.join(x for x in vach if x.startswith('<text'))}
<circle r="{R1}" fill="#071011" stroke="#E1B65B" stroke-width="2"/>
<circle r="{R1 - 12}" fill="none" stroke="rgba(225,182,91,.4)" stroke-width="1"/>
<image href="{logo}" x="-46" y="-138" width="92" height="92"/>
<text y="-14" style="font:600 23px 'Cormorant Garamond',Georgia,serif;letter-spacing:.14em;fill:#F3D386">ĐỒNG HỒ</text>
<text y="16" style="font:600 23px 'Cormorant Garamond',Georgia,serif;letter-spacing:.14em;fill:#F3D386">SINH HỌC TẠNG PHỦ</text>
<text y="48" style="font-size:13px;letter-spacing:.2em;fill:#E1B65B">TÝ NGỌ LƯU CHÚ</text>
<text y="72" style="font-size:13px;fill:rgba(244,237,223,.7)">12 thời thần · 12 kinh mạch</text>
<text y="112" style="font:italic 500 17px 'Cormorant Garamond',Georgia,serif;fill:rgba(244,237,223,.8)">Đêm ở trên · ngày ở dưới</text>
</svg>'''


def _dh_gio_the():
    return '<div class="dh-gio-luoi">' + ''.join(
        f'<div class="the dh-the" id="gio-{m}"><span class="so">Giờ {c} · {g}</span><h3>{k}{f" ({th})" if th else (" (Tỳ)" if k == "Kinh Tỳ" else "")}</h3><p>{p}</p></div>'
        for m, c, g, k, th, _, p in DH_GIO) + '</div>'


def _dh_nt_the():
    return '<div class="luoi luoi-2 dh-nt">' + ''.join(
        f'<div class="the" id="nguyen-tac-{s[-1]}">{bt(b, "bt bt-the")}<span class="so">{s}</span><h3>{t}</h3>{_dh_p(truoc)}{_dh_ds(ds)}{_dh_p(sau)}</div>'
        for s, t, b, truoc, ds, sau in DH_4) + '</div>'


def _dh_p(ds):
    return ''.join(f'<p>{p}</p>' for p in ds)


def _dh_ds(ds):
    return f'<ul class="ds dh-ds">{"".join(f"<li>{x}</li>" for x in ds)}</ul>' if ds else ''


dong_ho_trang = f"""
{chuong_dau('02', 'Nhân Y Đạo · Y Thuật', 'Đồng hồ sinh học cơ thể', 'Ăn uống có chừng mực · Nghỉ ngơi có thời gian', 'Hiểu giờ hoạt động tạng phủ để dưỡng sinh đúng cách', '../')}
{nyd_nav('../', '02')}
<article class="dh-bai">
<section class="muc" id="loi-dan" style="padding-top:clamp(30px,4vw,60px)"><div class="khung tt-doc hien-dan">
  <p class="so-muc"><b>·</b><i></i>Y Thuật · Dưỡng sinh</p>
  <p class="mo">{DH_MO[1]}</p>
  {doc_them(f'<p>{DH_MO[0]}</p>', 'Đọc lời dẫn')}
  <ol class="dh-muc">{''.join(f'<li><a href="#{m}"><span>{i}</span>{t}</a></li>' for i, (m, t) in enumerate(DH_MUC, 1))}</ol>
</div></section>
<section class="muc dai-phu" id="{DH_MUC[0][0]}"><div class="khung tt-doc">
  {tieu_muc('01', 'Khái niệm', DH_MUC[0][1], lop='chu-vua', sen=False)}
  <div class="hien-dan"><p class="mo tom-dan">{DH_1_DAN}</p>
  {chip_luoi(list(zip(DH_1_BT, [x.rstrip('.') for x in DH_1_DS])))}
  <div class="cc-trich"><p>{DH_1_KET[1]}</p><cite>{DH_1_KET[0].rstrip(':').upper()}</cite></div>
  {doc_them('<p>Trong sinh lý học hiện đại, nhịp sinh học chi phối nhiều chức năng quan trọng như:</p>' + _dh_ds(DH_1_DS) + ''.join(f'<p>{p}</p>' for p in DH_1_SAU))}</div>
</div></section>
<section class="muc" id="{DH_MUC[1][0]}"><div class="khung">
  {tieu_muc('02', 'Tý Ngọ lưu chú', DH_MUC[1][1], 'Chạm vào từng ô trên đồng hồ để đọc lời giải thích.', lop='chu-vua', sen=False)}
  <p class="tt-doc mo hien-dan" style="text-align:center">{DH_2_DAN}</p>
  <figure class="dh-hinh hien-dan">{dong_ho_svg()}
    <figcaption>Hình vẽ theo bảng trong bài · <a href="../assets/img/{DH_ANH}-1080.jpg" download>Tải hình để chia sẻ ↓</a></figcaption></figure>
  {doc_them(_dh_gio_the(), 'Đọc lời giải 12 khung giờ')}
  <div class="tt-an-toan tt-doc hien-dan"><b>Lưu ý</b><p>{DH_2_LUU}</p></div>
</div></section>
<section class="muc dai-phu" id="{DH_MUC[2][0]}"><div class="khung tt-doc">
  {tieu_muc('03', 'Giấc ngủ', DH_MUC[2][1], lop='chu-vua', sen=False)}
  <div class="hien-dan"><p class="mo tom-dan">{DH_3_MO[0].split('. ')[1]}</p>
  {so_do_vong('Giấc ngủ', [('', ic, t, f'{t}: {m}') for (t, m), ic in zip(DH_3_DS, DH_3_BT)], goc='../', nhan='Dưới góc nhìn khoa học hiện đại · chạm từng ô để đọc')}
  <p class="tom-chot">{DH_3_SAU[1].split('. ')[0]}.</p>
  {doc_them(''.join(f'<p>{p}</p>' for p in DH_3_MO) + '<p>Dưới góc nhìn khoa học hiện đại:</p><ul class="ds dh-ds">' + ''.join(f'<li><b>{t}:</b> {m}</li>' for t, m in DH_3_DS) + '</ul>' + ''.join(f'<p>{p}</p>' for p in DH_3_SAU))}</div>
</div></section>
<section class="muc" id="{DH_MUC[3][0]}"><div class="khung">
  {tieu_muc('04', 'Ứng dụng', DH_MUC[3][1], lop='chu-vua', sen=False)}
  <p class="tt-doc mo hien-dan" style="text-align:center">{DH_4_DAN}</p>
  {hoa_sen_so_do('Sáu nguyên tắc', [(b, ngan, f'{t}: {(ds or truoc)[0]}') for (s_, t, b, truoc, ds, sau), ngan in zip(DH_4, DH_4_NGAN)], 'Ngủ · Ăn · Vận động · Tiêu hóa · Tâm an · Không cực đoan', 'Chạm từng cánh sen để đọc', goc='../')}
  {doc_them(_dh_nt_the(), 'Đọc chi tiết sáu nguyên tắc')}
</div></section>
<section class="muc dai-phu" id="{DH_MUC[4][0]}"><div class="khung tt-doc">
  {tieu_muc('05', 'Một ngày', DH_MUC[4][1], lop='chu-vua', sen=False)}
  <div class="hien-dan"><p>{DH_5_DAN}</p>
  <table class="dh-bang"><thead><tr><th scope="col">Thời gian</th><th scope="col">Hoạt động</th></tr></thead>
  <tbody>{''.join(f'<tr><th scope="row">{g}</th><td>{v}</td></tr>' for g, v in DH_5)}</tbody></table>
  <div class="tt-an-toan"><b>Tham khảo</b><p>{DH_5_LUU}</p></div></div>
</div></section>
<section class="muc" id="{DH_MUC[5][0]}"><div class="khung tt-doc">
  {tieu_muc('06', 'Suy ngẫm', DH_MUC[5][1], lop='chu-vua', sen=False)}
  <div class="hien-dan"><div class="cc-trich dh-tho"><p>{'<br>'.join(DH_6_THO)}</p></div>
  {doc_them(''.join(f'<p>{p}</p>' for p in DH_6) + f'<p>{DH_6_KET}</p>')}</div>
  {trang_ket(DH_LOI_KET, 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức.', 'ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT')}
  {nut_tuong_tac()}
</div></section>
</article>
<section class="muc" style="padding-top:0"><div class="khung">
  <div class="luoi luoi-2">
    <a class="buoc-tiep hien-dan" href="../tinh-thuc/mot-ngay.html"><small>Không gian</small><b>Thực hành mỗi ngày →</b><span>Những việc nhỏ buổi sáng, trưa, tối để chủ động chăm sóc sức khỏe tại nhà.</span></a>
    <a class="buoc-tiep hien-dan" href="../hoi-tho.html"><small>Không gian</small><b>Hơi thở tỉnh thức →</b><span>Trở về với hơi thở, trở về với sự sống đang hiện diện.</span></a>
  </div>
  <p class="tt-cam-ket-nho"><a href="y-thuat.html">← Về Y Thuật</a> · Nội dung mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@type': 'Article', 'headline': DH_TIEU_DE, 'inLanguage': 'vi',
    'datePublished': '2026-12-08', 'image': f'{WEB}/assets/img/{DH_ANH}-1080.jpg',
    'author': {'@type': 'Person', 'name': 'Nguyễn Quý Nhơn', 'alternateName': 'Đức Nghiêm Trí'},
    'publisher': {'@type': 'Organization', 'name': 'Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt'},
    'about': ['Đồng hồ sinh học', 'Tý Ngọ lưu chú', 'Y học cổ truyền', 'Dưỡng sinh']}, ensure_ascii=False)}</script>
"""

# ===== Dải phân cách giữa các phần (học bố cục chùa Hưng Long, tự vẽ lại, Thầy giao 06/12/2026) =====
def phan_cach(cau):
    return (f'<div class="phan-cach" role="presentation"><span class="phan-cach__hoa" aria-hidden="true"><i></i><b></b>'
            f'<img src="/assets/dau-nyd-96.png" alt="" width="44" height="44" loading="lazy"><b></b><i></i></span>'
            f'<p class="phan-cach__cau">{cau}</p></div>')

# Câu dưới mỗi dải: lời Thầy đã có trong hồ sơ và trên web. Khóa = tên trang trong PAGES; dấu = chữ nằm trong thẻ mở phần đứng sau dải.
CHEN_PC = {
    'kg-tam.html': [('id="viec-nho"', 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức.'), ('id="dong-hanh"', 'Dùng lòng biết ơn để kết nối nhân duyên.')],
    'cham-soc.html': [('id="phuong-phap"', 'Dùng đôi bàn tay để phụng sự.')],
    'hoi-tho.html': [('id="doi-song"', 'Hơi thở nhắc ta nhận biết nơi mình đang hiện diện.')],
    'y-nghia-logo.html': [('id="ba-tang"', 'Hướng về ánh sáng, vươn lên từ sự sống.'), ('id="loi-nhac"', 'Một khoảnh khắc biết dừng lại cũng là thực hành tỉnh thức.')],
    'giai-ma.html': [('id="ba-gia-tri"', 'Lấy Đức làm gốc, lấy Nghiêm để tự rèn, lấy Trí để soi đường.')],
}

def chen_phan_cach(ten, than):
    for dau, cau in CHEN_PC.get(ten, []):
        for m in re.finditer(r'<section\b', than):
            if dau in than[m.start():m.start() + 900]:
                than = than[:m.start()] + phan_cach(cau) + '\n' + than[m.start():]
                break
        else:
            raise SystemExit(f'Không tìm thấy chỗ chèn dải phân cách: {ten} · {dau}')
    return than


# ===== 108 LỜI NGUYỆN TỈNH THỨC (Thầy giao 09/12/2026): phân hệ trong Pháp Lành =====
# Nội dung nằm ở noi-dung/108-loi-nguyen/ (khung.json + loi-nguyen.json), chữ nguyên văn Thầy gửi.
# Sửa chữ trong JSON rồi chạy python3 build.py. Dữ liệu cá nhân (đọc, nghe, thực hành, yêu thích, nhật ký)
# chỉ lưu trên máy người dùng bằng IndexedDB (site/assets/loi-nguyen.js), không gửi lên máy chủ.
import os as _os_ln
import html as _html_ln
import unicodedata as _ud_ln

LN_DIR = pathlib.Path(__file__).parent / 'noi-dung' / '108-loi-nguyen'
LN_XEM_THU = _os_ln.environ.get('NQN_XEM_THU') == '1'
LN_GOC = 'phap-lanh/108-loi-nguyen/'
LN_KHUNG = json.loads((LN_DIR / 'khung.json').read_text(encoding='utf-8'))
LN_DS = json.loads((LN_DIR / 'loi-nguyen.json').read_text(encoding='utf-8'))['loi_nguyen']
LN_CHUONG = {c['id']: c for c in LN_KHUNG['chuong']}
LN_NHOM = {g['id']: dict(g, chuong=c['id']) for c in LN_KHUNG['chuong'] for g in c['nhom']}
LN_HC = {h['id']: h['name'] for h in LN_KHUNG['hoan_canh']}
# Nhãn hoàn cảnh là đề xuất: chỉ hiện trên web khi Thầy duyệt (khung.json "hoan_canh_da_duyet": true) hoặc khi xem thử trên máy.
LN_HC_HIEN = bool(LN_KHUNG.get('hoan_canh_da_duyet')) or LN_XEM_THU
LN_THIEU_MAU = re.compile(r'Đang biên soạn|\[|\]|TODO|lorem|xxx|\?\?|…{2,}', re.I)


def ln_kiem_tra():
    """Cổng kiểm tra dữ liệu: sai là dừng build, không sinh trang hỏng."""
    loi = []
    if len(LN_DS) != 108:
        loi.append(f'cần 108 bản ghi, đang có {len(LN_DS)}')
    if len(LN_KHUNG['chuong']) != 3 or len(LN_NHOM) != 9:
        loi.append('khung phải có 3 chương, 9 nhóm')
    id_, slug_, loi_nguyen_ = set(), set(), {}
    for i, r in enumerate(LN_DS, 1):
        n = r.get('number')
        if n != i:
            loi.append(f'bản ghi thứ {i} có number={n} (sai thứ tự)')
        if r.get('id') != f'LN{i:03d}':
            loi.append(f'số {i}: id phải là LN{i:03d}, đang là {r.get("id")}')
        if r.get('id') in id_:
            loi.append(f'trùng id {r.get("id")}')
        id_.add(r.get('id'))
        s = r.get('slug') or ''
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s):
            loi.append(f'số {i}: slug "{s}" chỉ được có chữ thường không dấu, số và gạch nối')
        if s in slug_:
            loi.append(f'trùng slug {s}')
        slug_.add(s)
        c_dung = ('than', 'tam', 'tri')[(i - 1) // 36]
        g_dung = f'{c_dung}-{(i - 1) % 36 // 12 + 1}'
        if r.get('chapter') != c_dung or r.get('group') != g_dung:
            loi.append(f'số {i}: phải thuộc {c_dung}/{g_dung}, đang ghi {r.get("chapter")}/{r.get("group")}')
        for h in r.get('situations', []):
            if h not in LN_HC:
                loi.append(f'số {i}: hoàn cảnh lạ "{h}"')
        for k in ('voice', 'nature'):
            f = (r.get('audio') or {}).get(k, '')
            if f and not re.fullmatch(r'am-thanh/loi-nguyen/[a-z0-9-]+\.(mp3|m4a|ogg)', f):
                loi.append(f'số {i}: đường dẫn audio.{k} "{f}" phải dạng am-thanh/loi-nguyen/ten-file.mp3')
        if r.get('published'):
            for k in ('title', 'prayer', 'practice'):
                if not (r.get(k) or '').strip():
                    loi.append(f'số {i} đã bật published nhưng thiếu {k}')
            for k in ('title', 'label', 'prayer', 'reflection', 'practice'):
                if LN_THIEU_MAU.search(r.get(k) or ''):
                    loi.append(f'số {i}: trường {k} còn chữ mẫu / chỗ trống, chưa được đăng')
            p = (r.get('prayer') or '').strip()
            if p and p in loi_nguyen_:
                loi.append(f'số {i}: nội dung lời nguyện trùng số {loi_nguyen_[p]}')
            loi_nguyen_[p] = i
    if loi:
        raise SystemExit('108 Lời nguyện, dữ liệu chưa đúng:\n  - ' + '\n  - '.join(loi))


ln_kiem_tra()
LN_HIEN = [r for r in LN_DS if r.get('published')]  # chỉ bản ghi đã đăng mới có trang riêng


def ln_audio(r):
    """Chỉ nhận file audio có thật trong site/assets/; chưa có file thì coi như chưa có audio."""
    ra = {}
    for k in ('voice', 'nature'):
        f = (r.get('audio') or {}).get(k, '')
        if f and (SITE / 'assets' / f).is_file():
            ra[k] = '/assets/' + f
    return ra


def ln_e(x):
    return _html_ln.escape(x or '', quote=True)


def ln_bo_dau(x):
    x = (x or '').replace('đ', 'd').replace('Đ', 'D')
    return ''.join(c for c in _ud_ln.normalize('NFD', x) if _ud_ln.category(c) != 'Mn').lower()


def ln_url(r):
    return f"/{LN_GOC}{r['slug']}/"


def ln_hc_cua(r):
    return [h for h in r.get('situations', []) if h in LN_HC] if LN_HC_HIEN else []


DUONG['phap-lanh/108-loi-nguyen.html'] = LN_GOC
TEN_DUONG[LN_GOC] = 'Nguyện lành'
for _k, _t in (('thu-vien', 'Thư viện 108'), ('nhat-ky', 'Nhật ký và hành trình')):
    DUONG[f'phap-lanh/108-loi-nguyen/{_k}.html'] = f'{LN_GOC}{_k}/'
    TEN_DUONG[f'{LN_GOC}{_k}/'] = _t
for _r in LN_HIEN:
    DUONG[f"phap-lanh/108-loi-nguyen/{_r['slug']}.html"] = f"{LN_GOC}{_r['slug']}/"
    TEN_DUONG[f"{LN_GOC}{_r['slug']}/"] = f"Lời nguyện {_r['number']:03d}"
# Nhật ký là trang riêng tư trên máy: không lập chỉ mục. Khi chưa có bản ghi nào đăng thì cả phân hệ chưa lập chỉ mục.
KHONG_CHI_MUC.add('phap-lanh/108-loi-nguyen/nhat-ky.html')
NOINDEX_THEM = {'phap-lanh/108-loi-nguyen/nhat-ky.html', 'hv-tam.html', 'pl-tam.html', 'cd-tam.html', 'kg-tam.html', 'nyd-tam.html', 'sk-thu-vien.html'}
KHONG_CHI_MUC |= {'hv-tam.html', 'pl-tam.html', 'cd-tam.html', 'kg-tam.html', 'nyd-tam.html', 'sk-thu-vien.html'}
if not LN_HIEN:
    CHO_HOAN_THIEN |= {'phap-lanh/108-loi-nguyen.html', 'phap-lanh/108-loi-nguyen/thu-vien.html'}
    KHONG_CHI_MUC |= CHO_HOAN_THIEN
ANH_OG['phap-lanh/108-loi-nguyen.html'] = 'phap-lanh/loi-tinh-thuc.jpg'
ANH_OG['phap-lanh/108-loi-nguyen/thu-vien.html'] = 'phap-lanh/loi-tinh-thuc.jpg'
for _r in LN_HIEN:
    ANH_OG[f"phap-lanh/108-loi-nguyen/{_r['slug']}.html"] = 'phap-lanh/loi-tinh-thuc.jpg'
HAT_NGAN['Nguyện lành'] = ('hat', 'Nguyện lành')


def ln_du_lieu():
    """Dữ liệu gọn cho trình duyệt (chỉ bản đã đăng): trang chủ phân hệ và trang nhật ký tải khi cần."""
    return {'nhom': {k: v['name'] for k, v in LN_NHOM.items()}, 'hc': LN_HC if LN_HC_HIEN else {},
            'ds': [{'id': r['id'], 'n': r['number'], 'u': ln_url(r), 't': r['title'], 'l': r.get('label', ''), 'c': r['chapter'],
                    'g': r['group'], 'p': r['prayer'], 'h': r['practice'], 'hc': ln_hc_cua(r)} for r in LN_HIEN]}


LN_CSS = '<link rel="stylesheet" href="/assets/loi-nguyen.css">'
LN_JS = '<script src="/assets/loi-nguyen.js" defer></script>'


def ln_nav():
    ds = [('/phap-lanh/108-loi-nguyen/', 'Tổng quan'), ('/phap-lanh/108-loi-nguyen/#hom-nay', 'Hôm nay'),
          ('/phap-lanh/108-loi-nguyen/thu-vien/', 'Thư viện 108'), ('/phap-lanh/108-loi-nguyen/nhat-ky/', 'Nhật ký')]
    return '<nav class="ln-nav" aria-label="Nguyện lành"><div class="khung">' + ''.join(f'<a href="{h}">{t}</a>' for h, t in ds) + '</div></nav>'


def ln_the(r, nho=False):
    """Thẻ lời nguyện trong thư viện (máy chủ sinh sẵn, JS chỉ lọc)."""
    g = LN_NHOM[r['group']]
    tim = ln_bo_dau(' '.join([str(r['number']), r['title'], r.get('label', ''), r['prayer'], r['practice'], ' '.join(r.get('tags', [])),
                              g['name'], LN_CHUONG[r['chapter']]['name'], ' '.join(LN_HC[h] for h in ln_hc_cua(r))]))
    return (f'<li class="ln-the" data-id="{r["id"]}" data-c="{r["chapter"]}" data-g="{r["group"]}" data-hc="{" ".join(ln_hc_cua(r))}" data-tim="{ln_e(tim)}">'
            f'<a href="{ln_url(r)}"><span class="ln-the__so">{r["number"]:02d}</span>'
            f'<span class="ln-the__than"><small>{ln_e(r.get("label") or g["name"])}</small><b>{ln_e(r["title"])}</b>'
            + ('' if nho else f'<span class="ln-the__trich">{ln_e(r["prayer"])}</span>')
            + '</span><i class="ln-dau" aria-hidden="true"></i></a></li>')


def ln_loi_ket():
    k = LN_KHUNG['loi_ket']
    return (f'<section class="pl-band ln-ket" id="nguyen-tro-ve" aria-labelledby="ln-ket-tieu"><div class="khung pl-hep">'
            f'<p class="nho" style="text-align:center">Lời nguyện khép lại</p><h2 class="ln-ket__tieu" id="ln-ket-tieu">{ln_e(k["title"])}</h2>'
            + ''.join(f'<p>{ln_e(x)}</p>' for x in k['doan'])
            + '<p class="ln-ket__bon">' + '<br>'.join(ln_e(x) for x in k['ket']) + '</p>'
            + f'<p class="ln-ket__ky">{ln_e(k["ky"])}</p></div></section>')


def ln_hc_khoi(lien_ket=True):
    if not LN_HC_HIEN:
        return '<p class="pl-ghi giua">Bạn tìm lời nguyện mình cần bằng ô tìm kiếm trong Thư viện 108.</p>'
    dem = {h: sum(1 for r in LN_HIEN if h in ln_hc_cua(r)) for h in LN_HC}
    return '<div class="ln-hc">' + ''.join(
        f'<a class="pl-chip" href="/phap-lanh/108-loi-nguyen/thu-vien/?hc={h}">{ln_e(t)} <small>{dem[h]}</small></a>' for h, t in LN_HC.items() if dem[h]) + '</div>'


def ln_tong_quan():
    chuong = ''
    for c in LN_KHUNG['chuong']:
        nhom = ''.join(f'<li><a href="/phap-lanh/108-loi-nguyen/thu-vien/?nhom={g["id"]}"><span>Nhóm {g["number"]}</span>{ln_e(g["name"])}'
                       f'<small>{g["from"]:02d}–{g["to"]:02d}</small></a></li>' for g in c['nhom'])
        chuong += (f'<article class="ln-chuong" data-chuong="{c["id"]}">{bt(c["icon"], "bt ln-chuong__bt")}'
                   f'<p class="ln-chuong__so"><b>36</b> {ln_e(c["dong_tu"])} · Chương {c["so_la_ma"]}</p>'
                   f'<h3><a href="/phap-lanh/108-loi-nguyen/thu-vien/?chuong={c["id"]}">{ln_e(c["name"])}</a></h3>'
                   f'<p class="ln-chuong__phu">{ln_e(c["noi_dung"])}</p><ol class="ln-chuong__nhom">{nhom}</ol></article>')
    hat = ''.join(f'<a href="{ln_url(r)}" data-id="{r["id"]}" title="{r["number"]:02d} · {ln_e(r["title"])}">{r["number"]}</a>' for r in LN_HIEN)
    return f'''
<div class="pl-dem"></div>
{pl_nav('../', 'phap-lanh/108-loi-nguyen.html')}
<div data-ln-trang="tong-quan">
<section class="pl-band ln-mo"><div class="khung pl-hep" style="text-align:center">
  <p class="so-muc" style="justify-content:center"><b>108</b><i></i>Pháp Lành</p>
  <h1 class="pl-h2 ln-h1">{ln_e(LN_KHUNG['tieu_de'])}</h1>
  <p class="ln-khau-hieu">{ln_e(LN_KHUNG['mo_dau']['tieu_de'])}</p>
  <p class="pl-dan" style="margin-inline:auto">{ln_e(LN_KHUNG['mo_dau']['cau'])}</p>
  <div class="nhom-nut" style="justify-content:center">
    <a class="nut" href="#hom-nay">Lời nguyện hôm nay</a>
    <a class="nut vien" href="/phap-lanh/108-loi-nguyen/thu-vien/">Thư viện 108</a>
  </div>
  <ol class="ln-buoc" aria-label="Hành trình trở về">{''.join(f'<li><b>{ln_e(b["ten"])}</b><span>{ln_e(b["mo_ta"])}</span></li>' for b in LN_KHUNG['hanh_trinh_tro_ve'])}</ol>
  <p class="pl-ghi">{ln_e(LN_KHUNG['hanh_trinh_ghi'])}</p>
</div></section>
{ln_nav()}
<section class="pl-band ln-hom-nay" id="hom-nay" aria-labelledby="ln-hn-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-hn-tieu"><i></i>Lời nguyện hôm nay<i></i></h2>
  <div class="ln-hn" data-ln-hom-nay aria-live="polite">
    <p class="ln-hn__ngay" data-ln-ngay>&nbsp;</p>
    <p class="ln-hn__so">&nbsp;</p><h3 class="ln-hn__ten">&nbsp;</h3><p class="ln-hn__loi">Đang mở lời nguyện của ngày hôm nay…</p>
    <noscript><p class="pl-ghi">Trình duyệt đang tắt JavaScript. Bạn vào <a href="/phap-lanh/108-loi-nguyen/thu-vien/">Thư viện 108</a> để đọc.</p></noscript>
  </div>
  <p class="pl-ghi giua">Mỗi ngày một lời nguyện, giống nhau cho mọi người trong cùng một ngày.</p>
</div></section>
<section class="pl-band pl-rung" id="ba-chuong" aria-labelledby="ln-bc-tieu"><div class="khung">
  <h2 class="pl-tieu" id="ln-bc-tieu"><i></i>Ba hành trình Thân · Tâm · Trí<i></i></h2>
  <div class="ln-ba-chuong">{chuong}</div>
</div></section>
<section class="pl-band" id="hoan-canh" aria-labelledby="ln-hc-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-hc-tieu"><i></i>Tìm theo hoàn cảnh<i></i></h2>
  <p class="pl-dan giua" style="margin-inline:auto">Bạn không cần đi từ số 01 đến số 108. Hãy tìm lời nguyện mình đang cần.</p>
  {ln_hc_khoi()}
</div></section>
<section class="pl-band pl-rung" id="thu-vien" aria-labelledby="ln-tv-tieu"><div class="khung">
  <h2 class="pl-tieu" id="ln-tv-tieu"><i></i>Thư viện 108<i></i></h2>
  <p class="pl-ghi giua">Chạm một số để đọc. Hạt sáng là lời nguyện bạn đã đọc trên máy này.</p>
  <nav class="ln-hat" aria-label="108 lời nguyện theo số">{hat}</nav>
  <p class="giua" style="margin-top:22px"><a class="nut vien" href="/phap-lanh/108-loi-nguyen/thu-vien/">Mở thư viện, lọc và tìm kiếm</a></p>
</div></section>
<section class="pl-band" id="cua-toi" aria-labelledby="ln-ct-tieu"><div class="khung">
  <h2 class="pl-tieu" id="ln-ct-tieu"><i></i>Của riêng bạn<i></i></h2>
  <div class="ln-cua-toi">
    <div class="ln-o"><h3>Tiếp tục thực hành</h3><div data-ln-tiep><p class="pl-ghi">Bạn chưa mở lời nguyện nào trên máy này.</p></div></div>
    <div class="ln-o"><h3>Nhật ký gần đây</h3><div data-ln-nk-gan><p class="pl-ghi">Chưa có trang nhật ký nào.</p></div></div>
    <div class="ln-o"><h3>Lời nguyện yêu thích</h3><div data-ln-yt><p class="pl-ghi">Chưa có lời nguyện yêu thích.</p></div></div>
  </div>
  <p class="pl-ghi giua">Những điều này chỉ lưu trên thiết bị của bạn, không gửi lên máy chủ. <a href="/phap-lanh/108-loi-nguyen/nhat-ky/">Mở nhật ký và hành trình →</a></p>
</div></section>
{ln_loi_ket()}
</div>
<script type="application/json" id="ln-du-lieu">{json.dumps(ln_du_lieu(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')}</script>
{LN_JS}
'''


def ln_thu_vien():
    chuong = ''.join(f'<button type="button" class="pl-chip" data-loc-c="{c["id"]}" aria-pressed="false">{ln_e(c["name"].replace("Tỉnh thức với ", ""))}</button>' for c in LN_KHUNG['chuong'])
    nhom = ''.join(f'<option value="{g["id"]}">Nhóm {g["number"]} · {ln_e(g["name"])}</option>' for g in LN_NHOM.values())
    hc = ''.join(f'<option value="{h}">{ln_e(t)}</option>' for h, t in LN_HC.items()) if LN_HC_HIEN else ''
    return f'''
<div class="pl-dem"></div>
{pl_nav('../../', 'phap-lanh/108-loi-nguyen.html')}
{ln_nav()}
<section class="pl-band" data-ln-trang="thu-vien"><div class="khung">
  <h1 class="pl-h2 giua">Thư viện 108 lời nguyện</h1>
  <form class="ln-loc" role="search" onsubmit="return false">
    <label class="ln-loc__tim"><span class="an">Tìm lời nguyện</span><input type="search" id="ln-tim" placeholder="Tìm: ngủ, giận, biết ơn, cha mẹ…" autocomplete="off"></label>
    <div class="pl-chips ln-loc__chuong" role="group" aria-label="Lọc theo chương"><button type="button" class="pl-chip" data-loc-c="" aria-pressed="true">Tất cả</button>{chuong}</div>
    <div class="ln-loc__hang">
      <label><span>Nhóm</span><select id="ln-nhom"><option value="">Cả 9 nhóm</option>{nhom}</select></label>
      {f'<label><span>Hoàn cảnh</span><select id="ln-hc"><option value="">Mọi hoàn cảnh</option>{hc}</select></label>' if hc else ''}
      <label class="ln-loc__yt"><input type="checkbox" id="ln-chi-yt"> Chỉ lời nguyện yêu thích</label>
    </div>
  </form>
  <p class="ln-dem" data-ln-dem aria-live="polite">{len(LN_HIEN)} lời nguyện</p>
  <ol class="ln-luoi" data-ln-luoi>{''.join(ln_the(r) for r in LN_HIEN)}</ol>
  <p class="ln-rong" data-ln-rong hidden>Chưa tìm thấy lời nguyện phù hợp. Bạn thử bỏ bớt bộ lọc hoặc gõ từ khác.</p>
  <p class="giua"><button type="button" class="nut vien" data-ln-them hidden>Xem thêm</button></p>
</div></section>
{LN_JS}
'''


def ln_chi_tiet(r):
    i = LN_HIEN.index(r)
    truoc, sau = (LN_HIEN[i - 1] if i else None), (LN_HIEN[i + 1] if i + 1 < len(LN_HIEN) else None)
    g, c = LN_NHOM[r['group']], LN_CHUONG[r['chapter']]
    au = ln_audio(r)
    if au:
        chon = ''.join(f'<label><input type="radio" name="ln-ban" value="{k}" data-src="{v}"{" checked" if j == 0 else ""}> {t}</label>'
                       for j, (k, v, t) in enumerate((k, au[k], t) for k, t in (('voice', 'Giọng đọc'), ('nature', 'Giọng đọc · âm thanh thiên nhiên')) if k in au))
        audio = (f'<div class="ln-audio" data-ln-audio><div class="ln-audio__chon" role="radiogroup" aria-label="Chọn bản nghe">{chon}</div>'
                 f'<audio controls preload="none" src="{next(iter(au.values()))}"></audio><p class="ln-audio__loi" data-ln-audio-loi hidden>Chưa mở được bản ghi âm. Bạn thử lại sau nhé.</p></div>')
    else:
        audio = '<div class="ln-audio ln-audio--chua"><button type="button" class="ln-nut" disabled aria-disabled="true">▶ Nghe</button><span class="pl-ghi">Bản đọc giọng Quý Nhơn đang được thu âm.</span></div>'
    hc = ''.join(f'<a class="pl-chip" href="/phap-lanh/108-loi-nguyen/thu-vien/?hc={h}">{ln_e(LN_HC[h])}</a>' for h in ln_hc_cua(r))
    ld = {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': f"{r['number']:02d} · {r['title']}", 'inLanguage': 'vi',
          'text': r['prayer'], 'position': r['number'], 'url': f"{WEB}{ln_url(r)}",
          'isPartOf': {'@type': 'CreativeWorkSeries', 'name': LN_KHUNG['tieu_de'], 'url': f'{WEB}/{LN_GOC}'},
          'author': {'@type': 'Person', 'name': 'Nguyễn Quý Nhơn', 'alternateName': 'Đức Nghiêm Trí'}}
    return f'''
<div class="pl-dem"></div>
{pl_nav('../../', 'phap-lanh/108-loi-nguyen.html')}
{ln_nav()}
<article class="pl-band ln-ct" data-ln-trang="chi-tiet" data-id="{r['id']}" data-so="{r['number']}" data-ten="{ln_e(r['title'])}" data-u="{ln_url(r)}"><div class="khung pl-hep">
  <div class="ln-thiep">
    <p class="ln-thiep__dau">Đức Nghiêm Trí · Lời nguyện {r['number']:03d}{f' · {ln_e(r.get("label"))}' if r.get('label') else ''}</p>
    <h1 class="ln-ct__ten">{ln_e(r['title'])}</h1>
    <p class="ln-ct__nhom"><a href="/phap-lanh/108-loi-nguyen/thu-vien/?chuong={c['id']}">{ln_e(c['name'])}</a> · <a href="/phap-lanh/108-loi-nguyen/thu-vien/?nhom={g['id']}">Nhóm {g['number']}. {ln_e(g['name'])}</a></p>
    <section class="ln-thiep__khoi" aria-labelledby="ln-loi-tieu"><h2 id="ln-loi-tieu">Lời nguyện</h2><blockquote class="ln-ct__loi"><p>{ln_e(r['prayer'])}</p></blockquote></section>
    <section class="ln-thiep__khoi" aria-labelledby="ln-nghe-tieu"><h2 id="ln-nghe-tieu">Lắng nghe lời nguyện</h2>{audio}</section>
    {f'<section class="ln-thiep__khoi ln-ct__lang" aria-labelledby="ln-lang-tieu"><h2 id="ln-lang-tieu">Lặng một chút…</h2><p>{ln_e(r["reflection"])}</p></section>' if r.get('reflection') else ''}
    <section class="ln-thiep__khoi ln-ct__hanh" aria-labelledby="ln-hanh-tieu"><h2 id="ln-hanh-tieu">Một việc nhỏ hôm nay</h2><p>{ln_e(r['practice'])}</p></section>
  </div>
  {f'<div class="pl-chips ln-ct__hc" aria-label="Hoàn cảnh">{hc}</div>' if hc else ''}
  <div class="ln-hd" role="group" aria-label="Đánh dấu của bạn">
    <button type="button" class="ln-nut" data-ln-tt="doc" aria-pressed="false"><span aria-hidden="true">◎</span> Đã đọc</button>
    <button type="button" class="ln-nut" data-ln-tt="nghe" aria-pressed="false"><span aria-hidden="true">♪</span> Đã lắng nghe</button>
    <button type="button" class="ln-nut" data-ln-tt="hanh" aria-pressed="false"><span aria-hidden="true">✓</span> Đã thực hành</button>
  </div>
  <div class="ln-hd ln-hd--phu">
    <button type="button" class="ln-nut" data-ln-yeu aria-pressed="false"><span aria-hidden="true">♡</span> <span data-chu>Yêu thích</span></button>
    <a class="ln-nut" href="/phap-lanh/108-loi-nguyen/nhat-ky/?ln={r['id']}#viet"><span aria-hidden="true">✎</span> Ghi nhật ký</a>
    <button type="button" class="ln-nut" data-ln-chia-se><span aria-hidden="true">↗</span> Chia sẻ</button>
  </div>
  <p class="pl-ghi giua">Bạn tự đánh dấu khi thấy phù hợp. Mọi đánh dấu chỉ lưu trên thiết bị này.</p>
  <nav class="ln-ct__di" aria-label="Lời nguyện trước và sau">
    {f'<a href="{ln_url(truoc)}" rel="prev">← {truoc["number"]:02d} · {ln_e(truoc["title"])}</a>' if truoc else '<span></span>'}
    {f'<a href="{ln_url(sau)}" rel="next">{sau["number"]:02d} · {ln_e(sau["title"])} →</a>' if sau else f'<a href="/phap-lanh/108-loi-nguyen/#nguyen-tro-ve">Lời nguyện khép lại →</a>'}
  </nav>
</div></article>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{LN_JS}
'''


def ln_nhat_ky():
    return f'''
<div class="pl-dem"></div>
{pl_nav('../../', 'phap-lanh/108-loi-nguyen.html')}
{ln_nav()}
<div data-ln-trang="nhat-ky">
<section class="pl-band"><div class="khung pl-hep">
  <h1 class="pl-h2 giua">Nhật ký và hành trình</h1>
  <p class="ln-rieng" data-ln-rieng><b>Riêng tư trên máy này.</b> Nhật ký, đánh dấu và yêu thích chỉ lưu trong trình duyệt của bạn, không gửi lên máy chủ và không tự đồng bộ sang điện thoại hay máy tính khác. Muốn chuyển máy, bạn dùng nút Xuất bản sao lưu ở cuối trang.</p>
  <p class="ln-canh" data-ln-khong-luu hidden>Trình duyệt này đang không cho lưu dữ liệu (có thể do chế độ ẩn danh). Bạn vẫn ghi được, nhưng mọi thứ sẽ mất khi đóng trang. Hãy xuất bản sao lưu trước khi rời đi.</p>
</div></section>
<section class="pl-band pl-rung" id="hanh-trinh" aria-labelledby="ln-ht-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-ht-tieu"><i></i>Hành trình của bạn<i></i></h2>
  <div class="ln-so" data-ln-so>
    <div><b data-so="doc">0</b><span>lời nguyện đã đọc</span></div>
    <div><b data-so="nghe">0</b><span>lời nguyện đã lắng nghe</span></div>
    <div><b data-so="hanh">0</b><span>lời nguyện đã thực hành</span></div>
  </div>
  <h3 class="ln-h3">Những ngày thực hành gần đây</h3>
  <ol class="ln-lich" data-ln-lich><li class="pl-ghi">Chưa có ngày nào. Khi bạn đánh dấu ở trang lời nguyện, ngày đó sẽ hiện ở đây.</li></ol>
  <p class="pl-ghi">Không có điểm số, không xếp hạng. Đây chỉ là sổ ghi nhớ cho riêng bạn.</p>
</div></section>
<section class="pl-band" id="viet" aria-labelledby="ln-viet-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-viet-tieu"><i></i><span data-ln-form-tieu>Viết nhật ký</span><i></i></h2>
  <form class="ln-form" data-ln-form autocomplete="off">
    <input type="hidden" name="ma">
    <label><span>Lời nguyện liên quan</span><select name="ln" data-ln-chon-ln><option value="">Không gắn lời nguyện</option></select></label>
    <label><span>Cảm nhận hiện tại</span><input name="cam_nhan" maxlength="200" placeholder="Một vài chữ: bình an, mệt, biết ơn…"></label>
    <label><span>Nội dung quán chiếu</span><textarea name="quan_chieu" rows="4" maxlength="4000"></textarea></label>
    <label><span>Điều muốn thay đổi</span><textarea name="thay_doi" rows="2" maxlength="2000"></textarea></label>
    <label><span>Ghi chú cá nhân</span><textarea name="ghi_chu" rows="2" maxlength="2000"></textarea></label>
    <div class="nhom-nut"><button class="nut" type="submit" data-ln-luu>Lưu nhật ký</button><button class="nut vien" type="button" data-ln-huy hidden>Hủy sửa</button></div>
  </form>
</div></section>
<section class="pl-band pl-rung" id="so-nhat-ky" aria-labelledby="ln-snk-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-snk-tieu"><i></i>Sổ nhật ký<i></i></h2>
  <label class="ln-loc-nk"><span>Lọc theo lời nguyện</span><select data-ln-loc-nk><option value="">Tất cả trang nhật ký</option></select></label>
  <div data-ln-ds-nk><p class="pl-ghi">Chưa có trang nhật ký nào.</p></div>
</div></section>
<section class="pl-band" id="yeu-thich" aria-labelledby="ln-yt-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-yt-tieu"><i></i>Lời nguyện yêu thích<i></i></h2>
  <div data-ln-ds-yt><p class="pl-ghi">Chưa có lời nguyện yêu thích.</p></div>
</div></section>
<section class="pl-band pl-rung" id="du-lieu" aria-labelledby="ln-dl-tieu"><div class="khung pl-hep">
  <h2 class="pl-tieu" id="ln-dl-tieu"><i></i>Dữ liệu của bạn<i></i></h2>
  <p class="pl-dan">Xuất bản sao lưu thành một tệp JSON để cất giữ hoặc chuyển sang máy khác. Nhập lại tệp đó để khôi phục; dữ liệu đang có trên máy được giữ, chỉ thêm phần còn thiếu.</p>
  <div class="nhom-nut">
    <button class="nut vien" type="button" data-ln-xuat>Xuất bản sao lưu</button>
    <label class="nut vien ln-nhap">Nhập bản sao lưu<input type="file" accept="application/json,.json" data-ln-nhap hidden></label>
    <button class="nut vien ln-nut-xoa" type="button" data-ln-xoa-het>Xóa toàn bộ dữ liệu</button>
  </div>
</div></section>
</div>
<dialog class="ln-hoi" data-ln-hoi aria-labelledby="ln-hoi-tieu">
  <form method="dialog">
    <h2 id="ln-hoi-tieu" data-ln-hoi-tieu>Xác nhận</h2>
    <p data-ln-hoi-chu></p>
    <div class="nhom-nut"><button class="nut vien" value="khong">Không</button><button class="nut ln-nut-xoa" value="co" data-ln-hoi-co>Đồng ý xóa</button></div>
  </form>
</dialog>
<script type="application/json" id="ln-du-lieu">{json.dumps(ln_du_lieu(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')}</script>
{LN_JS}
'''


def ln_mo_ta(r):
    p = r['prayer']
    return (p if len(p) <= 155 else p[:p.rfind(' ', 0, 150)] + '…').replace('"', '&quot;')


LN_PAGES = [
    ('phap-lanh/108-loi-nguyen.html', 'Nguyện lành · Thực hành · Đức Nghiêm Trí',
     'Mỗi ngày một lời nguyện để trở về hiện tại, chăm sóc thân, hiểu lòng mình và sống bằng trí tuệ: 108 lời nguyện trong ba chương Thân, Tâm, Trí.', ln_tong_quan(), '../'),
    ('phap-lanh/108-loi-nguyen/thu-vien.html', 'Thư viện 108 lời nguyện · Thân, Tâm, Trí · Đức Nghiêm Trí',
     'Đọc 108 lời nguyện tỉnh thức theo chương, nhóm và hoàn cảnh. Tìm lời nguyện bạn đang cần cho buổi sáng, công việc, gia đình, trước khi ngủ.', ln_thu_vien(), '../../'),
    ('phap-lanh/108-loi-nguyen/nhat-ky.html', 'Nhật ký và hành trình · Nguyện lành · Đức Nghiêm Trí',
     'Nhật ký cá nhân và hành trình thực hành 108 lời nguyện, lưu riêng trên thiết bị của bạn.', ln_nhat_ky(), '../../'),
] + [(f"phap-lanh/108-loi-nguyen/{r['slug']}.html", f"{r['number']:02d} · {r['title']} · Nguyện lành · Đức Nghiêm Trí", ln_mo_ta(r), ln_chi_tiet(r), '../../')
     for r in LN_HIEN]
LN_TEN = {t for t, *_ in LN_PAGES}

# ================= CẤU TRÚC V2 (Thầy duyệt 11/12/2026) =================
# Tên hiển thị trên breadcrumb theo menu V2. Địa chỉ giữ nguyên.
TEN_DUONG.update({
    'khong-gian/ve-nha/': 'Về nhà – Hiểu mình', 'khong-gian/triet-ly/': 'Triết lý Sức khỏe Tỉnh thức Việt',
    'khong-gian/thong-diep-nhan-sinh/': 'Chiêm nghiệm', 'khong-gian/bieu-tuong-y-nghia/': 'Biểu tượng và ý nghĩa',
    'khong-gian/hanh-trinh/': 'Người khởi xướng', 'khong-gian/den-minh-tam/': 'Đèn Minh Tâm',
    'phap-lanh/tim/': 'Hôm nay bạn cần gì?', 'phap-lanh/phap-lanh-tu-tap/': '108 Pháp lành', LN_GOC: '108 Nguyện lành', HDD_GOC: '108 Huyệt lành',
    'phap-lanh/moi-ngay/': 'Một ngày tỉnh thức', 'phap-lanh/an-toan/': 'An toàn thực hành', 'phap-lanh/lo-trinh/': 'Bản đồ thực hành',
    'nhan-y-dao/cham-soc-suc-khoe/': 'Chăm sóc sức khỏe', 'nhan-y-dao/san-pham/': 'Thảo dược và sản phẩm', 'nhan-y-dao/tri-thuc/': 'Thư viện',
    'nhan-y-dao/triet-ly-nhan-y-dao/': 'Nền tảng nghề · Nhân Y Đạo',
    'hoc-vien/sach-va-tai-lieu/': 'Tài liệu học tập', 'hoc-vien/dang-ky-hoc/': 'Đăng ký khóa học', 'hoc-vien/khoa-hoc-online/': 'Khóa học',
    'cong-dong/nhat-ky/': 'Nhật ký đồng hành', 'dang-ky/': 'Thành viên', 'dat-lich/': 'Đặt lịch chăm sóc',
})
for _k in ('nhan-y-dao/cham-soc/', 'nhan-y-dao/thu-vien/'):
    TEN_DUONG.pop(_k, None)
# Trang công khai nhưng là trang cá nhân hoặc còn khối trống: ẩn khỏi Google (vẫn mở được)
NOINDEX_THEM |= {'phap-lanh/108-huyet/the-nho.html', 'phap-lanh/108-huyet/tien-do.html'}
# Hai trang trùng đã gộp (chuyển 301 về trang gốc): ngừng sinh trang, biến nội dung vẫn để trong build.py
BO_TRANG_V2 = {'sk-cham-soc.html', 'sk-thu-vien.html'}
TIEU_DE_V2 = {
    'phap-lanh/tim.html': 'Hôm nay bạn cần gì? · Thực hành · Đức Nghiêm Trí',
    'pl-phap.html': '108 Pháp lành · Chín nhóm thực hành · Đức Nghiêm Trí',
    'phap-lanh/lo-trinh.html': 'Bản đồ thực hành · Đức Nghiêm Trí',
    'sk-san-pham.html': 'Sản phẩm dưỡng sinh · Rượu xoa bóp, Đường mía, Siro Atiso đỏ',
    'tinh-thuc/thu-vien.html': 'Thư viện · Bài đọc hiểu mình và tự chăm sóc · Đức Nghiêm Trí',
    'hv-sach.html': 'Tài liệu học tập · Học viện · Đức Nghiêm Trí',
    'hv-dang-ky.html': 'Đăng ký khóa học · Đức Nghiêm Trí',
    'dang-ky.html': 'Thành viên · Cộng đồng Sức khỏe Tỉnh thức · Đức Nghiêm Trí',
}

# ===== 84 ASANA YOGA · SỨC KHỎE TỈNH THỨC (Thầy giao 11/12/2026, Master Prompt 01 + 02) =====
# Dữ liệu NGOÀI mã: noi-dung/84-asana/asana.json = 84 bản ghi gốc JP-001…JP-084 (danh mục Thầy gửi theo phụ lục Bühnemann 2007).
# Đọc noi-dung/84-asana/HUONG-DAN.md. Sửa dữ liệu không cần sửa giao diện.
# Công khai: tên + mã + ghi chú nguồn của cả 84 tư thế hiện trong thư viện (danh mục Thầy đã cung cấp).
# Hồ sơ riêng chỉ sinh khi đủ as_thieu() (published + xác minh hình thái + phân loại + an toàn + người duyệt).
# Chế độ Chuyên môn chỉ hiện khi professional_status = published. Nhóm Thân/Tâm/Trí chỉ hiện khi classification_status = verified.
# Xem thử bản nháp trên máy (KHÔNG đưa lên web): cp -r site /tmp/xt && NQN_SITE=/tmp/xt NQN_XEM_THU=1 python3 build.py
AS_DL = json.loads((AS_DIR / 'asana.json').read_text(encoding='utf-8'))
AS_LIB = AS_DL['library']
AS_DS = sorted(AS_DL['asana'], key=lambda a: a['source_number'])
AS_XEM_THU = _os.environ.get('NQN_XEM_THU') == '1'
AS_GOC = 'phap-lanh/84-asana-yoga/'  # địa chỉ theo đặc tả kiểm toán của Thầy (11/12/2026)
AS_PUB = ('draft', 'pending_review', 'verified', 'published')
AS_MIEN = {'THAN': 'Thân', 'TAM': 'Tâm', 'TRI': 'Trí'}
AS_CAP = {'basic': 'Cơ bản', 'advanced': 'Nâng cao'}
AS_TU_THE = {'dung': 'Tư thế đứng', 'ngoi': 'Tư thế ngồi', 'nam': 'Tư thế nằm', 'dao-nguoc': 'Tư thế đảo ngược',
             'thang-bang': 'Tư thế thăng bằng', 'gap-van': 'Tư thế gập và vặn'}
AS_XM = {'dang-nghien-cuu': 'Đang nghiên cứu hình thái', 'ung-vien': 'Ứng viên thẩm định', 'da-xac-minh': 'Đã xác minh'}
AS_BS = '<span class="as-bs">Đang nghiên cứu</span>'
AS_CSS = '<link rel="stylesheet" href="/assets/asana.css">'
AS_BUOC_XM = [('b1_ten_goc', 'Kiểm tra tên gốc'), ('b2_mo_ta_van_ban', 'Tìm mô tả trong Jogapradīpikā'),
              ('b3_doi_chieu_tranh', 'Đối chiếu tranh British Library Add. 24099 (khi truy cập hợp pháp được)'),
              ('b4_hinh_thai', 'Xác định hình thái thực tế'), ('b5_yeu_cau_van_dong', 'Xác định yêu cầu vận động'),
              ('b6_cap_do', 'Đánh giá mức độ cơ bản / nâng cao'), ('b7_than_tam_tri', 'Xác định mục tiêu Thân / Tâm / Trí'),
              ('b8_an_toan', 'Thẩm định an toàn'), ('b9_bien_tap_duyet', 'Biên tập và phê duyệt')]
AS_DUNG = 'Dừng thực hành ngay khi thấy đau, chóng mặt, khó thở hoặc bất kỳ dấu hiệu bất thường nào. Không cố gắng đạt tư thế hoàn chỉnh.'

# Kiểm dữ liệu khi build (sai thì dừng, không đưa dữ liệu hỏng lên web)
assert len(AS_DS) == 84 == AS_LIB['total_asanas'], f'84 Asana: có {len(AS_DS)} bản ghi, cần đúng 84'
assert [a['source_number'] for a in AS_DS] == list(range(1, 85)), '84 Asana: source_number phải đủ 1…84, không trùng'
assert [a['id'] for a in AS_DS] == [f'JP-{n:03d}' for n in range(1, 85)], '84 Asana: id phải là JP-001…JP-084 đúng thứ tự'
assert len({a['source_name'].strip().lower() for a in AS_DS}) == 84, '84 Asana: trùng tên gốc (dị bản chưa xử lý)'
assert len({a['slug'] for a in AS_DS}) == 84 and all(re.fullmatch(r'[a-z0-9-]+', a['slug']) for a in AS_DS), '84 Asana: slug trùng hoặc sai'
_as_sk = [a['sanskrit_name'].strip().lower() for a in AS_DS if (a.get('sanskrit_name') or '').strip()]
assert len(_as_sk) == len(set(_as_sk)), '84 Asana: trùng tên Sanskrit chuẩn hóa'
for _a in AS_DS:
    assert _a['publication_status'] in AS_PUB and _a.get('professional_status', 'draft') in AS_PUB, f"84 Asana: {_a['id']} trạng thái xuất bản lạ"
    assert _a.get('primary_domain') in (None, *AS_MIEN), f"84 Asana: {_a['id']} primary_domain lạ"
    assert len(_a.get('secondary_domains') or []) <= 2 and all(x in AS_MIEN for x in _a.get('secondary_domains') or []), f"84 Asana: {_a['id']} tối đa hai nhóm hỗ trợ"
    assert all(x in AS_CAP for x in _a.get('levels') or []), f"84 Asana: {_a['id']} levels chỉ gồm basic / advanced"
    assert all(t in AS_TU_THE for t in _a.get('posture_types') or []), f"84 Asana: {_a['id']} posture_types lạ"
for _a in AS_DS:
    if _a['publication_status'] == 'published' and as_thieu(_a):
        print(f"[84 Asana] {_a['id']} ghi published nhưng còn thiếu: {', '.join(as_thieu(_a))} → CHƯA đăng")
AS_HIEN = [a for a in AS_DS if (a['publication_status'] == 'published' and not as_thieu(a)) or AS_XEM_THU]
AS_HIEN_ID = {a['id'] for a in AS_HIEN}


def _as_r(v):
    if isinstance(v, dict):
        return all(_as_r(x) for x in v.values())
    if isinstance(v, list):
        return all(_as_r(x) for x in v)
    return v in (None, '', 0, False)


def as_xm(a):
    """Tình trạng xác minh hiện trên thẻ."""
    if a.get('reconstruction_status') == 'verified' and a.get('classification_status') == 'verified':
        return 'da-xac-minh'
    return 'ung-vien' if a.get('classification_status') == 'candidate' else 'dang-nghien-cuu'


def as_phan_loai(a):
    """(nhóm chính, nhóm hỗ trợ, cấp): chỉ khi phân loại đã xác minh, không suy đoán từ tên gọi."""
    if a.get('classification_status') != 'verified':
        return None, [], []
    return a.get('primary_domain'), a.get('secondary_domains') or [], a.get('levels') or []


def as_khoa(a):
    return f"phap-lanh/84-asana/{a['slug']}.html"


DUONG['phap-lanh/84-asana.html'] = AS_GOC
TEN_DUONG[AS_GOC] = '84 Asana Yoga'
for _a in AS_HIEN:
    DUONG[as_khoa(_a)] = f"{AS_GOC}{_a['slug']}/"
    TEN_DUONG[f"{AS_GOC}{_a['slug']}/"] = f"{_a['id']} · {_a['source_name']}"
IVORY_TRANG |= {'phap-lanh/84-asana.html'} | {as_khoa(a) for a in AS_HIEN}
# Đặc tả kiểm toán của Thầy: chưa có hồ sơ được duyệt thì thư viện noindex, không vào sitemap, chưa mở cổng Thực hành/Học viện (_AS_CO_CONG)
AS_MO_CONG = _AS_CO_CONG()
if not AS_MO_CONG:
    CHO_HOAN_THIEN.add('phap-lanh/84-asana.html')
CHO_HOAN_THIEN.update(as_khoa(a) for a in AS_HIEN if AS_XEM_THU)
KHONG_CHI_MUC |= CHO_HOAN_THIEN


def as_o(v, the='p'):
    """In một ô dữ liệu; rỗng → nhãn Đang nghiên cứu."""
    if _as_r(v):
        return AS_BS
    if isinstance(v, list):
        return '<ul>' + ''.join(f'<li>{x}</li>' for x in v if x) + '</ul>'
    return f'<{the}>{v}</{the}>'


def as_nhan_xm(a):
    k = as_xm(a)
    return f'<span class="as-tt as-tt--{k}">{AS_XM[k]}</span>'


def as_the(a, goc):
    """Thẻ trong thư viện: mã, tên theo nguồn, ghi chú nguồn, tình trạng. Chỉ hồ sơ đã duyệt mới bấm mở được."""
    n = a['source_number']
    mien, phu, cap = as_phan_loai(a)
    tim = ' '.join([a['id'], a['id'].replace('-', ''), str(n), a['source_name'], a.get('sanskrit_name') or '', a.get('transliteration') or '',
                    a.get('vietnamese_name') or '', a.get('english_name') or '', a.get('name_on_painting') or '', a.get('name_in_text') or '',
                    *(a.get('alternate_names') or [])])
    nhan = (f'<span class="as-nhom as-nhom--{mien.lower()}">{AS_MIEN[mien]}</span>' if mien else '') + ''.join(
        f'<span class="as-cap">{AS_CAP[c]}</span>' for c in cap) + as_nhan_xm(a)
    anh = (a.get('images') or {})
    hinh = (f'<img src="{anh['front'] if anh['front'].startswith('/') else goc + 'assets/img/asana/' + anh['front']}" alt="{a["source_name"]}" loading="lazy" decoding="async">'
            if anh.get('front') and anh.get('image_status') == 'da-duyet' else '<span class="as-the__cho" aria-hidden="true">Chờ hình nguồn</span>')
    di = f'<p class="as-the__di">Dị bản: {", ".join(a["alternate_names"])}</p>' if a.get('alternate_names') else ''
    vi = a.get('vietnamese_name') or ''
    ruot = (f'<div class="as-the__anh">{hinh}</div><div class="as-the__chu"><p class="as-the__so">{a["id"]}</p>'
            f'<h3 class="as-the__sk">{a.get("sanskrit_name") or a["source_name"]}</h3>'
            f'{f"<p class=as-the__vi>{vi}</p>" if vi else ""}{di}<p class="as-the__nhan">{nhan}</p>')
    du_lieu = (f'data-so="{n}" data-mien="{mien or ""}" data-cap="{" ".join(cap)}" data-tu-the="{" ".join(a.get("posture_types") or [])}" '
               f'data-xm="{as_xm(a)}" data-tim="{tim}"')
    if a['id'] in AS_HIEN_ID:
        return f'<li class="as-the" {du_lieu}><a href="{goc}{as_khoa(a)}">{ruot}<span class="as-the__xem">Xem hồ sơ →</span></div></a></li>'
    return f'<li class="as-the as-the--cho" {du_lieu}>{ruot}<p class="as-the__cho">Hồ sơ đang thẩm định</p></div></li>'


AS_BA = [('THAN', 'Thân', 'Điều thân – Dưỡng thân', 'Nhận biết cơ thể, nuôi dưỡng khả năng vận động, sức mạnh, sự linh hoạt và cân bằng.',
          ['Cơ xương khớp.', 'Tư thế và trục cơ thể.', 'Sức mạnh và khả năng chịu tải.', 'Thăng bằng.', 'Phối hợp vận động.', 'Nhận biết giới hạn cơ thể.']),
         ('TAM', 'Tâm', 'An tâm – Điều tâm', 'Thông qua sự ổn định của tư thế và hơi thở tự nhiên, thực hành nhận biết trạng thái cảm xúc, thư giãn và an định.',
          ['Nhận biết cảm xúc.', 'Thư giãn cơ thể.', 'Quan sát hơi thở.', 'Nuôi dưỡng sự an định.', 'Giảm căng thẳng trong đời sống.', 'Phát triển khả năng tự quan sát.']),
         ('TRI', 'Trí', 'Minh trí – Tỉnh thức', 'Thực hành sự tập trung, nhận biết và quan sát những chuyển động của thân thể, hơi thở và tâm ý.',
          ['Khả năng chú ý.', 'Nhận thức cơ thể.', 'Quan sát.', 'Tập trung.', 'Thiền định.', 'Tự nhận thức.'])]
AS_HUONG_DAN = ['Yoga Asana là gì?', 'Chuẩn bị trước khi thực hành', 'Cách nhận biết giới hạn cơ thể', 'Nguyên tắc hít thở',
                'Cách sử dụng dụng cụ hỗ trợ', 'Cách lựa chọn tư thế phù hợp', 'Khi nào không nên tự tập?', 'Cách xây dựng thói quen thực hành']
AS_BAI_MAU = ['Thực hành nhận biết cơ thể', 'Thực hành đứng vững', 'Thực hành thư giãn', 'Thực hành ngồi tĩnh', 'Thực hành quan sát hơi thở']
AS_HLV = ['Nghiên cứu nguồn gốc Sanskrit', 'Đối chiếu văn bản cổ', 'Phân tích giải phẫu', 'Cơ sinh học', 'Phân loại vận động',
          'Phương pháp điều chỉnh', 'Phân cấp thực hành', 'Xây dựng giáo án', 'Đánh giá kỹ năng hướng dẫn']
AS_HO_SO = [('01', 'Nhận diện', 'Tên Sanskrit và phiên âm, tên Việt, mã tư liệu gốc, nguồn lịch sử.'),
            ('02', 'Hình thái', 'Hình tư thế gốc, nhìn chính diện, nhìn nghiêng, điểm tiếp xúc và vị trí khớp.'),
            ('03', 'Cấp độ cơ bản', 'Chuẩn bị, đi vào, duy trì, thoát tư thế, biến thể giảm tải.'),
            ('04', 'Cấp độ nâng cao', 'Điều kiện tiên quyết, yêu cầu vận động, kỹ thuật kiểm soát, biến thể đã xác minh.'),
            ('05', 'Thân – Tâm – Trí', 'Ứng dụng đối với Thân, Tâm và Trí.'),
            ('06', 'Giải phẫu và sinh lý', 'Cơ, xương, khớp liên quan, cơ sinh học, tác động sinh lý có căn cứ.'),
            ('07', 'An toàn', 'Đối tượng phù hợp, chống chỉ định, thận trọng, dấu hiệu cần dừng.'),
            ('08', 'Pháp lành', 'Ý nghĩa thực hành, câu hỏi tự quán chiếu, lời nhắc tỉnh thức.')]


def as_nguon_ds():
    return '<ul class="as-nguon">' + ''.join(
        f'<li><b>{s["ten"]}</b> · {s["tac_gia"]}, {s["nam"]}.{" " + s["ghi_chu"] if s.get("ghi_chu") else ""}</li>' for s in AS_DL['nguon']) + '</ul>'


def as_thu_vien_con():
    return [{'ma': s['code'], 'mien': s['domain'], 'cap': s['level'], 'ten': s['name'], 'phu': s['subtitle'], 'muc': s['goal']} for s in AS_LIB['sub_libraries']]


def as_tong_quan():
    goc = '../'
    so_cb = len([a for a in AS_HIEN if a['publication_status'] == 'published'])
    so_xm = len([a for a in AS_DS if as_xm(a) == 'da-xac-minh'])
    so_uv = len([a for a in AS_DS if as_xm(a) == 'ung-vien'])
    hang = lambda nhom, ds: (f'<div class="as-loc" role="group" aria-label="{nhom}">' + ''.join(
        f'<button type="button" class="as-loc__nut" data-nhom-loc="{nhom}" data-gia-tri="{k}" aria-pressed="{"true" if k == "" else "false"}">{t}</button>' for k, t in ds) + '</div>')
    chon = lambda ma, nhan, ds: (f'<label class="as-chon"><span>{nhan}</span><select data-chon="{ma}"><option value="">Tất cả</option>'
                                 + ''.join(f'<option value="{k}">{t}</option>' for k, t in ds) + '</select></label>')
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': '84 Asana Yoga · Sức khỏe Tỉnh thức', 'inLanguage': 'vi',
          'url': f'{WEB}/{AS_GOC}', 'isPartOf': {'@type': 'WebSite', 'name': 'Đức Nghiêm Trí · Sức khỏe Tỉnh thức Việt', 'url': WEB + '/'},
          'about': ['84 Asana Yoga', 'Yoga cổ điển', 'Jogapradīpikā'],
          'mainEntity': {'@type': 'ItemList', 'numberOfItems': 84, 'itemListElement': [
              {'@type': 'ListItem', 'position': a['source_number'], 'name': f"{a['id']} {a['source_name']}",
               **({'url': f"{WEB}/{AS_GOC}{a['slug']}/"} if a['id'] in AS_HIEN_ID and not AS_XEM_THU else {})} for a in AS_DS]}}
    xem_thu = '<p class="as-xem-thu">BẢN XEM THỬ TRÊN MÁY · có cả bản ghi nháp · không đưa lên web</p>' if AS_XEM_THU else ''
    tvc = as_thu_vien_con()
    return f'''
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{xem_thu}
<section class="as-hero" aria-labelledby="h1-trang">
  <picture><source srcset="{goc}assets/img/asana/hero.webp" type="image/webp"><img class="as-hero__anh" src="{goc}assets/img/asana/hero.jpg" alt="Sàn tập gỗ bên hiên tre, tấm thảm trải dưới nắng sớm" width="1600" height="900"></picture>
  <div class="khung as-hero__chu">
    <p class="as-hero__nho">Thực hành · Thư viện</p>
    <h1 id="h1-trang" class="as-hero__ten">84 ASANA YOGA</h1>
    <p class="as-hero__phu">SỨC KHỎE TỈNH THỨC</p>
    <p class="as-hero__mo">84 tư thế Yoga cổ điển – hành trình khám phá nghệ thuật điều thân, an tâm và khai mở trí tuệ quan sát.</p>
    <ul class="as-hero__ds"><li>84 tư thế được tuyển chọn từ tư liệu Yoga cổ điển.</li><li>03 phương diện thực hành: Thân – Tâm – Trí.</li><li>Một hành trình chăm sóc sức khỏe tỉnh thức.</li></ul>
    <div class="nhom-nut"><a class="nut" href="#thu-vien-asana">Khám phá 84 Asana</a><a class="nut vien" href="#than-tam-tri">Khám phá Thân – Tâm – Trí</a></div>
  </div>
</section>

<section class="muc as-muc" id="nguon-goc"><div class="khung as-hep">
  {tieu_muc('01', 'Nguồn gốc và di sản', 'Từ di sản Yoga cổ điển đến thực hành sức khỏe tỉnh thức', lop='chu-vua', sen=False)}
  <p>Yoga là một truyền thống thực hành lâu đời của Ấn Độ. Qua nhiều thế hệ, các tư thế Asana được lưu truyền, phát triển và diễn giải trong nhiều trường phái khác nhau.</p>
  <p>Thư viện 84 Asana của Đức Nghiêm Trí lấy bản thảo Jogapradīpikā năm 1737 làm nguồn tuyển chọn và nghiên cứu. Mỗi tư thế được giữ lại tên gọi cổ điển, đồng thời được nghiên cứu về hình thái, phương pháp thực hành và khả năng ứng dụng chăm sóc sức khỏe trong đời sống hiện đại.</p>
  <h3 class="as-h3">Nguồn tham khảo</h3>
  {as_nguon_ds()}
  <aside class="as-luu-y"><h3 class="as-h3">Lưu ý về lịch sử</h3>
    <p>84 Asana ở đây là danh mục của một truyền thống tư liệu cụ thể: văn bản Jogapradīpikā, theo phụ lục 84 tư thế trong nghiên cứu của Gudrun Bühnemann (2007). Đây không phải danh sách duy nhất, cũng không phải danh sách nguyên thủy của toàn bộ Yoga cổ đại. Các truyền thống khác nhau ghi những danh mục 84 tư thế khác nhau.</p>
    <p>Văn bản được biên soạn năm 1737; bản tranh minh họa British Library Add. 24099 được cho là khoảng năm 1830. Hai niên đại này khác nhau.</p>
    <p>Tư thế hiện đại cùng tên không mặc nhiên giống tư thế trong bản thảo. Hình thái từng tư thế chỉ được công bố sau khi đối chiếu nguồn; chưa xong thì giữ trạng thái <b>Đang nghiên cứu hình thái</b>.</p></aside>
</div></section>

<section class="muc as-muc" id="than-tam-tri"><div class="khung">
  {tieu_muc('02', 'Bản đồ Thân – Tâm – Trí', 'Thân được vững vàng – Tâm được an định – Trí được sáng tỏ', 'Mỗi tư thế là một cơ hội trở về, nhận biết và chăm sóc chính mình.', lop='chu-vua', sen=False)}
  <p class="as-khau-hieu">Một thư viện – Ba phương diện – Sáu cấp thực hành.</p>
  <div class="as-ba">{''.join(f"""<article class="as-ba__the as-ba__the--{k.lower()}"><p class="as-ba__chu">{c}</p><h3>{t.upper()}</h3><p class="as-ba__mo">{m}</p>
    <ul>{''.join(f'<li>{x}</li>' for x in ds)}</ul>
    <dl class="as-ba__cap">{''.join(f'<div><dt>{s["ma"]} · {AS_CAP[s["cap"]]}</dt><dd>{s["phu"]}</dd></div>' for s in tvc if s['mien'] == k)}</dl>
    <button type="button" class="as-ba__loc" data-den-mien="{k}">Xem thư viện {c} →</button></article>""" for k, c, t, m, ds in AS_BA)}</div>
  <div class="as-ghi as-ghi--khoi">
    <p>Đây là ba phương diện ứng dụng của Đức Nghiêm Trí, không phải ba nhóm nguyên thủy được ghi trong Jogapradīpikā. Mỗi tư thế có một nhóm chính và tối đa hai nhóm hỗ trợ.</p>
    <p>Cơ bản và Nâng cao là cấp độ hướng dẫn, không phải hai danh sách tư thế mới. Một Asana gốc chỉ có một mã; biến thể nằm trong hồ sơ của tư thế đó. Tư thế ngồi thiền khó không nhất thiết là nâng cao về cơ học; tư thế vận động khó cũng không mặc nhiên giúp phát triển trí tuệ.</p>
    <p>Số tư thế mỗi nhóm giữ đúng kết quả thẩm định, không chia đều cho cân đối.</p></div>
</div></section>

<section class="muc as-muc" id="thu-vien-asana"><div class="khung">
  {tieu_muc('03', 'Thư viện', 'Thư viện 84 Asana', f'Danh mục JP-001 đến JP-084. Đã xác minh {so_xm}/84 · ứng viên thẩm định {so_uv} · hồ sơ công bố {so_cb}.', lop='chu-vua', sen=False)}
  {hang('mien', [('', 'Tất cả'), ('THAN', 'Thân'), ('TAM', 'Tâm'), ('TRI', 'Trí')])}
  {hang('cap', [('', 'Mọi cấp'), ('basic', 'Cơ bản'), ('advanced', 'Nâng cao')])}
  <div class="as-mo-ta" id="as-mo-ta" aria-live="polite"></div>
  <div class="as-them">{chon('tu-the', 'Tư thế', list(AS_TU_THE.items()))}{chon('xm', 'Tình trạng', list(AS_XM.items()))}</div>
  <label class="as-tim"><span class="an">Tìm tư thế</span><input type="search" id="as-tim" placeholder="Tìm theo mã JP, tên Sanskrit, tên Việt, tên dị bản…" autocomplete="off"></label>
  <p class="as-dem" id="as-dem" aria-live="polite"></p>
  <ol class="as-luoi" id="as-luoi">{''.join(as_the(a, goc) for a in AS_DS)}</ol>
  <p class="as-rong" id="as-rong" hidden>Chờ dữ liệu Asana được thẩm định.</p>
  <script>window.AS_TVC={json.dumps(tvc, ensure_ascii=False)};</script>
</div></section>

<section class="muc as-muc" id="ho-so"><div class="khung as-hep">
  {tieu_muc('04', 'Hồ sơ từng tư thế', 'Mỗi Asana một hồ sơ, hai chế độ xem', 'Người tập xem phần Cộng đồng; huấn luyện viên và người nghiên cứu mở thêm phần Chuyên môn.', lop='chu-vua', sen=False)}
  <ol class="as-ho-so">{''.join(f'<li><b>{c}</b><div><h3>{t}</h3><p>{m}</p></div></li>' for c, t, m in AS_HO_SO)}</ol>
  <div class="as-hai-che-do">
    <div><h3>Chế độ Cộng đồng</h3><p>Hình ảnh, tên tư thế, mục tiêu thực hành, cách thực hiện, hướng dẫn cơ bản, hướng dẫn nâng cao khi đủ điều kiện, lưu ý an toàn, một thông điệp tỉnh thức.</p></div>
    <div><h3>Chế độ Chuyên môn</h3><p>Nguồn lịch sử, nguyên bản và dị bản tên gọi, hình thái gốc, giải phẫu, cơ sinh học, tác động sinh lý, điều chỉnh tư thế, phương pháp hướng dẫn, đánh giá năng lực, chống chỉ định và quản lý rủi ro. Chỉ mở khi đã được duyệt.</p></div>
  </div>
  <h3 class="as-h3">Quy trình xác minh trước khi vào thư viện</h3>
  <ol class="as-buoc-xm">{''.join(f'<li>{t}</li>' for _, t in AS_BUOC_XM)}</ol>
  <p class="as-ghi">Không dùng hình Yoga hiện đại trên Internet làm bằng chứng về hình thái của bản thảo cổ. Không tuyên bố chữa khỏi bệnh. Không gợi ý tư thế theo tên bệnh. Tư thế đảo ngược, chịu tải lớn hoặc vặn sâu không tự động đưa vào chương trình cộng đồng.</p>
  <figure class="as-vi-du"><figcaption>Ví dụ cách viết phần Pháp lành · Tadāsana</figcaption>
    <p><b>Thông điệp</b> “Đứng vững giữa cuộc đời, nhưng không đánh mất sự mềm mại.”</p>
    <p><b>Câu hỏi</b> “Tôi có đang thực sự cảm nhận cơ thể mình trong giây phút này không?”</p>
    <p><b>Thực hành</b> “Đứng yên, cảm nhận hai bàn chân tiếp xúc với mặt đất, nhận biết hơi thở tự nhiên và quan sát thân thể mà không phán xét.”</p></figure>
</div></section>

<section class="muc as-muc" id="huong-dan"><div class="khung">
  {tieu_muc('05', 'Hướng dẫn thực hành', 'Dành cho người mới bắt đầu', 'Đi chậm, vừa sức, lắng nghe cơ thể.', lop='chu-vua', sen=False)}
  <ol class="as-chu-de">{''.join(f'<li><span>{i:02d}</span><b>{t}</b>{"<a href=" + chr(34) + goc + "phap-lanh/an-toan.html" + chr(34) + ">Xem trang An toàn thực hành →</a>" if i == 7 else AS_BS}</li>' for i, t in enumerate(AS_HUONG_DAN, 1))}</ol>
  <h3 class="as-h3 giua">Bài thực hành mẫu</h3>
  <ul class="as-bai-mau">{''.join(f'<li><b>{t}</b>{AS_BS}</li>' for t in AS_BAI_MAU)}</ul>
  <p class="as-ghi giua">{AS_DUNG} Các bài mẫu không tự ghép tư thế khó cho người cao tuổi hoặc người có bệnh lý; người có bệnh lý, đang mang thai hay vừa phẫu thuật nên hỏi ý kiến thầy thuốc trước khi tập.</p>
</div></section>

<section class="muc as-muc" id="goc-nghien-cuu"><div class="khung as-hep">
  {tieu_muc('06', 'Góc nghiên cứu', 'Dành cho huấn luyện viên và người đào tạo', lop='chu-vua', sen=False)}
  <ul class="as-hlv">{''.join(f'<li>{t}{AS_BS}</li>' for t in AS_HLV)}</ul>
  <p class="as-ghi">Tài liệu PDF chỉ mở tải khi đã biên tập xong và có quyền sử dụng phù hợp. Góc nghiên cứu là tài liệu học tập, không phải chứng chỉ hay công nhận của tổ chức nào.
  Chương trình đào tạo có hệ thống: <a href="{goc}yoga-tri-lieu-100h.html">Huấn luyện viên Yoga trị liệu 100H</a>.</p>
</div></section>

<section class="muc as-ket" id="triet-ly"><div class="khung as-hep">
  <p>Yoga không chỉ là khả năng thực hiện một tư thế đẹp.</p>
  <p>Đó còn là hành trình học cách lắng nghe cơ thể, nhận biết hơi thở, quan sát tâm ý và sống có ý thức hơn trong từng hành động.</p>
  <p>Khi thân được chăm sóc, tâm được an định và trí được sáng tỏ, mỗi ngày sống đều có thể trở thành một thực hành tỉnh thức.</p>
  <p class="as-ket__ky"><b>ĐỨC NGHIÊM TRÍ</b><span>SỨC KHỎE TỈNH THỨC VIỆT</span></p>
</div></section>
<script src="{goc}assets/asana.js" defer></script>
'''


def as_trang(a):
    goc = '../../'
    n = a['source_number']
    mien, phu, cap = as_phan_loai(a)
    cb = (a.get('community') or {}).get('basic') or {}
    nc = (a.get('community') or {}).get('advanced') or {}
    ud = a.get('application') or {}
    cm = a.get('professional') or {}
    at = a.get('safety') or {}
    qc = a.get('mindful_practice') or {}
    im = a.get('images') or {}
    xm = a.get('verification') or {}
    mo_cm = a.get('professional_status') == 'published' or AS_XEM_THU

    def dong(nhan, v):
        return f'<div class="as-dl__d"><dt>{nhan}</dt><dd>{as_o(v, "span") if not isinstance(v, list) else as_o(v)}</dd></div>'

    def dl(*ds):
        return '<dl class="as-dl">' + ''.join(dong(*x) for x in ds) + '</dl>'

    def phan(so, tieu, ruot):
        return f'<section class="as-phan"><h2><span>{so}</span>{tieu}</h2>{ruot}</section>'

    def hinh(k, nhan):
        return (f'<figure><img src="{im[k] if im[k].startswith('/') else goc + 'assets/img/asana/' + im[k]}" alt="{a["source_name"]} · {nhan}" loading="lazy"><figcaption>{nhan}</figcaption></figure>'
                if im.get(k) and im.get('image_status') == 'da-duyet' else '')
    anh = ''.join(hinh(k, t) for k, t in (('source_image', 'Hình tư thế gốc'), ('front', 'Nhìn chính diện'), ('side', 'Nhìn nghiêng'), ('contact_points', 'Điểm tiếp xúc, vị trí khớp')))
    anh = f'<div class="as-anh-luoi">{anh}</div>' if anh else '<div class="as-anh"><p class="as-cho-anh">Đang nghiên cứu hình thái gốc</p></div>'
    nhom = (f'<span class="as-nhom as-nhom--{mien.lower()}">{AS_MIEN[mien]}</span>' if mien else '') + ''.join(
        f'<span class="as-nhom as-nhom--{x.lower()} as-nhom--phu">{AS_MIEN[x]} · hỗ trợ</span>' for x in phu) + ''.join(f'<span class="as-cap">{AS_CAP[c]}</span>' for c in cap)
    nhan_dien = dl(('Mã tư liệu', a['id']), ('Tên theo nguồn', a['source_name']), ('Tên Sanskrit chuẩn hóa', a.get('sanskrit_name')),
                   ('Phiên âm', a.get('transliteration')), ('Tên tiếng Việt', a.get('vietnamese_name')), ('Tên tiếng Anh', a.get('english_name')),
                   ('Tên khác, dị bản', a.get('alternate_names')), ('Nguồn', f"{a.get('source_text', '')} · {a.get('source_reference', '')}"))
    dung = f'<p class="as-dung">{AS_DUNG}</p>'
    cong_dong = (
        phan('01', 'Nhận diện', nhan_dien) + phan('02', 'Hình thái', anh)
        + phan('·', 'Mục tiêu thực hành', as_o(a.get('practice_objectives')))
        + phan('03', 'Cấp độ cơ bản', dl(('Chuẩn bị cơ thể', cb.get('preparation')), ('Cách đi vào tư thế', cb.get('instructions')), ('Cách duy trì', cb.get('hold')),
                                        ('Cách thoát tư thế', cb.get('exit')), ('Hơi thở', cb.get('breathing')), ('Thời lượng gợi ý', cb.get('duration')),
                                        ('Biến thể giảm tải', cb.get('modifications')), ('Lưu ý an toàn', cb.get('safety'))))
        + (phan('04', 'Cấp độ nâng cao', dl(('Điều kiện tiên quyết', nc.get('prerequisites')), ('Yêu cầu vận động', nc.get('movement_requirements')),
                                            ('Cách thực hiện', nc.get('instructions')), ('Kỹ thuật kiểm soát', nc.get('technique')),
                                            ('Biến thể đã xác minh', nc.get('verified_variations')), ('Lưu ý an toàn', nc.get('safety'))))
           if 'advanced' in cap or AS_XEM_THU else '')
        + phan('05', 'Thân – Tâm – Trí', '<div class="as-ba as-ba--nho">' + ''.join(
            f'<div class="as-ba__the as-ba__the--{k}"><p class="as-ba__chu">{t}</p>{as_o(ud.get(f))}</div>'
            for k, t, f in (('than', 'Thân', 'body'), ('tam', 'Tâm', 'mind'), ('tri', 'Trí', 'intellect'))) + '</div><p class="as-ghi">Không gán công dụng chữa bệnh khi chưa có nghiên cứu đáng tin cậy.</p>')
        + phan('07', 'An toàn', dl(('Đối tượng phù hợp', at.get('suitable_for')), ('Chống chỉ định', at.get('contraindications')),
                                   ('Thận trọng', at.get('precautions')), ('Dấu hiệu cần dừng', at.get('stop_signs'))) + dung
               + f'<p class="as-ghi">Nội dung giáo dục sức khỏe, không thay thế chẩn đoán và điều trị y khoa. Xem thêm <a href="{goc}phap-lanh/an-toan.html">An toàn thực hành</a>.</p>')
        + phan('08', 'Pháp lành', dl(('Ý nghĩa thực hành', qc.get('meaning')), ('Câu hỏi tự quán chiếu', qc.get('reflection')), ('Lời nhắc tỉnh thức', qc.get('practice_message'))))
        + phan('·', 'Ghi nhận của tôi', f"""<div class="as-ghi-nhan" data-asana="{a['id']}">
    <label><input type="checkbox" data-k="xem"> Đã xem hướng dẫn</label>
    <label><input type="checkbox" data-k="tap"> Đã thực hành</label>
    <label class="as-ghi-nhan__o">Ngày thực hành gần nhất <input type="date" data-k="ngay"></label>
    <label class="as-ghi-nhan__o">Ghi chú cá nhân <textarea rows="3" data-k="ghi" maxlength="1000"></textarea></label>
    <p class="as-ghi">Chỉ lưu trên máy của bạn, không cần đăng nhập, không gửi đi đâu.</p></div>"""))
    chuyen_mon = (
        phan('01', 'Nguồn lịch sử', dl(('Văn bản', a.get('source_text')), ('Bản tranh', a.get('manuscript')), ('Vị trí trong bản tranh', a.get('manuscript_folio')),
                                       ('Mã tham chiếu', a.get('source_reference')), ('Ghi chú danh mục', a.get('source_note'))))
        + phan('·', 'Nguyên bản và dị bản tên gọi', dl(('Tên ghi trên tranh', a.get('name_on_painting')), ('Tên trong văn bản', a.get('name_in_text')),
                                                        ('Tên Sanskrit chuẩn hóa', a.get('sanskrit_name')), ('Dị bản', a.get('alternate_names'))))
        + phan('02', 'Hình thái gốc', dl(('Mô tả trong văn bản', a.get('source_description')), ('Bản dịch, diễn giải', a.get('source_translation')),
                                         ('Ghi chú học thuật', a.get('historical_notes')), ('Tình trạng phục dựng', 'Đã xác minh' if a.get('reconstruction_status') == 'verified' else '')))
        + phan('06', 'Giải phẫu và sinh lý', dl(('Giải phẫu', cm.get('anatomy')), ('Cơ sinh học', cm.get('biomechanics')), ('Tác động sinh lý có căn cứ', cm.get('physiology'))))
        + phan('·', 'Hướng dẫn chuyên môn', dl(('Điều chỉnh tư thế', cm.get('adjustments')), ('Phương pháp hướng dẫn', cm.get('teaching_method')), ('Đánh giá năng lực', cm.get('assessment'))))
        + phan('07', 'Chống chỉ định và quản lý rủi ro', dl(('Chống chỉ định', cm.get('contraindications')), ('Quản lý rủi ro', cm.get('risk_management'))))
        + phan('·', 'Quy trình xác minh', '<ol class="as-buoc-xm as-buoc-xm--tt">' + ''.join(
            f'<li class="{"xong" if xm.get(k) else ""}">{t}<span>{"Đã xong" if xm.get(k) else "Chưa"}</span></li>' for k, t in AS_BUOC_XM) + '</ol>'))
    xem_thu = '<p class="as-xem-thu">BẢN XEM THỬ TRÊN MÁY · bản ghi nháp · không đưa lên web</p>' if AS_XEM_THU else ''
    return f'''
{xem_thu}
<section class="muc as-dau"><div class="khung as-hep">
  <p class="as-dau__so">{a['id']} · số {n} / 84 · {as_nhan_xm(a)}</p>
  <h1 class="as-dau__ten" id="h1-trang">{a.get('sanskrit_name') or a['source_name']}</h1>
  <p class="as-dau__vi">{a.get('vietnamese_name') or 'Tên tiếng Việt đang nghiên cứu'}</p>
  <p class="as-dau__nhom">{nhom}</p>
  <div class="as-che-do" role="tablist" aria-label="Chế độ xem">
    <button type="button" role="tab" id="tab-cd" aria-controls="as-cd" aria-selected="true">Cộng đồng</button>
    <button type="button" role="tab" id="tab-cm" aria-controls="as-cm" aria-selected="false">Chuyên môn</button>
  </div>
</div></section>
<div class="khung as-hep as-ho-so-than">
  <div id="as-cd" role="tabpanel" aria-labelledby="tab-cd">{cong_dong}</div>
  <div id="as-cm" role="tabpanel" aria-labelledby="tab-cm" hidden>{chuyen_mon if mo_cm else '<p class="as-cho-cm">Nội dung chuyên môn của tư thế này đang được thẩm định. Chỉ hiện khi đã được duyệt.</p>'}</div>
  <p class="as-ve"><a class="nut vien" href="{goc}phap-lanh/84-asana.html#thu-vien-asana">← Về thư viện 84 Asana</a></p>
</div>
<script src="{goc}assets/asana.js" defer></script>
'''


AS_PAGES = [('phap-lanh/84-asana.html', '84 Asana Yoga Cổ Điển | Sức Khỏe Tỉnh Thức – Đức Nghiêm Trí',
             'Khám phá thư viện 84 Asana Yoga cổ điển, tìm hiểu nguồn gốc, cách thực hành và ứng dụng chăm sóc Thân – Tâm – Trí cùng Đức Nghiêm Trí.',
             as_tong_quan(), '../')] + [
    (as_khoa(a), f"{a['id']} {a.get('sanskrit_name') or a['source_name']} · 84 Asana Yoga · Đức Nghiêm Trí",
     f"Hồ sơ {a['id']} {a['source_name']} trong thư viện 84 Asana Yoga cổ điển (Jogapradīpikā): nhận diện, hình thái, thực hành cơ bản và nâng cao, an toàn, Pháp lành.",
     as_trang(a), '../../') for a in AS_HIEN]



# ================= KHÔNG GIAN · HAI CÁNH CỔNG (Thầy gửi đặc tả 12/12/2026, Giai đoạn 1: kiến trúc) =================
# Trang tổng /khong-gian/ chỉ nhấn hai cánh cổng lớn: Hành trình tỉnh thức · Về nhà – Hiểu mình. 14 nhóm nằm BÊN TRONG từng cổng.
# Thầy dặn: không thành thư viện bài quá lớn (đi như hành trình được dẫn dắt); Người khởi xướng không nổi bật;
# Không gian giải thích VÌ SAO, Thực hành hướng dẫn LÀM THẾ NÀO. Một nội dung một trang gốc: nhóm nào đã có trang thì
# trang đó là trang gốc của nhóm (thêm khối "Trong nhóm này" ở cuối), nhóm chưa có thì có trang nhóm mới.
# Chủ đề chưa có bài ghi "Đang biên soạn" (Giai đoạn 2 chờ Thầy gửi hoặc duyệt bài, KHÔNG tự viết).
# Mỗi chủ đề: (tên, href) — href '' = Đang biên soạn; '#x' = mục trên chính trang gốc; 'x.html' = trang khác (tính từ gốc web).
_GHM = 'nhan-y-dao/tri-thuc/goc-hieu-minh/'
# Thầy 12/12/2026 "Làm cả 2": Góc Hiểu mình về hẳn Về nhà – Hiểu mình. Địa chỉ cũ (góc, chủ đề, bài) chuyển 301 sang địa chỉ mới.
_GHM_MOI = 'khong-gian/ve-nha/goc-hieu-minh/'
CHUYEN_THEM.update({_v.replace(_GHM_MOI, _GHM, 1): _v for _v in list(DUONG.values()) if _v.startswith(_GHM_MOI)})
_GHM = _GHM_MOI
KG_HT = [  # cánh cổng 01 · Hành trình tỉnh thức (khóa trang gốc, tên, một dòng, lưu ý cho người đọc, chủ đề)
    dict(khoa='kg-tinh-thuc-la-gi.html', ten='Tỉnh thức là gì?', mo='Hiểu đúng về tỉnh thức: không phải một danh hiệu, một trạng thái thần bí hay điều gì xa vời.', ghi='',
         cd=[('Tỉnh thức là gì?', 'tinh-thuc-la-gi/hieu-don-gian-ve-tinh-thuc.html'), ('Tỉnh thức có phải là giác ngộ?', 'tinh-thuc-la-gi/tinh-thuc-co-phai-la-giac-ngo.html'),
             ('Hành trình tỉnh thức bắt đầu từ đâu?', 'tinh-thuc-la-gi/hanh-trinh-tinh-thuc-bat-dau-tu-dau.html'),
             ('Sống tỉnh thức khác gì với sống theo thói quen?', 'tinh-thuc-la-gi/song-tinh-thuc-khac-song-theo-thoi-quen.html'),
             ('Tỉnh thức trong những việc bình thường', 'tinh-thuc-la-gi/tinh-thuc-trong-nhung-viec-binh-thuong.html'),
             ('Nhận biết hiện tại và khả năng quan sát chính mình', 'tinh-thuc-la-gi/nhan-biet-hien-tai-quan-sat-chinh-minh.html'),
             ('Những hiểu lầm thường gặp về tỉnh thức', 'tinh-thuc-la-gi/nhung-hieu-lam-thuong-gap-ve-tinh-thuc.html')]),  # Thầy gửi 7 bài 12/12/2026 (HTT_BAI)
    dict(khoa='tinh-thuc/triet-ly.html', ten='Triết lý Sức khỏe Tỉnh thức Việt', mo='Nền tảng tư tưởng và định hướng chăm sóc con người của Đức Nghiêm Trí.', ghi='',
         cd=[('Sức khỏe Tỉnh thức Việt là gì?', '#h1-trang'), ('Hiểu mình – Biết chăm sóc – Sống tỉnh thức', '#tinh-than-duc-nghiem-tri'),
             ('Sức khỏe là một hành trình, không chỉ là sự vắng mặt của bệnh tật', ''), ('Bốn trụ cột Sức khỏe Tỉnh thức Việt', '#tam'),
             ('Ba ánh sáng cần nuôi dưỡng: Thân – Tâm – Trí', 'ba-anh-sang.html'), ('Thân – Tâm – Trí có mối liên hệ như thế nào?', ''), ('Chủ động chăm sóc sức khỏe và trách nhiệm với bản thân', ''),
             ('Cơ chế tự điều hòa và phục hồi tự nhiên của cơ thể', ''), ('Vì sao chăm sóc sức khỏe cần nhìn nhận con người một cách toàn diện?', '')]),
    dict(khoa='hoi-tho.html', ten='Hơi thở và cốt lõi tỉnh thức', mo='Vì sao hơi thở là điểm tựa để nhận biết hiện tại.',
         ghi='Phần giải thích cơ chế sinh lý của hơi thở được tách riêng với phần chiêm nghiệm và triết lý thực hành. Bài tập thở cụ thể nằm ở Thực hành.',
         cd=[('Vì sao hơi thở là điểm tựa của sự tỉnh thức?', '#y-nghia'), ('Hơi thở tự nhiên và hơi thở có ý thức', ''),
             ('Quan sát hơi thở mà không cần điều khiển', ''), ('Hơi thở và khả năng nhận biết trạng thái thân tâm', ''),
             ('Hơi thở trong đời sống thường ngày', '#doi-song'), ('Những điều cần tránh khi thực hành hơi thở', ''),
             ('Cốt lõi biểu tượng logo: vòng thở tỉnh thức', '')]),
    dict(khoa='tam-nhanh-yoga.html', ten='Tám nhánh Yoga và hành trình người thực hành', mo='Nền tảng Yoga truyền thống và cách nhìn nhận thực hành của Đức Nghiêm Trí.',
         ghi='Tám cánh cổng ở đầu trang này là cách đúc kết và diễn giải riêng của Đức Nghiêm Trí, không phải bản phân loại cổ điển. Phần tám nhánh theo Yoga Sutra của Patanjali được biên soạn riêng.',
         cd=[('Yoga là gì? Hiểu đúng về con đường Yoga', ''), ('Tám nhánh Yoga theo Yoga Sutra của Patanjali', ''),
             ('Yama – Nền tảng đạo đức trong đời sống', ''), ('Niyama – Tu dưỡng và kỷ luật bản thân', ''),
             ('Asana – Nhận biết thân thể qua tư thế', ''), ('Pranayama – Hơi thở và năng lượng sống trong truyền thống Yoga', ''),
             ('Pratyahara – Hướng sự chú ý vào bên trong', ''), ('Dharana – Sự tập trung', ''), ('Dhyana – Thiền định', ''),
             ('Samadhi – Trạng thái định trong hệ thống Yoga truyền thống', ''),
             ('Tám bậc thực hành của một Yogi theo cách đúc kết và diễn giải riêng của Đức Nghiêm Trí', '#cong-1'),
             ('Từ thực hành đến chuyển hóa đời sống', '')]),
    dict(khoa='tinh-thuc/den-minh-tam.html', ten='Đèn Minh Tâm', mo='Một biểu tượng và một cách thực hành tự soi chiếu: phần ý nghĩa và phần thực hành.',
         ghi='Đèn Minh Tâm là nội dung thực hành nội tâm, không phải công cụ chẩn đoán hoặc điều trị bệnh.',
         cd=[('Đèn Minh Tâm là gì?', '#y-nghia-den'), ('Ý nghĩa của ánh sáng Minh Tâm', '#ba-anh-sang'), ('Biểu tượng hoa sen và ánh sáng', ''),
             ('Minh Tâm – soi sáng nhận thức hay tìm kiếm điều bên ngoài?', ''), ('Tự soi tâm là gì?', '#tu-soi-tam'),
             ('Nhận biết suy nghĩ, cảm xúc và phản ứng', ''), ('Biết ơn nhân duyên trong đời sống', '#biet-on-nhan-duyen'),
             ('Một phút tĩnh tâm mỗi ngày', '#phut-tinh-tam'), ('Thực hành Đèn Minh Tâm trong đời sống', '#thuc-hanh-thap-den')]),
    dict(khoa='thong-diep.html', ten='Chiêm nghiệm cuộc sống', mo='Những góc nhìn giúp quan sát cuộc sống và nhận ra cách mình đang sống.',
         ghi='Ở đây không quy kết bệnh tật là quả báo, lỗi tâm thức hay hệ quả của việc thiếu tỉnh thức. Góc nhìn triết lý, trải nghiệm cá nhân và kiến thức y khoa được tách riêng.',
         cd=[('Bệnh từ đâu? Đau khổ hay bài học?', ''), ('Sống an nhiên tự tại là đích đến hay hành trình?', ''),
             ('Vô thường và cách con người đối diện với thay đổi', ''), ('Khổ đau và khả năng nhận biết khổ đau', ''),
             ('Nhân duyên trong đời sống', ''), ('Buông bỏ và chấp nhận khác nhau như thế nào?', ''), ('Biết đủ và sống đơn giản', ''),
             ('Tâm an có phải là không còn cảm xúc?', ''), ('Biết ơn trong những điều bình dị', ''), ('Khi nào chúng ta thật sự lắng nghe chính mình?', '')]),
    dict(khoa='bieu-tuong.html', ten='Biểu tượng và ý nghĩa', mo='Hệ thống nhận diện và các biểu tượng của Đức Nghiêm Trí.',
         ghi='Ý nghĩa được giải thích theo định hướng và cách diễn giải của thương hiệu, không gán nguồn gốc lịch sử hay giáo lý chưa được xác minh.',
         cd=[('Ý nghĩa biểu tượng logo Đức Nghiêm Trí', 'bieu-tuong/logo.html'), ('Hình tượng cây tre – Sức sống và sự bền bỉ', 'bieu-tuong/cay-tre.html'),
             ('Vòng tròn hơi thở – Sự trở về và tính liên tục', 'bieu-tuong/vong-tron-hoi-tho.html'), ('Hoa sen – Sự thanh khiết và trưởng dưỡng', 'bieu-tuong/hoa-sen.html'),
             ('Ánh sáng – Biểu tượng của nhận biết', 'bieu-tuong/anh-sang.html'), ('Màu sắc và tinh thần nhận diện thương hiệu', 'bieu-tuong/mau-sac.html'),
             ('Ý nghĩa pháp danh Đức Nghiêm Trí', 'giai-ma.html')]),  # Thầy gửi 7 bài 12/12/2026 (BT_BAI)
    dict(khoa='hanh-trinh.html', ten='Người khởi xướng', mo='Vừa đủ để hiểu nguồn gốc và trách nhiệm của người khởi xướng không gian này.', ghi='',
         cd=[('Đức Nghiêm Trí – Người khởi xướng Sức khỏe Tỉnh thức Việt', '#cau-chuyen'), ('Hành trình từ kỹ sư đến con đường chăm sóc sức khỏe tự nhiên', '#ky-su'),
             ('Những trải nghiệm sức khỏe đã làm thay đổi nhận thức', '#dau-benh'), ('Hành trình học hỏi và thực hành YHCT, Yoga trị liệu và chăm sóc tự nhiên', 'chung-nhan.html'),
             ('Duyên lành với Phật pháp và pháp danh Đức Nghiêm Trí', '#quy-y'), ('Những bài học từ quá trình đồng hành cùng cộng đồng', '#gioi-han'),
             ('Lời cam kết trong học tập, thực hành và phụng sự', 'tinh-thuc/loi-cam-ket.html')]),
]
KG_VN = [  # cánh cổng 02 · Về nhà – Hiểu mình. doc = bài đã có ở Góc Hiểu mình (trang gốc bên Sức khỏe, chỉ liên kết)
    dict(khoa='vn-than-the.html', dia='khong-gian/ve-nha/than-the/', ten='Nhận biết thân thể', mo='Lắng nghe tín hiệu của cơ thể trước khi nó phải lên tiếng bằng cơn đau.', ghi='',
         cd=[('Cơ thể đang nói với chúng ta điều gì?', ''), ('Học cách lắng nghe tín hiệu cơ thể', ''), ('Nhận biết căng thẳng và thư giãn', ''),
             ('Quan sát tư thế và thói quen vận động', ''), ('Nhận biết giới hạn của cơ thể', ''), ('Mối liên hệ giữa nghỉ ngơi và sức khỏe', ''),
             ('Vì sao không nên đợi đến khi đau mới quan tâm cơ thể?', '')],
         doc=[('Cơ thể luôn có cách nói riêng', 'co-the/co-the-luon-co-cach-noi-rieng/'), ('Đừng đợi cơ thể lên tiếng mới bắt đầu chăm sóc', 'co-the/dung-doi-co-the-len-tieng-moi-bat-dau-cham-soc/')]),
    dict(khoa='vn-hoi-tho.html', dia='khong-gian/ve-nha/hoi-tho/', ten='Nhận biết hơi thở', mo='Hơi thở của mình lúc này ra sao: nông hay sâu, vội hay chậm.',
         ghi='Không ép buộc hơi thở. Nếu thấy chóng mặt, khó chịu hay hồi hộp, hãy dừng lại và thở tự nhiên.',
         cd=[('Hơi thở hiện tại của tôi như thế nào?', ''), ('Nhận biết hơi thở nông, nhanh hoặc gấp', ''), ('Quan sát hơi thở khi căng thẳng', ''),
             ('Hơi thở khi nghỉ ngơi', ''), ('Trở về với hơi thở trong những khoảnh khắc bận rộn', ''), ('Học cách không ép buộc hơi thở', ''),
             ('Những dấu hiệu cần dừng thực hành', '')],
         doc=[('Hơi thở – Cánh cửa trở về với cơ thể', 'co-the/hoi-tho-canh-cua-tro-ve-voi-co-the/')]),
    dict(khoa='vn-tam.html', dia='khong-gian/ve-nha/tam-va-suy-nghi/', ten='Nhận biết tâm và suy nghĩ', mo='Tâm mình đang ở đâu, và suy nghĩ nào đang dẫn mình đi.', ghi='',
         cd=[('Tâm mình đang ở đâu?', ''), ('Nhận biết suy nghĩ đang diễn ra', ''), ('Phân biệt suy nghĩ và sự thật', ''),
             ('Vì sao chúng ta thường phản ứng theo thói quen?', ''), ('Quan sát tâm khi vui, buồn, lo lắng hoặc tức giận', ''),
             ('Tập dừng lại trước khi phản ứng', ''), ('Lắng nghe chính mình mà không vội phán xét', '')],
         doc=[('Không phải suy nghĩ nào cũng là sự thật', 'tam-tri/khong-phai-suy-nghi-nao-cung-la-su-that/'), ('Khi tâm trí không chịu nghỉ ngơi', 'tam-tri/khi-tam-tri-khong-chiu-nghi-ngoi/'),
              ('Học cách quan sát thay vì phản ứng ngay lập tức', 'tam-tri/hoc-cach-quan-sat-thay-vi-phan-ung-ngay-lap-tuc/')]),
    dict(khoa='vn-cam-xuc.html', dia='khong-gian/ve-nha/cam-xuc/', ten='Nhận biết cảm xúc', mo='Gọi tên cảm xúc đang có mặt, thấy nó trên cơ thể, không vội chiều theo.',
         ghi='Khi cảm xúc quá mạnh hoặc kéo dài, hãy tìm đến người thân, chuyên gia tâm lý hay cơ sở y tế. Đó là một cách chăm sóc mình.',
         cd=[('Cảm xúc là gì?', ''), ('Nhận diện cảm xúc đang có mặt', ''), ('Cảm xúc và biểu hiện trên cơ thể', ''),
             ('Vì sao chúng ta có xu hướng né tránh cảm xúc?', ''), ('Chấp nhận cảm xúc không có nghĩa là chiều theo mọi cảm xúc', ''),
             ('Cách quan sát cảm xúc trong giao tiếp', ''), ('Khi cảm xúc quá mạnh, cần tìm kiếm sự hỗ trợ như thế nào?', '')],
         doc=[('Cảm xúc không phải là điều cần phải che giấu', 'cam-xuc/cam-xuc-khong-phai-la-dieu-can-phai-che-giau/'),
              ('Đằng sau cơn giận có thể là một điều chưa được thấu hiểu', 'cam-xuc/dang-sau-con-gian-co-the-la-mot-dieu-chua-duoc-thau-hieu/'),
              ('Đừng vội vàng xua đuổi nỗi buồn', 'cam-xuc/dung-voi-vang-xua-duoi-noi-buon/')]),
    dict(khoa='vn-thoi-quen.html', dia='khong-gian/ve-nha/thoi-quen-loi-song/', ten='Nhận biết thói quen và lối sống', mo='Nhìn lại một ngày của mình: điều gì nuôi dưỡng, điều gì làm mình mệt.', ghi='',
         cd=[('Một ngày của tôi đang diễn ra như thế nào?', ''), ('Thói quen nào đang nuôi dưỡng sức khỏe?', ''), ('Thói quen nào đang làm cơ thể mệt mỏi?', ''),
             ('Mối liên hệ giữa ăn uống, vận động và nghỉ ngơi', ''), ('Nhận biết sự lệ thuộc vào thiết bị và thông tin', ''),
             ('Sống chậm lại giữa nhịp sống bận rộn', ''), ('Bắt đầu thay đổi từ một việc nhỏ', '')],
         doc=[('Cuộc sống được tạo nên từ những điều lặp lại', 'thoi-quen/cuoc-song-duoc-tao-nen-tu-nhung-dieu-lap-lai/'),
              ('Vì sao chúng ta biết điều tốt nhưng vẫn khó thực hiện?', 'thoi-quen/vi-sao-chung-ta-biet-dieu-tot-nhung-van-kho-thuc-hien/'),
              ('Sống thuận tự nhiên bắt đầu từ những điều giản dị', 'loi-song/song-thuan-tu-nhien-bat-dau-tu-nhung-dieu-gian-di/')]),
    dict(khoa='vn-tu-soi.html', dia='khong-gian/ve-nha/tu-soi-chieu/', ten='Tự soi chiếu và quay về', mo='Vài câu hỏi để dừng lại, nhìn lại một ngày và trở về với chính mình.', ghi='',
         cd=[('Hôm nay tôi có thật sự lắng nghe mình?', ''), ('Tôi đang sống theo lựa chọn hay theo thói quen?', ''), ('Điều gì đang khiến tôi mệt mỏi?', ''),
             ('Tôi đang cần điều gì trong hiện tại?', ''), ('Biết ơn cơ thể và những điều bình dị', ''), ('Nhìn lại một ngày bằng sự tỉnh thức', ''),
             ('Một phút trở về với chính mình', 've-nha.html#mot-phut')],
         doc=[('Sống tỉnh thức là biết mình đang sống như thế nào', 'loi-song/song-tinh-thuc-la-biet-minh-dang-song-nhu-the-nao/')]),
]
DUONG.update({'kg-tinh-thuc-la-gi.html': 'khong-gian/tinh-thuc-la-gi/', 'tam-nhanh-yoga.html': 'khong-gian/tam-nhanh-yoga/',
              **{n['khoa']: n['dia'] for n in KG_VN}})
TEN_DUONG.update({'khong-gian/hanh-trinh-tinh-thuc/': 'Hành trình tỉnh thức', 'khong-gian/ve-nha/': 'Về nhà – Hiểu mình',
                  'khong-gian/tinh-thuc-la-gi/': 'Tỉnh thức là gì?', 'khong-gian/tam-nhanh-yoga/': 'Tám nhánh Yoga',
                  'khong-gian/thong-diep-nhan-sinh/': 'Chiêm nghiệm cuộc sống', 'khong-gian/hoi-tho-tinh-thuc/': 'Hơi thở tỉnh thức',
                  **{n['dia']: n['ten'] for n in KG_VN}})
# Breadcrumb: mọi nhóm của cổng 01 nằm dưới Hành trình tỉnh thức (địa chỉ giữ nguyên)
for _n in KG_HT:
    CHA_RIENG[DUONG[_n['khoa']]] = 'khong-gian/hanh-trinh-tinh-thuc/'
# Nhóm chưa có bài nào: vẫn mở được nhưng ẩn khỏi Google, sitemap, tìm kiếm cho tới khi có bài (Giai đoạn 2)
_KG_TRONG = {n['khoa'] for n in KG_HT + KG_VN if not any(h for _, h in n['cd']) and not n.get('doc')}
# 17/12/2026: sáu nhóm Về nhà chỉ là lớp trung gian (1–3 liên kết) → thẻ dẫn thẳng tới chủ đề Góc Hiểu mình / Dưỡng sinh; trang nhóm giữ địa chỉ, ẩn khỏi Google
_VN_DEN = {'vn-than-the.html': 'goc-hieu-minh/co-the.html', 'vn-hoi-tho.html': 'goc-duong-sinh/hoi-tho.html', 'vn-tam.html': 'goc-hieu-minh/tam-tri.html',
           'vn-cam-xuc.html': 'goc-hieu-minh/cam-xuc.html', 'vn-thoi-quen.html': 'goc-hieu-minh/thoi-quen.html', 'vn-tu-soi.html': 've-nha.html#tu-soi'}
for _n in KG_VN:
    _n['den'] = _VN_DEN[_n['khoa']]
_KG_TRONG |= set(_VN_DEN)
NOINDEX_THEM |= _KG_TRONG
KHONG_CHI_MUC |= _KG_TRONG

# Sổ "Mới trong Không gian" (trang tổng hiện 3 mục mới nhất, xen kẽ hai cổng). Có bài mới: thêm một dòng (ngày, 'ht'|'vn', tên, một dòng, href).
KG_MOI = [
    ('2026-12-12', 'ht', 'Tỉnh thức là gì? · Bảy bài nền tảng', 'Hiểu đúng về tỉnh thức và bắt đầu nhận biết chính mình, mỗi bài một cách thực hành.', 'kg-tinh-thuc-la-gi.html'),
    ('2026-12-12', 'ht', 'Ý nghĩa biểu tượng Đức Nghiêm Trí', 'Cây tre, hoa sen, vòng tròn hơi thở, ánh sáng, màu sắc và pháp danh.', 'bieu-tuong.html'),
    ('2026-12-12', 'ht', 'Ba ánh sáng cần nuôi dưỡng', 'Sáng nơi Thân · Sáng nơi Tâm · Sáng nơi Trí. Minh Tâm là nơi ba ánh sáng giao hòa.', 'ba-anh-sang.html'),
    ('2026-12-11', 'ht', 'Tinh thần Đức Nghiêm Trí', 'Cùng nhau hiểu mình, biết chăm sóc, sống tỉnh thức.', 'tinh-thuc/triet-ly.html#tinh-than-duc-nghiem-tri'),
    ('2026-12-11', 'vn', 'Góc Hiểu mình', 'Mười lăm bài nền tảng về cơ thể, tâm trí, cảm xúc, thói quen và lối sống.', _GHM),
    ('2026-12-10', 'ht', 'Thắp đèn Minh Tâm', 'Ý nghĩa ngọn đèn, phút tĩnh tâm và biết ơn nhân duyên.', 'tinh-thuc/den-minh-tam.html'),
    ('2026-12-06', 'ht', 'Hơi thở tỉnh thức', 'Một hơi thở, một lần trở về với sự sống đang hiện diện.', 'hoi-tho.html'),
    ('2026-12-02', 'vn', 'Năm câu tự soi', 'Hôm nay bạn thế nào? Mở từng câu, đọc chậm, trả lời trong lòng.', 've-nha.html#tu-soi'),
]
_KG_CONG_TEN = {'ht': 'Hành trình tỉnh thức', 'vn': 'Về nhà – Hiểu mình'}


def kg_moi(n=3, chi=None):
    """n mục mới nhất; chi=None thì xen kẽ hai cổng (bắt đầu từ cổng có mục mới nhất)."""
    ds = sorted(KG_MOI, key=lambda x: x[0], reverse=True)
    if chi:
        return [x for x in ds if x[1] == chi][:n]
    hang = {k: [x for x in ds if x[1] == k] for k in ('ht', 'vn')}
    luot, ra = ds[0][1] if ds else 'ht', []
    while len(ra) < n and (hang['ht'] or hang['vn']):
        if hang[luot]:
            ra.append(hang[luot].pop(0))
        luot = 'vn' if luot == 'ht' else 'ht'
    return ra


def kg_the_moi(ds, goc=''):
    return '<div class="kgh-moi">' + ''.join(
        f'<a class="kgh-moi__o hien-dan" href="{goc}{h}"><small>{_KG_CONG_TEN[c]}</small><b>{t}</b><span>{m}</span></a>' for _, c, t, m, h in ds) + '</div>'


# Tranh "Mới trong Không gian" (Thầy gửi 12/12/2026, ảnh gốc + mã làm sạch ở anh-goc/bia/moi-khong-gian/).
# Ba bản tranh cho ba trang, cùng ba mục mới; ba cánh cửa trên tranh là nút bấm. Mục nào mới hơn ba mục trong tranh
# (thêm vào KG_MOI sau này) tự hiện thành thẻ chữ ngay trên tranh, nên tranh không cần vẽ lại mỗi lần có bài.
KG_MOI_TRANH = ('tinh-thuc/triet-ly.html#tinh-than-duc-nghiem-tri', _GHM, 'tinh-thuc/den-minh-tam.html')
KG_TRANH = {  # bản: (ảnh, rộng, cao, [ba cửa (trái%, trên%, rộng%, cao%)], nút thêm hoặc None)
    'tong': ('moi-kg-nui-suong', 1194, 1317, [(10.9, 30.4, 23.5, 42.5), (39.4, 30.4, 22.6, 42.5), (68.7, 30.4, 23.5, 42.5)],
             ('hanh-trinh-tt.html', 'Khám phá ngay: Hành trình tỉnh thức', 36.9, 85.8, 29.3, 6.1)),
    'ht': ('moi-kg-an-do', 1199, 1312, [(5, 31.2, 30, 49.5), (36.7, 31.2, 30, 49.5), (70, 31.2, 28.4, 49.5)], None),
    'vn': ('moi-kg-vuon-tre', 1218, 1292, [(3.3, 24.8, 30.4, 53.4), (34.9, 24.8, 30.4, 53.4), (66.5, 24.8, 28.7, 53.4)], None),
}


def kg_moi_tranh(ban, ma):
    anh, w, h, cua, nut = KG_TRANH[ban]
    ten = {x[4]: x for x in KG_MOI}
    vung = [(hr, f'{_KG_CONG_TEN[ten[hr][1]]}: {ten[hr][2]}', *o) for hr, o in zip(KG_MOI_TRANH, cua)] + ([nut] if nut else [])
    moc = max(ten[hr][0] for hr in KG_MOI_TRANH)
    moi_hon = [x for x in sorted(KG_MOI, key=lambda x: x[0], reverse=True) if x[4] not in KG_MOI_TRANH and x[0] > moc][:3]
    alt = 'Mới trong Không gian: ba cánh cửa gỗ mở vào Tinh thần Đức Nghiêm Trí, Góc Hiểu mình và Thắp đèn Minh Tâm'
    return ((f'<div class="khung">{kg_the_moi(moi_hon)}</div>' if moi_hon else '')
            + bia_tranh(anh, alt, 'Mới trong Không gian', vung, w=w, h=h, the='h2', ma=ma, lop='kgh-tranh', ca_tranh=True))


def kg_duong(ds, goc='', so_dau=1):
    """Con đường các nhóm (dọc, đánh số chặng), mỗi chặng: tên + một dòng + vài chủ đề + Bước vào. Không xếp thành lưới thẻ ngang hàng (Thầy 12/12/2026)."""
    o = ''
    for i, n in enumerate(ds, so_dau):
        # 17/12/2026: chỉ nêu chủ đề đã có bài (trước nêu cả chủ đề chưa viết); nhóm có 'den' thì dẫn thẳng tới bài đọc
        mau = ' · '.join(([t for t, h in n['cd'] if h] + [t for t, _ in n.get('doc', [])])[:2])
        co = sum(1 for _, h in n['cd'] if h) + len(n.get('doc', []))
        o += (f'<li class="kgh-chang hien-dan"><a href="{goc}{n.get("den", n["khoa"])}"><span class="kgh-chang__so">{i:02d}</span>'
              f'<span class="kgh-chang__chu"><b>{n["ten"]}</b><span>{n["mo"]}</span>{f"<small>{mau}</small>" if mau else ""}</span>'
              f'<i>{"Bước vào →" if co else "Xem chủ đề →"}</i></a></li>')
    return f'<ol class="kgh-duong">{o}</ol>'


def _kg_chu_de(n, goc):
    o = ''
    for t, h in n['cd']:
        if not h:
            o += f'<li class="kgh-cd--cho"><span>{t}</span><em>Đang biên soạn</em></li>'
        else:
            o += f'<li><a href="{h if h.startswith("#") else goc + h}">{t} →</a></li>'
    return f'<ol class="kgh-cd">{o}</ol>'


def kg_nhom_khoi(ds, i, goc='', cong='ht'):
    """Khối "Trong nhóm này": chủ đề, bài đã có, lối sang nhóm trước/sau, về cổng, sang Thực hành."""
    n = ds[i]
    ve = 'hanh-trinh-tt.html' if cong == 'ht' else 've-nha.html'
    so_ht = 7 if cong == 'ht' else len(ds)
    truoc = ds[i - 1] if i > 0 else None
    sau = ds[i + 1] if i + 1 < so_ht else None
    doc = ''.join(f'<li><a href="{goc}{_GHM}{h}">{t} →</a></li>' for t, h in n.get('doc', []))
    return f'''<section class="muc kgh-nhom" id="trong-nhom"><div class="khung kgh-hep">
  <p class="so-muc hien-dan"><b>{i + 1:02d}</b><i></i>{_KG_CONG_TEN[cong]}</p>
  <h2 class="hien-dan">Trong nhóm {n["ten"]}</h2>
  <p class="kgh-nhom__mo hien-dan">{n["mo"]}</p>
  {f'<p class="kgh-ghi hien-dan">{n["ghi"]}</p>' if n["ghi"] else ''}
  {_kg_chu_de(n, goc)}
  {f'<div class="kgh-doc hien-dan"><b>Đọc trước những bài đã có</b><span>Ở Góc Hiểu mình</span><ul>{doc}</ul></div>' if doc else ''}
  <nav class="kgh-tiep hien-dan" aria-label="Nhóm trước và sau">
    {f'<a href="{goc}{truoc["khoa"]}"><small>← Nhóm trước</small>{truoc["ten"]}</a>' if truoc else '<span></span>'}
    {f'<a class="kgh-tiep__sau" href="{goc}{sau["khoa"]}"><small>Nhóm tiếp →</small>{sau["ten"]}</a>' if sau else '<span></span>'}
  </nav>
  <p class="kgh-ve hien-dan"><a href="{goc}{ve}">← Trở lại cánh cổng {_KG_CONG_TEN[cong]}</a> · <a href="{goc}phap-lanh.html">Muốn thực hành? Sang Thực hành →</a></p>
</div></section>'''


def kg_nhom_trang(ds, i, cong):
    """Trang nhóm mới (nhóm chưa có trang gốc)."""
    n = ds[i]
    return chuong_dau(f'{i + 1:02d}', _KG_CONG_TEN[cong], n['ten'], '', n['mo']) + kg_nhom_khoi(ds, i, cong=cong).replace(
        f'<h2 class="hien-dan">Trong nhóm {n["ten"]}</h2>\n  <p class="kgh-nhom__mo hien-dan">{n["mo"]}</p>', '<h2 class="hien-dan">Các chủ đề</h2>', 1)


_KG_THUC_HANH = '''<section class="muc kgh-sang dai-phu"><div class="khung kgh-hep giua">
  <p class="so-muc hien-dan"><b>·</b><i></i>Tiếp nối</p>
  <h2 class="hien-dan">Muốn bắt đầu thực hành?</h2>
  <p class="hien-dan">Không gian giải thích vì sao. Thực hành hướng dẫn làm thế nào.</p>
  <div class="nhom-nut hien-dan" style="justify-content:center"><a class="nut" href="phap-lanh.html">Đi đến Thực hành →</a></div>
</div></section>'''

# ---- Trang tổng /khong-gian/ ----
KG_HAI_CONG = [('hanh-trinh-tt.html', 'cong-kg/hanh-trinh', '', 'Hành trình tỉnh thức',
                'Tìm hiểu con đường trở về với chính mình qua nhận thức, triết lý sống, sự thực hành và những chiêm nghiệm về thân – tâm – trí.'),
               ('ve-nha.html', 'nt/hieu-minh-800', '', 'Về nhà – Hiểu mình',
                'Bắt đầu từ những điều gần gũi nhất: nhận biết cơ thể, quan sát hơi thở, hiểu cảm xúc và nhìn lại những thói quen đang hình thành đời sống của mình.')]
# Giai đoạn 2 (Thầy duyệt 13/12/2026, chỉ đạo Đại tái kiến tạo): bìa Không gian 5 cửa. KG_HAI_CONG để dành.
# Hai cổng cũ (Hành trình tỉnh thức, Về nhà) vẫn giữ trang và địa chỉ; nội dung được dẫn từ 5 cửa này.
KG_NAM_CUA = [('tinh-thuc/triet-ly.html', 'nt/song-tinh-thuc-800', '', 'Triết lý sống', 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức, và nguyên tắc nuôi dưỡng Thân – Tâm – Trí.'),
              ('ve-nha.html', 'nt/hieu-minh-800', '', 'Hiểu mình', 'Nhận biết thân thể, cảm xúc, suy nghĩ và thói quen đang có mặt.'),
              ('kg-tinh-thuc-la-gi.html', 'cong-kg/mt-tinh-tam', '', 'Tỉnh thức và hơi thở', 'Tỉnh thức là gì, vì sao hơi thở là điểm tựa, cách quan sát chính mình.'),
              ('tinh-thuc/den-minh-tam.html', 'cong-kg/minh-tam', '', 'Minh Tâm', 'Nuôi dưỡng lòng biết ơn, thiện ý và tự soi chiếu mỗi ngày.'),
              ('tinh-thuc/thu-vien.html', 'cong-kg/thu-vien', '', 'Thư viện', 'Mọi bài đọc ở một nơi: hiểu mình, dưỡng sinh, YHCT, thiền.')]
# 17/12/2026 (Thầy chọn "Giữ 4 menu, đổi ruột"): bỏ cửa Chiêm nghiệm (108 Nguyện lành vẫn ở Minh Tâm và Thực hành), thêm cửa Thư viện chung
tinh_thuc = f'''
<section class="muc cong-trang kgh-tong"><div class="khung">
  <h1 class="cong-trang__nhan hien-dan">Không gian</h1>
  <p class="cong-trang__mo hien-dan">Hiểu mình – Nhận biết thân, tâm và cảm xúc đang có mặt.</p>
  <div class="kgh-nam">{cong_vao(KG_NAM_CUA)}</div>
  <p class="kgh-noi hien-dan">Không gian giúp mình hiểu vì sao. Muốn biết ai khởi xướng nơi này? <a href="hanh-trinh.html">Đọc về người khởi xướng →</a></p>
</div></section>
<section class="muc kgh-dung dai-phu"><div class="khung kgh-hep giua">
  <p class="so-muc hien-dan"><b>·</b><i></i>Dừng lại một chút</p>
  <p class="kgh-dung__hoi hien-dan">Hôm nay tôi có thật sự lắng nghe mình?</p>
  <div class="nhom-nut hien-dan" style="justify-content:center"><a class="nut" href="#" data-mo-tho>1 phút tĩnh tâm</a></div>
</div></section>
<div class="kgh-moi-muc">{kg_moi_tranh('tong', 'moi-trong-khong-gian')}</div>
{_KG_THUC_HANH}
<!-- 13/12/2026 tinh giản: bỏ lối Thư mục tạm -->
'''

# ---- Cánh cổng 01 · Hành trình tỉnh thức (/khong-gian/hanh-trinh-tinh-thuc/) ----
KG_HT_TIEU_BIEU = [('tam-nhanh-yoga.html#cong-1', 'Tám cánh cổng của người thực hành', 'Cách Đức Nghiêm Trí đúc kết tám bậc thực hành của một Yogi.'),
                   ('tinh-thuc/triet-ly.html', 'Triết lý Sức khỏe Tỉnh thức Việt', 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức và bốn trụ cột.'),
                   ('tinh-thuc/den-minh-tam.html', 'Đèn Minh Tâm', 'Ý nghĩa ngọn đèn và cách tự soi chiếu mỗi ngày.')]
hanh_trinh_tt = f'''
{chuong_dau('01', 'Không gian', 'Hành trình tỉnh thức', '', 'Tìm hiểu con đường trở về với chính mình qua nhận thức, triết lý sống, sự thực hành và những chiêm nghiệm về thân – tâm – trí.')}
<section class="muc kgh-gioi"><div class="khung kgh-hep">
  <p class="kgh-dan hien-dan">Hành trình này giúp mình hiểu con đường: tỉnh thức là gì, vì sao hơi thở là điểm tựa, Yoga và Đèn Minh Tâm nói gì với đời sống hôm nay. Đi lần lượt từng chặng, hay chọn chặng mình đang cần.</p>
  {kg_duong(KG_HT[:7])}
  <p class="kgh-phu hien-dan">Muốn biết ai khởi xướng không gian này và vì sao? <a href="hanh-trinh.html">Đọc về người khởi xướng →</a></p>
</div></section>
<section class="muc dai-phu"><div class="khung">
  <p class="so-muc hien-dan kgh-giua"><b>·</b><i></i>Bài tiêu biểu</p>
  <div class="kgh-moi">{''.join(f'<a class="kgh-moi__o hien-dan" href="{h}"><b>{t}</b><span>{m}</span></a>' for h, t, m in KG_HT_TIEU_BIEU)}</div>
</div></section>
{kg_moi_tranh('ht', 'moi-cap-nhat')}
<section class="muc kgh-sang"><div class="khung kgh-hep giua">
  <p class="hien-dan">Hiểu con đường rồi, mời bạn quay về quan sát chính mình.</p>
  <div class="nhom-nut hien-dan" style="justify-content:center"><a class="nut" href="ve-nha.html">Về nhà – Hiểu mình →</a><a class="nut vien" href="phap-lanh.html">Sang Thực hành</a></div>
</div></section>
'''

# ---- Nhóm 4 · Tám nhánh Yoga (/khong-gian/tam-nhanh-yoga/): tranh 8 cánh cổng Yogi cũ (trước ở /khong-gian/ve-nha/) ----
_YOGI = ve_nha.split('\n<section class="muc dai-phu"')[0]
tam_nhanh_yoga = _YOGI + kg_nhom_khoi(KG_HT, 3)

# ---- Cánh cổng 02 · Về nhà – Hiểu mình (/khong-gian/ve-nha/, giữ một phút thở và năm câu tự soi cũ) ----
ve_nha = f'''
<script>if(/^#cong-\\d$/.test(location.hash))location.replace('/khong-gian/tam-nhanh-yoga/'+location.hash)</script>
{chuong_dau('02', 'Không gian', 'Về nhà – Hiểu mình', '', 'Bắt đầu từ những điều gần gũi nhất: nhận biết cơ thể, quan sát hơi thở, hiểu cảm xúc và nhìn lại những thói quen đang hình thành đời sống của mình.')}
<section class="muc kgh-gioi"><div class="khung kgh-hep">
  <p class="kgh-dan hien-dan">Cánh cổng này dành cho việc tự quan sát: dừng lại, nhìn vào thân, hơi thở, tâm và cảm xúc đang có mặt. Những bài tập kỹ thuật cụ thể nằm ở mục Thực hành.</p>
  {kg_duong(KG_VN)}
</div></section>
<section class="muc dai-phu" id="tu-soi"><div class="khung hai-cot" style="align-items:start">
  <div class="hien-dan">
    <p class="so-muc"><b>·</b><i></i>Câu hỏi tự quan sát</p>
    <h2>Hôm nay bạn thế nào?</h2>
    <p class="mo">Mở từng câu, đọc chậm, trả lời trong lòng. Không có câu trả lời đúng hay sai.</p>
  </div>
  <div class="soi hien-dan">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in CAU_HOI)}</div>
</div></section>
<section class="muc"><div class="khung">
  <p class="so-muc hien-dan kgh-giua"><b>·</b><i></i>Cho người mới bắt đầu</p>
  <div class="kgh-moi">{''.join(f'<a class="kgh-moi__o hien-dan" href="{_GHM}{h}"><small>Góc Hiểu mình</small><b>{t}</b></a>' for t, h in (KG_VN[0]['doc'][0], KG_VN[2]['doc'][0], KG_VN[3]['doc'][0]))}</div>
  <p class="kgh-phu hien-dan"><a href="{_GHM}">Đọc cả mười lăm bài ở Góc Hiểu mình →</a></p>
</div></section>
{kg_moi_tranh('vn', 'moi-trong-khong-gian')}
<section class="muc dai-phu" id="mot-phut"><div class="khung" style="max-width:760px">
  {tieu_muc('·', 'Một phút tĩnh tâm', 'Thở cùng tôi', 'Hít vào 4 giây, thở ra 6 giây. Bài hướng dẫn từng bước nằm ở mục Thực hành.', lop='chu-vua', sen=False)}
  <div class="nhom-nut hien-dan" style="justify-content:center"><a href="#" class="nut" data-mo-tho>1 phút tĩnh tâm</a><a class="nut vien" href="bai-viet/tho-4-6.html">Thực hành Thở 4–6 →</a><a class="nut vien" href="bai-viet/tho-tinh-thuc.html">Hơi thở tỉnh thức từng bước →</a></div>
</div></section>
<section class="muc kgh-sang"><div class="khung kgh-hep giua">
  <p class="hien-dan">Muốn tìm bài tập cụ thể cho thân và hơi thở? Mục Thực hành có sẵn từng bước. Muốn hiểu con đường phía sau? Mời bạn sang Hành trình tỉnh thức.</p>
  <div class="nhom-nut hien-dan" style="justify-content:center"><a class="nut" href="phap-lanh.html">Đi đến Thực hành →</a><a class="nut vien" href="hanh-trinh-tt.html">Hành trình tỉnh thức</a></div>
  <p class="kgh-ve">Nếu một câu hỏi chạm vào điều bạn đang mang, hãy <a href="{ZALO}" target="_blank" rel="noopener">nhắn cho tôi qua Zalo</a>. Đôi khi chỉ cần có người nghe.</p>
</div></section>
'''

# ===== ĐÈN MINH TÂM · NĂM NHÓM SUY NGẪM (Thầy gửi đặc tả 12/12/2026) =====
# Chuyên mục /khong-gian/den-minh-tam/nam-nhom-suy-ngam/ + 5 trang nhóm /khong-gian/den-minh-tam/<nhóm>/.
# Chữ lấy nguyên văn đặc tả. Chủ đề chưa có bài ghi "Đang biên soạn". KHÔNG tự viết bài: bài nền tảng chờ Thầy gửi hoặc duyệt.
# Chỗ chồng lấn với trang khác: chỉ liên kết sang trang gốc (lq = bài liên quan đã có; noi = nơi khác trên web), không chép lại.
# Thêm bài: thêm dict vào NNSN_BAI (nhom = khóa nhóm, cd = tên chủ đề đúng như trong NNSN, tang = Khai mở | Chiêm nghiệm | Thực hành, 6 phần).
_GTT = 'thuc-hanh/goc-thien-tap/'
_GYH = 'nhan-y-dao/tri-thuc/goc-yhct/'
NNSN_DAN = 'Có những điều không thể hiểu chỉ bằng việc đọc. Cần có những phút giây lắng lại, quan sát và chiêm nghiệm để mỗi người tự nhận ra con đường của mình.'
NNSN_TINH_THAN = 'Đọc để hiểu, suy ngẫm để nhận ra, thực hành để chuyển hóa và cuối cùng là trở về với chính mình.'
NNSN = [
    dict(khoa='minh-tam', ten='Minh tâm', bt='den', nhan='QUAN SÁT TÂM · HIỂU MÌNH · CHUYỂN HÓA',
         thong_diep='Thắp sáng bên trong để nhìn rõ chính mình.',
         trong_tam='Hiểu điều gì đang diễn ra bên trong mình?',
         mo=['Minh tâm là hành trình quay về quan sát thế giới nội tâm. Khi hiểu được tâm mình đang vận hành như thế nào, chúng ta có cơ hội nhận diện những suy nghĩ, cảm xúc, ham muốn và phản ứng đang chi phối đời sống.',
             'Không phải để phán xét bản thân, cũng không phải để cố gắng loại bỏ mọi cảm xúc, mà là học cách nhận biết, hiểu rõ và chuyển hóa những điều chưa an ổn bên trong.'],
         cd=[('Hiểu về tâm', 'Tâm là gì? Tâm vận hành như thế nào?', [('Không phải suy nghĩ nào cũng là sự thật', _GHM + 'tam-tri/khong-phai-suy-nghi-nao-cung-la-su-that/')]),
             ('Tham – Sân – Si', 'Nhận diện ba gốc rễ của những bất an.', []),
             ('Chánh niệm và tỉnh thức', 'Biết mình đang nghĩ gì, cảm nhận gì và làm gì.', [('Học cách quan sát thay vì phản ứng ngay lập tức', _GHM + 'tam-tri/hoc-cach-quan-sat-thay-vi-phan-ung-ngay-lap-tuc/')]),
             ('Cái tôi và bản ngã', 'Vì sao con người dễ bị tổn thương, tự ái và cố chấp?', []),
             ('Buông bỏ và chấp nhận', 'Học cách không bị trói buộc bởi suy nghĩ.', []),
             ('Tâm an và trí sáng', 'Nuôi dưỡng sự bình tĩnh, sáng suốt trong cuộc sống.', [('Ba ánh sáng cần nuôi dưỡng', 'tinh-thuc/den-minh-tam.html#ba-anh-sang')]),
             ('Tự nhận thức', 'Nhìn lại những khuôn mẫu suy nghĩ và hành vi của chính mình.', [('Tự soi tâm: năm câu hỏi', 'tinh-thuc/den-minh-tam.html#tu-soi-tam')])],
         hoi='Tôi có thật sự hiểu những gì đang diễn ra bên trong mình?',
         noi=[('Về nhà · Nhận biết tâm và suy nghĩ', 'vn-tam.html', 'Bước tự quan sát ban đầu: tâm mình đang ở đâu, suy nghĩ nào đang dẫn mình đi.'),
              ('Đèn Minh Tâm · Tự soi tâm', 'tinh-thuc/den-minh-tam.html#tu-soi-tam', 'Năm câu hỏi đọc chậm và tự trả lời trong lòng.')]),
    dict(khoa='dao-song', ten='Đạo sống', bt='sen', nhan='ĐẠO ĐỨC · NHÂN CÁCH · CÁCH LÀM NGƯỜI',
         thong_diep='Đạo không ở đâu xa, đạo bắt đầu từ cách chúng ta sống.',
         trong_tam='Nên sống và đối xử với mọi người như thế nào?',
         mo=['Đạo sống không phải là những lời nói cao siêu hay những nguyên tắc chỉ tồn tại trong sách vở. Đạo thể hiện qua từng suy nghĩ, lời nói, hành động và cách con người đối xử với bản thân, gia đình, cộng đồng và thiên nhiên.',
             'Một người sống có đạo không nhất thiết phải nói nhiều về đạo lý. Điều quan trọng là biết sống tử tế, có trách nhiệm, biết ơn và có lòng thương người.'],
         cd=[('Đạo làm người', 'Nhân nghĩa, lễ, trí, tín và lòng tử tế.', []),
             ('Lòng biết ơn', 'Biết trân trọng những gì đang có.', []),
             ('Khiêm nhường', 'Học cách lắng nghe và nhìn nhận giới hạn của mình.', []),
             ('Từ bi và bao dung', 'Hiểu người trước khi phán xét người.', []),
             ('Nhân quả trong đời sống', 'Suy ngẫm về mối liên hệ giữa hành động và kết quả.', []),
             ('Trách nhiệm và tự chủ', 'Làm chủ hành vi, lời nói và lựa chọn.', []),
             ('Đạo trong gia đình', 'Hiếu kính, yêu thương và sự thấu hiểu giữa các thế hệ.', []),
             ('Đạo trong công việc', 'Chân thật, tận tâm và giữ chữ tín.', [])],
         hoi='Tôi đang sống như thế nào với chính mình và những người xung quanh?',
         noi=[('Đèn Minh Tâm · Biết ơn nhân duyên', 'tinh-thuc/den-minh-tam.html#biet-on-nhan-duyen', 'Thực hành thắp đèn mỗi ngày và gieo duyên tùy tâm.')]),
    dict(khoa='van-hoa-phuong-dong', ten='Văn hóa phương Đông', bt='am-duong', nhan='MINH TRIẾT · ÂM DƯƠNG · THUẬN TỰ NHIÊN',
         thong_diep='Hiểu quy luật tự nhiên để sống hài hòa với tự nhiên.',
         trong_tam='Những minh triết cổ có thể giúp ta hiểu tự nhiên ra sao?',
         mo=['Văn hóa phương Đông lưu giữ nhiều hệ thống tư tưởng, triết học và kinh nghiệm dưỡng sinh được hình thành qua hàng nghìn năm.',
             'Thông qua việc tìm hiểu Âm Dương, Ngũ Hành, Kinh Dịch, dưỡng sinh và các tư tưởng triết học cổ phương Đông, chúng ta có thể tiếp cận những cách nhìn khác nhau về con người, tự nhiên và sự vận động của đời sống.',
             'Đây là không gian tìm hiểu, đối chiếu và ứng dụng những giá trị phù hợp vào đời sống hiện đại, không tuyệt đối hóa cổ thư hay xem mọi quan niệm truyền thống là kết luận khoa học.'],
         cd=[('Triết lý Âm Dương', 'Hai mặt đối lập và bổ sung trong tự nhiên.', [('Góc YHCT · Âm dương (3 bài)', _GYH + 'am-duong/')]),
             ('Ngũ Hành', 'Mộc – Hỏa – Thổ – Kim – Thủy và hệ thống tư duy tương sinh, tương khắc.', [('Góc YHCT · Ngũ hành (3 bài)', _GYH + 'ngu-hanh/')]),
             ('Kinh Dịch', 'Tư tưởng biến dịch và quy luật vận động.', []),
             ('Đạo Đức Kinh', 'Tư tưởng vô vi, thuận tự nhiên và biết đủ.', []),
             ('Văn hóa dưỡng sinh phương Đông', 'Quan niệm chăm sóc thân thể theo mùa và hoàn cảnh sống.', [('Đồng hồ sinh học tạng phủ', DH_TEN)]),
             ('Thiên nhân hợp nhất', 'Mối liên hệ giữa con người và môi trường tự nhiên.', []),
             ('Y học cổ truyền', 'Những nền tảng triết lý trong nhận thức về sức khỏe.', [('Góc YHCT (15 bài)', _GYH)]),
             ('Tinh hoa văn hóa phương Đông', 'Những giá trị có thể ứng dụng vào cuộc sống hiện đại.', [])],
         hoi='Tôi có đang sống hài hòa với những quy luật tự nhiên?',
         noi=[('Sức khỏe · Góc YHCT', _GYH, 'Âm dương, ngũ hành, tạng phủ, kinh lạc dưới góc nhìn chăm sóc sức khỏe. Ở đây chỉ bàn phần minh triết và văn hóa, không lặp lại kiến thức YHCT.')]),
    dict(khoa='thien-trong-doi-song', ten='Thiền trong đời sống', bt='thien', nhan='CHÁNH NIỆM · HIỆN TẠI · THỰC HÀNH',
         thong_diep='Thiền không chỉ là ngồi yên, mà còn là cách ta sống trong từng khoảnh khắc.',
         trong_tam='Làm thế nào để thực hành tỉnh thức mỗi ngày?',
         mo=['Thiền trong đời sống hướng đến việc đưa sự tỉnh thức ra khỏi không gian thực hành và trở thành một phần tự nhiên của sinh hoạt hằng ngày.',
             'Chúng ta có thể thực tập khi thở, ăn, đi, đứng, làm việc, giao tiếp và nghỉ ngơi. Mỗi hoạt động đều có thể trở thành cơ hội để quay về nhận biết chính mình.',
             'Không cần đợi đến khi có một không gian thật yên tĩnh mới bắt đầu thực hành. Sự tỉnh thức có thể được nuôi dưỡng ngay giữa đời sống bình thường.'],
         cd=[('Thiền hơi thở', 'Trở về với hơi thở tự nhiên.', [('Hơi thở – Điểm tựa gần gũi nhất của sự tỉnh thức', _GTT + 'thuc-hanh-hoi-tho/hoi-tho-diem-tua-gan-gui-nhat-cua-su-tinh-thuc/')]),
             ('Thiền hành', 'Tỉnh thức trong từng bước chân.', [('Thiền trong khi đi – Mỗi bước chân là một cơ hội trở về', _GTT + 'chanh-niem-trong-doi-song/thien-trong-khi-di-moi-buoc-chan-la-mot-co-hoi-tro-ve/')]),
             ('Thiền ăn', 'Ăn trong sự biết ơn và nhận biết.', []),
             ('Thiền trong công việc', 'Làm một việc với sự có mặt trọn vẹn.', [('Thiền trong những việc bình thường', _GTT + 'chanh-niem-trong-doi-song/thien-trong-nhung-viec-binh-thuong-song-tinh-thuc-ngay-giua-cuoc-doi/')]),
             ('Thiền trong giao tiếp', 'Lắng nghe sâu và nói lời có ý thức.', []),
             ('Thiền trước khi ngủ', 'Thả lỏng thân tâm, nhìn lại một ngày.', [('Một bài thiền buổi tối – Nhẹ nhàng khép lại một ngày', _GTT + 'audio-huong-dan/mot-bai-thien-buoi-toi-nhe-nhang-khep-lai-mot-ngay/')]),
             ('Thiền giữa cuộc sống bận rộn', 'Tìm sự tĩnh lặng ngay trong những hoạt động thường ngày.', [('Ba hơi thở tỉnh thức giữa một ngày bận rộn', _GTT + 'thuc-hanh-hoi-tho/ba-hoi-tho-tinh-thuc-giua-mot-ngay-ban-ron/')]),
             ('Thực tập tỉnh thức', 'Những bài thực hành ngắn dành cho mọi người.', [('Thực hành · Một ngày tỉnh thức', 'thuc-hanh/mot-ngay-tinh-thuc/')])],
         hoi='Trong những việc mình đang làm mỗi ngày, có bao nhiêu lần tôi thật sự có mặt?',
         noi=[('Thực hành · Góc Thiền tập', _GTT, 'Nơi gốc của các bài thiền, hơi thở và Tứ oai nghi có hướng dẫn từng bước. Ở đây là phần suy ngẫm: vì sao thiền có mặt trong đời sống.')]),
    dict(khoa='suy-ngam-nhan-sinh', ten='Suy ngẫm nhân sinh', bt='con-duong', nhan='CON NGƯỜI · CUỘC ĐỜI · LẼ SỐNG',
         thong_diep='Hiểu cuộc đời để biết trân trọng hành trình mình đang đi.',
         trong_tam='Cuộc đời có những giá trị và bài học gì?',
         mo=['Cuộc đời là một hành trình có vui buồn, được mất, thành bại, gặp gỡ và chia ly. Mỗi trải nghiệm đều có thể trở thành một bài học nếu chúng ta biết dừng lại để nhìn sâu và suy ngẫm.',
             'Suy ngẫm nhân sinh là nơi chia sẻ những câu chuyện, trải nghiệm và góc nhìn về con người, cuộc sống, thời gian, tuổi tác, hạnh phúc và sự vô thường.',
             'Không nhằm đưa ra một đáp án đúng cho tất cả mọi người, mà mở ra những góc nhìn để mỗi người tự chiêm nghiệm và tìm thấy ý nghĩa sống của riêng mình.'],
         cd=[('Hiểu về cuộc đời', 'Sinh – lão – bệnh – tử và những quy luật của kiếp người.', []),
             ('Được và mất', 'Học cách nhìn nhận thành công, thất bại và sự thay đổi.', []),
             ('Vô thường', 'Hiểu rằng mọi thứ đều đang vận động và đổi thay.', []),
             ('Hạnh phúc và khổ đau', 'Hạnh phúc thực sự đến từ đâu?', []),
             ('Tuổi tác và trưởng thành', 'Những bài học theo từng giai đoạn cuộc đời.', []),
             ('Nhân duyên và gặp gỡ', 'Những mối quan hệ trong hành trình làm người.', []),
             ('Cô đơn và tự tại', 'Học cách sống bình an với chính mình.', []),
             ('Sống có ý nghĩa', 'Điều gì thật sự đáng để chúng ta dành thời gian?', []),
             ('Những câu chuyện nhân sinh', 'Những câu chuyện nhỏ, bài học lớn.', []),
             ('Suy ngẫm cuối ngày', 'Những lời nhắc nhở để mỗi người nhìn lại chính mình.', [])],
         hoi='Nếu nhìn lại hành trình đã qua, điều gì là giá trị thật sự mà tôi muốn giữ lại?',
         noi=[('Không gian · Chiêm nghiệm cuộc sống', 'thong-diep.html', 'Nhóm 6 của Hành trình tỉnh thức, có các chủ đề gần (vô thường, nhân duyên, buông bỏ, biết đủ). Đang chờ Thầy chọn: gộp về một nơi hay giữ hai góc nhìn.')]),
]
NNSN_BA_TANG = [('Tầng 1', 'Khai mở', 'Những bài viết ngắn giúp độc giả tiếp cận và hiểu chủ đề.', 'sach'),
                ('Tầng 2', 'Chiêm nghiệm', 'Những bài phân tích sâu, kết nối triết lý và thực tiễn.', 'den'),
                ('Tầng 3', 'Thực hành', 'Bài tập, hướng dẫn và phương pháp ứng dụng vào đời sống.', 'yoga')]
NNSN_MAU = [('Tên chủ đề', 'Tiêu đề ngắn gọn, gợi mở suy nghĩ.'),
            ('Mở đầu – Gợi vấn đề', 'Đưa ra một tình huống hoặc câu hỏi gần gũi với cuộc sống.'),
            ('Chiêm nghiệm – Khai mở', 'Phân tích vấn đề qua góc nhìn triết lý, văn hóa, đạo sống hoặc trải nghiệm thực tế.'),
            ('Liên hệ đời sống', 'Đưa tri thức vào hoàn cảnh thực tế để người đọc tự đối chiếu.'),
            ('Thực hành – Ứng dụng', 'Một bài tập nhỏ hoặc một việc có thể thực hiện ngay.'),
            ('Lời kết – Suy ngẫm', 'Một câu hỏi hoặc lời nhắn để người đọc tiếp tục chiêm nghiệm.')]
NNSN_TUYEN_NGON = ['Đèn Minh Tâm không phải là nơi đưa ra những chân lý để mọi người tin theo, mà là không gian chia sẻ những góc nhìn, tri thức và trải nghiệm để mỗi người tự soi sáng hành trình của mình.',
                   'Có những điều cần được học hỏi. Có những điều cần được thực hành. Và cũng có những điều chỉ khi tự mình trải nghiệm, chúng ta mới thật sự thấu hiểu.',
                   'Mỗi bài viết là một ngọn đèn nhỏ.',
                   'Không làm thay con đường của ai, không quyết định thay cuộc đời của ai, chỉ mong giúp mỗi người có thêm ánh sáng để nhìn rõ chính mình.']
NNSN_GHI = 'Những bài viết ở đây là chiêm nghiệm và góc nhìn văn hóa, không phải kết luận khoa học, cũng không thay thế lời khuyên y khoa.'
# 50 bài nền tảng (Thầy gửi 12/12/2026, file Word "Thư viện Đèn Minh Tâm · 50 bài viết nền tảng"): nguyên văn ở noi-dung/den-minh-tam-50-bai.json
# (tách từ noi-dung/den-minh-tam-50-bai-goc.docx). Mỗi bài: tiêu đề, mô tả ngắn, nội dung, thực hành gợi ý, câu hỏi suy ngẫm, SEO (tiêu đề, từ khóa, slug).
# Thêm bài: thêm bản ghi vào JSON (nhom = khóa nhóm, seo.slug). Gắn bài vào chủ đề: NNSN_GAN (số bài → tên chủ đề đúng như trong NNSN).
NNSN_BAI = json.loads((pathlib.Path(__file__).resolve().parent / 'noi-dung' / 'den-minh-tam-50-bai.json').read_text(encoding='utf-8'))
NNSN_GAN = {1: 'Hiểu về tâm', 3: 'Tham – Sân – Si', 4: 'Chánh niệm và tỉnh thức', 5: 'Cái tôi và bản ngã', 6: 'Buông bỏ và chấp nhận', 7: 'Tâm an và trí sáng', 8: 'Tự nhận thức',
            11: 'Đạo làm người', 12: 'Đạo làm người', 13: 'Lòng biết ơn', 14: 'Khiêm nhường', 15: 'Từ bi và bao dung', 16: 'Nhân quả trong đời sống', 17: 'Trách nhiệm và tự chủ', 18: 'Đạo trong gia đình', 19: 'Đạo trong công việc',
            21: 'Triết lý Âm Dương', 22: 'Ngũ Hành', 23: 'Kinh Dịch', 24: 'Đạo Đức Kinh', 25: 'Thiên nhân hợp nhất', 26: 'Văn hóa dưỡng sinh phương Đông', 27: 'Y học cổ truyền', 28: 'Văn hóa dưỡng sinh phương Đông', 29: 'Tinh hoa văn hóa phương Đông',
            31: 'Thiền hơi thở', 32: 'Thiền hành', 33: 'Thiền ăn', 34: 'Thiền trong công việc', 35: 'Thiền trong giao tiếp', 36: 'Thiền trước khi ngủ', 37: 'Thiền giữa cuộc sống bận rộn', 40: 'Thực tập tỉnh thức',
            41: 'Hiểu về cuộc đời', 42: 'Được và mất', 43: 'Vô thường', 44: 'Hạnh phúc và khổ đau', 45: 'Tuổi tác và trưởng thành', 46: 'Nhân duyên và gặp gỡ', 47: 'Cô đơn và tự tại', 50: 'Sống có ý nghĩa'}
for _b in NNSN_BAI:
    _b['slug'] = _b['seo']['slug']
    _b['cd'] = NNSN_GAN.get(_b['so'], '')


def _nnsn_bai_khoa(b):
    return f'nnsn/{b["nhom"]}/{b["slug"]}.html'


def _nnsn_khoa(n):
    return f'nnsn-{n["khoa"]}.html'


# Ảnh đại diện từng bài: assets/img/den-minh-tam/bai-NN-{480,720}.webp/.jpg, cắt từ kho ảnh (anh-goc/den-minh-tam/tao_anh.py), không mặt người.
NNSN_ALT = (['Đèn lồng sen tỏa sáng bên cánh cửa gỗ'] + ['Bàn học gỗ bên cửa sổ rừng tre, sách mở, đèn và chén trà'] * 9 +
            ['Cổng gỗ mái ngói giữa rừng tre, lối đá nhỏ dẫn vào'] * 10 +
            ['Mẹt tre đựng gừng, sả và lá thảo dược'] * 7 + ['Lá thảo dược, gừng và sả bó trên mẹt tre', 'Góc bàn học gỗ có sách mở bên ghế mây', 'Sách mở và sổ tay trên bàn gỗ'] +
            ['Hiên gỗ giữa vườn cây, tấm thảm tập trải dưới nắng'] * 8 + ['Người ngồi thiền quay lưng trên tảng đá, đón bình minh trên núi sương', 'Tấm thảm tập trên sàn gỗ giữa vườn xanh'] +
            ['Lối đá giữa cỏ hoa trong nắng sớm', 'Bàn trà nhỏ, sách và gối ngồi sau cánh cửa gỗ', 'Hoa hồng nhạt bên lối đá', 'Ấm trà và chén trà trên bàn đá',
             'Dòng nước từ ống tre chảy xuống hồ đá', 'Đèn lồng sen tỏa sáng bên cánh cửa gỗ', 'Người khách đeo ba lô đi trên con đường núi lúc bình minh',
             'Đèn lồng tre tỏa sáng trong vòm cửa gỗ', 'Ống tre dẫn nước xuống chậu đá giữa lối đi', 'Đóa sen hồng nở trên mặt hồ'])
# Bài cần bổ sung nguồn tham khảo trước khi xuất bản chính thức (Thầy dặn 12/12/2026: Phật học, Đạo Đức Kinh, Kinh Dịch, YHCT)
NNSN_NGUON = {3, 6, 16, 21, 22, 23, 24, 25, 27, 28, 41, 43, 46}


def nnsn_anh(b, goc, lop='', w=720):
    n = f'{goc}assets/img/den-minh-tam/bai-{b["so"]:02d}'
    return (f'<picture class="{lop}"><source srcset="{n}-480.webp 480w, {n}-720.webp 720w" sizes="(max-width:600px) 100vw, {w}px" type="image/webp">'
            f'<img src="{n}-720.jpg" alt="{NNSN_ALT[b["so"] - 1]}" width="720" height="480" loading="lazy"></picture>')


def nnsn_the(ds, goc=''):
    """Thẻ gọn: ảnh + tên + mô tả ngắn."""
    return '<div class="nnsn-the-luoi">' + ''.join(
        f'<a class="nnsn-the hien-dan" href="{goc}{_nnsn_bai_khoa(b)}">{nnsn_anh(b, goc, "nnsn-the__anh", 360)}'
        f'<span class="nnsn-the__chu"><b>{b["ten"]}</b><span>{b["mo_ta"]}</span></span></a>' for b in ds) + '</div>'


def nnsn_bai_trang(b):
    """Trang một bài: tên là H1, mô tả ngắn làm lời dẫn, ảnh, nội dung, thực hành gợi ý, câu hỏi suy ngẫm (nguyên văn) + ô ghi riêng, bài liên quan."""
    i = next(k for k, x in enumerate(NNSN) if x['khoa'] == b['nhom'])
    n = NNSN[i]
    cung = [x for x in NNSN_BAI if x['nhom'] == b['nhom']]
    j = cung.index(b)
    truoc = cung[j - 1] if j > 0 else None
    sau = cung[j + 1] if j + 1 < len(cung) else None
    lien = [cung[(j + k) % len(cung)] for k in (1, 2, 3)]
    lq = next((x[2] for x in n['cd'] if x[0] == b['cd']), [])
    g = '../../'
    nguon = ('<div class="kgh-doc nnsn-nguon"><b>Nguồn tham khảo</b><span>Đang bổ sung. Bài thuộc bản nội dung nền tảng 1.0; nguồn kinh điển và tài liệu tham khảo sẽ được ghi rõ ở đây.</span></div>'
             if b['so'] in NNSN_NGUON else '')
    return f'''{chuong_dau(f'{i + 1:02d}', n['ten'], b['ten'], 'Đèn Minh Tâm · Năm nhóm suy ngẫm', b['mo_ta'], goc=g)}
<section class="muc" style="padding-top:clamp(30px,4vw,60px)"><div class="khung bai nnsn-bai">
  {nnsn_anh(b, g, 'nnsn-bai__anh')}
  {''.join(f'<p>{p}</p>' for p in b['noi_dung'])}
  <div class="tt-an-toan nnsn-bai__th"><b>Thực hành gợi ý</b>{''.join(f'<p>{p}</p>' for p in b['thuc_hanh'])}</div>
  <div class="cc-trich"><p>{' '.join(b['hoi'])}</p><cite>CÂU HỎI SUY NGẪM</cite></div>
  <div class="nnsn-ghi-rieng" data-ghi-rieng="nnsn-{b['so']:02d}">
    <label for="ghi-{b['so']:02d}">Dừng lại một chút, viết vài dòng cho riêng mình</label>
    <textarea id="ghi-{b['so']:02d}" rows="4" placeholder="Điều mình nhận ra hôm nay…"></textarea>
    <small>Chỉ lưu trên máy của bạn, không gửi đi đâu. <button type="button" data-ghi-xoa>Xóa ghi chép</button></small>
  </div>
  {nguon}
  {''.join(f'<p class="nnsn-lq"><a href="{g}{h}">Đọc thêm trên web: {x} →</a></p>' for x, h in lq)}
  <p class="mo nnsn-ghi">{NNSN_GHI}</p>
  {nut_tuong_tac()}
</div></section>
<section class="muc dai-phu"><div class="khung">
  <p class="so-muc kgh-giua"><b>·</b><i></i>Bài liên quan</p>
  {nnsn_the(lien, g)}
  <div class="kgh-hep" style="margin:0 auto">
  <nav class="kgh-tiep" aria-label="Bài trước và sau">
    {f'<a href="{g}{_nnsn_bai_khoa(truoc)}"><small>← Bài trước</small>{truoc["ten"]}</a>' if truoc else '<span></span>'}
    {f'<a class="kgh-tiep__sau" href="{g}{_nnsn_bai_khoa(sau)}"><small>Bài tiếp →</small>{sau["ten"]}</a>' if sau else '<span></span>'}
  </nav>
  <p class="kgh-ve"><a href="{g}{_nnsn_khoa(n)}">← Nhóm {n['ten']}</a> · <a href="{g}nnsn.html">Năm nhóm suy ngẫm</a></p></div>
</div></section>'''


def _nnsn_cd(n):
    o = ''
    for t, m, lq in n['cd']:
        bai = [b for b in NNSN_BAI if b['nhom'] == n['khoa'] and b['cd'] == t]
        if bai:
            trang = ''.join(f'<a class="nnsn-cd__doc" href="{_nnsn_bai_khoa(b)}">Đọc bài: {b["ten"]} →</a>' for b in bai)
        else:
            trang = '<em>Đang biên soạn</em>'
        lien = ''.join(f'<a class="nnsn-cd__lq" href="{h}">Đọc trước: {x} →</a>' for x, h in lq)
        o += f'<li class="hien-dan"><b>{t}</b><span>{m}</span><span class="nnsn-cd__bai">{trang}{lien}</span></li>'
    return f'<ol class="nnsn-cd">{o}</ol>'


def nnsn_nhom_trang(i):
    n = NNSN[i]
    truoc = NNSN[i - 1] if i > 0 else None
    sau = NNSN[i + 1] if i + 1 < len(NNSN) else None
    noi = ''.join(f'<li><a href="{h}">{t} →</a><span>{m}</span></li>' for t, h, m in n['noi'])
    return f'''{chuong_dau(f'{i + 1:02d}', 'Năm nhóm suy ngẫm', n['ten'], n['nhan'], n['thong_diep'])}
<section class="muc kgh-gioi"><div class="khung kgh-hep">
  <p class="nnsn-nhan hien-dan"><span class="nhan tam-linh">Góc nhìn văn hóa · tâm linh</span></p>
  {''.join(f'<p class="kgh-dan hien-dan">{p}</p>' for p in n['mo'])}
  <p class="nnsn-trong-tam hien-dan"><small>Nhóm này trả lời</small>{n['trong_tam']}</p>
</div></section>
<section class="muc" id="bai-viet"><div class="khung">
  {tieu_muc('·', 'Bài nền tảng', 'Bài viết', lop='chu-vua', sen=False)}
  {nnsn_the([b for b in NNSN_BAI if b['nhom'] == n['khoa']])}
</div></section>
<section class="muc dai-phu" id="chu-de"><div class="khung kgh-hep">
  {tieu_muc('·', 'Các chủ đề triển khai', 'Các chủ đề', f'{sum(1 for b in NNSN_BAI if b["nhom"] == n["khoa"])} bài nền tảng. Mỗi bài đọc độc lập và có một gợi ý thực hành.', lop='chu-vua', sen=False)}
  {_nnsn_cd(n)}
  {f'<div class="kgh-doc hien-dan nnsn-them"><b>Bài khác trong nhóm</b><ul>' + ''.join(f'<li><a href="{_nnsn_bai_khoa(b)}">{b["ten"]} →</a><span>{b["mo_ta"]}</span></li>' for b in NNSN_BAI if b['nhom'] == n['khoa'] and not b['cd']) + '</ul></div>' if any(b['nhom'] == n['khoa'] and not b['cd'] for b in NNSN_BAI) else ''}
  {f'<div class="kgh-doc hien-dan nnsn-noi"><b>Có ở nơi khác trên web</b><span>Để không lặp lại, phần này chỉ dẫn sang trang gốc</span><ul>{noi}</ul></div>' if noi else ''}
</div></section>
<section class="muc"><div class="khung kgh-hep">
  <div class="cc-trich hien-dan"><p>{n['hoi']}</p><cite>CÂU HỎI SUY NGẪM</cite></div>
  <nav class="kgh-tiep hien-dan" aria-label="Nhóm trước và sau">
    {f'<a href="{_nnsn_khoa(truoc)}"><small>← Nhóm trước</small>{truoc["ten"]}</a>' if truoc else '<span></span>'}
    {f'<a class="kgh-tiep__sau" href="{_nnsn_khoa(sau)}"><small>Nhóm tiếp →</small>{sau["ten"]}</a>' if sau else '<span></span>'}
  </nav>
  <p class="kgh-ve hien-dan"><a href="nnsn.html">← Năm nhóm suy ngẫm</a> · <a href="tinh-thuc/den-minh-tam.html">Đèn Minh Tâm</a></p>
  <p class="mo nnsn-ghi hien-dan">{NNSN_GHI}</p>
</div></section>'''


def _nnsn_duong():
    o = ''
    for i, n in enumerate(NNSN, 1):
        mau = ' · '.join(t for t, _, _ in n['cd'][:3])
        o += (f'<li class="kgh-chang hien-dan"><a href="{_nnsn_khoa(n)}"><span class="kgh-chang__so">{i:02d}</span>'
              f'<span class="kgh-chang__chu"><b>{n["ten"]}</b><span>{n["thong_diep"]}</span><small>{mau}…</small></span>'
              f'<i>Bước vào →</i></a></li>')
    return f'<ol class="kgh-duong">{o}</ol>'


# Tranh "Năm nhóm suy ngẫm · Soi lại bước chân mình" (Thầy gửi 12/12/2026): 5 ô tròn là nút vào 5 nhóm, ô giữa vào chuyên mục. Gốc anh-goc/bia/nam-nhom-suy-ngam-goc-thay-gui.png.
NNSN_O = [(0, 37.3, 18.5, 25.2, 18.1), (1, 66.7, 30.8, 24.6, 21.4), (2, 59.6, 55.8, 24.6, 22.8), (3, 15.4, 56.5, 25.4, 21.7), (4, 8.8, 30.4, 25, 22.1)]
NNSN_ALT_TRANH = ('Tranh Năm nhóm suy ngẫm, Soi lại bước chân mình: năm ô tròn quanh vòng sáng giữa rừng tre: Minh tâm (ngọn đèn dầu), Đạo sống (hoa sen), '
                  'Văn hóa phương Đông (mái ngói và chuông gió), Thiền trong đời sống (người ngồi thiền ngược sáng đón bình minh), Suy ngẫm nhân sinh (chồng đá và chồi non)')


def nnsn_tranh(goc='', tam='nnsn.html', ma='h2-nnsn-tranh'):
    vung = [(goc + _nnsn_khoa(NNSN[i]), NNSN[i]['ten'], x, y, w, h) for i, x, y, w, h in NNSN_O] + [(goc + tam, 'Năm nhóm suy ngẫm', 35, 38, 30, 25)]
    return bia_tranh('nam-nhom-suy-ngam', NNSN_ALT_TRANH, 'Năm nhóm suy ngẫm · Soi lại bước chân mình', vung=vung, goc=goc, w=1140, h=1380, the='h2', ma=ma,
                     lop='nnsn-tranh', ca_tranh=True, them='<p class="bia-tranh__nhan">Chạm từng ô tròn để bước vào nhóm</p>')


nnsn_trang = f'''{chuong_dau('·', 'Đèn Minh Tâm', 'Năm nhóm suy ngẫm', 'Đức Nghiêm Trí · Đèn Minh Tâm', NNSN_DAN)}
<section class="muc kgh-gioi"><div class="khung kgh-hep">
  <p class="nnsn-nhan hien-dan"><span class="nhan tam-linh">Góc nhìn văn hóa · tâm linh</span></p>
  <p class="nnsn-tinh-than hien-dan">{NNSN_TINH_THAN}</p>
</div></section>
{nnsn_tranh(tam='#phan-biet')}
<section class="muc" style="padding-top:clamp(20px,3vw,40px)"><div class="khung kgh-hep">
  {_nnsn_duong()}
</div></section>
<section class="muc dai-phu" id="phan-biet"><div class="khung kgh-hep">
  {tieu_muc('·', 'Ranh giới nội dung', 'Mỗi nhóm trả lời một câu hỏi', 'Để nội dung không lặp lại, và tạo thành một hành trình từ bên trong ra đời sống.', lop='chu-vua', sen=False)}
  <dl class="nnsn-bang hien-dan">{''.join(f'<div><dt><a href="{_nnsn_khoa(n)}">{n["ten"]}</a></dt><dd>{n["trong_tam"]}</dd></div>' for n in NNSN)}</dl>
</div></section>
<section class="muc" id="ba-tang"><div class="khung">
  {tieu_muc('·', 'Thư viện tri thức có chiều sâu', 'Ba tầng nội dung', 'Không chỉ cung cấp kiến thức mà còn giúp người đọc từng bước chuyển hóa nhận thức thành hành động.', lop='chu-vua', sen=False)}
  <div class="luoi luoi-3 nnsn-tang">{''.join(f'<div class="the gm-hanh hien-dan">{bt(b, "bt gm-hanh__bt")}<small>{s}</small><h3>{t}</h3><p>{m}</p></div>' for s, t, m, b in NNSN_BA_TANG)}</div>
</div></section>
<section class="muc dai-phu" id="mau-bai"><div class="khung tt-doc">
  {tieu_muc('·', 'Cấu trúc chuẩn', 'Một bài viết gồm sáu phần', lop='chu-vua', sen=False)}
  <ol class="dmt-buoc hien-dan">{''.join(f'<li><span>{i}</span><p><b>{t}</b><br>{m}</p></li>' for i, (t, m) in enumerate(NNSN_MAU, 1))}</ol>
</div></section>
<section class="muc" id="tuyen-ngon"><div class="khung tt-doc">
  {tieu_muc('·', 'Tuyên ngôn', 'Tuyên ngôn nội dung Đèn Minh Tâm', lop='chu-vua', sen=False)}
  <div class="nnsn-tn hien-dan">{''.join(f'<p>{p}</p>' for p in NNSN_TUYEN_NGON)}
    <p class="nnsn-tn__ky"><b>Đức Nghiêm Trí</b>Hiểu mình · Biết chăm sóc · Sống tỉnh thức.</p></div>
  <p class="mo nnsn-ghi hien-dan">{NNSN_GHI}</p>
  <p class="kgh-ve hien-dan"><a href="tinh-thuc/den-minh-tam.html">← Trở lại Đèn Minh Tâm</a></p>
</div></section>'''

# Trang Đèn Minh Tâm: sơ đồ năm nhóm cũ (chủ đề tạm) nay dẫn vào chuyên mục mới
_i0 = den_minh_tam_trang.index('<section class="muc" style="padding-top:clamp(50px,7vw,90px)"><div class="khung">')
_i1 = den_minh_tam_trang.index('</section>', _i0) + len('</section>')
den_minh_tam_trang = den_minh_tam_trang[:_i0] + f'''<section class="muc" style="padding-top:clamp(50px,7vw,90px)" id="nam-nhom-suy-ngam"><div class="khung">
  <p class="nnsn-tinh-than hien-dan">{NNSN_DAN}</p>
</div>
{nnsn_tranh('../', ma='h2-nnsn-dmt')}
<div class="khung">
  <div class="nhom-nut hien-dan" style="justify-content:center;margin-top:18px"><a class="nut" href="../nnsn.html">Vào Năm nhóm suy ngẫm →</a></div>
</div></section>''' + den_minh_tam_trang[_i1:]
KG_HT[4]['cd'].insert(1, ('Năm nhóm suy ngẫm', 'nnsn.html'))

DUONG.update({'nnsn.html': 'khong-gian/den-minh-tam/nam-nhom-suy-ngam/', **{_nnsn_khoa(n): f'khong-gian/den-minh-tam/{n["khoa"]}/' for n in NNSN},
              **{_nnsn_bai_khoa(b): f'khong-gian/den-minh-tam/{b["nhom"]}/{b["slug"]}/' for b in NNSN_BAI}})
TEN_DUONG.update({'khong-gian/den-minh-tam/nam-nhom-suy-ngam/': 'Năm nhóm suy ngẫm', **{f'khong-gian/den-minh-tam/{n["khoa"]}/': n['ten'] for n in NNSN},
                  **{f'khong-gian/den-minh-tam/{b["nhom"]}/{b["slug"]}/': b['ten'] for b in NNSN_BAI}})
for _b in NNSN_BAI:
    ANH_OG[_nnsn_bai_khoa(_b)] = f'den-minh-tam/bai-{_b["so"]:02d}-720.jpg'
for _n in NNSN:
    CHA_RIENG[f'khong-gian/den-minh-tam/{_n["khoa"]}/'] = 'khong-gian/den-minh-tam/nam-nhom-suy-ngam/'
NNSN_TRANG = [('nnsn.html', 'Năm nhóm suy ngẫm · Đèn Minh Tâm · Đức Nghiêm Trí',
               'Năm nhóm suy ngẫm của Đèn Minh Tâm: Minh tâm, Đạo sống, Văn hóa phương Đông, Thiền trong đời sống, Suy ngẫm nhân sinh. Đọc để hiểu, suy ngẫm để nhận ra, thực hành để chuyển hóa.', nnsn_trang, '')] + [
    (_nnsn_khoa(n), f'{n["ten"]} · Năm nhóm suy ngẫm · Đức Nghiêm Trí', f'{n["ten"]}: {n["thong_diep"]} {n["mo"][0]}'[:300], nnsn_nhom_trang(i), '') for i, n in enumerate(NNSN)] + [
    (_nnsn_bai_khoa(b), b['seo']['tieu_de'].replace(' | ', ' · '), b['mo_ta'], nnsn_bai_trang(b), '../../') for b in NNSN_BAI]


# ---- Nhóm có trang gốc sẵn: thêm khối "Trong nhóm này" ở cuối trang ----
thong_diep = chuong_dau('06', 'Hành trình tỉnh thức', 'Chiêm nghiệm cuộc sống', '', KG_HT[5]['mo']) + kg_nhom_khoi(KG_HT, 5).replace(
    f'<h2 class="hien-dan">Trong nhóm {KG_HT[5]["ten"]}</h2>\n  <p class="kgh-nhom__mo hien-dan">{KG_HT[5]["mo"]}</p>', '<h2 class="hien-dan">Các chủ đề</h2>', 1)
triet_ly += kg_nhom_khoi(KG_HT, 1, goc='../')
# Thầy 12/12/2026 "Làm cả 2": bài thực hành từng bước của Hơi thở tỉnh thức sang Thực hành (trang gốc /phap-lanh/moi-ngay/hoi-tho-tinh-thuc/).
# Trang Không gian chỉ giữ phần vì sao + một lối dẫn sang. Nội dung HT_BAI, HT_AN_TOAN giữ nguyên văn.
_HT_CU = hoi_tho_trang[hoi_tho_trang.index('<section class="muc dai-phu" id="bai-thuc-hanh">'):]
_HT_CU = _HT_CU[:_HT_CU.index('</section>') + len('</section>')]
hoi_tho_trang = hoi_tho_trang.replace(_HT_CU, f'''<section class="muc dai-phu" id="bai-thuc-hanh"><div class="khung tt-doc">
  {tieu_muc('02', 'Thực hành', 'Muốn thực hành từng bước?', 'Ở đây là lý do vì sao. Cách làm từng bước nằm ở mục Thực hành.', lop='chu-vua', sen=False)}
  <div class="nhom-nut hien-dan" style="justify-content:center"><a class="nut" href="bai-viet/tho-tinh-thuc.html">Bài thực hành hơi thở tỉnh thức →</a></div>
</div></section>''', 1)
tho_tinh_thuc = f'''
{chuong_dau('·', 'Thực hành', 'Hơi thở tỉnh thức', 'Một ngày tỉnh thức', 'Bài thực hành từng bước. Thời lượng gợi ý: 1–3 phút khi mới bắt đầu.', goc='../')}
<section class="muc" style="padding-top:clamp(30px,4vw,60px)"><div class="khung tt-doc">
  <ol class="dmt-buoc hien-dan">{''.join(f'<li><span>{i}</span><p>{x}</p></li>' for i, x in enumerate(HT_BAI, 1))}</ol>
  <div class="tt-an-toan hien-dan" style="margin-top:22px">{bt('canh-bao', 'bt ht-canh-bao')}<b>Lưu ý an toàn</b><p>{HT_AN_TOAN}</p></div>
  <div class="nhom-nut hien-dan" style="justify-content:center;margin-top:28px"><a href="#" class="nut" data-mo-tho>Thở cùng tôi 1 phút</a><a class="nut vien" href="tho-4-6.html">Thở 4–6</a></div>
  <p class="kgh-ve hien-dan">Vì sao hơi thở là điểm tựa của tỉnh thức? <a href="../hoi-tho.html">Đọc ở Không gian →</a></p>
</div></section>
'''
DUONG['bai-viet/tho-tinh-thuc.html'] = 'phap-lanh/moi-ngay/hoi-tho-tinh-thuc/'
TEN_DUONG['phap-lanh/moi-ngay/hoi-tho-tinh-thuc/'] = 'Hơi thở tỉnh thức'
hoi_tho_trang += kg_nhom_khoi(KG_HT, 2)
den_minh_tam_trang += kg_nhom_khoi(KG_HT, 4, goc='../')
bieu_tuong += kg_nhom_khoi(KG_HT, 6)
cau_chuyen += kg_nhom_khoi(KG_HT, 7)
KG_TRANG_MOI = [('bai-viet/tho-tinh-thuc.html', 'Hơi thở tỉnh thức · Bài thực hành từng bước · Thực hành · Đức Nghiêm Trí',
                 'Bài thực hành hơi thở tỉnh thức từng bước, 1–3 phút khi mới bắt đầu, kèm lưu ý an toàn.', tho_tinh_thuc, '../'),
                ('kg-tinh-thuc-la-gi.html', 'Tỉnh thức là gì? · Hành trình tỉnh thức · Đức Nghiêm Trí',
                 'Hiểu đúng về tỉnh thức: không phải danh hiệu, trạng thái thần bí hay điều xa vời. Các chủ đề đang biên soạn.', kg_nhom_trang(KG_HT, 0, 'ht'), ''),
                ('tam-nhanh-yoga.html', 'Tám nhánh Yoga và hành trình người thực hành · Đức Nghiêm Trí',
                 'Tám cánh cổng của người thực hành theo cách đúc kết của Đức Nghiêm Trí, và nền tảng tám nhánh Yoga theo Yoga Sutra của Patanjali.', tam_nhanh_yoga, '')] + [
    (n['khoa'], f"{n['ten']} · Về nhà – Hiểu mình · Đức Nghiêm Trí", f"{n['ten']}: {n['mo']}", kg_nhom_trang(KG_VN, i, 'vn'), '') for i, n in enumerate(KG_VN)]


# ===== BA ÁNH SÁNG CẦN NUÔI DƯỠNG (Thầy gửi 12/12/2026): triết lý nền Thân · Tâm · Trí, Minh Tâm ở giao điểm =====
# Nguyên văn trang giới thiệu Thầy gửi (từ tiêu đề đến Lời kết), giữ "chúng tôi". Địa chỉ Thầy đề xuất: /ba-anh-sang-can-nuoi-duong/.
# Ba ánh sáng là triết lý nền; Năm nhóm suy ngẫm là hệ nội dung riêng, chỉ liên kết sang, KHÔNG nhập làm một (Thầy dặn).
# Sơ đồ Venn: mỗi vòng là một liên kết riêng (neo tới phần ánh sáng đó trong trang), vùng giữa dẫn sang Đèn Minh Tâm.
BAS_TEN = 'ba-anh-sang.html'
BAS_DAN = 'Con người không chỉ cần một cơ thể khỏe mạnh, một tâm hồn bình an hay một trí tuệ sáng suốt. Một đời sống thực sự hài hòa cần được nuôi dưỡng đồng thời cả ba phương diện ấy.'
BAS_KHOI = ['Trong hành trình làm người, chúng ta thường dành rất nhiều thời gian để chăm lo cho công việc, gia đình, tài chính và những trách nhiệm bên ngoài. Nhưng đôi khi lại quên mất ba điều căn bản đang nâng đỡ toàn bộ cuộc sống: sức khỏe của thân thể, sự an ổn của tâm hồn và sự sáng suốt của trí tuệ.',
            'Có người có một cơ thể khỏe mạnh nhưng tâm trí luôn bất an. Có người sống tình cảm, giàu lòng thương nhưng thiếu khả năng nhận định và lựa chọn. Cũng có người hiểu biết nhiều, tư duy tốt nhưng lại ít quan tâm đến sức khỏe và những cảm xúc bên trong mình.',
            'Điều đó gợi mở một cách nhìn toàn diện hơn về con người.',
            'Tại Đức Nghiêm Trí, chúng tôi nhìn nhận hành trình chăm sóc và phát triển bản thân qua ba phương diện: Thân – Tâm – Trí, được biểu đạt bằng hình ảnh ba ánh sáng cần nuôi dưỡng.',
            'Ba ánh sáng không tồn tại riêng biệt. Chúng có sự liên hệ, ảnh hưởng và nâng đỡ lẫn nhau. Khi một phương diện bị bỏ quên, đời sống tổng thể cũng có thể mất đi sự hài hòa.']
# Mỗi ánh sáng: id, số mục, nhãn, chữ vòng, tên, câu dẫn, đoạn mở, tên nhóm mục, 5 mục (tên, câu), câu hỏi, câu kết, biểu tượng, liên kết tiếp trên web
BAS_BA = [
    dict(id='sang-noi-than', so='02', nhan='Ánh sáng thứ nhất', chu='Thân', ten='Thân – Sáng nơi thân', bt='yoga',
         dan='Biết chăm sóc cơ thể là biết trân trọng sự sống.',
         mo=['Thân là nền tảng vật chất để con người tồn tại, trải nghiệm, lao động, học hỏi và thực hành những điều mình nhận thức được.',
             'Cơ thể không chỉ là hình hài bên ngoài. Đó còn là một hệ thống sống phức tạp, luôn vận động và chịu ảnh hưởng bởi chế độ ăn uống, giấc ngủ, vận động, môi trường và những thói quen hằng ngày.',
             'Chúng ta thường chỉ chú ý đến cơ thể khi đau bệnh hoặc mệt mỏi. Nhưng chăm sóc sức khỏe đúng nghĩa không nên bắt đầu từ lúc cơ thể lên tiếng cầu cứu.',
             'Đó là một quá trình chủ động quan sát, hiểu biết và nuôi dưỡng cơ thể mỗi ngày.'],
         nhom='Những điều cần nuôi dưỡng nơi thân',
         muc=[('Ăn uống có hiểu biết', 'Học cách lựa chọn thực phẩm đa dạng, phù hợp với nhu cầu cơ thể, điều kiện sống và tình trạng sức khỏe. Ăn uống không chỉ để no mà còn cần quan tâm đến chất lượng và sự cân bằng dinh dưỡng.'),
              ('Vận động và dưỡng sinh', 'Duy trì vận động phù hợp với tuổi tác và thể trạng. Yoga trị liệu, đi bộ, các bài tập dưỡng sinh, vận động khớp và điều hòa hơi thở có thể trở thành những phương pháp thực hành thiết thực.'),
              ('Nghỉ ngơi và phục hồi', 'Giấc ngủ, thời gian thư giãn và sự cân bằng giữa hoạt động với nghỉ ngơi là những yếu tố quan trọng trong chăm sóc sức khỏe.'),
              ('Hiểu và lắng nghe cơ thể', 'Nhận biết những thay đổi về thể trạng, cảm giác đau, mức độ mệt mỏi và khả năng vận động. Khi có dấu hiệu bất thường, cần tìm kiếm sự đánh giá y tế phù hợp thay vì tự suy đoán.'),
              ('Sống thuận tự nhiên', 'Tạo dựng những thói quen phù hợp với nhịp sinh hoạt, điều kiện môi trường và khả năng thích nghi của bản thân.')],
         hoi='Bạn đang thực sự chăm sóc cơ thể mình mỗi ngày, hay chỉ tìm cách khắc phục khi sức khỏe đã suy giảm?',
         ket='Ánh sáng nơi thân được nuôi dưỡng bằng sự hiểu biết, kỷ luật và lòng trân trọng cơ thể.',
         tiep=[('Thực hành mỗi ngày', 'phap-lanh.html'), ('Một ngày tỉnh thức', 'tinh-thuc/mot-ngay.html'), ('Sức khỏe và chăm sóc', 'y-dao.html')]),
    dict(id='sang-noi-tam', so='03', nhan='Ánh sáng thứ hai', chu='Tâm', ten='Tâm – Sáng nơi tâm', bt='sen',
         dan='Hiểu được tâm mình là bước đầu của sự chuyển hóa.',
         mo=['Nếu thân là nền tảng của sự sống thì tâm là thế giới nội tâm, nơi chúng ta trải nghiệm cảm xúc, suy nghĩ, mong muốn, những tổn thương và những niềm vui trong cuộc đời.',
             'Có những người không thiếu thốn vật chất nhưng vẫn cảm thấy bất an. Có những người đạt được nhiều thành tựu nhưng chưa tìm thấy sự bình yên. Cũng có những người chỉ vì một lời nói, một sự việc hoặc một ký ức mà mang theo nỗi buồn trong thời gian dài.',
             'Đôi khi, điều khiến chúng ta mệt mỏi không chỉ nằm ở hoàn cảnh bên ngoài, mà còn ở cách tâm mình tiếp nhận và phản ứng với hoàn cảnh ấy.',
             'Nuôi dưỡng ánh sáng nơi tâm không có nghĩa là loại bỏ mọi cảm xúc tiêu cực hoặc cố gắng lúc nào cũng vui vẻ.',
             'Đó là học cách nhận biết, hiểu rõ và chuyển hóa những trạng thái nội tâm bằng sự tỉnh thức.'],
         nhom='Những điều cần nuôi dưỡng nơi tâm',
         muc=[('Nhận biết chính mình', 'Học cách quan sát suy nghĩ, cảm xúc và những phản ứng thường xuất hiện trong đời sống. Biết khi nào mình đang vui, buồn, lo lắng, nóng giận hay bất an.'),
              ('Nuôi dưỡng lòng từ bi', 'Biết cảm thông với chính mình và người khác. Không vội vàng phán xét, không lấy những thiếu sót nhất thời để phủ nhận giá trị của một con người.'),
              ('Thực hành buông bỏ', 'Nhận diện những điều đang khiến bản thân bị ràng buộc bởi kỳ vọng, cố chấp, ganh đua và những chuyện đã qua. Học cách chấp nhận thực tại mà không đồng nghĩa với buông xuôi.'),
              ('Nuôi dưỡng sự biết ơn', 'Biết trân trọng những điều bình dị: sức khỏe, gia đình, những người đồng hành, cơ hội được học hỏi và từng ngày còn được sống.'),
              ('Thực hành chánh niệm', 'Đưa sự chú ý trở về với hiện tại thông qua hơi thở, thiền tập, ăn uống, đi đứng, làm việc và giao tiếp.')],
         hoi='Bạn đã dành bao nhiêu thời gian để chăm sóc thế giới bên trong mình, hay chỉ mải miết chạy theo những điều bên ngoài?',
         ket='Ánh sáng nơi tâm được nuôi dưỡng bằng sự tỉnh thức, lòng từ bi và khả năng thấu hiểu.',
         tiep=[('Về nhà – Hiểu mình', 've-nha.html'), ('Hơi thở tỉnh thức', 'hoi-tho.html'), ('Năm nhóm suy ngẫm', 'nnsn.html')]),
    dict(id='sang-noi-tri', so='04', nhan='Ánh sáng thứ ba', chu='Trí', ten='Trí – Sáng nơi trí', bt='den',
         dan='Biết suy xét để không bị dẫn dắt bởi sự thiếu hiểu biết.',
         mo=['Trí không đơn thuần là lượng kiến thức mà một người tích lũy được. Biết nhiều chưa chắc đã hiểu sâu. Có khả năng ghi nhớ chưa chắc đã biết vận dụng. Và có kiến thức chưa chắc đã có đủ sáng suốt để lựa chọn điều đúng đắn.',
             'Ánh sáng nơi trí là khả năng quan sát, học hỏi, phân tích, suy xét và nhận ra bản chất của vấn đề trong giới hạn hiểu biết của mình.',
             'Một người có trí sáng không nhất thiết phải biết tất cả. Nhưng họ biết phân biệt điều mình đã biết với điều mình chưa biết, biết đặt câu hỏi, biết kiểm chứng và sẵn sàng điều chỉnh nhận thức khi có thêm thông tin.',
             'Trí tuệ cần được nuôi dưỡng bằng học hỏi, trải nghiệm và thực hành.'],
         nhom='Những điều cần nuôi dưỡng nơi trí',
         muc=[('Học hỏi không ngừng', 'Mở rộng hiểu biết thông qua sách vở, giáo dục, trải nghiệm thực tế, quan sát thiên nhiên và giao tiếp với những người có tri thức.'),
              ('Tư duy phản biện', 'Không vội tin, không vội bác bỏ. Biết đặt câu hỏi về nguồn gốc thông tin, căn cứ và những góc nhìn khác nhau trước khi đưa ra kết luận.'),
              ('Khả năng phân biệt', 'Biết phân biệt điều cần thiết với điều không cần thiết, điều có giá trị lâu dài với những hấp dẫn nhất thời, sự thật với suy diễn.'),
              ('Trí tuệ ứng dụng', 'Chuyển kiến thức thành hành động phù hợp. Một hiểu biết chỉ thực sự có giá trị khi giúp chúng ta đưa ra những lựa chọn tốt hơn trong đời sống.'),
              ('Minh triết sống', 'Không chỉ tìm kiếm tri thức để thành công, mà còn học cách sống có trách nhiệm, biết đủ, biết dừng đúng lúc và biết tôn trọng những giá trị của con người.')],
         hoi='Những điều bạn đang tin tưởng và lựa chọn hôm nay được xây dựng trên sự hiểu biết thực sự, hay chỉ dựa vào thói quen và những điều nghe thấy từ người khác?',
         ket='Ánh sáng nơi trí được nuôi dưỡng bằng học hỏi, suy xét và sự sáng suốt.',
         tiep=[('Tri thức sức khỏe', 'tinh-thuc/thu-vien.html'), ('Học viện Sức khỏe Tỉnh thức', 'thuc-hanh.html'), ('Triết lý Sức khỏe Tỉnh thức Việt', 'tinh-thuc/triet-ly.html')]),
]
BAS_MT_DAU = 'Thân – Tâm – Trí là ba phương diện khác nhau nhưng có mối liên hệ mật thiết trong đời sống con người.'
BAS_MT_HINH = [('yoga', 'Thân', 'Thân là nền tảng để sống và hành động.'), ('sen', 'Tâm', 'Tâm là nơi trải nghiệm, cảm nhận và hình thành những phản ứng nội tâm.'),
               ('den', 'Trí', 'Trí là khả năng nhận thức, học hỏi và lựa chọn cách ứng xử.')]
BAS_MT_LIEN = ['Khi cơ thể mệt mỏi, khả năng tập trung và điều hòa cảm xúc có thể bị ảnh hưởng.',
               'Khi tâm trí căng thẳng kéo dài, con người có thể gặp khó khăn trong việc nghỉ ngơi, giao tiếp và đưa ra quyết định.',
               'Khi thiếu hiểu biết, chúng ta dễ lựa chọn những phương pháp chăm sóc bản thân không phù hợp hoặc bị dẫn dắt bởi những thông tin thiếu căn cứ.',
               'Vì vậy, chăm sóc Thân mà bỏ quên Tâm và Trí là chưa toàn diện. Nuôi dưỡng Tâm mà không quan tâm đến sức khỏe cơ thể cũng chưa đủ. Tích lũy kiến thức mà không thực hành và chuyển hóa thì tri thức vẫn chỉ nằm trên lý thuyết.']
BAS_MT_KET = ['<b>MINH TÂM</b> là hình ảnh biểu trưng cho sự giao hòa của ba ánh sáng ấy.',
              'Đó là khi con người biết chăm sóc cơ thể, nhận biết nội tâm và sử dụng trí tuệ để lựa chọn cách sống phù hợp.',
              'Không cần trở thành một người hoàn hảo. Điều quan trọng là mỗi ngày đều biết mình đang thiếu điều gì, cần nuôi dưỡng điều gì và có thể bắt đầu từ đâu.']
BAS_TH_DAU = 'Để ba ánh sáng không chỉ dừng lại ở một triết lý, mỗi người có thể bắt đầu bằng những việc rất bình dị.'
BAS_TH = [('mat-troi', 'Buổi sáng', 'Nuôi dưỡng ánh sáng nơi thân', ['Thức dậy và dành thời gian nhận biết trạng thái cơ thể.', 'Uống nước theo nhu cầu.',
           'Thực hành vận động nhẹ, yoga hoặc dưỡng sinh phù hợp.', 'Ăn sáng đầy đủ nếu phù hợp với nhu cầu và lịch sinh hoạt.']),
          ('sen', 'Trong ngày', 'Nuôi dưỡng ánh sáng nơi tâm', ['Dành những khoảng dừng ngắn để quan sát hơi thở.', 'Nhận biết cảm xúc trước khi phản ứng.',
           'Lắng nghe người khác với sự tôn trọng.', 'Thực hành biết ơn và hạn chế những phản ứng nóng vội.']),
          ('den', 'Mỗi ngày', 'Nuôi dưỡng ánh sáng nơi trí', ['Dành thời gian đọc và học một điều có ích.', 'Kiểm chứng những thông tin quan trọng trước khi tin tưởng hoặc chia sẻ.',
           'Quan sát và rút kinh nghiệm từ những việc đã trải qua.', 'Suy xét lại những lựa chọn của bản thân.'])]
BAS_TOI_DAN = 'Trước khi kết thúc một ngày, hãy dành vài phút tự hỏi:'
BAS_TOI = ['Hôm nay tôi đã làm gì để chăm sóc cơ thể?', 'Tâm tôi đã trải qua những trạng thái nào?', 'Tôi đã học được điều gì mới?', 'Ngày mai tôi muốn nuôi dưỡng điều gì tốt đẹp hơn?']
BAS_TH_KET = 'Không cần thực hiện tất cả một cách hoàn hảo. Sự đều đặn và phù hợp quan trọng hơn những nỗ lực nhất thời.'
BAS_VE = ['Mỗi người đều có một hành trình riêng. Có người bắt đầu từ việc chăm sóc sức khỏe, có người bắt đầu từ thiền tập, cũng có người bắt đầu bằng việc học hỏi và thay đổi nhận thức.',
          'Không có một điểm khởi đầu duy nhất dành cho tất cả.',
          'Điều quan trọng là nhận ra rằng con người cần được chăm sóc một cách toàn diện, không chỉ ở cơ thể mà còn ở đời sống nội tâm và khả năng nhận thức.',
          'Đức Nghiêm Trí mong muốn xây dựng một không gian để mỗi người có thể tìm hiểu, học hỏi và thực hành những phương pháp chăm sóc, phát triển bản thân phù hợp với đời sống thực tế.',
          'Chúng tôi không hướng đến việc đưa ra một khuôn mẫu sống chung cho tất cả mọi người.',
          'Chúng tôi tin rằng mỗi người cần có khả năng hiểu mình, biết chăm sóc mình và chịu trách nhiệm với những lựa chọn của chính mình.',
          'Bởi sau cùng, ánh sáng không phải là điều có thể nhận thay từ người khác. Mỗi người cần tự nuôi dưỡng và thắp sáng trong chính cuộc đời mình.']
BAS_KET = ['Sáng nơi thân để sống khỏe.', 'Sáng nơi tâm để sống an.', 'Sáng nơi trí để sống sáng suốt.']
BAS_KET_PHU = 'Ba ánh sáng cùng được nuôi dưỡng, con người có thêm nền tảng để sống hài hòa, trưởng thành và tỉnh thức.'


def bas_anh_sang(a):
    muc = ''.join(f'<li><span>{i}</span><p><b>{t}</b><br>{m}</p></li>' for i, (t, m) in enumerate(a['muc'], 1))
    tiep = ' · '.join(f'<a href="{h}">{t}</a>' for t, h in a['tiep'])
    return f'''<section class="muc{' dai-phu' if a['so'] != '03' else ''} bas-as" id="{a['id']}"><div class="khung tt-doc">
  {tieu_muc(a['so'], a['nhan'], a['ten'], a['dan'], lop='chu-vua', sen=False)}
  <div class="hien-dan bas-as__bt" aria-hidden="true">{bt(a['bt'], 'bt')}</div>
  <div class="hien-dan"><p class="tom-chot">{a['mo'][-1]}</p>{doc_them(''.join(f'<p>{p}</p>' for p in a['mo']), 'Đọc phần mở')}</div>
  <h3 class="bas-nhom hien-dan">{a['nhom']}</h3>
  <ol class="dmt-buoc hien-dan">{muc}</ol>
  <div class="cc-trich hien-dan"><p>{a['hoi']}</p><cite>MỘT CÂU HỎI DÀNH CHO BẠN</cite></div>
  <p class="tom-chot hien-dan">{a['ket']}</p>
  <p class="kgh-ve hien-dan">Nuôi dưỡng tiếp: {tiep}</p>
  <p class="kgh-ve bas-len hien-dan"><a href="#so-do-ba-anh-sang">↑ Về sơ đồ ba ánh sáng</a></p>
</div></section>'''


# Tranh "Ba ánh sáng cần nuôi dưỡng" (Thầy gửi 12/12/2026) thay sơ đồ Venn vẽ bằng mã: ba vòng + Minh Tâm + nút trên tranh là ô bấm.
# Gốc: anh-goc/bia/ba-anh-sang-goc-thay-gui.png (xuất bằng xuat.py). Tranh không có logo cũ, không mặt người.
BAS_O = [('#sang-noi-than', 'Thân · Sáng nơi thân', 13.1, 25.4, 27.2, 25.4), ('#sang-noi-tam', 'Tâm · Sáng nơi tâm', 59.6, 25.4, 27.2, 25.4),
         ('#sang-noi-tri', 'Trí · Sáng nơi trí', 28.9, 60.5, 42.1, 19.5), ('#khoi-nguon', 'Đọc ba ánh sáng', 28.9, 87.9, 42.1, 6.4),
         ('tinh-thuc/den-minh-tam.html', 'Minh Tâm · Thân · Tâm · Trí, sang Đèn Minh Tâm', 39.4, 37.7, 21.1, 20.4)]
BAS_ALT = 'Tranh Ba ánh sáng cần nuôi dưỡng: ba vòng sáng giao nhau giữa rừng tre và suối, Thân (cây non trên đá), Tâm (chén trà), Trí (cuốn sách), giữa là Minh Tâm với đóa sen trắng: Thân · Tâm · Trí'


def bas_bia(goc='', the='h1', ma='h1-trang', o=None, nut_nhan='Chạm từng vòng để đọc từng ánh sáng · chạm Minh Tâm ở giữa để sang Đèn Minh Tâm', dan=True, lop='bas-bia'):
    them = (f'<p class="bas-bia__dan">{BAS_DAN}</p>' if dan else '') + f'<p class="bia-tranh__nhan">{nut_nhan}</p>'
    return bia_tranh('ba-anh-sang', BAS_ALT, 'Ba ánh sáng cần nuôi dưỡng', vung=o or BAS_O, them=them, goc=goc, w=1141, h=1378,
                     the=the, ma=ma, lop=lop, ca_tranh=True)


ba_anh_sang = f'''
<div id="so-do-ba-anh-sang">{bas_bia()}</div>
<section class="muc dai-phu" id="khoi-nguon"><div class="khung tt-doc">
  {tieu_muc('01', 'Khởi nguồn', 'Khởi nguồn từ sự hiểu biết chính mình', lop='chu-vua', sen=False)}
  <div class="hien-dan"><p class="tom-chot">{BAS_KHOI[3]}</p>{doc_them(''.join(f'<p>{p}</p>' for p in BAS_KHOI))}</div>
</div></section>
{''.join(bas_anh_sang(a) for a in BAS_BA)}
<section class="muc dai-phu" id="minh-tam-giao-hoa"><div class="khung tt-doc">
  {tieu_muc('05', 'Minh Tâm', 'Minh Tâm – Nơi ba ánh sáng giao hòa', BAS_MT_DAU, lop='chu-vua', sen=False)}
  <p class="hien-dan" style="text-align:center;margin-top:18px">Chúng ta có thể hình dung:</p>
  <div class="luoi luoi-3">{''.join(f'<div class="the gm-hanh hien-dan">{bt(b, "bt gm-hanh__bt")}<h3>{t}</h3><p>{m}</p></div>' for b, t, m in BAS_MT_HINH)}</div>
  <div class="hien-dan" style="margin-top:20px">{doc_them(''.join(f'<p>{p}</p>' for p in BAS_MT_LIEN), 'Ba phương diện ảnh hưởng nhau thế nào')}</div>
  <div class="bas-mt hien-dan">{''.join(f'<p>{p}</p>' for p in BAS_MT_KET)}</div>
  <div class="nhom-nut hien-dan" style="justify-content:center;margin-top:22px"><a class="nut" href="tinh-thuc/den-minh-tam.html">Sang Đèn Minh Tâm →</a></div>
</div></section>
<section class="muc" id="thuc-hanh-ba-anh-sang"><div class="khung tt-doc">
  {tieu_muc('06', 'Thực hành', 'Thực hành ba ánh sáng trong đời sống hằng ngày', BAS_TH_DAU, lop='chu-vua', sen=False)}
  <div class="luoi luoi-3 bas-th">{''.join(f'<div class="the gm-hanh hien-dan">{bt(b, "bt gm-hanh__bt")}<small>{t}</small><h3>{p}</h3><ul>{"".join(f"<li>{x}</li>" for x in ds)}</ul></div>' for b, t, p, ds in BAS_TH)}</div>
  <h3 class="bas-nhom hien-dan">Buổi tối – Trở về với chính mình</h3>
  <p class="hien-dan" style="text-align:center">{BAS_TOI_DAN}</p>
  <ol class="dmt-buoc hien-dan">{''.join(f'<li><span>{i}</span><p>{x}</p></li>' for i, x in enumerate(BAS_TOI, 1))}</ol>
  <p class="tom-chot hien-dan">{BAS_TH_KET}</p>
  <p class="kgh-ve hien-dan">Bắt đầu từ việc nhỏ: <a href="tinh-thuc/mot-ngay.html">Một ngày tỉnh thức</a> · <a href="phap-lanh/tim.html">Hôm nay bạn cần gì?</a></p>
</div></section>
<section class="muc dai-phu" id="hanh-trinh-tro-ve"><div class="khung tt-doc">
  {tieu_muc('07', 'Hành trình', 'Ba ánh sáng – Một hành trình trở về', lop='chu-vua', sen=False)}
  <div class="hien-dan"><p class="tom-chot">{BAS_VE[-1]}</p>{doc_them(''.join(f'<p>{p}</p>' for p in BAS_VE))}</div>
</div></section>
<section class="muc" style="padding-top:clamp(20px,3vw,40px)" id="loi-ket"><div class="khung" style="max-width:900px">
  <p class="so-muc kgh-giua"><b>·</b><i></i>Lời kết</p>
  {trang_ket('<br>'.join(BAS_KET), BAS_KET_PHU, 'ĐỨC NGHIÊM TRÍ · HIỂU MÌNH · BIẾT CHĂM SÓC · SỐNG TỈNH THỨC')}
  <p class="kgh-ve hien-dan">Muốn đọc thêm để nuôi dưỡng nhận thức mỗi ngày? <a href="nnsn.html">Năm nhóm suy ngẫm</a> · <a href="tinh-thuc/triet-ly.html">Triết lý Sức khỏe Tỉnh thức Việt</a></p>
</div></section>
'''
DUONG[BAS_TEN] = 'ba-anh-sang-can-nuoi-duong/'
TEN_DUONG['ba-anh-sang-can-nuoi-duong/'] = 'Ba ánh sáng cần nuôi dưỡng'
CHA_RIENG['ba-anh-sang-can-nuoi-duong/'] = 'khong-gian/triet-ly/'  # Không gian › Triết lý › Ba ánh sáng
ANH_OG[BAS_TEN] = 'bia/ba-anh-sang.jpg'
# Đèn Minh Tâm: cùng tranh thay sơ đồ cũ; ô bấm dẫn vào từng phần của trang Ba ánh sáng
den_minh_tam_trang = den_minh_tam_trang.replace('<!--BAS_DMT-->', bas_bia('../', 'h2', 'h2-ba-anh-sang', [('../ba-anh-sang.html' + (h if h.startswith('#') else '#minh-tam-giao-hoa'), t, *r) for h, t, *r in BAS_O], 'Chạm từng vòng hoặc nút trên tranh để đọc trọn Ba ánh sáng', dan=False, lop='bas-bia bia-tranh--trong'), 1)
# Lối vào: chủ đề trong nhóm Triết lý (KG_HT), mục mới (KG_MOI), nút ở phần Ba ánh sáng của Đèn Minh Tâm (dưới đây)
# (nút 'Đọc trọn' cũ bỏ: nút trên tranh đã dẫn sang trang)
KG_TRANG_MOI.append((BAS_TEN, 'Ba ánh sáng cần nuôi dưỡng: Thân – Tâm – Trí | Đức Nghiêm Trí',
                     'Khám phá triết lý Thân – Tâm – Trí qua ba ánh sáng cần nuôi dưỡng: chăm sóc cơ thể, chuyển hóa nội tâm và phát triển trí tuệ để sống tỉnh thức.', ba_anh_sang, ''))



# ===== Ý NGHĨA BIỂU TƯỢNG VÀ TINH THẦN THƯƠNG HIỆU ĐỨC NGHIÊM TRÍ (Thầy gửi 12/12/2026, nguyên văn) =====
# Trang chuyên mục = bieu-tuong.html (/khong-gian/bieu-tuong-y-nghia/): lời dẫn, ba lớp (BT_LOP), thẻ gọn 7 bài, lời kết.
# Bảy bài riêng (BT_BAI): 6 bài mới /khong-gian/bieu-tuong-y-nghia/<slug>/, bài 7 pháp danh giữ địa chỉ cũ giai-ma.html (/khong-gian/giai-ma-duc-nghiem-tri/).
# Nội dung bài: chuỗi = đoạn văn; ('h', x) = tiêu đề nhỏ; ('ul', [..]) = danh sách chấm; ('mau', mã màu, tên) = ô màu.
# Thầy dặn: không thần bí hóa, không gán nguồn gốc lịch sử/giáo lý chưa có căn cứ; hạn chế lấy cá nhân làm trung tâm.
BT_TEN_CM = 'Ý nghĩa biểu tượng và tinh thần thương hiệu Đức Nghiêm Trí'
BT_PHU = 'Triết lý nhận diện – Giá trị cốt lõi – Con đường thực hành'
BT_DAN = ['Đức Nghiêm Trí không hướng đến việc xây dựng một hình ảnh thương hiệu hào nhoáng hay tôn vinh một cá nhân. Những biểu tượng được lựa chọn đều mang ý nghĩa nhắc nhớ về một con đường: trở về với chính mình, hiểu cơ thể, nuôi dưỡng tâm thức và sống có ý thức hơn trong từng hành động.',
          'Các diễn giải dưới đây thể hiện tinh thần và định hướng riêng của thương hiệu Đức Nghiêm Trí.']
BT_GHI = 'Ý nghĩa được giải thích theo định hướng và cách diễn giải của thương hiệu, không gán nguồn gốc lịch sử hay giáo lý chưa được xác minh.'
BT_DO_TRIEN = '#A00000'  # màu đỏ đo trên ảnh ấn triện chân trang (assets/an-trien-240.png)
_MAU = '<span class="btym-o" style="--o:{0}"></span>'

BT_BAI = [
    dict(so=1, khoa='bieu-tuong/logo.html', slug='y-nghia-bieu-tuong-logo', anh='logo',
         ten='Ý nghĩa biểu tượng logo Đức Nghiêm Trí', phu='Từ biểu tượng nhận diện đến tinh thần tỉnh thức',
         mo='Logo là dấu hiệu nhận diện của hành trình trở về với sự hiểu biết, tỉnh thức và nuôi dưỡng đời sống lành mạnh.',
         than=['Một biểu tượng có giá trị không chỉ nằm ở hình dáng đẹp mắt, mà còn ở những giá trị mà nó gợi nhắc cho người nhìn.',
               'Logo Đức Nghiêm Trí được định hướng như một dấu hiệu nhận diện của hành trình trở về với sự hiểu biết, tỉnh thức và nuôi dưỡng đời sống lành mạnh.',
               'Mỗi đường nét, hình khối và chi tiết trong biểu tượng cần hướng đến ba giá trị nền tảng:',
               ('ul', ['<b>Thân:</b> Biết lắng nghe, chăm sóc và tôn trọng cơ thể.', '<b>Tâm:</b> Biết quan sát cảm xúc, nuôi dưỡng sự bình an.',
                       '<b>Trí:</b> Biết học hỏi, phân biệt và ứng dụng hiểu biết đúng đắn vào cuộc sống.']),
               'Biểu tượng không đại diện cho một phương pháp chữa lành duy nhất, cũng không hàm ý rằng chỉ cần nhìn vào logo là có thể đạt được sự chuyển hóa.',
               'Nó là lời nhắc về một nguyên tắc giản dị: Sức khỏe cần được xây dựng bằng sự hiểu biết và thực hành mỗi ngày.'],
         cot='Hiểu mình – Biết chăm sóc – Sống tỉnh thức.'),
    dict(so=2, khoa='bieu-tuong/cay-tre.html', slug='hinh-tuong-cay-tre', anh='tre',
         ten='Hình tượng cây tre – Sức sống và sự bền bỉ', phu='Bài học từ một loài cây gần gũi với đời sống Việt Nam',
         mo='Năm phẩm chất của tre: gốc rễ vững vàng, thân rỗng khiêm nhường, dẻo dai, sống thành cộng đồng, không quên cội rễ.',
         than=['Tre là hình ảnh quen thuộc trong văn hóa và đời sống người Việt. Tre có thể vươn lên trong điều kiện đất đai không phải lúc nào cũng thuận lợi, có thân rỗng nhưng không vì thế mà yếu đuối, có sự dẻo dai để thích nghi trước gió.',
               'Trong tinh thần thương hiệu Đức Nghiêm Trí, cây tre được lựa chọn như một hình ảnh gợi nhắc về năm phẩm chất:',
               ('h', 'Thứ nhất – Gốc rễ vững vàng.'),
               'Một con người muốn sống khỏe cần có nền tảng. Cơ thể cần được chăm sóc đúng cách, tâm trí cần được nuôi dưỡng và nhận thức cần được xây dựng trên hiểu biết.',
               ('h', 'Thứ hai – Thân rỗng, lòng khiêm nhường.'),
               'Hình ảnh thân tre rỗng có thể gợi nhắc về thái độ không ngừng học hỏi. Khi biết mình còn thiếu hiểu biết, con người mới có không gian để tiếp nhận điều mới.',
               ('h', 'Thứ ba – Dẻo dai nhưng không buông xuôi.'),
               'Sức khỏe không phải là trạng thái bất biến. Cơ thể luôn thay đổi theo tuổi tác, môi trường và hoàn cảnh. Biết thích nghi, điều chỉnh và phục hồi là một năng lực quan trọng.',
               ('h', 'Thứ tư – Mọc thành bụi, sống cùng cộng đồng.'),
               'Tre không chỉ đứng riêng lẻ mà còn tạo thành lũy, thành bụi. Hình ảnh ấy gợi nhắc tinh thần cộng đồng, cùng học hỏi, cùng thực hành và cùng nâng đỡ nhau.',
               ('h', 'Thứ năm – Vươn lên nhưng không quên cội rễ.'),
               'Phát triển không có nghĩa là chạy theo những điều mới lạ. Cần biết tiếp thu tinh hoa, đồng thời giữ gìn những giá trị tốt đẹp và phù hợp với đời sống.'],
         cot='Sống có gốc rễ – Tâm có khoảng trống – Thân có sức sống – Trí biết khiêm nhường.'),
    dict(so=3, khoa='bieu-tuong/vong-tron-hoi-tho.html', slug='vong-tron-hoi-tho', anh='tho',
         ten='Vòng tròn hơi thở – Sự trở về và tính liên tục', phu='Hơi thở là chiếc cầu nối giữa thân thể và sự nhận biết',
         mo='Ba ý nghĩa: sự trở về, tính liên tục, sự kết nối. Kèm một thực hành đơn giản 3–5 phút.',
         than=['Trong đời sống thường ngày, chúng ta thực hiện hàng nghìn nhịp thở mà ít khi thực sự chú ý đến chúng.',
               'Hơi thở vẫn diễn ra dù ta có nhận biết hay không. Nhưng khi chủ động quan sát hơi thở, ta có thêm một cơ hội để nhận ra trạng thái của cơ thể và tâm trí trong hiện tại.',
               'Vòng tròn hơi thở trong tinh thần Đức Nghiêm Trí gợi nhắc ba ý nghĩa:',
               ('h', 'Sự trở về.'),
               'Khi tâm trí bị cuốn theo công việc, lo lắng và những biến động bên ngoài, việc dừng lại quan sát một vài nhịp thở giúp ta có cơ hội quay về với những gì đang diễn ra trong cơ thể.',
               ('h', 'Tính liên tục.'),
               'Hơi thở có nhịp vào và nhịp ra. Sự sống cũng có những chu kỳ tiếp nhận, chuyển hóa, nghỉ ngơi và tái tạo. Chúng ta cần học cách tôn trọng những nhịp điệu tự nhiên ấy.',
               ('h', 'Sự kết nối.'),
               'Hơi thở liên quan trực tiếp đến hoạt động sinh lý của cơ thể, đồng thời có thể được sử dụng như một điểm tựa trong thực hành chú tâm.',
               ('th', 'Một thực hành đơn giản:', ['Ngồi hoặc nằm ở tư thế thoải mái.', 'Nhẹ nhàng nhận biết hơi thở đang đi vào.', 'Nhận biết hơi thở đang đi ra.',
                                                 'Không cố kéo dài hoặc ép hơi thở.', 'Duy trì khoảng 3–5 phút, tùy khả năng.']),
               'Mục tiêu không phải là tạo ra một trạng thái đặc biệt, mà là học cách nhận biết chính mình.'],
         cot='Hơi thở là điểm tựa. Sự nhận biết là con đường trở về.'),
    dict(so=4, khoa='bieu-tuong/hoa-sen.html', slug='hoa-sen', anh='sen',
         ten='Hoa sen – Sự thanh khiết và trưởng dưỡng', phu='Nuôi dưỡng những giá trị tốt đẹp từ bên trong',
         mo='Thanh khiết trong nhận thức, nuôi dưỡng sự bình an, trưởng dưỡng bằng thực hành.',
         than=['Hoa sen là hình ảnh quen thuộc trong văn hóa Á Đông và đời sống tinh thần của người Việt. Trong nhiều bối cảnh, hoa sen gợi nhắc đến sự thanh khiết, sự vươn lên và khả năng giữ gìn vẻ đẹp giữa môi trường không hoàn hảo.',
               'Trong tinh thần thương hiệu Đức Nghiêm Trí, hoa sen được diễn giải như biểu tượng của quá trình trưởng dưỡng con người.',
               ('h', 'Thanh khiết trong nhận thức.'),
               'Biết quan sát những suy nghĩ, định kiến và thói quen của mình. Không vội vàng tin vào mọi điều nghe thấy, cũng không dễ dàng phủ nhận những điều chưa hiểu.',
               ('h', 'Nuôi dưỡng sự bình an.'),
               'Bình an không có nghĩa là cuộc sống không còn khó khăn. Đó là khả năng nhận biết và ứng xử có ý thức trước những biến động.',
               ('h', 'Trưởng dưỡng bằng thực hành.'),
               'Không ai có thể trở nên hiểu biết chỉ bằng việc đọc thật nhiều. Sự chuyển hóa cần được nuôi dưỡng qua những hành động cụ thể: ăn uống điều độ, vận động phù hợp, nghỉ ngơi đầy đủ, quan sát tâm và sống có trách nhiệm.',
               'Hoa sen cũng nhắc chúng ta rằng sự trưởng thành không phải là cuộc đua để trở nên tốt hơn người khác, mà là hành trình nhận ra và điều chỉnh những điều chưa phù hợp nơi chính mình.'],
         cot='Sống giữa cuộc đời nhưng không ngừng nuôi dưỡng những giá trị tốt đẹp bên trong.'),
    dict(so=5, khoa='bieu-tuong/anh-sang.html', slug='anh-sang', anh='sang',
         ten='Ánh sáng – Biểu tượng của nhận biết', phu='Từ thiếu hiểu biết đến hiểu mình và biết chăm sóc',
         mo='Ba tầng ý nghĩa: nhìn thấy cơ thể, nhìn thấy tâm mình, nhìn thấy con đường phù hợp.',
         than=['Ánh sáng giúp con người nhìn thấy những gì trước đó chưa được nhận ra.',
               'Trong tinh thần Đức Nghiêm Trí, ánh sáng không được xem như một quyền năng huyền bí hay một năng lượng có khả năng chữa bệnh, mà là hình ảnh tượng trưng cho sự hiểu biết và nhận thức.',
               'Có ba tầng ý nghĩa:',
               ('h', 'Nhìn thấy cơ thể.'),
               'Biết nhận ra những thay đổi về sức khỏe, dấu hiệu bất thường, giới hạn vận động và nhu cầu nghỉ ngơi của bản thân.',
               ('h', 'Nhìn thấy tâm mình.'),
               'Biết nhận diện cảm xúc, căng thẳng, lo âu và những phản ứng thường ngày. Thay vì phản ứng ngay lập tức, ta có thể học cách dừng lại và quan sát.',
               ('h', 'Nhìn thấy con đường phù hợp.'),
               'Khi hiểu biết hơn, chúng ta có khả năng lựa chọn phương pháp chăm sóc sức khỏe phù hợp, biết khi nào có thể tự chăm sóc và khi nào cần tìm đến sự hỗ trợ của người có chuyên môn.',
               'Ánh sáng không làm thay con người bước đi. Nó chỉ giúp con người nhìn rõ hơn con đường mình đang đi.'],
         cot='Hiểu biết soi sáng nhận thức. Thực hành chuyển hóa đời sống.'),
    dict(so=6, khoa='bieu-tuong/mau-sac.html', slug='mau-sac-nhan-dien-thuong-hieu', anh='mau',
         ten='Màu sắc và tinh thần nhận diện thương hiệu', phu='Sự giản dị, trầm tĩnh và gần gũi với tự nhiên',
         mo='Xanh trầm, vàng kim, đỏ triện: tự nhiên, điềm tĩnh, bền vững và không phô trương.',
         than=['Màu sắc là một phần của ngôn ngữ thị giác. Việc lựa chọn màu sắc cho thương hiệu Đức Nghiêm Trí hướng đến cảm giác tự nhiên, điềm tĩnh, bền vững và không phô trương.',
               ('h', 'Màu xanh trầm – Sự tĩnh tại và chiều sâu.', ['#0F3D1F', '#4F8F2E']),
               'Gợi liên tưởng đến thiên nhiên, rừng cây và không gian tĩnh lặng. Đây là màu nền giúp tạo cảm giác nhẹ nhàng, hạn chế sự rực rỡ không cần thiết.',
               ('h', 'Màu vàng kim – Ánh sáng và giá trị nhận thức.', ['#F7C744']),
               'Được sử dụng như điểm nhấn, gợi liên tưởng đến ánh sáng, sự sáng rõ và những giá trị được chắt lọc qua thời gian.',
               ('h', 'Màu đỏ triện – Dấu ấn và sự xác tín.', [BT_DO_TRIEN]),
               'Hình ảnh con dấu đỏ mang tinh thần của một dấu ấn nhận diện truyền thống. Nó tạo điểm nhấn thị giác, gợi sự trang trọng và tính nhất quán.',
               ('h', 'Tinh thần chung của bảng màu:'),
               'Không phô trương để gây chú ý. Không cầu kỳ để chứng tỏ giá trị. Mỗi màu sắc đều cần phục vụ cho sự hài hòa và khả năng nhận diện lâu dài.'],
         cot='Mộc mạc trong hình thức – Sâu sắc trong nội dung – Nhất quán trong thực hành.'),
    dict(so=7, khoa='giai-ma.html', slug='', anh='trien',
         ten='Ý nghĩa pháp danh Đức Nghiêm Trí', phu='Nghiêm túc trong thực hành – Sáng rõ trong nhận thức',
         mo='Lấy Đức làm nền, lấy Nghiêm làm phương thức và lấy Trí làm ánh sáng soi đường.',
         than=['Đức Nghiêm Trí (<span lang="zh">德嚴智</span>) là pháp danh được sử dụng làm tên gọi cho định hướng thương hiệu và không gian chia sẻ tri thức này.',
               'Trong cách diễn giải của thương hiệu, ba chữ Đức – Nghiêm – Trí được xem như ba giá trị cần được nuôi dưỡng trong quá trình học tập và thực hành.',
               ('h', 'Đức (<span lang="zh">德</span>) – Nền tảng của đời sống có trách nhiệm.'),
               'Đức gợi nhắc đến phẩm chất, đạo đức và cách con người đối xử với chính mình, với người khác và với cộng đồng.',
               'Trong chăm sóc sức khỏe, điều này thể hiện qua sự chân thành, tôn trọng người được chăm sóc, không lợi dụng niềm tin và không đưa ra những lời hứa vượt quá khả năng chuyên môn.',
               ('h', 'Nghiêm (<span lang="zh">嚴</span>) – Sự nghiêm túc và kỷ luật.'),
               'Nghiêm không có nghĩa là cứng nhắc hay khắt khe với người khác.',
               'Đó là sự nghiêm túc với chính mình: nghiêm túc trong học tập, cẩn trọng trong thực hành, tôn trọng nguyên tắc chuyên môn và kiên trì với những điều đúng đắn.',
               'Trong hành trình chăm sóc sức khỏe, sự tùy tiện có thể gây ra những hậu quả không đáng có. Vì vậy, lòng tốt cần đi cùng hiểu biết và trách nhiệm.',
               ('h', 'Trí (<span lang="zh">智</span>) – Sự hiểu biết và khả năng phân biệt.'),
               'Trí không chỉ là tích lũy kiến thức, mà còn là khả năng nhận biết điều gì phù hợp, điều gì chưa có căn cứ và điều gì cần tiếp tục học hỏi.',
               'Trong lĩnh vực sức khỏe, trí tuệ còn thể hiện ở việc biết giới hạn của phương pháp mình sử dụng, không tuyệt đối hóa một trường phái và biết phối hợp với y học hiện đại khi cần thiết.',
               ('h', 'Đức – Nghiêm – Trí là ba giá trị cần được thực hành song hành.'),
               ('ul', ['Có lòng tốt nhưng thiếu hiểu biết có thể dẫn đến giúp đỡ sai cách.',
                       'Có kiến thức nhưng thiếu đạo đức có thể dẫn đến việc sử dụng tri thức vì lợi ích cá nhân.',
                       'Có kỷ luật nhưng thiếu trí tuệ có thể trở thành sự cứng nhắc.']),
               'Vì vậy, thương hiệu Đức Nghiêm Trí lựa chọn tinh thần: lấy Đức làm nền, lấy Nghiêm làm phương thức và lấy Trí làm ánh sáng soi đường.',
               ('ghi', 'Đây là cách diễn giải giá trị theo định hướng thương hiệu, không phải khẳng định về nguyên nghĩa lịch sử hay nguồn gốc giáo lý của pháp danh.')],
         cot='Có Đức để phụng sự. Có Nghiêm để thực hành. Có Trí để soi sáng con đường.'),
]
# Ba lớp nội dung (Thầy đề xuất): nhóm, vai trò, số bài
BT_LOP = [('Biểu tượng tự nhiên', 'Triết lý sống', [2, 4]),
          ('Biểu tượng nhận thức', 'Tinh thần tỉnh thức', [1, 3, 5]),
          ('Nhận diện thương hiệu', 'Bản sắc và giá trị', [6, 7])]
BT_KET_TIEU = 'Biểu tượng chỉ có giá trị khi được sống bằng hành động'
BT_KET = ['Một logo đẹp có thể tạo nên sự nhận diện. Một biểu tượng có ý nghĩa có thể gợi mở những suy ngẫm. Nhưng điều làm nên giá trị lâu dài của một thương hiệu không nằm ở hình ảnh bên ngoài, mà nằm ở những việc được thực hiện mỗi ngày.',
          'Đức Nghiêm Trí hướng đến một không gian chia sẻ và thực hành sức khỏe tỉnh thức, nơi tri thức được chuyển thành hành động, sự hiểu biết được nuôi dưỡng bằng trải nghiệm và lòng phụng sự được thể hiện qua những việc làm thiết thực.',
          'Không cần bắt đầu bằng những điều lớn lao.',
          'Có thể bắt đầu bằng một hơi thở được nhận biết, một bữa ăn có ý thức, một động tác vận động phù hợp, một lần biết lắng nghe cơ thể hay một hành động tử tế với người bên cạnh.']
BT_KET_CAU = 'Bởi sức khỏe không chỉ là điều chúng ta mong cầu, mà còn là điều chúng ta cần học cách chăm sóc mỗi ngày.'
# Ảnh hòa nền (không mặt người). Gợi ý ảnh của Thầy: Cây tre · Hoa sen · Vòng tròn hơi thở · Ánh sáng (kèm câu ngắn).
BT_ANH = {'logo': ('logo-tre-mau-420', 'Logo Đức Nghiêm Trí: cây tre xanh, vòng tròn nét bút, ngọn lửa vàng trên đóa sen', 'Logo · Đức Nghiêm Trí'),
          'tre': ('img/nt/ngay-suong-tre-480', 'Cành tre xanh đọng sương trong nắng sớm', 'Gốc rễ và sức sống.'),
          'tho': ('img/nt/ngay-hoi-tho-480', 'Đôi bàn tay đặt nhẹ lên bụng, nhận biết hơi thở', 'Trở về và nhận biết.'),
          'sen': ('img/nt/ngay-sen-480', 'Đóa sen hồng nở trên mặt hồ lúc bình minh', 'Thanh khiết và trưởng dưỡng.'),
          'sang': ('img/den-minh-tam/bai-01-720', 'Đèn lồng sen tỏa sáng bên cánh cửa gỗ', 'Hiểu biết và nhận thức.'),
          'trien': ('an-trien-240', 'Ấn triện đỏ ba chữ 德嚴智 Đức Nghiêm Trí', 'Đức · Nghiêm · Trí'),
          'mau': ('', '', 'Xanh trầm · Vàng kim · Đỏ triện')}


def _bt_bai(so):
    return BT_BAI[so - 1]


def bt_anh(b, goc='', lop='bty-anh', toi=False):
    """Ảnh hòa nền: mép mờ dần vào trang, không khung. Bài màu sắc dùng ba ô màu thay ảnh."""
    a, alt, _ = BT_ANH[b['anh']]
    if b['anh'] == 'mau':
        return (f'<div class="{lop} bty-anh--mau" role="img" aria-label="Bảng màu Đức Nghiêm Trí: xanh trầm, xanh lá, vàng kim, đỏ triện">'
                + ''.join(_MAU.format(m) for m in ('#0F3D1F', '#4F8F2E', '#F7C744', BT_DO_TRIEN)) + '</div>')
    if b['anh'] == 'logo' and toi:  # nền tối: tre + vòng trắng, lửa + sen vàng (bản web)
        return (f'<picture class="{lop} bty-anh--logo"><source srcset="{goc}assets/logo-tre-420.webp" type="image/webp">'
                f'<img src="{goc}assets/logo-tre-160.png" alt="{alt}" width="420" height="420" loading="lazy"></picture>')
    if b['anh'] in ('logo', 'trien'):
        w, h = (420, 420) if b['anh'] == 'logo' else (124, 240)
        return (f'<picture class="{lop} bty-anh--{b["anh"]}"><source srcset="{goc}assets/{a}.webp" type="image/webp">'
                f'<img src="{goc}assets/{a}.png" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>')
    w, h = (720, 480) if a.endswith('720') else (480, 480)
    return (f'<picture class="{lop}"><source srcset="{goc}assets/{a}.webp" type="image/webp">'
            f'<img src="{goc}assets/{a}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>')


def bt_lk(b, goc=''):
    return goc + b['khoa']


def bt_the(b, goc=''):
    """Cánh cổng vòm (Thầy 12/12/2026: cổng đẹp, sinh động hơn): tranh trong vòm + số + tên + một dòng + Bước vào."""
    return (f'<a class="bty-the hien-dan" href="{bt_lk(b, goc)}"><span class="bty-the__vom">{bt_anh(b, goc, "bty-the__anh", toi=True)}'
            f'<span class="bty-the__so">{b["so"]:02d}</span></span>'
            f'<span class="bty-the__chu"><b>{b["ten"]}</b><span>{b["mo"]}</span><i>Bước vào →</i></span></a>')


def _bt_than(ds):
    o = ''
    for x in ds:
        if isinstance(x, str):
            o += f'<p>{x}</p>'
        elif x[0] == 'h':
            mau = ''.join(_MAU.format(m) + f'<code>{m}</code>' for m in (x[2] if len(x) > 2 else []))
            o += f'<h2 class="bty-bai__h">{x[1]}</h2>' + (f'<p class="btym-hang">{mau}</p>' if mau else '')
        elif x[0] == 'ul':
            o += '<ul class="bty-bai__ds">' + ''.join(f'<li>{y}</li>' for y in x[1]) + '</ul>'
        elif x[0] == 'th':
            o += f'<div class="tt-an-toan bty-bai__th"><b>{x[1]}</b><ul class="bty-bai__ds">' + ''.join(f'<li>{y}</li>' for y in x[2]) + '</ul></div>'
        elif x[0] == 'ghi':
            o += f'<p class="bty-bai__ghi">{x[1]}</p>'
    return o


# Bài logo: đối chiếu đúng logo đang dùng, chỉ mô tả hình có thật, không suy diễn thêm nghĩa từng nét.
_BT_LOGO_DOI = '''<div class="bty-doi">
  <p class="bty-doi__nhan">Logo đang dùng trên website</p>
  <ul>
    <li><b>Biểu tượng hình</b>Cây tre xanh, vòng tròn nét bút ôm quanh, ngọn lửa vàng trên đóa sen vàng. Dùng ở đầu trang, biểu tượng trang và ảnh chia sẻ.</li>
    <li><b>Ấn triện</b>Con dấu đỏ ba chữ <span lang="zh">德嚴智</span>. Dùng ở chân trang.</li>
  </ul>
  <p class="bty-doi__di">Các hình ảnh có trong logo được nói riêng ở từng bài: <a href="cay-tre.html">Cây tre</a> · <a href="vong-tron-hoi-tho.html">Vòng tròn hơi thở</a> · <a href="hoa-sen.html">Hoa sen</a> · <a href="anh-sang.html">Ánh sáng</a> · <a href="mau-sac.html">Màu sắc</a> · <a href="../giai-ma.html">Pháp danh</a></p>
</div>'''


def bt_bai_trang(b):
    goc = '' if '/' not in b['khoa'] else '../'
    i = b['so'] - 1
    truoc = BT_BAI[i - 1] if i > 0 else None
    sau = BT_BAI[i + 1] if i + 1 < len(BT_BAI) else None
    lop = next(t for t, _, ds in BT_LOP if b['so'] in ds)
    them = _BT_LOGO_DOI if b['anh'] == 'logo' else ''
    return f'''{chuong_dau(f'{b["so"]:02d}', lop, b['ten'], 'Ý nghĩa biểu tượng · Đức Nghiêm Trí', b['phu'], goc=goc)}
<section class="muc" style="padding-top:clamp(26px,4vw,56px)"><div class="khung bai bty-bai">
  <figure class="bty-bai__hinh">{bt_anh(b, goc)}<figcaption>{BT_ANH[b['anh']][2]}</figcaption></figure>
  {them}
  {_bt_than(b['than'])}
  <div class="cc-trich"><p>{b['cot']}</p><cite>THÔNG ĐIỆP CỐT LÕI</cite></div>
  <p class="bty-bai__ghi">{BT_GHI}</p>
  {nut_tuong_tac()}
</div></section>
<section class="muc dai-phu"><div class="khung kgh-hep">
  <nav class="kgh-tiep" aria-label="Bài trước và sau">
    {f'<a href="{bt_lk(truoc, goc)}"><small>← Bài trước</small>{truoc["ten"]}</a>' if truoc else '<span></span>'}
    {f'<a class="kgh-tiep__sau" href="{bt_lk(sau, goc)}"><small>Bài tiếp →</small>{sau["ten"]}</a>' if sau else '<span></span>'}
  </nav>
  <p class="kgh-ve"><a href="{goc}bieu-tuong.html">← {BT_TEN_CM}</a></p>
</div></section>'''


# Trang chuyên mục: thay trang Biểu tượng và ý nghĩa cũ (hai thẻ giải mã)
_bt_nhom = kg_nhom_khoi(KG_HT, 6)
_bt_nhom = re.sub(r'\s*<ol class="kgh-cd">.*?</ol>', '', _bt_nhom, count=1, flags=re.S)  # bảy bài đã có thẻ ở trên, không lặp danh sách
_bt_nhom = re.sub(r'\s*<p class="kgh-ghi hien-dan">.*?</p>', '', _bt_nhom, count=1, flags=re.S)
bieu_tuong = f'''
{chuong_dau('07', 'Hành trình tỉnh thức', BT_TEN_CM, 'Biểu tượng và ý nghĩa', BT_PHU)}
<section class="muc kgh-gioi" style="padding-top:clamp(26px,4vw,56px)"><div class="khung kgh-hep">
  <p class="tom-chot hien-dan">{BT_DAN[0]}</p>
  <p class="hien-dan bty-dan2">{BT_DAN[1]}</p>
  <p class="kgh-ghi hien-dan">{BT_GHI}</p>
</div></section>
''' + ''.join(f'''<section class="muc bty-lop{' dai-phu' if k % 2 else ''}" id="lop-{k + 1}"><div class="khung">
  <p class="so-muc kgh-giua hien-dan"><b>{k + 1:02d}</b><i></i>{v}</p>
  <h2 class="bty-lop__ten hien-dan">{t}</h2>
  <div class="bty-luoi bty-luoi--{len(ds)}">{''.join(bt_the(_bt_bai(s)) for s in ds)}</div>
</div></section>
''' for k, (t, v, ds) in enumerate(BT_LOP)) + f'''<section class="muc" id="loi-ket"><div class="khung kgh-hep">
  <p class="so-muc kgh-giua hien-dan"><b>·</b><i></i>Lời kết</p>
  <h2 class="bty-lop__ten hien-dan">{BT_KET_TIEU}</h2>
  <div class="hien-dan bty-ket">{''.join(f'<p>{p}</p>' for p in BT_KET)}</div>
  {trang_ket(BT_KET_CAU, 'Hiểu mình · Biết chăm sóc · Sống tỉnh thức.', 'ĐỨC NGHIÊM TRÍ')}
</div></section>
{_bt_nhom}'''
giai_ma = bt_bai_trang(_bt_bai(7))  # bản mới thay bài pháp danh cũ (GM_* để dành)
CHEN_PC.pop('giai-ma.html', None)
# Thầy 12/12/2026: thay bài hoa hướng dương bằng logo tre. Trang cũ bỏ, địa chỉ cũ chuyển 301 sang bài logo mới.
DUONG[YN_TEN] = DUONG['bieu-tuong/logo.html'] = 'khong-gian/bieu-tuong-y-nghia/y-nghia-bieu-tuong-logo/'
CHUYEN_THEM['khong-gian/y-nghia-logo-thuc-tinh/'] = DUONG[YN_TEN]
BO_TRANG_V2.add(YN_TEN)
for _b in BT_BAI[:6]:
    DUONG[_b['khoa']] = f'khong-gian/bieu-tuong-y-nghia/{_b["slug"]}/'
    TEN_DUONG[DUONG[_b['khoa']]] = _b['ten']
    CHA_RIENG[DUONG[_b['khoa']]] = 'khong-gian/bieu-tuong-y-nghia/'
    IVORY_TRANG.add(_b['khoa'])
TEN_DUONG[DUONG['giai-ma.html']] = BT_BAI[6]['ten']
ANH_OG.update({'bieu-tuong/cay-tre.html': 'nt/ngay-suong-tre-480.jpg', 'bieu-tuong/vong-tron-hoi-tho.html': 'nt/ngay-hoi-tho-480.jpg',
               'bieu-tuong/hoa-sen.html': 'nt/ngay-sen-480.jpg', 'bieu-tuong/anh-sang.html': 'den-minh-tam/bai-01-720.jpg'})
KG_TRANG_MOI += [(b['khoa'], f'{b["ten"]} · Ý nghĩa biểu tượng · Đức Nghiêm Trí', f'{b["ten"]}: {b["mo"]}', bt_bai_trang(b), '../') for b in BT_BAI[:6]]


# ===== HÀNH TRÌNH TỈNH THỨC · BẢY BÀI NỀN TẢNG (Thầy gửi 12/12/2026, nguyên văn) =====
# Nhóm 01 "Tỉnh thức là gì?" của cổng Hành trình tỉnh thức: trang nhóm kg-tinh-thuc-la-gi.html (/khong-gian/tinh-thuc-la-gi/)
# thành trang chuyên mục (thông điệp, 7 thẻ, lời kết, bản đồ liên kết). Bảy bài: /khong-gian/tinh-thuc-la-gi/<slug>/ (Ivory).
# Nội dung bài ở noi-dung/hanh-trinh-tinh-thuc.txt (cú pháp ghi ở đầu file). Ảnh: anh-goc/hanh-trinh-tt/tao_anh.py.
# Thầy dặn: không thần bí hóa, không đồng nhất tỉnh thức với thiền/giác ngộ, không hứa hết bệnh; giữ lưu ý an toàn.
HTT_THONG_DIEP = 'Tỉnh thức không phải là đi tìm một điều gì xa xôi, mà là học cách nhận biết rõ hơn những gì đang diễn ra nơi chính mình và trong cuộc sống.'
HTT_GHI = 'Bảy bài này là bộ nội dung nền tảng theo định hướng thực hành tỉnh thức trong đời sống. Chúng chưa phải một giáo trình thiền hay tài liệu giải thích đầy đủ giáo lý Phật giáo.'
HTT_ANH_ALT = ['Cổng tre cuối lối đá giữa rừng tre buổi sớm', 'Sàn gỗ tập luyện đón nắng sớm giữa vườn cây', 'Lối đá nhỏ dẫn vào cổng tre',
               'Bàn học gỗ với sổ ghi chép, đèn lồng và ấm trà bên cửa sổ', 'Nong tre đựng gừng, sả và lá thuốc', 'Gối thiền và thảm tập trên sàn gỗ lúc bình minh',
               'Bàn học có sách mở, đèn bàn và chậu hoa nhỏ']


def _htt_doc(duong):
    """Đọc noi-dung/hanh-trinh-tinh-thuc.txt → danh sách bài (slug, ten, dan, dòng)."""
    ds = []
    for d in duong.read_text(encoding='utf-8').splitlines():
        if d.startswith('#') and not d.startswith('##') and not d.startswith('###') or not d.strip():
            continue
        if d.startswith('=== '):
            slug, ten = [x.strip() for x in d[4:].split('|', 1)]
            ds.append(dict(slug=slug, ten=ten, dan='', dong=[]))
        elif d.startswith('~ '):
            ds[-1]['dan'] = d[2:].strip()
        else:
            ds[-1]['dong'].append(d)
    return ds


_HTT_DAM = re.compile(r'^(Bước \d+\.|Ngày \d+ – [^:]+:|Phút thứ [^:]+:|Thời gian:|Bài tập:|Buổi sáng:|Bữa ăn:|Vận động:|Giao tiếp:|Buổi tối:)')


def _htt_than(dong):
    """Dòng văn → HTML. Mục "Thực hành…" vào khung thực hành; "!" gộp thành khung lưu ý; "|" thành bảng."""
    o, th, cot = [], False, ''
    i = 0
    dam = lambda x: _HTT_DAM.sub(r'<b>\1</b>', x)

    def dong_th():
        nonlocal th
        if th:
            o.append('</div>'); th = False
    while i < len(dong):
        d = dong[i]
        if d.startswith('## '):
            dong_th()
            t = d[3:]
            if re.sub(r'^\d+\.\s*', '', t).startswith('Thực hành'):
                o.append('<div class="htt-th">'); th = True
                o.append(f'<h2 class="bty-bai__h htt-th__h">{t}</h2>')
            else:
                o.append(f'<h2 class="bty-bai__h">{t}</h2>')
            i += 1
        elif d.startswith('### '):
            o.append(f'<h3 class="htt-h3">{d[4:]}</h3>'); i += 1
        elif d[:2] in ('- ', '+ ', '| ', '! '):
            k = d[:2]; nhom = []
            while i < len(dong) and dong[i][:2] == k:
                nhom.append(dong[i][2:].strip()); i += 1
            if k == '- ':
                o.append('<ul class="bty-bai__ds">' + ''.join(f'<li>{dam(x)}</li>' for x in nhom) + '</ul>')
            elif k == '+ ':
                o.append('<ol class="bty-bai__ds htt-so">' + ''.join(f'<li>{x}</li>' for x in nhom) + '</ol>')
            elif k == '! ':
                o.append('<div class="tt-an-toan htt-luu-y"><b>Lưu ý</b>' + ''.join(f'<p>{x}</p>' for x in nhom) + '</div>')
            else:
                hang = [[c.strip() for c in x.split('|')] for x in nhom]
                o.append('<div class="htt-bang-boc"><table class="htt-bang"><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in hang[0]) + '</tr></thead><tbody>'
                         + ''.join('<tr>' + ''.join(f'<td data-cot="{hang[0][j]}">{c}</td>' for j, c in enumerate(r)) + '</tr>' for r in hang[1:]) + '</tbody></table></div>')
        elif d.startswith('> '):
            dong_th(); cot = d[2:].strip(); i += 1
        else:
            o.append(f'<p>{dam(d)}</p>'); i += 1
    dong_th()
    return ''.join(o), cot


HTT_BAI = _htt_doc(pathlib.Path(__file__).parent / 'noi-dung' / 'hanh-trinh-tinh-thuc.txt')
assert len(HTT_BAI) == 7, len(HTT_BAI)
for _i, _b in enumerate(HTT_BAI, 1):
    _b.update(so=_i, khoa=f'tinh-thuc-la-gi/{_b["slug"]}.html', anh=f'hanh-trinh-tt/bai-{_i}', alt=HTT_ANH_ALT[_i - 1])
    assert KG_HT[0]['cd'][_i - 1][1] == _b['khoa'], _b['khoa']


def htt_anh(b, goc='', lop='bty-anh'):
    return (f'<picture class="{lop}"><source srcset="{goc}assets/img/{b["anh"]}-480.webp 480w, {goc}assets/img/{b["anh"]}-720.webp 720w" sizes="(max-width:600px) 92vw, 560px" type="image/webp">'
            f'<img src="{goc}assets/img/{b["anh"]}-720.jpg" alt="{b["alt"]}" width="720" height="480" loading="lazy"></picture>')


def htt_the(b, goc=''):
    """Cánh cổng vòm, cùng kiểu thẻ Ý nghĩa biểu tượng."""
    return (f'<a class="bty-the hien-dan" href="{goc}{b["khoa"]}"><span class="bty-the__vom">{htt_anh(b, goc, "bty-the__anh")}'
            f'<span class="bty-the__so">{b["so"]:02d}</span></span>'
            f'<span class="bty-the__chu"><b>{b["ten"]}</b><span>{b["dan"]}</span><i>Bước vào →</i></span></a>')


def htt_bai_trang(b):
    goc = '../'
    i = b['so'] - 1
    truoc = HTT_BAI[i - 1] if i > 0 else None
    sau = HTT_BAI[i + 1] if i + 1 < len(HTT_BAI) else None
    than, cot = _htt_than(b['dong'])
    return f'''{chuong_dau(f'{b["so"]:02d}', 'Tỉnh thức là gì?', b['ten'], 'Hành trình tỉnh thức · Đức Nghiêm Trí', b['dan'], goc=goc)}
<section class="muc" style="padding-top:clamp(26px,4vw,56px)"><div class="khung bai bty-bai htt-bai">
  <figure class="bty-bai__hinh">{htt_anh(b, goc)}</figure>
  {than}
  {f'<div class="cc-trich"><p>{cot}</p><cite>ĐIỀU ĐỌNG LẠI</cite></div>' if cot else ''}
  {nut_tuong_tac()}
</div></section>
<section class="muc dai-phu"><div class="khung kgh-hep">
  <nav class="kgh-tiep" aria-label="Bài trước và sau">
    {f'<a href="{goc}{truoc["khoa"]}"><small>← Bài trước</small>{truoc["ten"]}</a>' if truoc else '<span></span>'}
    {f'<a class="kgh-tiep__sau" href="{goc}{sau["khoa"]}"><small>Bài tiếp →</small>{sau["ten"]}</a>' if sau else f'<a class="kgh-tiep__sau" href="{goc}kg-tinh-thuc-la-gi.html#loi-ket"><small>Đọc tiếp →</small>Lời kết chuyên mục</a>'}
  </nav>
  <p class="kgh-ve"><a href="{goc}kg-tinh-thuc-la-gi.html">← Tỉnh thức là gì? · Bảy bài nền tảng</a></p>
</div></section>'''


HTT_KET_TIEU = 'Hành trình tỉnh thức – Bắt đầu từ chính mình'
HTT_KET_MO = ['Chúng ta không cần phải đợi đến khi có nhiều thời gian, có một không gian thật yên tĩnh hay đạt được một trạng thái đặc biệt mới bắt đầu thực hành tỉnh thức.',
              'Hành trình ấy có thể bắt đầu ngay hôm nay.']
HTT_KET_TU = ['Từ một lần biết lắng nghe cơ thể.', 'Từ một bữa ăn có ý thức.', 'Từ một hơi thở được nhận biết.', 'Từ một lần biết dừng lại trước khi phản ứng.',
              'Từ một lựa chọn chăm sóc sức khỏe đúng đắn.', 'Từ một hành động tử tế với chính mình và những người xung quanh.']
HTT_KET_SAU = ['Đức Nghiêm Trí hướng đến việc chia sẻ những hiểu biết và phương pháp thực hành gần gũi, có thể ứng dụng trong đời sống, giúp mỗi người từng bước nâng cao khả năng tự nhận biết và chăm sóc bản thân.',
               'Không đặt nặng hình thức. Không chạy theo những trải nghiệm xa vời. Không tuyệt đối hóa bất kỳ phương pháp nào.',
               'Bởi hành trình hiểu mình không thể được thực hiện thay bởi một người khác.',
               'Mỗi người cần tự quan sát, tự thực hành, tự kiểm chứng và tự chịu trách nhiệm với đời sống của mình.']
# Bản đồ liên kết (Thầy 12/12/2026): 7 bài là kiến thức nền, dẫn sang các hệ thống thực hành. Chỉ liên kết trang có thật.
HTT_BAN_DO = [('01', 'Hành trình tỉnh thức', 'Hiểu tỉnh thức và khả năng nhận biết chính mình.', ''),
              ('02', 'Triết lý Sức khỏe Tỉnh thức Việt', 'Nguyên lý chăm sóc Thân – Tâm – Trí.', 'tinh-thuc/triet-ly.html'),
              ('03', '108 Pháp lành', 'Thực hành hằng ngày trong đời sống.', 'pl-phap.html'),
              # 13/12/2026 tinh giản: 84 Asana ẩn chờ rà soát
              ('04', 'Hơi thở và thiền', 'Rèn luyện sự chú tâm và quan sát.', 'goc-thien-tap.html')]


def htt_ban_do(goc=''):
    o = ''
    for so, t, m, h in HTT_BAN_DO:
        if h:
            o += f'<a class="kgh-moi__o htt-bd__o hien-dan" href="{goc}{h}"><small>{so}</small><b>{t} →</b><span>{m}</span></a>'
        else:
            o += f'<div class="kgh-moi__o htt-bd__o htt-bd__o--day hien-dan" aria-current="page"><small>{so} · Đang ở đây</small><b>{t}</b><span>{m}</span></div>'
    return f'<div class="htt-bd">{o}</div>'


_htt_nhom = kg_nhom_khoi(KG_HT, 0)
_htt_nhom = re.sub(r'\s*<ol class="kgh-cd">.*?</ol>', '', _htt_nhom, count=1, flags=re.S)  # bảy bài đã có thẻ ở trên
_htt_nhom = _htt_nhom.replace(f'<h2 class="hien-dan">Trong nhóm {KG_HT[0]["ten"]}</h2>\n  <p class="kgh-nhom__mo hien-dan">{KG_HT[0]["mo"]}</p>', '<h2 class="hien-dan">Tiếp tục hành trình</h2>', 1)
kg_tinh_thuc_la_gi = f'''
{chuong_dau('01', 'Hành trình tỉnh thức', 'Tỉnh thức là gì?', 'Chuyên mục 01 · Hành trình tỉnh thức', 'Hiểu mình – Biết chăm sóc – Sống tỉnh thức.')}
<section class="muc kgh-gioi" style="padding-top:clamp(26px,4vw,56px)"><div class="khung kgh-hep">
  <p class="tom-chot hien-dan">{HTT_THONG_DIEP}</p>
  <p class="hien-dan bty-dan2">Mỗi bài giúp hiểu một điều, soi chiếu lại chính mình và có một cách thực hành cụ thể.</p>
  <p class="kgh-ghi hien-dan">{HTT_GHI}</p>
</div></section>
<section class="muc bty-lop dai-phu" id="bay-bai"><div class="khung">
  <p class="so-muc kgh-giua hien-dan"><b>07</b><i></i>Bài nền tảng</p>
  <h2 class="bty-lop__ten hien-dan">Bảy bài nền tảng</h2>
  <div class="bty-luoi htt-luoi">{''.join(htt_the(b) for b in HTT_BAI)}</div>
</div></section>
<section class="muc" id="loi-ket"><div class="khung kgh-hep">
  <p class="so-muc kgh-giua hien-dan"><b>·</b><i></i>Lời kết chuyên mục</p>
  <h2 class="bty-lop__ten hien-dan">{HTT_KET_TIEU}</h2>
  <div class="hien-dan bty-ket htt-ket">{''.join(f'<p>{p}</p>' for p in HTT_KET_MO)}
    <ul class="htt-ket__tu">{''.join(f'<li>{x}</li>' for x in HTT_KET_TU)}</ul>
    {''.join(f'<p>{p}</p>' for p in HTT_KET_SAU)}</div>
  {trang_ket('Hiểu mình · Biết chăm sóc · Sống tỉnh thức.', '', 'ĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT')}
</div></section>
<section class="muc dai-phu" id="ban-do"><div class="khung">
  <p class="so-muc kgh-giua hien-dan"><b>·</b><i></i>Bản đồ liên kết</p>
  <h2 class="bty-lop__ten hien-dan">Từ hiểu biết đến thực hành</h2>
  <p class="giua hien-dan htt-bd__mo">Bảy bài trên là kiến thức nền. Khi đã hiểu, mời bạn đi tiếp sang các hệ thống thực hành.</p>
  {htt_ban_do()}
</div></section>
{_htt_nhom}'''
for _b in HTT_BAI:
    DUONG[_b['khoa']] = f'khong-gian/tinh-thuc-la-gi/{_b["slug"]}/'
    TEN_DUONG[DUONG[_b['khoa']]] = _b['ten']
    CHA_RIENG[DUONG[_b['khoa']]] = 'khong-gian/tinh-thuc-la-gi/'
    IVORY_TRANG.add(_b['khoa'])
    ANH_OG[_b['khoa']] = f'{_b["anh"]}-720.jpg'
ANH_OG['kg-tinh-thuc-la-gi.html'] = 'hanh-trinh-tt/bai-1-720.jpg'
KG_TRANG_MOI = [x for x in KG_TRANG_MOI if x[0] != 'kg-tinh-thuc-la-gi.html'] + [
    ('kg-tinh-thuc-la-gi.html', 'Tỉnh thức là gì? Bảy bài nền tảng · Hành trình tỉnh thức · Đức Nghiêm Trí',
     'Tỉnh thức là gì, có phải giác ngộ, bắt đầu từ đâu, khác gì sống theo thói quen: bảy bài nền tảng giúp hiểu đúng và thực hành nhận biết chính mình trong đời sống.', kg_tinh_thuc_la_gi, '')] + [
    (b['khoa'], f'{b["ten"]} · Hành trình tỉnh thức · Đức Nghiêm Trí', f'{b["ten"]} {b["dan"]}', htt_bai_trang(b), '../') for b in HTT_BAI]


# ===== PRACTICE ENGINE · HỆ THỐNG THỰC HÀNH SỨC KHỎE TỈNH THỨC (Thầy giao 12/12/2026, master prompt v1.0) =====
# Một bộ máy thực hành dùng chung cho mọi bài (108 Pháp lành, 84 Asana, 108 Huyệt, chương trình 7/21 ngày):
#   - Nội dung bài: noi-dung/thuc-hanh/<MÃ>.json (đọc HUONG-DAN.md). Thêm bài = thêm một file JSON, KHÔNG sửa mã giao diện.
#   - Bật/tắt công cụ từng bài bằng khối "tools" trong JSON (assessment, guide, timer, journal, quiz, challenge, progress).
#   - Công cụ chạy trong trình duyệt: site/assets/thuc-hanh/engine.js + engine.css (lưu IndexedDB trên máy, không cần đăng ký).
#   - Tài khoản + đồng bộ (máy chủ): worker/thuc-hanh.js, CHƯA BẬT trên web; khi chưa bật, engine tự ghi "sắp mở".
# Đọc PRACTICE-ENGINE.md ở gốc kho.
PE_DIR = pathlib.Path(_os.environ.get('NQN_PE_DIR') or pathlib.Path(__file__).parent / 'noi-dung' / 'thuc-hanh')  # NQN_PE_DIR: chỉ dùng khi kiểm thử
PE_GOC = 'thuc-hanh/bai-thuc-hanh/'
PE_SO_TAY = 'thuc-hanh/so-tay/'
PE_SOAN = 'quan-tri/bai-thuc-hanh/'
PE_CONG_CU = [('gioi-thieu', 'Giới thiệu', 'guide'), ('tu-danh-gia', 'Tự đánh giá', 'assessment'), ('huong-dan', 'Hướng dẫn', 'guide'),
              ('dong-ho', 'Đồng hồ', 'timer'), ('thu-thach', 'Thử thách', 'challenge'), ('kien-thuc', 'Kiến thức', 'quiz'),
              ('nhat-ky', 'Nhật ký', 'journal'), ('tien-trinh', 'Tiến trình', 'progress')]
PE_DUYET = {'nhap': 'Bản nháp', 'cho_duyet': 'Chờ Quý Nhơn duyệt', 'da_duyet': 'Đã duyệt'}
PE_CAU_HOI_TD = ('single', 'truefalse', 'scale', 'habit', 'body')
PE_CAU_HOI_KT = ('single', 'truefalse', 'situation', 'match')
# Mẫu bài v2 · Thực hành Dưỡng sinh Toàn diện (Thầy duyệt kiến trúc 13/12/2026): 20 trường, 5 lĩnh vực, 7 nhu cầu.
# Mã bài theo lĩnh vực chính: TH Dưỡng Thân · KH Dưỡng Khí · TU Dưỡng Thực · TT Dưỡng Tâm – Trí · NS Dưỡng Nếp sống.
PE_LINH_VUC = {'than': ('TH', 'Dưỡng Thân'), 'khi': ('KH', 'Dưỡng Khí – Hơi thở'), 'thuc': ('TU', 'Dưỡng Thực – Dinh dưỡng'),
               'tam_tri': ('TT', 'Dưỡng Tâm – Trí'), 'nep_song': ('NS', 'Dưỡng Nếp sống')}
PE_NHU_CAU = {'cham-soc-co-the': 'Tôi muốn chăm sóc cơ thể', 'giam-cang-thang': 'Giảm căng thẳng và thư giãn',
              'ngu-nghi': 'Cải thiện thói quen ngủ nghỉ', 'van-dong': 'Vận động thường xuyên', 'an-uong': 'Ăn uống hợp lý',
              'hoi-tho': 'Rèn luyện hơi thở', 'loi-song-lanh-manh': 'Xây dựng lối sống lành mạnh'}
PE_V3_BAT_BUOC = ('domain', 'summary', 'five_steps', 'evidence_label', 'stop_signs', 'emergency', 'author', 'updated_at')
PE_5_BUOC = [('nhan_biet', 'Nhận biết'), ('hieu_dung', 'Hiểu đúng'), ('chon_phu_hop', 'Chọn phù hợp'), ('thuc_hanh', 'Thực hành'), ('quan_sat', 'Quan sát và điều chỉnh')]
PE_V2_BAT_BUOC = ('domain', 'summary', 'goal', 'audience', 'not_for', 'steps', 'closing', 'see_doctor', 'author', 'updated_at')


def _pe_e(s):
    return str(s or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def pe_kiem(b, ten_file):
    """Kiểm một bài khi build: sai thì dừng, không đưa dữ liệu hỏng lên web."""
    loi = lambda m: f'Practice Engine · {ten_file}: {m}'
    assert b.get('schema_version') in (1, 2, 3), loi('schema_version phải là 1, 2 hoặc 3')
    if b['schema_version'] == 3:  # mẫu 5 bước gọn (Thầy gửi 17/12/2026): Nhận biết → Hiểu đúng → Chọn phù hợp → Thực hành → Quan sát
        for k in PE_V3_BAT_BUOC:
            assert b.get(k), loi(f'mẫu 5 bước thiếu trường {k}')
        assert b['domain'] in PE_LINH_VUC, loi(f'domain phải là một trong {list(PE_LINH_VUC)}')
        assert set(b.get('needs') or []) <= set(PE_NHU_CAU), loi(f'needs phải thuộc {list(PE_NHU_CAU)}')
        assert b['id'].startswith(PE_LINH_VUC[b['domain']][0] + '-'), loi(f"mã bài lĩnh vực {b['domain']} phải bắt đầu bằng {PE_LINH_VUC[b['domain']][0]}-")
        fs = b['five_steps']
        assert all(fs.get(k) for k, _ in PE_5_BUOC), loi(f'five_steps cần đủ {[k for k, _ in PE_5_BUOC]}')
        assert isinstance(fs['thuc_hanh'], list), loi('five_steps.thuc_hanh là danh sách các bước')
    if b['schema_version'] == 2:
        for k in PE_V2_BAT_BUOC:
            assert b.get(k), loi(f'mẫu v2 thiếu trường {k}')
        assert b['domain'] in PE_LINH_VUC, loi(f'domain phải là một trong {list(PE_LINH_VUC)}')
        assert set(b.get('domains_related') or []) <= set(PE_LINH_VUC) - {b['domain']}, loi('domains_related có lĩnh vực lạ hoặc trùng lĩnh vực chính')
        assert set(b.get('needs') or []) <= set(PE_NHU_CAU), loi(f'needs phải thuộc {list(PE_NHU_CAU)}')
        assert b['id'].startswith(PE_LINH_VUC[b['domain']][0] + '-'), loi(f"mã bài lĩnh vực {b['domain']} phải bắt đầu bằng {PE_LINH_VUC[b['domain']][0]}-")
        assert b.get('references') or b.get('verify_note'), loi('cần references (nguồn) hoặc verify_note (ghi chú kiểm chứng)')
        assert b.get('access', 'mo') in ('mo', 'chi_trong_chuong_trinh'), loi('access là mo hoặc chi_trong_chuong_trinh')
        c = b.get('check')
        assert not c or (c.get('before') and c.get('after')), loi('check cần before và after')
    assert re.fullmatch(r'[A-Z]{2,4}-[A-Za-z0-9-]{1,60}', b.get('id', '')), loi('id dạng PL-001, PL-T01, AS-JP001')
    assert re.fullmatch(r'[a-z0-9-]+', b.get('slug', '')), loi('slug chỉ gồm a-z, 0-9, -')
    assert b.get('title'), loi('thiếu title')
    assert b.get('review_status') in PE_DUYET, loi(f'review_status phải là một trong {list(PE_DUYET)}')
    t = b.get('tools') or {}
    assert set(t) <= {k for _, _, k in PE_CONG_CU}, loi('tools có khóa lạ')
    if t.get('assessment'):
        a = b.get('assessment') or {}
        assert a.get('id') and a.get('questions'), loi('bật assessment nhưng thiếu bộ câu hỏi')
        for q in a['questions']:
            assert q.get('type') in PE_CAU_HOI_TD, loi(f"câu {q.get('id')} loại lạ")
            assert q['type'] == 'scale' or q.get('options'), loi(f"câu {q.get('id')} thiếu lựa chọn")
        assert a.get('bands'), loi('assessment thiếu bands (lời gợi ý theo điểm)')
    if t.get('quiz'):
        for q in (b.get('quiz') or {}).get('questions') or []:
            assert q.get('type') in PE_CAU_HOI_KT, loi(f"câu {q.get('id')} loại lạ")
            assert q['type'] == 'match' and len(q.get('pairs') or []) >= 2 or q['type'] != 'match', loi(f"câu ghép {q.get('id')} cần ≥ 2 cặp")
            assert q['type'] in ('match', 'truefalse') or isinstance(q.get('answer'), int), loi(f"câu {q.get('id')} thiếu đáp án")
            assert q.get('explain'), loi(f"câu {q.get('id')} thiếu lời giải thích")
    if t.get('challenge'):
        ds = (b.get('challenge') or {}).get('days') or []
        assert ds and [d['day'] for d in ds] == list(range(1, len(ds) + 1)), loi('challenge.days phải đánh số 1, 2, 3… liên tục')
    assert b.get('stop_signs'), loi('mỗi bài thực hành phải có dấu hiệu cần dừng (stop_signs)')
    return b


PE_BAI = [pe_kiem(json.loads(p.read_text(encoding='utf-8')), p.name) for p in sorted(PE_DIR.glob('*.json'))]
assert len({b['id'] for b in PE_BAI}) == len(PE_BAI) and len({b['slug'] for b in PE_BAI}) == len(PE_BAI), 'Practice Engine: trùng id hoặc slug'
PE_HIEN = [b for b in PE_BAI if b.get('visible', True)]


def pe_khoa(b):
    return f"pe/{b['slug']}.html"


DUONG.update({'pe/index.html': PE_GOC, 'pe/so-tay.html': PE_SO_TAY, 'pe/soan.html': PE_SOAN})
TEN_DUONG.update({PE_GOC: 'Chương trình thực hành', PE_SO_TAY: 'Sổ tay thực hành', PE_SOAN: 'Soạn bài thực hành'})
CHA_RIENG[PE_SO_TAY] = PE_GOC
for _b in PE_HIEN:
    DUONG[pe_khoa(_b)] = f"{PE_GOC}{_b['slug']}/"
    TEN_DUONG[f"{PE_GOC}{_b['slug']}/"] = _b['title']
IVORY_TRANG |= {'pe/index.html', 'pe/so-tay.html', 'pe/soan.html'} | {pe_khoa(b) for b in PE_HIEN}
# Bài chưa được Thầy duyệt: vẫn dùng được nhưng không lập chỉ mục, không vào sitemap. Sổ tay và trang soạn là công cụ riêng.
CHO_HOAN_THIEN.update(pe_khoa(b) for b in PE_HIEN if b['review_status'] != 'da_duyet')
NOINDEX_THEM |= {'pe/so-tay.html', 'pe/soan.html', 'hv-online.html', 'pl-phap.html', 'phap-lanh/lo-trinh.html', 'sk-thai-doc.html'}  # ẩn 17/12/2026: khóa online, 108 Pháp lành (0 pháp), Bản đồ thực hành (trùng), Thải độc (dịch vụ có điều kiện, chỉ gửi link khi khách hỏi)
KHONG_CHI_MUC |= CHO_HOAN_THIEN | {'pe/so-tay.html', 'pe/soan.html', 'hv-online.html', 'pl-phap.html', 'phap-lanh/lo-trinh.html', 'sk-thai-doc.html'} | _KG_TRONG
PE_TAI = '<link rel="stylesheet" href="/assets/thuc-hanh/engine.css">'


def pe_js(du_lieu=None):
    nhung = f'<script>window.PE_BAI={json.dumps(du_lieu, ensure_ascii=False)};</script>' if du_lieu else ''
    ds = [{'id': b['id'], 'slug': b['slug'], 'title': b['title'], 'url': f"/{PE_GOC}{b['slug']}/",
           'days': len((b.get('challenge') or {}).get('days') or []), 'challenge': (b.get('challenge') or {}).get('id', ''),
           'legacy': (b.get('legacy') or {}).get('ids') or []} for b in PE_HIEN]
    return (f'{PE_TAI}{nhung}<script>window.PE_DS={json.dumps(ds, ensure_ascii=False)};</script>'
            '<script src="/assets/thuc-hanh/engine.js" defer></script>')


def _pe_ds(ds, lop='pe-ds'):
    return f'<ul class="{lop}">' + ''.join(f'<li>{_pe_e(x)}</li>' for x in ds) + '</ul>' if ds else ''


def _pe_anh(b, lop='pe-dau__anh', w=700):
    a = b.get('image') or {}
    if not a.get('file'):
        return ''
    return (f'<picture class="{lop}"><source type="image/webp" srcset="/assets/img/{a["file"]}-480.webp 480w, /assets/img/{a["file"]}-700.webp 700w" sizes="(min-width:900px) 460px, 100vw">'
            f'<img src="/assets/img/{a["file"]}-700.jpg" alt="{_pe_e(a.get("alt"))}" width="{a.get("w", w)}" height="{a.get("h", 560)}"></picture>')


def pe_trang(b):
    t = b.get('tools') or {}
    cong = [(m, n) for m, n, k in PE_CONG_CU if t.get(k)]
    duyet = '' if b['review_status'] == 'da_duyet' else (
        f'<p class="pe-duyet" role="note"><b>{PE_DUYET[b["review_status"]]}</b> Bản thử nghiệm: nội dung đang chờ Quý Nhơn duyệt. '
        'Các công cụ (tự đánh giá, đồng hồ, nhật ký, thử thách) đã dùng được, dữ liệu lưu trên máy của bạn.</p>')
    m = b.get('media') or {}
    video = (f'<video class="pe-video" controls preload="none" src="{_pe_e(m["video"])}"></video>' if m.get('video') else
             f'<p class="pe-cho">{_pe_e(m.get("video_note") or "Video hướng dẫn")} <span class="nhan-bs">Đang biên soạn</span></p>')
    audio = f'<audio class="pe-audio" controls preload="none" src="{_pe_e(m["audio"])}"></audio>' if m.get('audio') else ''
    _lh = lambda h: h if h.startswith(('/', 'http', '#', '../', 'mailto:', 'tel:')) else '../' + h   # khóa trang ở pe/, liên kết khóa cũ tính từ gốc
    lien = ''.join(f'<li><a href="{_pe_e(_lh(x["href"]))}">{_pe_e(x["label"])} →</a></li>' for x in b.get('related') or [])
    bang = {
        'gioi-thieu': f'''<div class="pe-doc">{''.join(f'<p>{_pe_e(x)}</p>' for x in b.get('intro') or [])}
  <h3>Mục tiêu</h3><p>{_pe_e(b.get('goal'))}</p>
  {f'<h3>Lợi ích của vận động phù hợp</h3>{_pe_ds(b.get("benefits"))}<p class="pe-ghi">{_pe_e(b.get("benefits_note"))}</p>' if b.get('benefits') else ''}
  <h3>Phù hợp với</h3>{_pe_ds(b.get('audience'))}
  <h3>Cần hỏi ý kiến chuyên môn trước</h3>{_pe_ds(b.get('not_for'), 'pe-ds pe-ds--luu-y')}
  {f'<h3>Đọc thêm</h3><ul class="pe-lien">{lien}</ul>' if lien else ''}</div>''',
        'tu-danh-gia': '<div data-pe="assessment"></div>',
        'huong-dan': f'''<div class="pe-doc"><h3>Chuẩn bị</h3>{_pe_ds(b.get('prepare'))}
  <h3>Các bước</h3><ol class="pe-buoc">{''.join(f'<li><b>{_pe_e(s["title"])}</b><span>{_pe_e(s["text"])}</span></li>' for s in b.get('steps') or [])}</ol>
  <h3>Hình ảnh và video</h3>{video}{audio}
  <h3>Lưu ý an toàn</h3>{_pe_ds(b.get('safety'))}
  <div class="pe-dung" id="dau-hieu-dung"><h3>Dấu hiệu cần dừng thực hành</h3>{_pe_ds(b.get('stop_signs'))}
  {f'<p class="pe-khan"><b>Khẩn cấp:</b> {_pe_e(b["emergency"])} <a href="tel:115">Gọi 115</a></p>' if b.get('emergency') else ''}
  <p><a href="/thuc-hanh/an-toan/">An toàn thực hành →</a></p></div></div>''',
        'dong-ho': '<div data-pe="timer"></div>',
        'thu-thach': '<div data-pe="challenge"></div>',
        'kien-thuc': '<div data-pe="quiz"></div>',
        'nhat-ky': '<div data-pe="journal"></div>',
        'tien-trinh': '<div data-pe="progress"></div>',
    }
    if b['schema_version'] == 2:
        bang.update(_pe_v2_bang(b, video, audio, lien))
    if b['schema_version'] == 3:  # một trang đọc liền: mức căn cứ + 5 bước ở tab đầu, không tách tab Giới thiệu
        v3 = _pe_v3_bang(b)
        bang['huong-dan'] = v3['gioi-thieu'].replace('</dl></div>', '</dl>', 1) + v3['huong-dan'].replace('<div class="pe-doc">', '', 1)
        cong = [x for x in cong if x[0] != 'gioi-thieu']
    gon = PE_NGAN.get(b['id'])
    if gon:
        bang['huong-dan'] = _pe_ngan_bang(b)
    tieu = dict((m, n) for m, n, _ in PE_CONG_CU)
    nhan = (f"{PE_LINH_VUC[b['domain']][1]}" if b['schema_version'] >= 2 else
            f"{_pe_e(b.get('collection_label'))} · {_pe_e(b.get('category_label'))} · <span>{_pe_e(b['id'])}</span>")
    lv_phu = ''.join(f'<li>{PE_LINH_VUC[x][1]}</li>' for x in b.get('domains_related') or [])
    lv_phu = f'<ul class="pe-lv-phu" aria-label="Lĩnh vực liên quan"><li><b>Liên quan:</b></li>{lv_phu}</ul>' if lv_phu else ''
    dau = '' if not gon else f'''
<section class="pe-trang pe-dau pe-dau--gon"><div class="khung">
  <div class="pe-dau__chu"><h1 id="h1-trang">{gon['ten']}</h1><p class="pe-phu">{gon['phu']}</p></div>
</div></section>'''
    return (dau or f'''
<section class="pe-trang pe-dau"><div class="khung">
  {_pe_anh(b)}
  <div class="pe-dau__chu">
    <p class="pe-nhan">{nhan}</p>
    <h1 id="h1-trang">{_pe_e(b['title'])}</h1>
    <p class="pe-phu">{_pe_e(b.get('subtitle'))}</p>{lv_phu}
    <ul class="pe-the-nho"><li>Cấp độ: <b>{_pe_e(b.get('level_label'))}</b></li><li><b>{_pe_e(b.get('duration_label'))}</b></li><li>Miễn phí · không cần đăng ký</li></ul>
    {duyet}
  </div>
</div></section>''') + f'''
<div class="pe-trang{' pe-gon' if gon else ''}" data-pe-bai="{_pe_e(b['id'])}"><div class="khung">
  <nav class="pe-tab" aria-label="Các phần của bài thực hành" data-pe-tabs>{''.join(f'<a href="#{m}" data-pe-tab="{m}">{n}</a>' for m, n in cong)}</nav>
  {''.join(f'<section class="pe-panel" id="{m}" data-pe-panel aria-labelledby="{m}-ten"><h2 id="{m}-ten">{tieu[m]}</h2>{bang[m]}</section>' for m, _ in cong)}
  <p class="pe-so-tay-link"><a href="/{PE_SO_TAY}">Mở Sổ tay thực hành của tôi →</a></p>
</div></div>
{pe_js(b)}{'<script src="/assets/so-tay-nhanh.js" defer></script>' if b['schema_version'] == 3 else ''}'''


def _pe_v2_bang(b, video, audio, lien):
    """Mẫu bài v2 (20 trường Thầy giao 13/12/2026). Thứ tự: an toàn đứng TRƯỚC các bước; cuối bài là kết thúc, tự quan sát, duy trì, nguồn, người duyệt."""
    ds, e = _pe_ds, _pe_e
    by_id = {x['id']: x for x in PE_HIEN}
    for x in PE_HIEN:
        for m in (x.get('legacy') or {}).get('ids') or []:
            by_id.setdefault(m, x)
    lq = ''.join(f'<li><a href="/{PE_GOC}{by_id[m]["slug"]}/">{e(by_id[m]["title"])} · {e(by_id[m]["id"])} →</a></li>'
                 for m in b.get('related_practices') or [] if m in by_id)
    ct = b.get('programs') or []
    cn = b.get('contemplation') or {}
    chiem = ''
    if cn.get('text'):
        lk = f'<p><a href="{e(cn["href"])}">{e(cn.get("link_label") or "Đọc trọn lời nguyện")} →</a></p>' if cn.get('href') else ''
        chiem = (f'<aside class="pe-chiem" aria-label="Lời chiêm nghiệm"><p class="pe-chiem__nhan">Lời chiêm nghiệm · {e(cn.get("label"))}</p>'
                 f'<p class="pe-chiem__loi">{e(cn["text"])}</p>{lk}</aside>')
    nc = ''.join(f'<li>{PE_NHU_CAU[x]}</li>' for x in b.get('needs') or [])
    ng = ''.join(f'<li>{e(r["label"])}' + (f' · <span>{e(r["note"])}</span>' if r.get('note') else '') + '</li>' for r in b.get('references') or [])
    ra = b.get('reviewer') or (PE_DUYET[b['review_status']] if b['review_status'] != 'da_duyet' else '')
    cu = (b.get('legacy') or {}).get('note')
    p = lambda xs: ''.join(f'<p>{e(x)}</p>' for x in xs or [])
    lv_lq = ' · '.join(PE_LINH_VUC[x][1] for x in b.get('domains_related') or [])
    gt = (f'<div class="pe-doc">{p(b.get("intro") or [b["summary"]])}'
          f'<h3>Mục tiêu</h3><p>{e(b["goal"])}</p>{chiem}'
          f'<h3>Phù hợp với</h3>{ds(b["audience"])}'
          f'<h3>Cần thận trọng · không nên tự tập</h3>{ds(b["not_for"], "pe-ds pe-ds--luu-y")}'
          f'<h3>Kiến thức nền</h3>{p(b.get("background"))}'
          + (f'<p class="pe-ghi">{e(b["benefits_note"])}</p>' if b.get('benefits_note') else '')
          + '<h4 class="pe-h4">Nguồn tham khảo</h4>'
          + (f'<ul class="pe-ds pe-ds--nguon">{ng}</ul>' if ng else '')
          + (f'<p class="pe-ghi">{e(b["verify_note"])}</p>' if b.get('verify_note') else '')
          + '<dl class="pe-thong-tin">'
          + f'<div><dt>Lĩnh vực chính</dt><dd>{PE_LINH_VUC[b["domain"]][1]}</dd></div>'
          + (f'<div><dt>Lĩnh vực liên quan</dt><dd>{lv_lq}</dd></div>' if lv_lq else '')
          + (f'<div><dt>Dành cho nhu cầu</dt><dd><ul class="pe-ds">{nc}</ul></dd></div>' if nc else '')
          + f'<div><dt>Cấp độ · thời lượng</dt><dd>{e(b.get("level_label"))} · {e(b.get("duration_label"))}</dd></div>'
          + f'<div><dt>Người soạn</dt><dd>{e(b["author"])}</dd></div>'
          + f'<div><dt>Người duyệt</dt><dd>{e(ra)}</dd></div>'
          + f'<div><dt>Cập nhật</dt><dd>{e(b["updated_at"])}</dd></div>'
          + (f'<div><dt>Ghi chú chuyển đổi</dt><dd>{e(cu)}</dd></div>' if cu else '')
          + '</dl>'
          + (f'<h3>Bài thực hành liên quan</h3><ul class="pe-lien">{lq}</ul>' if lq else '')
          + '<h3>Chương trình có dùng bài này</h3>'
          + (ds([x['label'] for x in ct]) if ct else '<p class="pe-cho">Chưa có chương trình nào. <span class="nhan-bs">Đang biên soạn</span></p>')
          + (f'<h3>Đọc thêm</h3><ul class="pe-lien">{lien}</ul>' if lien else '') + '</div>')
    ck = b.get('check')
    hd = ('<div class="pe-doc"><div class="pe-dung pe-dung--dau" id="dau-hieu-dung"><h3>Trước khi bắt đầu: an toàn</h3>' + ds(b.get('safety'))
          + '<h4 class="pe-h4">Dừng ngay khi có một trong các dấu hiệu</h4>' + ds(b['stop_signs'])
          + (f'<p class="pe-khan"><b>Khẩn cấp:</b> {e(b["emergency"])} <a href="tel:115">Gọi 115</a></p>' if b.get('emergency') else '') + '</div>'
          + '<h3>Chuẩn bị</h3>' + ds(b.get('prepare'))
          + f'<p><b>Dụng cụ:</b> {e(", ".join(b["equipment"])) if b.get("equipment") else "không cần."}</p>'
          + f'<p><b>Thời lượng:</b> {e(b.get("duration_label"))}</p>'
          + '<h3>Các bước</h3><ol class="pe-buoc">' + ''.join(f'<li><b>{e(s["title"])}</b><span>{e(s["text"])}</span></li>' for s in b['steps']) + '</ol>'
          + '<div data-pe="done"></div>'
          + (f'<h3>Những lỗi thường gặp</h3>{ds(b["common_mistakes"], "pe-ds pe-ds--luu-y")}' if b.get('common_mistakes') else '')
          + f'<h3>Kết thúc và tự quan sát</h3>{p(b["closing"])}'
          + (f'<h4 class="pe-h4">Câu hỏi tự quan sát</h4>{ds(b["self_observe"])}' if b.get('self_observe') else '')
          + (f'<p class="pe-ghi">Tự chấm trước và sau, thang 0–10: “{e(ck["before"])}” và “{e(ck["after"])}”. Ghi ở phần <a href="#nhat-ky">Nhật ký</a>.</p>' if ck else '')
          + (f'<h3>Tần suất và duy trì</h3><p>{e(b["frequency"])}</p>{ds(b.get("maintain"))}' if b.get('frequency') else '')
          + f'<h3>Hình ảnh, âm thanh và video</h3>{video}{audio}'
          + f'<div class="pe-dung pe-dung--bs"><h3>Khi nào cần gặp bác sĩ</h3>{ds(b["see_doctor"])}'
          + '<p><a href="/thuc-hanh/an-toan/">An toàn thực hành →</a></p></div></div>')
    return {'gioi-thieu': gt, 'huong-dan': hd}


def _pe_v3_bang(b):
    """Mẫu 5 bước gọn: một trang đọc liền, đúng 5 nhãn, cuối bài là dấu hiệu dừng + ghi chú khẩn cấp + nút lưu Sổ tay."""
    e, fs = _pe_e, b['five_steps']
    buoc = ''
    for i, (k, nhan) in enumerate(PE_5_BUOC, 1):
        v = fs[k]
        noi = ('<ol class="pe-buoc">' + ''.join(f'<li><span>{e(x)}</span></li>' for x in v) + '</ol>') if isinstance(v, list) else f'<p>{e(v)}</p>'
        buoc += f'<li class="pe5__buoc" id="buoc-{k.replace("_", "-")}"><p class="pe5__nhan"><span>{i}</span>{nhan}</p>{noi}</li>'
    gt = (f'<div class="pe-doc"><p class="pe5__bang"><b>Dựa trên</b> {e(b["evidence_label"].removeprefix("Có căn cứ ").capitalize())}</p>'
          f'<p>{e(b["summary"])}</p>'
          '<dl class="pe-thong-tin">'
          f'<div><dt>Lĩnh vực</dt><dd>{PE_LINH_VUC[b["domain"]][1]}</dd></div>'
          f'<div><dt>Thời lượng · mức độ</dt><dd>{e(b.get("duration_label"))} · {e(b.get("level_label"))}</dd></div>'
          + (f'<div><dt>Lúc nên tập</dt><dd>{e(b["best_time"])}</dd></div>' if b.get('best_time') else '')
          + f'<div><dt>Người duyệt</dt><dd>{e(b.get("reviewer"))}{" · " + e(b["reviewed_at"]) if b.get("reviewed_at") else ""}</dd></div>'
          '</dl></div>')
    hd = (f'<div class="pe-doc"><ol class="pe5">{buoc}</ol>'
          '<div data-pe="done"></div>'
          f'<form class="pe5-luu" data-luu-nhanh data-id="{e(b["id"])}" data-title="{e(b["title"])}">'
          '<label for="pe5-ghi">Một dòng cảm nhận sau khi tập <small>(không bắt buộc)</small></label>'
          '<input id="pe5-ghi" name="note" maxlength="200" autocomplete="off" placeholder="Ví dụ: vai nhẹ hơn, thở êm hơn">'
          '<button class="pe-nut" type="submit">Lưu vào Sổ tay hôm nay</button><p class="pe-ghi" role="status" aria-live="polite" data-luu-bao></p></form>'
          f'<div class="pe-dung" id="dau-hieu-dung"><h3>Dừng ngay khi có một trong các dấu hiệu</h3>{_pe_ds(b["stop_signs"])}'
          f'<p class="pe-khan"><b>Lưu ý y tế:</b> {e(b["emergency"])} <a href="tel:115">Gọi 115</a></p>'
          f'<p class="pe-ghi">{e(b.get("disclaimer") or "Nội dung hướng dẫn tự chăm sóc, không thay thế chẩn đoán và điều trị y khoa.")}</p>'
          '<p><a href="/thuc-hanh/an-toan/">An toàn thực hành →</a></p></div></div>')
    return {'gioi-thieu': gt, 'huong-dan': hd}


# Bản một màn hình (Thầy 23/12/2026): hình từng động tác + vài chữ. Chữ rút từ đúng bài JSON đã duyệt; bài đầy đủ nằm trong "Làm kỹ từng bước".
# Dấu hiệu phải dừng và 115 luôn hiện sẵn. ten = H1 và tên trên đường dẫn; td, mt = tiêu đề và mô tả cho Google.
PE_NGAN = {
    'TH-002': dict(ten='Giãn cổ vai gáy', phu='5 phút · khi ngồi lâu mỏi cổ', td='Bài tập giãn cổ vai gáy 5 phút tại nhà',
        mt='Năm động tác giãn cổ vai gáy ngồi ngay trên ghế: nâng vai, nghiêng đầu, thu cằm, ấp ấm gáy. Có hình từng bước và dấu hiệu cần dừng.',
        buoc=[('ngoi-ghe', 'Ngồi thẳng', 'Chân chạm sàn'), ('nang-vai', 'Nâng vai, thả xuống', '5 lần'), ('gian-co', 'Nghiêng đầu', 'Mỗi bên 15–20 giây, 2 lượt'),
              ('thu-cam', 'Thu cằm về sau', '5 giây, 5 lần'), ('ap-gay', 'Áp tay ấm lên gáy', '20 giây')],
        nhac='Làm chậm, nhẹ. <b>Không bẻ cổ kêu rắc.</b>',
        dung=[('yeu-tay', 'Tê buốt, yếu tay'), ('met', 'Chóng mặt, ù tai, nhức đầu'), ('sot', 'Đau sau té ngã, có sốt')],
        khan='Đau cổ dữ dội kèm sốt, cứng gáy, yếu liệt, khó thở'),
    'KH-002': dict(ten='Thở bụng chậm', phu='4 phút · hít 4, ngừng 2, thở 6', td='Cách thở bụng 4 phút giúp thư giãn',
        mt='Hướng dẫn thở bụng bằng hình: hít vào 4 giây, ngừng 2 giây, thở ra 6 giây. Bài 4 phút cho người mới, có đồng hồ đếm và dấu hiệu cần dừng.',
        buoc=[('thien', 'Ngồi thẳng', 'Hoặc nằm ngửa'), ('tho-bung', 'Đặt tay lên bụng', 'Dưới rốn'), ('hit-vao', 'Hít vào 4 giây', 'Bụng phồng'),
              ('ngung-tho', 'Ngừng 2 giây', 'Không gồng'), ('tho-ra', 'Thở ra 6 giây', 'Bụng xẹp')],
        nhac='Làm 6–10 nhịp. Thấy dài thì đổi: <b>hít 3, ngừng 1, thở 4.</b>',
        dung=[('met', 'Hoa mắt, chóng mặt, hụt hơi'), ('ban-tay', 'Tê đầu ngón tay'), ('dau-nguc', 'Tức ngực, ho liên tục')],
        khan='Khó thở đột ngột, đang lên cơn hen, bệnh tim phổi cấp'),
    'NS-001': dict(ten='Đánh thức khớp', phu='8 phút · buổi sáng hoặc khi ngồi lâu', td='Bài tập khớp buổi sáng 8 phút, dễ làm',
        mt='Năm động tác xoay khớp nhẹ nhàng buổi sáng: cổ tay, vai, hông, vươn tay, vung tay. Hợp người mới tập, có hình từng bước và dấu hiệu cần dừng.',
        buoc=[('xoay-co-tay', 'Xoay cổ tay, cổ chân', '8 vòng mỗi chiều'), ('xoay-vai', 'Xoay vai', 'Ra sau 8, ra trước 5'), ('xoay-hong', 'Xoay hông', '6 vòng mỗi chiều'),
              ('vuon-tay', 'Vươn tay, hạ xuống', '6 lần'), ('vung-tay', 'Vung tay nhẹ', '1 phút')],
        nhac='Đau gối, dễ ngã: đứng cạnh tường hoặc ngồi ghế. <b>Bệnh tim chưa ổn, mới mổ, mới chấn thương: hỏi bác sĩ trước.</b>',
        dung=[('dau-goi', 'Đau nhói gối, hông, vai, lưng'), ('met', 'Chóng mặt, xây xẩm'), ('tim', 'Tim đập quá nhanh')],
        khan='Đau ngực, khó thở bất thường'),
    'TT-002': dict(ten='Thả lỏng trước khi ngủ', phu='7 phút · trước giờ ngủ 20–30 phút', td='Bài thở, thả lỏng 7 phút trước khi ngủ',
        mt='Bài thả lỏng 7 phút trước giờ ngủ cho người khó ngủ: nằm yên, thở bụng 4–6, thả lỏng từ đầu tới chân. Có hình từng bước, tự làm tại nhà.',
        buoc=[('nam-ngua', 'Nằm ngửa', 'Kê gối mỏng dưới gối'), ('hit-vao', 'Hít vào 4 giây', 'Bụng nâng lên'), ('tho-ra', 'Thở ra 6 giây', '8 nhịp'),
              ('tha-long', 'Thả lỏng dần', 'Từ trán tới gót chân'), ('ngu', 'Còn nghĩ ngợi?', 'Quay về hơi thở')],
        nhac='Tắt bớt đèn, để điện thoại ra xa. <b>Mất ngủ trên 3 tuần, ngáy to kèm ngưng thở: nên đi khám.</b>',
        dung=[('met', 'Ngộp thở khi nằm ngửa'), ('hoi', 'Càng đếm càng lo: thở tự nhiên, đừng đếm')],
        khan='Đau ngực, khó thở đột ngột'),
    'TT-003': dict(ten='Dịu căng thẳng', phu='3 phút · làm ngay tại chỗ', td='Cách giảm căng thẳng nhanh trong 3 phút',
        mt='Bài 3 phút khi đầu óc quá tải: chân chạm sàn, nhìn 5 vật, nghe 3 tiếng, chạm 1 thứ, thở phào 3 lần. Có hình từng bước, làm được ngay tại bàn.',
        buoc=[('chan', 'Hai chân chạm sàn', ''), ('mat', 'Nhìn 5 vật', ''), ('tai', 'Nghe 3 tiếng', ''), ('ban-tay', 'Chạm 1 thứ', ''),
              ('tho-phao', 'Thở phào', '3 lần'), ('hoi', 'Tự hỏi', 'Việc nhỏ nào cần làm ngay?')],
        nhac='Buồn lo kéo dài, ảnh hưởng sinh hoạt: <b>gặp bác sĩ hoặc chuyên gia tâm lý.</b>',
        dung=[('met', 'Hồi hộp, choáng, sợ hãi không giảm dù đã nghỉ')],
        khan='Đau thắt ngực, khó thở, tê tay trái, vã mồ hôi lạnh'),
}


for _b in PE_HIEN:
    if _b['id'] in PE_NGAN:
        TEN_DUONG[f"{PE_GOC}{_b['slug']}/"] = PE_NGAN[_b['id']]['ten']


def _pe_ngan_bang(b):
    e, n, day = _pe_e, PE_NGAN[b['id']], _pe_v3_bang(b)
    buoc = ''.join(f'<li><span>{hinh(h, 88)}<em>{i}</em></span><b>{t}</b>{f"<small>{m}</small>" if m else ""}</li>' for i, (h, t, m) in enumerate(n['buoc'], 1))
    # phần đầy đủ: lấy đúng khối năm bước của bài, bỏ nút, ô ghi và khối dấu hiệu dừng (đã đứng riêng bên ngoài)
    ky = re.search(r'<ol class="pe5">.*</ol>(?=<div data-pe="done">)', day['huong-dan'], re.S).group(0)
    luu = re.search(r'<form class="pe5-luu".*?</form>', day['huong-dan'], re.S).group(0)
    h = (f'<ol class="pe-hinh">{buoc}</ol><p class="pe-nhac">{n["nhac"]}</p>'
         f'<div class="pe-dung pe-dung--gon" id="dau-hieu-dung"><h3>Dừng ngay, nếu thấy</h3><ul>{"".join(f"<li>{hinh(x, 40)}<b>{t}</b></li>" for x, t in n["dung"])}</ul></div>'
         f'<a class="pe-115" href="tel:115">{hinh("goi", 40)}<span>{n["khan"]}<b>Gọi 115 ngay</b></span></a>'
         '<div data-pe="done"></div>'
         + mo_them('Làm kỹ từng bước', f'<p>{e(b["summary"])}.</p>{ky}<h3>Dấu hiệu cần dừng</h3>{_pe_ds(b["stop_signs"])}<p><b>Lưu ý y tế:</b> {e(b["emergency"])}</p>'
                   f'<p class="pe-ghi"><b>Dựa trên:</b> {e(b["evidence_label"].removeprefix("Có căn cứ "))}. {e(b.get("disclaimer"))}</p>')
         + mo_them('Ghi lại cảm nhận hôm nay', luu)
         + f'<p class="pe-ghi pe-duyet-nho">{e(b.get("reviewer"))} duyệt ngày {e(b.get("reviewed_at"))}. Không thay thế chẩn đoán và điều trị y khoa. <a href="/thuc-hanh/an-toan/">Khi nào cần đi khám →</a></p>')
    return h.replace('src="assets/', 'src="/assets/')


def pe_hub():
    the = ''.join(f'''<a class="pe-bai-the" href="/{PE_GOC}{b['slug']}/">{_pe_anh(b, 'pe-bai-the__anh')}
  <span class="pe-bai-the__chu"><small>{PE_LINH_VUC[b['domain']][1] if b['schema_version'] >= 2 else _pe_e(b.get('collection_label'))} · {_pe_e(b['id'])}</small><b>{_pe_e(b['title'])}</b>
  <span>{_pe_e(b.get('duration_label'))} · {_pe_e(b.get('level_label'))}</span>
  {'' if b['review_status'] == 'da_duyet' else f'<em>{PE_DUYET[b["review_status"]]}</em>'}<i data-pe-tien-do="{_pe_e(b['id'])}"></i></span></a>''' for b in PE_HIEN if b['review_status'] == 'da_duyet')  # Thầy 17/12/2026: chỉ hiện bài đã duyệt
    ds_bai = f'<h2 class="pe-h2">Các bài đang mở</h2>\n  <div class="pe-bai-luoi">{the}</div>' if the else ''
    return f'''
<section class="pe-trang pe-dau pe-dau--hub"><div class="khung">
  <div class="pe-dau__chu">
    <p class="pe-nhan">Thực hành · Nuôi dưỡng</p>
    <h1 id="h1-trang">Chương trình thực hành</h1>
    <p class="pe-phu">Biến tri thức thành hành động. Biến hành động thành thói quen. Biến thói quen thành năng lực tự chăm sóc.</p>
    <ul class="pe-the-nho"><li>Miễn phí</li><li>Không cần đăng ký</li><li>Dữ liệu lưu trên máy của bạn</li></ul>
  </div>
</div></section>
<section class="pe-trang"><div class="khung">
  {ds_bai}
  <div class="pe-hop">
    <h2 class="pe-h2">Sổ tay thực hành của tôi</h2>
    <p>Nhật ký, thử thách đang làm, tiến trình theo tuần và tháng, nhắc nhở và xuất dữ liệu. Mọi thứ nằm trên thiết bị của bạn.</p>
    <a class="pe-nut" href="/{PE_SO_TAY}">Mở Sổ tay →</a>
  </div>
  <p class="pe-ghi">Đây là công cụ hỗ trợ tự chăm sóc, không chẩn đoán bệnh, không thay thế chẩn đoán và điều trị y khoa. <a href="/thuc-hanh/an-toan/">An toàn thực hành →</a></p>
</div></section>
{pe_js()}'''


PE_SO_TAY_HTML = f'''
<section class="pe-trang pe-dau pe-dau--hub"><div class="khung"><div class="pe-dau__chu">
  <p class="pe-nhan">Thực hành · Hồ sơ cá nhân</p>
  <h1 id="h1-trang">Sổ tay thực hành</h1>
  <p class="pe-phu">Hành trình tự chăm sóc của riêng bạn. Chỉ ghi nhận những gì bạn đã thực sự làm.</p>
</div></div></section>
<div class="pe-trang" data-pe-so-tay><div class="khung">
  <nav class="pe-tab" aria-label="Các phần của sổ tay" data-pe-tabs>
    <a href="#so-tay-nhanh" data-pe-tab="so-tay-nhanh">Hôm nay</a><a href="#tien-trinh" data-pe-tab="tien-trinh">Tiến trình</a><a href="#nhat-ky" data-pe-tab="nhat-ky">Nhật ký</a>
    <a href="#thu-thach" data-pe-tab="thu-thach">Thử thách</a><a href="#nhac-nho" data-pe-tab="nhac-nho">Nhắc nhở</a>
    <a href="#bai-da-luu" data-pe-tab="bai-da-luu">Bài đã lưu</a><a href="#du-lieu" data-pe-tab="du-lieu">Dữ liệu</a><a href="#tai-khoan" data-pe-tab="tai-khoan">Tài khoản</a></nav>
  <section class="pe-panel" id="so-tay-nhanh" data-pe-panel><h2>Ghi chép sau mỗi lần tập</h2><div data-so-tay-nhanh><p class="pe-ghi">Đang mở…</p></div></section>
  <section class="pe-panel" id="tien-trinh" data-pe-panel><h2>Tiến trình</h2><div data-pe="progress" data-pe-tat-ca></div></section>
  <section class="pe-panel" id="nhat-ky" data-pe-panel><h2>Nhật ký</h2><div data-pe="journal" data-pe-tat-ca></div></section>
  <section class="pe-panel" id="thu-thach" data-pe-panel><h2>Thử thách và huy hiệu</h2><div data-pe="challenges"></div></section>
  <section class="pe-panel" id="nhac-nho" data-pe-panel><h2>Nhắc nhở</h2><div data-pe="reminder"></div></section>
  <section class="pe-panel" id="bai-da-luu" data-pe-panel><h2>Bài đã lưu</h2><div class="tt-luu" data-bai-da-luu><p class="tt-luu__trong">Đang mở danh sách…</p></div></section>
  <section class="pe-panel" id="du-lieu" data-pe-panel><h2>Dữ liệu và quyền riêng tư</h2><div data-pe="data"></div></section>
  <section class="pe-panel" id="tai-khoan" data-pe-panel><h2>Tài khoản</h2><div data-pe="account"></div></section>
  <p class="pe-so-tay-link"><a href="/{PE_GOC}">← Chương trình thực hành</a></p>
</div></div>
{pe_js()}<script src="/assets/tuong-tac.js" defer></script><script src="/assets/so-tay-nhanh.js" defer></script>'''

PE_SOAN_HTML = f'''
<section class="pe-trang pe-dau pe-dau--hub"><div class="khung"><div class="pe-dau__chu">
  <p class="pe-nhan">Quản trị · Practice Engine</p>
  <h1 id="h1-trang">Soạn bài thực hành</h1>
  <p class="pe-phu">Soạn hoặc sửa một bài, bật tắt từng công cụ, kiểm tra rồi tải file JSON. Không cần sửa mã giao diện.</p>
</div></div></section>
<div class="pe-trang"><div class="khung"><section class="pe-the pe-duyet-khung" data-pe-duyet aria-labelledby="pe-duyet-tde"><h2 id="pe-duyet-tde">Duyệt và xuất bản</h2><p>Đang tải…</p></section></div></div>
<div class="pe-trang"><div class="khung" data-pe-soan></div></div>
<script>window.PE_TAT_CA={json.dumps(PE_BAI, ensure_ascii=False)};</script>
{PE_TAI}<script src="/assets/thuc-hanh/soan.js" defer></script>'''

PE_PAGES = [('pe/index.html', 'Chương trình thực hành · Tự đánh giá, nhật ký, thử thách 7 ngày · Đức Nghiêm Trí',
             'Chương trình thực hành miễn phí: tự đánh giá, hướng dẫn, đồng hồ, nhật ký, thử thách 7 ngày và tiến trình. Không cần đăng ký, dữ liệu lưu trên máy của bạn.', pe_hub(), '../'),
            ('pe/so-tay.html', 'Sổ tay thực hành · Đức Nghiêm Trí', 'Nhật ký, tiến trình, thử thách, nhắc nhở và dữ liệu thực hành cá nhân.', PE_SO_TAY_HTML, '../'),
            ('pe/soan.html', 'Soạn bài thực hành · Quản trị · Đức Nghiêm Trí', 'Công cụ soạn bài thực hành.', PE_SOAN_HTML, '../')] + [
    (pe_khoa(b), f"{PE_NGAN[b['id']]['td']} · {TEN_WEB}" if b['id'] in PE_NGAN else f"{b['title']} · {b.get('collection_label') or PE_LINH_VUC[b['domain']][1]} · Đức Nghiêm Trí",
     PE_NGAN[b['id']]['mt'] if b['id'] in PE_NGAN else
     (f"{b['subtitle']}. {b['duration_label']}, 5 bước: nhận biết, hiểu đúng, chọn phù hợp, thực hành, quan sát. Có dấu hiệu cần dừng." if b['schema_version'] == 3 else
      f"{b.get('subtitle', '')} {b.get('duration_label', '')}: tự đánh giá, hướng dẫn an toàn, đồng hồ, nhật ký, thử thách và tiến trình.".strip()), pe_trang(b), '../') for b in PE_HIEN]



# ===== QUYỀN RIÊNG TƯ (Thầy giao 13/12/2026: "Làm trang Quyền riêng tư xong báo tôi ktra") =====
# Bám đúng dữ liệu web đang thu thật: Durable Object ThucHanh (tài khoản, nhật ký, bài lưu), TuongTac (mã thiết bị),
# CongDong (đăng ký tham gia hoạt động, quản trị), LuotXem (chỉ đếm số). Đặt lịch lưu ở ThucHanh (worker/dat-lich.js).
# Đổi cách thu dữ liệu ở đâu thì sửa QRT_MUC và QRT_CAP_NHAT ở đây.
QRT_TEN = 'quyen-rieng-tu.html'
LT_TEN = 'st-luu-tam.html'
LT_TEN_TRANG = 'Giải Mã Bản Đồ Sức Khỏe'  # tên trang, Thầy chốt 29/12/2026; đổi ở đây là đổi khắp web
QRT_CAP_NHAT = '31/12/2026'
QRT_TOM = [
    ('sach', 'Đọc và tập', 'Không cần cho thông tin'), ('khien', 'Hỏi rất ít', 'Chỉ hỏi điều cần cho việc bạn chọn'),
    ('khoa', 'Không bán dữ liệu', 'Không quảng cáo, không theo dõi'), ('chia-khoa', 'Bạn làm chủ', 'Tự tải về, tự xóa, hoặc nhắn tôi')]
# (tiêu đề, [đoạn hoặc ('ul', [..])])
QRT_MUC = [
    ('Ai chịu trách nhiệm dữ liệu', [
        'Web nguyenquynhon.com do tôi, Nguyễn Quý Nhơn (Đức Nghiêm Trí), Y sĩ Y học cổ truyền, giấy phép hành nghề số 802/QNG-GPHN, trực tiếp quản lý.',
        ('ul', ['Địa chỉ: 5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi',
                'Điện thoại / Zalo: <a href="tel:0915472315">0915.472.315</a>',
                'Email: <a href="mailto:ducnghiemtri@gmail.com">ducnghiemtri@gmail.com</a>']),
        'Mọi câu hỏi hay yêu cầu về dữ liệu cá nhân, bạn gửi về một trong ba địa chỉ trên.']),
    ('Khi bạn chỉ đọc và thực hành', [
        'Bạn không cần cho tôi biết bạn là ai. Một số thông tin được lưu ngay trong trình duyệt trên máy của bạn để web dùng tiện hơn, và không gửi về máy chủ:',
        ('ul', ['Nhật ký thực hành, các lần đánh dấu "Đã thực hành", thử thách, kết quả tự đánh giá (bộ nhớ IndexedDB của trình duyệt).',
                'Bài đã lưu, chuỗi ngày thực hành, cài đặt nhạc nền bật hay tắt (bộ nhớ localStorage).',
                'Những dấu nhỏ trong một lần xem, ví dụ đã thắp đèn hay chưa (sessionStorage, tự mất khi đóng trình duyệt).']),
        'Bạn xóa được tất cả bằng cách xóa dữ liệu trang web trong cài đặt trình duyệt, hoặc dùng nút "Xóa dữ liệu trên máy này" ở <a href="pe/so-tay.html">Sổ tay thực hành</a>.']),
    ('Ba nút Yêu thích · Chia sẻ · Lưu và số lượt truy cập', [
        'Để đếm "số người" bấm ba nút cuối bài, trình duyệt của bạn tự tạo một mã ngẫu nhiên. Mã này không gắn với tên, số điện thoại hay email. Máy chủ chỉ ghi mã đó đã bấm nút nào ở bài nào.',
        'Để chặn bấm hàng loạt, máy chủ giữ một bản băm (đã biến đổi, không đọc ngược được) của địa chỉ IP theo từng giờ, và xóa sau 2 giờ.',
        'Bộ đếm lượt truy cập chỉ cộng thêm một con số cho mỗi lần xem web, không lưu bất cứ điều gì về bạn.']),
    ('Khi bạn tạo tài khoản', [
        'Tài khoản giúp bạn giữ nhật ký lâu dài và dùng trên nhiều máy. Tạo tài khoản là tự nguyện. Khi tạo, bạn đánh dấu đồng ý lưu dữ liệu, và web ghi lại thời điểm đồng ý đó.',
        ('ul', ['Thông tin tài khoản: tên đăng nhập (email hoặc số điện thoại), tên hiển thị nếu bạn ghi.',
                'Mật khẩu và mã khôi phục: chỉ lưu bản băm. Không ai, kể cả tôi, đọc được mật khẩu của bạn.',
                'Dữ liệu bạn đồng bộ: nhật ký, phiên thực hành, thử thách, kết quả tự đánh giá, bài đã lưu, cài đặt.',
                f'Cookie đăng nhập (tên <code>pe_tk</code>), hạn 60 ngày và tự gia hạn khi bạn mở trang Đặt lịch hoặc {LT_TEN_TRANG}, trình duyệt không cho mã trên trang đọc được.',
                'Số lần đăng nhập sai, kèm tên đăng nhập và địa chỉ IP, để khóa 15 phút khi sai quá 6 lần và chặn tạo tài khoản hàng loạt.']),
        'Trang quản trị của web không có chức năng xem nhật ký hay kết quả tự đánh giá của thành viên. Những dữ liệu này để bạn tự theo dõi chính mình.']),
    ('Khi bạn đăng ký tham gia hoạt động Cộng đồng', [
        'Với hoạt động có nút đăng ký trên trang <a href="dong-hanh.html">Công việc</a>, web lưu họ tên, số điện thoại, số người đi cùng, ghi chú và thời điểm đăng ký, để tôi và hai trợ lý (Support1, Support2) liên hệ, sắp xếp chỗ.',
        'Địa chỉ IP được dùng tạm để giới hạn số lần gửi, chống gửi rác. Xin đừng ghi bệnh lý vào ô ghi chú. Khi hoạt động đã xong, bạn có thể nhắn để tôi xóa đăng ký của mình.']),
    ('Khi bạn đặt lịch hoặc đăng ký học', [
        'Trang <a href="dat-lich.html">Đặt lịch</a> lưu những gì bạn điền trong đơn: họ tên, số điện thoại, ngày giờ mong muốn, nhu cầu, tình trạng sức khỏe và các ô không bắt buộc nếu bạn có ghi. Tôi dùng để liên hệ, sắp lịch và chuẩn bị buổi chăm sóc. Chỉ tài khoản quản trị của tôi (Admin) xem được; hai trợ lý không xem được.',
        'Nếu bạn chọn "Nhớ thông tin cho lần sau", web tạo tài khoản bằng số điện thoại và lưu tên cùng tình trạng sức khỏe vào tài khoản đó để tự điền sẵn khi bạn đặt lịch lần sau. Bạn xóa được ngay ở trang Đặt lịch bằng nút "Xóa thông tin đã nhớ". Muốn xóa cả đơn đã gửi, bạn nhắn tôi.',
        'Khách khác chỉ thấy mỗi ngày còn mấy chỗ, không thấy ai đã đặt. Địa chỉ IP được dùng để giới hạn số lần gửi, chống gửi rác.',
        'Trang <a href="hv-dang-ky.html">Đăng ký học</a> lưu họ tên, số điện thoại, chương trình bạn chọn, lời nhắn và thời điểm gửi, để tôi và hai trợ lý (Support1, Support2) liên hệ lại. Bạn nhắn tôi thì đơn được xóa.',
        'Trang <a href="su-kien-le-tot-nghiep-2027.html">sự kiện</a> lưu họ tên, số điện thoại, đơn vị, tỉnh thành và địa chỉ (nếu có), bạn là học viên hay khách mời, hoạt động bạn tham gia, bạn có chung tay bữa tiệc hay không, số người, điều cần hỗ trợ, lời góp ý hoặc ghi chú (nếu có) và thời điểm gửi, để tôi và hai trợ lý (Support1, Support2) liên hệ, sắp chỗ. Ảnh bạn chọn cho thư mời chỉ được ghép trên máy của bạn, không gửi lên web; tên, đơn vị và tỉnh trên thư mời được nhớ trên máy của bạn để mở lại. Bạn nhắn tôi thì đơn được xóa.',
        'Tin nhắn qua Zalo và email đi theo chính sách của Zalo và Google. Tôi chỉ dùng những gì bạn gửi để trả lời, sắp lịch và chăm sóc, không dùng vào việc khác.']),
    (f'Khi bạn dùng trang {LT_TEN_TRANG}', [
        f'Khi bạn bấm giải mã ở trang {LT_TEN_TRANG}, họ tên, pháp danh, ngày sinh và giới tính được gửi về máy chủ của web để tính, rồi trả kết quả ngay. Khi bạn chưa bấm lưu, máy chủ không lưu những thông tin này. Địa chỉ IP được dùng tạm để giới hạn số lần tra liên tiếp. Những điều bạn đánh dấu ở phần câu hỏi ở lại trên máy của bạn, không gửi đi đâu.',
        'Nếu bạn đánh dấu đồng ý và bấm lưu, web lưu họ tên, pháp danh, ngày sinh, giới tính và số điện thoại vào tài khoản của bạn, để lần sau mở lại được bảng. Web không lưu kết quả tra cứu.',
        'Trang quản trị chỉ hiện những người đã chọn thêm ô "muốn được liên hệ tư vấn", và chỉ tài khoản Admin của tôi xem được. Bạn xóa được ngay bằng nút "Xóa thông tin đã lưu" trên trang.']),
    ('Thông tin sức khỏe', [
        'Thông tin về tình trạng sức khỏe là dữ liệu cá nhân nhạy cảm. Vì vậy web không có ô nào bắt buộc bạn khai bệnh lý.',
        'Khi bạn chủ động kể về sức khỏe trong lúc trao đổi hay khi đến chăm sóc trực tiếp, tôi chỉ dùng để chăm sóc bạn, giữ kín, không chia sẻ cho ai khi bạn chưa đồng ý, trừ khi pháp luật buộc phải cung cấp.',
        'Trong đơn đặt lịch có ô đồng ý riêng cho việc gửi thông tin sức khỏe, và một ô riêng nữa nếu bạn muốn web nhớ cho lần sau. Không chọn ô thứ hai, bạn vẫn đặt lịch bình thường.',
        'Nếu sau này có chương trình đồng hành cần phiếu khai báo sức khỏe, phiếu đó sẽ có ô đồng ý riêng, nói rõ ai được xem và khi nào tự xóa, và trang này sẽ được cập nhật trước.']),
    ('Ai được xem và nơi lưu dữ liệu', [
        ('ul', ['Tôi (tài khoản Admin) và hai trợ lý theo quyền được giao. Mỗi người có đăng nhập riêng; không ai dùng chung mật khẩu.',
                'Cloudflare: nơi đặt web và lưu dữ liệu máy chủ. Máy chủ của Cloudflare có thể đặt ngoài Việt Nam.',
                'Google Fonts: phông chữ của web tải từ máy chủ Google, nên Google nhận địa chỉ IP của bạn khi tải phông.',
                'Zalo, Gmail: chỉ khi bạn bấm nút mở Zalo hoặc email.']),
        'Ngoài những trường hợp trên, tôi không bán, không cho thuê, không trao dữ liệu của bạn cho ai.']),
    ('Quyền của bạn và cách thực hiện', [
        'Theo Luật Bảo vệ dữ liệu cá nhân, bạn có quyền được biết, xem, sửa, tải về, xóa dữ liệu, hạn chế xử lý và rút lại sự đồng ý. Cách làm:',
        ('ul', ['<b>Tải về:</b> trong <a href="pe/so-tay.html">Sổ tay thực hành</a>, dùng "Xuất toàn bộ (JSON)" hoặc "Xuất nhật ký (CSV)"; khi đã đăng nhập, dùng "Tải dữ liệu trên máy chủ".',
                '<b>Xóa:</b> "Xóa dữ liệu trên máy này", "Xóa dữ liệu trên máy chủ" hoặc "Xóa tài khoản" ngay trong Sổ tay. Xóa tài khoản là xóa luôn dữ liệu thực hành và thông tin sức khỏe đã lưu. Nếu bạn còn lịch hẹn sắp tới, web chỉ giữ tên, số điện thoại và ngày giờ của buổi hẹn đó.',
                '<b>Rút đồng ý:</b> xóa tài khoản, hoặc nhắn tôi.',
                '<b>Những việc khác</b> (xóa đăng ký hoạt động, hỏi tôi đang giữ gì về bạn, khiếu nại): nhắn Zalo 0915.472.315 hoặc email ducnghiemtri@gmail.com. Tôi sẽ trả lời sớm nhất có thể, trong thời hạn pháp luật quy định.']),
        'Tôi có thể hỏi thêm vài điều để chắc chắn đúng là bạn trước khi xóa hay gửi dữ liệu, nhưng sẽ không bao giờ hỏi mật khẩu của bạn.']),
    ('Cookie', [
        f'Web chỉ dùng hai cookie cần thiết: <code>pe_tk</code> giữ đăng nhập tài khoản của bạn (Thực hành, Đặt lịch và {LT_TEN_TRANG}), <code>qt</code> giữ đăng nhập của người quản trị. Không có cookie quảng cáo. Web dùng công cụ đo lượt xem của Cloudflare (Web Analytics) để biết trang nào được xem và mở nhanh hay chậm. Theo Cloudflare, công cụ này không thu thập hay sử dụng dữ liệu cá nhân của người xem.']),
    ('Người dưới 16 tuổi', [
        'Nếu bạn dưới 16 tuổi, xin có cha mẹ hoặc người giám hộ cùng đọc trang này và đồng ý trước khi tạo tài khoản hay gửi đăng ký.']),
    ('Bảo vệ dữ liệu và khi có sự cố', [
        'Web chạy qua kết nối mã hóa (HTTPS). Mật khẩu được băm nhiều vòng, cookie đăng nhập chỉ máy chủ đọc được, đăng nhập sai nhiều lần thì bị khóa tạm.',
        'Không có hệ thống nào an toàn tuyệt đối. Nếu xảy ra sự cố lộ dữ liệu, tôi sẽ khắc phục, báo cho người bị ảnh hưởng và báo cơ quan có thẩm quyền theo quy định.']),
    ('Căn cứ và thay đổi', [
        'Trang này được viết theo Luật Bảo vệ dữ liệu cá nhân năm 2025 và Nghị định 356/2025/NĐ-CP hướng dẫn luật này.',
        f'Khi web thu thêm hay thu khác đi, tôi sẽ sửa trang này trước và ghi ngày cập nhật. Cập nhật lần gần nhất: {QRT_CAP_NHAT}.']),
]

def _qrt_khoi(x):
    if isinstance(x, tuple) and x[0] == 'ul':
        return '<ul>' + ''.join(f'<li>{i}</li>' for i in x[1]) + '</ul>'
    return f'<p>{x}</p>'

quyen_rieng_tu = f'''
{chuong_dau('·', 'Dữ liệu của bạn', 'Quyền riêng tư', '', f'Cập nhật {QRT_CAP_NHAT}.')}
<section class="muc"><div class="khung tt-doc qrt">
  {luoi_hinh(QRT_TOM, 'lh--hai', 64)}
  <h2 class="lh-ten">Bấm vào điều bạn muốn biết</h2>
  {''.join(mo_them(f'{i}. {t}', ''.join(_qrt_khoi(x) for x in ds), f'qrt-{i}') for i, (t, ds) in enumerate(QRT_MUC, 1))}
  <p class="qrt-ghi hien-dan">Nội dung trên trang mang tính chia sẻ, không thay thế chẩn đoán và điều trị y khoa.</p>
</div></section>
'''
QRT_PAGES = [(QRT_TEN, 'Quyền riêng tư · Bảo vệ dữ liệu cá nhân · Đức Nghiêm Trí',
              'Web Đức Nghiêm Trí thu dữ liệu gì, để làm gì, ai được xem, lưu ở đâu, và cách bạn tự tải về hay xóa dữ liệu của mình theo Luật Bảo vệ dữ liệu cá nhân 2025.',
              quyen_rieng_tu, '')]
DUONG[QRT_TEN] = 'quyen-rieng-tu/'
TEN_DUONG['quyen-rieng-tu/'] = 'Quyền riêng tư'


# ===== THƯ VIỆN CHUNG (Thầy chọn "Giữ 4 menu, đổi ruột", 17/12/2026) =====
# Một nơi gom mọi bài đọc đã xong: 5 Góc + Tỉnh thức là gì + Năm nhóm suy ngẫm. Chỉ dẫn link, bài giữ nguyên địa chỉ.
# Danh sách bài chỉ hiện khi tìm hoặc chọn một góc, để trang ngắn (trước dài 28 màn hình điện thoại).
def _tv_anh(k):
    return f"{GOC_BAI[k][0]['anh']}-720"


TV_KE = [('goc-hieu-minh.html', _tv_anh('goc-hieu-minh'), '', 'Hiểu mình', f"Cơ thể, tâm trí, cảm xúc, thói quen · {len(GOC_BAI['goc-hieu-minh'])} bài"),
         ('goc-duong-sinh.html', _tv_anh('goc-duong-sinh'), '', 'Dưỡng sinh', f"Vận động, hơi thở, Yoga trị liệu · {len(GOC_BAI['goc-duong-sinh'])} bài"),
         ('goc-yhct.html', _tv_anh('goc-yhct'), '', 'Y học cổ truyền', f"Âm dương, ngũ hành, tạng phủ · {len(GOC_BAI['goc-yhct'])} bài"),
         ('goc-thien-tap.html', _tv_anh('goc-thien-tap'), '', 'Thiền tập', f"Bài thiền, hơi thở, chánh niệm · {len(GOC_BAI['goc-thien-tap'])} bài"),
         ('kg-tinh-thuc-la-gi.html', 'cong-kg/mt-tinh-tam', '', 'Tỉnh thức là gì?', '7 bài nền tảng cho người mới'),
         ('nnsn.html', 'cong-kg/mt-biet-on', '', 'Suy ngẫm Minh Tâm', f'Đạo sống, thiền, văn hóa phương Đông · {len(NNSN_BAI)} bài'),
         ('goc-doc.html', _tv_anh('goc-doc'), '', 'Đọc và suy ngẫm', f"Câu chuyện, ghi chép · {len(GOC_BAI['goc-doc'])} bài")]

thu_vien = f'''
<section class="muc cong-trang tv-chung"><div class="khung">
  <h1 class="cong-trang__nhan hien-dan">Thư viện</h1>
  <p class="cong-trang__mo hien-dan">Đọc chậm, hiểu mình, rồi thực hành. Mỗi bài ngắn, có một việc nhỏ cho hôm nay.</p>
  {cong_vao([(f'../{h}', a, ic, t, m) for h, a, ic, t, m in TV_KE], goc='../')}
</div></section>
<section class="muc" style="padding-top:0"><div class="khung" data-thu-vien data-tv-gon>
  <div class="tv-loc hien-dan">
    <label class="tv-tim"><span class="an-chu">Tìm bài đọc</span><input type="search" placeholder="Tìm bài: mất ngủ, vai gáy, cảm xúc…" data-tv-tim></label>
    <div class="tv-chip" role="group" aria-label="Lọc theo góc">{''.join(f'<button type="button" aria-pressed="false" data-tv-goc="{k}">{t}</button>' for k, t, _ in GOC_TV[:5])}</div>
  </div>
  <div class="tv-ds">{''.join(f'<a class="tv-bai" href="../{h}" data-goc="{g}" hidden><small>{TEN_GOC[g]} · {l}</small><b>{t}</b><span>{m}</span></a>' for t, g, l, h, m in BAI_TV)}</div>
  <p class="mo" data-tv-trong hidden style="text-align:center">Chưa tìm thấy bài. Bạn thử một từ khác.</p>
</div></section>
'''


# ===== TÌM BÀI THỰC HÀNH ĐÃ DUYỆT (Thầy 17/12/2026, bảng P0) =====
# Ô tìm /thuc-hanh/tim/ đối chiếu không dấu trên tên, nhãn (tags) và từ khóa (keywords) của bài đã duyệt.
# Chip gợi ý chỉ hiện khi có ít nhất 1 bài đã duyệt khớp, để không bao giờ dẫn tới kết quả trống.
def _bo_dau(x):
    import unicodedata
    x = unicodedata.normalize('NFD', str(x)).replace('đ', 'd').replace('Đ', 'D')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', ''.join(c for c in x if unicodedata.category(c) != 'Mn').lower())).strip()


PL_BAI_DUYET = [{'id': b['id'], 'ten': b['title'], 'phu': b.get('summary') or b.get('subtitle', ''), 'url': f"/{PE_GOC}{b['slug']}/",
                 'phut': b.get('duration_min'), 'lv': PE_LINH_VUC.get(b.get('domain'), ('', ''))[1],
                 'tu': _bo_dau(' '.join([b['title']] + list(b.get('tags') or []) + list(b.get('keywords') or []) + [PE_NHU_CAU[n] for n in b.get('needs') or []]))}
                for b in PE_HIEN if b['review_status'] == 'da_duyet']


def _pl_khop(q, x):
    q = _bo_dau(q)
    if not q:
        return False
    van = f" {x['tu']} "
    return all(f' {w} ' in van for w in q.split()) or any(f' {k} ' in f' {q} ' and f' {v} ' in van for k, v in PL_DONG_NGHIA.items())


def pl_chips_duyet(html):
    def thay(m):
        goc, ds = m.group(1), [t for t in m.group(2).split('|') if any(_pl_khop(t, x) for x in PL_BAI_DUYET)]
        return f'<div class="pl-chips"><span class="pl-goi-y">Gợi ý:</span>{"".join(pl_chip(t, goc) for t in ds)}</div>' if ds else ''
    html = re.sub(r'<!--PL_CHIPS:([^:]*):([^>]*)-->', thay, html)
    return html.replace('"__PL_BAI__"', json.dumps(PL_BAI_DUYET, ensure_ascii=False))


pl_tim, pl_tam = pl_chips_duyet(pl_tim), pl_chips_duyet(pl_tam)

PAGES = [
    (CC_TEN, CC_TIEU_DE, CC_MO_TA, cau_chuyen, ''),
    (HT_TEN, 'Hơi thở tỉnh thức · Thở chánh niệm 1 phút · Đức Nghiêm Trí', 'Hơi thở tỉnh thức: ba bước Nhận biết, Quan sát, Hiện diện, bài thực hành 1–3 phút, lưu ý an toàn và cùng thở 1 phút.', hoi_tho_trang, ''),
    (YN_TEN, 'Giải mã hoa hướng dương · Đức Nghiêm Trí', 'Vì sao Đức Nghiêm Trí chọn hoa hướng dương vàng: hướng về ánh sáng, vươn lên từ sự sống, lan tỏa điều lành. Ba tầng ý nghĩa và lời nhắc mỗi ngày.', y_nghia_logo, ''),
    (DH_TEN, DH_TIEU_DE + ' · Đức Nghiêm Trí', 'Đồng hồ sinh học tạng phủ theo Tý Ngọ lưu chú của Y học cổ truyền: 12 khung giờ, vì sao giấc ngủ ban đêm quan trọng, sáu nguyên tắc dưỡng sinh và lịch sinh hoạt một ngày.', dong_ho_trang, '../'),
    (BDN_TEN, 'Bản đồ năng lượng nhân sinh · Công trình nghiên cứu · Đức Nghiêm Trí', 'Bản đồ năng lượng nhân sinh của Nguyễn Quý Nhơn: kết hợp Số học, Ngũ hành, luân xa và tạng phủ YHCT để hiểu mình và biết chăm sóc. Không phải công cụ định mệnh, không thay thế y khoa.', ban_do_nlns, ''),
    (GM_TEN, 'Ý nghĩa pháp danh Đức Nghiêm Trí · Đức – Nghiêm – Trí', 'Ý nghĩa pháp danh Đức Nghiêm Trí: lấy Đức làm nền, lấy Nghiêm làm phương thức, lấy Trí làm ánh sáng soi đường. Cách diễn giải giá trị theo định hướng thương hiệu.', giai_ma, ''),
    ('index.html', 'Nguyễn Quý Nhơn (Thầy Nhơn) · Y học cổ truyền, Yoga trị liệu Quảng Ngãi', 'Nguyễn Quý Nhơn (Thầy Nhơn, Đức Nghiêm Trí): hơn 7 năm thực hành Y học cổ truyền, Yoga trị liệu và chăm sóc sức khỏe tự nhiên tại Quảng Ngãi. Hiểu mình · Biết chăm sóc · Sống tỉnh thức.', home, ''),
    ('hv-tam.html', 'Thư mục tạm · Học viện · Đức Nghiêm Trí', 'Các chương trình khác của Học viện đang chờ xem xét.', hv_tam, ''),
    ('pl-tam.html', 'Thư mục tạm · Thực hành · Đức Nghiêm Trí', 'Các mục khác của Thực hành đang chờ xem xét.', pl_tam, ''),
    ('cd-tam.html', 'Thư mục tạm · Cộng đồng · Đức Nghiêm Trí', 'Thông báo và hoạt động sắp diễn ra của Cộng đồng.', cd_tam, ''),
    ('hanh-trinh-tt.html', 'Hành trình tỉnh thức · Không gian · Đức Nghiêm Trí', 'Hành trình tỉnh thức: tỉnh thức là gì, triết lý Sức khỏe Tỉnh thức Việt, hơi thở, tám nhánh Yoga, Đèn Minh Tâm, chiêm nghiệm cuộc sống và biểu tượng.', hanh_trinh_tt, ''),
    ('bieu-tuong.html', 'Ý nghĩa biểu tượng và tinh thần thương hiệu Đức Nghiêm Trí', 'Ý nghĩa biểu tượng Đức Nghiêm Trí: cây tre, hoa sen, logo, vòng tròn hơi thở, ánh sáng, màu sắc và pháp danh. Triết lý nhận diện, giá trị cốt lõi, con đường thực hành.', bieu_tuong, ''),
    ('thong-diep.html', 'Chiêm nghiệm cuộc sống · Hành trình tỉnh thức · Đức Nghiêm Trí', 'Chiêm nghiệm cuộc sống: những góc nhìn giúp quan sát cuộc sống và nhận ra cách mình đang sống. Các chủ đề đang biên soạn.', thong_diep, ''),
    ('ve-nha.html', 'Về nhà – Hiểu mình · Đức Nghiêm Trí', 'Về nhà – Hiểu mình: nhận biết thân thể, hơi thở, tâm, cảm xúc, thói quen và tự soi chiếu. Năm câu tự soi và một phút tĩnh tâm.', ve_nha, ''),
] + KG_TRANG_MOI + NNSN_TRANG + [
    ('tinh-thuc.html', 'Không gian · Hiểu mình · Đức Nghiêm Trí', 'Không gian: hiểu mình, nhận biết thân, tâm và cảm xúc đang có mặt. Hai cánh cổng Hành trình tỉnh thức và Về nhà – Hiểu mình.', tinh_thuc, ''),
    ('kg-tam.html', 'Thư mục tạm · Không gian · Đức Nghiêm Trí', 'Các mục khác của Không gian đang chờ xem xét.', kg_tam, ''),
    ('tinh-thuc/triet-ly.html', 'Triết lý Sức khỏe Tỉnh thức Việt · Đức Nghiêm Trí', 'Ba lời nhắc Hiểu mình, Biết chăm sóc, Sống tỉnh thức và bốn trụ cột: tâm tỉnh thức, vận động dưỡng sinh, ăn uống cân bằng, chăm sóc Y học cổ truyền.', triet_ly, '../'),
    ('tinh-thuc/den-minh-tam.html', 'Đèn Minh Tâm · Thiền và đời sống · Đức Nghiêm Trí', 'Góc suy ngẫm về văn hóa phương Đông, thiền và hơi thở trong đời sống, nhân sinh. Góc nhìn văn hóa · tâm linh, không phải kết luận khoa học.', den_minh_tam_trang, '../'),
    ('tinh-thuc/mot-ngay.html', 'Một ngày tỉnh thức · Tự chăm sóc tại nhà · Đức Nghiêm Trí', 'Những việc nhỏ buổi sáng, trưa, tối để chủ động chăm sóc sức khỏe tại nhà: hơi thở, vận động nhẹ, ăn chậm, nghỉ ngơi.', mot_ngay, '../'),
    ('tinh-thuc/thu-vien.html', 'Thư viện tỉnh thức · Sức khỏe tự nhiên · Đức Nghiêm Trí', 'Bài viết, bài thiền, sách và tài liệu về sức khỏe tự nhiên, Yoga trị liệu, dưỡng sinh, Y học cổ truyền, thiền và hơi thở. Học dần, đọc lâu.', thu_vien, '../'),
    ('tinh-thuc/loi-cam-ket.html', 'Lời cam kết của Quý Nhơn · Đức Nghiêm Trí', 'Năm nguyên tắc: trung thực, tôn trọng khoa học và y đạo, không tạo lệ thuộc, không thay thế y khoa, lấy con người làm gốc.', loi_cam_ket, '../'),
    ('phap-lanh.html', 'Hành trình tự chăm sóc · Thực hành Dưỡng sinh Toàn diện · Đức Nghiêm Trí', 'Mỗi ngày một việc nhỏ, vừa sức và an toàn: chọn điều bạn cần, thực hành theo năm lĩnh vực Dưỡng Thân, Dưỡng Khí, Dưỡng Thực, Dưỡng Tâm – Trí, Dưỡng Nếp sống. Miễn phí, không cần đăng nhập.', phap_lanh, ''),
    ('phap-lanh/dong-hanh.html', 'Hình thức đồng hành · Hành trình tự chăm sóc · Đức Nghiêm Trí', 'Tự thực hành miễn phí, hoặc hướng dẫn 1:1 theo thể trạng. Kiến thức nền tảng luôn mở cho mọi người.', ht_dong_hanh, '../'),
    ('pl-phap.html', 'Pháp lành · Chín nhóm thực hành · Đức Nghiêm Trí', 'Pháp lành: chín nhóm thực hành nhỏ để chăm sóc thân, nuôi dưỡng tâm và phát triển trí tuệ mỗi ngày.', pl_phap, ''),
    ('phap-lanh/tim.html', 'Hôm nay bạn cần gì? · Thực hành · Đức Nghiêm Trí', 'Tìm thực hành theo 7 nhu cầu: chăm sóc cơ thể, giảm căng thẳng, ngủ nghỉ, vận động, ăn uống, hơi thở, lối sống lành mạnh. Không phải công cụ chẩn đoán.', pl_tim, '../'),
    ('phap-lanh/an-toan.html', 'An toàn thực hành · Thực hành · Đức Nghiêm Trí', 'Hiểu giới hạn của bản thân, thực hành vừa sức, biết khi nào cần dừng lại và khi nào cần gọi 115 hoặc đi khám. Không thay thế chẩn đoán và điều trị y khoa.', pl_an_toan, '../'),
    ('phap-lanh/phap.html', 'Pháp Lành · Đức Nghiêm Trí', 'Một pháp trong 108 Pháp Lành.', pl_phap_khuon, '../'),
    ('phap-lanh/lo-trinh.html', 'Bản đồ thực hành · Thực hành · Đức Nghiêm Trí', 'Bản đồ thực hành: bắt đầu từ đâu, lựa chọn thế nào, thực hành an toàn, duy trì mỗi ngày và nhìn lại hành trình chăm sóc chính mình.', pl_lo_trinh, '../'),
] + HDD_PAGES + [(f'phap-lanh/loi-{x[0]}.html', f'{x[1]} · Pháp Lành · Đức Nghiêm Trí', f'Lối chăm sóc {x[1].lower()}: {x[2]}', pl_trang_loi(i), '../') for i, x in enumerate(PL_LOI)
] + [(f'phap-lanh/nhom-{x[0]}.html', f'{x[1]} · 108 Pháp Lành · Đức Nghiêm Trí', f'{x[1]} trong 108 Pháp Lành: {x[2]}', pl_trang_nhom(i), '../') for i, x in enumerate(PL_NHOM)
] + [
    ('y-dao.html', 'Sức khỏe · Thư viện, Nhân Y Đạo, chăm sóc trực tiếp và đặt lịch · Đức Nghiêm Trí', 'Sức khỏe: thư viện bài đọc, triết lý Nhân Y Đạo, chăm sóc trực tiếp bằng xoa bóp bấm huyệt và Yoga trị liệu, đặt lịch qua Zalo.', y_dao, ''),
    ('sk-cham-soc.html', 'Chăm sóc · Đả thông kinh lạc, xoa bóp bấm huyệt · Đức Nghiêm Trí', 'Chăm sóc trực tiếp tại Quảng Ngãi: đả thông kinh lạc, xoa bóp bấm huyệt theo Y học cổ truyền.', sk_cham_soc, ''),
    ('sk-duong-sinh.html', 'Dưỡng sinh · Đường mía, Hà thủ ô, Siro Atiso đỏ · Đức Nghiêm Trí', 'Dưỡng sinh: đường mía thảo dược, Hà thủ ô, Siro Atiso đỏ dưỡng sinh Nhà Trúc.', sk_duong_sinh, ''),
    ('sk-san-pham.html', 'Sản phẩm dưỡng sinh · Rượu xoa bóp, Đường mía, Siro Atiso đỏ · Đức Nghiêm Trí', 'Rượu xoa bóp Cốt Lạc, Đường mía thảo dược dưỡng sinh và Siro Atiso đỏ dưỡng sinh Nhà Trúc.', sk_san_pham, ''),
    ('sk-thu-vien.html', 'Thư viện bài thuốc · Đức Nghiêm Trí', 'Thư viện bài thuốc Y học cổ truyền để tham khảo.', sk_thu_vien, ''),
    ('sk-thai-doc.html', 'Thải độc · Thanh lọc cơ thể · Đức Nghiêm Trí', 'Hai gói thanh lọc: Thanh lọc toàn diện 7–30 ngày (chuyên sâu) và Thanh lọc Gan – Đường ruột 1–14 ngày (linh hoạt, không cần nghỉ làm).', sk_thai_doc, ''),
    ('nyd-gt.html', 'Nhân Y Đạo · Y thuật, y đức và tu dưỡng · Đức Nghiêm Trí', 'Nhân Y Đạo: lấy nhân làm gốc, lấy y làm phương tiện, lấy đạo làm đường hành. Tri thức Y học cổ truyền, thực hành chăm sóc an toàn, y đức và tu dưỡng.', nyd_gt, ''),
    ('nyd-tam.html', 'Thư mục tạm · Sức khỏe · Đức Nghiêm Trí', 'Các mục khác của Chăm sóc đang chờ xem xét.', nyd_tam, ''),
] + [(h, f'{t} · Nhân Y Đạo · Đức Nghiêm Trí', f'{t}: {p.lower()}. Chuyên mục Nhân Y Đạo của Nguyễn Quý Nhơn (Đức Nghiêm Trí).', nyd_trang_con(i), '../')
     for i, (s, t, p, h, _) in enumerate(NYD_CM)] + [
    ('thuc-hanh.html', 'Học viện Sức khỏe Tỉnh thức · Đào tạo Yoga trị liệu, xoa bóp ấn huyệt · Đức Nghiêm Trí', 'Chương trình giáo dục sức khỏe của Đức Nghiêm Trí: đào tạo huấn luyện viên Yoga trị liệu, kỹ thuật viên xoa bóp ấn huyệt, workshop, đạo tràng và học trực tuyến cùng Quý Nhơn.', thuc_hanh, ''),
    ('hv-online.html', 'Khóa học online · Học viện Sức khỏe Tỉnh thức · Đức Nghiêm Trí', 'Lớp học trực tuyến của Học viện Sức khỏe Tỉnh thức: bài học theo lộ trình, hỏi đáp, tài liệu đồng hành.', hv_online, ''),
    ('hv-sach.html', 'Sách và tài liệu · Học viện · Đức Nghiêm Trí', 'Sách Âm dương Yoga trị liệu ứng dụng, giáo trình và tài liệu đồng hành cùng người học.', hv_sach, ''),
    ('hv-dang-ky.html', 'Đăng ký học · Học viện Sức khỏe Tỉnh thức · Đức Nghiêm Trí', 'Đăng ký chương trình học của Học viện Sức khỏe Tỉnh thức.', hv_dang_ky, ''),
    (XB_TEN, 'Chiêu sinh lớp Xoa bóp bấm huyệt, Massage trị liệu theo Y học cổ truyền tại Quảng Ngãi · Học viện Sức khỏe Tỉnh thức', 'Lớp đào tạo thực hành Chăm sóc sức khỏe theo Y học cổ truyền tại 5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi: xoa bóp, bấm huyệt, massage, dưỡng sinh. Học 1–3 tháng, lịch linh hoạt, kèm cặp trực tiếp bởi Y sĩ YHCT Nguyễn Quý Nhơn. Đăng ký 0915 472 315.', xoa_bop, ''),
    (YT_TEN, 'Huấn luyện viên Yoga trị liệu 100H · Tích hợp Y học cổ truyền và Y học tự nhiên · Học viện Sức khỏe Tỉnh thức', 'Chương trình đào tạo Huấn luyện viên Yoga trị liệu 100 giờ dành cho người đã tốt nghiệp HLV Yoga 200H: Yoga trị liệu, Y học cổ truyền ứng dụng, Naturopathy, giải phẫu chức năng. Khóa K1 khai giảng 16/07/2026 tại Đà Nẵng.', yoga_tri_lieu, ''),
    ('cham-soc.html', 'Chăm sóc sức khỏe · Xoa bóp bấm huyệt, Yoga trị liệu tại Quảng Ngãi · Đức Nghiêm Trí', 'Dịch vụ chăm sóc trực tiếp tại Quảng Ngãi: xoa bóp bấm huyệt, đả thông kinh lạc, ngâm chân, xông hơi, Yoga trị liệu, hướng dẫn lối sống. Phương pháp và nền tảng chuyên môn của Nguyễn Quý Nhơn.', cham_soc, ''),
    ('chung-nhan.html', 'Bằng cấp và chứng nhận của Nguyễn Quý Nhơn · Y sỹ Y học cổ truyền · Đức Nghiêm Trí', 'Giấy phép hành nghề Y học cổ truyền số 802/QNG-GPHN, chứng chỉ Tác động cột sống, chứng nhận Yoga, Naturopathy, Kinesiology, Ayurveda và bằng kỹ sư của Nguyễn Quý Nhơn (Đức Nghiêm Trí).', chung_nhan, ''),
    ('dat-lich.html', 'Đặt lịch xoa bóp bấm huyệt, Yoga trị liệu Quảng Ngãi · Đức Nghiêm Trí', 'Đặt lịch chăm sóc sức khỏe tại 5/5/3 Lê Lợi, Quảng Ngãi: ba bước ngắn, xem ngày còn chỗ, Thầy Nhơn nhắn lại xác nhận.', dat_lich, ''),
    ('tim-kiem.html', 'Tìm kiếm · Đức Nghiêm Trí', 'Tìm bài viết, thực hành, chương trình và hoạt động trên web Đức Nghiêm Trí.', tim_kiem, ''),
    ('dong-hanh.html', 'Cộng đồng · Hoạt động của Học viện Sức khỏe Tỉnh thức · Đức Nghiêm Trí', 'Thông báo, hoạt động sắp diễn ra và nhật ký học tập, giao lưu, tu tập, ngoại khóa, thiện nguyện, hành pháp của Quý Nhơn và học viên.', dong_hanh, ''),
    ('cd-nhat-ky.html', 'Nhật ký đồng hành · Đức Nghiêm Trí', 'Nhật ký học tập, tu tập, thiện nguyện và phụng sự Tam Bảo của Quý Nhơn và học viên.', cd_nhat_ky, ''),
    ('cong-dong/bai.html', 'Nhật ký đồng hành · Đức Nghiêm Trí', 'Hoạt động của Nguyễn Quý Nhơn và học viên.', cd_bai, '../'),
    ('quan-tri.html', 'Quản trị · Đức Nghiêm Trí', 'Trang quản trị chung của web: Cộng đồng, Pháp Lành.', quan_tri, ''),
    ('dang-ky.html', 'Đăng ký thành viên · Học viện Sức khỏe Tỉnh thức · Đức Nghiêm Trí', 'Đăng ký thành viên Học viện Sức khỏe Tỉnh thức của Nguyễn Quý Nhơn (Đức Nghiêm Trí): cùng học Yoga trị liệu, dưỡng sinh, thiền và hơi thở, tự chăm sóc sức khỏe tại nhà.', dang_ky, ''),
    ('bai-viet/tho-4-6.html', 'Thở 4–6: một phút trở về · Đức Nghiêm Trí', 'Cách thở 4–6 đơn giản giúp thân và tâm dịu lại trong một phút.', bai_mau, '../'),
] + LN_PAGES + AS_PAGES + GOC_PAGES + PE_PAGES + QRT_PAGES
PAGES = [(t, TIEU_DE_V2.get(t, td), mt, than, goc) for t, td, mt, than, goc in PAGES if t not in BO_TRANG_V2]  # Cấu trúc V2
# ===== LỆNH TINH GIẢN 13/12/2026 (Thầy duyệt GĐ C) =====
# 108 Huyệt lành và 84 Asana: ẩn chờ rà soát (noindex, không vào sitemap và tìm kiếm, bỏ lối vào ở trang Thực hành).
# Trang và dữ liệu vẫn giữ nguyên địa chỉ; bài nào được duyệt sẽ vào Thư viện thực hành theo 5 lĩnh vực.
TG_AN = {t for t, *_ in PAGES if t.startswith(('phap-lanh/108-huyet', 'phap-lanh/84-asana'))}
CHO_HOAN_THIEN |= TG_AN
KHONG_CHI_MUC |= TG_AN

def file_ra(d):
    """Địa chỉ mới → file trong site/: '' → index.html, 'x/' → x/index.html, 'cong-dong/bai' → cong-dong/bai.html."""
    if d == '':
        return SITE / 'index.html'
    if d.endswith('/'):
        return SITE / d / 'index.html'
    return SITE / (d + '.html')


# ===== ĐỊA CHỈ THỰC HÀNH: /phap-lanh/ → /thuc-hanh/ (Thầy duyệt 12/12/2026, đặc tả Thực hành) =====
# Khóa trang (tên file cũ) giữ nguyên; chỉ đổi địa chỉ xuất bản. Địa chỉ cũ chuyển 301 (từng trang + quy tắc chung /phap-lanh/*).
# /api/phap-lanh/ (máy chủ) giữ nguyên. /thuc-hanh trước đây chuyển sang /hoc-vien/: nay là trang Thực hành.
TH_DOI = [('phap-lanh/phap-lanh-tu-tap/', 'thuc-hanh/108-phap-lanh/'), ('phap-lanh/108-loi-nguyen/', 'thuc-hanh/108-nguyen-lanh/'),
          ('phap-lanh/108-huyet-dai-dao/', 'thuc-hanh/108-huyet-lanh/'), ('phap-lanh/moi-ngay/', 'thuc-hanh/mot-ngay-tinh-thuc/'),
          ('phap-lanh/lo-trinh/', 'thuc-hanh/ban-do-thuc-hanh/'), ('phap-lanh/', 'thuc-hanh/')]


def doi_th(u):
    for a, b in TH_DOI:
        if u == a[:-1]:
            return b[:-1]
        if u.startswith(a):
            return b + u[len(a):]
    return u


_TH_CU = {}
for _k, _v in list(DUONG.items()):
    if doi_th(_v) != _v:
        _TH_CU[_v] = doi_th(_v)
        DUONG[_k] = doi_th(_v)
for _k, _v in list(CHUYEN_THEM.items()):
    CHUYEN_THEM[_k] = doi_th(_v)
for _cu, _moi in _TH_CU.items():
    CHUYEN_THEM.setdefault(_cu, _moi)
for _dd in (TEN_DUONG, CHA_RIENG):
    for _k in [k for k in _dd if doi_th(k) != k]:
        _dd[doi_th(_k)] = _dd.pop(_k)
for _k in list(CHA_RIENG):
    CHA_RIENG[_k] = doi_th(CHA_RIENG[_k])
_TH_RE = re.compile(r'(?<![\w/.-])/phap-lanh(/[^"\'\s<>)`]*)?(?=["\'\s<>)`]|$)')


def th_html(h):
    """Đổi mọi địa chỉ tuyệt đối /phap-lanh/… còn sót trong trang (liên kết viết sẵn, JSON nhúng) sang /thuc-hanh/…"""
    h = re.sub(re.escape(WEB) + r'/phap-lanh(/[^"\'\s<>)`]*)?', lambda m: WEB + '/' + doi_th('phap-lanh' + (m.group(1) or '/')), h)
    return _TH_RE.sub(lambda m: '/' + doi_th('phap-lanh' + (m.group(1) or '/')), h)


# ================= WEB CÁ NHÂN NGUYỄN QUÝ NHƠN (Thầy duyệt sơ đồ 21/12/2026) =================
# nguyenquynhon.com = ngôi nhà của một con người: những gì Thầy đã làm và đang làm, một mình.
# Phần thuộc web thương hiệu Sức khỏe Tỉnh thức Việt (triết lý, thư viện, Học viện, thành viên, Đèn Minh Tâm, 108 Nguyện lành…)
# TẠM ẨN: gỡ khỏi menu, trang chủ, chân trang, tìm kiếm, sitemap; noindex; link cũ vẫn mở được. Không xóa trang nào.
# Khi web Sức khỏe Tỉnh thức Việt chạy: chuyển 301 từng trang ẩn sang địa chỉ bên đó.
# Sơ đồ: https://claude.ai/artifact/GA7R2x5jhXDh13tfbRYPmW
CN_BAI = ['pe/tho-bung-cham-deu.html', 'pe/dau-vai-gay-gian-co-nhe.html', 'pe/danh-thuc-khop-cot-song.html',
          'pe/dieu-hoa-cang-thang-3-phut.html', 'pe/ha-nhip-truoc-khi-ngu.html']
CN_GIU = {'index.html', 'bat-dau.html', 'nen-tang.html', 'nyd-gt.html', CC_TEN, 'chung-nhan.html', GM_TEN, 'cham-soc.html', 'dat-lich.html', 'phap-lanh.html', 'phap-lanh/an-toan.html',
          'sk-san-pham.html', 'dong-hanh.html', 'cd-nhat-ky.html', 'cong-dong/bai.html', YT_TEN, XB_TEN, 'hv-dang-ky.html',
          'quyen-rieng-tu.html', 'tim-kiem.html', 'pe/so-tay.html'} | set(CN_BAI)
# Địa chỉ mới cho trang giữ lại (địa chỉ cũ tự chuyển 301)
CN_DUONG = {CC_TEN: 've-toi/', 'chung-nhan.html': 've-toi/chung-nhan/', GM_TEN: 've-toi/phap-danh/',
            'cham-soc.html': 'cham-soc/', 'sk-cham-soc.html': 'cham-soc/',
            'sk-san-pham.html': 'san-pham/', 'sk-duong-sinh.html': 'san-pham/', 'hv-sach.html': 'san-pham/',
            'dong-hanh.html': 'cong-viec/', 'cd-nhat-ky.html': 'cong-viec/nhat-ky/',
            YT_TEN: 'cong-viec/yoga-tri-lieu-100h/', XB_TEN: 'cong-viec/xoa-bop-bam-huyet/', 'hv-dang-ky.html': 'cong-viec/dang-ky-hoc/'}
CN_GOP = {'sk-duong-sinh.html', 'hv-sach.html'}  # gộp vào trang Sản phẩm & Sách: không xuất file riêng nữa
_cn_cu_moi = {}
for _k, _moi in CN_DUONG.items():
    _cu = DUONG.get(_k)
    if _cu and _cu != _moi:
        _cn_cu_moi[_cu] = _moi
    DUONG[_k] = _moi
_cn_cu_moi['hoc-vien/sach-va-tai-lieu/'] = 'san-pham/#sach'
for _cu, _moi in _cn_cu_moi.items():
    CHUYEN_THEM[_cu] = _moi
for _k, _v in list(CHUYEN_THEM.items()):
    if _v in _cn_cu_moi:
        CHUYEN_THEM[_k] = _cn_cu_moi[_v]
TEN_DUONG.update({'ve-toi/': 'Về Thầy Nhơn', 've-toi/chung-nhan/': 'Chứng nhận', 've-toi/phap-danh/': 'Pháp danh',
                  'cham-soc/': 'Chăm sóc', 'san-pham/': 'Sản phẩm & Sách', 'cong-viec/': 'Công việc', 'cong-viec/nhat-ky/': 'Nhật ký đồng hành',
                  'cong-viec/yoga-tri-lieu-100h/': 'Học Yoga trị liệu', 'cong-viec/xoa-bop-bam-huyet/': 'Học xoa bóp',
                  'cong-viec/dang-ky-hoc/': 'Đăng ký học', 'cong-dong/': 'Nhật ký đồng hành', 'thuc-hanh/': 'Thực hành', 'dat-lich/': 'Đặt lịch gặp'})
DUONG['bat-dau.html'] = 'thuc-hanh/bat-dau/'
DUONG['nen-tang.html'] = 'nen-tang-chuyen-mon/'
TEN_DUONG['nen-tang-chuyen-mon/'] = 'Nền tảng chuyên môn'
CHA_RIENG['nen-tang-chuyen-mon/'] = ''
# Gốc và bảy nhánh của Nền tảng chuyên môn: mỗi mục một trang /nen-tang-chuyen-mon/<slug>/ (nội dung ở NT_NHANH)
NT_TRANG = [('y-hoc-co-truyen', 'Y học cổ truyền'), ('yoga-ayurveda', 'Yoga trị liệu & Ayurveda'), ('dong-ung-dien-chan', 'Đồng ứng & Diện chẩn'), ('khi-cong', 'Khí công dưỡng sinh'),
            ('thien-hoi-tho', 'Thiền & Hơi thở'), ('kinesiology', 'Kinesiology'), ('y-hoc-tu-nhien', 'Y học tự nhiên'), ('nang-luong-tam-linh', 'Năng lượng & Tâm linh')]
for _k, _v in NT_TRANG:
    DUONG[f'nt-{_k}.html'], TEN_DUONG[f'nen-tang-chuyen-mon/{_k}/'] = f'nen-tang-chuyen-mon/{_k}/', _v
    CHA_RIENG[f'nen-tang-chuyen-mon/{_k}/'] = 'nen-tang-chuyen-mon/'
    CN_GIU.add(f'nt-{_k}.html')
# Mười phần của tranh Triết lý Nhân Y Đạo: mỗi phần một trang /nhan-y-dao/triet-ly-nhan-y-dao/<slug>/ (nội dung ở NYT_PHAN)
NYT_TRANG = [('nhan', 'Nhân'), ('y', 'Y'), ('dao', 'Đạo'), ('y-duc', 'Y đức'), ('phung-su', 'Phụng sự'), ('duong-sinh', 'Dưỡng sinh'), ('tri-tue', 'Trí tuệ'),
            ('ban-than', 'Với bản thân'), ('nghe-nghiep', 'Với nghề nghiệp'), ('cong-dong', 'Với cộng đồng')]
for _k, _v in NYT_TRANG:
    DUONG[f'tl-{_k}.html'], TEN_DUONG[f'nhan-y-dao/triet-ly-nhan-y-dao/{_k}/'] = f'nhan-y-dao/triet-ly-nhan-y-dao/{_k}/', _v
    CHA_RIENG[f'nhan-y-dao/triet-ly-nhan-y-dao/{_k}/'] = 'nhan-y-dao/triet-ly-nhan-y-dao/'
    CN_GIU.add(f'tl-{_k}.html')
# Chăm sóc & Dưỡng sinh: trang tổng + tám trang chi tiết /cham-soc-duong-sinh/<slug>/ (nội dung ở CD_PHAN, cùng thứ tự)
CD_TRANG = [('cham-soc-toan-than', 'Chăm sóc toàn thân'), ('cham-soc-mot-vung', 'Chăm sóc một vùng'), ('ngam-chan', 'Ngâm chân'), ('xong-hoi', 'Xông hơi'),
            ('ruou-xoa-bop', 'Rượu xoa bóp'), ('duong-mia-thao-duoc', 'Đường mía thảo dược'), ('siro-atiso-do', 'Siro Atiso đỏ'), ('sach-duong-sinh', 'Sách dưỡng sinh')]
DUONG['cham-soc-duong-sinh.html'], TEN_DUONG['cham-soc-duong-sinh/'] = 'cham-soc-duong-sinh/', 'Chăm sóc & Dưỡng sinh'
CN_GIU.add('cham-soc-duong-sinh.html')
CHA_RIENG['cham-soc-duong-sinh/'] = ''
for _k, _v in CD_TRANG:
    DUONG[f'cd-{_k}.html'], TEN_DUONG[f'cham-soc-duong-sinh/{_k}/'] = f'cham-soc-duong-sinh/{_k}/', _v
    CHA_RIENG[f'cham-soc-duong-sinh/{_k}/'] = 'cham-soc-duong-sinh/'
    CN_GIU.add(f'cd-{_k}.html')
CHA_RIENG['cham-soc/'] = CHA_RIENG['dat-lich/'] = 'cham-soc-duong-sinh/'
# Sức khỏe tự thân: trang tổng "bánh xe năm trụ cột" (nội dung ở TT_TRU); năm bài thực hành nằm dưới trang này
DUONG['suc-khoe-tu-than.html'], TEN_DUONG['suc-khoe-tu-than/'] = 'suc-khoe-tu-than/', 'Sức khỏe tự thân'
CN_GIU.add('suc-khoe-tu-than.html')
DUONG['st-hoi-tho.html'], TEN_DUONG['suc-khoe-tu-than/hoi-tho/'] = 'suc-khoe-tu-than/hoi-tho/', 'Hơi thở'
CN_GIU.add('st-hoi-tho.html')
CHA_RIENG['suc-khoe-tu-than/hoi-tho/'] = 'suc-khoe-tu-than/'
CDT_TEN = 'st-chin-dong-tac.html'  # bài học chín động tác buổi sáng, thuộc trụ cột Tự dưỡng sinh (29/12/2026)
DUONG[CDT_TEN], TEN_DUONG['suc-khoe-tu-than/chin-dong-tac-buoi-sang/'] = 'suc-khoe-tu-than/chin-dong-tac-buoi-sang/', 'Chín động tác buổi sáng'
CN_GIU.add(CDT_TEN)
CHA_RIENG['suc-khoe-tu-than/chin-dong-tac-buoi-sang/'] = 'suc-khoe-tu-than/'
CHUYEN_THEM['suc-khoe-tu-than/chin-dong-tac-truoc-khi-ngu/'] = 'suc-khoe-tu-than/chin-dong-tac-buoi-sang/'  # Thầy 31/12/2026: bài này làm buổi sáng, không phải trước khi ngủ
CHA_RIENG['suc-khoe-tu-than/'], CHA_RIENG['thuc-hanh/'] = '', 'suc-khoe-tu-than/'
TEN_DUONG.update({'thuc-hanh/bat-dau/': 'Bắt đầu', 'nhan-y-dao/triet-ly-nhan-y-dao/': 'Triết lý Nhân Y Đạo'})
CHA_RIENG['thuc-hanh/bat-dau/'] = 'thuc-hanh/'
CHA_RIENG['nhan-y-dao/triet-ly-nhan-y-dao/'] = ''
for _b in CN_BAI:  # bài thực hành nằm ngay dưới Thực hành (trang tổng "Chương trình thực hành" đã ẩn)
    CHA_RIENG[DUONG[_b]] = 'thuc-hanh/'

# Menu mới: năm mục + nút Đặt lịch gặp
MENU = [(CC_TEN, 'Về Thầy Nhơn'), ('cham-soc-duong-sinh.html', 'Chăm sóc'), ('phap-lanh.html', 'Thực hành'),
        ('dong-hanh.html', 'Công việc'), ('sk-san-pham.html', 'Sản phẩm & Sách')]
NUT_HANH_TRINH = ('dat-lich.html', 'Đặt lịch gặp')
TRANG_MENU = {h for h, _ in MENU} | {NUT_HANH_TRINH[0]}
KHAM_PHA = [(CC_TEN, 'Hành trình của tôi'), ('nyd-gt.html', 'Triết lý Nhân Y Đạo'), ('suc-khoe-tu-than.html', 'Sức khỏe tự thân'), ('nen-tang.html', 'Nền tảng chuyên môn'), ('chung-nhan.html', 'Chứng nhận và giấy phép'), ('phap-lanh.html', 'Bài thực hành miễn phí'),
            ('dong-hanh.html#dao-tao', 'Lớp đào tạo'), ('sk-san-pham.html', 'Sản phẩm dưỡng sinh'), ('dat-lich.html', 'Đặt lịch gặp miễn phí')]


def _cn_bai(k):
    b = next(x for x in PE_BAI if f"pe/{x['slug']}.html" == k)
    return b['title'], b.get('summary', '')


# Chân trang chủ trên máy tính (Thầy 25/12/2026): biểu tượng mạng xã hội không chữ, lối tìm hiểu thêm, dòng bản quyền và chính sách.
# Thêm mạng mới: thêm một dòng (đường dẫn, tên, màu nền, hình 24×24) vào VN_MXH.
VN_MXH = [('tel:0915472315', 'Gọi điện 0915.472.315', '#2E9E4F', '<path d="M6.2 3h3.2l1.8 4.6-2.2 1.5a11 11 0 0 0 5.9 5.9l1.5-2.2 4.6 1.8v3.2a2.2 2.2 0 0 1-2.4 2.2A16.6 16.6 0 0 1 4 5.4 2.2 2.2 0 0 1 6.2 3z" fill="currentColor"/>'),
          (ZALO, 'Nhắn Zalo Thầy Nhơn', '#0068FF', '<path d="M12 2.6c5.6 0 10 3.7 10 8.4s-4.4 8.4-10 8.4c-1 0-2-.1-2.9-.3-1.200.9-2.800 1.700-4.900 1.900.8-1 1.300-2.200 1.400-3.400C3.400 16 2 13.700 2 11c0-4.700 4.400-8.400 10-8.400z" fill="currentColor"/><path d="M8.200 7.600h7.200L8.600 14.400h7.200" fill="none" stroke="#0068FF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>'),
          (LINK_FACEBOOK, 'Facebook Thầy Nhơn', '#1877F2', '<path d="M14 8.500V6.800c0-.8.500-1.300 1.300-1.300H17V2.300h-2.600C11.600 2.300 10.500 4 10.500 6.400v2.100H8v3.200h2.500V22H14V11.700h2.700l.4-3.200z" fill="currentColor"/>'),
          (LINK_TIKTOK, 'TikTok Thầy Nhơn', '#111', '<path d="M16.600 2h-3.300v13.400a2.900 2.900 0 1 1-2.900-2.900c.3 0 .6 0 .9.1V9.200a6.300 6.300 0 1 0 5.300 6.200V8.600a7.600 7.600 0 0 0 4.400 1.400V6.700a4.400 4.400 0 0 1-4.400-4.400z" fill="currentColor"/>'),
          (LINK_GOOGLE_MAPS, 'Chỉ đường trên Google Maps', '#D93F32', '<path d="M12 2a7 7 0 0 0-7 7c0 5.200 7 13 7 13s7-7.800 7-13a7 7 0 0 0-7-7zm0 9.600A2.600 2.600 0 1 1 12 6.400a2.600 2.600 0 0 1 0 5.200z" fill="currentColor"/>')]
VN_KHAM_PHA = [(CC_TEN, 'Hành trình Thầy Nhơn'), ('chung-nhan.html', 'Giấy phép, chứng nhận'), ('phap-lanh.html', 'Bài tập miễn phí'),
               ('cd-nhat-ky.html', 'Nhật ký hành trình'), ('dong-hanh.html#dao-tao', 'Lớp đào tạo'), ('sk-san-pham.html', 'Sản phẩm & Sách')]
VN_CHINH_SACH = [('quyen-rieng-tu.html', 'Chính sách quyền riêng tư'), ('phap-lanh/an-toan.html', 'An toàn khi thực hành'), ('cham-soc.html#gia', 'Giá dịch vụ')]


def vuon_mxh():
    return ''.join(f'<a href="{u}" style="--mau:{m}" aria-label="{t}" title="{t}"{"" if u.startswith("tel:") else " target=_blank rel=noopener"}><svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg></a>' for u, t, m, d in VN_MXH if u)


# ---- Trang chủ "Khu vườn Nhân Y Đạo · Sáu cánh cửa tỉnh thức" (Thầy gửi đặc tả và hai hình bìa 25/12/2026) ----
# Gọn một màn hình, không cuộn. Điện thoại: thẻ cổng dựng bằng HTML quanh chân dung. Máy tính: menu mở sẵn, tranh vườn, chữ và nút đặt lên theo tọa độ của tranh 1536×1024.
# Hình: anh-goc/trang-chu/tach_hinh.py (xóa chữ in sẵn, chân dung thật, ảnh thật ở cổng Đào tạo và Phụng sự).
_sp_anh = lambda f: f'<img src="assets/img/{f}.webp" alt="" width="120" height="120" decoding="async">'
SP_CHON = [('ruou-xoa-bop', _sp_anh('cot-lac-duong-sinh-800'), 'Rượu bóp', '108.000đ'), ('duong-mia', _sp_anh('duong-mia-thao-duoc-800'), 'Đường mía', '185.000đ'),
           ('atiso-do', _sp_anh('siro-atiso-do-600'), 'Atiso đỏ', '550.000đ'), ('sach', hinh('sach', 96), 'Sách', 'Hỏi Zalo')]


def _vn_ic(d):
    return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


_VN_GOI = _vn_ic('<path d="M11 8h7l4 10-5 3a21 21 0 0 0 10 10l3-5 10 4v7a4 4 0 0 1-4 4A32 32 0 0 1 7 12a4 4 0 0 1 4-4"/>')
_VN_SEN = ('<svg viewBox="0 0 48 48" fill="currentColor" aria-hidden="true"><path d="M2 25c6-1 10 2 12 6 2 5 5 8 9 10C12 44 3 37 2 25zM46 25c-6-1-10 2-12 6-2 5-5 8-9 10 11 3 20-4 21-16z"/>'
           '<path d="M12 13c5 3 8 8 9 14l2 14C12 38 7 27 12 13zM36 13c-5 3-8 8-9 14l-2 14c11-3 16-14 11-28z"/><path d="M24 5c6 7 9 13 9 20 0 6-4 12-9 16-5-4-9-10-9-16 0-7 3-13 9-20z" stroke="#EBC66F" stroke-width="2"/></svg>')
_VN_MU = '<svg class="hinh" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 4 1 9l11 5 9-4.100V16h1.600V9z"/><path d="M5.500 12.600V16c0 1.500 3 3 6.500 3s6.500-1.500 6.500-3v-3.400L12 15.600z"/></svg>'
_VN_LA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 3C10 3 4 8 4 15c0 1.200.2 2.300.6 3.300C7 13 11 10 16 8c-5 3-9 7-11.500 13l1.800.8c.6-1.300 1.200-2.400 1.900-3.500C16 20 21 13 21 3z"/></svg>'
# (hình, dòng 1, dòng 2, trang mở ra, biểu tượng, ô cổng x y rộng cao, ô nhãn x y rộng cao) — tọa độ trên tranh máy tính
VN_CUA = [
    ('triet-ly', 'Triết lý', 'Nhân Y Đạo', 'nyd-gt.html', '<path d="M24 38c-6-5-8-12 0-24 8 12 6 19 0 24zM24 38C14 39 8 33 7 21c6 1 10 4 12 8M24 38c10 1 16-5 17-17-6 1-10 4-12 8"/>', (198, 190, 294, 232), (232, 350, 242, 62)),
    ('nen-tang', 'Nền tảng', 'chuyên môn', 'nen-tang.html', '<path d="M6 16 24 8l18 8-18 8zM6 25l18 8 18-8M6 33l18 8 18-8"/>', (1040, 192, 294, 232), (1060, 347, 242, 62)),
    ('cham-soc', 'Chăm sóc và', 'dưỡng sinh', 'cham-soc-duong-sinh.html', '<path d="M5 32c6-5 11-4 16 0h7c4 0 4 5 0 5h-8M28 36l12-7c4-2 6 2 3 5L31 43H17l-5-3M25 24c-1-9 5-14 15-14 0 10-5 15-15 14zM25 24l8-8"/>', (108, 412, 316, 236), (146, 576, 260, 62)),
    ('tu-cham-soc', 'Sức khỏe', 'tự thân', 'suc-khoe-tu-than.html', '<path d="M10 38C8 20 20 8 41 8c0 21-12 33-29 28zM7 42 28 21"/>', (1106, 412, 316, 238), (1128, 575, 258, 62)),
    ('dao-tao', 'Đào tạo và', 'truyền nghề', 'dong-hanh.html#dao-tao', '<path d="M4 19 24 10l20 9-20 9zM13 24v10c6 5 16 5 22 0V24M8 21v14"/>', (108, 645, 312, 264), (147, 827, 248, 74)),
    ('phung-su', 'Nhật ký', 'hành trình', 'cd-nhat-ky.html', '<path d="M24 41 8 25C3 19 6 10 14 9c5 0 8 3 10 6 2-3 5-6 10-6 8 1 11 10 6 16zM16 25l7-7 13 12M20 29l5 5"/>', (1114, 642, 308, 266), (1140, 824, 249, 76)),
]


# Ba cổng có người: ảnh khung rộng phủ cả ô (anh-goc/trang-chu/cong_nguoi.py)
VN_XA = {'dao-tao': ('dao-tao', 'Thầy Nhơn ngồi giảng bài trước lớp học'), 'phung-su': ('nhat-ky', 'Thầy Nhơn cùng mọi người ngồi thiền ở An Bình, Quảng Ngãi'),
         'tu-cham-soc': ('tu-cham-soc', 'Người tập nghiêng mình trên thảm ngoài hiên nhà gỗ')}


def _vn_cua(ten, d1, d2, h, ic, o, n):
    vt = f'--x:{o[0]};--y:{o[1]};--w:{o[2]};--h:{o[3]};--nx:{n[0] - o[0]};--ny:{n[1] - o[1]};--nw:{n[2]};--nh:{n[3]}'
    xa = VN_XA.get(ten)
    anh = (f'<img src="assets/img/trang-chu/cong-{ten}-420.webp" alt="" width="420" height="180" loading="lazy" decoding="async">' if not xa else
           f'<img class="vuon__xa" src="assets/img/trang-chu/cong-{xa[0]}-xa-300.webp" srcset="assets/img/trang-chu/cong-{xa[0]}-xa-300.webp 300w, assets/img/trang-chu/cong-{xa[0]}-xa-640.webp 640w" '
           f'sizes="(min-width:1000px) 24vh, (min-width:600px) 266px, 147px" alt="{xa[1]}" width="640" height="554" loading="lazy" decoding="async">')
    return (f'<li style="{vt}"><a href="{h}">{anh}'
            f'<span class="vuon__nhan">{_vn_ic(ic)}<b>{d1} <br>{d2}</b></span></a></li>')


# ---- Ba tin nổi trước khi vào trang chủ (Thầy giao 31/12/2026). Chỉ có ở trang chủ; mở link sự kiện hay bài viết thì vào thẳng. ----
# Cả ba tin hiện cùng lúc: tin ĐẦU có hình to, các tin sau là hàng tiêu đề. Tin đầu hết giờ thì tự ẩn, tin kế tự lên chỗ hình to.
# (nhãn, tên, dòng phụ, ảnh, mô tả ảnh, chữ trên nút, địa chỉ, giờ tự ẩn hoặc ''). Mỗi tin hai ảnh: <ảnh>.webp và <ảnh>-nho.webp, làm bằng anh-goc/tin-noi/cat.py.
TIN_NOI = [
    *[(f"Sắp diễn ra · Chủ nhật {e['ngay_ngan']}", 'Lễ tốt nghiệp Kỹ thuật viên', 'Giao lưu cộng đồng đầu năm tại Khu du lịch sinh thái An Bình, Quảng Ngãi.', 'le-tot-nghiep-2027', 'Trân trọng kính mời: Lễ tốt nghiệp Kỹ thuật viên chăm sóc sức khỏe bằng Y học cổ truyền, giao lưu cộng đồng đầu năm 2027', 'Xem thư mời', f"su-kien-{e['slug']}.html", e['ket_thuc'])
      for e in [json.loads((pathlib.Path(__file__).parent / 'noi-dung/su-kien/le-tot-nghiep-2027.json').read_text(encoding='utf-8'))]],
    ('Tự chăm sóc tại nhà', '9 động tác dưỡng sinh buổi sáng', 'Tự dưỡng sinh bằng đôi bàn tay, 15 đến 20 phút mỗi sáng.', 'chin-dong-tac-sang', 'Các động tác dưỡng sinh buổi sáng: chải tóc, dưỡng mắt, gõ răng, nuốt ngọc dịch, xoa mặt, vận động cổ, thắt lưng, xoa bụng', 'Xem chín động tác', CDT_TEN, ''),
    ('Đà Nẵng · 26/12/2026', 'Lễ tốt nghiệp Yoga trị liệu K01', 'Huấn luyện viên Yoga trị liệu 100 giờ.', 'tot-nghiep-k01', 'Trao chứng nhận tại Lễ tốt nghiệp Yoga trị liệu K01, Đà Nẵng', 'Xem bài viết', '/cong-dong/bai?id=24', ''),
]


def tin_noi():
    def o(nhan, ten, phu, anh, alt, nut, url, het):
        return (f'<li{f" data-het={chr(34)}{het}{chr(34)}" if het else ""}><a class="tin-noi__o" href="{url}">'
                f'<img class="tin-noi__to" src="assets/img/tin-noi/{anh}.webp" alt="{alt}" width="1199" height="620" loading="lazy" decoding="async">'
                f'<img class="tin-noi__nho" src="assets/img/tin-noi/{anh}-nho.webp" alt="" width="288" height="288" loading="lazy" decoding="async">'
                f'<span class="tin-noi__chu"><small>{nhan}</small><b>{ten}</b><span>{phu}</span></span>'
                f'<span class="tin-noi__nut">{nut} <i aria-hidden="true">↗</i></span><i class="tin-noi__di" aria-hidden="true">↗</i></a></li>')
    return f'''<dialog class="tin-noi" data-tin-noi autofocus aria-labelledby="tin-noi-ten">
<div class="tin-noi__dau"><h2 id="tin-noi-ten">Tin từ Thầy Nhơn</h2><button type="button" data-tin-dong aria-label="Đóng tin, vào trang chủ">×</button></div>
<ul>{''.join(o(*t) for t in TIN_NOI)}</ul>
</dialog>'''


home = f"""
<div class="vuon">
<picture class="vuon__nen"><source media="(min-width:1000px) and (min-height:560px) and (min-aspect-ratio:5/4)" type="image/webp" srcset="assets/img/trang-chu/vuon-mt-1100.webp 1100w, assets/img/trang-chu/vuon-mt-1536.webp 1536w" sizes="min(100vw, 150vh)"><img src="assets/img/trang-chu/vuon-dt-tren-640.webp" srcset="assets/img/trang-chu/vuon-dt-tren-640.webp 640w, assets/img/trang-chu/vuon-dt-tren-1024.webp 1024w" sizes="100vw" alt="" width="1024" height="900" fetchpriority="high" decoding="async"></picture>
<i class="vuon__la" aria-hidden="true"></i>
<div class="vuon__san">
  <h1 class="vuon__ten"><img src="assets/logo-nyd-160.png" alt="" width="64" height="64">Thầy Nhơn – Nhân Y Đạo</h1>
  <div class="vuon__danh">
    <p class="vuon__cau">Hiểu mình <i>·</i> Biết chăm sóc <i>·</i> Sống tỉnh thức</p>
    <p class="vuon__nghe">{_VN_LA}Y sĩ Y học cổ truyền</p>
    <p class="vuon__goc">Y học cổ truyền và Yoga trị liệu làm gốc, <br>tích hợp các phương pháp chăm sóc tự nhiên.</p>
  </div>
  <div class="vuon__canh">
    <a class="vuon__thay" href="{CC_TEN}" title="Về Thầy Nhơn"><img src="assets/img/trang-chu/chan-dung-tron-400.webp" srcset="assets/img/trang-chu/chan-dung-tron-400.webp 400w, assets/img/trang-chu/chan-dung-tron-720.webp 720w" sizes="(min-width:1000px) 19vh, (min-width:600px) 220px, 125px" alt="Về Thầy Nhơn: Thầy Nhơn mặc áo blouse trắng, khoanh tay mỉm cười" width="400" height="400" fetchpriority="high" decoding="async"></a>
    <nav aria-label="Sáu cánh cửa"><ul class="vuon__cua">{''.join(_vn_cua(*c) for c in VN_CUA)}</ul></nav>
  </div>
  <!--SKN-->
  <a class="vuon__nut" href="{LT_TEN}">{_VN_SEN}<b>Giải mã <br>bản đồ sức khỏe</b><i aria-hidden="true">›</i></a>
</div>
<section class="vuon__cuoi" aria-label="Kết nối với Thầy Nhơn">
  <div class="vuon__lh"><div class="vuon__mxh">{vuon_mxh()}</div><p><a href="tel:0915472315">0915.472.315</a><a href="mailto:ducnghiemtri@gmail.com">ducnghiemtri@gmail.com</a></p></div>
  <div class="vuon__ghi">
    <p>Giấy phép hành nghề: {GPHN} <span><i>· </i><a href="{LINK_GOOGLE_MAPS}" target="_blank" rel="noopener">5/5/3 Lê Lợi, Quảng Ngãi</a></span></p>
    <p>Trang cá nhân chia sẻ tri thức và đồng hành chăm sóc sức khỏe tự nhiên. Nội dung không thay thế việc thăm khám, chẩn đoán và điều trị y khoa.</p>
  </div>
  <nav class="vuon__kp" aria-label="Tìm hiểu thêm"><b>Tìm hiểu thêm</b><ul>{''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in VN_KHAM_PHA)}</ul></nav>
  <div class="vuon__bq"><p><a href="quan-tri.html" rel="nofollow" aria-label="Quản trị">©</a> <span data-nam>2026</span> <a href="index.html">nguyenquynhon.com</a> · Nguyễn Quý Nhơn</p>
    <p>{' · '.join(f'<a href="{u}">{t}</a>' for u, t in VN_CHINH_SACH)} · <button type="button" data-noi aria-pressed="true">Hình nổi: <b>Bật</b></button></p></div>
</section>
</div>
{tin_noi()}
"""
# Menu trang chủ: thêm liên hệ, chính sách (đầu trang còn nút nhạc và nút menu)
VN_MENU_THEM = (f'<li class="menu__lh"><a href="tel:0915472315">Gọi 0915.472.315</a><a href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo</a>'
                f'<a href="{LINK_GOOGLE_MAPS}" target="_blank" rel="noopener">5/5/3 Lê Lợi, Quảng Ngãi</a><a href="quyen-rieng-tu.html">Quyền riêng tư</a><a href="quan-tri.html" rel="nofollow" aria-label="Quản trị">©</a>'
                '<button type="button" data-noi aria-pressed="true">Hình nổi: <b>Bật</b></button></li>')

# ---- Bắt đầu chăm sóc chính mình: chọn nhu cầu hôm nay, mở đúng một bài (nút chính của trang chủ) ----
BD_CHON = [('tho-bung', 'Muốn thở chậm lại', 'Thở bụng'), ('gian-co', 'Mỏi cổ, vai, gáy', 'Giãn vai gáy · 5 phút'), ('van-khop', 'Người cứng, ít vận động', 'Đánh thức khớp · 8 phút'),
           ('met', 'Đầu óc căng thẳng', 'Dịu căng thẳng · 3 phút'), ('ngu', 'Khó ngủ', 'Trước giờ ngủ · 7 phút')]  # cùng thứ tự CN_BAI
bat_dau = f'''
<div class="nt cn">
<section class="nt-khoi ht-bia" aria-labelledby="bd-ten"><div class="khung">
  <p class="nt-mat">Bắt đầu chăm sóc chính mình</p>
  <h1 id="bd-ten">Hôm nay bạn cần gì?</h1>
  <p class="nt-dan">Chọn một điều. Làm một bài ngắn, miễn phí.</p>
</div></section>
<section class="nt-khoi" style="padding-top:0"><div class="khung">
  <div class="tc-bai-luoi">{''.join(f'<a class="tc-bai tc-bai--hinh" href="{k}">{hinh(h, 84)}<span class="tc-bai__chu"><b>{t}</b><small>{m}</small></span></a>' for k, (h, t, m) in zip(CN_BAI, BD_CHON))}<a class="tc-bai tc-bai--hinh" href="dat-lich.html">{hinh('xoa-bop', 84)}<span class="tc-bai__chu"><b>Muốn được chăm sóc</b><small>Đặt lịch gặp Thầy Nhơn</small></span></a></div>
  <p class="nt-mo nt-nho cn-giua">Đau dữ dội, khó thở, chóng mặt: đừng tập, hãy đi khám. <a class="nt-lien" href="phap-lanh/an-toan.html">Khi nào cần gọi 115</a></p>
</div></section>
</div>
'''

# ---- Thực hành: 5 bài căn bản miễn phí ----
TH_NGAN = [('tho-bung', 'Thở bụng', 'Thở chậm và sâu'), ('gian-co', 'Giãn vai gáy', '5 phút · khi ngồi lâu mỏi cổ'), ('van-khop', 'Đánh thức khớp', '8 phút · nhẹ nhàng, tại chỗ'),
           ('met', 'Dịu căng thẳng', '3 phút · khi đầu óc quá tải'), ('ngu', 'Trước giờ ngủ', '7 phút · để người thả lỏng')]  # cùng thứ tự CN_BAI
phap_lanh = f'''
<div class="nt cn">
<section class="nt-khoi ht-bia" aria-labelledby="cn-th"><div class="khung">
  <p class="nt-mat">Miễn phí · tự làm tại nhà</p>
  <h1 id="cn-th">Thực hành căn bản</h1>
  <p class="nt-dan">Năm bài ngắn 3 đến 8 phút, và một bài dưỡng sinh buổi tối.</p>
</div></section>
<section class="nt-khoi" style="padding-top:0"><div class="khung">
  <div class="tc-bai-luoi">{''.join(f'<a class="tc-bai tc-bai--hinh" href="{k}">{hinh(h, 84)}<span class="tc-bai__chu"><b>{t}</b><small>{m}</small></span></a>' for k, (h, t, m) in zip([*CN_BAI, CDT_TEN], [*TH_NGAN, ('sang-som', 'Chín động tác buổi sáng', '15–20 phút · tự dưỡng sinh tại nhà')]))}</div>
  <p class="nt-mo nt-nho cn-giua">Dừng ngay nếu chóng mặt, khó thở hay đau tăng. <a class="nt-lien" href="phap-lanh/an-toan.html">An toàn khi thực hành</a></p>
</div></section>
<section class="nt-khoi nt-ket"><div class="khung">
  <h2 class="nt-h2">Muốn có bài hợp riêng với cơ thể mình?</h2>
  
  <div class="nt-hero__nut" style="justify-content:center"><a class="nt-nut nt-nut--chinh" href="dat-lich.html">Đặt lịch gặp miễn phí</a></div>
</div></section>
</div>
'''

# ---- Công việc: Đào tạo (Thầy 21/12: khóa K1, K2 nằm ở mục công việc đào tạo) + workshop + nhật ký ----
CV_CONG = [('#dao-tao', 'cong-kg/yoga-tri-lieu', '', 'Đào tạo', 'Yoga trị liệu, xoa bóp ấn huyệt'),
           ('cd-nhat-ky.html', 'cong-kg/nhat-ky-ht', '', 'Nhật ký đồng hành', 'Hình ảnh các lớp đã qua'),
           ('cd-nhat-ky.html#phung-su-tam-bao', 'cong-kg/phung-su', '', 'Phụng sự', 'Chăm sóc sức khỏe tại chùa'),
           ('#hoat-dong', 'cong-kg/hoat-dong', '', 'Sắp diễn ra', 'Lịch hoạt động mới')]
CV_DAO_TAO = [(YT_TEN, 'Yoga trị liệu 100 giờ', 'Khai giảng 01/2027 tại Đà Nẵng.'),
              (XB_TEN, 'Xoa bóp ấn huyệt', 'Quảng Ngãi 01/2027. Đà Nẵng 03/2027.')]
CV_WS = [('dau-goi', 'Tự chăm sóc xương khớp', '4 khóa · Quảng Ngãi'), ('la', 'Sức khỏe Tự nhiên', '3 lần · 3 tỉnh thành'),
         ('chuong-xoay', 'Thiền Chuông', 'Quảng Ngãi · 04/2026'), ('chap-tay', 'Khóa An cư', 'Quý Tăng Ni'),
         ('nhom', 'Khóa Đạo tràng', '3 ngôi chùa'), ('tho-bung', 'Hơi thở và Trị liệu', 'Học trực tuyến')]
dong_hanh = cong_trang('Công việc', 'Công việc', CV_CONG, '',
    mo='Những lớp học và việc tôi đang làm.').replace('class="muc cong-trang"', 'class="muc cong-trang cong-trang--gon"') + f'''
<section class="muc dai-phu" id="dao-tao"><div class="khung">
  <h2 class="gia__ten" style="text-align:center">Lớp đào tạo</h2>
  <p class="gia__dan" style="text-align:center">Lớp nhỏ, thực hành trực tiếp.</p>
  <div class="luoi luoi-2 cv-lop">{''.join(f'<a class="buoc-tiep buoc-tiep--hinh hien-dan" href="{h}">{hinh(ic, 96)}<b>{t} →</b><span>{m}</span></a>' for ic, (h, t, m) in zip(('thien', 'xoa-bop'), CV_DAO_TAO))}</div>
  <div class="nhom-nut" style="justify-content:center;margin-top:24px"><a class="nut" href="hv-dang-ky.html">Đăng ký học</a></div>
</div></section>
<section class="muc" id="workshop"><div class="khung tt-doc">
  <h2 class="gia__ten" style="text-align:center">Workshop đã tổ chức</h2>
  {luoi_hinh(CV_WS, 'lh--ba3', 80)}
  <p class="cn-cap hien-dan">{CAP_CN}</p>
  <p class="giua" style="margin-top:26px"><a class="nut vien" href="cd-nhat-ky.html">Xem nhật ký đồng hành</a></p>
</div></section>
''' + CD_HOAT_DONG.replace('<p class="so-muc hien-dan"><b>01</b><i></i>Thông báo</p>', '<h2 class="gia__ten" style="text-align:center">Thông báo</h2>').replace('<p class="so-muc hien-dan"><b>02</b><i></i>Sắp diễn ra</p>', '<h2 class="gia__ten" style="text-align:center">Sắp diễn ra</h2>')

# ---- Sản phẩm & Sách (có giá, Thầy chốt 21/12/2026) ----
SP_SACH = f'''<article class="sp-sach" id="sach">{bia_sach()}<div><h3>Âm dương Yoga trị liệu ứng dụng</h3>
  <p>Cuốn sách đầu tay của tôi. Âm dương của Y học cổ truyền gặp Yoga trị liệu.</p>
  <div class="nhom-nut"><a class="nut" href="{ZALO}" target="_blank" rel="noopener">Hỏi mua qua Zalo</a></div></div></article>'''


def _sp_trong(the):
    return re.sub(r'<p class="so-muc"><b>06\.\d</b><i></i>Sản phẩm</p>', '', the)


sk_san_pham = f'''
{chuong_dau('·', 'Thảo dược và sách', 'Sản phẩm & Sách', '', 'Dùng để chăm sóc hằng ngày, không phải thuốc chữa bệnh.')}
<section class="muc sp-kho"><div class="khung">
{the_tab([(h, f'{t}<small>{g}</small>', ruot, f'xem-{k}') for (k, h, t, g), ruot in zip(SP_CHON, (_sp_trong(SP_RUOU), _sp_trong(SP_DUONG_MIA), _sp_trong(SP_ATISO), SP_SACH))], 'Chọn sản phẩm')}
</div></section>
<section class="muc sp-luu"><div class="khung" style="max-width:900px"><p class="kh-nhac">{hinh('canh-bao', 40)}<span>Mang thai, có bệnh mạn tính, đang uống thuốc: <b>hỏi thầy thuốc trước</b>. Không thay thế chẩn đoán và điều trị y khoa.</span></p></div></section>
'''

# ---- Chăm sóc: bỏ lối sang Thải độc, Một ngày tỉnh thức, Lời cam kết (đã ẩn) ----
CS_LOI = [('dat-lich.html', 'lich', 'Đặt lịch gặp', 'Miễn phí'), ('phap-lanh.html', 'gian-co', 'Tự tập ở nhà', '5 bài ngắn'),
          ('phap-lanh/an-toan.html', 'benh-vien', 'Khi nào đi khám', 'Dấu hiệu cần bác sĩ'), ('chung-nhan.html', 'bang', 'Chứng nhận', 'Giấy phép hành nghề')]
cham_soc = f'''
{chuong_dau('·', 'Chăm sóc', 'Chăm sóc sức khỏe', '', 'Bạn kể, tôi lắng nghe, rồi mới chăm sóc.')}
{GIA_KHOI}
{BUOI_KHOI}
{HUONG_DAN_KHOI}
{CHUYEN_MON_KHOI}
<section class="muc dai-phu"><div class="khung" style="max-width:900px"><div class="lh lh--bon lh--loi">{''.join(f'<a href="{h}"><span>{hinh(ic, 64)}</span><b>{t}</b><small>{m}</small></a>' for h, ic, t, m in CS_LOI)}</div></div></section>
'''

# ---- Về tôi: thêm khối Điều tôi theo đuổi cuối bài Hành trình ----
CN_VE_TOI_THEM = f'''<section class="nt-khoi nt-tuyen cn-theo-duoi" aria-labelledby="cn-td2"><div class="khung">
  <p class="nt-mat">Điều tôi theo đuổi</p>
  <h2 id="cn-td2" class="nt-tuyen__cau">“Tôi không muốn ai phải phụ thuộc vào tôi. Tôi mong mỗi người hiểu cơ thể mình và tự chăm sóc được.”</h2>
  <p class="nt-mo">Dùng tri thức để khai mở. Dùng đôi bàn tay để chăm sóc. Dùng thực hành để chuyển hóa.</p>
  <p class="cn-giua"><a class="nt-lien" href="chung-nhan.html">Chứng nhận và giấy phép</a> <a class="nt-lien" href="giai-ma.html">Ý nghĩa pháp danh Đức Nghiêm Trí</a> <a class="nt-lien" href="dat-lich.html">Đặt lịch gặp</a></p>
</div></section>'''

# ---- Pháp danh: ba chữ, mỗi chữ một dòng; bài nguyên văn của Thầy nằm sau nút bấm ----
PD_BA = [('德', 'Đức', 'Chân thành, tôn trọng. Không hứa quá lời.'), ('嚴', 'Nghiêm', 'Nghiêm với chính mình. Cẩn trọng khi làm.'),
         ('智', 'Trí', 'Hiểu điều mình làm. Biết giới hạn của mình.')]
_pd = _bt_bai(7)
phap_danh = f'''{chuong_dau('·', 'Về tôi', 'Pháp danh Đức Nghiêm Trí', '', 'Ba chữ tôi giữ khi học và làm nghề.')}
<section class="muc kh-muc"><div class="khung" style="max-width:900px">
  <ul class="pd-ba">{''.join(f'<li><span lang="zh" aria-hidden="true">{c}</span><b>{t}</b><small>{m}</small></li>' for c, t, m in PD_BA)}</ul>
  <p class="pd-cau">{_pd['cot']}</p>
  {mo_them('Đọc bài đầy đủ', f'{_bt_than(_pd["than"])}<p class="bty-bai__ghi">{BT_GHI}</p>', 'bai-day-du')}
  {nut_tuong_tac()}
  <p class="cn-giua"><a class="nt-lien" href="hanh-trinh.html">Hành trình của tôi</a> <a class="nt-lien" href="chung-nhan.html">Chứng nhận và giấy phép</a></p>
</div></section>'''

# ---- An toàn: ba màn hình (115 · sáu điều khi tập · hỏi bác sĩ trước). Chữ rút từ trang An toàn Thầy duyệt 05/12/2026. ----
AT_115 = [('meo-mieng', 'Méo miệng', 'Một bên mặt xệ'), ('yeu-tay', 'Yếu, tê một bên', 'Không giơ được tay'), ('noi-kho', 'Nói khó', 'Nói ngọng, lẫn lộn'),
          ('met', 'Loạng choạng', 'Mất thăng bằng'), ('mat', 'Mờ mắt', 'Đột ngột, nhìn đôi'), ('sot', 'Đau đầu dữ dội', 'Đột ngột, khác mọi lần'),
          ('dau-nguc', 'Đau ngực', 'Bó chặt, lan ra tay, cổ'), ('kho-tho', 'Khó thở dữ dội', 'Môi, da tím tái'), ('ngat', 'Ngất, co giật', 'Gọi không tỉnh')]
AT_SAU = [('xoay-vai', 'Khởi động trước', 'Rồi mới tập, thật chậm'), ('com', 'Vừa ăn no', 'Chờ 1–2 giờ'), ('gian-co', 'Căng nhẹ thì được', 'Đau thì dừng'),
          ('met', 'Chóng mặt', 'Dừng, thở tự nhiên'), ('hit-vao', 'Không gắng thở sâu', 'Không nín thở', True), ('thuoc', 'Không tự bỏ thuốc', 'Bác sĩ đã kê', True)]
AT_HOI = [('thai', 'Mang thai, mới sinh', ''), ('tim', 'Tim, huyết áp cao', ''), ('mau', 'Tiểu đường', ''), ('phoi', 'Hen, bệnh phổi', ''), ('xuong', 'Loãng xương', ''),
          ('vet-thuong', 'Mới mổ, chấn thương', ''), ('thuoc', 'Uống thuốc chống đông', ''), ('cao-tuoi', 'Trên 65 tuổi, dễ ngã', ''), ('benh-vien', 'Đang chữa ung thư', '')]
_at_muc = lambda k: re.search(rf'<h2 class="pl-h3 at-h" id="{k}">.*?</h2>(.*?)(?=<h2 class="pl-h3)', pl_an_toan, re.S).group(1)
_at_nguon = re.search(r'<ul>(?:(?!<ul>).)*?NHS \(Anh\).*?</ul>', pl_an_toan, re.S).group(0)
an_toan = f'''{chuong_dau('·', 'Thực hành', 'Khi nào cần đi khám?', '', 'Đọc một lần trước khi tập ở nhà.', goc='../')}
<section class="muc kh-muc" id="goi-115"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten lh-ten--do" style="text-align:center">Gọi 115 ngay, nếu thấy</h2>
  {luoi_hinh(AT_115, 'lh--ba3 lh--do', 64)}
  <a class="goi-115" href="tel:115">{hinh('goi', 48)}<span>Dấu hiệu tự hết vẫn phải gọi. Đau ngực thì không tự lái xe.<b>Gọi 115 ngay</b></span></a>
</div></section>
<section class="muc kh-muc dai-phu" id="dung-ngay"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Khi tập, nhớ sáu điều</h2>
  {luoi_hinh(AT_SAU, 'lh--ba3', 64)}
</div></section>
<section class="muc kh-muc" id="benh-nen"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Hỏi bác sĩ trước khi tập, nếu bạn</h2>
  {luoi_hinh(AT_HOI, 'lh--ba3', 64)}
</div></section>
<section class="muc kh-muc dai-phu" id="chi-tiet"><div class="khung" style="max-width:900px">
  <h2 class="gia__ten" style="text-align:center">Đọc rõ hơn</h2>
  {mo_them('Có bệnh nền, mang thai, lớn tuổi', _at_muc('cao-tuoi') + _at_muc('benh-nen'), 'cao-tuoi')}
  {mo_them('Khi tập Yoga', _at_muc('yoga'), 'yoga')}
  {mo_them('Khi tập thở', _at_muc('hoi-tho'), 'hoi-tho')}
  {mo_them('Khi tự bấm huyệt', _at_muc('huyet-vi').replace('<p>108 Huyệt lành là thư viện kiến thức Y học cổ truyền, không phải công cụ hướng dẫn tự bấm huyệt để chữa bệnh.</p>', ''), 'huyet-vi')}
  {mo_them('Nguồn tham khảo', _at_nguon, 'nguon')}
  <p class="gia__dan lh-nhac">Tập ở nhà không thay thế chẩn đoán và điều trị y khoa.<br><a class="nt-lien" href="https://zalo.me/0915472315" target="_blank" rel="noopener">Còn băn khoăn, nhắn tôi qua Zalo</a></p>
</div></section>'''.replace('src="assets/', 'src="../assets/')

# ---- Nền tảng chuyên môn: cổng thứ hai của trang chủ. Sơ đồ cây "Một gốc · Bảy nhánh" theo hình Thầy gửi 25/12/2026 ----
# nen_tang = trang tổng thể (mỗi ô là liên kết); mỗi gốc, nhánh một trang riêng, dữ liệu ở NT_NHANH, địa chỉ ở NT_TRANG.
# Câu "Nghiên cứu cho thấy" đối chiếu các trang ở NT_NGUON, xem 25/12/2026: đổi câu thì đọc lại nguồn trước. Không đưa châm cứu vào đây; không ghi đơn vị cấp chứng nhận các khóa Thầy Nhơn dạy.
NT_NHAN = {'nc': ('Có nghiên cứu ủng hộ', 'Khoa học đã thử và thấy có ích ở một số việc.'),
           'tt': ('Truyền thống', 'Kinh nghiệm nhiều đời. Nghiên cứu còn ít hoặc chưa rõ.'),
           'bt': ('Thực hành bổ trợ', 'Dùng thêm cho nhẹ người. Không phải cách chữa bệnh.')}
_NCCIH = 'https://www.nccih.nih.gov/health/'
_UC = ('Bộ Y tế Úc: tổng quan liệu pháp tự nhiên 2024', 'https://www.health.gov.au/sites/default/files/2025-03/natural-therapies-review-2024-report-and-recommendations.pdf')
NT_NGUON = {'xoa-bop': ('NCCIH: Xoa bóp', _NCCIH + 'massage-therapy-what-you-need-to-know'), 'yoga': ('NCCIH: Yoga', _NCCIH + 'yoga-effectiveness-and-safety'),
            'ayurveda': ('NCCIH: Ayurveda', _NCCIH + 'ayurvedic-medicine-in-depth'), 'phan-xa': ('NCCIH: Bấm điểm phản chiếu', _NCCIH + 'reflexology'),
            'khi-cong': ('NCCIH: Khí công', _NCCIH + 'qigong-what-you-need-to-know'), 'thien': ('NCCIH: Thiền', _NCCIH + 'meditation-and-mindfulness-effectiveness-and-safety'),
            'tho': ('NCCIH: Thở chậm, thư giãn', _NCCIH + 'relaxation-techniques-what-you-need-to-know'), 'reiki': ('NCCIH: Reiki', _NCCIH + 'reiki'), 'uc': _UC}
_NT_SEN = '<path d="M24 38c-6-5-8-12 0-24 8 12 6 19 0 24zM24 38C14 39 8 33 7 21c6 1 10 4 12 8M24 38c10 1 16-5 17-17-6 1-10 4-12 8"/>'
_NT_NGUOI = '<circle cx="24" cy="10" r="5"/><path d="M24 17c-6 0-8 3-9 8l-4 9M24 17c6 0 8 3 9 8l4 9M17 24v9M31 24v9M10 40c3-5 9-6 14-3 5-3 11-2 14 3-5 3-10 2-14-1-4 3-9 4-14 1z"/>'
# khóa (= slug, tên ảnh), tên 2 dòng, tiếng Anh, dòng phụ (chỉ máy tính), biểu tượng, một câu, [ô hình], [(tên phần, nhãn, dùng, nghiên cứu, cần nhớ, đã học)], nguồn, (nút, link)
NT_NHANH = [
    dict(k='y-hoc-co-truyen', t=('Y học cổ truyền', ''), en='Traditional Medicine', phu='Âm dương · Ngũ hành <br>Tạng phủ · Kinh lạc · Huyệt vị', ic='', cau='Gốc của mọi cách chăm sóc Thầy Nhơn dùng.',
         o=[('am-duong', 'Âm dương', 'Nóng lạnh, động tĩnh'), ('la', 'Ngũ hành', 'Năm mặt nương nhau'), ('bung', 'Tạng phủ', 'Bên trong cơ thể'), ('kinh-lac', 'Kinh lạc', 'Đường khí huyết đi'),
            ('bam-huyet', 'Huyệt vị', 'Điểm để xoa, ấn'), ('xoa-bop', 'Chăm bằng tay', 'Xoa bóp, bấm huyệt')],
         phan=[('', 'tt', 'Xem người theo âm dương, tạng phủ, kinh lạc. Chăm sóc bằng đôi tay, ngâm chân, xông hơi.',
                'Xoa bóp có thể làm dịu đau lưng, đau cổ trong thời gian ngắn. Bằng chứng còn yếu. Âm dương, kinh lạc là tri thức truyền thống.',
                'Mang thai, loãng xương, uống thuốc chống đông: báo trước.', f'Tốt nghiệp Trung cấp Y sĩ Y học cổ truyền, 2024. Giấy phép hành nghề {GPHN}.')],
         nguon=['xoa-bop'], nut=('Xem cách chăm sóc', 'cham-soc.html')),
    dict(k='yoga-ayurveda', t=('Yoga trị liệu', '& Ayurveda'), en='Yoga Therapy & Ayurveda', phu='Y học truyền thống Ấn Độ', ic=_NT_SEN, cau='Tập nhẹ theo sức mình, sống theo thể trạng.',
         o=[('gian-co', 'Giãn cổ, vai', ''), ('cot-song', 'Mềm lưng', ''), ('tho-bung', 'Thở cùng động tác', ''), ('com', 'Ăn theo thể trạng', '')],
         phan=[('Yoga trị liệu', 'nc', 'Chọn động tác nhẹ cho cổ, vai, lưng, khớp. Chỉ kỹ để bạn tự tập ở nhà.',
                'Có thể giảm đau cổ, bớt căng thẳng. Với đau lưng, mức giúp gần như các cách tập vận động khác.',
                'Trên 65 tuổi, huyết áp cao, tăng nhãn áp, đau gối: tập bản nhẹ, hỏi bác sĩ trước.', 'Giáo viên Yoga, Học viện Yoga Việt Nam, 2020. Tập huấn Liên đoàn Yoga Việt Nam, 2022.'),
               ('Ayurveda', 'tt', 'Tham khảo cách ăn uống, nếp sống theo thể trạng, chăm sóc cơ thể.', 'Còn ít nghiên cứu tốt, chưa đủ để nói chắc.',
                'Một số thuốc Ayurveda có chì, thủy ngân. Không tự mua uống.', 'Chứng nhận Ayurveda, học trực tuyến, 2026.')],
         nguon=['yoga', 'ayurveda'], nut=('Tập thử: giãn vai gáy', CN_BAI[1])),
    dict(k='dong-ung-dien-chan', t=('Đồng ứng', '& Diện chẩn'), en='Reflex Therapy & Facial Reflexology', phu='', ic='<path d="M6 30c5-8 9-13 15-14 5-1 9 0 13 2 4 1 8 0 9 3 0 3-4 4-8 4H25M35 25c3 1 3 4 0 5-4 2-9 3-13 3-5 0-8 3-11 7"/>',
         cau='Ấn nhẹ một điểm, chăm sóc vùng tương ứng.',
         o=[('bam-huyet', 'Đồng ứng', 'Ấn điểm liên quan'), ('dien-chan', 'Diện chẩn', 'Ấn điểm trên mặt')],
         phan=[('', 'bt', 'Dùng thêm trong buổi xoa bóp, bấm huyệt. Theo kinh nghiệm thực hành của Thầy Nhơn, nhiều người được chăm sóc thấy dễ chịu hơn.',
                'Nghiên cứu về cách bấm điểm phản chiếu còn ít. Chưa chứng minh được là chữa lành vùng tương ứng.',
                'Không dùng để chẩn đoán bệnh. Không ấn vào mắt, cổ trước, chỗ da viêm hay có vết thương.', 'Thầy Nhơn tự học, tự nghiên cứu và thực hành.')],
         nguon=['phan-xa', 'uc'], nut=('Xem một buổi chăm sóc', 'cham-soc.html#mot-buoi')),
    dict(k='khi-cong', t=('Khí công', 'Dưỡng sinh'), en='Qigong & Health Cultivation', phu='', ic='<path d="M40 24a16 16 0 1 1-9-14M31 10c-9-1-14 6-12 12 2 5 9 5 11 1M12 18c-3 9 3 17 11 17 7 0 12-5 12-11"/>', cau='Động tác chậm, đi cùng hơi thở.',
         o=[('vung-tay', 'Tay chân chậm', ''), ('tho-bung', 'Thở đều', ''), ('chan', 'Đứng vững', '')],
         phan=[('', 'tt', 'Động tác chậm và nhẹ, hợp với người lớn tuổi, người ít vận động.', 'Giúp giữ thăng bằng, phòng té ngã. Với đau lưng, đau cổ, kết quả chưa thống nhất.', 'Đang mang thai: hỏi bác sĩ trước.', '')],
         nguon=['khi-cong'], nut=('Tập thử: đánh thức khớp', CN_BAI[2])),
    dict(k='thien-hoi-tho', t=('Thiền', '& Hơi thở'), en='Meditation & Breathwork', phu='', ic=_NT_SEN, cau='Thở chậm, ngồi yên, nghe cơ thể.',
         o=[('thien', 'Ngồi yên', ''), ('tho-bung', 'Thở bụng', ''), ('chuong-xoay', 'Thiền Chuông', '')],
         phan=[('', 'nc', 'Hướng dẫn thở bụng, thở chậm và ngồi yên vài phút mỗi ngày.', 'Có thể giúp bớt căng thẳng, ngủ ngon hơn. Thở chậm có thể hạ nhẹ huyết áp. Nhiều nghiên cứu còn nhỏ.',
                'Thấy bồn chồn, chóng mặt thì dừng. Không tự bỏ thuốc huyết áp.', '')],
         nguon=['thien', 'tho'], nut=('Tập thử: thở bụng', CN_BAI[0])),
    dict(k='kinesiology', t=('Kinesiology', ''), en='Touch for Health (TFH)', phu='Động học ứng dụng', ic='<circle cx="24" cy="10" r="5"/><circle cx="10" cy="36" r="5"/><circle cx="38" cy="36" r="5"/><path d="M18 12c-5 4-8 9-9 18M30 12c5 4 8 9 9 18M16 38c5 3 11 3 16 0"/>',
         cau='Nhìn dáng đi, thế đứng để chọn bài tập.',
         o=[('di-bo', 'Dáng đi', ''), ('cot-song', 'Thế đứng', ''), ('xoay-vai', 'Tầm vận động', '')],
         phan=[('', 'bt', 'Nhìn dáng đi, thế đứng, tầm vận động của khớp để chọn bài tập hợp với bạn.', 'Cách thử lực cơ mới có một nghiên cứu nhỏ, chưa đủ để nói chắc.', 'Không dùng để tìm bệnh hay chẩn đoán.', 'Chứng nhận Kinesiology, học trực tuyến, 2025.')],
         nguon=['uc'], nut=('Đặt lịch gặp', 'dat-lich.html')),
    dict(k='y-hoc-tu-nhien', t=('Y học', 'tự nhiên'), en='Naturopathy', phu='', ic='<path d="M9 40C7 20 19 8 41 8c0 21-12 33-29 27M8 42 28 21M20 29v-8M26 23h8"/>', cau='Ăn, ngủ, vận động và nghỉ ngơi hợp lý.',
         o=[('com', 'Bữa ăn', ''), ('ngu', 'Giấc ngủ', ''), ('di-bo', 'Vận động', ''), ('ca-phe', 'Nghỉ ngơi', '')],
         phan=[('', 'bt', 'Cùng bạn xem lại bữa ăn, giấc ngủ, vận động và nghỉ ngơi.', 'Kết quả mỗi bệnh một khác, phần lớn chưa chắc chắn.', 'Không dùng thay thuốc bác sĩ đã kê.', 'Chứng nhận Naturopathy, học trực tuyến, 2025.')],
         nguon=['uc'], nut=('Tập thử: trước giờ ngủ', CN_BAI[4])),
    dict(k='nang-luong-tam-linh', t=('Năng lượng', '& Tâm linh'), en='Energy Healing & Inner Peace', phu='', ic=_NT_NGUOI, cau='Giữ yên lặng để thân tâm lắng lại.',
         o=[('ban-tay', 'Reiki', 'Đặt tay nhẹ'), ('chap-tay', 'Tĩnh tâm', 'Ngồi yên, biết ơn')],
         phan=[('Góc nhìn văn hóa · tâm linh', 'bt', 'Đặt tay nhẹ, giữ yên lặng để bạn thư giãn.', 'Reiki chưa có bằng chứng rõ là chữa được bệnh nào.', 'Hỗ trợ thư giãn, không thay thế điều trị.', 'Chứng chỉ Reiki, 2024.')],
         nguon=['reiki'], nut=('Đặt lịch gặp', 'dat-lich.html'))]
NT_HO_SO = [('gphn', 'Giấy phép hành nghề', f'Y học cổ truyền · {GPHN}', 'cn-01'), ('tac-dong-cot-song', 'Tác động cột sống', 'Y Dược Tuệ Tĩnh Hà Nội · 2022', 'cn-02'),
            ('yoga-hoc-vien', 'Giáo viên Yoga', 'Học viện Yoga Việt Nam · 2020', 'cn-03')]
NT_GIU = [('noi-chuyen', 'Nghe trước, làm sau', ''), ('khien', 'Không hứa chữa khỏi', ''), ('chia-khoa', 'Hướng dẫn bạn tự làm', ''), ('benh-vien', 'Cần bác sĩ, nói rõ ngay', '')]
assert [x['k'] for x in NT_NHANH] == [k for k, _ in NT_TRANG]
_nt_ten = lambda x: ' '.join(t for t in x['t'] if t)
_NT_MUI = '<i class="ntc-mui" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg></i>'


def _nt_anh(x, tai='lazy'):
    from PIL import Image
    w, h = Image.open(SITE / f"assets/img/nen-tang/{x['k']}.webp").size
    return f'<img src="assets/img/nen-tang/{x["k"]}.webp" width="{w}" height="{h}" alt="" loading="{tai}" decoding="async">'


def _nt_o(x):
    d1, d2 = x['t']
    return (f'<li class="ntc-o ntc-o--{x["k"]}"><a href="nt-{x["k"]}.html"><span class="ntc-o__anh">{_nt_anh(x, "eager")}</span><span class="ntc-o__chu">{_vn_ic(x["ic"])}<b>{d1}{f" <br>{d2}" if d2 else ""}</b>'
            f'<em lang="en">{x["en"]}</em>{f"<small>{x["phu"]}</small>" if x["phu"] else ""}</span>{_NT_MUI}</a></li>')


_g = NT_NHANH[0]
_nt_day = lambda lop, vb, d: f'<svg class="ntc-day {lop}" viewBox="{vb}" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/></svg>'
nen_tang = f"""
<div class="ntc ntc--cay"><i class="ntc-la" aria-hidden="true"></i>
<section class="khung" aria-labelledby="ntc-ten">
  <h1 id="ntc-ten">Nền tảng chuyên môn</h1>
  <p class="ntc-phu"><span>Một gốc <i>·</i> Bảy nhánh tích hợp</span></p>
  <nav class="ntc-cay" aria-label="Một gốc, bảy nhánh">
    <a class="ntc-goc" href="nt-{_g['k']}.html">{_nt_anh(_g, 'eager')}<span><i>Nền tảng cốt lõi</i><b>{_g['t'][0]}</b><em lang="en">{_g['en']}</em><small>{_g['phu']}</small></span>{_NT_MUI}</a>
    {_nt_day('ntc-day--tren', '0 0 400 40', 'M200 0V40M200 0C200 26 160 16 125 18C98 19 98 28 98 40M200 0C200 26 240 16 275 18C302 19 302 28 302 40')}
    {_nt_day('ntc-day--trai', '0 0 64 300', 'M64 100C30 100 36 50 0 50M64 100C30 100 36 150 0 150M64 100C24 100 44 250 0 250')}
    {_nt_day('ntc-day--phai', '0 0 64 300', 'M0 100C34 100 28 50 64 50M0 100C34 100 28 150 64 150M0 100C40 100 20 250 64 250')}
    <ul>{''.join(map(_nt_o, NT_NHANH[1:]))}</ul>
  </nav>
  <p class="ntc-cham">{_vn_ic('<path d="M18 26V10a4 4 0 0 1 8 0v12l10 3c3 1 4 3 4 6l-2 11H20L10 31c-2-3 2-6 5-4zM11 13a11 11 0 0 1 22 0"/>')}Chạm vào lĩnh vực bạn muốn tìm hiểu</p>
  <p class="ntc-cau">Hiểu mình <i>·</i> Biết chăm sóc <i>·</i> Sống tỉnh thức</p>
  <p class="ntc-ghi"><a href="chung-nhan.html">Giấy phép hành nghề {GPHN}</a><br>Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa.</p>
</section></div>
"""


def nt_trang(i):
    """Trang riêng của gốc hoặc một nhánh."""
    x, n = NT_NHANH[i], len(NT_NHANH)
    phan = ''
    for ten, nhan, dung, nc, luu, hoc in x['phan']:
        muc = [('Thầy Nhơn dùng thế nào', dung), ('Nghiên cứu cho thấy', nc), ('Cần nhớ', luu), ('Đã học', hoc)]
        phan += (f'<article class="ntc-the ntc-the--{nhan}"><header>{f"<h2>{ten}</h2>" if ten else ""}<em>{NT_NHAN[nhan][0]}</em></header>'
                 '<dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in muc if b) + '</dl></article>')
    nhan = '<p>Không phải cách nào cũng có hiệu quả như nhau. Thầy Nhơn ghi rõ để bạn biết mà chọn.</p>' + ''.join(f'<p class="ntc-the--{k}"><em>{t}</em><br>{m}</p>' for k, (t, m) in NT_NHAN.items())
    nguon = '<p>Xem ngày 25/12/2026, tài liệu tiếng Anh. NCCIH là cơ quan y tế Hoa Kỳ về chăm sóc bổ trợ.</p><ul class="ds">' + ''.join(f'<li><a href="{NT_NGUON[k][1]}" target="_blank" rel="noopener">{NT_NGUON[k][0]}</a></li>' for k in x['nguon']) + '</ul>'
    ho_so = '' if i else f"""
<section class="ntc-muc ntc-muc--sang" id="ho-so"><div class="khung">
  <h2>Hồ sơ chuyên môn</h2>
  <ul class="ntc-hs">{''.join(f'<li><a href="chung-nhan.html#{neo}"><img src="assets/img/chung-nhan/{k}-640.webp" width="{_kich_cn(k)[0]}" height="{_kich_cn(k)[1]}" alt="" loading="lazy" decoding="async"><span><b>{t}</b><small>{m}</small></span></a></li>' for k, t, m, neo in NT_HO_SO)}</ul>
  <h2 style="margin-top:44px">Điều Thầy Nhơn luôn giữ</h2>
  {luoi_hinh(NT_GIU, 'lh--bon', 64)}
</div></section>"""
    ke = NT_NHANH[(i + 1) % n]
    return f"""
<div class="ntc">
<section class="ntc-tr khung"><span class="ntc-tr__anh ntc-tr__anh--{x['k']}">{_nt_anh(x, 'eager')}</span><div>
  <p class="ntc-tr__loai">{'Nền tảng cốt lõi' if not i else f'Nhánh {i} trong {n - 1}'}</p>
  <h1>{_nt_ten(x)}</h1>
  <p class="ntc-tr__en" lang="en">{x['en']}</p>
  <p class="ntc-tr__cau">{x['cau']}</p></div>
</section>
<section class="ntc-muc" style="padding-top:0"><div class="khung">
  {luoi_hinh(x['o'], f"ntc-lh ntc-lh--{len(x['o'])}", 64)}
  <div class="ntc-luoi ntc-luoi--{len(x['phan'])}">{phan}</div>
  {mo_them('Nhãn này nghĩa là gì?', nhan)}
  {mo_them('Nguồn tham khảo', nguon)}
</div></section>{ho_so}
<section class="ntc-muc{'' if not i else ' ntc-muc--sang'}"><div class="khung">
  <p class="ntc-nut"><a class="nut" href="{x['nut'][1]}">{x['nut'][0]}</a><a class="nut vien" href="nen-tang.html">Về sơ đồ cây</a></p>
  <a class="ntc-ke" href="nt-{ke['k']}.html"><small>Xem tiếp</small><b>{_nt_ten(ke)}</b>{_NT_MUI}</a>
  <p class="ntc-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""


# ---- Triết lý Nhân Y Đạo: cổng thứ nhất của trang chủ. Ba vòng Nhân · Y · Đạo theo tranh Thầy gửi 25/12/2026 ----
# nyd_tranh = trang tổng, mỗi phần của tranh là một nút mở trang riêng; dữ liệu ở NYT_PHAN, địa chỉ ở NYT_TRANG (cùng thứ tự).
# Tranh đã xóa chữ in sẵn bằng anh-goc/triet-ly/tach_hinh.py; chữ trên tranh là HTML, đặt theo tọa độ tranh gốc 1199×1312.
_nyt_toi = lambda x: re.sub(r'\b[Tt]ôi\b', 'Thầy Nhơn', x.replace('của tôi', 'của mình'))
_nyt_ds = lambda ds: '<ul class="ds">' + ''.join(f'<li>{x}</li>' for x in ds) + '</ul>'
# k, tên, nhãn nhỏ, dòng phụ, câu chính, [ô hình], (việc làm thử, [bước], lời dặn), [(phần mở thêm, ruột)], (nút, link)
NYT_PHAN = [
    dict(k='nhan', t='Nhân', loai='Vòng thứ nhất', phu='Con người là gốc', cau='Hiểu người để chăm sóc.',
         o=[('noi-chuyen', 'Hiểu mình – Hiểu người', 'Nghe trước, khuyên sau'), ('yeu-thuong', 'Tu dưỡng tâm lành', 'Bớt phán xét, thêm cảm thông'), ('nhom', 'Sống có trách nhiệm', 'Giữ mình, nghĩ đến người')],
         thu=('Lắng nghe một người thân', ['Cất điện thoại, ngồi xuống bên cạnh.', 'Hỏi: “Hôm nay trong người thế nào?”', 'Nghe hết câu. Chưa vội khuyên.'], ''),
         them=[], nut=('Đọc hành trình Thầy Nhơn', CC_TEN)),
    dict(k='y', t='Y', loai='Vòng thứ hai', phu='Tri thức & Kỹ thuật', cau='Hiểu y để hành nghề.',
         o=[('kinh-lac', 'Y học cổ truyền', 'Gốc của cách chăm sóc'), ('la', 'Phương pháp tự nhiên', 'Yoga, hơi thở, xoa bóp'), ('khien', 'Thực hành an toàn', 'Biết lúc nào nên dừng'), ('mot-vung', 'Ứng dụng phù hợp', 'Theo tuổi, sức, bệnh nền')],
         thu=('Trước khi tập một bài mới', ['Nhớ lại: mình có bệnh nền, đang mang thai hay mới mổ không? Có thì hỏi bác sĩ trước.', 'Làm nhẹ và chậm, vài phút thôi.', 'Đau tăng, chóng mặt, khó thở thì dừng ngay.'], ''),
         them=[], nut=('Xem nền tảng chuyên môn', 'nen-tang.html')),
    dict(k='dao', t='Đạo', loai='Vòng thứ ba', phu='Lối sống tỉnh thức', cau='Tu dưỡng để phụng sự.',
         o=[('nui', 'Thuận tự nhiên', 'Ăn ngủ theo nhịp ngày đêm'), ('thien', 'Giữ tâm an, cân bằng', 'Chậm lại khi thấy vội'), ('sach', 'Tu học và rèn luyện', 'Mỗi ngày một chút'), ('ban-tay', 'Phụng sự cuộc đời', 'Giúp trong sức mình')],
         thu=('Một phút ngồi yên', ['Ngồi thẳng lưng, thả lỏng hai vai.', 'Hít vào 4 giây, thở ra 6 giây.', 'Làm sáu nhịp, rồi ngồi yên thêm một chút.'], 'Chóng mặt thì thở lại bình thường.'),
         them=[], nut=('Tập thở bụng chậm', CN_BAI[0])),
    dict(k='y-duc', t='Y đức', loai='Nhân + Y', phu='Có nghề, có lòng', cau='Chuyên môn không thể thiếu đạo đức.',
         o=[('chap-tay', 'Trung thực', 'Biết nói biết, chưa biết nói chưa'), ('yeu-thuong', 'Tôn trọng', 'Bạn là người quyết định'), ('khien', 'Đúng phạm vi', 'Không hứa chữa khỏi'), ('khoa', 'Giữ kín', 'Chuyện của bạn, bạn cho mới kể')],
         thu=('Ba câu nên hỏi người chăm sóc bạn', ['“Anh chị có giấy phép hành nghề không?”', '“Sẽ làm gì, trong bao lâu, giá bao nhiêu?”', '“Khi nào thì tôi nên đi bác sĩ?”'], 'Hỏi như vậy là đúng, không phải là khó tính.'),
         them=[('Mười nguyên tắc Nhân Y Đạo', '<ol class="tl-muoi">' + ''.join(f'<li><b>{t}</b><span>{_nyt_toi(m)}</span></li>' for t, m in MUOI_NT) + '</ol>')], nut=('Xem giấy phép hành nghề', 'chung-nhan.html')),
    dict(k='phung-su', t='Phụng sự', loai='Nhân + Đạo', phu='Giúp người từ tâm lành', cau='Cho đi trong sức mình, không mong người mang ơn.',
         o=[('sen', 'Chăm sóc tại chùa', 'Cùng Tăng Ni và Phật tử'), ('giang-vien', 'Chia sẻ kiến thức', 'Để người nghe tự làm được'), ('chia-khoa', 'Không tạo lệ thuộc', 'Bạn tự chăm được mình')],
         thu=('Chăm một người trong nhà', ['Rót cho người ấy một ly nước ấm.', 'Xoa ấm hai tay, đặt nhẹ lên vai người ấy một lúc.', 'Hỏi: “Vậy có dễ chịu không?” Không thì thôi.'], 'Không ấn mạnh, không bẻ khớp.'),
         them=[], nut=('Xem nhật ký phụng sự', 'cd-nhat-ky.html')),
    dict(k='duong-sinh', t='Dưỡng sinh', loai='Y + Đạo', phu='Chăm mình mỗi ngày', cau='Giữ sức khi còn khỏe, đừng chờ đến lúc mệt.',
         o=[('com', 'Ăn vừa đủ', 'Đúng bữa, nhai chậm'), ('ngu', 'Ngủ đúng giờ', 'Tắt điện thoại sớm'), ('di-bo', 'Vận động vừa sức', 'Đều hơn là nhiều'), ('tho-bung', 'Thở chậm', 'Vài phút mỗi ngày')],
         thu=('Một ngày dưỡng sinh', [f'Sáng: <a href="{CN_BAI[2]}">đánh thức khớp</a>, 8 phút.', f'Giữa ngày: <a href="{CN_BAI[1]}">giãn cổ vai gáy</a>, 5 phút.', f'Tối: <a href="{CN_BAI[4]}">thả lỏng trước khi ngủ</a>, 7 phút.'], 'Bận thì chọn một bài là đủ.'),
         them=[], nut=('Xem cả năm bài tập', 'phap-lanh.html')),
    dict(k='tri-tue', t='Trí tuệ', loai='Hợp nhất Nhân – Y – Đạo', phu='Biết tự chăm sóc mình', cau='Đủ ba điều, mỗi người tự soi đường cho mình.',
         o=[('yeu-thuong', 'Có lòng nhân', 'Để biết trân trọng con người'), ('sach', 'Có tri thức', 'Để biết cách chăm sóc'), ('thien', 'Có tu dưỡng', 'Để biết soi lại chính mình')],
         thu=('Ba câu tự hỏi mỗi tối', ['Hôm nay cơ thể mình nói gì?', 'Mình đã nghe và chăm nó thế nào?', 'Ngày mai mình bớt đi một điều gì?'], ''),
         them=[('Nhân Y Đạo là gì?', '<p>Nhân Y Đạo là triết lý định hướng riêng của Thầy Nhơn, kết hợp hai phương diện:</p>' + _nyt_ds(['Xây dựng nhận thức và năng lực chăm sóc sức khỏe cho cộng đồng.', 'Bồi dưỡng tri thức, phẩm chất, y đức và trách nhiệm cho người hành nghề chăm sóc sức khỏe.']))],
         nut=('Hôm nay bạn cần gì?', 'bat-dau.html')),
    dict(k='ban-than', t='Với bản thân', loai='Ứng dụng trong đời sống', phu='Rèn thân – Dưỡng tâm – Khai mở trí tuệ', cau='Chăm mình trước, rồi mới chăm được người.',
         o=[('gian-co', 'Rèn thân', 'Tập nhẹ mỗi ngày'), ('thien', 'Dưỡng tâm', 'Ngồi yên, thở chậm'), ('sach', 'Khai mở trí tuệ', 'Đọc, học, tự soi lại')],
         thu=('Bắt đầu với năm phút', ['Chọn một bài ngắn, hợp với mình.', 'Tập cùng một giờ mỗi ngày.', 'Ghi lại một dòng: hôm nay thấy thế nào?'], ''),
         them=[], nut=('Chọn bài cho hôm nay', 'bat-dau.html')),
    dict(k='nghe-nghiep', t='Với nghề nghiệp', loai='Ứng dụng khi làm nghề', phu='Tri thức, tâm từ và y đức', cau='Làm nghề cũng là một con đường tu dưỡng chính mình.',
         o=[('sach', 'Tri thức', 'Học cả đời, làm có căn cứ'), ('yeu-thuong', 'Tâm từ', 'Thương người như người nhà'), ('khien', 'Y đức', 'Đúng phạm vi, đúng lời hứa')],
         thu=('Trước mỗi buổi chăm sóc', ['Rửa tay sạch, thở chậm ba nhịp.', 'Hỏi bệnh nền, chỗ đau, thuốc đang uống.', 'Nói rõ mình sắp làm gì và xin phép.'], 'Gặp dấu hiệu lạ thì dừng, khuyên người ấy đi khám.'),
         them=[('Những điều Nhân Y Đạo giữ gìn', _nyt_ds(NYD_CAM_KET)), ('Dành cho người học nghề', f'<p>{NYD_NHOM[1][1]}</p>')], nut=('Xem lớp đào tạo', 'dong-hanh.html#dao-tao')),
    dict(k='cong-dong', t='Với cộng đồng', loai='Ứng dụng khi sống cùng nhau', phu='Chia sẻ, hỗ trợ và phụng sự', cau='Một người biết cách, cả nhà cùng khỏe.',
         o=[('giang-vien', 'Chia sẻ kiến thức', 'Workshop, lớp ngắn'), ('nhom', 'Hỗ trợ', 'Cùng tập, cùng nhắc nhau'), ('ban-tay', 'Phụng sự', 'Chăm sóc tại chùa, đạo tràng')],
         thu=('Rủ một người cùng tập', ['Chọn một người: cha mẹ, bạn đời, hàng xóm.', f'Cùng làm một <a href="phap-lanh.html">bài ngắn</a>.', 'Hẹn nhau tập lại vào ngày mai.'], ''),
         them=[('Nhân Y Đạo dành cho cộng đồng', f'<p>{NYD_NHOM[0][1]}</p>')], nut=('Xem các buổi đã làm', 'dong-hanh.html'))]
assert [x['k'] for x in NYT_PHAN] == [k for k, _ in NYT_TRANG]
# vùng bấm trên tranh (x, y, rộng, cao), dòng phụ xuống dòng trên điện thoại, các ý nhỏ (chỉ máy tính)
_TL_VUNG = {'nhan': ((432, 300, 342, 218), 'Con người là gốc', ['Hiểu mình – Hiểu người', 'Tu dưỡng tâm lành', 'Sống có trách nhiệm']),
            'y': ((166, 545, 296, 330), 'Tri thức <br>&amp; Kỹ thuật', ['Y học cổ truyền', 'Phương pháp tự nhiên', 'Thực hành an toàn', 'Ứng dụng phù hợp']),
            'dao': ((742, 545, 296, 330), 'Lối sống <br>tỉnh thức', ['Thuận tự nhiên', 'Giữ tâm an, cân bằng', 'Tu học và rèn luyện', 'Phụng sự cuộc đời']),
            'y-duc': ((396, 508, 138, 134), 'Nhân + Y', []), 'phung-su': ((674, 508, 138, 134), 'Nhân + Đạo', []), 'duong-sinh': ((506, 784, 190, 138), 'Y + Đạo', []),
            'tri-tue': ((485, 552, 232, 232), 'Hợp nhất <br>Nhân – Y – Đạo', [])}


def _tl_vong(x):
    (a, b, c, d), phu, y = _TL_VUNG[x['k']]
    ten = x['t'].replace(' ', ' <br>') if x['k'] == 'phung-su' else x['t']
    return (f'<li><a class="tl-o tl-o--{x["k"]}" href="tl-{x["k"]}.html" style="--x:{a};--y:{b};--w:{c};--h:{d}"><b>{ten}</b><span>{phu}</span>'
            + (f'<ul>{"".join(f"<li>{i}</li>" for i in y)}</ul>{_NT_MUI}' if y else '') + '</a></li>')


_TL_IC = {'ban-than': '<circle cx="24" cy="14" r="8"/><path d="M7 42c0-11 7-17 17-17s17 6 17 17z"/>', 'nghe-nghiep': '<rect x="5" y="14" width="38" height="27" rx="4"/><path d="M17 14V8h14v6M5 26h38M24 23v6"/>',
          'cong-dong': '<circle cx="24" cy="14" r="7"/><path d="M11 41c0-10 5-16 13-16s13 6 13 16zM12 24a6 6 0 1 1 1-11M36 24a6 6 0 1 0-1-11M8 38H3c0-7 3-11 8-12M40 38h5c0-7-3-11-8-12"/>'}
_TL_GT = {'ban-than': ('Rèn thân – Dưỡng tâm <br>Khai mở trí tuệ', (170, 1010, 262, 156)), 'nghe-nghiep': ('Làm nghề bằng tri thức, <br>tâm từ và y đức', (468, 1010, 262, 156)), 'cong-dong': ('Chia sẻ kiến thức, <br>hỗ trợ và phụng sự', (772, 1010, 262, 156))}
nyd_tranh = f"""
<div class="ntc tl">
<section class="tl-tranh" aria-labelledby="tl-ten">
  <h1 id="tl-ten" class="an">Triết lý Nhân Y Đạo</h1>
  <p class="tl-phu">Con người – Tri thức – Lối sống hòa hợp</p>
  <p class="tl-dan">Làm nghề cũng là một con đường tu dưỡng chính mình.</p>
  <nav aria-label="Ba vòng Nhân, Y, Đạo"><ul class="tl-vong">{''.join(map(_tl_vong, NYT_PHAN[:7]))}</ul></nav>
  <p class="ntc-cham tl-cham">{_vn_ic('<path d="M18 26V10a4 4 0 0 1 8 0v12l10 3c3 1 4 3 4 6l-2 11H20L10 31c-2-3 2-6 5-4zM11 13a11 11 0 0 1 22 0"/>')}Chạm vào phần bạn muốn đọc</p>
  <h2 class="tl-gt__ten">Giá trị ứng dụng <br>trong đời sống &amp; nghề nghiệp</h2>
  <ul class="tl-gt">{''.join(f'<li><a class="tl-g" href="tl-{x["k"]}.html" style="--x:{v[0]};--y:{v[1]};--w:{v[2]};--h:{v[3]}">{_vn_ic(_TL_IC[x["k"]])}<span><b>{x["t"]}</b><small>{m}</small></span>{_NT_MUI}</a></li>' for x in NYT_PHAN[7:] for m, v in [_TL_GT[x["k"]]])}</ul>
  <p class="tl-ket">Hiểu mình · Biết chăm sóc · Sống tỉnh thức</p>
</section>
<p class="ntc-ghi tl-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa.</p>
</div>
"""


def tl_trang(i):
    """Trang riêng của một phần trong tranh Triết lý: hình, một câu, vài ý, một việc làm thử."""
    x, ke = NYT_PHAN[i], NYT_PHAN[(i + 1) % len(NYT_PHAN)]
    viec, buoc, dan = x['thu']
    return f"""
<div class="ntc">
<section class="ntc-tr khung"><span class="ntc-tr__anh tl-tr__anh"><img src="assets/img/triet-ly/{x['k']}.webp" width="400" height="400" alt="" decoding="async"></span><div>
  <p class="ntc-tr__loai">{x['loai']}</p>
  <h1>{x['t']}</h1>
  <p class="ntc-tr__en">{x['phu']}</p>
  <p class="ntc-tr__cau">{x['cau']}</p></div>
</section>
<section class="ntc-muc" style="padding-top:0"><div class="khung">
  {luoi_hinh(x['o'], f"ntc-lh ntc-lh--{len(x['o'])}", 64)}
  <article class="ntc-the tl-thu"><p class="ntc-tr__loai">Làm thử hôm nay</p><h2>{viec}</h2>
    <ol>{''.join(f'<li><span>{b}</span></li>' for b in buoc)}</ol>{f'<p class="tl-thu__dan">{dan}</p>' if dan else ''}</article>
  {''.join(mo_them(a, b) for a, b in x['them'])}
</div></section>
<section class="ntc-muc ntc-muc--sang"><div class="khung">
  <p class="ntc-nut"><a class="nut" href="{x['nut'][1]}">{x['nut'][0]}</a><a class="nut vien" href="nyd-gt.html">Về tranh Nhân Y Đạo</a></p>
  <a class="ntc-ke" href="tl-{ke['k']}.html"><small>Xem tiếp</small><b>{ke['t']}</b>{_NT_MUI}</a>
  <p class="ntc-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""


# ---- Chăm sóc & Dưỡng sinh /cham-soc-duong-sinh/ (Thầy gửi tranh 25/12/2026): cây cầu tre nối hai bờ, bờ trái Thầy Nhơn chăm sóc, bờ phải sản phẩm tự dùng ở nhà.
# Mỗi ô là một nút mở trang chi tiết riêng cd_trang(). Giá lấy từ GIA_DV và SP_CHON, không viết lại ở đây.
# Cảnh giữa tách từ tranh Thầy (anh-goc/cham-soc-duong-sinh/tach_hinh.py); hai cổng dùng ảnh thật.
_cd_gia = {t: (g, tg) for t, g, tg, _ in GIA_DV}
_cd_sp = {k: g for k, _, _, g in SP_CHON}
_cd_luu = lambda phan, so: next(n for t, n in phan if t.startswith(so))
_CD_BAO = luoi_hinh(HD_BAO, 'ntc-lh ntc-lh--6', 56)
CD_PHAN = [
    dict(k='cham-soc-toan-than', t='Chăm sóc toàn thân', hinh='toan-than', gia=_cd_gia['Chăm sóc toàn thân'][0], kem=_cd_gia['Chăm sóc toàn thân'][1], loai='Thầy Nhơn chăm sóc trực tiếp',
         cau='Đả thông kinh lạc bằng đôi tay, thả lỏng từ đầu tới chân.', o_ten='Một buổi gồm gì?', o=BUOI_GOM,
         buoc=('Buổi chăm sóc diễn ra thế nào', ['Bạn kể, Thầy Nhơn lắng nghe và kiểm tra. Phần này miễn phí.', 'Bạn đồng ý rồi mới bắt đầu, và mới tính phí.', 'Cuối buổi, Thầy Nhơn chỉ bạn vài việc tự làm ở nhà.']),
         luu='', them=[('Muốn giữ sức lâu dài?', f'<p>Gói 12 buổi toàn thân, mỗi tháng một buổi, <b>{GOI_DK[1]}</b> mỗi buổi. <a href="cham-soc.html#gia-goi">Xem gói 12 buổi</a></p>')]),
    dict(k='cham-soc-mot-vung', t='Chăm sóc một vùng', hinh='mot-vung', gia=_cd_gia['Chăm sóc một vùng'][0], kem=_cd_gia['Chăm sóc một vùng'][1], loai='Thầy Nhơn chăm sóc trực tiếp',
         cau='Bạn chọn chỗ mỏi nhất, Thầy Nhơn tập trung vào chỗ ấy.', o_ten='Bạn mỏi ở đâu?', o=[('mot-vung', 'Cổ, vai, gáy', ''), ('dau-lung', 'Lưng, thắt lưng', ''), ('dau-goi', 'Gối, chân', '')],
         buoc=('Buổi chăm sóc diễn ra thế nào', ['Bạn chỉ chỗ mỏi. Thầy Nhơn hỏi thêm và kiểm tra, miễn phí.', 'Bạn đồng ý rồi mới bắt đầu, và mới tính phí.', 'Cuối buổi, Thầy Nhơn chỉ bạn cách tự xoa, tự giãn ở nhà.']),
         luu='', them=[]),
    dict(k='ngam-chan', t='Ngâm chân', hinh='ngam-chan', gia=_cd_gia['Ngâm chân'][0], kem=_cd_gia['Ngâm chân'][1], loai='Thầy Nhơn chăm sóc trực tiếp',
         cau='Ngâm chân ấm với lá tự nhiên, để đôi chân và cả người được nghỉ.', o_ten='Vì sao nhiều người thích?', o=[('la', 'Lá tự nhiên', ''), ('nuoc-am', 'Nước ấm vừa', ''), ('thu-gian', 'Thả lỏng', '')],
         buoc=('Dùng riêng hay dùng kèm?', ['Bạn có thể đến chỉ để ngâm chân.', 'Hoặc ngâm chân cùng buổi xoa bóp. Tiền ngâm chân tính riêng.']),
         luu='Tiểu đường, chân tê, chân có vết thương: xin báo trước. Chân tê khó nhận ra nước quá nóng.', them=[]),
    dict(k='xong-hoi', t='Xông hơi', hinh='xong-hoi', gia=_cd_gia['Xông hơi'][0], kem=_cd_gia['Xông hơi'][1], loai='Thầy Nhơn chăm sóc trực tiếp',
         cau='Xông lá tự nhiên, làm ấm người và thư giãn.', o_ten='Khi xông, bạn nhớ', o=[('la', 'Lá tự nhiên', ''), ('nuoc-am', 'Uống nước ấm', ''), ('khan', 'Lau khô, giữ ấm', '')],
         buoc=('Dùng riêng hay dùng kèm?', ['Bạn có thể đến chỉ để xông hơi.', 'Hoặc xông cùng buổi xoa bóp. Tiền xông tính riêng.', 'Thấy chóng mặt, khó chịu thì báo ngay và dừng lại.']),
         luu='Đang mang thai, có bệnh tim mạch hoặc huyết áp, đang sốt: xin báo trước, đừng tự xông.', them=[]),
    dict(k='ruou-xoa-bop', t='Rượu xoa bóp', anh='ruou', gia=_cd_sp['ruou-xoa-bop'], kem='chai xịt 100 ml', loai='Sản phẩm dưỡng sinh', phu='Cốt Lạc Dưỡng Sinh',
         cau='Xoa ngoài da ở chỗ hay mỏi, sau khi lao động hoặc ngồi lâu.', o_ten='Cần biết', o=[('ban-tay', 'Chỉ dùng ngoài da', ''), ('nuoc-ngot', 'Không uống', '', True), ('dong-ho', '2–3 lần mỗi ngày', 'Theo nhãn')],
         buoc=('Cách dùng', ['Rửa sạch, lau khô chỗ da cần xoa.', 'Lắc đều chai.', 'Xịt vừa đủ, xoa nhẹ bằng lòng bàn tay.', 'Để khô tự nhiên, rửa tay, đậy kín nắp.']),
         ky=_cd_luu(CL_PHAN, '5.'), them=[('Đọc bài đầy đủ', _sp_toan([x for x in CL_PHAN if x[0][:2] not in ('4.', '5.')]))]),
    dict(k='duong-mia-thao-duoc', t='Đường mía thảo dược', anh='duong-mia', gia=_cd_sp['duong-mia'], kem='túi 1 kg', loai='Sản phẩm dưỡng sinh', phu='Nhà Trúc',
         cau='Làm từ mật mía, gừng, Hà thủ ô, vỏ sò và muối biển thô.', o_ten='Cần biết', o=[('nuoc-am', 'Pha nước nóng', ''), ('da-lanh', 'Cất ngăn mát', ''), ('dong-ho', 'Hạn 6 tháng', '')],
         buoc=('Cách dùng', ['Cho 2–3 viên vào cốc.', 'Rót nước nóng, khuấy đều.', 'Dùng theo nhãn, không tự tăng lượng.']),
         ky=_cd_luu(DM_PHAN, '4.'), them=[('Đọc bài đầy đủ', _sp_toan([x for x in DM_PHAN if x[0][:2] not in ('3.', '4.')]))]),
    dict(k='siro-atiso-do', t='Siro Atiso đỏ', anh='siro', gia=_cd_sp['atiso-do'], kem='hũ 500 g', loai='Sản phẩm dưỡng sinh', phu='Nhà Trúc, làm thủ công',
         cau='Làm từ hoa Atiso đỏ, đường mía thô và muối thô. Vị chua thanh.', o_ten='Cần biết', o=[('ban-tay', 'Làm thủ công', ''), ('nuoc-am', 'Pha với nước', ''), ('nuoc-ngot', 'Có đường', 'Dùng vừa phải')],
         buoc=('Cách pha', ['Múc một ít siro vào ly.', 'Thêm nước lọc hoặc nước ấm, khuấy đều.', 'Thích thì thêm lát chanh hoặc lá bạc hà.']),
         ky=_cd_luu(AT_PHAN, '5.'), them=[('Đọc bài đầy đủ', _sp_toan([x for x in AT_PHAN if x[0][:2] not in ('3.', '5.')]))]),
    dict(k='sach-duong-sinh', t='Sách dưỡng sinh', anh='', hinh='sach', gia='Hỏi qua Zalo', kem='sách của Thầy Nhơn', loai='Sách', phu='Âm dương Yoga trị liệu ứng dụng',
         cau='Cuốn sách đầu tay của Thầy Nhơn. Âm dương của Y học cổ truyền gặp Yoga trị liệu.', o_ten='Trong sách nói về', o=[('am-duong', 'Âm dương', 'Y học cổ truyền'), ('gian-co', 'Yoga trị liệu', 'Tập theo sức mình'), ('nha', 'Ứng dụng', 'Trong đời sống')],
         buoc=None, luu='Sách để học và hiểu cơ thể mình. Đang có bệnh, xin hỏi thầy thuốc trước khi tập theo.', them=[])]
assert [x['k'] for x in CD_PHAN] == [k for k, _ in CD_TRANG]


def _cd_nut(x):
    """Một ô trên trang Chăm sóc & Dưỡng sinh: hình nhỏ, tên, giá, mũi tên; cả ô bấm được."""
    h = f'<img src="assets/img/cham-soc-duong-sinh/{x["anh"]}-nho.webp" width="120" height="120" alt="" decoding="async">' if x.get('anh') else hinh(x['hinh'], 60)
    return f'<li><a class="cd-o" href="cd-{x["k"]}.html"><span class="cd-o__hinh">{h}</span><span class="cd-o__chu"><b>{x["t"].replace("Sách ", "Sách <br class=cd-br>")}</b><em>{x["gia"].replace("Hỏi qua", "Hỏi")}</em></span>{_NT_MUI}</a></li>'


CD_GOI_Y = [('dau-lung', 'Đau mỏi, căng cơ', 'Chăm sóc trực tiếp', 'cd-cham-soc-mot-vung.html'), ('thu-gian', 'Cần phục hồi, thư giãn sâu', 'Dịch vụ kết hợp', 'cham-soc.html#gia'),
            ('nha', 'Muốn chủ động tự chăm sóc', 'Bài tập tại nhà', 'phap-lanh.html'), ('nhom', 'Duy trì sức khỏe lâu dài', 'Gói đồng hành', 'cham-soc.html#gia-goi')]
cham_soc_duong_sinh = f"""
<div class="ntc cd">
<section class="cd-canh" aria-labelledby="cd-ten">
  <header class="cd-dau"><h1 id="cd-ten">Chăm sóc <br class="cd-br">&amp; Dưỡng sinh</h1><p>Từ đôi tay Thầy, đến sự tự chăm sóc của bạn</p></header>
  <p class="cd-vong"><span>Hiểu mình <br>Biết chăm sóc <br>Sống tỉnh thức</span></p>
  <section class="cd-cong cd-cong--trai" aria-labelledby="cd-t"><div class="cd-cong__dau">{_vn_ic('<path d="M24 30c-9-6-11-11-8-15 3-3 7-1 8 2 1-3 5-5 8-2 3 4 1 9-8 15zM4 24l9 9c3 3 5 5 6 9M44 24l-9 9c-3 3-5 5-6 9M4 24v8l9 10M44 24v8l-9 10"/>')}
    <h2 id="cd-t">Thầy Nhơn chăm sóc trực tiếp</h2><p>Khi bạn cần được hỗ trợ chuyên sâu</p></div>
    <img class="cd-cong__anh" src="assets/img/cham-soc-duong-sinh/tay-thay.webp" width="760" height="606" alt="Thầy Nhơn đang xoa bóp lưng cho học viên" decoding="async">
    <ul>{''.join(map(_cd_nut, CD_PHAN[:4]))}</ul>
    <a class="cd-nut cd-nut--xanh" href="dat-lich.html">Đặt lịch với Thầy Nhơn</a></section>
  <section class="cd-cong cd-cong--phai" aria-labelledby="cd-p"><div class="cd-cong__dau">{_vn_ic('<path d="M6 24h36c0 9-5 15-11 17H17C11 39 6 33 6 24zM22 24 34 7M27 17c-8 1-13-3-14-10 8-1 13 3 14 10z"/>')}
    <h2 id="cd-p">Sản phẩm dưỡng sinh tại nhà</h2><p>Bạn chủ động chăm mình mỗi ngày</p></div>
    <img class="cd-cong__anh" src="assets/img/cham-soc-duong-sinh/san-pham.webp" width="760" height="606" alt="Rượu xoa bóp Cốt Lạc Dưỡng Sinh, đường mía thảo dược và siro Atiso đỏ Nhà Trúc" decoding="async">
    <ul>{''.join(map(_cd_nut, CD_PHAN[4:]))}</ul>
    <a class="cd-nut cd-nut--vang" href="sk-san-pham.html">Khám phá sản phẩm</a></section>
  <a class="cd-cau" href="suc-khoe-tu-than.html"><span>Học cách <br>Tự chăm sóc {_NT_MUI}</span></a>
</section>
<section class="cd-duoi khung">
  <h2>Gợi ý lựa chọn cho bạn</h2>
  <ul class="cd-goi">{''.join(f'<li><a href="{h}">{hinh(i, 56)}<b>{t}</b><span>{m}</span></a></li>' for i, t, m, h in CD_GOI_Y)}</ul>
  <div class="cd-nho"><h2>Xin báo trước, nếu bạn</h2><p>Mang thai, có bệnh tim, huyết áp, tiểu đường, hoặc đang uống thuốc. Khi đó hãy hỏi trước khi đặt lịch và trước khi dùng sản phẩm.</p>
    <p><a href="cham-soc.html#bao-truoc">Khi nào nên dời lịch</a><a href="phap-lanh/an-toan.html">Khi nào cần đi khám</a></p></div>
  <p class="cd-ps">Người có hoàn cảnh khó khăn: <b>miễn phí</b>. Quý Tăng Ni: <b>tùy hỷ</b>. <a href="{ZALO}" target="_blank" rel="noopener">Nhắn riêng Thầy Nhơn</a></p>
  <ul class="cd-bon"><li>An toàn</li><li>Tự nhiên</li><li>Phù hợp thể trạng</li><li>Đồng hành lâu dài</li></ul>
  <p class="ntc-ghi">Sản phẩm không phải là thuốc. Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa.</p>
</section>
</div>
"""


def cd_trang(i):
    """Trang chi tiết một dịch vụ hoặc sản phẩm: hình, giá, cần biết gì, cách dùng, lưu ý an toàn (luôn hiện), nút đặt lịch hoặc hỏi mua."""
    x, dv = CD_PHAN[i], i < 4
    nhom = CD_PHAN[:4] if dv else CD_PHAN[4:]
    anh = (bia_sach() if x['k'] == 'sach-duong-sinh' else f'<span class="ntc-tr__anh"><img src="assets/img/cham-soc-duong-sinh/{x["anh"]}.webp" width="400" height="400" alt="{x["t"]}" decoding="async"></span>' if x.get('anh')
           else f'<span class="ntc-tr__anh cd-tr__hinh">{hinh(x["hinh"], 160)}</span>')
    nut = '<a class="nut" href="dat-lich.html">Đặt lịch chăm sóc</a>' if dv else f'<a class="nut" href="{ZALO}" target="_blank" rel="noopener">Hỏi mua qua Zalo</a>'
    buoc = f'<article class="ntc-the tl-thu"><h2>{x["buoc"][0]}</h2><ol>{"".join(f"<li><span>{b}</span></li>" for b in x["buoc"][1])}</ol></article>' if x['buoc'] else ''
    luu = f'<p class="cd-luu">{x["luu"]}</p>' if x.get('luu') else ''
    if dv:
        luu += f'<h2 class="cd-h2">Báo trước, nếu bạn</h2>{_CD_BAO}<p class="cd-doi">Đang sốt, có vết thương hở, chỗ sưng nóng đỏ: <a href="cham-soc.html#bao-truoc">dời lịch và đi khám trước</a>.</p>'
    elif x.get('ky'):
        luu += f'<article class="ntc-the cd-ky"><h2>Đọc trước khi dùng</h2>{x["ky"]}</article>'
    return f"""
<div class="ntc cd-trang">
<section class="ntc-tr khung">{anh}<div>
  <p class="ntc-tr__loai">{x['loai']}</p>
  <h1>{x['t']}</h1>{f'<p class="ntc-tr__en">{x["phu"]}</p>' if x.get('phu') else ''}
  <p class="cd-gia"><b>{x['gia']}</b><span>{x['kem']}</span></p>
  <p class="ntc-tr__cau">{x['cau']}</p>
  <p class="cd-mua">{nut}</p>{'' if dv or not x.get('anh') else '<p class="cd-tra">Chuyển khoản, hoặc nhận hàng rồi trả tiền.</p>'}</div>
</section>
<section class="ntc-muc" style="padding-top:0"><div class="khung">
  <h2 class="cd-h2">{x['o_ten']}</h2>
  {luoi_hinh(x['o'], f"ntc-lh ntc-lh--{len(x['o'])}", 64)}
  {buoc}
  {luu}
  {''.join(mo_them(a, b) for a, b in x['them'])}
</div></section>
<section class="ntc-muc ntc-muc--sang"><div class="khung">
  <h2>{'Dịch vụ khác' if dv else 'Sản phẩm khác'}</h2>
  <ul class="cd-khac">{''.join(_cd_nut(y) for y in nhom if y is not x)}</ul>
  <p class="ntc-nut">{nut}<a class="nut vien" href="cham-soc-duong-sinh.html">Về Chăm sóc &amp; Dưỡng sinh</a></p>
  <p class="ntc-ghi">{'' if dv else 'Không phải là thuốc. '}Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""


# ---- Sức khỏe tự thân /suc-khoe-tu-than/ (Thầy duyệt bản đồ 25/12/2026): "bánh xe sức khỏe" năm trụ cột, trụ cột nào cũng đi qua ba vòng Thân, Tâm, Trí.
# Trang tổng quan: chưa nói triệu chứng, chưa đi sâu từng trụ cột (để các trang sau). Chạm một trụ cột thì bánh xe quay đưa trụ cột ấy lên đỉnh, khung dưới đổi chữ (main.js, [data-bx]).
# k, tên đủ, tên ngắn trên bánh xe, hình, Thân, Tâm, Trí, việc làm thử hôm nay
TT_TRU = [  # thứ tự Thầy nêu 26/12/2026: hơi thở mở đầu, đi hết vòng lại trở về hơi thở
    ('hoi-tho', 'Hơi thở', 'Hơi thở', 'tho-bung', 'Cảm nhận hơi thở ở bụng hoặc ở cánh mũi.', 'Tâm đi lạc thì đưa về, lòng dần lắng xuống.', 'Nhận ra mình đang căng hay đang yên.', 'Nhận ra ba hơi thở, không cần sửa gì.'),
    ('van-dong', 'Vận động', 'Vận động', 'vung-tay', 'Khớp linh hoạt, gân cơ mềm dẻo.', 'Tập trong niềm vui, không ganh đua.', 'Biết sức mình, biết lúc cần nghỉ.', f'Sáng mai, <a href="{CN_BAI[2]}">đánh thức các khớp</a>, 8 phút.'),
    ('an-uong', 'Ăn uống', 'Ăn uống', 'com', 'Ăn vừa đủ, dễ tiêu, hợp với cơ thể.', 'Ăn chậm, biết ơn, không ăn vì buồn hay vội.', 'Hiểu món nào hợp với mình, lúc nào nên dừng.', 'Bữa tới, cất điện thoại và nhai chậm lại.'),
    ('duong-sinh', 'Tự dưỡng sinh', 'Dưỡng sinh', 'ngam-chan', 'Ngủ nghỉ điều độ, tự xoa bóp, ngâm chân.', 'Cho mình được chậm lại, biết thương thân.', 'Sống thuận ngày đêm và bốn mùa.', f'Tối nay, <a href="{CN_BAI[4]}">thả lỏng trước khi ngủ</a>, 7 phút.'),
    ('tam-hon', 'Hàm dưỡng tâm hồn', 'Tâm hồn', 'thien', 'Nét mặt, bờ vai được buông lỏng.', 'Ngồi thiền, biết ơn, buông xả.', 'Thấy rõ điều gì thật sự quan trọng.', 'Tối nay, ngồi yên và nhớ lại ba điều mình biết ơn.')]
TT_CO_TRANG = {'hoi-tho': ('st-hoi-tho.html', 'Đi sâu vào Hơi thở'), 'duong-sinh': (CDT_TEN, 'Học chín động tác buổi sáng')}  # trụ cột đã có trang: khung trên bánh xe hiện nút mở
TT_NHIP = 'Lúc đầu, mỗi tuần chăm một trụ cột, còn hơi thở thì mỗi ngày. Về sau, cả năm hòa vào nhau.'  # Thầy Nhơn chốt 26/12/2026
_BX_BA = [('than', 'Thân', 'Cơ thể'), ('tam', 'Tâm', 'Cảm xúc'), ('tri', 'Trí', 'Hiểu biết')]


def _bx_diem(r, i):
    a = math.radians(-90 + 72 * i)
    return round(300 + r * math.cos(a), 1), round(300 + r * math.sin(a), 1)


_bx_svg = ('<svg class="bx__ve" viewBox="0 0 600 600" aria-hidden="true"><defs><linearGradient id="bx-v" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FBE9B4"/><stop offset=".5" stop-color="#C08F35"/><stop offset="1" stop-color="#F6DC97"/></linearGradient></defs>'
           '<circle cx="300" cy="300" r="222" fill="none" stroke="#6E501B" stroke-width="20"/><circle cx="300" cy="300" r="222" fill="none" stroke="url(#bx-v)" stroke-width="15"/>'
           '<circle cx="300" cy="300" r="158" class="bx__v-than"/><circle cx="300" cy="300" r="124" class="bx__v-tam"/><circle cx="300" cy="300" r="91" class="bx__v-tri"/>'
           + ''.join('<line x1="{}" y1="{}" x2="{}" y2="{}" stroke="url(#bx-v)" stroke-width="7"/>'.format(*_bx_diem(56, i), *(v + .01 for v in _bx_diem(222, i))) for i in range(5))
           + ''.join('<circle cx="{}" cy="{}" r="8" class="bx__c-{}"/>'.format(*_bx_diem(r, i), k) for i in range(5) for r, k in ((136, 'than'), (107.5, 'tam'), (75, 'tri'))) + '</svg>')
_bx_nut = ''.join('<button type="button" role="tab" id="{0}-nut" aria-controls="{0}" aria-selected="{1}"{2} aria-label="{3}" style="left:{4}%;top:{5}%"><span>{6}<b>{7}</b></span></button>'.format(
    k, 'false' if i else 'true', ' tabindex="-1"' if i else '', ten, *(round(v / 6, 2) for v in _bx_diem(222, i)), hinh(h, 60).replace(' loading="lazy"', ''), ngan) for i, (k, ten, ngan, h, *_) in enumerate(TT_TRU))
_bx_o = ''.join(f'<article class="bx__o" role="tabpanel" id="{k}" aria-labelledby="{k}-nut"><h2>{ten}</h2><dl>'
                + ''.join(f'<div class="bx__d bx__d--{b}"><dt>{n}</dt><dd>{c}</dd></div>' for (b, n, _), c in zip(_BX_BA, ba)) + f'</dl><p class="bx__thu"><b>Làm thử:</b> {thu}</p>' + (f'<p class="bx__mo"><a class="nut" href="{TT_CO_TRANG[k][0]}">{TT_CO_TRANG[k][1]}</a></p>' if k in TT_CO_TRANG else '') + '</article>'
                for k, ten, _, _, *ba, thu in TT_TRU)
# hai bánh xe nhỏ: tròn đều và méo (chỉ lo một góc)
_bx_nho = lambda d, r: ('<svg viewBox="0 0 200 150" aria-hidden="true"><path d="M8 134H192" stroke="#C5D1C0" stroke-width="3" stroke-linecap="round"/><g>'
                        f'<path d="{d}" fill="#17402F" stroke="#E3C47F" stroke-width="9" stroke-linejoin="round"/>'
                        + ''.join('<line x1="100" y1="76" x2="{:.1f}" y2="{:.1f}" stroke="#E3C47F" stroke-width="5"/>'.format(100 + x * math.cos(math.radians(-90 + 72 * i)), 76 + x * math.sin(math.radians(-90 + 72 * i))) for i, x in enumerate(r))
                        + '<circle cx="100" cy="76" r="10" fill="#F3DDAB"/></g></svg>')
_bx_tron = _bx_nho('M100 22a54 54 0 1 1 0 108a54 54 0 1 1 0-108z', [52] * 5)
_bx_meo = _bx_nho('M100 20C124 20 118 58 130 66C142 74 132 96 122 106C110 116 84 124 72 114C60 104 84 84 74 72C66 60 76 20 100 20z', [54, 30, 36, 44, 26])
suc_khoe_tu_than = f"""
<div class="ntc bx-trang">
<section class="bx-dau khung" aria-labelledby="bx-ten">
  <h1 id="bx-ten">Sức khỏe tự thân</h1>
  <p class="bx-dau__phu">Năm việc chăm mình mỗi ngày. <br>Việc nào cũng có đủ Thân, Tâm, Trí.</p>
  <ul class="bx-ba">{''.join(f'<li class="bx-ba--{k}"><b>{t}</b><span>{m}</span></li>' for k, t, m in _BX_BA)}</ul>
  <div class="bx" data-bx>
    <div class="bx__xe">
      <div class="bx__quay">{_bx_svg}<div role="tablist" aria-label="Năm trụ cột">{_bx_nut}</div></div>
      <p class="bx__tam"><span>Sức khỏe <br>tỉnh thức</span></p>
      <p class="bx__nhan" aria-hidden="true"><i>Thân</i><i>Tâm</i><i>Trí</i></p>
    </div>
    <div class="bx__khung"><p class="bx__moi">Chạm vào một trụ cột trên bánh xe</p>{_bx_o}</div>
  </div>
</section>
<section class="ntc-muc ntc-muc--sang" aria-labelledby="bx-lk"><div class="khung">
  <h2 id="bx-lk">Thân, Tâm, Trí không tách rời</h2>
  <ul class="bx-vong"><li><b>Khi một phần mệt</b><span>Thân mệt thì tâm dễ bực. Tâm bực thì trí khó sáng. Trí chưa sáng, ta lại chọn điều làm thân mệt thêm.</span></li>
  <li><b>Khi một phần được chăm</b><span>Thân nhẹ thì tâm dễ yên. Tâm yên thì trí sáng ra. Trí sáng, ta biết chọn điều lành cho thân.</span></li></ul>
  <p class="bx-ket">Thấy và chăm cả ba phần cùng lúc, đó là <b>sức khỏe tỉnh thức</b>.</p>
</div></section>
<section class="ntc-muc" aria-labelledby="bx-ds"><div class="khung">
  <h2 id="bx-ds">Vì sao phải chăm đủ cả năm?</h2>
  <div class="bx-hai"><figure class="bx-hai--tron">{_bx_tron}<figcaption><b>Chăm đồng bộ</b>Bánh xe tròn, lăn êm.</figcaption></figure>
  <figure class="bx-hai--meo">{_bx_meo}<figcaption><b>Chỉ lo một góc</b>Bánh xe méo, đi đường nào cũng xóc.</figcaption></figure></div>
  <p class="bx-dan">Cơ thể là sự hòa hợp của nhiều yếu tố. Chăm góc này mà bỏ góc kia, chúng <b>tương khắc</b> và kéo nhau lại:</p>
  {luoi_hinh([('com', 'Món ăn lành', 'nhưng ăn trong lúc giận'), ('di-bo', 'Tập rất siêng', 'nhưng đêm nào cũng thiếu ngủ'), ('thuoc', 'Uống thuốc đều', 'nhưng nếp sống không đổi')], 'ntc-lh ntc-lh--3', 60)}
  <p class="cd-luu">Đang uống thuốc theo toa thì vẫn uống đều. Nếp sống lành đi cùng với điều trị, không thay cho điều trị.</p>
</div></section>
<section class="ntc-muc ntc-muc--sang"><div class="khung">
  <h2>Bắt đầu bằng hơi thở, <br>trở về với hơi thở</h2>
  <ol class="bx-duong">{''.join(f'<li>{hinh(h, 44)}<b>{ngan.replace(" ", " <br>")}</b></li>' for _, _, ngan, h, *_ in TT_TRU + TT_TRU[:1])}</ol>
  <p class="bx-ket">{TT_NHIP}</p>
  <p class="ntc-nut"><a class="nut" href="st-hoi-tho.html">Bắt đầu từ hơi thở</a><a class="nut vien" href="phap-lanh.html">Năm bài tập miễn phí</a></p>
  <p class="ntc-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""


# ---- Trụ cột 1 · Hơi thở /suc-khoe-tu-than/hoi-tho/ (Thầy giao 26/12/2026): mỗi trụ cột đi cùng một nhịp
# điểm chạm → mở ba lớp Thân, Tâm, Trí (nhìn từ ngoài vào trong, không bỏ lớp nào) → cột mốc tự nhận biết. Trang trụ cột sau dùng lại tt_ba_lop().
# (nhãn thẻ, dòng nhỏ, câu hỏi hoặc việc làm, lời dẫn, [(người đọc chọn, lời đáp)])
# Thầy Nhơn dặn 26/12/2026: người mới chọn bụng HOẶC cánh mũi, chỗ nào dễ cảm nhận thì theo; trang này CHỈ QUAN SÁT, không điều chỉnh hơi thở. Bài có nhịp, có đếm thuộc phần "Luyện hơi thở" riêng.
HT_LOP = [
    ('Chạm', 'Điểm chạm', 'Bạn dễ nhận ra hơi thở ở đâu?', 'Ngồi hoặc nằm cho thoải mái. Thử cả hai, chỗ nào rõ hơn thì theo chỗ đó.', [
        ('Ở bụng', 'Đặt một tay lên bụng. Để ý bụng phồng lên, rồi xẹp xuống. Theo dõi vài hơi thở như vậy.'),
        ('Ở cánh mũi', 'Đặt tâm ý ngay cánh mũi. Nghe hơi thở đi vào, rồi đi ra. Theo dõi vài hơi thở như vậy.')]),
    ('Thân', 'Lớp ngoài · cảm thấy gì?', 'Hơi thở đang ra sao?', '', [
        ('Ngắn, gấp', 'Biết nó đang ngắn là đủ. Không cần kéo dài ra.'),
        ('Dài, êm', 'Biết nó đang dài là đủ. Không cần cố giữ.'),
        ('Lúc này lúc khác', 'Cứ để nó đổi. Bạn chỉ ngồi nhìn, như nhìn sóng ra vào.'),
        ('Chưa cảm nhận được', 'Đổi chỗ: đang ở bụng thì thử cánh mũi, đang ở mũi thì thử bụng.')]),
    ('Tâm', 'Lớp giữa · đang mang cảm xúc gì?', 'Trong lòng đang thế nào?', '', [
        ('Đang vội, đang lo', 'Gọi thầm tên nó: “À, mình đang lo.” Rồi đưa tâm trở về với hơi thở.'),
        ('Buồn, nặng lòng', 'Không cần đuổi nỗi buồn đi. Hơi thở vẫn ở cạnh bạn, như một người bạn ngồi bên.'),
        ('Nghĩ lan man', 'Ai cũng vậy. Nhận ra mình vừa đi lạc, là đã trở về rồi.'),
        ('Đang yên', 'Nhớ lấy cảm giác này. Lần sau lòng động, bạn đã biết đường quay về.')]),
    ('Trí', 'Lớp trong · hiểu ra điều gì?', 'Bạn vừa nhận ra điều gì?', '', [
        ('Hơi thở đổi theo lòng', 'Lo thì gấp, yên thì êm. Từ nay, hơi thở sẽ báo cho bạn biết lòng mình.'),
        ('Mình hay muốn điều khiển', 'Thấy được vậy là quý. Buông ra một chút, hơi thở tự biết đường đi.'),
        ('Chưa thấy gì rõ', 'Cũng là một điều đã thấy. Mai ngồi lại, không cần vội.')]),
    ('Mốc', 'Cột mốc', 'Bạn tự biết mình đã đi tới đâu', '', [])]
HT_MOC = ['Biết mình dễ cảm nhận ở bụng hay ở cánh mũi.', 'Nhận ra hơi thở đang ngắn hay dài, gấp hay êm.', 'Tâm đi lạc, biết đưa về với hơi thở.']


def tt_ba_lop(lop, moc, nut, hinh_cham):
    """Bài đi vào ba lớp: thẻ bước + hình ba lớp vỏ mở dần (main.js, [data-lop]). Tắt JavaScript thì hiện đủ năm khung."""
    n = len(lop)
    the = ''.join(f'<button type="button" role="tab" id="lop-{i}-nut" aria-controls="lop-{i}" aria-selected="{"false" if i else "true"}"{" tabindex=-1" if i else ""}>{x[0]}</button>' for i, x in enumerate(lop))
    vo = ''.join(f'<i class="lv lv--{k} lv--trai"></i><i class="lv lv--{k} lv--phai"></i><b class="lv__ten lv__ten--{k}">{t}</b>' for k, t, _ in _BX_BA)
    o = ''
    for i, (_, nho, hoi, dan, chon) in enumerate(lop):
        ruot = f'<p>{dan}</p>' if dan else ''
        if chon:
            ruot += f'<p class="lop__goi">{"Chạm để thử:" if not i else "Chạm vào điều gần với bạn nhất:"}</p><div class="lop__chon">' + ''.join(f'<details name="lop-{i}"><summary>{a}</summary><p>{b}</p></details>' for a, b in chon) + '</div>'
        if i == n - 1:
            ruot += '<ul class="lop__moc">' + ''.join(f'<li>{x}</li>' for x in moc) + f'</ul><p>Chưa tới cũng không sao. Mai lại ngồi với hơi thở.</p><p class="ntc-nut">{nut}</p>'
        else:
            ruot += f'<p class="lop__toi"><button type="button" class="nut" data-lop-toi>{["Vào lớp Thân", "Vào lớp Tâm", "Vào lớp Trí", "Xem cột mốc"][i]}</button></p>'
        o += f'<article class="lop__o" role="tabpanel" id="lop-{i}" aria-labelledby="lop-{i}-nut"><p class="ntc-tr__loai">{nho}</p><h3>{hoi}</h3>{ruot}</article>'
    return (f'<div class="lop" data-lop data-b="0"><div class="lop__the" role="tablist" aria-label="Năm bước đi vào hơi thở">{the}</div>'
            f'<div class="lop__hinh" aria-hidden="true"><div class="lop__tho"><i class="lv__loi"></i>{vo}<span class="lop__tay">{hinh(hinh_cham, 96)}</span></div></div><div class="lop__khung">{o}</div></div>')


HT_SOI = [('tho-bung', 'Hơi thở', 'Mở đầu ngày: nhận ra vài hơi thở trước khi rời giường.'), ('vung-tay', 'Vận động', 'Hơi thở báo cho biết lúc nào mình đang quá sức.'), ('com', 'Ăn uống', 'Trước khi cầm đũa, nhận ra một hơi thở.'),
          ('ngam-chan', 'Tự dưỡng sinh', 'Khi xoa bóp, ngâm chân, để ý hơi thở vào ra.'), ('thien', 'Hàm dưỡng tâm hồn', 'Ngồi yên, có hơi thở làm bạn.'), ('tho-bung', 'Trở về hơi thở', 'Khép lại ngày: nhận ra vài hơi thở trước khi ngủ.')]
hoi_tho_tru = f"""
<div class="ntc bx-trang ht-tru">
<section class="ntc-tr khung"><span class="ntc-tr__anh cd-tr__hinh">{hinh('tho-bung', 160)}</span><div>
  <p class="ntc-tr__loai">Trụ cột thứ nhất</p>
  <h1>Hơi thở</h1>
  <p class="ntc-tr__en">Khởi đầu, và cũng là nơi trở về</p>
  <p class="ntc-tr__cau">Hơi thở lúc nào cũng ở đó, chờ ta nhận ra. Vì vậy, ta bắt đầu từ đây.</p></div>
</section>
<section class="ntc-muc ntc-muc--sang ht-tru__lop" id="ba-lop" aria-labelledby="ht-bl"><div class="khung">
  <h2 id="ht-bl">Đi vào ba lớp của hơi thở</h2>
  <p class="ht-nhac"><b>Chỉ quan sát, không điều chỉnh.</b> Hơi thở thế nào, cứ để như thế.</p>
  {tt_ba_lop(HT_LOP, HT_MOC, '<a class="nut" href="#ht-tuan">Xem một tuần với hơi thở</a>', 'tho-bung')}
</div></section>
<section class="ntc-muc" aria-labelledby="ht-soi"><div class="khung">
  <h2 id="ht-soi">Hơi thở đi cùng cả năm trụ cột</h2>
  <ol class="ht-soi">{''.join(f'<li><span>{hinh(h, 52)}</span><div><b>{t}</b><p>{m}</p></div></li>' for h, t, m in HT_SOI)}</ol>
  <p class="bx-ket">Lúc đầu, mỗi tuần chăm một trụ cột. Tập lâu, năm trụ cột hòa vào nhau, không còn riêng lẻ nữa.</p>
</div></section>
<section class="ntc-muc ntc-muc--sang" aria-labelledby="ht-tuan"><div class="khung">
  <h2 id="ht-tuan">Một tuần với hơi thở</h2>
  <p class="bx-ket">Mỗi ngày ba lần, mỗi lần chừng một phút, chỉ ngồi nhìn hơi thở.</p>
  {luoi_hinh([('sang-som', 'Mới thức dậy', 'Khi còn nằm'), ('com', 'Trước bữa trưa', 'Khi đã ngồi vào bàn'), ('trang', 'Trước khi ngủ', 'Khi đã nằm yên')], 'ntc-lh ntc-lh--3', 60)}
  <p class="bx-ket">Cuối tuần, xem lại ba cột mốc ở trên. Thấy một điều đã khác là đủ.</p>
</div></section>
<section class="ntc-muc" aria-labelledby="ht-at"><div class="khung">
  <h2 id="ht-at">Thở sao cho an toàn</h2>
  {luoi_hinh([('ngung-tho', 'Không ép, không nín thở', '', True), ('met', 'Chóng mặt thì nghỉ', ''), ('kham', 'Khó thở, đau ngực: đi khám', '')], 'ntc-lh ntc-lh--3', 60)}
  <p class="cd-luu">Nếu càng để ý hơi thở càng thấy lo, hãy mở mắt, nhìn quanh phòng và làm việc khác. Hôm khác thử lại, hoặc để ý hai bàn chân trên sàn.</p>
  {mo_them('Vì sao chỉ ngồi nhìn hơi thở?', '<p>Hơi thở đang diễn ra ngay lúc này. Để tâm vào đó là có mặt với chính mình. Càng cố chỉnh, người càng dễ căng.</p><p><b>Nghiên cứu:</b> Thiền và chánh niệm, trong đó có quan sát hơi thở, có thể giúp bớt căng thẳng, ngủ ngon hơn. Nhiều nghiên cứu còn nhỏ, chưa thể nói chắc.</p>'
           f'<p>Nguồn tiếng Anh: <a href="{NT_NGUON["thien"][1]}" target="_blank" rel="noopener">{NT_NGUON["thien"][0]}</a></p>')}
  {mo_them('Khi nào thì luyện thở có nhịp?', f'<p>Khi việc ngồi nhìn hơi thở đã quen. Luyện thở có nhịp, có đếm là một phần riêng. Bạn có thể làm quen với bài <a href="{CN_BAI[0]}">thở bụng chậm, 4 phút</a>.</p>')}
  <p class="ntc-nut ht-tru__cuoi"><a class="nut" href="suc-khoe-tu-than.html">Về bánh xe sức khỏe</a></p>
  <p class="ntc-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""


# ---- Bài học "Chín động tác buổi sáng" (Thầy Nhơn gửi bài 29/12/2026, dặn tinh chỉnh thành bài tự dưỡng sinh tại nhà), thuộc trụ cột Tự dưỡng sinh.
# Bài gốc là bài nói dài; ở đây soạn lại gọn, bỏ câu khẳng định công dụng và tuổi thọ truyền tụng. Thẻ chọn dùng chung [data-lop] trong main.js, CSS .cdt cuối style.css.
# THẦY NHƠN DẶN 31/12/2026: giữ đúng từ gốc trong bài Thầy gửi (tên động tác, số lần, cách làm), chỉ đổi câu công dụng chưa hợp chuẩn y tế và thêm lời dặn an toàn.
# hình, tên, dòng phụ, tư thế, số lần, [bước], [lưu ý], Theo Đông y, Ngày nay
CDT = [
    ('chai-toc', 'Chải tóc', 'Chăm sóc da đầu, thư giãn vùng đầu', 'Ngồi', '3–5 phút',
     ['Dùng lược gỗ hoặc lược sừng được gia công nhẵn.', 'Chải từ đường chân tóc phía trước trán, chải dần ra phía sau đến vùng gáy.', 'Chải từ phía trên hai tai lên đỉnh đầu. Chải từ từ, không vội vàng, thả lỏng cơ thể.'],
     'Dùng lực vừa phải, không gây đau. Chải quá mạnh, da đầu có thể bị trầy xước. Da đầu đang trầy, viêm thì nghỉ.',
     '“Đầu là nơi hội tụ của các kinh dương”. Lược đi qua những vùng huyệt vị như Bách Hội, Tứ Thần Thông, Thái Dương và Phong Trì. Tóc là phần dư của huyết, được nuôi dưỡng nhờ huyết dịch.',
     'Động tác này có thể giúp thư giãn da đầu và tạo cảm giác dễ chịu. Chải tóc cũng hỗ trợ phân bố dầu tự nhiên trên tóc và giúp tóc bớt rối.'),
    ('duong-mat', 'Dưỡng mắt', 'Vận động mắt và làm ấm nhẹ nhàng vùng mắt', 'Ngồi', '8 vòng mỗi chiều',
     ['<b>Xoay nhãn cầu:</b> mở hai mắt, nhìn thẳng, từ từ xoay theo chiều kim đồng hồ 8 vòng, rồi ngược chiều kim đồng hồ 8 vòng.', '<b>Nhắm mắt dưỡng thần:</b> nhắm mắt lại, nghỉ ngơi trong giây lát.', 'Xoa hai lòng bàn tay vào nhau cho nóng lên, nhẹ nhàng đặt lên hai mắt đang nhắm, giữ khoảng 1–2 phút.'],
     'Không ấn hoặc đè lên nhãn cầu, không cố ép mắt đến mức gây đau. Rửa tay trước, tháo kính áp tròng. Mới mổ mắt, đau mắt thì hỏi bác sĩ.',
     '“Can khai khiếu ra mắt”. Can tàng huyết, mắt cần huyết để được nuôi dưỡng. Trong lòng bàn tay có huyệt Lao Cung, thuộc kinh Tâm Bào.',
     'Từ sáng đến tối, đôi mắt gần như không có thời gian nghỉ vì điện thoại, TV và máy tính. Chườm ấm đúng cách có thể giúp giảm một số triệu chứng khô mắt, nhưng hơi ấm bàn tay chưa đủ nóng để thay cho chườm ấm bác sĩ dặn.'),
    ('go-rang', 'Gõ răng', 'Động tác dưỡng sinh truyền thống dành cho răng và vùng miệng', 'Ngồi', '36 lần + 36 lần',
     ['Toàn thân thả lỏng, hai môi khép nhẹ.', 'Gõ răng hàm, tức những chiếc răng nghiền thức ăn ở hai bên, 36 lần.', 'Gõ răng cửa, hai hàm răng cửa trên và dưới chạm nhẹ vào nhau, 36 lần. Nhịp điệu đều đặn.'],
     'Răng đang đau, lung lay hoặc có vấn đề về khớp hàm, không nên cố thực hiện. Có răng giả, trồng răng thì bỏ qua.',
     '“Thận chủ cốt, răng là phần dư của xương”. Nước bọt tiết ra khi gõ răng được gọi là ngọc dịch.',
     'Điều quan trọng nhất vẫn là giữ vệ sinh răng miệng, đánh răng đúng cách và khám nha khoa định kỳ. Gõ răng không thể thay thế những việc ấy.'),
    ('ngoc-dich', 'Nuốt ngọc dịch', 'Dưỡng nước bọt, duy trì độ ẩm trong khoang miệng', 'Ngồi', '3 ngụm nhỏ',
     ['Khép miệng lại, đầu lưỡi chạm nhẹ vào vòm miệng trên.', 'Từ từ dùng lưỡi khuấy động trong khoang miệng, di chuyển quanh mặt trong và mặt ngoài của răng.', 'Khi lượng nước bọt đã đủ, chia thành ba ngụm nhỏ và từ từ nuốt xuống.'],
     'Tâm trí nên được thả lỏng, chỉ chú ý vào động tác nuốt. Hay bị sặc, khó nuốt thì bỏ qua. Khô miệng kéo dài nên đi khám.',
     '“Ngọc” thể hiện sự quý giá, “dịch” chỉ chất lỏng. Nước bọt là một trong những dịch thể của cơ thể, có mối liên hệ với Tỳ và Thận, không nên tùy tiện nhổ bỏ.',
     'Nước bọt chứa enzyme amylase hỗ trợ tiêu hóa tinh bột, cùng nhiều thành phần giúp bảo vệ khoang miệng, duy trì độ ẩm. Nuốt nước bọt không chữa bệnh Tỳ Vị, không thay điều trị tiêu hóa.'),
    ('trong-troi', 'Đánh trống trời', 'Minh Thiên Cổ: bịt tai và gõ nhẹ vùng phía sau đầu', 'Ngồi', '36 lần',
     ['Dùng lòng bàn tay của hai tay bịt nhẹ hai tai, các ngón tay đặt tự nhiên ở phía sau đầu.', 'Dùng ngón trỏ và ngón giữa nhẹ nhàng gõ vào vùng xương phía sau đầu, khoảng 36 lần. Âm thanh vang lên giống như tiếng trống.', 'Từ từ buông hai tay ra, cảm nhận sự thay đổi. Có thể lặp lại khoảng ba lần.'],
     'Ù tai kéo dài, đột ngột giảm thính lực, chóng mặt hoặc đau tai, cần đi khám để tìm nguyên nhân. Chảy mủ tai, thủng màng nhĩ thì không làm.',
     '“Thận khai khiếu ra tai”. Vùng phía sau đầu còn được người xưa liên hệ với huyệt Phong Trì và huyệt Não Hộ.',
     'Một số người cảm thấy đầu óc thư thái và tỉnh táo hơn. Minh Thiên Cổ là một động tác dưỡng sinh, không phải phương pháp điều trị bệnh lý về tai.'),
    ('xoa-mat', 'Xoa mặt khô', 'Massage nhẹ nhàng, thư giãn các cơ mặt', 'Ngồi', '10–20 lần',
     ['Xoa hai lòng bàn tay vào nhau cho nóng lên.', 'Dùng lòng bàn tay ấm bắt đầu từ trán, men theo hai bên sống mũi đẩy xuống dưới đến cằm.', 'Từ cằm đẩy lên hai bên má đến vị trí huyệt Thái Dương. Xuống rồi lên là một lần, lặp lại khoảng 10–20 lần.'],
     'Quanh mắt cần dùng lực thật nhẹ, tránh ấn trực tiếp lên nhãn cầu. Da đang viêm, trầy, nổi mụn mủ thì nghỉ.',
     'Sắc khí trên khuôn mặt có liên quan đến tình trạng khí huyết lưu thông. Có thể xoa nhẹ thêm vài lần ở Toản Trúc, Nghinh Hương và Thái Dương.',
     'Ban ngày nhiều người vô thức nhíu mày, nghiến chặt răng. Một lượt xoa mặt khô có thể giúp các cơ được thả lỏng và tạo cảm giác thư thái.'),
    ('xoay-co', 'Xoay cổ, lắc đầu', 'Vận động nhẹ nhàng vùng cổ', 'Ngồi hoặc đứng', '10 lần mỗi hướng',
     ['Ngồi thẳng hoặc đứng, thả lỏng vùng cổ, không gồng cứng.', 'Từ từ xoay đầu sang bên trái, dừng lại khoảng 2–3 giây rồi trở về. Tiếp theo, xoay sang bên phải. Mỗi bên khoảng 10 lần.', 'Từ từ ngửa đầu ra phía sau, mắt nhìn lên trần nhà, dừng 2–3 giây. Sau đó cúi đầu xuống, đưa cằm lại gần ngực. Mỗi hướng khoảng 10 lần nếu cảm thấy thoải mái.'],
     'Tất cả đều phải chậm rãi, không giật mạnh đầu, không cố xoay đến giới hạn, không xoay tròn cả vòng. Đau, chóng mặt, tê tay: dừng lại. Có bệnh cột sống cổ: hỏi bác sĩ trước.',
     'Các kinh dương và mạch Đốc đều đi qua cổ gáy để lên đầu.',
     'Cúi đầu nhìn điện thoại lâu khiến các cơ vùng cổ chịu áp lực liên tục. Vận động nhẹ nhàng có thể giúp thư giãn cơ cổ và vai. Đây không phải là phương pháp điều trị các bệnh lý cột sống cổ.'),
    ('xoay-hong', 'Xoay vùng thắt lưng', 'Giúp vùng lưng và eo được vận động', 'Đứng', '30 lượt + 8 vòng',
     ['Đứng thẳng, hai chân mở rộng bằng vai, đầu gối hơi cong. Hai tay buông tự nhiên hoặc chống vào thắt lưng.', 'Dùng vùng thắt lưng dẫn động phần thân giữa lắc sang bên trái, rồi sang bên phải. Khoảng 30 lượt.', 'Hai tay chống vào thắt lưng, xoay tròn theo chiều kim đồng hồ 8 vòng, sau đó có thể đổi chiều nếu cảm thấy phù hợp.'],
     'Biên độ không cần quá lớn, đau hoặc khó chịu thì dừng lại. Dễ mất thăng bằng thì vịn tường hoặc lưng ghế. Đang đau lưng cấp, thoát vị đĩa đệm, loãng xương: hỏi bác sĩ trước.',
     'Thắt lưng là phủ của thận. Thận khí giống như bộ rễ của một cái cây, rễ bám sâu thì cây đứng vững. Hai bên thắt lưng có huyệt Thận Du.',
     'Các cơ ở hai bên thắt lưng liên tục co lại rồi giãn ra. Bạn có thể cảm thấy vùng thắt lưng ấm lên.'),
    ('xoa-bung', 'Xoa bụng', 'Massage nhẹ nhàng vùng bụng, hỗ trợ thư giãn', 'Nằm', '5–10 phút',
     ['Nằm trên giường, hai chân co tự nhiên. Hai lòng bàn tay chồng lên nhau: nam giới tay trái ở dưới, nữ giới tay phải ở dưới.', 'Lấy rốn làm trung tâm, từ từ xoa bụng theo chiều kim đồng hồ. Ban đầu xoa phạm vi nhỏ quanh rốn.', 'Từ từ mở rộng đến toàn bộ vùng bụng: trên đến bờ dưới xương sườn, dưới đến vùng trên xương mu, hai bên đến vùng hông.'],
     'Lực nhẹ nhàng, đều đặn, không ấn sâu. Đợi ít nhất một giờ sau bữa ăn. Mới phẫu thuật bụng, đang mang thai, có bệnh lý tiêu hóa hoặc đau bụng không rõ nguyên nhân: không tự ý xoa.',
     'Tỳ Vị được xem là gốc của hậu thiên và là nguồn sinh hóa khí huyết. Tám phương pháp trước như khơi thông đường ống, xoa bụng là chăm sóc nguồn nước.',
     'Chiều kim đồng hồ đi theo hướng của đại tràng. Xoa bụng có thể hỗ trợ thư giãn và tạo cảm giác dễ chịu. Không nên xem đây là phương pháp điều trị táo bón hoặc các bệnh lý đường ruột.')]
CDT_NHO = ['3–5 phút', '8 + 8 vòng', '36 lần', '3 ngụm nhỏ', '36 lần', '10–20 lần', '10 lần', '30 lượt', '5–10 phút']


def cdt_anh(i, chu=True):
    """Hình cắt từ tranh Thầy Nhơn gửi 31/12/2026 (anh-goc/chin-dong-tac). Số 5: tranh vẽ day gáy, khác cách làm trong bài (úp tay lên tai) nên dùng hình vẽ."""
    if i == 5:
        return f'<img class="cdt__ve" src="assets/img/hinh/{CDT[4][0]}.svg" alt="{CDT[4][1] if chu else ""}" width="300" height="340">'
    return f'<img src="assets/img/chin-dong-tac/{i}.webp" alt="{CDT[i - 1][1] if chu else ""}" width="300" height="340">'


def cdt_bai():
    n = len(CDT)
    the = ''.join(f'<button type="button" role="tab" id="lop-{i}-nut" aria-controls="lop-{i}" aria-selected="{"false" if i else "true"}"{" tabindex=-1" if i else ""}>'
                  f'<span class="cdt__anh">{cdt_anh(i + 1, False)}<i>{i + 1}</i></span><b>{x[1]}</b><small>{m}</small></button>' for i, (x, m) in enumerate(zip(CDT, CDT_NHO)))
    the += f'<button type="button" role="tab" id="lop-{n}-nut" aria-controls="lop-{n}" aria-selected="false" tabindex="-1" class="cdt__nghi"><img src="assets/img/chin-dong-tac/ngoi-yen.webp" alt="" width="136" height="110"><b>Khép lại buổi tập</b><small>Ngồi yên, nhận ra vài hơi thở</small></button>'
    ve = '<a class="cdt__ve-luoi" href="#bai-tap">Xem lại cả chín hình</a>'
    o = ''
    for i, (h, ten, phu, tu_the, lau, buoc, luu, xua, nay) in enumerate(CDT):
        toi = f'Tiếp: {CDT[i + 1][1]}' if i < n - 1 else 'Khép lại buổi tập'
        o += f"""<article class="lop__o cdt__o" role="tabpanel" id="lop-{i}" aria-labelledby="lop-{i}-nut">
  <div class="cdt__dau"><span class="cdt__hinh">{cdt_anh(i + 1)}</span><div><p class="cdt__nhan">{i + 1}/{n} · {tu_the} · {lau}</p><h3>{ten}</h3><p>{phu}</p></div></div>
  <ol class="cdt__buoc">{''.join(f'<li>{b}</li>' for b in buoc)}</ol>
  <p class="cdt__luu"><b>Lưu ý:</b> {luu}</p>
  {mo_them('Vì sao có động tác này?', f'<p><b>Theo Đông y:</b> {xua}</p><p><b>Hiểu theo ngày nay:</b> {nay}</p>')}
  <p class="lop__toi"><button type="button" class="nut" data-lop-toi>{toi}</button>{ve}</p></article>"""
    o += f"""<article class="lop__o cdt__o" role="tabpanel" id="lop-{n}" aria-labelledby="lop-{n}-nut">
  <div class="cdt__dau"><span class="cdt__hinh"><img src="assets/img/chin-dong-tac/ngoi-yen.webp" alt="Người ngồi yên đón nắng sớm" width="300" height="243"></span><div><p class="cdt__nhan">Khép lại</p><h3>Ngồi yên, nhận ra vài hơi thở</h3><p>Chỉ quan sát, không điều chỉnh.</p></div></div>
  <dl class="cdt__ba"><div class="bx__d bx__d--than"><dt>Thân</dt><dd>Chỗ nào vừa ấm lên, nhẹ đi?</dd></div><div class="bx__d bx__d--tam"><dt>Tâm</dt><dd>Lòng đang yên, hay còn vội?</dd></div><div class="bx__d bx__d--tri"><dt>Trí</dt><dd>Động tác nào hợp với mình nhất?</dd></div></dl>
  <p>Không cần trả lời cho đúng. Nhận ra là đủ. Chúc bạn một ngày an lành.</p><p class="lop__toi">{ve}</p></article>"""
    return f'<div class="lop cdt" data-lop><div class="lop__the" role="tablist" aria-label="Chọn động tác">{the}</div><div class="lop__khung">{o}</div></div>'


CDT_MO_TA = 'Chín động tác dưỡng sinh buổi sáng, 15–20 phút, có hình từng bước: chải tóc, dưỡng mắt, xoa mặt, xoay cổ, xoa bụng. Tự làm tại nhà, kèm lưu ý an toàn.'
chin_dong_tac = f"""
<div class="ntc bx-trang ht-tru cdt-trang">
<section class="cdt-bia" aria-labelledby="cdt-ten">
  <picture><source media="(max-width:899px)" srcset="assets/img/chin-dong-tac/bia-sang-dt.webp" width="882" height="836"><img src="assets/img/chin-dong-tac/bia-sang.webp" alt="Buổi sáng trong lành: người ngồi xếp bằng, dang rộng hai tay đón nắng bên hiên gỗ, ấm trà và hoa sen" width="1798" height="660" fetchpriority="high"></picture>
  <div class="cdt-bia__chu"><p class="cdt-bia__nhan">Tự dưỡng sinh tại nhà</p>
    <h1 id="cdt-ten"><span class="cdt-bia__9" aria-hidden="true">9</span><span class="an-chu">Chín </span><span class="cdt-bia__ten">động tác <em>dưỡng sinh buổi sáng</em></span></h1>
    <ul><li>{hinh('dong-ho', 26)}15–20 phút</li><li>{hinh('nha', 26)}Làm tại nhà</li><li>{hinh('ban-tay', 26)}Dễ thực hành</li></ul>
    <p>Chỉ cần đôi bàn tay và một chiếc lược. Làm chậm, nhẹ, vừa sức mình.</p></div>
</section>
<section class="ntc-muc ntc-muc--sang ht-tru__lop" id="bai-tap" aria-labelledby="cdt-lam"><div class="khung">
  <h2 id="cdt-lam">Chạm vào hình để tập</h2>
  {cdt_bai()}
  <h2 class="cdt-loi" id="loi-ich">Giá trị lợi ích</h2>
  {luoi_hinh([('sang-som', 'Tinh thần tỉnh táo', ''), ('mau', 'Dưỡng khí huyết', ''), ('khien', 'Cải thiện sức đề kháng', ''), ('thu-gian', 'Thư giãn cơ thể', ''), ('sen', 'Giữ thân tâm an hòa', '')], 'ntc-lh cdt-loi__luoi', 60)}
  <p class="bx-ket">Có được nhờ tập đều, ngủ đủ, ăn uống lành. Mỗi người mỗi khác.</p>
</div></section>
<section class="ntc-muc" aria-labelledby="cdt-moi"><div class="khung">
  <h2 id="cdt-moi">Quan trọng nhất là sự kiên trì</h2>
  <p class="bx-ket">Không cần phải vội vàng. Hãy thực hiện nhẹ nhàng và điều chỉnh theo khả năng của bản thân.</p>
  <p class="bx-ket">Hãy bắt đầu từ sáng mai. Mỗi ngày dành một chút thời gian cho bản thân.</p>
</div></section>
<section class="ntc-muc ntc-muc--sang" aria-labelledby="cdt-at"><div class="khung">
  <h2 id="cdt-at">Tập sao cho an toàn</h2>
  {luoi_hinh([('ngat', 'Đau, chóng mặt: dừng', ''), ('thai', 'Mang thai, mới mổ: hỏi trước', ''), ('thuoc', 'Đang uống thuốc: vẫn uống đều', '')], 'ntc-lh ntc-lh--3', 60)}
  <p class="cd-luu">Chín phương pháp này là phương pháp dưỡng sinh, chăm sóc sức khỏe, không phải phương pháp điều trị bệnh. Đã mắc một bệnh lý rõ ràng, bạn nhất định phải đi khám bác sĩ trước, rồi thực hiện trong phạm vi được bác sĩ cho phép.</p>
  {mo_them('Chín động tác này từ đâu mà có?', '<p><b>Tôn Tư Mạc</b>, vị danh y thời nhà Đường, được hậu thế tôn xưng là Dược Vương, tác giả <i>Thiên Kim Yếu Phương</i> và <i>Thiên Kim Dực Phương</i>. Các nhà dưỡng sinh đời sau đã tổng hợp những ghi chép và phương pháp được truyền lại, hình thành một hệ thống các động tác thường được gọi là <b>Cửu Thường Pháp Dưỡng Sinh</b>.</p><p>Người giỏi dưỡng sinh là người biết chăm sóc cơ thể từ khi bệnh chưa phát sinh.</p>')}
  {mo_them('Nguồn đã đối chiếu', '<p>Xoa bụng và táo bón: <a href="https://www.aafp.org/afp/2026/0100/fpin-hda-abdnominal-massage-functional-constipation" target="_blank" rel="noopener">Hội Bác sĩ gia đình Hoa Kỳ</a>. Khi nào không nên xoa bụng: <a href="https://www.uhleicester.nhs.uk/wp-content/uploads/2025/06/1300_052022-Massaging-your-tummy-to-help-ease-constipation.pdf" target="_blank" rel="noopener">Bệnh viện Leicester, Anh</a>. Chườm ấm mắt: <a href="https://www.college-optometrists.org/professional-development/college-journals/acuity/all-issues/spring-2025/eye-compresses-hot-vs-cold" target="_blank" rel="noopener">Hội Khúc xạ nhãn khoa Anh</a>. Các trang bằng tiếng Anh.</p>')}
  <p class="ntc-nut ht-tru__cuoi"><a class="nut" href="suc-khoe-tu-than.html">Về bánh xe sức khỏe</a><a class="nut vien" href="st-hoi-tho.html">Quan sát hơi thở</a></p>
  {nut_tuong_tac('Bài học có ích cho bạn?')}
  <p class="ntc-ghi">Không thay thế việc thăm khám, chẩn đoán và điều trị y khoa. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
</div></section>
</div>
"""



# ================= SỰ KIỆN /su-kien/<slug>/ (đặc tả Thầy gửi 30/12/2026) =================
# Khuôn dùng chung cho mọi sự kiện: mỗi sự kiện là MỘT tệp noi-dung/su-kien/<slug>.json. build.py sinh trang, tệp lịch .ics, dữ liệu cho máy chủ
# (worker/su-kien-du-lieu.js) và thẻ ở trang chủ. Ảnh, mã QR: anh-goc/su-kien/xuat.py. JS: site/assets/su-kien.js. CSS .skn cuối style.css.
# Trạng thái trước, trong, sau tự đổi theo bat_dau, ket_thuc. Xong lễ: điền tong_ket [{"tieu_de","duong","anh"}] trong tệp json.
SKN_DS = sorted((json.loads(_f.read_text(encoding='utf-8')) for _f in (pathlib.Path(__file__).parent / 'noi-dung/su-kien').glob('*.json')), key=lambda e: e['bat_dau'])
SKN = {f"su-kien-{e['slug']}.html": e for e in SKN_DS}
for _k, _e in SKN.items():
    _d = f"su-kien/{_e['slug']}/"
    DUONG[_k], TEN_DUONG[_d], CHA_RIENG[_d] = _d, _e['ten_ngan'], 'cong-viec/'
    CN_GIU.add(_k)
# Thầy 31/12/2026: trang chính gói trong một màn hình, chi tiết mở từng trang riêng.
SKN_MUC = {'y-nghia': ('Ý nghĩa', 'yeu-thuong', 'Ý nghĩa buổi lễ'), 'lich-trinh': ('Lịch trình', 'lich', 'Lịch trình buổi lễ'), 'dia-diem': ('Địa điểm', 'ban-do', 'Địa điểm và đường đi'),
           'loi-moi': ('Lời mời', 'noi-chuyen', 'Lời mời từ Thầy Nhơn'), 'dang-ky': ('Đăng ký', 'tot-nghiep', 'Xác nhận tham dự'), 'nhin-lai': ('Nhìn lại', 'nhom', 'Nhìn lại buổi lễ')}
SKN_CON = {f"su-kien-{e['slug']}--{m}.html": (e, m) for e in SKN_DS for m in SKN_MUC if m != 'nhin-lai' or e['tong_ket']}
for _k, (_e, _m) in SKN_CON.items():
    _d = f"su-kien/{_e['slug']}/{_m}/"
    DUONG[_k], TEN_DUONG[_d], CHA_RIENG[_d] = _d, SKN_MUC[_m][0], f"su-kien/{_e['slug']}/"
    CN_GIU.add(_k)
CHUYEN_THEM['le-tot-nghiep/'] = 'su-kien/le-tot-nghiep-2027/'  # địa chỉ đầu tiên, đã chia sẻ ngày 30/12/2026
(pathlib.Path(__file__).parent / 'worker/su-kien-du-lieu.js').write_text('// Tự sinh từ noi-dung/su-kien/*.json, đừng sửa tay.\nexport const SU_KIEN = ' + json.dumps({e['ma']: {
    'ten': f"{e['ten_ngan']} {e['ngay_ngan']}", 'tien_to': e['tien_to'], 'han': e['han'], 'ket_thuc': e['ket_thuc'], 'doi_tuong': e['doi_tuong'],
    'hoat_dong': {h['ma']: h['ngan'] for h in e['hoat_dong']}, 'duoc_moi': {h['ma']: h['duoc_moi'] for h in e['hoat_dong'] if h.get('duoc_moi')}} for e in SKN_DS}, ensure_ascii=False, indent=1) + ';\n', encoding='utf-8')


def skn_ics(e):
    utc = lambda s: __import__('datetime').datetime.fromisoformat(s).astimezone(__import__('datetime').timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    thoat = lambda s: s.replace('\\', '\\\\').replace(',', '\\,').replace(';', '\\;').replace('\n', '\\n')
    dong = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//nguyenquynhon.com//Su kien//VI', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT', f"UID:{e['slug']}@nguyenquynhon.com",
            'DTSTAMP:20261230T000000Z', f"DTSTART:{utc(e['bat_dau'])}", f"DTEND:{utc(e['ket_thuc'])}", 'SUMMARY:' + thoat(f"{e['ten']} {e['ten_phu']}"), 'LOCATION:' + thoat(f"{e['noi']}, {e['noi_phu']}"),
            'DESCRIPTION:' + thoat('\n'.join(f"{h['gio']}: {h['ten']}" for h in e['hoat_dong']) + f"\nChỉ đường: {e['ban_do']}\nLiên hệ: {e['dien_thoai']}"), f"URL:{WEB}/su-kien/{e['slug']}/",
            'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:-P1D', 'DESCRIPTION:' + thoat(e['ten']), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR']
    def gap(d):  # chuẩn ICS: mỗi dòng tối đa 75 byte, dòng nối bắt đầu bằng dấu cách
        ra, nay = [], ''
        for c in d:
            if len((nay + c).encode()) > 73: ra.append(nay); nay = ' '
            nay += c
        return '\r\n'.join(ra + [nay])
    return '\r\n'.join(map(gap, dong)) + '\r\n'


SKN_TINH = ['Quảng Ngãi', 'Đà Nẵng'] + sorted([t for t in ['Hà Nội', 'Huế', 'Hải Phòng', 'Đà Nẵng', 'TP. Hồ Chí Minh', 'Cần Thơ', 'An Giang', 'Bắc Ninh', 'Cà Mau', 'Cao Bằng', 'Đắk Lắk', 'Điện Biên', 'Đồng Nai', 'Đồng Tháp', 'Gia Lai', 'Hà Tĩnh', 'Hưng Yên', 'Khánh Hòa', 'Lai Châu', 'Lâm Đồng', 'Lạng Sơn', 'Lào Cai', 'Nghệ An', 'Ninh Bình', 'Phú Thọ', 'Quảng Ngãi', 'Quảng Ninh', 'Quảng Trị', 'Sơn La', 'Tây Ninh', 'Thái Nguyên', 'Thanh Hóa', 'Tuyên Quang', 'Vĩnh Long'] if t not in ('Quảng Ngãi', 'Đà Nẵng')], key=lambda t: t.replace('Đ', 'Dz')) + ['Nước ngoài']  # 34 tỉnh thành từ 07/2025


def _skn_lich(e):
    """Giờ và tên từng phần cho su-kien.js tính tiến trình: "07:30|09:00|Yoga và Thiền;…" (cùng ngày với giờ bắt đầu)."""
    return ';'.join('|'.join(h['gio'].split(' – ') + [h['ngan']]) for h in e['hoat_dong'])


# Tiến trình trong buổi lễ (Thầy 31/12/2026): phần trăm cả buổi, phần đang diễn ra, phần tiếp theo; su-kien.js điền theo giờ Việt Nam.
SKN_TIEN = ('<div class="skn-tien" data-khi="trong" hidden><p class="skn-tien__dau"><span>Buổi lễ đang diễn ra</span><b data-tt-so>0%</b></p>'
            '<div class="skn-tien__vach" role="progressbar" aria-label="Tiến trình buổi lễ" aria-valuemin="0" aria-valuemax="100" data-tt-vach><i></i></div>'
            '<p class="skn-tien__nay" data-tt-nay></p><p class="skn-tien__ke" data-tt-ke></p></div>')


def _skn_chung(e):
    """Phần dùng chung: địa chỉ các trang, bản đồ, dữ liệu giờ cho su-kien.js."""
    return ('assets/img/su-kien/', 'tel:' + e['dien_thoai'].replace('.', ''), f"/su-kien/{e['slug']}/",
            f'href="{e["ban_do"].replace("&", "&amp;")}" target="_blank" rel="noopener"',
            f'data-su-kien="/su-kien/{e["slug"]}/" data-chia="/{e["chia_se"]}/" data-ten="{e["ten"]} {e["ngay_ngan"]}" data-bat-dau="{e["bat_dau"]}" data-ket-thuc="{e["ket_thuc"]}" data-han="{e["han"]}" data-ma="{e["ma"]}" data-lich="{_skn_lich(e)}"')


def skn_hoa(ds, lop='', uu_tien=False):
    """Ảnh thật hòa vào cảnh, không đóng khung (Thầy 31/12/2026): mép tan vào nền, ảnh đầu lớn, các ảnh sau nằm chồng nhẹ ở dưới.
    ds = [[ảnh, chữ mô tả, rộng, cao], …]"""
    return f'<div class="skn-hoa {lop}">' + ''.join(f'<span><img src="assets/img/su-kien/{x[0]}.webp" alt="{x[1]}" width="{x[2]}" height="{x[3]}"{"" if uu_tien and not i else " loading=\'lazy\'"}></span>' for i, x in enumerate(ds)) + '</div>'


SKN_NEN = '<picture class="skn-nen"><source media="(min-aspect-ratio:1/1)" srcset="assets/img/su-kien/bia-ngang.webp"><img src="assets/img/su-kien/bia-doc.webp" alt="" width="1080" height="2024" fetchpriority="high"></picture>'


def skn_trang(e):
    """Trang chính: một tấm thiệp gói trong một màn hình (Thầy 31/12/2026), bốn ô mở trang chi tiết."""
    A, tel, G, ban_do, dl = _skn_chung(e)
    h = e['hoat_dong'][0]
    neo = json.dumps({'#xac-nhan': 'dang-ky/', **{f'#{m}': f'{m}/' for m in SKN_MUC}})
    net = lambda d, m='': f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"{m}>{d}</svg>'
    sen = '<path d="M12 4c2.600 2.700 3.500 5.600 3.500 8.200 0 2.700-1.400 5-3.500 6.300-2.100-1.300-3.500-3.600-3.500-6.300C8.500 9.600 9.400 6.700 12 4z"/><path d="M8.600 10.200C6.900 9 5.300 8.500 4.300 8.500c-.2 4.600 2.400 8.700 7.700 10M15.400 10.200c1.700-1.200 3.300-1.700 4.300-1.700.2 4.600-2.400 8.700-7.700 10M4.300 13.200c-1.200.1-2.100.4-2.800.9 1.800 3.200 5.600 4.900 10.500 4.400M19.700 13.200c1.200.1 2.100.4 2.800.9-1.800 3.200-5.600 4.900-10.500 4.400"/>'
    lich = '<rect x="3" y="4.800" width="18" height="16.200" rx="2.600"/><path d="M3 10h18M8 2.600v4M16 2.600v4"/>'
    ghim = '<path d="M12 21.500S5 14.600 5 9.300a7 7 0 0 1 14 0c0 5.300-7 12.200-7 12.200z"/><circle cx="12" cy="9.300" r="2.700"/>'
    nguoi = '<circle cx="12" cy="7.500" r="3.400"/><path d="M5.800 20c0-4.300 2.500-6.800 6.200-6.800s6.200 2.500 6.200 6.800z"/><path d="M7.200 5.600a2.600 2.600 0 1 0-1.700 4.900M16.800 5.600a2.600 2.600 0 1 1 1.700 4.900M4.200 18.600H1.800c0-3 1-5 3.200-5.700M19.800 18.600h2.400c0-3-1-5-3.200-5.700"/>'
    o = ''.join(f'<li><a href="{G}{m}/">{net(d)}<b>{SKN_MUC[m][0]}</b></a></li>' for m, d in (('y-nghia', sen), ('lich-trinh', lich + '<path d="M7.500 14h2M12 14h2M7.500 17.300h2M12 17.300h2M16 14h.5"/>'), ('dia-diem', ghim), ('loi-moi', nguoi)))
    lai = f'<a class="nut" data-khi="sau" href="{G}nhin-lai/" hidden>Nhìn lại buổi lễ</a>' if e['tong_ket'] else ''
    thu, ngay = e['ngay_chu'].split(', ', 1)
    vat = lambda ten, r, c: f'<img class="skb__{ten[1]}" src="{A}{ten[0]}.webp" alt="" width="{r}" height="{c}">'
    return f"""
<script>(m=>{{m=m[location.hash];m&&location.replace("{G}"+m)}})({neo})</script>
<div class="skn skn1" {dl}>{SKN_NEN}
<article class="skb">
  <img class="skb__logo" src="{A}logo-sktt.webp" alt="Sức khỏe Tỉnh thức Việt" width="560" height="536">
  <p class="skb__moi">Trân trọng kính mời</p>
  <div class="skb__ten">{vat(('la-vang-trai', 'la1'), 208, 312)}<h1>{e['ten']}</h1>{vat(('mu', 'mu'), 348, 312)}</div>
  <p class="skb__phu">{vat(('coi-thuoc', 'coi'), 364, 256)}<span>{e['ten_phu']}</span>{vat(('la-vang-phai', 'la2'), 172, 312)}</p>
  <p class="skb__kem">{e['ten_kem']}</p>
  <div class="skb__tin">
    <p class="skb__luc"><span>{net(lich + '<path d="M7.500 14h1.500M11.200 14h1.500M15 14h1.500M7.500 17.300h1.500M11.200 17.300h1.500"/>')}<b>{thu},<br>{ngay}</b></span><span>{net('<circle cx="12" cy="12" r="9.300"/><path d="M12 6.500V12l3.800 2.200"/>')}<b>{e['gio_chu']}</b></span></p>
    <a class="skb__noi" {ban_do} aria-label="{e['noi']}, {e['noi_phu']}. Mở Google Maps chỉ đường">{net(ghim)}<span><b>{e['noi']}</b>{e['noi_phu']}</span></a>
  </div>
  {SKN_TIEN}
  <p class="skn-tt" data-khi="sau" hidden>Buổi lễ đã kết thúc. Mời quý anh chị xem lại nội dung bên dưới.</p>
  <a class="nut skb__nut" href="{G}dang-ky/" data-khi="truoc" data-sk-cta>Xác nhận tham dự</a>{lai}
  <p class="skb__dem" data-khi="truoc" role="timer" aria-label="Thời gian còn lại đến giờ khai mạc">Còn {' '.join(f'<b data-sk-so="{k}">–</b> {t}' for k, t in (('ngay', 'ngày'), ('gio', 'giờ'), ('phut', 'phút'), ('giay', 'giây')))}</p>
  <ul class="skb__muc">{o}</ul>
  <p class="skb__luu">Không thay thế chẩn đoán và điều trị y khoa.</p>
</article>
</div>
<script src="assets/su-kien.js" defer></script>
"""


def skn_bieu_tuong(e):
    """Một hàng biểu tượng tròn bằng nhau cuối trang đăng ký, mỗi cái một chữ ngắn bên dưới."""
    net = lambda d: f'<g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{d}</g>'
    zalo, fb = VN_MXH[1], VN_MXH[2]
    ds = [('Lịch', 'Thêm vào lịch', '#1F5A3A', net('<rect x="3.5" y="5" width="17" height="15.500" rx="2.500"/><path d="M3.500 10h17M8 2.800V6.500M16 2.800V6.500M12 12.500v5M9.500 15h5"/>'), f'a data-khi="truoc" href="/su-kien/{e["slug"]}.ics"'),
          ('Poster', 'Xem poster chính thức', '#9A2A1A', net('<rect x="3.500" y="3.500" width="17" height="17" rx="2.500"/><circle cx="8.800" cy="8.800" r="1.700"/><path d="M4 17l4.800-4.500 3.400 3 3.300-3.700 4.700 4.700"/>'), f'a href="{e["poster"]}.jpg" target="_blank" rel="noopener"'),
          ('Zalo', 'Gửi qua Zalo', zalo[2], zalo[3], 'button type="button" data-sk-chia="zalo"'),
          ('Facebook', 'Chia sẻ lên Facebook', fb[2], fb[3], 'button type="button" data-sk-chia="facebook"'),
          ('Link', 'Chép link trang này', '#8A6114', net('<path d="M10 14a4.200 4.200 0 0 0 6 0l3.200-3.200a4.200 4.200 0 0 0-6-6L12 6M14 10a4.200 4.200 0 0 0-6 0l-3.200 3.200a4.200 4.200 0 0 0 6 6L12 18"/>'), 'button type="button" data-sk-chia="chep"')]
    return ''.join(f'<{the} style="--mau:{mau}" aria-label="{day_du}" title="{day_du}"><i><svg viewBox="0 0 24 24" aria-hidden="true">{hinh}</svg></i><span>{ten}</span></{the.split()[0]}>' for ten, day_du, mau, hinh, the in ds)


def skn_con(e, muc):
    """Trang chi tiết của sự kiện: mỗi trang một tấm giấy có khung hoa văn."""
    A, tel, G, ban_do, dl = _skn_chung(e)
    y = e['y_nghia']
    if muc == 'y-nghia':
        than = f"""<p class="skn-tay">{e['cau_mo']}</p>
  <h1>{y['tieu_de']}</h1>{SKN_VACH}
  <p class="skn-trich">{y['doan'][0]}</p>
  {''.join(f'<p class="skn-loi">{x}</p>' for x in y['doan'][1:])}
  <ul class="skn-gt">{''.join(f'<li>{hinh(h, 84)}<div><p class="skn-tay">{tu}</p><h2>{t}</h2><p>{loi}</p></div></li>' for h, tu, t, loi in y['gia_tri'])}</ul>
  <figure class="skn-lang">{skn_hoa([e['nghi_anh']], 'skn-hoa--la')}<figcaption>{'<br>'.join(e['nghi'])}</figcaption></figure>"""
    elif muc == 'lich-trinh':
        than = f"""<p class="skn-tay">{e['lich_trinh_dan']}</p>
  <h1>Lịch trình buổi lễ</h1>{SKN_VACH}
  {SKN_TIEN}<p class="skn-tt" data-khi="sau" hidden>Buổi lễ đã kết thúc</p>
  <div class="skn-lt"><div class="skn-lt__chon" role="radiogroup" aria-label="Chọn giờ để xem">{''.join(f'<label><input type="radio" name="skn-gio" value="{i}"{" checked" if i == 1 else ""}><b>{h["gio"].split(" – ")[0]}</b><span>{h.get("the", h["ngan"])}</span></label>' for i, h in enumerate(e['hoat_dong'], 1))}</div>
  <ol>{''.join(f'<li data-tt-phan>{skn_hoa(h["anh"], "skn-hoa--la" if not i else "", uu_tien=i == 0)}<div class="skn-lt__chu"><p class="skn-tt-nhan" data-tt-nhan hidden></p><p class="skn-gio"><b>{h["gio"].split(" – ")[0]}</b> đến {h["gio"].split(" – ")[1]}</p><h2>{h["ten"].replace("&", "&amp;")}</h2><p>{h["mo_ta"]}</p></div></li>' for i, h in enumerate(e['hoat_dong']))}</ol></div>
  <p class="skn-ghi">{e['anh_ghi_chu']}</p>{f'<p class="skn-ghi" data-khi="truoc trong"><a href="{G}dang-ky/#chuan-bi">Trang phục và đồ cần mang ›</a></p>' if e.get('chuan_bi') else ''}"""
    elif muc == 'dia-diem':
        a = e.get('noi_anh', [])
        than = f"""<p class="skn-tay">Hẹn gặp nhau giữa thiên nhiên</p>
  <h1>{e['noi']}</h1>
  <p class="skn-dd__phu">{e['noi_phu']}</p>{SKN_VACH}
  {f'<figure class="skn-dd__anh">{skn_hoa(a, 'skn-hoa--la', uu_tien=True)}<figcaption>{e["noi_anh_chu"]}</figcaption></figure>' if a else ''}
  <div class="skn-dd__the"><img src="{A}qr-{e['slug']}.svg" alt="Mã QR mở Google Maps chỉ đường tới {e['noi']}" width="200" height="200" loading="lazy"><p>Bấm nút để xem đường đi, hoặc quét mã bằng một điện thoại khác.</p></div>
  <div class="skn-nut"><a class="nut" {ban_do}>Mở Google Maps</a><a class="nut vien" href="{tel}">Gọi Ban tổ chức</a></div>"""
    elif muc == 'loi-moi':
        than = f"""<img class="skn-moi__anh" src="assets/img/trang-chu/chan-dung-tron-400.webp" srcset="assets/img/trang-chu/chan-dung-tron-400.webp 400w, assets/img/trang-chu/chan-dung-tron-720.webp 720w" sizes="200px" alt="Chân dung Thầy Nhơn" width="400" height="400">
  <h1>Lời mời từ Thầy Nhơn</h1>{SKN_VACH}
  <div class="skn-moi"><p><b>{e['loi_moi_chao']}</b></p>
  <p class="skn-trich">{e['loi_moi_dau']}</p>
  {''.join(f'<p>{x}</p>' for x in e['loi_moi'])}
  {f'<p class="skn-nguyen">{e["loi_nguyen"]}</p>' if e.get('loi_nguyen') else ''}
  <p class="skn-ky"><b class="skn-tay">Nguyễn Quý Nhơn</b>Y sĩ Y học cổ truyền<br>Đại diện Ban tổ chức<br>{e['to_chuc']}</p></div>"""
    elif muc == 'nhin-lai':
        than = f"""<p class="skn-tay">Cảm ơn quý anh chị</p>
  <h1>Nhìn lại buổi lễ</h1>{SKN_VACH}
  <ul class="skn-tk">{''.join(f'<li><a href="{x["duong"]}"><img src="{x["anh"]}" alt="" loading="lazy"><b>{x["tieu_de"]}</b></a></li>' for x in e['tong_ket'])}</ul>"""
    else:
        than = f"""<img class="skn-dau" src="{A}logo-sktt-hinh.webp" alt="" width="320" height="279">
  <p class="skn-tay">Rất mong được đón quý anh chị</p>
  <h1 data-sk-tieu>Xác nhận tham dự</h1>
  <p class="skn-dd__phu">{e['ngay_chu']}<br>{e['gio_chu']}</p>{SKN_VACH}
  {f'<section class="skn-cb" id="chuan-bi" data-khi="truoc trong"><h2>Chuẩn bị cho ngày lễ</h2><ul>{"".join(f"<li>{hinh(a, 64)}<div><b>{b}</b><p>{c}</p></div></li>" for a, b, c in e["chuan_bi"])}</ul><p class="skn-cb__nhac" data-sk-con-han>{e["chuan_bi_nhac"]}</p></section>' if e.get('chuan_bi') else ''}
  <div data-khi="truoc">
  <p class="skn-loi" data-sk-con-han>Quý anh chị báo trước, để Ban tổ chức đón tiếp cho chu đáo.{' Gửi đơn xong, thư mời có tên quý anh chị sẽ hiện ngay để lưu về máy.' if e.get('thu_moi') else ''}</p>
  <p class="skn-han" data-sk-con-han>Hạn chót đăng ký: <b>{e['han_chu']}</b></p>
  <form class="form skn-don" data-sk-don data-cam-on="{e['loi_cam_on']}"{f' data-thu-moi="/assets/img/su-kien/{e["thu_moi"]}"' if e.get('thu_moi') else ''}>
    <input type="hidden" name="le" value="{e['ma']}">
    <div class="skn-buoc"><p class="skn-buoc__ten"><b>1</b>Cho Ban tổ chức biết quý anh chị</p>
    <label>Họ và tên<input name="ho_ten" required maxlength="80" autocomplete="name"></label>
    <label>Số điện thoại / Zalo<input name="dien_thoai" type="tel" inputmode="tel" required maxlength="20" autocomplete="tel" placeholder="Ví dụ 0912 345 678"></label>
    <fieldset class="skn-doi"><legend>Quý anh chị là</legend>{''.join(f'<label class="skn-chon"><input type="radio" name="vai_tro" value="{x}" required><span>{x}</span></label>' for x in e['doi_tuong'])}</fieldset>
    <label>Tên doanh nghiệp&nbsp;/ câu&nbsp;lạc&nbsp;bộ, hoặc khóa học số <small>(nếu có)</small><input name="don_vi" maxlength="60" autocomplete="organization" placeholder="CLB Yoga, hoặc Khóa 2"></label>
    <label>Tỉnh, thành phố <small>(không bắt buộc)</small><select name="tinh"><option value="">Chọn tỉnh, thành phố</option>{''.join(f'<option>{t}</option>' for t in SKN_TINH)}</select></label>
    {'<label>Ảnh của quý anh chị <small>(không bắt buộc, ghép ngay trên máy này vào thư mời)</small><span class="skn-tep"><input name="anh" type="file" accept="image/jpeg,image/png,image/webp"><b>Chọn ảnh</b><span data-sk-tep>Chưa chọn ảnh</span></span></label>' if e.get('thu_moi') else ''}</div>
    <div class="skn-buoc"><p class="skn-buoc__ten"><b>2</b>Ngày hôm ấy</p>
    <label>Số người tham dự, gồm cả quý anh chị<select name="so_nguoi">{''.join(f'<option value="{i}">{i} người</option>' for i in range(1, 12))}</select></label>
    <fieldset class="skn-phan"><legend>{e['hoi_phan']}</legend>{''.join(f'<div class="skn-phan__o"><label class="skn-chon"><input type="checkbox" name="phan" value="{h["ma"]}"><span>{h["ngan"]}<small>{h["gio"]}</small>{f"<small>{h['nho']}</small>" if h.get("nho") else ""}</span></label>' + (f'<div class="skn-gop" data-sk-moi="{h["duoc_moi"]}" hidden><p>{h["loi_duoc_moi"]}</p></div>' if h.get("duoc_moi") else '') + (f'<div class="skn-gop" data-sk-gop hidden><p>{h["nho_chon"]}</p><label class="skn-dy"><input type="checkbox" name="chung_tay"><span>{h["chung_tay"]} <small>(không bắt buộc)</small></span></label></div>' if h.get("nho_chon") else '') + '</div>' for h in e['hoat_dong'])}</fieldset></div>
    <div class="skn-buoc"><p class="skn-buoc__ten"><b>3</b>Lời nhắn thêm, nếu có</p>
    <label>Địa chỉ<input name="dia_chi" maxlength="160" autocomplete="street-address"></label>
    <label>Cần Ban tổ chức hỗ trợ gì<textarea name="ho_tro" rows="2" maxlength="300" placeholder="Ví dụ: chuẩn bị giúp thảm yoga, đi cùng trẻ nhỏ"></textarea></label>
    <label>Lời góp ý cho Ban tổ chức<textarea name="gop_y" rows="2" maxlength="500"></textarea></label></div>
    <input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" hidden>
    <label class="skn-dy"><input type="checkbox" name="dong_y" required><span>Tôi đồng ý cung cấp thông tin để Ban tổ chức liên hệ và chuẩn bị sự kiện. <a href="quyen-rieng-tu.html">Quyền riêng tư</a></span></label>
    <button class="nut" type="submit">Xác nhận tham dự</button>
    <p class="skn-bao" role="status" aria-live="polite"></p>
  </form>
  <div class="skn-xong" data-sk-het hidden><p><b>Đã hết hạn đăng ký</b></p><p>Hạn chót là {e['han_chu']}. Mời quý anh chị xem <a href="{G}lich-trinh/">lịch trình buổi lễ</a>. Cần hỏi thêm, xin gọi <a href="{tel}">{e['dien_thoai']}</a>.</p></div>
  </div>
  {SKN_TIEN}
  <p class="skn-xong" data-khi="trong" hidden>Đơn đăng ký đã đóng. Mời quý anh chị xem <a href="{G}lich-trinh/">lịch trình buổi lễ</a>. Cần hỏi đường, xin gọi <a href="{tel}">{e['dien_thoai']}</a>.</p>
  <p class="skn-xong" data-khi="sau" hidden>Buổi lễ đã kết thúc, đơn đăng ký đã đóng. Mời quý anh chị xem lại <a href="{G}">thiệp mời và nội dung buổi lễ</a>.</p>
  <div class="skn-chia">{SKN_VACH}<b id="skn-chia"><span data-khi="truoc">Lưu lại, mời người thân</span><span data-khi="trong sau" hidden>Chia sẻ trang này</span></b><div class="skn-chia__hang" role="group" aria-labelledby="skn-chia">{skn_bieu_tuong(e)}</div><p data-sk-chia-bao role="status" aria-live="polite"></p></div>"""
    thu_tu = ['y-nghia', 'lich-trinh', 'dia-diem', 'loi-moi']
    ke = thu_tu[(thu_tu.index(muc) + 1) % 4] if muc in thu_tu else ''
    cuoi = '' if muc == 'dang-ky' else f"""<nav class="skn-tiep" aria-label="Xem tiếp"><a class="nut" href="{G}dang-ky/" data-khi="truoc" data-sk-cta>Xác nhận tham dự</a>{f'<a class="nut vien" href="{G}{ke}/">Xem {SKN_MUC[ke][0].lower()} ›</a>' if ke else ''}</nav>"""
    return f"""
<div class="skn skn2 skn2--{muc}" {dl}>{SKN_NEN}<i class="skn-tre" aria-hidden="true"></i><i class="skn-sen" aria-hidden="true"></i>
<div class="khung skn2__khung"><a class="skn-ve-the" href="{G}">‹ Về thiệp mời</a>
<article class="skn-giay">
  {than}
</article>{cuoi}</div>
</div>
{'<script src="assets/thu-moi.js" defer></script>' if muc == 'dang-ky' and e.get('thu_moi') else ''}<script src="assets/su-kien.js" defer></script>
"""


SKN_VACH = '<i class="skn-vach" aria-hidden="true"></i>'


def skn_the_trang_chu():
    """Thẻ sự kiện sắp tới ở trang chủ: tự ẩn khi sự kiện kết thúc ([data-het] trong main.js)."""
    nay = __import__('datetime').datetime.now(__import__('datetime').timezone.utc)
    for k, e in SKN.items():
        if __import__('datetime').datetime.fromisoformat(e['ket_thuc']) > nay:
            return f'<a class="vuon__sk" href="{k}" data-het="{e["ket_thuc"]}">{_VN_MU}<span><b>{e["ten"]}</b> <small>{e["ngay_chu"]}</small></span><i aria-hidden="true">›</i></a>'
    return ''


# ---- Sức khỏe lưu tâm /suc-khoe-tu-than/suc-khoe-luu-tam/ (Thầy giao 29/12/2026): nhập tên, pháp danh, ngày sinh, giới tính → ba tầng: tiên thiên (Đường đời), hậu thiên (Sứ mệnh), bài học sức khỏe (tổng bốn chỉ số).
# Quy tắc và phép tính GIỮ KÍN trên máy chủ: worker/luu-tam-tinh.js; giao diện: site/assets/luu-tam/trang.js; máy chủ nhớ bảng: worker/luu-tam.js. CSS .lt cuối style.css.
# LT_MO = False: trang có địa chỉ nhưng noindex, không có lối vào. Mở 30/12/2026 theo lời Thầy.
LT_MO = True
LT_LOI = ''  # lời Thầy Nhơn gửi người xem, chờ Thầy viết; không tự viết thay. Trống thì chỉ bản xem thử hiện khung chờ.
DUONG[LT_TEN], TEN_DUONG['suc-khoe-tu-than/suc-khoe-luu-tam/'] = 'suc-khoe-tu-than/suc-khoe-luu-tam/', 'Giải mã'  # tên ngắn cho đường dẫn đầu trang
CHA_RIENG['suc-khoe-tu-than/suc-khoe-luu-tam/'] = 'suc-khoe-tu-than/'
CN_GIU.add(LT_TEN)
if not LT_MO:
    CHO_HOAN_THIEN.add(LT_TEN)
    KHONG_CHI_MUC.add(LT_TEN)
_lt_loi = LT_LOI or ('' if LT_MO else '<p class="cho">Chỗ dành cho lời Thầy Nhơn gửi người xem (chờ Thầy viết).</p>')
# Lời giải từng con số, từng vùng, gợi ý: sửa ở noi-dung/luu-tam.json, build.py ghi ra worker/luu-tam-noi-dung.js cho máy chủ.
_lt_nd = json.loads((pathlib.Path(__file__).parent / 'noi-dung/luu-tam.json').read_text(encoding='utf-8'))
(pathlib.Path(__file__).parent / 'worker/luu-tam-noi-dung.js').write_text('// Tự sinh từ noi-dung/luu-tam.json, đừng sửa tay.\nexport const NOI_DUNG = ' + json.dumps({k: v for k, v in _lt_nd.items() if k not in ('ghiChu', 'sucKhoeTheoHanh', 'moiGap', 'muaRaHanh')}, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
_lt_bt = lambda d: f'<svg class="lt-bt" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
_LT_NGUOI = _lt_bt('<circle cx="12" cy="8" r="4.5"/><path d="M3.5 21c.5-5 4-7 8.500-7s8 2 8.500 7z"/>')
_LT_LICH = _lt_bt('<rect x="3" y="5" width="18" height="16" rx="2.500"/><path d="M3 10h18M8 2.500V7M16 2.500V7M8 14h.01M12 14h.01M16 14h.01M8 17.500h.01M12 17.500h.01"/>')
_LT_HAI = _lt_bt('<circle cx="8" cy="8" r="3.500"/><circle cx="17" cy="9" r="2.800"/><path d="M1.500 20c.3-4.500 3-6.500 6.500-6.500s6.200 2 6.500 6.500M16 14.500c3.500-.3 6 1.500 6.500 5"/>')
_LT_SEN = _lt_bt('<path d="M12 4c3 3.500 3 9 0 14-3-5-3-10.500 0-14zM5 8c3.500 1 6 5 7 10-4 .5-7.500-4-7-10zM19 8c-3.500 1-6 5-7 10 4 .5 7.500-4 7-10z"/><path d="M4 21h16"/>')
_LT_TAY = _lt_bt('<path d="M9 14V7.500a1.700 1.700 0 0 1 3.400 0V12l5 1.200c1.300.3 2 1.300 1.800 2.600L18.500 21H11l-4.500-5c-1-1.300.6-2.700 1.700-1.800z"/><path d="M6.300 9.500a5 5 0 1 1 8.800 0"/>')
_LT_NHAN = f'<a class="nut lt-xem lt-xem--sen lt-nhanthay" href="{ZALO}" target="_blank" rel="noopener">{_VN_SEN}<b>Nhắn Thầy Nhơn</b><i aria-hidden="true">›</i></a>'
_lt_chu = (pathlib.Path(__file__).parent / 'anh-goc/giai-ma/tieu-de.svg').read_text(encoding='utf-8')  # khối chữ tiêu đề, sinh từ ve_tieu_de.py
luu_tam = f"""
<div class="ntc lt" data-luu-tam>
<section class="lt-mo" aria-labelledby="lt-h1">
<img class="lt-mo__nui" src="assets/img/giai-ma/nui.webp" alt="" width="334" height="102"><img class="lt-mo__tre" src="assets/img/giai-ma/tre.webp" alt="" width="240" height="307">
<div class="lt-dau khung">
  <div class="lt-dau__chu"><h1 id="lt-h1"><span class="lt-an">{LT_TEN_TRANG}</span>{_lt_chu}</h1>
  <p class="lt-moi">Năm con số – Năm góc nhìn về chính mình</p>
  <p class="lt-nhan">Góc nhìn văn hóa · tâm linh</p></div>
  <a class="lt-dau__hoa" href="#lt-ten" id="lt-cham"><span class="lt-vong"><i class="lt-chim" aria-hidden="true"></i><img src="assets/img/giai-ma/vong-nam-so.webp" alt="" width="680" height="564" fetchpriority="high"></span><span class="lt-cham">Chạm để khám phá{_LT_TAY}</span></a>
  <div class="lt-dau__o">
  <form id="lt-f" novalidate>
    <label class="dl-o"><span class="dl-o__nhan">{_LT_NGUOI}Họ và tên khai sinh</span><input id="lt-ten" autocomplete="name" maxlength="80"></label>
    <label class="dl-o"><span class="dl-o__nhan">{_LT_SEN}Pháp danh <small>(nếu có)</small></span><input id="lt-phap" autocomplete="off" maxlength="60" placeholder="Không cần chữ Thích"></label>
    <fieldset class="dl-nhom"><legend class="dl-o__nhan">{_LT_LICH}Ngày sinh dương lịch</legend><div class="lt-ngay"><input id="lt-d" inputmode="numeric" maxlength="2" placeholder="Ngày" aria-label="Ngày sinh"><input id="lt-m" inputmode="numeric" maxlength="2" placeholder="Tháng" aria-label="Tháng sinh"><input id="lt-y" inputmode="numeric" maxlength="4" placeholder="Năm" aria-label="Năm sinh"></div></fieldset>
    <fieldset class="dl-nhom"><legend class="dl-o__nhan">{_LT_HAI}Giới tính</legend><div class="lt-gioi"><label><input type="radio" name="gioi" id="lt-nu" value="nu"><span>Nữ</span></label><label><input type="radio" name="gioi" id="lt-nam" value="nam"><span>Nam</span></label></div></fieldset>
    <p class="lt-loi" id="lt-loi" role="alert"></p>
    <button class="nut lt-xem lt-xem--sen">{_VN_SEN}<b>Mở bản đồ của tôi</b><i aria-hidden="true">›</i></button>
    <p class="lt-ghi">Web chỉ lưu khi bạn đồng ý.</p>
  </form>
  <div class="dl-tk" id="lt-chao" hidden></div></div>
</div></section>
<div id="lt-kq" hidden>
<section class="ntc-muc lt-bd" aria-labelledby="lt-tieu"><div class="khung">
  <h2 id="lt-tieu" tabindex="-1"></h2>
  <p class="bx-ket">Bốn cánh sen là bốn chỉ số của bạn, nhụy vàng là bài học sức khỏe. Chạm vào từng số để mở lời giải.</p>
  <div class="lt-bd__hai"><div class="lt-hoa" id="lt-hoa"></div><article class="lt-giai" id="lt-giai" role="tabpanel" tabindex="0" aria-live="polite"></article></div>
  <p class="lt-nhac">Đây là lời nhắc để tự quan sát, không phải kết quả khám bệnh.</p>
  {_LT_NHAN}
</div></section>
<section class="ntc-muc lt-tg" id="lt-tienThien"></section>
<section class="ntc-muc lt-tg" id="lt-hauThien"></section>
<section class="ntc-muc ntc-muc--sang lt-nam" id="lt-namNay"></section>
<section class="ntc-muc"><div class="khung" id="lt-danhGia" aria-live="polite"></div></section>
<section class="ntc-muc" aria-labelledby="lt-gytieu"><div class="khung">
  <h2 id="lt-gytieu">Gợi ý chăm sóc cho bạn</h2>
  <p class="bx-ket">Chọn vùng muốn chăm trước, rồi mở từng mục. Đây là những gợi ý căn bản, làm nhẹ nhàng, vừa sức.</p>
  <div class="lt-gy__vung" id="lt-gyvung" role="group" aria-label="Chọn vùng"></div><div class="lt-gy" id="lt-gy"></div>
  <div class="lt-sau"><h3>Muốn đi sâu hơn?</h3><p>{_lt_nd['moiGap']}</p>
  {_LT_NHAN}
  <p class="ntc-nut"><a class="nut vien" href="#lt-luu" id="lt-tuvan">Lưu bảng, nhờ Thầy tư vấn</a><a class="nut vien" href="dat-lich.html">Đặt lịch gặp</a></p></div>
</div></section>
{f'<section class="ntc-muc ntc-muc--sang"><div class="khung lt-hep"><h2>Lời Thầy Nhơn</h2>{_lt_loi}</div></section>' if _lt_loi else ''}
<section class="ntc-muc ntc-muc--sang" id="lt-luu" hidden><div class="khung lt-hep">
  <div id="lt-chua"><h2>Lưu lại, lần sau khỏi nhập</h2>
    <p class="bx-ket">Web lưu họ tên, pháp danh, ngày sinh, giới tính và số điện thoại vào tài khoản của bạn. Lần sau mở trang là thấy bảng ngay. Bạn xóa được bất cứ lúc nào.</p>
    <form id="lt-fl" novalidate>
      <label class="dl-o"><span class="dl-o__nhan">Số điện thoại</span><input id="lt-sdt" type="tel" autocomplete="username" maxlength="16"></label>
      <label class="dl-o" id="lt-mkhop"><span class="dl-o__nhan">Đặt mật khẩu <small>(từ 8 ký tự; đã có tài khoản thì ghi mật khẩu cũ)</small></span><input id="lt-mk" type="password" autocomplete="current-password" maxlength="200"></label>
      <label class="dl-dong-y"><input type="checkbox" id="lt-dy1"><span>Tôi đồng ý cho web lưu các thông tin trên để mở lại bảng của mình. <a href="quyen-rieng-tu.html">Quyền riêng tư</a></span></label>
      <label class="dl-dong-y"><input type="checkbox" id="lt-dy2"><span>Tôi muốn được Thầy Nhơn liên hệ tư vấn qua số này (không bắt buộc).</span></label>
      <p class="lt-loi" id="lt-loiluu" role="alert"></p><button class="nut lt-xem" id="lt-nutluu">Lưu bảng của tôi</button></form></div>
  <div id="lt-da" hidden><h2>Bảng này đã được lưu</h2><p class="bx-ket" id="lt-daghi"></p>
    <p class="ntc-nut"><button type="button" class="nut vien" id="lt-sua">Sửa số điện thoại, tư vấn</button><button type="button" class="nut vien" id="lt-xoa">Xóa thông tin đã lưu</button></p></div>
  <div class="cd-luu" id="lt-mahop" hidden>Xin chụp màn hình giữ lại mã khôi phục, dùng khi quên mật khẩu: <b class="lt-ma" id="lt-ma"></b></div>
</div></section>
<section class="ntc-muc"><div class="khung lt-hep">
  <p class="ntc-nut"><button type="button" class="nut vien" id="lt-lai">Giải mã cho người khác</button></p>
</div></section>
</div>
<section class="lt-chan"><img class="lt-chan__da" src="assets/img/giai-ma/da-reu.webp" alt="" width="235" height="366" loading="lazy"><img class="lt-chan__sen" src="assets/img/giai-ma/sen.webp" alt="" width="289" height="371" loading="lazy"><div class="lt-chan__chu">
  <p>Công cụ khám phá bản thân, không thay thế khám và điều trị y khoa. Nguy cấp: gọi <a href="tel:115">115</a>. <a href="phap-lanh/an-toan.html">Khi nào cần đi khám?</a></p>
  <details><summary>Về thần số học, ngũ hành</summary><p>Thần số học và ngũ hành ở đây là cách gợi nhắc theo truyền thống. Chưa có bằng chứng khoa học cho thấy họ tên hay ngày sinh dự đoán được bệnh.</p></details>
</div></section>
</div>
<script src="assets/luu-tam/trang.js" defer></script>
"""


CN_THAN = {LT_TEN: luu_tam, CDT_TEN: chin_dong_tac, 'st-hoi-tho.html': hoi_tho_tru, 'suc-khoe-tu-than.html': suc_khoe_tu_than, 'nyd-gt.html': nyd_tranh, GM_TEN: phap_danh, 'bat-dau.html': bat_dau, 'phap-lanh/an-toan.html': an_toan, 'index.html': home, 'phap-lanh.html': phap_lanh, 'dong-hanh.html': dong_hanh, 'sk-san-pham.html': sk_san_pham, 'cham-soc.html': cham_soc, 'cham-soc-duong-sinh.html': cham_soc_duong_sinh}
# Tiêu đề ≤ 65 ký tự, từ khóa đứng đầu; mô tả ≤ 155 ký tự, nói rõ được gì, ở đâu (Thầy giao chuẩn SEO 23/12/2026).
_t = lambda x: f'{x} · {TEN_WEB}'
CN_TIEU_DE = {**{k: e['seo_tieu_de'] for k, e in SKN.items()}, **{k: f"{SKN_MUC[m][2]} · {e['ten_ngan']} {e['ngay_ngan']}" for k, (e, m) in SKN_CON.items()}, 'index.html': f'{TEN_WEB} | Chăm sóc sức khỏe tự nhiên tỉnh thức',
              'bat-dau.html': _t('Hôm nay bạn cần gì? Bài tập ngắn'), 'nyd-gt.html': _t('Triết lý Nhân Y Đạo'),
              'nen-tang.html': _t('Nền tảng chuyên môn'), 'cham-soc-duong-sinh.html': _t('Chăm sóc & Dưỡng sinh'),
              LT_TEN: _t(LT_TEN_TRANG),
              CDT_TEN: _t('9 động tác dưỡng sinh buổi sáng'),
              'st-hoi-tho.html': _t('Hơi thở: đi vào Thân, Tâm, Trí'),
              'suc-khoe-tu-than.html': _t('Sức khỏe tự thân: 5 trụ cột'),
              'phap-lanh.html': _t('5 bài tập dưỡng sinh ngắn tại nhà'),
              'phap-lanh/an-toan.html': _t('Khi nào gọi 115, khi nào cần đi khám'),
              'dong-hanh.html': _t('Lớp đào tạo, workshop sức khỏe'),
              'sk-san-pham.html': _t('Rượu xoa bóp, đường mía, siro Atiso đỏ'),
              'cham-soc.html': _t('Xoa bóp bấm huyệt Quảng Ngãi, bảng giá'),
              'dat-lich.html': _t('Đặt lịch xoa bóp bấm huyệt Quảng Ngãi'),
              'chung-nhan.html': _t('Giấy phép, chứng nhận Y sĩ Quý Nhơn'),
              'hv-dang-ky.html': _t('Đăng ký học Yoga trị liệu, xoa bóp'),
              'cd-nhat-ky.html': _t('Nhật ký lớp học, workshop, phụng sự'),
              XB_TEN: _t('Học xoa bóp ấn huyệt Quảng Ngãi, Đà Nẵng'), YT_TEN: _t('Khóa học Yoga trị liệu 100 giờ Đà Nẵng'),
              GM_TEN: _t('Ý nghĩa pháp danh Đức Nghiêm Trí'), QRT_TEN: _t('Quyền riêng tư'),
              CC_TEN: _t('Hành trình của Nguyễn Quý Nhơn')}
CN_MO_TA = {**{k: e['seo_mo_ta'] for k, e in SKN.items()}, **{k: e['mo_ta_trang'][m] for k, (e, m) in SKN_CON.items()}, LT_TEN: 'Tên và ngày sinh kể gì về thân tâm bạn? Giải mã theo thần số học và ngũ hành để biết vùng nên lưu tâm. Góc nhìn văn hóa, không thay việc khám bệnh.', CDT_TEN: CDT_MO_TA, 'st-hoi-tho.html': 'Quan sát hơi thở ở bụng hoặc cánh mũi, rồi đi vào ba lớp Thân, Tâm, Trí. Bài cho người mới, tự làm tại nhà, có cột mốc để tự nhận biết.',
            'suc-khoe-tu-than.html': 'Ăn uống, vận động, hơi thở, tự dưỡng sinh, hàm dưỡng tâm hồn: năm trụ cột tự chăm sóc tại nhà, trong mỗi trụ cột có đủ Thân, Tâm, Trí.',
            'cham-soc-duong-sinh.html': 'Thầy Nhơn chăm sóc trực tiếp tại Quảng Ngãi, sản phẩm dưỡng sinh dùng tại nhà và bài tập tự chăm sóc. Mỗi mục có giá, bấm vào để xem chi tiết.',
            'index.html': 'Thầy Nhơn (Nguyễn Quý Nhơn), Y sĩ Y học cổ truyền tại Quảng Ngãi. Hiểu mình, học cách tự chăm sóc, thực hành dưỡng sinh và sống tỉnh thức mỗi ngày.',
            'bat-dau.html': 'Mỏi cổ vai gáy, căng thẳng, khó ngủ hay người cứng: chọn điều bạn cần hôm nay, làm một bài tập ngắn miễn phí cùng Thầy Nhơn.',
            'nyd-gt.html': 'Nhân là con người, Y là tri thức, Đạo là lối sống. Ba vòng gặp nhau thành y đức, phụng sự, dưỡng sinh và trí tuệ. Bấm từng phần để đọc.',
            'nen-tang.html': 'Một gốc Y học cổ truyền, bảy nhánh tích hợp: Yoga trị liệu, Diện chẩn, khí công, thiền, Kinesiology, y học tự nhiên, năng lượng. Bấm để xem từng nhánh.',
            'phap-lanh.html': 'Năm bài tập dưỡng sinh miễn phí, 3–8 phút, có hình từng bước: thở bụng, giãn cổ vai gáy, xoay khớp, dịu căng thẳng, thả lỏng trước khi ngủ.',
            'phap-lanh/an-toan.html': 'Chín dấu hiệu cần gọi 115 ngay, sáu điều nhớ khi tập tại nhà và những ai nên hỏi bác sĩ trước. Có hình, dễ nhớ cho cả gia đình.',
            'dong-hanh.html': 'Lớp Yoga trị liệu 100 giờ, lớp xoa bóp ấn huyệt, workshop tự chăm sóc xương khớp và các buổi phụng sự của Thầy Nhơn tại Quảng Ngãi, Đà Nẵng.',
            'sk-san-pham.html': 'Rượu xoa bóp thảo dược 108.000đ, đường mía 185.000đ, siro Atiso đỏ 550.000đ và sách Âm dương Yoga trị liệu ứng dụng. Hỏi mua qua Zalo.',
            'cham-soc.html': 'Xoa bóp bấm huyệt, đả thông kinh lạc, ngâm chân, xông hơi tại 5/5/3 Lê Lợi, Quảng Ngãi. Từ 150.000đ. Tư vấn, kiểm tra miễn phí, đặt lịch trước.',
            'dat-lich.html': 'Đặt lịch chăm sóc với Thầy Nhơn, 5/5/3 Lê Lợi, Quảng Ngãi, 8:00–19:00 hằng ngày, mỗi ngày 3 khách. Ba bước ngắn, tư vấn và kiểm tra miễn phí.',
            'chung-nhan.html': f'Giấy phép hành nghề Y học cổ truyền số {GPHN} và các chứng nhận Tác động cột sống, Yoga, Naturopathy, Ayurveda của Y sĩ Nguyễn Quý Nhơn.',
            'hv-dang-ky.html': 'Để lại tên và số điện thoại để học Yoga trị liệu, xoa bóp bấm huyệt hoặc workshop chăm sóc xương khớp. Thầy Nhơn gọi lại tư vấn.',
            'cd-nhat-ky.html': 'Hình ảnh và câu chuyện từ các lớp học, workshop dưỡng sinh và những buổi chăm sóc sức khỏe tại chùa của Thầy Nhơn cùng học viên.',
            XB_TEN: 'Khóa học xoa bóp bấm huyệt 3 tháng, Thầy Nhơn trực tiếp dạy: Quảng Ngãi khai giảng 01/2027, Đà Nẵng 03/2027. Ưu đãi 10 triệu cho 7 học viên đầu.',
            YT_TEN: 'Khóa huấn luyện viên Yoga trị liệu 100 giờ tại Đà Nẵng, khai giảng 01/2027, từ 14 triệu, tối đa 7 học viên. Dành cho người đã học Yoga 200H.',
            GM_TEN: 'Đức là chân thành, Nghiêm là cẩn trọng, Trí là hiểu biết: ba chữ 德嚴智 Nguyễn Quý Nhơn giữ khi học và làm nghề chăm sóc sức khỏe.',
            CC_TEN: 'Từ một kỹ sư đau bệnh nhiều năm đến Y sĩ Y học cổ truyền: bảy chặng đường của Nguyễn Quý Nhơn (Thầy Nhơn), người chăm sóc sức khỏe tự nhiên.'}
# Ảnh hiện khi chia sẻ link lên Facebook, Zalo: anh-goc/og/tao.js vẽ ra site/assets/img/og/<tên>.jpg (1200×630)
_og = {**{k: e['og'] for k, e in SKN.items()}, **{k: e['og'] for k, (e, m) in SKN_CON.items()}, LT_TEN: 'giai-ma', CDT_TEN: 'chin-dong-tac-don-nang', 'st-hoi-tho.html': 'hoi-tho', 'suc-khoe-tu-than.html': 'suc-khoe-tu-than', 'cham-soc-duong-sinh.html': 'cham-soc-duong-sinh', 'nyd-gt.html': 'triet-ly', 'cham-soc.html': 'cham-soc', 'nen-tang.html': 'nen-tang', 'phap-lanh.html': 'thuc-hanh', 'phap-lanh/an-toan.html': 'an-toan', 'sk-san-pham.html': 'san-pham', 'dong-hanh.html': 'cong-viec',
       XB_TEN: 'hoc-xoa-bop', YT_TEN: 'hoc-yoga', 'dat-lich.html': 'dat-lich', 'hv-dang-ky.html': 'cong-viec',
       **{pe_khoa(b): b['slug'] for b in PE_HIEN if b['id'] in PE_NGAN}}
ANH_OG.pop(CC_TEN, None)
ANH_OG.update({k: f'og/{v}.jpg' for k, v in _og.items()})


# Dữ liệu cho Google (schema.org) theo từng trang: dịch vụ có giá, khóa học, sản phẩm, bài thực hành có bước.
def _so_tien(x):
    return int(re.sub(r'\D', '', x))


def cn_schema(ten):
    co_so, nguoi, url = {'@id': WEB + '/#co-so'}, {'@id': WEB + '/#nguoi'}, f'{WEB}/{DUONG[ten]}'
    gia = lambda n: {'@type': 'Offer', 'price': n, 'priceCurrency': 'VND', 'availability': 'https://schema.org/InStock', 'url': url}
    ld = None
    if ten == 'cham-soc.html':
        ld = {'@type': 'Service', 'name': 'Xoa bóp bấm huyệt, chăm sóc sức khỏe tại Quảng Ngãi', 'serviceType': 'Xoa bóp bấm huyệt', 'provider': co_so, 'areaServed': 'Quảng Ngãi', 'url': url,
              'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Bảng giá chăm sóc', 'itemListElement': [
                  {**gia(_so_tien(g)), 'itemOffered': {'@type': 'Service', 'name': t, 'description': f'{m}, {tg}'}} for t, g, tg, m in GIA_DV]}}
    elif ten in SKN:
        e = SKN[ten]
        ld = {'@type': 'Event', 'name': f"{e['ten']} {e['ten_phu']}", 'description': CN_MO_TA[ten], 'inLanguage': 'vi', 'url': url,
              'startDate': e['bat_dau'], 'endDate': e['ket_thuc'], 'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
              'location': {'@type': 'Place', 'name': e['noi'], 'hasMap': e['ban_do'], 'address': {'@type': 'PostalAddress', 'addressLocality': e['noi_phu'].split(', ')[0], 'addressRegion': e['noi_phu'].split(', ')[1], 'addressCountry': 'VN'}},
              'organizer': {'@type': 'Organization', 'name': e['to_chuc'], 'url': WEB + '/'}, 'image': f"{WEB}/{e['poster']}.jpg"}
    elif ten in (XB_TEN, YT_TEN):
        yoga = ten == YT_TEN
        ld = {'@type': 'Course', 'name': 'Yoga trị liệu 100 giờ' if yoga else 'Xoa bóp bấm huyệt theo Y học cổ truyền', 'description': CN_MO_TA[ten], 'inLanguage': 'vi', 'url': url,
              'provider': {'@type': 'Organization', '@id': WEB + '/#co-so', 'name': TEN_GBP, 'url': WEB + '/'},
              'hasCourseInstance': [{'@type': 'CourseInstance', 'courseMode': cach, 'instructor': nguoi, 'location': noi, 'courseWorkload': bao_lau, **({'startDate': bat_dau} if bat_dau else {})}
                                    for cach, noi, bao_lau, bat_dau in ([('Blended', '52 Hà Văn Tính, Liên Chiểu, Đà Nẵng', 'PT100H', '2027-01')] if yoga else
                                                                        [('Blended', '5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi', 'P3M', '2027-01'), ('Blended', '62 Nguyễn Thuật, Hòa Khánh, Đà Nẵng', 'P3M', '2027-03')])]}
    elif ten == 'sk-san-pham.html':
        sp = [('Rượu xoa bóp thảo dược Cốt Lạc Dưỡng Sinh', 'cot-lac-duong-sinh.jpg', SP_CHON[0], 'ruou-xoa-bop'), ('Đường mía thảo dược dưỡng sinh Nhà Trúc', 'duong-mia-thao-duoc.jpg', SP_CHON[1], 'duong-mia'),
              ('Siro Atiso đỏ dưỡng sinh Nhà Trúc', 'siro-atiso-do.jpg', SP_CHON[2], 'atiso-do')]
        ld = {'@type': 'ItemList', 'name': 'Sản phẩm dưỡng sinh', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'item': {
            '@type': 'Product', 'name': n, 'image': f'{WEB}/assets/img/{a}', 'description': SP_NGAN[k], 'url': f'{url}#{k}', 'offers': {**gia(_so_tien(c[3])), 'url': f'{url}#{k}'}}} for i, (n, a, c, k) in enumerate(sp, 1)]}
    elif ten == CDT_TEN:
        ld = {'@type': 'HowTo', 'name': 'Chín động tác dưỡng sinh buổi sáng', 'description': CN_MO_TA[ten], 'totalTime': 'PT20M', 'inLanguage': 'vi', 'image': f'{WEB}/assets/img/{ANH_OG[ten]}',
              'step': [{'@type': 'HowToStep', 'position': i, 'name': x[1], 'text': re.sub('<[^>]+>', '', ' '.join(x[5])), 'image': f'{WEB}/assets/img/' + (f'hinh/{x[0]}.svg' if i == 5 else f'chin-dong-tac/{i}.webp')} for i, x in enumerate(CDT, 1)]}
    else:
        for b in PE_HIEN:
            if b['id'] in PE_NGAN and pe_khoa(b) == ten:
                n = PE_NGAN[b['id']]
                ld = {'@type': 'HowTo', 'name': n['td'], 'description': n['mt'], 'totalTime': f'PT{b["duration_min"]}M', 'inLanguage': 'vi', 'image': f'{WEB}/assets/img/{ANH_OG[ten]}',
                      'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': f'{t}. {m}'.strip(), 'image': f'{WEB}/assets/img/hinh/{h}.svg'} for i, (h, t, m) in enumerate(n['buoc'], 1)]}
    return '' if ld is None else '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', **ld}, ensure_ascii=False) + '</script>'


def _cn_doi(t, td, mt, than, goc):
    if t in CN_THAN:
        than = CN_THAN[t]
    if t in CN_GIU:  # khối điều hướng sang các nhóm Không gian (đã ẩn) không còn ý nghĩa ở web cá nhân
        than = re.sub(r'<section class="muc kgh-nhom".*?</section>', '', than, flags=re.S)
    if t == 'cd-nhat-ky.html':
        than = than.replace('<a class="buoc-tiep hien-dan" href="dang-ky.html"><small>Học viện Sức khỏe Tỉnh thức</small><b>Đăng ký thành viên →</b><span>Để lại vài dòng, tôi nhắn Zalo cho bạn khi có hoạt động mới.</span></a>',
                            '<a class="buoc-tiep hien-dan" href="dat-lich.html"><small>Gặp tôi</small><b>Đặt lịch gặp miễn phí →</b><span>Bạn kể, tôi lắng nghe.</span></a>')
        than = than.replace('<i></i>Cộng đồng</p>', '<i></i>Công việc</p>')
    than = than.replace('<i></i>Không gian</p>', '<i></i>Về tôi</p>') if t in ('chung-nhan.html', GM_TEN) else than
    if t == 'hv-dang-ky.html':
        than = than.replace('<i></i>Học viện</p>', '<i></i>Công việc · Đào tạo</p>')
    if t == CC_TEN:
        than = re.sub(r'<section class="muc dai-phu cc-tiep".*?</section>', '', than, flags=re.S)
        than = than.replace('<b>Đức Nghiêm Trí – Nguyễn Quý Nhơn</b><span>Người sáng lập Đức Nghiêm Trí – Sức khỏe Tỉnh thức Việt</span>',
                            '<b>Nguyễn Quý Nhơn</b><span>Pháp danh Đức Nghiêm Trí · Y sĩ Y học cổ truyền</span>')
        than = than + CN_VE_TOI_THEM
    td = CN_TIEU_DE.get(t, td.replace(' · Đức Nghiêm Trí', ' · ' + TEN_WEB).replace('Học viện Sức khỏe Tỉnh thức', TEN_WEB))
    return (t, td, CN_MO_TA.get(t, mt), than + cn_schema(t), goc)


# Tên và biểu tượng khi khách lưu web ra màn hình điện thoại (25/12/2026)
(SITE / 'manifest.webmanifest').write_text(json.dumps({'name': TEN_WEB, 'short_name': 'Thầy Nhơn', 'start_url': '/', 'display': 'browser', 'lang': 'vi', 'background_color': '#0F3225', 'theme_color': '#0F3D1F',
               'icons': [{'src': '/assets/icon-512.png?v=nyd2', 'sizes': '512x512', 'type': 'image/png'}, {'src': '/assets/apple-touch-icon.png?v=nyd2', 'sizes': '180x180', 'type': 'image/png'}]}, ensure_ascii=False), encoding='utf-8')

# Trang gõ sai địa chỉ (22/12/2026): Cloudflare trả site/404.html kèm mã 404 (wrangler.jsonc: not_found_handling)
lac_duong = f'''<section class="muc"><div class="khung lac">
  <h1>Trang này không còn ở đây</h1>
  <p>Có thể địa chỉ gõ nhầm, hoặc trang đã chuyển chỗ. Bạn đi tiếp từ một trong các lối này nhé.</p>
  <ul class="lac__loi"><li><a href="index.html">Về trang chủ</a></li><li><a href="dat-lich.html">Đặt lịch gặp miễn phí</a></li><li><a href="phap-lanh.html">Bài thực hành tại nhà</a></li></ul>
  <p>Cần hỏi ngay: <a href="{ZALO}" target="_blank" rel="noopener">nhắn Zalo</a> · <a href="tel:0915472315">gọi 0915.472.315</a></p>
</div></section>'''
DUONG['404.html'] = '404'
TEN_DUONG['404'] = 'Không tìm thấy trang'
KHONG_CHI_MUC.add('404.html')
CHO_HOAN_THIEN.add('404.html')
CN_GIU.add('404.html')
PAGES.append(('bat-dau.html', 'Bắt đầu', '', bat_dau, ''))
PAGES.append(('nen-tang.html', 'Nền tảng chuyên môn', '', nen_tang, ''))
for _i, _x in enumerate(NT_NHANH):
    _kh = f"nt-{_x['k']}.html"
    CN_TIEU_DE[_kh] = _t(_nt_ten(_x))
    CN_MO_TA[_kh] = f"{_nt_ten(_x)}: {_x['cau']} Thầy Nhơn dùng thế nào, nghiên cứu cho thấy gì, cần nhớ gì."
    ANH_OG[_kh] = 'og/nen-tang.jpg'
    PAGES.append((_kh, _nt_ten(_x), '', nt_trang(_i), ''))
for _i, _x in enumerate(NYT_PHAN):
    _kh = f"tl-{_x['k']}.html"
    CN_TIEU_DE[_kh] = _t(f"{_x['t']}: {_x['phu'][0].lower() + _x['phu'][1:]}" if len(_x['phu']) < 25 else f"{_x['t']}, triết lý Nhân Y Đạo")
    CN_MO_TA[_kh] = f"{_x['t']} trong triết lý Nhân Y Đạo của Thầy Nhơn. {_x['cau']} Làm thử: {_x['thu'][0][0].lower() + _x['thu'][0][1:]}."
    ANH_OG[_kh] = 'og/triet-ly.jpg'
    PAGES.append((_kh, _x['t'], '', tl_trang(_i), ''))
PAGES += [(k, e['ten_ngan'], '', skn_trang(e), '') for k, e in SKN.items()] + [(k, SKN_MUC[m][2], '', skn_con(e, m), '') for k, (e, m) in SKN_CON.items()]
PAGES.append((LT_TEN, LT_TEN_TRANG, '', luu_tam, ''))
PAGES.append((CDT_TEN, 'Chín động tác buổi sáng', '', chin_dong_tac, ''))
PAGES.append(('st-hoi-tho.html', 'Hơi thở', '', hoi_tho_tru, ''))
PAGES.append(('suc-khoe-tu-than.html', 'Sức khỏe tự thân', '', suc_khoe_tu_than, ''))
PAGES.append(('cham-soc-duong-sinh.html', 'Chăm sóc & Dưỡng sinh', '', cham_soc_duong_sinh, ''))
for _i, _x in enumerate(CD_PHAN):
    _kh = f"cd-{_x['k']}.html"
    CN_TIEU_DE[_kh] = _t(f"{_x['t']} tại Quảng Ngãi, {_x['gia']}" if _i < 4 else f"{_x['t']} {_x['gia']}" if _x.get('anh') else 'Sách Âm dương Yoga trị liệu ứng dụng')
    CN_MO_TA[_kh] = f"{_x['t']}: {_x['gia']}, {_x['kem']}. {_x['cau']} " + ('Tư vấn, kiểm tra miễn phí.' if _i < 4 else 'Xem cách dùng và lưu ý.' if _x.get('anh') else '')
    ANH_OG[_kh] = 'og/cham-soc-duong-sinh.jpg'
    PAGES.append((_kh, _x['t'], '', cd_trang(_i), ''))
PAGES.append(('404.html', 'Không tìm thấy trang · Đức Nghiêm Trí', 'Trang bạn tìm không còn ở địa chỉ này.', lac_duong, ''))

PAGES = [_cn_doi(*p) for p in PAGES if p[0] not in CN_GOP]
CN_AN = {t for t, *_ in PAGES if t not in CN_GIU and not DUONG[t].startswith('quan-tri')}
CHO_HOAN_THIEN |= CN_AN
KHONG_CHI_MUC |= CN_AN
CN_URL_AN = sorted({'/' + DUONG[t] for t in CN_AN if DUONG[t]}, key=len, reverse=True)
_CN_RE_A = re.compile(r'<a\b([^>]*?)\shref="([^"]*)"([^>]*)>(.*?)</a>', re.S)


def _cn_an_url(u):
    u = u.split('#')[0].split('?')[0]
    if u.startswith(WEB):
        u = u[len(WEB):]
    return u in CN_URL_SET


CN_URL_SET = set(CN_URL_AN) | {u.rstrip('/') for u in CN_URL_AN}


def go_lien_an(html):
    """Trang giữ lại: liên kết trỏ vào trang đang ẩn thành chữ thường (không bấm được), để khách không lạc vào phần đã ẩn."""
    def thay(m):
        if not _cn_an_url(m.group(2)):
            return m.group(0)
        lop = re.search(r'class="[^"]*"', m.group(1) + m.group(3))
        return f'<span{" " + lop.group(0) if lop else ""}>{m.group(4)}</span>'
    return _CN_RE_A.sub(thay, html)


def chi_muc_tim_kiem():
    """Chỉ mục cho trang Tìm kiếm: tên, địa chỉ, mô tả, các tiêu đề mục và chữ của từng trang."""
    ds = []
    for ten, td, mt, than, goc in PAGES:
        if ten in KHONG_CHI_MUC:
            continue
        d = DUONG[ten]
        h = re.sub(r'<(script|style|svg|nav|form)\b.*?</\1>', ' ', than, flags=re.S)
        muc = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>', h, re.S)]
        chu = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
        chu = re.sub(r'&amp;', '&', chu)
        khu = TEN_DUONG.get(d.split('/')[0] + '/', 'Trang chủ') if d else 'Trang chủ'
        ds.append({'t': td.replace(' · Đức Nghiêm Trí', ''), 'u': '/' + d, 'k': khu, 'm': mt, 'h': [x for x in muc if x][:20], 'c': chu[:6000]})
    return ds


if __name__ == '__main__':
    for ten, td, mt, than, goc in PAGES:
        p = file_ra(DUONG[ten])
        p.parent.mkdir(parents=True, exist_ok=True)
        _h = th_html(trang(ten, td, mt, hat_nav(chen_phan_cach(ten, than), goc), goc))
        p.write_text(ngat_dong(go_lien_an(_h) if ten in CN_GIU else _h), encoding='utf-8')  # ngat_dong: Thầy 12/12/2026, chữ không rớt dòng sai chỗ
        print('đã tạo', p.relative_to(SITE))
    # Khung Pháp Lành cho worker (tên nhóm, chữ mã, màu, tên lối): một nguồn duy nhất là build.py
    (pathlib.Path(__file__).parent / 'worker' / 'pl-khung.json').write_text(json.dumps({
        'nhom': [[k, t, PL_CHU[k], PL_MAU[k]] for k, t, _ in PL_NHOM], 'loi': [[k, t] for k, t, *_ in PL_LOI]}, ensure_ascii=False, indent=1), encoding='utf-8')
    # Chỉ mục tìm kiếm (trình duyệt tự tìm, không cần máy chủ)
    (SITE / 'tim-kiem' / 'chi-muc.json').write_text(json.dumps(chi_muc_tim_kiem(), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    for e in SKN_DS:
        (SITE / 'su-kien' / f"{e['slug']}.ics").write_bytes(skn_ics(e).encode())
        # Địa chỉ ngắn để gửi đi ("chia_se"): cùng trang bìa, thẻ chia sẻ trỏ về chính nó. Zalo nhớ ảnh theo địa chỉ, nên đổi bìa thì đổi "og"; ảnh cũ còn bám thì đổi luôn "chia_se".
        _b = (SITE / 'su-kien' / e['slug'] / 'index.html').read_text(encoding='utf-8')
        _c, _m = f"{WEB}/su-kien/{e['slug']}/", f"{WEB}/{e['chia_se']}/"
        _b = _b.replace(f'<link rel="canonical" href="{_c}">', f'<meta name="robots" content="noindex, follow">\n<link rel="canonical" href="{_m}">').replace(f'<meta property="og:url" content="{_c}">', f'<meta property="og:url" content="{_m}">')
        (SITE / e['chia_se']).mkdir(exist_ok=True); (SITE / e['chia_se'] / 'index.html').write_text(_b, encoding='utf-8')
    # Chuyển hướng địa chỉ cũ (.html) sang địa chỉ mới, giữ link đã chia sẻ không bị hỏng
    dong = ['# Sinh tự động bởi build.py. Địa chỉ cũ → địa chỉ mới (301).']
    for cu, moi in list(DUONG.items()) + list(CHUYEN_THEM.items()):
        if cu in LN_TEN or cu.startswith('pe/'):  # 108 Lời nguyện, Practice Engine chưa từng có địa chỉ .html cũ, không cần chuyển hướng
            continue
        if cu in ('index.html', '404.html', 'cong-dong/bai.html') or cu.endswith('/'):
            if cu.endswith('/'):
                dong.append(f'/{cu} /{moi} 301')
                if f'/{cu[:-1]}' not in {x.split()[0] for x in dong[1:]} and f'{cu[:-1]}.html' not in DUONG and f'{cu[:-1]}.html' not in CHUYEN_THEM:
                    dong.append(f'/{cu[:-1]} /{moi} 301')
            continue
        dong.append(f'/{cu} /{moi} 301')
        if cu[:-5] != 'thuc-hanh':  # /thuc-hanh nay là trang Thực hành (12/12/2026)
            dong.append(f'/{cu[:-5]} /{moi} 301')
    dong += ['/le-tot-nghiep.html /su-kien/le-tot-nghiep-2027/ 301', '/su-kien/ /cong-viec/ 302', '/su-kien /cong-viec/ 302']
    dong += [f'/{a}* /{b}:splat 301' for a, b in TH_DOI]  # địa chỉ /phap-lanh/… cũ không có trong danh sách
    (SITE / '_redirects').write_text('\n'.join(dong) + '\n', encoding='utf-8')
    # Đầu trả về cho file tĩnh (17/12/2026, bảng P0 · bảo mật cơ bản): luôn HTTPS, trang quản trị không nhúng khung, không lưu đệm.
    (SITE / '_headers').write_text('''/*
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
/quan-tri/*
  X-Frame-Options: DENY
  Cache-Control: no-store
  X-Robots-Tag: noindex, nofollow
''', encoding='utf-8')
    # Sơ đồ trang cho Google. Ngày sửa từng trang ghi ở noi-dung/ngay-sua.json: chữ trong trang đổi thì ngày mới đổi.
    _so_ngay = pathlib.Path(__file__).parent / 'noi-dung' / 'ngay-sua.json'
    _cu = json.loads(_so_ngay.read_text(encoding='utf-8')) if _so_ngay.exists() else {}
    _moi, _hom_nay = {}, __import__('datetime').date.today().isoformat()

    def ngay_sua(t):
        than = next(x[3] for x in PAGES if x[0] == t)
        dau = __import__('hashlib').sha256(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', than)).encode()).hexdigest()[:12]
        o = _cu.get(DUONG[t], {})
        _moi[DUONG[t]] = o if o.get('dau') == dau else {'dau': dau, 'ngay': _hom_nay}
        return _moi[DUONG[t]]['ngay']

    ds = [t for t, *_ in PAGES if t not in KHONG_CHI_MUC]
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f"  <url><loc>{WEB}/{DUONG[t]}</loc><lastmod>{ngay_sua(t)}</lastmod></url>\n" for t in ds) + '</urlset>\n', encoding='utf-8')
    _so_ngay.write_text(json.dumps(_moi, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /quan-tri\nDisallow: /api/\nSitemap: {WEB}/sitemap.xml\nSitemap: {WEB}/sitemap-nhat-ky.xml\n', encoding='utf-8')
    print('đã tạo tim-kiem/chi-muc.json, _redirects, sitemap.xml, robots.txt')
    # Các Góc bài đọc: hồ sơ quản trị từng bài (Thầy 11/12/2026). Từ khóa lấy từ tên chủ đề + tên bài; Thầy sửa thêm được sau.
    for _g in GOC_DS:
        (pathlib.Path(__file__).parent / 'noi-dung' / f"{_g['khoa']}.json").write_text(json.dumps([{
            'tieu_de': b['ten'], 'danh_muc': _g['danh_muc'], 'chu_de': b['cd'], 'trinh_do': 'Cơ bản', 'loai': _g.get('loai', 'Kiến thức và thực hành'), 'trang_thai': 'Đã biên soạn',
            **({'doi_tuong': _g['doi_tuong']} if _g.get('doi_tuong') else {}), **({'tac_gia': _g['tac_gia']} if _g.get('tac_gia') else {}),
            'tu_khoa': [b['cd'].lower()] + [x for x in re.split(r'[,–?:]\s*', b['ten'].lower()) if x][:2], 'anh': f"/assets/img/{b['anh']}-720.jpg",
            'dia_chi': '/' + DUONG[b['khoa']], 'thu_tu': b['so']} for b in GOC_BAI[_g['khoa']]], ensure_ascii=False, indent=1), encoding='utf-8')
    # 84 Asana: bảng xuất dữ liệu (mở bằng Excel/Google Sheets) để Thầy rà soát, không đưa lên web
    import csv as _csv
    with open(AS_DIR / 'xuat-84-asana.csv', 'w', encoding='utf-8-sig', newline='') as _f:
        _w = _csv.writer(_f)
        _cot = ['id', 'source_number', 'source_name', 'name_on_painting', 'name_in_text', 'sanskrit_name', 'transliteration', 'vietnamese_name', 'alternate_names',
                'source_note', 'source_reference', 'reconstruction_status', 'posture_types', 'primary_domain', 'secondary_domains', 'levels',
                'classification_status', 'publication_status', 'professional_status', 'research_notes']
        _w.writerow(_cot + ['con_thieu_de_cong_khai'])
        for _a in AS_DS:
            _w.writerow([', '.join(_a.get(c) or []) if isinstance(_a.get(c), list) else (_a.get(c) or '') for c in _cot] + [', '.join(as_thieu(_a))])
