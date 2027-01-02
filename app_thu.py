"""App thử trên điện thoại /app/ (Thầy Nhơn chọn "Bản thử trước, app thật sau", 01/01/2027).
build.py gọi xuat(globals()) ở cuối. Nội dung bài lấy thẳng từ các hằng trong build.py (CDT, PE_NGAN, AD_*, TT_TRU): sửa ở đó, app tự theo.
Giao diện: app-thu/app.css, app-thu/app.js. Mọi ghi chép chỉ nằm trên máy người dùng; chỉ phần Bản đồ cần gọi máy chủ."""
import colorsys, hashlib, json, pathlib, re
import runpy

GOC = pathlib.Path(__file__).parent
TEN, TEN_NGAN = 'Không gian Sức khỏe Tỉnh thức Việt', 'Tỉnh thức Việt'
GIO_NHAC = {'sang': ('05:00', '05:30', '06:00', '06:30', '07:00'), 'toi': ('20:00', '20:30', '21:00', '21:30', '22:00')}


def tieng_anh():
    """Từ điển giao diện app-thu/tieng-anh.tsv: tiếng Việt <Tab> tiếng Anh."""
    ra = {}
    for i, d in enumerate((GOC / 'app-thu/tieng-anh.tsv').read_text(encoding='utf-8').splitlines(), 1):
        if d and not d.startswith('#'):
            v, e = d.split('\t')
            assert v not in ra or ra[v] == e, f'tieng-anh.tsv dòng {i}: trùng {v}'
            ra[v] = e
    return ra


# Những khối vẽ sẵn trên ảnh hoặc trên nền tối riêng: giữ nguyên màu ở nền tối
GIU_MAU = re.compile(r'tapman--tho|ngoi|chuong|chuoi|hat|chonk|chonp|cong__|\.cong|troi|nguoibd|thebia|trulon|\.thd|ct__bia|\.canh|daidien|\.chao|vetinh|vongtho|tinh--|maqr|ma-qr|thetoi|giua-t|chinh i|:root|vt-gm|luoi \.nay|tuan7 \.nay')


# Bảng màu của app: 'v31' = Tĩnh Mộc – Noãn Quang (Thầy gửi 02/01/2027, 20:11); 'v30' = bảng trước đó, giữ để quay về
MAU = 'v31'
# Màu cứng cũ trong app.css đổi về đúng mã trong bảng V3.1
DOI_V31 = {moi: cu.split() for moi, cu in {
    '244537': '3E8A55 3E6650 203C30 14503B 2F5A43 24562F 1F4A2B 1F5B2B 2F7A4E 2F7A3E 4FA36B 0F3225 0F3B2A 2B4A3A',
    '2E5444': '2C6B50 1F5B49', '1B342A': '0B2419',
    'BD9454': 'D9AE55 E9BC57 C99A3F D39A2C E3B65B B98A34 C6A26D D9B77D F0BE4E C48D2B EBCB79 E9BE5C C08F35 E1B65B D9A032 E3AE3E E2AE49 B9862A F0B429 C9B48C E3C079',
    'EAD8B7': 'F6D98C FBE3A2 FFF0C9 FFF0C4 FDF0D0 FFF3D2 FBE9BD EDE4CB F5E9CB EBE1C6 EAE0C4 EFE7D0 DCD3B6 F5EAD4 F0E0D0 F3EBD5',
    'DFE5D8': 'E3EFDD EEF3E3 E9F2E4 E6F0E6 DDEBDD E1F0DD EAF3E6 F3F6E9 C9D6B3 E5ECDF A9D6B2 9DBF8C E2E9DF',
    'FFFCF6': 'FFF8E2 FFF9EA FFFDF6 FFFFFF FFF',
    '8B8171': 'CDBF95 B9AE8D A9A08C 8F8A7B 7B877A DFD5B6 DCCFA8 A9BC8F',
    '855B26': 'A57B2B 8A5C0C 7A4F08 8A5A08 75591A 6B4606 7A5A2C',
    '625B4E': '414B43 566058 656D62 6B7268 5B665C 6F7768 6A6B62 6A6450 4F6B52 3B463E',
    '36362E': '1D1606', 'F7F1E6': 'FAF8F2'}.items()}


