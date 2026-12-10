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

# Gương mặt dễ thương (Thầy 09/12/2026: "khuôn mặt dễ thương, nam hoặc nữ ngẫu nhiên" để người học thấy gần gũi).
# Tự vẽ hoàn toàn; hai ảnh mẫu Thầy gửi chỉ để cảm phong cách. Giữ nguyên tọa độ mắt, mày, mũi, môi, tai để điểm huyệt đúng chỗ.
DA, TOC, MOI, MA, AO = '#F7DCC6', '#3B2418', '#E3948A', '#EFA3A0', '#A9B98F'
VIEN = f'stroke="{NAU}" stroke-width="1.6" stroke-linejoin="round"'


def mat_truoc(cx, nu):
    """Mắt to, tròng nâu, có đốm sáng; nữ có hàng mi."""
    trai = cx < 150
    ngoai = cx - 19 if trai else cx + 19
    mi = (f'<path fill="none" stroke="{TOC}" stroke-width="1.6" stroke-linecap="round" d="M{ngoai} 168 l{-6 if trai else 6} -4 M{ngoai + (3 if trai else -3)} 165 l{-5 if trai else 5} -6"/>' if nu else '')
    return (f'<path fill="#fff" {VIEN} d="M{cx - 18} 170 C{cx - 9} 159 {cx + 9} 159 {cx + 18} 170 C{cx + 9} 178 {cx - 9} 178 {cx - 18} 170 Z"/>'
            f'<circle cx="{cx}" cy="169" r="7.5" fill="#6B4026"/><circle cx="{cx}" cy="169" r="3.8" fill="#24150D"/><circle cx="{cx + 2.5}" cy="166.5" r="2.2" fill="#fff"/>'
            f'<path fill="none" stroke="{TOC}" stroke-width="2.2" stroke-linecap="round" d="M{cx - 18} 169 C{cx - 9} 158 {cx + 9} 158 {cx + 18} 169"/>' + mi)


def chinh_dien(nu):
    toc_sau = (f'<path fill="{TOC}" d="M70 120 C50 200 52 290 78 350 L222 350 C248 290 250 200 230 120 Z"/>' if nu else '')
    toc_truoc = (f'<path fill="{TOC}" d="M60 128 C58 70 96 22 152 22 C210 22 244 66 240 128 C226 98 200 86 172 84 C150 92 120 96 96 104 C82 110 70 118 60 128 Z"/>'
                 f'<path fill="{TOC}" d="M128 20 C138 2 168 0 178 18 C168 14 140 14 128 20 Z"/>'
                 f'<path fill="none" stroke="{TOC}" stroke-width="2.4" stroke-linecap="round" d="M172 86 C186 110 188 140 184 160"/>'
                 if nu else
                 f'<path fill="{TOC}" d="M58 132 C50 82 80 30 130 22 C120 14 150 6 164 18 C176 6 206 14 204 30 C236 44 248 90 242 132 C236 112 226 98 214 94 L206 108 L194 92 L178 104 L166 88 L150 102 L136 88 L122 102 L108 92 L96 106 L86 96 C72 104 62 116 58 132 Z"/>')
    tai = f'<path fill="{DA}" {VIEN} d="M58 150 C46 150 44 178 56 196 Z M242 150 C254 150 256 178 244 196 Z"/>'
    bong_tai = f'<circle cx="52" cy="196" r="3" fill="#E9C46A"/><circle cx="248" cy="196" r="3" fill="#E9C46A"/>' if nu else ''
    co_ao = (f'<path fill="{DA}" {VIEN} d="M124 300 L124 342 L176 342 L176 300 Z"/>'
             f'<path fill="{AO}" {VIEN} d="M40 380 C50 352 90 336 124 334 L150 362 L176 334 C210 336 250 352 260 380 Z"/>'
             f'<path fill="none" {VIEN} d="M124 334 L138 372 L150 362 L162 372 L176 334"/>')
    mat = f'<path fill="{DA}" {VIEN} d="M150 26 C96 26 60 66 58 128 C56 168 60 206 72 238 C86 276 112 312 150 322 C188 312 214 276 228 238 C240 206 244 168 242 128 C240 66 204 26 150 26 Z"/>'
    may = f'<path fill="none" stroke="{TOC}" stroke-width="{3.6 if not nu else 2.8}" stroke-linecap="round" d="M86 149 C98 140 113 138 127 146 M214 149 C202 140 187 138 173 146"/>'
    mui = f'<path fill="none" {VIEN} d="M146 182 C145 200 140 212 136 220 M134 224 C140 230 146 229 150 230 C154 229 160 230 166 224"/>'
    nhan_trung = f'<path fill="none" stroke="{NHAT}" stroke-width="1.2" d="M146 233 L145 251 M154 233 L155 251"/>'
    mieng = (f'<path fill="{MOI}" {VIEN} d="M126 257 C138 254 146 256 150 257 C154 256 162 254 174 257 C166 270 158 273 150 273 C142 273 134 270 126 257 Z"/>'
             f'<path fill="none" stroke="{NAU}" stroke-width="1.4" stroke-linecap="round" d="M126 257 C138 264 162 264 174 257"/>')
    cam = f'<path fill="none" stroke="{NHAT}" stroke-width="1.4" stroke-linecap="round" d="M136 286 C144 290 156 290 164 286"/>'
    ma = f'<ellipse cx="96" cy="212" rx="17" ry="9" fill="{MA}" opacity=".4"/><ellipse cx="204" cy="212" rx="17" ry="9" fill="{MA}" opacity=".4"/>'
    ranh = f'<path {MO} d="M125 223 C116 236 118 252 124 262 M175 223 C184 236 182 252 176 262"/>'
    return toc_sau + co_ao + tai + bong_tai + mat + toc_truoc + may + mat_truoc(110, nu) + mat_truoc(190, nu) + ma + ranh + mui + nhan_trung + mieng + cam


