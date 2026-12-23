"""Giữ chữ không rớt dòng sai chỗ trên điện thoại (Thầy 12/12/2026).

Chạy trên HTML đã dựng xong, chỉ đụng vào chữ trong <body> (bỏ qua script, style, textarea, pre, code):
1. Từ ghép tiếng Việt trong ngat-dong/tu-ghep.txt ("sức khỏe", "tỉnh thức", "Đức Nghiêm Trí"…) được nối bằng
   khoảng trắng không ngắt, nên không bao giờ bị tách làm hai dòng.
2. Số đi liền chữ sau ("4 giây", "108 Pháp") không bị tách.
3. Tiêu đề và câu ngắn (h1–h6, summary, label, figcaption, button, b, strong, dt, p/li/a/span ngắn):
   hai cụm chữ cuối dính nhau, để không còn một chữ lẻ nằm trơ ở dòng cuối.
Không đổi chữ nội dung: chỉ thay dấu cách thường bằng dấu cách không ngắt.
"""
import pathlib
import re

NB = ' '
_TU = {}
for _d in (pathlib.Path(__file__).parent / 'ngat-dong' / 'tu-ghep.txt').read_text(encoding='utf-8').splitlines():
    if not _d.strip() or _d.startswith('#'):
        continue
    _k, _, _v = _d.partition('\t')
    _TU[' '.join(_k.lower().split())] = int(_v or 1000)
_DAI = max(len(k.split()) for k in _TU)

_DAU = '.,;:!?…)]}»”’"\''
_MO = '([{«“‘"\''
_SO = re.compile(r'^[(\[“"]?\d[\d.,:/%]*$')


def _goc(t):
    return t.strip(_MO).rstrip(_DAU).lower()


def _noi_tu(tokens):
    """Chia các âm tiết thành nhóm (từ ghép) bằng quy hoạch động: chọn cách ghép có tổng điểm lớn nhất."""
    n = len(tokens)
    tot = [0] * (n + 1)
    buoc = [1] * (n + 1)
    for i in range(n - 1, -1, -1):
        tot[i], buoc[i] = tot[i + 1], 1
        for k in range(2, _DAI + 1):
            if i + k > n:
                break
            # chữ trước có dấu câu ở cuối thì không ghép qua
            if any(tokens[j][-1] in _DAU for j in range(i, i + k - 1)):
                break
            d = _TU.get(' '.join(_goc(t) for t in tokens[i:i + k]))
            if d and d + tot[i + k] > tot[i]:
                tot[i], buoc[i] = d + tot[i + k], k
    nhom, i = [], 0
    while i < n:
        nhom.append(tokens[i:i + buoc[i]])
        i += buoc[i]
    return nhom


def _xu_ly_chu(s):
    """Một đoạn chữ thuần (giữa hai thẻ): nối từ ghép, nối số với chữ sau."""
    if ' ' not in s:
        return s
    phan = re.split(r'( +)', s)  # giữ nguyên xuống dòng, tab
    # chỉ xử lý từng đoạn không có xuống dòng
    if len(s) > 20000:
        return s
    out = []
    for doan in re.split(r'(\s*\n\s*|\t)', s):
        if not doan or doan.isspace() or ' ' not in doan.strip():
            out.append(doan)
            continue
        dau = doan[:len(doan) - len(doan.lstrip(' '))]
        cuoi = doan[len(doan.rstrip(' ')):]
        tok = doan.strip(' ').split(' ')
        if '' in tok:  # nhiều dấu cách liền nhau: để nguyên
            out.append(doan)
            continue
        nhom = [NB.join(g) for g in _noi_tu(tok)]
        # số + chữ sau
        r = []
        for g in nhom:
            if r and _SO.match(r[-1]) and len(r[-1]) <= 6:
                r[-1] = r[-1] + NB + g
            else:
                r.append(g)
        out.append(dau + ' '.join(r) + cuoi)
    del phan
    return ''.join(out).replace(' · ', NB + '· ')  # dấu chấm giữa đứng cuối dòng, không rơi xuống đầu dòng sau