def mau_v31(css):
    bang = {c: m for m, ds in DOI_V31.items() for c in ds}

    def doi(m):
        than = m[2]
        ra = []
        for d in than.split(';'):
            k, c, v = d.partition(':')
            if c and not k.strip().startswith('--') and 'url(' not in v:
                def mot(x):
                    h = x[1].upper()
                    if h == 'FFF' or h[:6] == 'FFFFFF':  # trắng: chữ trên nút giữ trắng, nền đổi sang trắng ngà
                        return '#FFFCF6' if h in ('FFF', 'FFFFFF') and 'background' in k else x[0]
                    return f'#{bang[h[:6]]}{h[6:]}' if h[:6] in bang else x[0]
                v = re.sub(r'#([0-9A-Fa-f]{3,8})\b', mot, v)
            ra.append(k + c + v)
        return f'{m[1]}{{{";".join(ra)}}}'
    return re.sub(r'([^{};]+)\{([^{}]*)\}', doi, css) + (GOC / 'app-thu/mau-v31.css').read_text(encoding='utf-8')


def nen_toi(css, mau='v31'):
    """Nền tối: đổi mọi màu cứng sáng/tối thành biến, tự tính màu cho nền tối; bảng màu chính viết tay ở cuối."""
    sang, toi, mau31 = {}, {}, mau == 'v31'

    def doi(kieu, h):
        x = h[1:]
        x = ''.join(c * 2 for c in x) if len(x) in (3, 4) else x
        ma, mo = x[:6].upper(), x[6:]
        r, g, b = (int(ma[i:i + 2], 16) / 255 for i in (0, 2, 4))
        hh, l, s = colorsys.rgb_to_hls(r, g, b)
        y = .3 * r + .59 * g + .11 * b
        if not mau31 and ma in ('F6D98C', 'E1B65B', '16231D', 'EFE9DC'):
            return h
        if mau31 and kieu == 'n' and y > .6 and not (hh < .05 and s > .3 and y < .97):
            l2, s2, hh = .235 + (1 - y) * .22, .26, .525
            if ma == 'EAD8B7':
                hh, l2, s2 = .2, .265, .08
        elif kieu == 'n' and y > .6:
            l2, s2 = .135 + (1 - y) * .32, min(s, .24) if s > .05 and y < .97 else .18
            hh = hh if y < .97 else .41
        elif kieu == 'c' and y < .5:
            l2, s2 = (.86 - y * .12, .30) if mau31 else (.80 - y * .22, min(s, .42))
            hh = .105 if mau31 and hh > .05 else hh
        elif kieu == 'v' and y > .62:
            l2, s2 = .33, min(s, .28)
        elif kieu == 'v' and y < .3:
            l2, s2 = .8, .2
        else:
            return h
        t = '{:02X}{:02X}{:02X}'.format(*(round(v * 255) for v in colorsys.hls_to_rgb(hh, l2, s2)))
        ten = f'--{kieu}{ma}{mo}'
        sang[ten], toi[ten] = f'#{ma}{mo}', f'#{t}{mo}'
        return f'var({ten})'

    def luat(m):
        chon, than = m[1], m[2]
        if mau31 and not re.search(r'trulon|\.thd|moitv|\.chinh|\.tapman', chon) and re.search(r'background(?:-color)?:[^;]*var\(--x2?\)', than):
            than = re.sub(r'(?<![-\w])color:(?:#(?:fff|FFF|FFFFFF|FFFCF6|FFF6DC)\b|var\(--(?:v2|nga|giay)\))', 'color:var(--on)', than)
        if GIU_MAU.search(chon):
            return f'{chon}{{' + re.sub(r'(background(?:-color)?:[^;]*?)var\(--x2?\)', r'\1var(--xn)', re.sub(r'(?<![-\w])color:var\(--x2?\)', 'color:#203C30', than)) + '}'
        ra = []
        for d in than.split(';'):
            k, c, v = d.partition(':')
            loai = 'n' if 'background' in k else 'c' if k.strip() == 'color' else 'v' if 'border' in k or 'outline' in k else ''
            if c and loai and 'url(' not in v:
                v = re.sub(r'#[0-9A-Fa-f]{3,8}\b', lambda x: x[0] if x[0] == '#1D1606' and ('#F6D98C' in than or '#E1B65B' in than) else doi(loai, x[0]), v)
                if loai == 'n':
                    v = re.sub(r'var\(--x2?\)', 'var(--xn)', v).replace('var(--do)', 'var(--don)')
            ra.append(k + c + v)
        return f'{chon}{{{";".join(ra)}}}'
    css = re.sub(r'([^{};]+)\{([^{}]*)\}', luat, re.sub(r'/\*.*?\*/', '', css, flags=re.S))
    b = lambda d: ';'.join(f'{k}:{v}' for k, v in d.items())
    xn = '244537' if mau31 else '203C30'
    css = css.replace('color:#203C30', f'color:#{xn}')
    return f':root{{--xn:#{xn};--on:#FFFFFF;--don:#963D32;{b(sang)}}}' + css + 'html[data-nen=toi]{' + b(toi) + '}' + (GOC / f"app-thu/{'toi-v31' if mau31 else 'toi'}.css").read_text(encoding='utf-8')


