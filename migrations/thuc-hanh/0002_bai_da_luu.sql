-- Bài đã lưu để đọc lại (nút "Lưu" cuối bài, 12/12/2026)
CREATE TABLE IF NOT EXISTS saved_articles (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  url TEXT NOT NULL,
  title TEXT NOT NULL,
  saved_at TEXT NOT NULL,
  PRIMARY KEY (user_id, url)
);
