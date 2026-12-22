-- Đặt lịch: hồ sơ sức khỏe khách tự khai (nhớ cho lần sau) và đơn đặt lịch (22/12/2026)
CREATE TABLE IF NOT EXISTS health_profiles (
  user_id TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  data TEXT NOT NULL,
  dong_y_luc TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS bookings (
  id TEXT PRIMARY KEY,
  ma TEXT NOT NULL UNIQUE,
  user_id TEXT,
  ho_ten TEXT NOT NULL,
  dien_thoai TEXT NOT NULL DEFAULT '',
  ngay TEXT NOT NULL DEFAULT '',
  khung_gio TEXT NOT NULL DEFAULT '',
  so_cho INTEGER NOT NULL DEFAULT 1,
  trang_thai TEXT NOT NULL DEFAULT 'moi',
  data TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_bookings_ngay ON bookings(ngay);
CREATE INDEX IF NOT EXISTS idx_bookings_user ON bookings(user_id);
