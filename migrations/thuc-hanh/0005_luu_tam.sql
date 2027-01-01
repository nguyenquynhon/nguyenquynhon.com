-- Sức khỏe lưu tâm: thông tin để mở lại bảng, và người muốn được tư vấn (29/12/2026)
CREATE TABLE IF NOT EXISTS luu_tam_phan_hoi (
  phan TEXT NOT NULL,
  hanh TEXT NOT NULL,
  muc TEXT NOT NULL,
  so INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (phan, hanh, muc)
);
CREATE TABLE IF NOT EXISTS luu_tam_profiles (
  user_id TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  data TEXT NOT NULL,
  lien_he INTEGER NOT NULL DEFAULT 0,
  dong_y_luc TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
