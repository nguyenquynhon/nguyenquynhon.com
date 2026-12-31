"""Bộ hình màu dễ hiểu cho người trung niên (Thầy dặn 23/12/2026): python3 anh-goc/hinh/tao_hinh.py

Ghi SVG vào site/assets/img/hinh/. Đồ vật quen thuộc lấy từ Fluent Emoji Flat (Microsoft, giấy phép MIT,
xem GIAY-PHEP-FLUENT.txt), giữ trong nguon.json. Động tác chăm sóc thì tự vẽ (hàm bên dưới), khung 64x64.
Thêm hình: chép phần tử vào nguon.json rồi thêm một dòng vào LAY.
"""
import json
import pathlib
import re

GOC = pathlib.Path(__file__).parent
RA = GOC.parents[1] / 'site/assets/img/hinh'
NGUON = json.loads((GOC / 'nguon.json').read_text())

LAY = {  # tên file: tên trong bộ Fluent
    'tam': 'shower', 'ao-am': 'coat', 'khan': 'scarf', 'tat': 'socks', 'nghi': 'bed', 'ngu': 'person-in-bed-light',
    'thai': 'pregnant-woman-light', 'tim': 'anatomical-heart', 'thuoc': 'pill', 'vet-thuong': 'adhesive-bandage', 'sot': 'face-with-thermometer',
    'xuong': 'bone', 'phoi': 'lungs', 'mau': 'drop-of-blood', 'lich': 'tear-off-calendar', 'com': 'pot-of-food', 'to-nong': 'steaming-bowl',
    'nuoc-am': 'teacup-without-handle', 'ca-phe': 'hot-beverage', 'sua': 'glass-of-milk', 'da-lanh': 'ice', 'nuoc-ngot': 'cup-with-straw',
    'dua': 'coconut', 'ca-tim': 'eggplant', 'rau': 'leafy-green', 'la': 'herb', 'nang': 'sun', 'sang-som': 'sunrise', 'trang': 'crescent-moon',
    'thu-gian': 'relieved-face', 'met': 'face-with-spiral-eyes', 'di-bo': 'person-walking-light', 'chuong': 'bell', 'chap-tay': 'folded-hands-light',
    'nha': 'house', 'may-tinh': 'laptop', 'sach': 'open-book', 'gio-thoi': 'wind-face', 'dong-ho': 'alarm-clock',
    'goi': 'telephone-receiver', 'cam': 'prohibited', 'canh-bao': 'warning', 'yeu-thuong': 'heart-hands-light', 'bang': 'scroll', 'tot-nghiep': 'graduation-cap',
    'benh-vien': 'hospital', 'y-si': 'man-health-worker-light', 'thien': 'man-in-lotus-position-light', 'chan': 'foot-light',
    'hoi': 'red-question-mark', 'noi-chuyen': 'speech-balloon', 'ban-tay': 'raised-back-of-hand-light', 'nang-luong': 'sparkles',
    'lua': 'fire', 'ban-do': 'round-pushpin', 'dieu-khac': 'memo',
    'banh-rang': 'gear', 'la-ban': 'compass', 'sen': 'lotus', 'nui': 'sunrise-over-mountains', 'tien': 'money-bag', 'khien': 'shield',
    'the-ten': 'identification-card', 'dia-cau': 'globe-showing-asia-australia', 'giang-vien': 'man-teacher-light', 'am-duong': 'yin-yang', 'hoc-vien': 'student-light',
    'mat': 'eye', 'tai': 'ear-light', 'tho-phao': 'face-exhaling', 'khoa': 'locked', 'xong': 'check-mark-button', 'cao-tuoi': 'older-person-light', 'kham': 'stethoscope', 'chia-khoa': 'key',
}
DA, DA_TOI, TOC, KHAN = '#F0C3A2', '#D99E7E', '#4A2E25', '#7DBE8E'
VANG, DO, KEM = '#F7C744', '#F0563A', '#FFF6E0'


def lay(ten):
    ruot, pha = NGUON[ten], ten.replace('-', '')
    return re.sub(r'(id="|url\(#|href="#)', lambda m: m[1] + pha, ruot)