def dung_css(mau):
    css = re.sub(r'/\*.*?\*/', '', (GOC / 'app-thu/app.css').read_text(encoding='utf-8'), flags=re.S)
    if mau == 'v31':
        css = mau_v31(css)
    # Viết px cho dễ đọc, khi dựng đổi cỡ chữ sang rem để mục Cỡ chữ và cài đặt chữ của trình duyệt phóng được mọi chỗ
    css = re.sub(r'(font(?:-size)?:[^;{}]*)', lambda m: re.sub(r'(?<![\w.-])(\d*\.?\d+)px', lambda x: f'{float(x[1]) / 16:.5g}rem', m[0]), css)
    return nen_toi(css, mau)


def _tran(s):  # bỏ <br> đặt riêng cho trang web
    return re.sub(r'\s*<br>\s*', ' ', s)


def bai(b):
    H = lambda t: f'/assets/img/hinh/{t}.svg'
    cdt = [dict(anh=H(x[0]) if i == 4 else f'/assets/img/chin-dong-tac/{i + 1}.webp', ten=x[1], lieu=f'{x[3]} · {x[4]}', y=x[5], luu=x[6]) for i, x in enumerate(b['CDT'])]
    for i, g, t in ((0, 180, 'Đếm 3 phút'), (1, 60, 'Đếm 1 phút áp tay'), (8, 300, 'Đếm 5 phút')):
        cdt[i].update(giay=g, dem=t)
    cdt.append(dict(anh='/assets/img/chin-dong-tac/ngoi-yen.webp', ten='Ngồi yên, nhận ra vài hơi thở', lieu='Khép lại', y=['Chỗ nào trên người vừa ấm lên, nhẹ đi?', 'Lòng đang yên, hay còn vội?', 'Chỉ quan sát, không điều chỉnh.']))
    ds = [dict(id='chin-dong-tac', nhom='sang', ten='Chín động tác buổi sáng', phut='15–20 phút', anh='/assets/img/chin-dong-tac/1.webp', buoc=cdt,
               truoc=['Chuẩn bị một chiếc lược. Làm chậm, nhẹ, vừa sức mình.', 'Đau, chóng mặt, khó chịu thì dừng.', 'Động tác nào không hợp thì bỏ qua.'])]

    def ngan(ma, nhom, anh, dem={}, them=()):
        n = b['PE_NGAN'][ma]
        phut, _, dung_cho = n['phu'].partition(' · ')
        bu = [dict(anh=H(h), ten=t, lieu=m) for h, t, m in n['buoc']]
        for i, (g, t) in dem.items():
            bu[i].update(giay=g, dem=t)
        return dict(id=ma, nhom=nhom, ten=n['ten'], phut=phut, cho=dung_cho[:1].upper() + dung_cho[1:], anh=H(anh), buoc=bu, nhac=n['nhac'],
                    truoc=list(them), dung=[t for _, t in n['dung']], khan=n['khan'])
    ds.append(ngan('NS-001', 'sang', 'vung-tay', {4: (60, 'Đếm 1 phút')}))
    ds.append(dict(id='quan-sat-tho', nhom='ngay', ten='Quan sát hơi thở', phut='1–5 phút', anh='/assets/img/suc-khoe-tu-than/tho-nho.webp', tho=1,
                   truoc=['Ngồi hoặc nằm cho thoải mái.', 'Để ý hơi thở ở bụng hoặc ở cánh mũi. Chỗ nào rõ hơn thì theo chỗ đó.', 'Chỉ nhìn hơi thở, không sửa, không kéo dài.'],
                   nhac='Nếu càng để ý hơi thở càng thấy lo, hãy mở mắt, nhìn quanh phòng và làm việc khác.'))
    ds.append(ngan('TH-002', 'ngay', 'gian-co', {2: (20, 'Đếm 20 giây'), 4: (20, 'Đếm 20 giây')}))
    ds.append(ngan('TT-003', 'ngay', 'tho-phao'))
    ds.append(ngan('KH-002', 'ngay', 'tho-bung', them=['Bài này dành cho người đã quen quan sát hơi thở.']))
    say = lambda h, t, m: dict(anh=H(h), ten=t, lieu=m, y=['Máy sấy để mức ấm nhẹ, thử trên tay trước.', 'Cách da một gang tay, đưa qua đưa lại tới khi ấm dễ chịu.'])
    ds.append(dict(id='buoi-toi', nhom='toi', ten='Dưỡng sinh buổi tối', phut='20–25 phút', anh='/assets/img/suc-khoe-tu-than/sang-toi-nho.webp', buoc=[
        {**say('say-chan', 'Sấy ấm bàn chân', 'Kỹ hơn một chút · cả kẽ ngón chân'), 'luu': 'Tiểu đường, chân tê: đừng sấy chân, nên đi tất.'},
        say('say-lung', 'Sấy ấm lưng', 'Kỹ hơn một chút · dọc cột sống'), say('say-gay', 'Sấy ấm cổ gáy', 'Tới khi ấm dễ chịu'), say('say-bung', 'Sấy ấm bụng', 'Tới khi ấm dễ chịu'),
        dict(anh=H('keo-goi'), ten='Kéo gối về ngực', lieu='Mỗi chân 2–4 lần', y=['Nằm ngửa trên giường, co một gối.', 'Hai tay ôm gối, kéo nhẹ về ngực. Thở đều.', 'Giữ 15 đến 30 giây, rồi đổi chân.'], luu='Mới mổ, đang đau nhiều hoặc mang thai: hỏi bác sĩ trước.', giay=20, dem='Đếm 20 giây'),
        dict(anh=H('nhan-su'), ten='Tư thế Nhân sư', lieu='Làm 2 lần', y=['Nằm sấp trên nệm phẳng, hai chân duỗi.', 'Khuỷu tay dưới vai, nhấc nhẹ ngực, bụng áp nệm.', 'Giữ 5 đến 10 nhịp thở, hạ xuống nghỉ.'], luu='Mang thai, mới mổ bụng, gãy xương: không tập.'),
        dict(anh=H('thien'), ten='Ngồi thảnh thơi', lieu='5 phút', y=['Quan sát hơi thở vào, ra. Không cần sửa.', 'Buông lỏng trán, hàm, vai, bụng, bàn tay.', 'Hôm nay mình đã sống ra sao?'], giay=300, dem='Đếm 5 phút')],
        truoc=['Dùng máy sấy ở nơi khô ráo, không để trong chăn.', 'Tiểu đường, da mất cảm giác, đang mang thai: hỏi bác sĩ trước khi sấy.', 'Nóng rát, đỏ da hay buồn ngủ thì tắt máy ngay.'], nhac='Sấy xong: tắt, rút phích cắm, để nguội.'))
    ds.append(ngan('TT-002', 'toi', 'nam-ngua'))
    # Ăn uống, tóm từ trang Một bữa ăn lành (Thầy Nhơn giảng 31/12/2026)
    ds.append(dict(id='bua-an', nhom='ngay', ten='Một bữa ăn tỉnh thức', phut='Trong một bữa ăn', anh=H('com'), nhac='Dị ứng món nào thì tránh hẳn. Ăn theo lời bác sĩ dặn thì giữ đúng lời dặn ấy.', buoc=[
        dict(anh=H('thien'), ten='Lắng lại trước bữa', lieu='Một hơi thở', y=['Trước khi cầm đũa, nhận ra một hơi thở.', 'Đang giận, đang buồn nhiều thì ngồi yên vài phút rồi hãy ăn.']),
        dict(anh='/assets/img/suc-khoe-tu-than/an-uong-nho.webp', ten='Ăn chậm, nhai kỹ', lieu='Cất điện thoại, tắt tivi', y=['Nhai kỹ, cảm nhận vị của món ăn.', 'Chuyện căng thẳng để sau bữa.', 'Không vừa ăn vừa uống nước lạnh.']),
        dict(anh=H('com'), ten='Dừng khi vừa đủ', lieu='Đừng để quá no', y=['Thấy vừa bụng thì dừng đũa.', 'Buổi tối ăn nhẹ, không ăn sát giờ ngủ.']),
        dict(anh=H('di-bo'), ten='Sau bữa ăn', lieu='Ngồi yên, rồi đi thong thả', y=['Ngồi yên, thở nhẹ cho cả người thư giãn.', 'Đi thong thả vài vòng quanh nhà.', 'Không nằm ngay, không làm việc ngay.'])],
        truoc=['Chọn một bữa trong ngày, sáng, trưa hay tối đều được.', 'Đọc qua bốn bước, rồi cất điện thoại và ngồi vào bàn.']))
    ds.append(dict(id='biet-on', nhom='toi', ten='Ba điều biết ơn', phut='3–5 phút', anh='/assets/img/app/chap-tay.svg', ghi=1, truoc=['Ngồi yên một chút, nhớ lại ngày hôm nay.', 'Ghi ba điều mình biết ơn. Điều nhỏ cũng quý.'], nhac='Buồn lo kéo dài nhiều ngày thì nói với người thân, tìm chuyên gia tâm lý hoặc bác sĩ.'))
    tru = {'hoi-tho': ('quan-sat-tho', 'KH-002'), 'van-dong': ('NS-001', 'TH-002'), 'an-uong': ('bua-an',), 'duong-sinh': ('chin-dong-tac', 'buoi-toi', 'TT-002'), 'tam-hon': ('biet-on', 'TT-003')}
    for t, ids in tru.items():
        for x in ds:
            if x['id'] in ids:
                x['tru'] = t
    assert all('tru' in x for x in ds)
    return ds


