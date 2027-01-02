// Practice Engine · lược đồ dữ liệu máy chủ (migration 0001). Một nguồn duy nhất:
//   - Durable Object "ThucHanh" chạy chuỗi này khi khởi động (CREATE ... IF NOT EXISTS).
//   - D1: cùng nội dung nằm ở migrations/thuc-hanh/0001_practice_engine.sql (kiểm thử đối chiếu hai bản giống nhau).
// Bảng nội dung (practice_*, assessment_questions, quiz_questions, challenge_days) để dành cho quản trị trên máy chủ;
// hiện nội dung bài vẫn nằm trong noi-dung/thuc-hanh/*.json của kho mã.
export const SCHEMA_SQL = `
CREATE TABLE IF NOT EXISTS users (
  id TEXT PRIMARY KEY,
  ten_dang_nhap TEXT NOT NULL UNIQUE,
  ten_hien_thi TEXT NOT NULL DEFAULT '',
  mat_khau_hash TEXT NOT NULL,
  mat_khau_salt TEXT NOT NULL,
  khoi_phuc_hash TEXT NOT NULL,
  khoi_phuc_salt TEXT NOT NULL,
  dong_y_luc TEXT NOT NULL,
  seq INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS auth_sessions (
  token_hash TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at TEXT NOT NULL,
  expires_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_auth_sessions_user ON auth_sessions(user_id);
CREATE TABLE IF NOT EXISTS login_attempts (
  khoa TEXT PRIMARY KEY,
  so INTEGER NOT NULL DEFAULT 0,
  khoa_den INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS guest_profiles (
  guest_id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  so_ban_ghi INTEGER NOT NULL DEFAULT 0,
  migrated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS practice_categories (
  id TEXT PRIMARY KEY,
  collection TEXT NOT NULL,
  ten TEXT NOT NULL,
  thu_tu INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS practice_contents (
  id TEXT PRIMARY KEY,
  slug TEXT NOT NULL UNIQUE,
  category_id TEXT REFERENCES practice_categories(id),
  title TEXT NOT NULL,
  review_status TEXT NOT NULL DEFAULT 'nhap',
  visible INTEGER NOT NULL DEFAULT 1,
  tools TEXT NOT NULL DEFAULT '{}',
  data TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS practice_steps (
  content_id TEXT NOT NULL REFERENCES practice_contents(id) ON DELETE CASCADE,
  thu_tu INTEGER NOT NULL,
  title TEXT NOT NULL,
  text TEXT NOT NULL DEFAULT '',
  PRIMARY KEY (content_id, thu_tu)
);
CREATE TABLE IF NOT EXISTS practice_media (
  id TEXT PRIMARY KEY,
  content_id TEXT NOT NULL REFERENCES practice_contents(id) ON DELETE CASCADE,
  loai TEXT NOT NULL,
  url TEXT NOT NULL,
  mo_ta TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS assessment_questions (
  id TEXT PRIMARY KEY,
  content_id TEXT NOT NULL REFERENCES practice_contents(id) ON DELETE CASCADE,
  assessment_id TEXT NOT NULL,
  thu_tu INTEGER NOT NULL,
  type TEXT NOT NULL,
  text TEXT NOT NULL,
  data TEXT NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS quiz_questions (
  id TEXT PRIMARY KEY,
  content_id TEXT NOT NULL REFERENCES practice_contents(id) ON DELETE CASCADE,
  quiz_id TEXT NOT NULL,
  thu_tu INTEGER NOT NULL,
  type TEXT NOT NULL,
  text TEXT NOT NULL,
  data TEXT NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS practice_challenges (
  id TEXT PRIMARY KEY,
  content_id TEXT NOT NULL REFERENCES practice_contents(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  so_ngay INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS challenge_days (
  challenge_id TEXT NOT NULL REFERENCES practice_challenges(id) ON DELETE CASCADE,
  day INTEGER NOT NULL,
  title TEXT NOT NULL,
  data TEXT NOT NULL DEFAULT '{}',
  PRIMARY KEY (challenge_id, day)
);
CREATE TABLE IF NOT EXISTS practice_sessions (
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, practice_id TEXT,
  data TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, deleted_at TEXT, schema_version INTEGER NOT NULL DEFAULT 1, seq INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_practice_sessions_user_seq ON practice_sessions(user_id, seq);
CREATE TABLE IF NOT EXISTS practice_journals (
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, practice_id TEXT,
  data TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, deleted_at TEXT, schema_version INTEGER NOT NULL DEFAULT 1, seq INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_practice_journals_user_seq ON practice_journals(user_id, seq);
CREATE TABLE IF NOT EXISTS assessment_results (
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, practice_id TEXT,
  data TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, deleted_at TEXT, schema_version INTEGER NOT NULL DEFAULT 1, seq INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_assessment_results_user_seq ON assessment_results(user_id, seq);
CREATE TABLE IF NOT EXISTS quiz_attempts (
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, practice_id TEXT,
  data TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, deleted_at TEXT, schema_version INTEGER NOT NULL DEFAULT 1, seq INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_quiz_attempts_user_seq ON quiz_attempts(user_id, seq);
CREATE TABLE IF NOT EXISTS challenge_participants (
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE, practice_id TEXT,
  data TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, deleted_at TEXT, schema_version INTEGER NOT NULL DEFAULT 1, seq INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_challenge_participants_user_seq ON challenge_participants(user_id, seq);
CREATE TABLE IF NOT EXISTS progress_records (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  ngay TEXT NOT NULL,
  giay INTEGER NOT NULL DEFAULT 0,
  so_buoi INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (user_id, ngay)
);
CREATE TABLE IF NOT EXISTS achievements (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  ma TEXT NOT NULL,
  ten TEXT NOT NULL,
  dat_luc TEXT NOT NULL,
  PRIMARY KEY (user_id, ma)
);
CREATE TABLE IF NOT EXISTS user_settings (
  user_id TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  data TEXT NOT NULL DEFAULT '{}',
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sync_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  record_id TEXT,
  kind TEXT,
  viec TEXT NOT NULL,
  du_lieu_cu TEXT,
  luc TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sync_logs_user ON sync_logs(user_id, id);
-- Bài đã lưu để đọc lại (nút "Lưu" cuối bài, Thầy 12/12/2026): chỉ địa chỉ + tên bài
CREATE TABLE IF NOT EXISTS saved_articles (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  url TEXT NOT NULL,
  title TEXT NOT NULL,
  saved_at TEXT NOT NULL,
  PRIMARY KEY (user_id, url)
);
CREATE TABLE IF NOT EXISTS content_reviews (
  practice_id TEXT PRIMARY KEY,
  slug TEXT NOT NULL,
  review_status TEXT NOT NULL,
  reviewed_by TEXT NOT NULL,
  reviewed_at TEXT NOT NULL
);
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
`;