_BO_QUA = {'script', 'style', 'textarea', 'pre', 'code', 'noscript', 'template', 'option', 'select'}
_TIEU_DE = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'summary', 'label', 'figcaption', 'button', 'b', 'strong', 'dt', 'legend', 'caption', 'th'}
_NGAN = {'p', 'li', 'a', 'span', 'em', 'i', 'small', 'blockquote', 'dd', 'td', 'cite', 'q'}
_GIOI_NGAN = 110      # số ký tự: câu ngắn hơn mức này coi như câu dẫn, chống chữ lẻ cuối dòng
_GIOI_CUM = 16        # cụm cuối dài hơn mức này thì thôi không dính (khỏi tràn khung điện thoại)
# lưới ô hình hẹp (class lh, dl-hinh trong build.py): chỉ giữ từ ghép, không dính cụm cuối, để chữ chia dòng đều trong ô
_LUOI_HINH = re.compile(r'<ul class="lh .*?</ul>|<ol class="pe-hinh">.*?</ol>|<div class="(?:lh|dl-chon dl-hinh|the-tab__nut|pe-dung pe-dung--gon)[ "].*?</div>', re.S)
_VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'wbr', 'source', 'area', 'col', 'embed', 'track', 'param', 'base'}


def _dinh_cuoi(parts, idx):
    """Dính hai cụm cuối trong đoạn chữ parts[idx] (đoạn chữ cuối cùng của phần tử)."""
    s = parts[idx]
    t = s.rstrip()
    k = t.rfind(' ')
    if k <= 0:
        return
    truoc = t[:k].rstrip()
    if not truoc:
        return
    cum = t[k + 1:]
    cum_truoc = truoc.split(' ')[-1]
    if len(cum_truoc) + 1 + len(cum) > _GIOI_CUM:
        return
    if cum_truoc in ('·', '—', '–', '|', '→', '←', '↗', '/'):
        return
    parts[idx] = truoc + NB + cum + s[len(t):]


def ngat_dong(html):
    i = html.find('<body')
    if i < 0:
        return html
    dau, than = html[:i], html[i:]
    parts = re.split(r'(<!--.*?-->|<[^>]+>)', than, flags=re.S)
    bo = 0
    stack = []  # [tên thẻ, chỉ số đoạn chữ cuối, tổng ký tự, có khối con]
    for j, p in enumerate(parts):
        if not p:
            continue
        if p.startswith('<!--'):
            continue
        if p.startswith('<'):
            m = re.match(r'</?\s*([a-zA-Z0-9]+)', p)
            if not m:
                continue
            ten = m.group(1).lower()
            dong = p.startswith('</')
            if ten in _BO_QUA:
                if dong:
                    bo = max(0, bo - 1)
                elif not p.endswith('/>'):
                    bo += 1
                continue
            if ten in _VOID or p.endswith('/>'):
                if ten == 'br' and stack:
                    stack[-1][1] = None  # có xuống dòng chủ ý: không dính qua
                continue
            if not dong:
                if stack and ten in ('div', 'p', 'ul', 'ol', 'li', 'section', 'article', 'figure', 'h1', 'h2', 'h3', 'h4', 'table'):
                    stack[-1][3] = True
                stack.append([ten, None, 0, False])
                continue
            # thẻ đóng: tìm thẻ mở tương ứng gần nhất
            for q in range(len(stack) - 1, -1, -1):
                if stack[q][0] == ten:
                    break
            else:
                continue
            while len(stack) > q:
                e = stack.pop()
                if e[0] == ten and e[1] is not None and not e[3] and e[2] >= 3:
                    if e[0] in _TIEU_DE or (e[0] in _NGAN and e[2] <= _GIOI_NGAN):
                        _dinh_cuoi(parts, e[1])
                # truyền độ dài + đoạn chữ cuối lên phần tử cha (thẻ nội dòng như <em> nằm trong tiêu đề)
                if stack:
                    cha = stack[-1]
                    cha[2] += e[2]
                    if e[1] is not None:
                        cha[1] = e[1]
                    cha[3] = cha[3] or e[3]
            continue
        if bo:
            continue
        if p.strip():
            parts[j] = _xu_ly_chu(p)
            if stack:
                stack[-1][1] = j
                stack[-1][2] += len(p.strip())
    return dau + _LUOI_HINH.sub(lambda m: re.sub(r'>[^<]+', lambda c: _xu_ly_chu(c[0].replace(NB, ' ')), m[0]), ''.join(parts))
