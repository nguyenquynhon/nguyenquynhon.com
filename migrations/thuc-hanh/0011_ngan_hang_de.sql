-- Ngân hàng đề của Học viện (02/01/2027): câu hỏi theo phiên bản, duyệt từng câu, lượt làm, câu trả lời. Nội dung giống NGAN_HANG_SQL trong worker/ngan-hang.js
CREATE TABLE IF NOT EXISTS nh_bo (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  nhom TEXT NOT NULL DEFAULT 'yhct',
  mo INTEGER NOT NULL DEFAULT 0,
  thi INTEGER NOT NULL DEFAULT 0,
  xem_lai INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS nh_cau (
  bo TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  hien_tai INTEGER NOT NULL DEFAULT 1,
  data TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'cho',
  on_tap INTEGER NOT NULL DEFAULT 0,
  thi INTEGER NOT NULL DEFAULT 0,
  ghi TEXT NOT NULL DEFAULT '',
  duyet_boi TEXT,
  duyet_luc INTEGER,
  tao_boi TEXT,
  tao_luc INTEGER NOT NULL,
  PRIMARY KEY (bo, ma, pb)
);
CREATE INDEX IF NOT EXISTS idx_nh_cau_ht ON nh_cau(bo, hien_tai);
CREATE TABLE IF NOT EXISTS nh_log (
  id INTEGER PRIMARY KEY,
  bo TEXT NOT NULL,
  ma TEXT NOT NULL DEFAULT '',
  pb INTEGER,
  viec TEXT NOT NULL,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_nh_log_bo ON nh_log(bo, id);
CREATE TABLE IF NOT EXISTS nh_luot (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bo TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  che_do TEXT NOT NULL,
  cau TEXT NOT NULL,
  trang INTEGER NOT NULL DEFAULT 1,
  tt TEXT NOT NULL DEFAULT 'dang',
  tong INTEGER NOT NULL,
  dung INTEGER NOT NULL DEFAULT 0,
  ket TEXT,
  bat_dau INTEGER NOT NULL,
  xong_luc INTEGER
);
CREATE INDEX IF NOT EXISTS idx_nh_luot_user ON nh_luot(user_id, bo, bat_dau);
CREATE TABLE IF NOT EXISTS nh_tra_loi (
  luot TEXT NOT NULL REFERENCES nh_luot(id) ON DELETE CASCADE,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  chon TEXT NOT NULL,
  dung INTEGER NOT NULL,
  luc INTEGER NOT NULL,
  PRIMARY KEY (luot, ma)
);
