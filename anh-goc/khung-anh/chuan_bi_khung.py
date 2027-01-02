"""Bộ 7 khung Thầy Nhơn gửi 02/01/2027 → các khuôn dùng để dựng ảnh. Chạy: python3 anh-goc/khung-anh/chuan_bi_khung.py <thư mục 7 hình gốc>
Mỗi khung ra ba bản, KHÔNG kéo méo hình Thầy: <mã>-goc (như Thầy gửi, TikTok) · <mã>-doc (4:5, Facebook: nối thêm giấy trơn dưới đầu khung)
· <mã>-ngang (3:2, Google và ảnh đầu bài web: bớt giấy ở giữa, đầu khung thu nhỏ bên phải, bỏ số điện thoại vì Google không nhận).
· <mã>-the (1200×630, ảnh chia sẻ link: từ bản ngang, kéo cả phần dưới lên 170px).
Mỗi bản có thêm tệp -tren: cành lá, hoa, viền, dải màu tách nền, để đặt chồng lên ảnh. Cần numpy, scipy, pillow."""
import sys, glob, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bo-khung')
# mã: (tệp, hàng giấy trơn để nối thêm, đầu khung x1 y1 x2 y2, vạch trái x, y trên, vạch phải x, y dưới của hai ô; mép trái ô web, x chia, mép phải ô điện thoại)
K = {
  'kh01': ('KH-01*', (276, 385), (150, 40, 1020, 276), (126, 1152, 1006, 1222), (224, 609, 927)),
  'kh02': ('KH-02*', (276, 355), (150, 40, 1024, 276), (166, 1164, 1018, 1232), (221, 607, 932)),
  'kh03': ('KH-03*-sua.png', (303, 340), (150, 40, 1024, 274), (102, 1154, 1072, 1227), (211, 608, 954)),
  'kh04': ('KH-04*', (265, 308), (160, 35, 1046, 266), (116, 1116, 1132, 1188), (230, 632, 997)),
  'kh05': ('KH-05*-sua.png', (270, 342), (150, 35, 1046, 270), (92, 1110, 1148, 1184), (214, 634, 1017)),
  'kh06': ('KH-06*', (284, 328), (150, 35, 1046, 272), (100, 1106, 1150, 1180), (223, 631, 1022)),
  'sukien': ('thong-bao*', (485, 700), (160, 32, 1075, 250), (88, 1102, 1166, 1175), (226, 637, 1023)),
}
def tach(a):
    """phần không phải giấy, không phải hình chìm → lớp trên có nền trong"""
    f = a.astype(float); S = f.max(2) - f.min(2); L = f.mean(2)
    vat = (S > 72) | (L < 150)
    lab, n = nd.label(~vat); dt = np.bincount(lab.ravel()); dt[0] = 0
    nen = np.isin(lab, np.where(dt > 4000)[0])
    vat = nd.binary_opening(~nen, iterations=1)
    m = nd.gaussian_filter(nd.binary_erosion(vat, iterations=1).astype(float), .8)
    return np.dstack([a, (m * 255).astype('uint8')])
def luu(a, ten, tren=True):
    Image.fromarray(a).save(f'{RA}/{ten}.webp', quality=90, method=6)
    if tren: Image.fromarray(tach(a)).save(f'{RA}/{ten}-tren.webp', quality=90, method=6)
