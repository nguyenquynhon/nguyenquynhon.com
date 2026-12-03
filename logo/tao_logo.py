# Tạo bộ logo "Hơi thở tỉnh thức" (Tỉnh thức nở hoa) · bản 02/12/2026
# Chạy: python3 logo/tao_logo.py  → ghi lại 4 file SVG trong logo/ và site/assets/logo.svg
#
# - Vòng hơi thở đậm hơn (nét 10/120), hở ở phía trên.
# - Bên trong nét vòng khắc ẩn chú Dược Sư bằng tiếng Phạn, chỉ thấy rõ khi logo lớn.
# - Cánh sen bầu tròn như sen thật, đầu cánh tròn, không mũi nhọn hướng lên đèn.
# - Năm cánh sen theo ngũ hành, xếp theo vòng tương sinh từ trái sang phải:
#   Thủy → Mộc → Hỏa → Thổ → Kim, và hai cánh ngoài gặp nhau ở gốc khép vòng Kim → Thủy.
#   Cánh giữa là Hỏa, vươn lên gặp mặt trời vàng (Thức).
import pathlib

GOC = pathlib.Path(__file__).resolve().parent
# Chú Dược Sư, tiếng Phạn (Sanskrit, IAST), ứng với bản Hán của ngài Huyền Trang:
# 怛姪他 唵 鞞殺逝 鞞殺逝 鞞殺社 三沒揭帝 莎訶 (Đát điệt tha · Án · Bệ sát thệ · Bệ sát thệ · Bệ sát xã · Tam một yết đế · Tóa ha)
CHU = 'TADYATHĀ · OṂ · BHAIṢAJYE · BHAIṢAJYE · BHAIṢAJYA · SAMUDGATE · SVĀHĀ ·'
VONG = 'M70.82,11.19 A50,50 0 1,1 49.18,11.19'

# (đường cánh, tên hành, màu sáng, màu đậm) theo thứ tự vẽ: hai cánh ngoài, hai cánh trong, cánh giữa
CANH = [
    ('M57.50,94.00 C50.14,96.42 39.10,93.03 32.77,86.77 C27.94,81.04 32.90,73.12 40.16,74.95 C48.56,77.89 56.45,86.33 57.50,94.00Z', 'Thủy', '#3F79A6', '#1E4466'),   # ngoài trái
    ('M62.50,94.00 C63.55,86.33 71.44,77.89 79.84,74.95 C87.10,73.12 92.06,81.04 87.23,86.77 C80.90,93.03 69.86,96.42 62.50,94.00Z', 'Kim', '#F3EEE2', '#BDB49E'),    # ngoài phải
    ('M58.50,94.50 C50.27,92.66 41.41,83.16 38.47,73.59 C36.69,65.37 45.35,60.57 51.38,66.43 C57.94,74.00 61.30,86.55 58.50,94.50Z', 'Mộc', '#7DB36A', '#3F7A3A'),    # trong trái
    ('M61.50,94.50 C58.70,86.55 62.06,74.00 68.62,66.43 C74.65,60.57 83.31,65.37 81.53,73.59 C78.59,83.16 69.73,92.66 61.50,94.50Z', 'Thổ', '#E6B957', '#A8761F'),    # trong phải
    ('M60.00,95.00 C52.65,88.60 48.98,74.20 51.39,63.00 C54.23,53.80 65.78,53.80 68.61,63.00 C71.03,74.20 67.35,88.60 60.00,95.00Z', 'Hỏa', '#E0694A', '#9E3424'),        # giữa
]


def svg(mau_vong, mau_chu, mau_mt, canh='mau', vien=None, id_='l'):
    defs = ''
    if canh == 'mau':
        defs = ''.join(
            f'<linearGradient id="{id_}{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{d}"/><stop offset="1" stop-color="{s}"/></linearGradient>'
            for k, (_, _, s, d) in enumerate(CANH))
    defs += (f'<radialGradient id="{id_}mt" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF1C1"/>'
             f'<stop offset=".55" stop-color="{mau_mt}"/><stop offset="1" stop-color="#9A6F22"/></radialGradient>')
    canh_svg = ''
    for k, (d, ten, s, dd) in enumerate(CANH):
        fill = f'url(#{id_}{k})' if canh == 'mau' else canh
        net = f' stroke="{vien}" stroke-width="1.6" stroke-linejoin="round"' if vien else ''
        if canh == 'mau' and ten == 'Kim':
            net = ' stroke="#A79C80" stroke-width=".6" stroke-linejoin="round"'
        canh_svg += f'<path d="{d}" fill="{fill}"{net}><title>{ten}</title></path>'
    chu = ''
    if mau_chu:
        chu = (f'<text font-family="Georgia, \'Times New Roman\', serif" font-size="4.6" font-weight="600" fill="{mau_chu}" letter-spacing=".2">'
               f'<textPath href="#{id_}v" startOffset="6" textLength="278" lengthAdjust="spacing" dominant-baseline="central">{CHU}</textPath></text>')
    mt = f'url(#{id_}mt)' if canh == 'mau' else mau_mt
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="480" height="480">'
            f'<title>Hơi thở tỉnh thức · Đức Nghiêm Trí</title><defs>{defs}</defs>'
            f'<path id="{id_}v" d="{VONG}" fill="none" stroke="{mau_vong}" stroke-width="10" stroke-linecap="round"/>'
            f'{chu}{canh_svg}<circle cx="60" cy="40" r="9.5" fill="{mt}"/></svg>')


BAN = {
    'dau-tinh-thuc-no-hoa_toi.svg': svg('#F4EDDF', '#A8946A', '#E1B65B', id_='t'),
    'dau-tinh-thuc-no-hoa_sang.svg': svg('#1F4D2E', '#5F8C66', '#D4A23A', id_='s'),
    'dau-tinh-thuc-no-hoa_don-sac.svg': svg('#1F4D2E', '#4C7A58', '#1F4D2E', canh='#1F4D2E', vien='#FFFFFF', id_='d'),
    'dau-tinh-thuc-no-hoa_am-ban.svg': svg('#FFFFFF', '#C9C9C9', '#FFFFFF', canh='#FFFFFF', vien='#14321E', id_='a'),
}

if __name__ == '__main__':
    for ten, noi_dung in BAN.items():
        (GOC / ten).write_text(noi_dung, encoding='utf-8')
        print('đã tạo', ten)
    (GOC.parent / 'site' / 'assets' / 'logo.svg').write_text(BAN['dau-tinh-thuc-no-hoa_toi.svg'], encoding='utf-8')
    print('đã chép bản tối sang site/assets/logo.svg')
