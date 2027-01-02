-- App Sức khỏe tự thân (02/01/2027): vai trò, tài liệu chuyên sâu theo nhóm, tiến độ học
CREATE TABLE IF NOT EXISTS app_vai_tro (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  vai TEXT NOT NULL,
  tt TEXT NOT NULL,
  hoc TEXT NOT NULL DEFAULT '',
  xin_luc INTEGER NOT NULL,
  duyet_luc INTEGER,
  duyet_boi TEXT,
  PRIMARY KEY (user_id, vai)
);
CREATE TABLE IF NOT EXISTS app_tai_lieu (
  id TEXT PRIMARY KEY,
  nhom TEXT NOT NULL,
  phan INTEGER NOT NULL,
  loai TEXT NOT NULL,
  ten TEXT NOT NULL,
  noi_dung TEXT NOT NULL,
  thu_tu INTEGER NOT NULL DEFAULT 0,
  mo INTEGER NOT NULL DEFAULT 0,
  updated_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_app_tai_lieu_nhom ON app_tai_lieu(nhom, phan, thu_tu);
CREATE TABLE IF NOT EXISTS app_hoc (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bai TEXT NOT NULL,
  diem INTEGER,
  tong INTEGER,
  luc INTEGER NOT NULL,
  PRIMARY KEY (user_id, bai)
);
