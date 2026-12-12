-- Trạng thái duyệt bài thực hành do Quý Nhơn bấm trên trang quản trị (12/12/2026)
CREATE TABLE IF NOT EXISTS content_reviews (
  practice_id TEXT PRIMARY KEY,
  slug TEXT NOT NULL,
  review_status TEXT NOT NULL,
  reviewed_by TEXT NOT NULL,
  reviewed_at TEXT NOT NULL
);