def nghieng(nu):
    dau = (f'<path fill="{DA}" {VIEN} d="M150 34 C214 34 250 80 254 126 C256 144 262 156 270 170 C274 176 270 180 264 182 C266 196 270 206 264 212 '
           f'C268 218 264 224 258 226 C262 238 258 250 248 254 C234 258 222 262 214 280 L206 330 L118 330 C112 306 110 280 104 252 C82 232 62 196 60 148 C58 84 92 36 150 34 Z"/>')
    ao = f'<path fill="{AO}" {VIEN} d="M90 380 C96 350 112 334 130 330 L206 330 C226 334 250 352 262 380 Z"/>'
    duoi = (f'<path fill="{TOC}" d="M78 96 C46 120 34 190 44 250 C50 280 66 300 76 312 C72 280 70 240 82 200 Z"/>'
            f'<path fill="#E9C46A" d="M70 98 l12 -6 l4 12 l-12 6 Z"/>' if nu else '')
    toc = (f'<path fill="{TOC}" d="M246 98 C236 52 196 30 150 32 C96 34 60 80 60 140 C60 180 70 214 92 240 C104 248 116 246 124 236 '
           f'C128 220 136 210 146 210 C146 190 150 170 160 156 C176 148 196 146 206 150 C204 126 212 104 228 100 C236 99 242 99 246 98 Z"/>')
    if not nu:
        toc += f'<path fill="{TOC}" d="M150 32 L160 16 L168 32 L182 20 L186 36 L204 30 L200 44 Z"/>'
    tai = (f'<path fill="{DA}" {VIEN} d="M178 160 C172 150 160 150 156 162 C152 176 154 196 160 210 C164 220 174 222 178 214 C182 206 176 200 180 192 C184 184 186 170 178 160 Z"/>'
           f'<path fill="none" {VIEN} d="M184 186 C188 184 190 190 186 194 M170 168 C164 176 166 192 170 200"/>')
    bong = f'<circle cx="168" cy="220" r="3" fill="#E9C46A"/>' if nu else ''
    may = f'<path fill="none" stroke="{TOC}" stroke-width="3" stroke-linecap="round" d="M232 138 C240 133 248 133 254 137"/>'
    mat = (f'<path fill="#fff" {VIEN} d="M240 162 C246 154 256 155 260 162 C254 168 246 168 240 162 Z"/>'
           f'<circle cx="252" cy="161.5" r="4.6" fill="#6B4026"/><circle cx="253.5" cy="160" r="1.5" fill="#fff"/>'
           f'<path fill="none" stroke="{TOC}" stroke-width="2" stroke-linecap="round" d="M239 161 C246 152 256 153 261 160"/>'
           + (f'<path fill="none" stroke="{TOC}" stroke-width="1.5" stroke-linecap="round" d="M240 160 l-6 -3 M241 163 l-6 0"/>' if nu else ''))
    ma = f'<ellipse cx="236" cy="206" rx="14" ry="8" fill="{MA}" opacity=".4"/>'
    mieng = f'<path fill="none" stroke="{NAU}" stroke-width="1.6" stroke-linecap="round" d="M250 236 C255 240 260 239 263 235"/>'
    ham = f'<path fill="none" stroke="{NHAT}" stroke-width="1.4" d="M168 232 C186 250 208 258 226 254"/>'
    return duoi + ao + dau + toc + tai + bong + ham + may + mat + ma + mieng


def dinh(nu):
    tai = f'<path fill="{DA}" {VIEN} d="M68 160 C56 160 52 184 66 190 Z M232 160 C244 160 248 184 234 190 Z"/>'
    mui = f'<path fill="{DA}" {VIEN} d="M140 46 L150 24 L160 46 Z"/>'
    dau = f'<path fill="{TOC}" {VIEN} d="M150 44 C96 44 66 100 66 172 C66 246 100 300 150 300 C200 300 234 246 234 172 C234 100 204 44 150 44 Z"/>'
    if nu:
        them = (f'<path fill="none" stroke="#6E4A33" stroke-width="1.4" d="M150 48 L150 250"/>'
                f'<path fill="{TOC}" {VIEN} d="M136 290 C130 310 140 332 150 336 C160 332 170 310 164 290 Z"/><path fill="#E9C46A" d="M140 288 h20 v8 h-20 Z"/>')
    else:
        them = ''.join(f'<path fill="none" stroke="#6E4A33" stroke-width="1.4" stroke-linecap="round" d="M150 175 Q{150 + 50 * __import__("math").cos(k)} {175 + 50 * __import__("math").sin(k)} {150 + 90 * __import__("math").cos(k + .5)} {175 + 100 * __import__("math").sin(k + .5)}"/>' for k in [i * 0.9 for i in range(7)])
    nen = (f'<path fill="none" stroke="#C9A98A" stroke-width="1.1" stroke-dasharray="3 4" d="M86 96 C110 80 190 80 214 96"/>'
           f'<text x="150" y="16" text-anchor="middle" font-size="11" fill="{NAU}" font-family="Be Vietnam Pro,sans-serif">phía trán</text>')
    return mui + tai + dau + them + nen


KHUNG = {'chinh-dien': ('0 0 300 380', chinh_dien, 'Nhìn chính diện'), 'nghieng': ('0 0 320 380', nghieng, 'Nhìn nghiêng'),
         'dinh': ('0 0 300 340', dinh, 'Nhìn từ đỉnh đầu')}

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
    vb, ve_khung, nhin = KHUNG[khung]
    nu = list(DIEM).index(slug) % 2 == 0  # luân phiên nữ / nam cho sinh động
    nen = ve_khung(nu)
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
