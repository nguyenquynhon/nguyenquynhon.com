-- App Sức khỏe tự thân (02/01/2027): nhóm học tự thêm được, quyền xem có thời hạn
CREATE TABLE IF NOT EXISTS app_nhom (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  mo_ta TEXT NOT NULL DEFAULT '',
  phan TEXT NOT NULL,
  nhan INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS app_cap_quyen (
  id INTEGER PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  vai TEXT NOT NULL,
  han INTEGER,
  ghi TEXT NOT NULL DEFAULT '',
  luc INTEGER NOT NULL,
  boi TEXT
);
CREATE INDEX IF NOT EXISTS idx_app_cap_quyen_user ON app_cap_quyen(user_id, vai, id);
