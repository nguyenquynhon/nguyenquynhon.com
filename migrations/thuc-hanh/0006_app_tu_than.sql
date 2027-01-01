-- App Sức khỏe tự thân (01/01/2027): hồ sơ và nhật ký từng ngày của người có tài khoản
CREATE TABLE IF NOT EXISTS app_ho_so (
  user_id TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS app_ngay (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  ngay TEXT NOT NULL,
  data TEXT NOT NULL,
  updated_at INTEGER NOT NULL,
  PRIMARY KEY (user_id, ngay)
);
