"""Sinh 03a-BANG-URL.csv: mọi trang trong site/ ánh xạ sang năm khu của app. Chạy lại khi thêm trang: python3 tai-lieu/SKTT-APP-MASTER-2027/tao_bang_url.py"""
import csv, collections, html, pathlib, re
O = pathlib.Path(__file__).resolve().parent; G = O.parents[1]; S = G / 'site'
SM = set(re.findall(r'<loc>https://nguyenquynhon\.com([^<]*)</loc>', (S / 'sitemap.xml').read_text()))
GIU, CHUYEN, SUA, MOI, THIEU, KHO = 'Giữ nguyên', 'Chuyển vị trí', 'Cần chỉnh sửa', 'Xây mới', 'Chưa đủ dữ liệu', 'Để trong kho'
# (đầu đường dẫn, khu, mục, loại, ghi chú). Dòng trên được xét trước.
L = [
 ('/404.html','—','Trang lỗi',GIU,''), ('/quan-tri/','Quản trị','—',SUA,'Mở rộng thành nơi quản trị nội dung'),
 ('/app/','Vỏ ứng dụng','Năm khu',SUA,'Giữ địa chỉ; đổi năm mục, mở cho khách tự do'),
 ('/thu-muc-tam/','Kho','—',KHO,'Trang nội bộ cũ'),
 ('/nhan-y-dao/thai-doc/','Kho','—',KHO,'Thầy đã rút hai gói thanh lọc; không dùng chữ "thải độc"'),
 ('/nhan-y-dao/tri-thuc/ban-do-nang-luong','Kho','—',THIEU,'Hệ thống đang được Thầy xây lại, chưa có tài liệu mới'),
 ('/thuc-hanh/108-huyet-lanh/','Khám phá','108 huyệt vị',THIEU,'12/108 huyệt có bản nháp, chưa huyệt nào được duyệt'),
 ('/thuc-hanh/84-asana-yoga/','Khám phá','84 Asana',THIEU,'84 tên gốc; chưa có hướng dẫn, hình, duyệt'),
 ('/thuc-hanh/108-phap-lanh/','Khám phá','108 pháp lành',THIEU,'Có khung 9 nhóm; 0 pháp đã đăng'),
 ('/thuc-hanh/nhom/','Khám phá','108 pháp lành',THIEU,'Nhóm của 108 pháp lành'), ('/thuc-hanh/loi/','Khám phá','108 pháp lành',THIEU,'Lối vào của 108 pháp lành'), ('/thuc-hanh/phap/','Khám phá','108 pháp lành',THIEU,'Khuôn trang một pháp'),
 ('/thuc-hanh/108-nguyen-lanh/','Thực hành','Lời nguyện',CHUYEN,'108 lời đủ chữ, đang ẩn; chưa có audio. Mở lại sau khi Thầy xác nhận'),
 ('/thuc-hanh/mot-ngay-tinh-thuc/','Hôm nay','Một ngày tỉnh thức',SUA,'Đang ẩn; gộp vào thẻ Một ngày tỉnh thức'),
 ('/thuc-hanh/goc-thien-tap/','Khám phá','Thư viện tỉnh thức',CHUYEN,'Bài đọc về thiền, đang ẩn'),
 ('/thuc-hanh/so-tay/','Nhật ký','Lịch sử thực hành',SUA,'Gộp dữ liệu sổ tay vào một nhật ký'),
 ('/thuc-hanh/an-toan/','Thực hành','Lưu ý an toàn',GIU,''), ('/thuc-hanh/bai-thuc-hanh/','Thực hành','Bài thực hành',GIU,'5 bài đã duyệt đang mở; 3 bài chờ duyệt vẫn ẩn'),
 ('/thuc-hanh/','Thực hành','Cổng Thực hành',GIU,''),
 ('/khong-gian/den-minh-tam/','Khám phá','Thư viện tỉnh thức',CHUYEN,'50 bài suy ngẫm, đang ẩn'),
 ('/khong-gian/tinh-thuc-la-gi/','Khám phá','Thư viện tỉnh thức',CHUYEN,'Bảy bài nền tảng, đang ẩn'),
 ('/khong-gian/ve-nha/','Khám phá','Thư viện tỉnh thức',CHUYEN,'Góc Hiểu mình, đang ẩn'),
 ('/khong-gian/bieu-tuong','Kho','—',KHO,'Nói về logo và nhận diện cũ'), ('/khong-gian/loi-cam-ket/','Kho','—',KHO,'Đã có ở Triết lý Nhân Y Đạo'),
 ('/khong-gian/hoi-tho-tinh-thuc/','Thực hành','Hơi thở',SUA,'Gộp vào công cụ thở, tránh hai bản'),
 ('/khong-gian/','Khám phá','Thư viện tỉnh thức',SUA,'Trang cũ đang ẩn; rà trùng ý trước khi mở'), ('/ba-anh-sang','Khám phá','Thư viện tỉnh thức',SUA,'Đang ẩn; trùng ý với trang Thân Tâm Trí'),
 ('/nhan-y-dao/triet-ly-nhan-y-dao/','Khám phá','Triết lý Nhân Y Đạo',GIU,''),
 ('/nhan-y-dao/tri-thuc/','Khám phá','Thư viện tỉnh thức',CHUYEN,'Góc YHCT, Góc Đọc; đang ẩn. Bài về ung thư, nhịn ăn, enzyme cần Thầy đọc lại'),
 ('/nhan-y-dao/duong-sinh/','Khám phá','Thư viện tỉnh thức',CHUYEN,'Góc Dưỡng sinh, đang ẩn'), ('/nhan-y-dao/','Kho','—',KHO,'Chuyên mục cũ, đã thay bằng Triết lý Nhân Y Đạo'),
 ('/nen-tang-chuyen-mon/','Khám phá','Theo chuyên ngành',GIU,''), ('/suc-khoe-tu-than/the-trang-am-duong/','Khám phá','Tự đánh giá thể trạng',GIU,''),
 ('/suc-khoe-tu-than/chin-dong-tac','Thực hành','Tự dưỡng sinh buổi sáng',GIU,''), ('/suc-khoe-tu-than/duong-sinh-buoi-toi','Thực hành','Tự dưỡng sinh buổi tối',GIU,''), ('/suc-khoe-tu-than/hoi-tho/thuc-hanh/','Thực hành','Hơi thở',GIU,''),
 ('/suc-khoe-tu-than/','Khám phá','Sức khỏe tự thân',GIU,''), ('/than-so-hoc-suc-khoe/','Khám phá','Bản đồ sức khỏe',GIU,'Giữ nhãn góc nhìn văn hóa'),
 ('/cham-soc','Của tôi','Dịch vụ và đặt lịch',GIU,''), ('/san-pham/','Của tôi','Dịch vụ và đặt lịch',GIU,'Không đặt ở Hôm nay'), ('/dat-lich/','Của tôi','Dịch vụ và đặt lịch',GIU,''),
 ('/cong-viec/nhat-ky/','Hôm nay','Thông tin mới',GIU,'Bài Thầy đăng; khác Nhật ký sức khỏe của người dùng'), ('/cong-dong/bai','Hôm nay','Thông tin mới',GIU,'Khuôn một bài Nhật ký hành trình'), ('/cong-dong/','Của tôi','Cộng đồng',KHO,'Trang cũ'),
 ('/cong-viec/','Của tôi','Học viện, khóa học',GIU,''), ('/hoc-vien/','Của tôi','Học viện, khóa học',SUA,'Đang ẩn; nối với tài liệu chuyên sâu trong app'),
 ('/su-kien/','Hôm nay','Thông tin mới',GIU,''), ('/le-tot-nghiep-2027/','Hôm nay','Thông tin mới',GIU,'Trang chuyển tiếp'),
 ('/dang-ky/','Của tôi','Hồ sơ thành viên',SUA,'Trang cũ đang ẩn; dùng hồ sơ trong app'),
 ('/ve-toi/','Của tôi','Người sáng lập, chuyên môn',GIU,''), ('/quyen-rieng-tu/','Của tôi','Quyền riêng tư',SUA,'Cập nhật khi đổi cách lưu dữ liệu'), ('/tim-kiem/','Khám phá','Tìm kiếm',GIU,''), ('/','Hôm nay','Màn chính',SUA,'Thành màn Hôm nay (Thầy chốt 02/01/2027); giữ tiêu đề, chữ giới thiệu, dữ liệu địa phương')]