for ma, (tep, (g1, g2), dau, lh, chia) in K.items():
    a = np.array(Image.open(glob.glob(os.path.join(sys.argv[1], tep))[0]).convert('RGB')); H, W = a.shape[:2]
    luu(a, ma + '-goc')
    # bản đứng 4:5
    them = round(W * 1.25) - H; d = a[g1:g2]; soi = np.concatenate([d[::-1], d]); day = np.concatenate([soi] * (them // len(soi) + 2))[:them]
    # mép nối dưới: dải nối bắt đầu bằng hàng g2-1 soi gương nên liền, mép kết thúc hòa dần vào hàng g2
    noi = np.concatenate([a[:g2], day, a[g2:]]).astype(float); y = g2 + them; r = 24
    for i in range(r): noi[y - r + i] = noi[y - r + i] * (1 - i / r) + a[g2 - r + i] * (i / r)
    luu(noi.astype('uint8'), ma + '-doc')
    # bản ngang 3:2
    nho = nd.gaussian_filter1d(a[g1:g2, np.clip(np.arange(W), 75, W - 75)].astype(float).mean(0), 30, axis=0); ket = a[g1:g2].astype(float) - nd.gaussian_filter(a[g1:g2].astype(float), (12, 12, 0))
    so = np.concatenate([ket, ket[::-1]] * 12)
    def giay(h): return np.clip(nho[None] + so[:h], 0, 255)
    Hn = round(W / 1.5); T = 290; b = H - (Hn - T)
    n = np.concatenate([a[:T], a[b:]]).astype(float); g = giay(Hn)
    t = np.linspace(0, 1, 120)[:, None, None]; n[T - 120:T] = a[T - 120:T] * (1 - t) + a[b - 120:b] * t  # nối viền cho liền màu
    n[T - 120:T, 46:W - 46] = a[T - 120:T, 46:W - 46]
    m = np.zeros((Hn, W)); x1, y1, x2, y2 = dau; m[y1:T, x1:x2] = 1
    m[T - 14:T + 60, 48:W - 48] = np.maximum(m[T - 14:T + 60, 48:W - 48], np.concatenate([np.ones(24), np.linspace(1, 0, 50)])[:, None])
    if ma not in ('kh04', 'kh05'):  # hình chìm bị cắt nửa thì che hẳn, chừa núi hai bên
        cu = 935 - (b - T) if ma != 'sukien' else T + 20; cot = np.clip(np.minimum(np.arange(W) - 190, 1010 - np.arange(W)) / 60, 0, 1)
        m[T:cu + 30] = np.maximum(m[T:cu + 30], cot[None] * np.clip((cu + 30 - np.arange(T, cu + 30)) / 40, 0, 1)[:, None])
    dec = nd.binary_dilation(tach(a[b:])[..., 3] > 100, iterations=8) ; m[T:][dec] = 0
    if ma == 'kh03': m[T - 14:T, 1060:] = 0
    m = nd.gaussian_filter(m, 5)[..., None]; n = n * (1 - m) + g * m
    c = a[y1:y2, x1:x2].astype(float) / np.median(a[g1:g2, x1:x2], axis=(0, 1)); tl = 470 / (x2 - x1)
    c = np.stack([np.array(Image.fromarray(c[..., k].astype('float32')).resize((470, round((y2 - y1) * tl)), Image.LANCZOS)) for k in range(3)], 2)
    mep = np.ones(c.shape[:2]); mep[:4] = mep[-4:] = 0; mep[:, :4] = mep[:, -4:] = 0; mep = nd.gaussian_filter(mep, 3)[..., None]
    px, py = W - 640, 44; o = n[py:py + c.shape[0], px:px + 470]; o[:] = o * (1 - mep) + np.clip(o * c, 0, 255) * mep
    # hai ô → một ô web ở giữa; xóa từng ô và hai vạch hai bên bằng cách nối màu trên với dưới
    lx1, ly1, lx2, ly2 = lh; w1, giua, d2 = chia; s = b - T; ly1 -= s; ly2 -= s; yg = (ly1 + ly2) // 2
    web = n[ly1:ly2, w1 - 2:giua].copy(); cot = np.where((np.abs(web - web[:3].mean((0, 1))).max(2)[12:-12] > 60).any(0))[0]; web = web[:, :cot[-1] + 5]
    def xoa(ya, yb, xa, xb):
        t = np.linspace(0, 1, yb - ya)[:, None, None]; lop = lambda y: nd.gaussian_filter1d(n[y:y + 3, xa:xb].mean(0), 6, axis=0)[None]
        n[ya:yb, xa:xb] = lop(ya - 3) * (1 - t) + lop(yb) * t + np.random.default_rng(1).normal(0, 1.6, (yb - ya, xb - xa, 1))
    xoa(ly1, ly2, w1 - 5, d2 + 6); xoa(yg - 8, yg + 9, lx1, w1); xoa(yg - 8, yg + 9, d2, lx2)
    x = (W - web.shape[1]) // 2; n[ly1:ly2, x:x + web.shape[1]] = web
    luu(np.clip(n, 0, 255).astype('uint8'), ma + '-ngang')
    # bản thẻ chia sẻ link: phần dưới (sóng, hoa, viền) trượt lên, chồng lên nền giấy nên cành lá không bị cắt
    n = np.clip(n, 0, 255).astype('uint8'); al = tach(n)[..., 3] / 255.; Ht = round(W * 630 / 1200); s = Hn - Ht
    y = np.arange(Ht); w = np.clip((y - 185) / 90, 0, 1)[:, None] * np.ones((1, W)); tr = al[:Ht].copy(); tr[300:] = 0; du = al[s:].copy(); du *= np.clip((y - 125) / 55, 0, 1)[:, None]
    w = np.maximum(w * (1 - tr), du)[..., None]
    luu(np.clip(n[:Ht] * (1 - w) + n[s:] * w, 0, 255).astype('uint8'), ma + '-the')
    print(ma, W, H, '→', noi.shape[:2][::-1], (W, Hn))
