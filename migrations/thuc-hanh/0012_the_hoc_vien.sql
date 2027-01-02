-- Thẻ do Học viện cấp (02/01/2027)
-- Thẻ do Học viện cấp (02/01/2027): số thẻ, từng bản đã ký, nhật ký thay đổi, khóa học, ảnh trên thẻ
CREATE TABLE IF NOT EXISTS the_so (
  loai TEXT PRIMARY KEY,
  so INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS the_khoa (
  ma TEXT PRIMARY KEY,
  ten TEXT NOT NULL,
  mau TEXT NOT NULL,
  bat_dau TEXT,
  luc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS the_the (
  card_id TEXT PRIMARY KEY,
  user_id TEXT,
  loai TEXT NOT NULL,
  khoa TEXT NOT NULL DEFAULT '',
  ban INTEGER NOT NULL,
  ma_bam TEXT NOT NULL UNIQUE,
  ma_kin TEXT NOT NULL,
  thu_hoi INTEGER NOT NULL DEFAULT 0,
  cong_khai INTEGER NOT NULL DEFAULT 0,
  cong_anh INTEGER NOT NULL DEFAULT 0,
  luc TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_the_mot ON the_the(user_id, loai, khoa) WHERE thu_hoi=0;
CREATE TABLE IF NOT EXISTS the_ban (
  card_id TEXT NOT NULL,
  ban INTEGER NOT NULL,
  du_lieu TEXT NOT NULL,
  chu_ky TEXT NOT NULL,
  luc TEXT NOT NULL,
  PRIMARY KEY (card_id, ban)
);
CREATE TABLE IF NOT EXISTS the_nhat_ky (
  id INTEGER PRIMARY KEY,
  card_id TEXT NOT NULL,
  viec TEXT NOT NULL,
  truoc TEXT,
  sau TEXT,
  ly_do TEXT NOT NULL DEFAULT '',
  ai TEXT NOT NULL,
  luc TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_the_nhat_ky ON the_nhat_ky(card_id, id);
CREATE TABLE IF NOT EXISTS the_anh (
  user_id TEXT PRIMARY KEY,
  bam TEXT NOT NULL,
  kieu TEXT NOT NULL,
  du_lieu TEXT NOT NULL,
  luc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS the_khoa_ky (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  du_lieu TEXT NOT NULL,
  luc TEXT NOT NULL
);