ds = []
for f in sorted(S.rglob('*.html')):
    h = f.read_text(encoding='utf-8'); u = '/' + str(f.relative_to(S)).replace('index.html', '')
    k = next((x for x in L if (u == x[0] if x[0] == '/' else x[0] in u if 'thu-muc-tam' in x[0] else u.startswith(x[0]))), None)
    assert k, u
    t = re.search(r'<title>(.*?)</title>', h, re.S); t = html.unescape(t.group(1)).strip() if t else ''
    an = bool(re.search(r'<meta name="robots"[^>]*noindex', h)); ds.append([u, re.sub(r' [·|] (Thầy Nhơn|Đức Nghiêm Trí).*', '', t), 'ẩn' if an else 'mở', 'có' if u in SM else 'không', k[1], k[2], k[3], u, 'Giữ địa chỉ', k[4]])
with open(O / '03a-BANG-URL.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['Địa chỉ hiện tại', 'Tên trang', 'Tình trạng', 'Trong sitemap', 'Khu mới', 'Mục', 'Phân loại', 'Địa chỉ sau chuyển đổi', 'Cách xử lý', 'Ghi chú']); w.writerows(ds)
c = collections.Counter((r[6], r[2]) for r in ds); print(len(ds)); [print(k, v) for k, v in sorted(c.items())]
c = collections.Counter((r[4], r[5], r[2], r[6]) for r in ds); [print(k, v) for k, v in sorted(c.items())]