def dat(ten, x, y, co=1.0, xoay=0, lat=False):
    """Đặt một hình Fluent (32x32), tâm ở (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({xoay}) scale({-co if lat else co} {co}) translate(-16 -16)">{lay(ten)}</g>'


def net(d, mau=VANG, day=2.6, them=''):
    return f'<path d="{d}" fill="none" stroke="{mau}" stroke-width="{day}" stroke-linecap="round" stroke-linejoin="round" {them}/>'


def mui_ten(d, dau, mau=VANG, day=2.8):
    return net(d, mau, day) + net(dau, mau, day)


def huyet(x, y, r=3):
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.1}" fill="{DO}" opacity=".3"/><circle cx="{x}" cy="{y}" r="{r}" fill="{DO}"/>'


# lưng nhìn từ sau, khăn quấn ngang hông
LUNG = (f'<path d="M4 64c0-14 1-28 7-33 4-3.4 11-4.500 15-7V17h12v7c4 2.500 11 3.600 15 7 6 5 7 19 7 33z" fill="{DA}"/>'
        f'<path d="M15.500 42c1.500 6 2 14 2 22M48.500 42c-1.500 6-2 14-2 22" fill="none" stroke="{DA_TOI}" stroke-width="1.800" stroke-linecap="round"/>'
        f'<ellipse cx="32" cy="11" rx="9.500" ry="10.500" fill="{TOC}"/><path d="M26 21.500c3.500 2.500 8.500 2.500 12 0v2c-3.500 2.500-8.500 2.500-12 0z" fill="{DA_TOI}"/>')
KHAN_HONG = f'<path d="M17.500 55h29v9h-29z" fill="{KHAN}"/>'


def nguoi_dung(sau=''):
    """Cả người nhìn từ sau, đứng thẳng."""
    return (sau + f'<path d="M27 15h10v4c5 1 9 2.500 10 7l3 17c.4 3-3.600 3.600-4.300 1L42 30l-.5 12 .5 19c0 3.200-6.500 3.200-7 0L32 45l-3 16c-.5 3.200-7 3.200-7 0l.5-19L22 30l-3.700 14c-.7 2.600-4.700 2-4.300-1l3-17c1-4.500 5-6 10-7z" fill="{DA}"/>'
            f'<path d="M22.300 37h19.400l.2 11h-8.400L32 45l-1.500 3h-8.400z" fill="{KHAN}"/><ellipse cx="32" cy="9" rx="6.500" ry="7.500" fill="{TOC}"/>')


XANH = '#9BD3E0'


def nua_nguoi(ao=KHAN, vai=0):
    """Nửa người nhìn từ trước, mắt nhắm; vai > 0 là vai nâng lên."""
    v = 26 - vai
    return (f'<path d="M12 64c-1-20 1-34 14-{39 + vai / 2} 3 3 9 3 12 0 13 5 15 19 14 {39 + vai / 2}z" fill="{ao}"/>' if not vai else
            f'<path d="M8 64c-1-16-1-30 3-38 3-5 11-2 15 2 3 3 9 3 12 0 4-4 12-7 15-2 4 8 4 22 3 38z" fill="{ao}"/>') + (
        f'<path d="M28 20h8v8h-8z" fill="{DA_TOI}"/><ellipse cx="32" cy="13" rx="9" ry="10.500" fill="{DA}"/><path d="M22.500 13C21 5 26 2 32 2s11 3 9.500 11c-2-4-4-5-5-5.500-3 1.500-7 1.500-9 .5-2 1-4 2.500-5 5z" fill="{TOC}"/>'
        '<path d="M27 14.500c1 1 2.200 1 3.200 0M33.800 14.500c1 1 2.200 1 3.200 0" fill="none" stroke="#7A4A3A" stroke-width="1.200" stroke-linecap="round"/>')


def dung_truoc(tay='', chan=''):
    """Người đứng nhìn từ trước; tay, chân thay được."""
    return ((chan or '<path d="M26 40h12l2 21h-6L32 46l-2 15h-6z" fill="#3E6FA8"/>') + tay
            + f'<path d="M30 17h4v6h-4z" fill="{DA_TOI}"/><path d="M25 22c4 1.500 10 1.500 14 0 1.500 6 1 13 0 19H25c-1-6-1.500-13 0-19z" fill="{KHAN}"/>'
            f'<ellipse cx="32" cy="11" rx="6.500" ry="7.500" fill="{DA}"/><path d="M25.500 11c-1-7 3-9 6.500-9s7.500 2 6.500 9c-2-4-4-4-5-5-3 1-6 1-8 5z" fill="{TOC}"/>')


def tay_net(d):
    return f'<path d="{d}" fill="none" stroke="{DA}" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/>'


def vong(x, y, r, mau=VANG):
    """Mũi tên xoay tròn."""
    return mui_ten(f'M{x + r} {y}a{r} {r} 0 1 1-{r * .9:.1f}-{r}', f'M{x - r * .45:.1f} {y - r - 4}l{r * .5:.1f} 4-{r * .5:.1f} 4', mau, 2.8)


def nam(sang=''):
    """Người nằm ngửa trên giường, nhìn ngang."""
    return (f'<path d="M3 47h58v5H3zM7 52h4v9H7zM53 52h4v9h-4z" fill="#B9824F"/><path d="M4 41h56v6H4z" fill="{KEM}"/><path d="M4 36c0-3 12-3 13 0l1 5H4z" fill="#C9DDEE"/>{sang}'
            f'<path d="M17 41c0-6 4-9 10-9 8 0 16 3 31 5 2 .5 2 4 0 4z" fill="{KHAN}"/><circle cx="12" cy="31" r="6.500" fill="{DA}"/><path d="M6 33c-2-6 1-10 6-9-1 2-3 3-3.500 5-.4 2-1 3-2.500 4z" fill="{TOC}"/>')


def mat_nguoi(them=''):
    return f'<g transform="translate(0 1)">{dat("man-light", 32, 32, 1.95)}</g>' + them


def may_say(x, y, xoay=0, co=1.0, lat=False):
    """Máy sấy tóc, miệng gió hướng sang phải ở (x, y), kèm ba luồng gió ấm."""
    return (f'<g transform="translate({x} {y}) rotate({xoay}) scale({co} {-co if lat else co})">'
            + net('M4-5.500c3-2 5 2 8 0M4 0c3-2 5 2 8 0M4 5.500c3-2 5 2 8 0', '#F08A3A', 2.4)
            + '<path d="M-17 5h8l-2 17c-.3 2.500-6.400 2.500-6.700 0z" fill="#2F7F78"/><circle cx="-13" cy="0" r="9.500" fill="#3FA79B"/><path d="M-12-9.500 0-6V6l-12 3.500z" fill="#3FA79B"/><path d="M-2.500-7H1.500V7h-4z" fill="#24524E"/><circle cx="-14" cy="0" r="4.300" fill="#24524E"/></g>')


TAY = 'raised-back-of-hand-light'
NGON = 'backhand-index-pointing-down-light'
# gương mặt lớn nhìn từ trước, mắt nhắm
MAT_TO = (f'<path d="M6 64c0-11 5-15 17-18h18c12 3 17 7 17 18z" fill="{KHAN}"/><path d="M26 40h12v8c-3 3-9 3-12 0z" fill="{DA_TOI}"/><ellipse cx="32" cy="26" rx="15" ry="18" fill="{DA}"/>'
          f'<path d="M16.500 27C13 10 22 4 32 4s19 6 15.500 23c-2-8-5-11-8-12-6 2-13 2-17 1-3 3-4 6-6 11z" fill="{TOC}"/><path d="M23.500 28c1.500 1.600 3.500 1.600 5 0M35.500 28c1.500 1.600 3.500 1.600 5 0M28 36.500c2.500 1.800 5.500 1.800 8 0" fill="none" stroke="#7A4A3A" stroke-width="1.500" stroke-linecap="round"/>')
VE = {
    # nằm sấp trên giường, hai bàn tay đang xoa lưng
    'xoa-bop': f'<path d="M3 47h58v5H3zM8 52h4v9H8zM52 52h4v9h-4z" fill="#B9824F"/><path d="M4 42h56v5H4z" fill="{KEM}"/>'
               f'<path d="M15 41c1-5 6-9.500 14-9.500 9 0 13 2.500 20 4.500l10 2c2 .6 2 4 0 4H15z" fill="{DA}"/><path d="M35 32.200c5 .9 9 2.600 14 3.800l1 6H34z" fill="{KHAN}"/>'
               f'<circle cx="11" cy="36" r="6.500" fill="{DA}"/><path d="M4.500 36a6.500 6.500 0 0 1 12.500-2.500c-2-.6-4 .5-5 2.500-2 1-5 1-7.500 0z" fill="{TOC}"/>'
               + dat('palm-down-hand-light', 20, 25, .62, 62) + dat('palm-down-hand-light', 34, 24.500, .62, 62)
               + net('M10 14c3-6 9-8 14-6M44 14c-3-6-8-8-13-7', VANG, 2.4),
    # hai bàn tay miết từ giữa lưng ra hai bên
    'trai-co': LUNG + KHAN_HONG + dat(TAY, 22, 42, .62, -38) + dat(TAY, 42, 42, .62, 38, True)
               + mui_ten('M26 29H12', 'M16 25l-4 4 4 4') + mui_ten('M38 29h14', 'M48 25l4 4-4 4'),
    # đốt sống lưng, ngón tay ấn cạnh cột sống
    'cot-song': LUNG + KHAN_HONG + ''.join(f'<rect x="{27.5 - i * .3:.1f}" y="{25 + i * 6}" width="{9 + i * .6:.1f}" height="4.600" rx="2" fill="{KEM}" stroke="#B9824F" stroke-width="1"/>' for i in range(5))
                + dat(NGON, 47, 31, .8, 38),
    # hai đường kinh chạy dọc cả người
    'kinh-lac': nguoi_dung() + net('M29 20c-1 8-1.500 14-2 22v17M35 20c1 8 1.500 14 2 22v17', DO, 2) + ''.join(f'<circle cx="{x}" cy="{y}" r="1.900" fill="{VANG}"/>' for x, y in ((28.4, 26), (35.6, 26), (27.6, 36), (36.4, 36), (27, 47), (37, 47), (27, 57), (37, 57)))
                + mui_ten('M7 18v30', 'M2.500 43 7 48l4.500-5') + mui_ten('M57 18v30', 'M52.500 43l4.500 5 4.500-5'),
    # ngón tay ấn đúng một điểm trên vai
    'bam-huyet': LUNG + KHAN_HONG + huyet(20, 47, 2.2) + huyet(44, 47, 2.2) + huyet(20, 38, 3.2) + dat(NGON, 21.5, 24, .92, 4)
                 + net('M8 35l-5-2M9 43l-5 2', VANG, 2.4),
    # gương mặt có các điểm, ngón tay ấn
    'dien-chan': f'<g transform="translate(-2 2)">{dat("man-light", 32, 32, 1.95)}</g>' + ''.join(huyet(x, y, 1.9) for x, y in ((30, 15), (21, 41), (40, 41), (30, 54.500))) + dat(NGON, 49, 15, .72, 42),
    # chăm một vùng: lưng, vùng vai gáy đỏ lên
    'mot-vung': LUNG + KHAN_HONG + f'<ellipse cx="32" cy="32" rx="17" ry="8" fill="{DO}" opacity=".28"/><ellipse cx="32" cy="32" rx="10.500" ry="5" fill="{DO}" opacity=".75"/>',
    'toan-than': f'<g stroke="{VANG}" stroke-width="7" stroke-linejoin="round" opacity=".55">{nguoi_dung()}</g>' + nguoi_dung(),
    # hai bàn chân trong chậu gỗ, lá và hơi ấm
    'ngam-chan': f'<path d="M19 4h9v30h-9zM36 4h9v30h-9z" fill="{DA}"/><path d="M18 0h11v10H18zM35 0h11v10H35z" fill="#3E6FA8"/><ellipse cx="32" cy="33" rx="26" ry="7" fill="#8A5A33"/><ellipse cx="32" cy="33.500" rx="22.500" ry="5" fill="#7CCBE0"/>'
                 f'<path d="M19 32.500h9c0 2.500-9 2.500-9 0zM36 32.500h9c0 2.500-9 2.500-9 0z" fill="{DA_TOI}"/><path d="M6 33c0 4 11.500 7 26 7s26-3 26-7l-4 24c-.5 3.500-10 5.500-22 5.500S10.500 60.500 10 57z" fill="#B9824F"/>'
                 '<path d="M7.500 43c5 3.500 14 5 24.500 5s19.500-1.500 24.500-5l-.7 4c-5 3-13.500 4.500-23.800 4.500S13.200 50 8.200 47z" fill="#6E4526"/>'
                 '<path d="M12 34c2-3 5-3 6-1-2 2-4 2.500-6 1zM47 35c1-3 5-3.500 6-1.500-1.500 2-4 2.500-6 1.500zM29 36.500c2-2.500 5-2 6 0-2 1.500-4 1.500-6 0z" fill="#3FA34D"/>' + net('M10 24c-3-3 3-6 0-10M54 24c3-3-3-6 0-10', KEM, 2.4),
    # ngồi bên nồi lá xông
    'xong-hoi': f'<path d="M12 64c0-13 4-21 12-23v-6h16v6c8 2 12 10 12 23z" fill="{DA}"/><ellipse cx="32" cy="21" rx="12.500" ry="14.500" fill="{DA}"/><path d="M19 22C17 9 24 4 32 4s15 5 13 18c-2-6-5-9-8-10-5 2-11 2-15 1-2 3-2 6-3 9z" fill="{TOC}"/>'
                '<path d="M25.500 23c1.200 1.300 2.800 1.300 4 0M34.500 23c1.200 1.300 2.800 1.300 4 0M29 30c2 1.500 4 1.500 6 0" fill="none" stroke="#7A4A3A" stroke-width="1.500" stroke-linecap="round"/>'
                '<path d="M14 49h36l-2.500 12c-.4 2-2 3-4 3h-23c-2 0-3.600-1-4-3z" fill="#9AA3AD"/><path d="M11 46h42v4.500H11z" fill="#C9D0D6"/><path d="M18 46c0-5 4-7 8-6 0 4-3 6-8 6zM46 46c0-5-4-7-8-6 0 4 3 6 8 6zM27 46c0-6 3-8 5-9 2 1 5 3 5 9z" fill="#3FA34D"/>'
                + net('M9 40c-5-5 4-9 0-15s3-8 1-12M55 40c5-5-4-9 0-15s-3-8-1-12', '#DDEFF2', 3),
    # vai gáy tự kéo giãn: nghiêng đầu
    'gian-co': f'<path d="M6 64c0-12 3-19 11-21.500 4-1.300 7-2 8.500-3.500l1-7h11l2 7c1.500 1.500 4.500 2.200 8.500 3.500C55 45 58 52 58 64z" fill="{KHAN}"/><path d="M26 34l-.7 6c3 4 10 4 14 0l-2-7z" fill="{DA_TOI}"/>'
               f'<g transform="rotate(24 32 34)"><ellipse cx="31" cy="20" rx="11" ry="13" fill="{DA}"/><path d="M19.500 20C18 8 24 4 31 4s13 4 11.500 16c-2-5-3-7-6-8-4 1.500-9 1.500-12 .5-3 2-4 4-5 7.500z" fill="{TOC}"/></g>'
               + mui_ten('M14 24C15 13 20 7 28 4', 'M22.500 2.500 28.500 4l-2.500 5.500'),
    # tay đặt bụng, thở sâu
    'tho-bung': f'<ellipse cx="32" cy="12" rx="9" ry="10.500" fill="{DA}"/><path d="M22.500 12C21 4 26 1 32 1s11 3 9.500 11c-2-4-4-5-5-5.500-3 1.500-7 1.500-9 .5-2 1-4 2.500-5 5z" fill="{TOC}"/><path d="M28 20h8v6h-8z" fill="{DA_TOI}"/><path d="M12 64c-1-20 1-34 14-39 3 3 9 3 12 0 13 5 15 19 14 39z" fill="{KHAN}"/>'
                f'<circle cx="32" cy="48" r="11" fill="{VANG}" opacity=".55"/>' + dat('rightwards-hand-light', 24, 49, .62, -8) + dat('rightwards-hand-light', 41, 47, .62, 8, True) + net('M4 34c4-4 4-8 0-12M60 34c-4-4-4-8 0-12', '#DDEFF2', 2.6),
    # đau thắt lưng
    'dau-lung': LUNG + KHAN_HONG + f'<ellipse cx="32" cy="48" rx="13" ry="8" fill="{DO}" opacity=".3"/><ellipse cx="32" cy="48" rx="7.500" ry="4.800" fill="{DO}" opacity=".8"/>' + net('M5 14l5 4M3 22l6 1M59 14l-5 4M61 22l-6 1', DO, 2.6),
    'dau-goi': dat('leg-light', 32, 32, 1.95) + f'<circle cx="43" cy="28" r="9" fill="{DO}" opacity=".3"/><circle cx="43" cy="28" r="5" fill="{DO}" opacity=".85"/>' + net('M56 18l4-3M58 27h5M56 36l4 3', DO, 2.6),
    'chan-sung': dat('leg-light', 32, 32, 1.95) + f'<ellipse cx="38" cy="44" rx="9" ry="12" fill="{DO}" opacity=".55"/>',
    'sung-do': dat('foot-light', 32, 34, 1.9) + f'<circle cx="42" cy="34" r="12" fill="{DO}" opacity=".35"/><circle cx="42" cy="34" r="7" fill="{DO}" opacity=".85"/>' + net('M50 14c-3-3 3-5 0-9M40 14c-3-3 3-5 0-9', VANG, 2.6),
    # bụng khó chịu, hai tay ôm bụng
    'bung': f'<ellipse cx="32" cy="12" rx="9" ry="10.500" fill="{DA}"/><path d="M22.500 12C21 4 26 1 32 1s11 3 9.500 11c-2-4-4-5-5-5.500-3 1.500-7 1.500-9 .5-2 1-4 2.500-5 5z" fill="{TOC}"/><path d="M28 20h8v6h-8z" fill="{DA_TOI}"/><path d="M12 64c-1-20 1-34 14-39 3 3 9 3 12 0 13 5 15 19 14 39z" fill="#6FA6C9"/>'
            f'<circle cx="32" cy="47" r="12" fill="{DO}" opacity=".75"/>' + dat('rightwards-hand-light', 21, 50, .6, -8) + dat('rightwards-hand-light', 43, 50, .6, 8, True),
    # nằm trên giường mà mắt vẫn mở, trăng đã lên
    'mat-ngu': dat('person-in-bed-light', 32, 38, 1.75) + dat('crescent-moon', 50, 13, .75) + dat('alarm-clock', 26, 13, .7),
    'nhom': ''.join(f'<path d="M{x - 11} 62c0-13 3-19 11-19s11 6 11 19z" fill="{ao}"/><circle cx="{x}" cy="{y}" r="7.500" fill="{DA}"/><path d="M{x - 7.5} {y}c-1-7 3-9 7.500-9s8.500 2 7.500 9c-2-3-4-4.500-6-5-3 1-6 1.500-9 5z" fill="{TOC}"/>' for x, y, ao in ((14, 34, '#6FA6C9'), (50, 34, '#E1B65B'))) + f'<path d="M19 64c0-16 4-23 13-23s13 7 13 23z" fill="{KHAN}"/><circle cx="32" cy="29" r="9" fill="{DA}"/><path d="M23 29c-1-8 3-11 9-11s10 3 9 11c-2-4-4-5-6-6-4 1.500-9 1.500-12 6z" fill="{TOC}"/>',
    # giơ hai tay, xoay nhẹ các khớp
    'van-khop': f'<path d="M30 20h4v6h-4z" fill="{DA_TOI}"/><path d="M26 24 13 11M38 24 51 11" stroke="{DA}" stroke-width="6" stroke-linecap="round"/><path d="M25 23c4 2 10 2 14 0 1.500 6 1 13 0 18H25c-1-5-1.500-12 0-18z" fill="{KHAN}"/><path d="M25 40h14l2 21h-6.500L32 46l-2.500 15H23z" fill="#3E6FA8"/><ellipse cx="32" cy="13" rx="7" ry="8" fill="{DA}"/><path d="M25 13c-1-7 3-9 7-9s8 2 7 9c-2-4-4-4-5-5-3 1-7 1-9 5z" fill="{TOC}"/>' + ''.join(huyet(x, y, 2) for x, y in ((26, 25), (38, 25), (19, 17.5), (45, 17.5), (28, 50), (36.5, 50))) + mui_ten('M7 40c-3-7-2-13 2-18', 'M3.500 25 9 22l2 6') + mui_ten('M57 40c3-7 2-13-2-18', 'M60.500 25 55 22l-2 6'),
    # măng tre
    'mang': '<path d="M20 60c-4-18 2-38 12-54 10 16 16 36 12 54z" fill="#8A6A3F"/><path d="M20 60c-3-12 1-22 12-30 11 8 15 18 12 30z" fill="#B48A4E"/><path d="M21 60c0-8 4-14 11-18 7 4 11 10 11 18z" fill="#E6CF9A"/><path d="M32 6c-2 6-2 9 0 14 2-5 2-8 0-14z" fill="#6DB35A"/><path d="M12 60h40" stroke="#6E4526" stroke-width="4" stroke-linecap="round"/>',
    # chuông xoay và dùi gỗ
    'chuong-xoay': '<ellipse cx="29" cy="32" rx="22" ry="6" fill="#8A5A1E"/><path d="M7 32c0 16 9 24 22 24s22-8 22-24c-1 3.500-10 6-22 6S8 35.500 7 32z" fill="#F0B93A"/><path d="M12 42c2 7 7 11 13 12.500" fill="none" stroke="#FFE9A8" stroke-width="2.600" stroke-linecap="round"/><path d="M58 8 42 34" stroke="#B9824F" stroke-width="5" stroke-linecap="round"/><path d="M46 28 42 34" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>' + net('M14 22c-3-4 2-7 0-12M27 20c-3-4 2-7 0-12', '#DDEFF2', 2.6),
    # ---- đợt 3 (23/12/2026): từng bước của năm bài thực hành và trang An toàn ----
    'ngoi-ghe': f'<path d="M14 8h5v53h-5z" fill="#B9824F"/><path d="M14 38h30v5H14zM39 43h5v18h-5z" fill="#8A5A33"/><path d="M22 38c-1-8-1-15 3-18 3-2 8-1 9 2 2 5 1 11 1 16z" fill="{KHAN}"/><path d="M24 34h22c3 0 4 2 4 4v20h-6V41H24z" fill="#3E6FA8"/><path d="M43 57h12v5H43z" fill="{TOC}"/>'
                f'<path d="M29 24l6 11h9" fill="none" stroke="{DA}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/><circle cx="30" cy="11" r="7.500" fill="{DA}"/><path d="M23 14c-3-9 3-12 8-11 4 0 6 2 6 5-4-1-7 0-8 2-1 3-3 4-6 4z" fill="{TOC}"/>' + mui_ten('M8 40V14', 'M4 18l4-5 4 5'),
    'nang-vai': nua_nguoi(vai=6) + mui_ten('M9 20V6', 'M5 10l4-5 4 5') + mui_ten('M55 20V6', 'M51 10l4-5 4 5'),
    'thu-cam': f'<path d="M10 64c0-13 4-20 14-22l1-9h13l1 9c6 2 10 8 10 22z" fill="{KHAN}"/><path d="M24 30h14l1 12c-4 4-12 4-16 0z" fill="{DA_TOI}"/><path d="M18 20C18 8 26 4 34 5c8 1 12 7 11 14l3 5c.6 1-.3 1.600-2 1.800l-.4 4c-.3 3-3 4-7 3.500-9 1-20-1-20.600-13.300z" fill="{DA}"/><path d="M17 24C13 9 22 2 32 2c8 0 13 4 13 10-8-2-13 0-14 4-1 5-4 6-6 6-1 5-4 6-8 2z" fill="{TOC}"/>' + mui_ten('M62 30H50', 'M54 26l-4.500 4 4.500 4'),
    'ap-gay': LUNG + KHAN_HONG + f'<ellipse cx="32" cy="29" rx="16" ry="8" fill="{VANG}" opacity=".5"/>' + dat(TAY, 22, 28, .6, 62) + dat(TAY, 42, 28, .6, -62, True) + net('M10 20c-3-3 3-5 0-9M54 20c-3-3 3-5 0-9', VANG, 2.4),
    'hit-vao': nua_nguoi() + f'<circle cx="32" cy="48" r="13" fill="{VANG}"/>' + net('M20 48h-5M17.500 45.500 15 48l2.500 2.500M44 48h5M46.500 45.500 49 48l-2.500 2.500', KEM, 2) + mui_ten('M5 28c6 0 12-2 17-8', 'M16.500 19l6-.5.5 6', XANH) + mui_ten('M59 28c-6 0-12-2-17-8', 'M47.500 19l-6-.5-.5 6', XANH),
    'ngung-tho': nua_nguoi() + f'<circle cx="32" cy="48" r="12" fill="{VANG}"/><path d="M27 42h3.500v12H27zM33.500 42H37v12h-3.500z" fill="#5A3A12"/>',
    'tho-ra': nua_nguoi() + f'<circle cx="32" cy="48" r="6.500" fill="{VANG}"/>' + net('M16 48h5M18.500 45.500 21 48l-2.500 2.500M48 48h-5M45.500 45.500 43 48l2.500 2.500', KEM, 2) + mui_ten('M23 20C18 26 11 28 5 28', 'M9.500 23.500 4.500 28l5 4', XANH) + mui_ten('M41 20c5 6 12 8 18 8', 'M54.500 23.500 59.500 28l-5 4', XANH),
    'xoay-co-tay': dat(TAY, 32, 25, 1.25) + f'<path d="M25 44h14v18H25z" fill="{KHAN}"/>' + mui_ten('M50 42c2 9-34 9-36 0', 'M10 46.500l3.800-5 4.700 4'),
    'xoay-vai': LUNG + KHAN_HONG + vong(12, 34, 8) + f'<g transform="translate(64 0) scale(-1 1)">{vong(12, 34, 8)}</g>' + huyet(18, 38, 2.4) + huyet(46, 38, 2.4),
    'xoay-hong': dung_truoc(tay_net('M26 25l-7 8 6 6') + tay_net('M38 25l7 8-6 6')) + mui_ten('M52 40c2 9-42 9-40 0', 'M8 44.500 12 39l5 4'),
    'vuon-tay': dung_truoc(tay_net('M26 25 20 4') + tay_net('M38 25 44 4')) + mui_ten('M10 26V8', 'M6 12l4-5 4 5') + mui_ten('M54 26V8', 'M50 12l4-5 4 5'),
    'vung-tay': dung_truoc(tay_net('M26 25 10 32') + tay_net('M38 25l6 8-9 5'), '<path d="M25 40h14l4 9-3 12h-6l2-11-4-4-4 4 2 11h-6l-3-12z" fill="#3E6FA8"/>') + mui_ten('M6 44c5 9 20 10 26 9', 'M27 49l5.500 4-4.500 5') + mui_ten('M58 26c-2-5-6-8-10-9', 'M53 14l-5.500 2.500 3 5'),
    'nam-ngua': nam(),
    # Dưỡng sinh buổi tối (Thầy Nhơn 31/12/2026): sấy ấm bốn vùng, kéo gối về ngực
    'say-chan': f'<ellipse cx="32" cy="54" rx="24" ry="8" fill="{VANG}" opacity=".45"/>' + dat('foot-light', 40, 37, 1.45) + may_say(19, 20, 38, .72),
    'say-lung': LUNG + KHAN_HONG + f'<ellipse cx="32" cy="38" rx="7" ry="15" fill="{VANG}" opacity=".7"/>' + net('M32 25v26', '#F08A3A', 2.4, 'stroke-dasharray="1 5"') + may_say(46, 40, 180, .74, True),
    'say-gay': LUNG + KHAN_HONG + f'<ellipse cx="32" cy="24" rx="12" ry="7" fill="{VANG}" opacity=".75"/>' + may_say(46, 24, 176, .74, True),
    'say-bung': f'<path d="M10 0h44c-3 12-4 22-2 32 2 11 4 21 3 32H9c-1-11 1-21 3-32C14 22 13 12 10 0z" fill="{DA}"/><path d="M8.500 54h47l.3 10H8.200z" fill="{KHAN}"/><circle cx="32" cy="32" r="16" fill="{VANG}" opacity=".5"/><ellipse cx="32" cy="35" rx="1.600" ry="2.300" fill="{DA_TOI}"/>' + may_say(46, 33, 178, .74, True),
    # nằm sấp: Nhân sư chống cẳng tay, Hổ mang thấp chống bàn tay
    'nhan-su': '<path d="M3 50h58v5H3zM7 55h4v7H7zM53 55h4v7h-4z" fill="#B9824F"/>' + f'<path d="M4 45h56v5H4z" fill="{KEM}"/>' + f'<path d="M57 43.500 38 42" stroke="#3E6FA8" stroke-width="6" stroke-linecap="round"/><path d="M41 45c-7 0-12-3-15-8l-5-9c2-4 8-5 11-1 2 6 5 10 12 12z" fill="{KHAN}"/>'
               f'<path d="M25 30l-3 13H11" fill="none" stroke="{DA_TOI}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/><circle cx="22" cy="18" r="7" fill="{DA}"/><path d="M17.500 12.500c4-5 13-3 13 4 0 4-2 6-5 7 0-4-2-7-8-11z" fill="{TOC}"/>'
               + mui_ten('M8 30c-1-7 1-13 5-18', 'M7 14.500l6.500-3 1 7'),
    'keo-goi': (f'<path d="M3 47h58v5H3zM7 52h4v9H7zM53 52h4v9h-4z" fill="#B9824F"/><path d="M4 41h56v6H4z" fill="{KEM}"/><path d="M4 36c0-3 12-3 13 0l1 5H4z" fill="#C9DDEE"/>'
                f'<path d="M34 38.500h23" stroke="#3E6FA8" stroke-width="5" stroke-linecap="round"/><path d="M57 38v-4" stroke="{DA}" stroke-width="4" stroke-linecap="round"/>'
                f'<path d="M16 41c0-6 4-9 10-9 5 0 9 2 12 5v4z" fill="{KHAN}"/><path d="M35 37 29 20" stroke="#3E6FA8" stroke-width="7" stroke-linecap="round"/><path d="M29 20l14 8" stroke="#3E6FA8" stroke-width="6" stroke-linecap="round"/><path d="M43 28l4-1" stroke="{DA}" stroke-width="4.500" stroke-linecap="round"/>'
                f'<path d="M22 34l3-11 7 1" fill="none" stroke="{DA_TOI}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="12" cy="31" r="6.500" fill="{DA}"/><path d="M6 33c-2-6 1-10 6-9-1 2-3 3-3.500 5-.4 2-1 3-2.500 4z" fill="{TOC}"/>' + mui_ten('M44 17C39 9 30 7 21 11', 'M26.500 6.500 20.500 11l6 3.500')),
    'tha-long': nam(f'<path d="M2 26C12 14 30 18 62 32v11H2z" fill="{VANG}" opacity=".32"/>') + mui_ten('M20 20c12-1 24 2 34 7', 'M50 21.500l5 5.500-7 1.500'),
    'dau-nguc': nua_nguoi('#6FA6C9') + f'<circle cx="37" cy="36" r="10" fill="{DO}" opacity=".35"/><circle cx="37" cy="36" r="5.500" fill="{DO}"/>' + dat('rightwards-hand-light', 26, 39, .68, -8) + net('M54 24l5-3M55 34h6', DO, 2.8),
    'meo-mieng': f'<ellipse cx="32" cy="34" rx="20" ry="24" fill="{DA}"/><path d="M32 10c11 0 20 11 20 24S43 58 32 58z" fill="{DO}" opacity=".3"/><path d="M11 32C7 12 20 4 32 4s25 8 21 28c-2-8-5-11-8-14-9 3-20 3-27 0-3 4-5 7-7 14z" fill="{TOC}"/><circle cx="24" cy="33" r="2.600" fill="#3A2A22"/><path d="M38 36c2-1.500 4.500-1 6 1" fill="none" stroke="#3A2A22" stroke-width="2.600" stroke-linecap="round"/><path d="M22 46c6 0 11 0 14 1.500 2.500 1 4 3 5 5.500" fill="none" stroke="#8C2F22" stroke-width="3.200" stroke-linecap="round"/>' + mui_ten('M59 34v14', 'M55.500 44l3.500 4.500 3.500-4.500', DO, 2.6),
    'yeu-tay': dung_truoc(tay_net('M26 25 12 16') + f'<path d="M38 25l7 7v10" fill="none" stroke="{DO}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>') + mui_ten('M55 24v18', 'M51 37.500l4 5 4-5', DO, 2.8),
    'noi-kho': dat('speech-balloon', 32, 32, 1.95) + net('M17 28c4-6 7 6 11 0s7 6 11 0 5 3 7 1', DO, 3.4),
    'kho-tho': nua_nguoi('#6FA6C9') + f'<ellipse cx="32" cy="23.500" rx="3.600" ry="3" fill="#3E5C8A"/>' + dat('rightwards-hand-light', 26, 41, .68, -20) + net('M8 20l9 9M17 20l-9 9M47 20l9 9M56 20l-9 9', DO, 3.6),
    'ngat': nam() + net('M18 14l4 4M12 9v6M5 15l4 3', DO, 2.8) + f'<path d="M40 6 28 24h9l-3 13 14-19h-9z" fill="{VANG}" opacity="0"/>',
    # ---- chín động tác dưỡng sinh trước khi ngủ (29/12/2026) ----
    'chai-toc': f'<path d="M10 64c0-13 4-20 14-22l1-9h13l1 9c6 2 10 8 10 22z" fill="{KHAN}"/><path d="M24 32h14l1 11c-4 4-12 4-16 0z" fill="{DA_TOI}"/><path d="M18 24C18 12 26 9 34 10c8 1 12 6 11 13l3 5c.6 1-.3 1.600-2 1.800l-.4 4c-.3 3-3 4-7 3.500-9 1-20-1-20.600-13.300z" fill="{DA}"/><path d="M17 29C13 14 22 7 32 7c8 0 13 4 13 9-8-2-13 0-14 4-1 5-4 7-6 7-1 5-4 6-8 2z" fill="{TOC}"/><path d="M38 24.500c1 1.200 2.500 1.200 3.500 0" fill="none" stroke="#7A4A3A" stroke-width="1.400" stroke-linecap="round"/>'
                + '<g transform="rotate(16 34 8)"><path d="M23 1.500h22c1.600 0 2 1 2 2v3H21v-3c0-1 .4-2 2-2z" fill="#B9824F"/><path d="M22.500 6v5M26 6v5M29.500 6v5M33 6v5M36.500 6v5M40 6v5M43.500 6v5" stroke="#8A5A33" stroke-width="1.700" stroke-linecap="round"/></g>' + mui_ten('M18 7C10 11 7 19 9 28', 'M4.500 23.500 9 29l4-5.500'),
    'duong-mat': MAT_TO + f'<ellipse cx="32" cy="25" rx="21" ry="11" fill="{VANG}" opacity=".45"/>' + dat(TAY, 21.500, 29, .78, 24) + dat(TAY, 42.500, 29, .78, -24, True) + net('M7 14l-4-3M5 23H1M57 14l4-3M59 23h4', VANG, 2.6),
    'go-rang': '<path d="M5 32C12 18 22 13 32 17c10-4 20 1 27 15-6 15-16 19-27 19S11 47 5 32z" fill="#D9695F"/><path d="M10 32c6-9 13-11 22-11s16 2 22 11c-5 10-12 13-22 13S15 42 10 32z" fill="#5E1F22"/>'
               + ''.join(f'<rect x="{x}" y="{y}" width="6.300" height="{h}" rx="2" fill="#FFFDF5" stroke="#D8CDB8" stroke-width=".8"/>' for x, y, h in ((15.500, 23.500, 7), (22, 21.500, 9), (28.700, 21.200, 9.500), (35.400, 21.500, 9), (42, 23.500, 7), (18.700, 35, 6), (25.300, 35, 8), (32, 35, 8), (38.700, 35, 6)))
               + mui_ten('M32 2v9', 'M28 7.500l4 4 4-4') + mui_ten('M32 63v-8', 'M28 58.500l4-4 4 4'),
    'ngoc-dich': '<path d="M5 30C12 16 22 11 32 15c10-4 20 1 27 15-6 17-16 21-27 21S11 47 5 30z" fill="#D9695F"/><path d="M10 30c6-9 13-10 22-10s16 1 22 10c-5 12-12 15.500-22 15.500S15 42 10 30z" fill="#5E1F22"/><path d="M15 25c5-4 10-5 17-5s12 1 17 5c-5 3-29 3-34 0z" fill="#FFFDF5"/><path d="M19 40c1-7 6-10 13-10s12 3 13 10c-4 4-8 5.500-13 5.500S23 44 19 40z" fill="#F08C94"/><path d="M32 33v8" stroke="#D9695F" stroke-width="1.600" stroke-linecap="round"/>'
                 + net('M16 33c3 8 29 8 32 0', XANH, 2.8) + net('M44 32.500l4.500-.5 1 4.500', XANH, 2.8) + '<path d="M54 44c3.500 5 5.500 7.500 5.500 10.500a5.500 5.500 0 0 1-11 0C48.500 51.500 50.500 49 54 44z" fill="#7CCBE0"/><path d="M51.500 55c.3 1.600 1.200 2.400 2.600 2.600" fill="none" stroke="#fff" stroke-width="1.400" stroke-linecap="round"/>',
    'trong-troi': f'<path d="M6 64c0-12 5-17 17-20h18c12 3 17 8 17 20z" fill="{KHAN}"/><path d="M25 38h14v9c-4 3-10 3-14 0z" fill="{DA_TOI}"/><ellipse cx="32" cy="25" rx="16.500" ry="18.500" fill="{TOC}"/>' + dat(TAY, 17, 28, .85, 78) + dat(TAY, 47, 28, .85, -78, True)
                  + net('M7 14c-3 2-4 5-4 8M57 14c3 2 4 5 4 8M12 8c-2 1-3 2-4 3M52 8c2 1 3 2 4 3', VANG, 2.6),
    'xoa-mat': MAT_TO + dat(TAY, 17.500, 33, .78, 14) + dat(TAY, 46.500, 33, .78, -14, True) + mui_ten('M5 40V18', 'M1.500 22 5 17.500 8.500 22') + mui_ten('M59 40V18', 'M55.500 22l3.500-4.500 3.500 4.500'),
    'xoay-co': nua_nguoi() + mui_ten('M19 26C11 24 7 19 7 12', 'M3 16l4-5 4.500 4.500') + mui_ten('M45 26c8-2 12-7 12-14', 'M61 16l-4-5-4.500 4.500'),
    'xoa-bung': f'<path d="M10 0h44c-3 12-4 22-2 32 2 11 4 21 3 32H9c-1-11 1-21 3-32C14 22 13 12 10 0z" fill="{DA}"/><path d="M8.500 56h47l.3 8H8.200z" fill="{KHAN}"/><circle cx="32" cy="33" r="19" fill="{VANG}" opacity=".35"/>' + dat('rightwards-hand-light', 30, 34, .95, -10)
                + net('M17 43a18 18 0 1 1 26 4', DO, 3) + net('M50.500 46.500 42.500 47.500l1-8', DO, 3),
}


def main():
    RA.mkdir(parents=True, exist_ok=True)
    for ten, goc in LAY.items():
        (RA / f'{ten}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">{lay(goc)}</svg>')
    for ten, ruot in VE.items():
        (RA / f'{ten}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{ruot}</svg>')
    print(len(LAY) + len(VE), 'hình')


if __name__ == '__main__':
    main()
