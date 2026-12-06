"""Sinh mã VietQR tĩnh (chuẩn NAPAS/EMVCo) cho tài khoản Đèn Minh Tâm, không qua dịch vụ ngoài.
Cần thư viện segno (pip install segno). Chạy: python3 anh-goc/qr/tao_vietqr.py <BIN> <số TK> <nội dung> <file ra .svg>
MB Bank BIN = 970422."""
import sys, segno

def tlv(i, v):
    return f'{i}{len(v):02d}{v}'

def crc16(s):
    c = 0xFFFF
    for b in s.encode():
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) if c & 0x8000 else (c << 1)
            c &= 0xFFFF
    return f'{c:04X}'

def vietqr(bin_, stk, noi_dung=''):
    tk = tlv('00', 'A000000727') + tlv('01', tlv('00', bin_) + tlv('01', stk)) + tlv('02', 'QRIBFTTA')
    s = tlv('00', '01') + tlv('01', '11') + tlv('38', tk) + tlv('53', '704') + tlv('58', 'VN')
    if noi_dung:
        s += tlv('62', tlv('08', noi_dung))
    s += '6304'
    return s + crc16(s)

if __name__ == '__main__':
    bin_, stk, nd, ra = sys.argv[1:5]
    p = vietqr(bin_, stk, nd)
    print(p)
    segno.make(p, error='m', micro=False).save(ra, scale=8, border=3, dark='#0B1A1B', light='#FFFFFF', xmldecl=False, svgns=True, title='VietQR Đèn Minh Tâm')
