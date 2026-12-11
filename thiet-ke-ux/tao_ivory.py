# -*- coding: utf-8 -*-
"""Sinh khối CSS "NHỊP TRE · IVORY TỰ ĐỘNG" cuối site/assets/style.css.
Quét các quy tắc CSS cũ (viết cho nền tối) có màu chữ sáng / nền tối viết cứng, rồi viết quy tắc body.ivory tương ứng
để trang Ivory (giấy ngà) đọc rõ. Chạy lại mỗi khi style.css phía trên thay đổi:  python3 thiet-ke-ux/tao_ivory.py
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'site/assets/style.css'
BD, KT = '/* >>> NHỊP TRE · IVORY TỰ ĐỘNG (tao_ivory.py, đừng sửa tay) */', '/* <<< NHỊP TRE · IVORY TỰ ĐỘNG */'
css = P.read_text(encoding='utf-8')
if BD in css:
    css = css[:css.index(BD)] + css[css.index(KT) + len(KT):]
goc = css.split('NHỊP TRE · TRANG CHỦ')[0]  # chỉ quét phần CSS cũ
BO = ('.dau', '.chan2', '.hop', '.bang-tin', '.noi', '.chuong', '.bia-tranh', '.nt', '.menu', '.loi-nhan', 'body.ivory', ':root',
      '.thap-den', '.bia-', '.tin-moi', 'html', '.dao', '.vn-', 'body.menu')

def sang(v):
    v = v.strip().lower()
    m = re.match(r'#([0-9a-f]{3,8})$', v)
    if m:
        h = m.group(1)
        if len(h) == 3: h = ''.join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    else:
        m = re.match(r'rgba?\((\d+),\s*(\d+),\s*(\d+)', v)
        if not m: return None
        r, g, b = map(int, m.groups())
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255

def mau_chu(v):
    l = sang(v)
    if l is None or l < 0.6: return None
    vl = v.lower()
    a = re.search(r'rgba\([^)]*,\s*([\d.]+)\)', vl)
    if any(x in vl for x in ('f3d386', 'e1b65b', 'f6d98c', 'fff1c1', 'ffe29a', 'f7c744', 'e8c77a')) or re.match(r'rgba?\(2[2-5]\d,\s*1[6-9]\d,\s*[0-9]{1,3}', vl):
        return '#0F3D1F'
    if a and float(a.group(1)) < .8: return '#55625A'
    return '#1D2620'

def nen_toi(v):
    vl = v.strip().lower()
    if 'gradient' in vl or 'url(' in vl: return False
    a = re.match(r'rgba\([^)]*,\s*([\d.]+)\)', vl)
    if a and float(a.group(1)) < .3: return False
    l = sang(vl.split()[0]) if vl else None
    return l is not None and l < 0.2

# Thẻ tự có nền gradient tối (thẻ màu, bìa): giữ nguyên chữ sáng bên trong
TOI = set()
for m in re.finditer(r'([^{}@]+)\{([^{}]*)\}', goc):
    mb = re.search(r'background(?:-image)?\s*:\s*([^;]*gradient[^;]*)', m.group(2))
    if not mb or 'url(' in mb.group(1) or 'transparent' in mb.group(1): continue
    mau = re.findall(r'#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)', mb.group(1))
    if mau and all((sang(x) or 0) < .25 and not re.search(r',\s*0?\.[0-4]\d*\)$', x) for x in mau):
        for c in re.findall(r'\.([\w-]+)', m.group(1).split(',')[-1].split()[-1] if m.group(1).strip() else ''):
            TOI.add('.' + c)
TOI -= {'.the', '.form', '.cn'}
ra = []
for m in re.finditer(r'([^{}@]+)\{([^{}]*)\}', goc):
    sel, body = m.group(1).strip(), m.group(2)
    if not sel or sel.startswith('/*'): sel = re.sub(r'/\*.*?\*/', '', sel, flags=re.S).strip()
    if not sel or any(b in sel for b in BO) or any(re.search(re.escape(t)+r'(?![\w-])', sel) for t in TOI) or '::' in sel or 'from' == sel or '%' in sel: continue
    them = []
    mc = re.search(r'(?:^|;)\s*color\s*:\s*([^;!]+)(!important)?', body)
    if mc and mau_chu(mc.group(1)):
        them.append(f'color:{mau_chu(mc.group(1))}' + ('!important' if mc.group(2) else ''))
    mb = re.search(r'(?:^|;)\s*background(?:-color)?\s*:\s*([^;!]+)', body)
    if mb and nen_toi(mb.group(1)):
        them.append('background:#FBF8F1')
    if them:
        s2 = ','.join('body.ivory main ' + s.strip() for s in sel.split(',') if s.strip())
        ra.append(f'{s2}{{{";".join(them)}}}')
NIGHT = ('--nen:#0E1A14;--nen-2:#0B1817;--ngoc:#123029;--ngoc-2:#0D221E;--chu:#F4EDDF;--mo:rgba(244,237,223,.66);'
         '--vang:#E1B65B;--vang-2:#F3D386;--vang-3:#9A6F22;--soi:rgba(225,182,91,.16);--soi-vang:rgba(225,182,91,.42);color:#F4EDDF')
if TOI: ra.append(','.join('body.ivory main ' + t for t in sorted(TOI)) + '{' + NIGHT + '}')
khoi = BD + '\n' + '\n'.join(ra) + '\n' + KT + '\n'
TAY = '/* === NHỊP TRE · IVORY TAY'
if TAY in css:
    i = css.index(TAY); css = css[:i].rstrip() + '\n\n' + khoi + '\n' + css[i:]
else:
    css = css.rstrip() + '\n\n' + khoi
P.write_text(css, encoding='utf-8')
print('đã viết', len(ra), 'quy tắc; thẻ tối giữ:', len(TOI))