def DOC(D_, b):
    S = '/assets/img/app/tru/'
    return [('Hơi thở: ngồi xuống, chỉ quan sát', 'Ba bước làm quen với hơi thở, từ người mới bắt đầu.', S + 'hoi-tho-2-nho.webp', D_('st-hoi-tho.html')),
            ('Vận động: hiểu mình trước khi tập', 'Nhìn sức hôm nay, thời tiết, thể trạng rồi hãy tập.', S + 'van-dong-2-nho.webp', D_('st-van-dong.html')),
            ('Ăn uống: đúng lúc, hợp mình, đúng tâm', 'Một bữa ăn chậm rãi, vừa đủ.', S + 'an-uong-3-nho.webp', D_('st-an-uong.html')),
            ('Tự dưỡng sinh: buổi sáng và buổi tối', 'Những việc nhỏ làm được tại nhà bằng đôi bàn tay.', S + 'duong-sinh-3-nho.webp', D_('st-duong-sinh.html')),
            ('Hàm dưỡng tâm hồn mỗi ngày', 'Bớt điều nặng lòng, thêm điều lành, lắng lại.', S + 'tam-hon-3-nho.webp', D_('st-tam-hon.html'))]


def _ics(buoi, gio):
    h, m = gio.split(':')
    ten, toi = ('Chăm mình buổi sáng', 'chín động tác buổi sáng') if buoi == 'sang' else ('Chăm mình buổi tối', 'dưỡng sinh buổi tối')
    d = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//nguyenquynhon.com//App//VI', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT', f'UID:nhac-{buoi}-{h}{m}@nguyenquynhon.com', 'DTSTAMP:20270101T000000Z',
         f'DTSTART:20270101T{h}{m}00', 'DURATION:PT15M', 'RRULE:FREQ=DAILY', f'SUMMARY:{ten}', f'DESCRIPTION:Mở app Tỉnh Thức\\, tập bài {toi}.', 'TRANSP:TRANSPARENT',
         'BEGIN:VALARM', 'ACTION:DISPLAY', f'DESCRIPTION:{ten}', 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR']
    return '\r\n'.join(d) + '\r\n'


