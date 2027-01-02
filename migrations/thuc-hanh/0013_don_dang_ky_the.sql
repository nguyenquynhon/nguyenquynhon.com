-- Đơn đăng ký thẻ (02/01/2027): danh sách chờ Thầy Nhơn duyệt, giữ số thẻ theo thứ tự đăng ký
CREATE TABLE IF NOT EXISTS the_don (
  id INTEGER PRIMARY KEY,
  user_id TEXT NOT NULL,
  vai TEXT NOT NULL,
  loai TEXT NOT NULL,
  so INTEGER,
  tt TEXT NOT NULL DEFAULT 'cho',
  luc INTEGER NOT NULL,
  xu_luc INTEGER,
  xu_boi TEXT,
  the TEXT,
  UNIQUE (user_id, vai)
);
