"""Vẽ hình minh họa 12 huyệt Đạo Minh Đầu (09/12/2026) — hình TỰ VẼ, nét mảnh, không cắt từ tranh có bản quyền.
Tranh Thầy gửi (Xưởng tranh Trường Sinh) chỉ dùng để tham chiếu. Điểm huyệt đặt theo mô tả vị trí trong
noi-dung/108-huyet-dai-dao/huyet/*.json (WHO 2008 + giáo trình Việt Nam; Nhân Trung lấy điểm 1/3 trên).
Đây là sơ đồ minh họa, cần Thầy duyệt điểm (illustration_status = cho-tham-dinh) trước khi đăng.
Chạy: python3 anh-goc/huyet/ve_huyet.py  → site/assets/img/huyet/<slug>.svg
"""
import pathlib

RA = pathlib.Path(__file__).resolve().parents[2] / 'site' / 'assets' / 'img' / 'huyet'
NAU, NHAT, DO, CHU = '#6B4A2B', '#C9B596', '#B4533C', '#2E2519'
NET = f'fill="none" stroke="{NAU}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
MO = f'fill="none" stroke="{NHAT}" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="3 4"'

# ---- Khung chính diện (viewBox 300 × 380), mặt người nhìn thẳng ----
CHINH_DIEN = f'''
<path {NET} d="M150 26 C96 26 60 66 58 128 C56 168 60 206 72 238 C86 276 112 312 150 322 C188 312 214 276 228 238 C240 206 244 168 242 128 C240 66 204 26 150 26 Z"/>
<path {MO} d="M66 112 C82 90 112 84 150 84 C188 84 218 90 234 112"/>
<path {NET} d="M84 150 C96 141 112 139 127 147 M216 150 C204 141 188 139 173 147"/>
<path {NET} d="M92 170 C102 161 120 161 129 170 C120 177 102 177 92 170 Z M208 170 C198 161 180 161 171 170 C180 177 198 177 208 170 Z"/>
<circle cx="110" cy="169" r="4.5" fill="{NAU}"/><circle cx="190" cy="169" r="4.5" fill="{NAU}"/>
<path {NET} d="M144 176 C142 196 136 212 132 222 C136 230 144 232 150 231 C156 232 164 230 168 222 C164 212 158 196 156 176"/>
<path {NET} d="M138 228 C134 226 132 222 134 218 M162 228 C166 226 168 222 166 218"/>
<path {NET} d="M146 232 L144 252 M154 232 L156 252"/>
<path {NET} d="M124 258 C136 252 144 254 150 256 C156 254 164 252 176 258 C164 262 156 266 150 266 C144 266 136 262 124 258 Z"/>
<path {NET} d="M132 285 C142 290 158 290 168 285"/>
<path {MO} d="M125 223 C116 236 118 252 124 262 M175 223 C184 236 182 252 176 262"/>
<path {NET} d="M58 150 C50 152 48 176 56 194 M242 150 C250 152 252 176 244 194"/>
'''
# ---- Khung nhìn nghiêng (viewBox 320 × 380), mặt quay sang phải ----
NGHIENG = f'''
<path {NET} d="M150 34 C92 36 58 84 60 148 C62 196 82 232 104 252 C110 280 112 306 116 332 M150 34 C214 34 250 80 254 126 C256 144 262 156 270 170 C274 176 270 180 264 182 C266 196 270 206 264 212 C268 218 264 224 258 226 C262 238 258 250 248 254 C234 258 222 262 214 280 L206 316"/>
<path {MO} d="M246 96 C220 84 196 82 176 90 C160 100 150 118 150 136"/>
<path {NET} d="M178 160 C172 150 160 150 156 162 C152 176 154 196 160 210 C164 220 174 222 178 214 C182 206 176 200 180 192 C184 184 186 170 178 160 Z"/>
<path {NET} d="M184 186 C188 184 190 190 186 194"/>
<path {NET} d="M168 230 C186 250 208 258 226 254" opacity=".7"/>
<path {NET} d="M236 140 C242 136 248 136 252 139"/>
<path {NET} d="M240 160 C244 157 250 157 254 160"/>
'''
# ---- Khung nhìn từ đỉnh đầu (viewBox 300 × 340), trán ở phía trên ----
DINH = f'''
<path {NET} d="M150 44 C96 44 66 100 66 172 C66 246 100 300 150 300 C200 300 234 246 234 172 C234 100 204 44 150 44 Z"/>
<path {NET} d="M140 46 L150 24 L160 46"/>
<path {NET} d="M68 160 C56 160 52 184 66 190 M232 160 C244 160 248 184 234 190"/>
<path {MO} d="M86 96 C110 80 190 80 214 96"/>
<path {MO} d="M150 60 L150 290"/>
<text x="150" y="16" text-anchor="middle" font-size="11" fill="{NAU}" font-family="Be Vietnam Pro,sans-serif">phía trán</text>
'''
KHUNG = {'chinh-dien': ('0 0 300 380', CHINH_DIEN, 'Nhìn chính diện'), 'nghieng': ('0 0 320 380', NGHIENG, 'Nhìn nghiêng'),
         'dinh': ('0 0 300 340', DINH, 'Nhìn từ đỉnh đầu')}