_hinh = lambda h: f'/assets/img/hinh3d/{h[2:]}.webp' if h.startswith('3:') else f'/assets/img/hinh/{h}.svg'
# Hình đứng trước từng phần ở Tiên thiên, Hậu thiên của bản đồ
HINH_PHAN = {'Gan mật': '3:gan', 'Gân cơ, cổ vai gáy': '3:taytren', 'Mắt và đầu': '3:mat', 'Tim mạch': '3:tim', 'Giấc ngủ': '3:trang', 'Tinh thần': '3:sen', 'Dạ dày': 'bung', 'Ruột và ăn uống': '3:salad', 'Cơ bắp và cân nặng': '3:taytren', 'Phổi, mũi họng': '3:phoi', 'Da': '3:nuoc', 'Đại tràng': 'xoa-bung', 'Thận, tiết niệu': '3:nuocly', 'Xương khớp, lưng gối': '3:xuong', 'Tai và sức bền': '3:tai'}


def cong_chao(b, html):
    """Địa chỉ gốc nguyenquynhon.com: cổng chào của Không gian (Thầy Nhơn chốt 02/01/2027, 16:01). Lần đầu thì chào; đã qua cổng thì vào thẳng /app/.
    Dưới cổng có sẵn chữ giới thiệu, dịch vụ, liên hệ cho người đọc và cho Google. Trang chủ cũ giữ trọn ở /thay-nhon/."""
    D, W = lambda k: '/' + b['DUONG'][k], b['WEB']
    ten, mo = f"{b['TEN_WEB']} | Quảng Ngãi", 'Không gian Sức khỏe Tỉnh thức Việt cùng Thầy Nhơn, Y sĩ Y học cổ truyền tại Quảng Ngãi: bài tập, hơi thở, nhật ký chăm mình miễn phí, chăm sóc và đào tạo.'
    dau = f'''<title>{ten.replace('&', '&amp;')}</title>
<meta name="description" content="{mo}">
<link rel="canonical" href="{W}/">'''
    html = re.sub(r'<title>.*?<meta name="robots" content="noindex">', lambda m: dau, html, flags=re.S)
    html = re.sub(r'<meta property="og:(title|description|image|url)" content="[^"]*">\n', '', html).replace('<meta property="og:type"', f'''<meta property="og:title" content="{ten.replace('&', '&amp;')}">
<meta property="og:description" content="{mo}">
<meta property="og:image" content="{W}/assets/img/og-nui-som.jpg">
<meta property="og:url" content="{W}/">
<meta property="og:type"''')
    vao = '''<script>(function(){var h=location.hash,d='';try{d=localStorage.getItem('app-tt')||''}catch(e){}if(h.length>1)location.replace('/thay-nhon/'+h);else if(/"daChao":1/.test(d))location.replace('/app/')})()</script>'''
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + vao, 1).replace('</head>', b['ld_nhan_dien']() + '\n</head>')
    muc = [('/ve-toi/', 'Về Thầy Nhơn', 'Con đường làm nghề, chứng nhận'), ('/cham-soc/', 'Chăm sóc sức khỏe tại Quảng Ngãi', 'Xoa bóp, ấn huyệt, Yoga trị liệu, hẹn trước'),
           ('/thuc-hanh/', 'Thực hành tại nhà', 'Bài tập ngắn cho cổ vai gáy, giấc ngủ, hơi thở'), ('/cong-viec/', 'Khóa học và hoạt động', 'Yoga trị liệu, xoa bóp ấn huyệt, workshop'),
           ('/san-pham/', 'Sản phẩm và sách', 'Rượu xoa bóp, siro dưỡng sinh, sách'), ('/thay-nhon/', 'Trang giới thiệu đầy đủ', 'Sự kiện sắp tới, liên hệ')]
    for u, *_ in muc:
        assert (b['SITE'] / u[1:] / 'index.html').exists(), f'Cổng chào dẫn tới trang không có: {u}'
    gioi = f'''<section id="gioi-thieu" class="cgioi"><div><h2>Thầy Nhơn – Yoga trị liệu và Y học cổ truyền</h2>
<p>Thầy Nhơn (Nguyễn Quý Nhơn) là Y sĩ Y học cổ truyền tại Quảng Ngãi, giấy phép hành nghề số 802/QNG-GPHN. Không gian Sức khỏe Tỉnh thức Việt là nơi Thầy chia sẻ cách tự chăm sóc sức khỏe mỗi ngày qua năm việc: hơi thở, vận động, ăn uống, tự dưỡng sinh và hàm dưỡng tâm hồn.</p>
<ul>{''.join(f'<li><a href="{u}"><b>{t}</b><span>{m}</span></a></li>' for u, t, m in muc)}</ul>
<p>Điện thoại, Zalo: <a href="tel:0915472315">0915.472.315</a><br>Địa chỉ: 5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi</p>
<p class="cgioi__nho">Nội dung không thay thế chẩn đoán và điều trị y khoa. <a href="{D('quyen-rieng-tu.html')}">Quyền riêng tư</a></p></div></section>'''
    gioi = b['ngat_dong'](gioi)
    html = html.replace('<noscript>', gioi + '\n<noscript>')
    (b['SITE'] / 'index.html').write_text(html, encoding='utf-8')


