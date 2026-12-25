"""Tranh "Triết lý Nhân Y Đạo" (Thầy gửi 25/12/2026): xóa chữ in sẵn (chữ trên web viết bằng HTML), giữ tên viết cọ, ba vòng, biểu tượng, cảnh vườn.
Chạy: python3 anh-goc/triet-ly/tach_hinh.py"""
import pathlib
import cv2
import numpy as np
D = pathlib.Path(__file__).parent
RA = D.parents[1] / 'site/assets/img/triet-ly'
RA.mkdir(parents=True, exist_ok=True)
goc = cv2.imread(str(D / 'triet-ly-nhan-y-dao-goc-thay-gui.png'))[:, :, :3]
H, W = goc.shape[:2]
# (x0, y0, x1, y1): khung chữ in sẵn; viền khung nằm trên nền trơn để loang màu từ viền vào cho liền
VUNG = [
    (306, 196, 894, 236), (666, 192, 692, 208), (300, 243, 895, 285),  # dòng phụ, câu nghiêng
    (518, 373, 684, 446), (484, 411, 726, 496), (490, 484, 712, 521),  # Nhân
    (416, 559, 510, 617), (681, 560, 806, 591), (694, 587, 796, 616),  # Y đức, Phụng sự
    (572, 650, 602, 676), (650, 650, 682, 676), (518, 662, 684, 706), (532, 700, 670, 753),  # Trí tuệ
    (296, 638, 372, 700), (222, 692, 457, 790), (237, 784, 457, 842),  # Y
    (816, 646, 952, 706), (768, 694, 998, 730), (768, 726, 992, 790), (768, 784, 974, 840),  # Đạo
    (521, 828, 685, 890),  # Dưỡng sinh
    (318, 953, 890, 1001),  # Giá trị ứng dụng
    (184, 1068, 416, 1162), (482, 1066, 730, 1159), (800, 1068, 1008, 1162),
    (344, 1184, 942, 1242)]
sach = goc.astype(np.float32)
hat = np.random.default_rng(7).normal(0, 2.0, (H, W, 1)).astype(np.float32)
for x0, y0, x1, y1 in VUNG:
    h, w = y1 - y0, x1 - x0
    em = cv2.medianBlur(np.clip(sach, 0, 255).astype(np.uint8), 7).astype(np.float32)
    # màu bốn cạnh khung (đã làm êm), giải phương trình Laplace cho phần bên trong
    n = 4
    vien = cv2.resize(em[y0 - n:y1 + n, x0 - n:x1 + n], (w // n + 2, h // n + 2), interpolation=cv2.INTER_AREA)
    o = vien.copy()
    for canh in (np.s_[0], np.s_[-1], np.s_[:, 0], np.s_[:, -1]):  # nét vàng, chữ sót chạm viền: không cho loang vào
        t, d = np.percentile(vien[canh], (30, 90), axis=0)
        vien[canh] = np.clip(vien[canh], t, d)
    for c in range(3):
        for hang in (0, -1):
            o[hang, :, c] = cv2.GaussianBlur(vien[hang, :, c].reshape(1, -1), (0, 0), 3)
        for cot in (0, -1):
            o[:, cot, c] = cv2.GaussianBlur(vien[:, cot, c].reshape(-1, 1), (0, 0), 3).ravel()
    o[1:-1, 1:-1] = o[[0, -1]].mean((0, 1))
    for _ in range(4000):
        o[1:-1, 1:-1] = (o[:-2, 1:-1] + o[2:, 1:-1] + o[1:-1, :-2] + o[1:-1, 2:]) / 4
    lap = cv2.resize(o, (w + 2 * n, h + 2 * n), interpolation=cv2.INTER_CUBIC)[n:-n, n:-n] + hat[y0:y1, x0:x1]
    # nét chữ (lệch hẳn so với nền) thì lấp trọn; phần còn lại hòa dần vào tranh cho không thấy mép khung
    lech = np.abs((sach[y0:y1, x0:x1] - lap).mean(2))
    net = cv2.dilate((lech > 26).astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m = np.zeros((h, w), np.float32)
    r = min(16, h // 5)
    m[r // 2:-(r // 2), r // 2:-(r // 2)] = 1
    m = cv2.GaussianBlur(m, (0, 0), r / 4)
    bien = np.ones((h, w), np.float32)
    bien[0], bien[-1], bien[:, 0], bien[:, -1] = 0, 0, 0, 0
    m = np.maximum(m, cv2.GaussianBlur(net, (0, 0), 1) * bien)[..., None]
    sach[y0:y1, x0:x1] = sach[y0:y1, x0:x1] * (1 - m) + lap * m
sach = np.clip(sach, 0, 255).astype(np.uint8)


def ghi(ten, anh, rong, q=82):
    h, w = anh.shape[:2]
    a = cv2.resize(anh, (rong, round(h * rong / w)), interpolation=cv2.INTER_AREA if rong < w else cv2.INTER_LANCZOS4)
    cv2.imwrite(str(RA / f'{ten}.webp'), a, [cv2.IMWRITE_WEBP_QUALITY, q])


ghi('tranh-1199', sach, 1199, 84)
ghi('tranh-mo', cv2.GaussianBlur(sach, (0, 0), 14), 300, 60)  # nền mờ hai bên trên máy tính
ghi('vong-940', sach[70:950, 130:1070], 940)  # điện thoại: tên + ba vòng
ghi('sen-goc', sach[1090:, :236], 236)  # hoa sen góc dưới trên điện thoại
# hình đầu trang của từng trang con (x giữa, y giữa, nửa cạnh)
for ten, x, y, r in [('nhan', 601, 356, 72), ('y', 316, 602, 82), ('dao', 884, 608, 82), ('y-duc', 465, 545, 62), ('phung-su', 746, 545, 62), ('duong-sinh', 601, 812, 60),
                     ('tri-tue', 601, 640, 100), ('ban-than', 95, 1175, 110), ('nghe-nghiep', 1110, 420, 150), ('cong-dong', 1075, 930, 120)]:
    x0, y0 = max(0, min(W - 2 * r, x - r)), max(0, min(H - 2 * r, y - r))
    ghi(ten, sach[y0:y0 + 2 * r, x0:x0 + 2 * r], 400)
if __name__ == '__main__':
    cv2.imwrite('/tmp/sach.png', sach)