# Điểm của từng huyệt trên từng khung: (x, y). Huyệt hai bên vẽ cả hai điểm ở khung chính diện.
DIEM = {
    'bach-hoi': ('dinh', [(150, 175)], 'Bách Hội · GV20', 'Đường giữa, cách chân tóc trán 5 thốn'),
    'tu-than-thong': ('dinh', [(150, 156), (150, 194), (131, 175), (169, 175)], 'Tứ Thần Thông · EX-HN1', '4 điểm, cách Bách Hội 1 thốn'),
    'toan-truc': ('chinh-dien', [(127, 149), (173, 149)], 'Toản Trúc · BL2', 'Chỗ lõm đầu trong chân mày'),
    'ngu-yeu': ('chinh-dien', [(110, 142), (190, 142)], 'Ngư Yêu · EX-HN4', 'Giữa chân mày, thẳng trên con ngươi'),
    'thai-duong': ('nghieng', [(226, 151)], 'Thái Dương · EX-HN5', 'Chỗ lõm sau đuôi mày và đuôi mắt'),
    'tinh-minh': ('chinh-dien', [(127, 164), (173, 164)], 'Tình Minh · BL1', 'Trên trong khóe mắt trong · chỉ quan sát'),
    'nghinh-huong': ('chinh-dien', [(127, 224), (173, 224)], 'Nghinh Hương · LI20', 'Rãnh mũi má, ngang giữa cánh mũi'),
    'nhan-trung': ('chinh-dien', [(150, 239)], 'Nhân Trung · GV26', 'Điểm 1/3 trên rãnh nhân trung'),
    'thua-tuong': ('chinh-dien', [(150, 286)], 'Thừa Tương · CV24', 'Chỗ lõm giữa rãnh môi cằm'),
    'thinh-cung': ('nghieng', [(193, 190)], 'Thính Cung · SI19', 'Trước bình tai, lõm khi há miệng'),
    'e-phong': ('nghieng', [(152, 223)], 'Ế Phong · SJ17', 'Sau dái tai, chỗ lõm trước mỏm chũm'),
    'dau-duy': ('nghieng', [(238, 88)], 'Đầu Duy · ST8', 'Góc trán, trong chân tóc 0,5 thốn'),
}


def ve(slug, chu=True):
    khung, diem, ten, ghi = DIEM[slug]
    vb, nen, nhin = KHUNG[khung]
    w = int(vb.split()[2])
    # Các huyệt khác cùng khung: chấm mờ, để người học thấy vị trí tương đối
    khac = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{NHAT}"/>' for s, (k, ds, *_ ) in DIEM.items() if k == khung and s != slug for x, y in ds)
    chinh = ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{DO}" opacity=".16"/><circle cx="{x}" cy="{y}" r="5.5" fill="{DO}" stroke="#fff" stroke-width="1.5"/>' for x, y in diem)
    h = int(vb.split()[3])
    if not chu:  # bản cho thẻ nhớ: không ghi tên, để chế độ Kiểm tra không lộ đáp án
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Sơ đồ vị trí huyệt">'
                f'<rect width="{w}" height="{h}" fill="#F3EBD9"/>{nen}{khac}{chinh}</svg>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb.split()[0]} {vb.split()[1]} {w} {h + 74}" role="img" aria-label="{ten}: {ghi}">'
            f'<rect width="{w}" height="{h + 74}" fill="#F3EBD9"/>{nen}{khac}{chinh}'
            f'<text x="{w / 2}" y="{h + 20}" text-anchor="middle" font-size="17" font-weight="600" fill="{CHU}" font-family="Be Vietnam Pro,sans-serif">{ten}</text>'
            f'<text x="{w / 2}" y="{h + 42}" text-anchor="middle" font-size="12.5" fill="{NAU}" font-family="Be Vietnam Pro,sans-serif">{ghi}</text>'
            f'<text x="{w / 2}" y="{h + 62}" text-anchor="middle" font-size="11.5" font-style="italic" fill="{NAU}" font-family="Be Vietnam Pro,sans-serif">{nhin} · sơ đồ minh họa</text></svg>')


if __name__ == '__main__':
    RA.mkdir(parents=True, exist_ok=True)
    for s in DIEM:
        (RA / f'{s}.svg').write_text(ve(s), encoding='utf-8')
        (RA / f'{s}-the.svg').write_text(ve(s, False), encoding='utf-8')
        print('đã vẽ', s)
