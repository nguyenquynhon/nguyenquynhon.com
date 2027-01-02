-- Góp ý và đánh giá app (02/01/2027): người dùng tự gửi, chỉ quản trị xem. cho_hien = người viết tự đồng ý cho hiện trong app; hien = quản trị đã đọc và cho hiện. Không lưu tài khoản, IP hay thông tin máy
CREATE TABLE IF NOT EXISTS app_gop_y (
  id INTEGER PRIMARY KEY,
  sao INTEGER NOT NULL CHECK (sao BETWEEN 1 AND 5),
  noi_dung TEXT NOT NULL DEFAULT '',
  ten TEXT NOT NULL DEFAULT '',
  lien_he TEXT NOT NULL DEFAULT '',
  doc INTEGER NOT NULL DEFAULT 0,
  luc TEXT NOT NULL,
  cho_hien INTEGER NOT NULL DEFAULT 0,
  hien INTEGER NOT NULL DEFAULT 0
);
