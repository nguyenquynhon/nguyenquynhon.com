-- Khóa học có duyệt từng bài (02/01/2027): khóa, mục theo phiên bản, nhật ký, bài đã học, buổi thực hành. Nội dung giống KHOA_HOC_SQL trong worker/khoa-hoc.js
CREATE TABLE IF NOT EXISTS kh_khoa (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  phien_ban TEXT NOT NULL DEFAULT '',
  nhom TEXT NOT NULL DEFAULT 'yhct',
  mo INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS kh_muc (
  khoa TEXT NOT NULL,
  loai TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  hien_tai INTEGER NOT NULL DEFAULT 1,
  stt INTEGER NOT NULL DEFAULT 0,
  data TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'cho',
  nguon TEXT NOT NULL DEFAULT 'chua',
  nguon_ghi TEXT NOT NULL DEFAULT '',
  ghi TEXT NOT NULL DEFAULT '',
  duyet_boi TEXT,
  duyet_luc INTEGER,
  tao_boi TEXT,
  tao_luc INTEGER NOT NULL,
  PRIMARY KEY (khoa, loai, ma, pb)
);
CREATE INDEX IF NOT EXISTS idx_kh_muc_ht ON kh_muc(khoa, loai, hien_tai);
CREATE TABLE IF NOT EXISTS kh_log (
  id INTEGER PRIMARY KEY,
  khoa TEXT NOT NULL,
  ma TEXT NOT NULL DEFAULT '',
  pb INTEGER,
  viec TEXT NOT NULL,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_kh_log_khoa ON kh_log(khoa, id);
CREATE TABLE IF NOT EXISTS kh_hoc (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  khoa TEXT NOT NULL,
  ma TEXT NOT NULL,
  pb INTEGER NOT NULL,
  luc INTEGER NOT NULL,
  PRIMARY KEY (user_id, khoa, ma)
);
CREATE TABLE IF NOT EXISTS kh_thuc_hanh (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  khoa TEXT NOT NULL,
  ngay TEXT NOT NULL,
  tt TEXT NOT NULL DEFAULT 'hen',
  diem TEXT,
  tong INTEGER,
  toi_da INTEGER,
  dat INTEGER,
  ghi TEXT NOT NULL DEFAULT '',
  boi TEXT,
  luc INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_kh_th_user ON kh_thuc_hanh(user_id, khoa, ngay);