def xuat(b):
    ra = b['SITE'] / 'app'
    (ra / 'nhac').mkdir(parents=True, exist_ok=True)
    (b['SITE'] / 'assets/img/giai-ma/tieu-de.svg').write_text((GOC / 'anh-goc/giai-ma/tieu-de.svg').read_text(encoding='utf-8').replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding='utf-8')
    TT = b['TT_TRU']
    LT = json.loads((GOC / 'noi-dung/loi-tinh-thuc.json').read_text(encoding='utf-8'))
    bia = runpy.run_path(str(GOC / 'anh-goc/app/bia.py'))['BIA'] if (GOC / 'anh-goc/app/bia.py').exists() else []
    for x in bia:
        assert (b['SITE'] / f'assets/img/app/bia/{x[0]}.webp').exists(), f'Thiếu ảnh bìa số {x[0]}, chạy anh-goc/app/bia.py'
    NT = json.loads((GOC / 'noi-dung/nam-tang.json').read_text(encoding='utf-8'))  # câu hỏi Đông y năm tạng, mo=false thì chỉ thấy ở #xem-thu
    LU = json.loads((GOC / 'noi-dung/luu-tam.json').read_text(encoding='utf-8'))   # gợi ý chăm sóc Thầy Nhơn đã duyệt 30/12/2026
    D_ = lambda k: '/' + b['DUONG'][k]
    # Bài đọc về năm trụ cột (trang có sẵn trên web); bài Nhật ký mới thì app tự lấy từ /api/cong-dong/bai
    doc = [dict(ten=t, tom=m, anh=a, url=u) for t, m, a, u in DOC(D_, b)]
    du_lieu = dict(
        canh={k: [[f'canh/{f.stem}', '50% 58%', *([1] if k == 'toi' else [])] for f in sorted((b['SITE'] / 'assets/img/app/canh').glob(f'{k}-*.webp'))] for k in ('sang', 'trua', 'chieu', 'toi')},
        cau=LT['cau'], hop=LT['hop'], trich=LT['trich'], bia={t: [x[0] for x in bia if x[1] == t] for t in LT['tru']}, doc=doc,
        bai=bai(b), web=b['WEB'], tin=[dict(nhan=n, ten=t, anh=f'/assets/img/tin-noi/{a}-nho.webp', url=u if u.startswith('/') else D_(u), het=h) for n, t, _, a, _, _, u, h in b['TIN_NOI']],
        tru=[dict(id=x[0], ten=x[1], ngan=x[2], ba=list(x[4:7]), to=f"/assets/img/suc-khoe-tu-than/{dict(zip(('hoi-tho', 'van-dong', 'an-uong', 'duong-sinh', 'tam-hon'), ('tho', 'van-dong', 'an-uong', 'sang-toi', 'tam-hon')))[x[0]]}-nho.webp", anh=f'/assets/img/hinh/{x[3]}.svg', thu=re.sub(r'<[^>]+>', '', x[7]), url='/' + b['DUONG'][b['TT_CO_TRANG'][x[0]][0]], nho=[f'/assets/img/app/tru/{x[0]}-{i}-nho.webp' for i in (1, 2, 3)]) for x in TT],
        ad=dict(cau=[dict(anh=f'/assets/img/hinh3d/{h[2:]}.webp' if h.startswith('3:') else f'/assets/img/hinh/{h}.svg', hoi=q, am=_tran(a), duong=_tran(d), lanh=l) for h, _, q, a, d, l in b['AD_CAU']],
                kq=b['AD_KQ'], vd={k: [v[0], [x[1:] for x in v[1]]] for k, v in b['AD_VD'].items()}, au={k: [v[0], [x[1:] for x in v[1]]] for k, v in b['AD_AU'].items()}),
        tang=[dict({k: x[k] for k in ('ma', 'hanh', 'ten', 'vung', 'man', 'anh', 'noi', 'cau', 'bao', 'bai')}, hoi=LU['hauThien'][x['hanh']]['hoi'], viec=LU['viecHomNay'][x['hanh']],
                   gy={k: {z: [[_hinh(h), t] for h, t in v] if z == 'dau' else v for z, v in LU['goiY'][x['hanh']][k].items() if v} for k in ('anUong', 'baiTap', 'hitTho', 'tamTri', 'loiSong')}) for x in NT['tang']],
        nep=LU['lichNgay'], moi=LU['moiGap'], hp={k: _hinh(v) for k, v in HINH_PHAN.items()},
        do=NT['do'], dy=NT['mo'], tinh=b['TINH_THANH'],
        gap=[[t, m] for _, t, m in b['AT_115']], hoi=[t for _, t, _ in b['AT_HOI']],
        uh=next(({'qr': f'/assets/img/app/{f.name}'} for f in sorted((GOC / 'site/assets/img/app').glob('ung-ho-qr.*'))), None),  # chưa có mã Thầy Nhơn gửi thì mục Ủng hộ ẩn
        gio=GIO_NHAC, link=dict(an_toan='/' + b['DUONG']['phap-lanh/an-toan.html'], rieng='/' + b['DUONG']['quyen-rieng-tu.html'], dat_lich='/' + b['DUONG']['dat-lich.html'], zalo=b['ZALO'], fb=b['LINK_FACEBOOK'], tiktok=b['LINK_TIKTOK'], nhat_ky='/cong-viec/nhat-ky/'))
    for k, ds in GIO_NHAC.items():
        for g in ds:
            (ra / 'nhac' / f"{k}-{g.replace(':', '')}.ics").write_bytes(_ics(k, g).encode())
    js = (GOC / 'app-thu/app.js').read_text(encoding='utf-8').replace('/*__LE__*/', (GOC / 'app-thu/le.js').read_text(encoding='utf-8')).replace('/*__THE__*/', (GOC / 'app-thu/the.js').read_text(encoding='utf-8')).replace('__DU_LIEU__', re.sub(r'(\d+) giờ (\d+)', '\\1\u00a0giờ\u00a0\\2', json.dumps(du_lieu, ensure_ascii=False, separators=(',', ':'))))
    for c in ('động tác', 'buổi sáng', 'buổi tối', 'bản đồ', 'Bản đồ', 'sức khỏe', 'Sức khỏe', 'hơi thở', 'một bên', 'dữ dội', 'thắt lưng', 'vai gáy', 'âm dương', 'chăm mình', 'căng thẳng', 'Thầy Nhơn', 'Trong ngày', 'thêm một', 'bác sĩ', 'hiểu mình', 'tu tập', 'trụ cột', 'dưỡng sinh', 'Dưỡng sinh', 'ngồi yên', 'tỉnh thức', 'biết ơn', 'chuỗi hạt', 'tâm hồn', 'tài khoản', 'mật khẩu', 'nhật ký', 'Nhật ký', 'hành trình', 'Hành trình', 'câu hỏi', 'tự thân', 'tiến bộ', 'bài viết', 'năm tạng', 'Đông y', 'thần số', 'Thần số', 'số học', 'dạ dày', 'giải mã', 'Giải mã', 'tư vấn', 'chia sẻ', 'Chia sẻ', 'đăng ký', 'Đăng ký', 'lưu tâm', 'lưng gối', 'ngủ dậy', 'Ngủ dậy', 'tuần trước', 'điện thoại'):
        js = js.replace(c, c.replace(' ', '\u00a0'))  # từ ghép không bị tách đôi khi xuống dòng
    js = js.replace('/*__DICH__*/', (GOC / 'app-thu/dich.js').read_text(encoding='utf-8')).replace('__EN__', json.dumps(tieng_anh(), ensure_ascii=False, separators=(',', ':')))  # sau bước nối từ ghép, để mẫu câu không bị đổi dấu cách
    css = dung_css(MAU)
    html = (GOC / 'app-thu/app.html').read_text(encoding='utf-8')
    # Danh sách tệp cần có sẵn để dùng khi mất mạng; đổi bất cứ tệp nào thì tên kho đổi, máy khách tự lấy bản mới
    anh = sorted(set(x for x in re.findall(r'/assets/[\w./-]+\.(?:svg|webp|png|woff2)', js + css + html) if '/app/bia/' not in x))  # hình năm trụ cột: bản nhỏ giữ sẵn, bản lớn xem tới đâu giữ tới đó (sw.js)
    for u in set(re.findall(r"'(/(?!assets|api|app)[\w-]+/(?:[\w-]+/)?)'", js)):
        assert (b['SITE'] / u[1:] / 'index.html').exists(), f'App dẫn tới trang không có: {u}'
    for a in anh:
        assert (b['SITE'] / a[1:]).exists(), f'App thiếu tệp {a}'
    dau = hashlib.sha256((js + css + html + ''.join(hashlib.sha256((b['SITE'] / a[1:]).read_bytes()).hexdigest() for a in anh)).encode()).hexdigest()[:10]
    html = html.replace('__V__', dau)
    (ra / 'index.html').write_text(html, encoding='utf-8')
    cong_chao(b, html)
    (ra / 'app.js').write_text(js, encoding='utf-8')
    (ra / 'app.css').write_text(css, encoding='utf-8')
    (ra / 'sw.js').write_text((GOC / 'app-thu/sw.js').read_text(encoding='utf-8').replace('__V__', dau).replace('__TEP__', json.dumps(['/app/', f'/app/app.js?v={dau}', f'/app/app.css?v={dau}', '/app/manifest.webmanifest'] + anh)), encoding='utf-8')
    (ra / 'manifest.webmanifest').write_text(json.dumps({
        'id': '/app/', 'name': TEN, 'short_name': TEN_NGAN, 'description': 'Mỗi ngày thực hành, ghi nhật ký và tự chăm sức khỏe của mình, cùng Thầy Nhơn.', 'lang': 'vi', 'start_url': '/app/', 'scope': '/', 'display': 'standalone',
        'background_color': '#F7F1E6', 'theme_color': '#F7F1E6', 'categories': ['health', 'lifestyle'],
        'icons': [{'src': '/assets/img/app/icon-an-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                  {'src': '/assets/img/app/icon-an-512-tron.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, ensure_ascii=False), encoding='utf-8')
    print('đã tạo app/ ·', dau)
