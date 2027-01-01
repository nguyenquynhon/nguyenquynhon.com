-- App Sức khỏe tự thân (01/01/2027): câu hỏi người dùng app gửi Thầy Nhơn để được tư vấn
CREATE TABLE IF NOT EXISTS app_hoi (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  chu_de TEXT NOT NULL,
  noi_dung TEXT NOT NULL,
  xong INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_app_hoi_user ON app_hoi(user_id, created_at);
