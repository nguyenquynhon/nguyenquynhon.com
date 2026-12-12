// Ba nút cuối bài viết (Thầy 12/12/2026): Yêu thích · Chia sẻ · Lưu để đọc lại, kèm số người.
// Durable Object "TuongTac" (SQLite, gói miễn phí).
// - Mỗi thiết bị có một mã ngẫu nhiên (trình duyệt tự tạo, không gắn với tên, số điện thoại hay email).
//   Mỗi mã chỉ được tính MỘT lần cho mỗi bài và mỗi nút, nên số hiện ra là "số người" (theo thiết bị), không phải số lần bấm.
// - "Chia sẻ" = số người đã bấm nút chia sẻ trên web, không phải số lượt chia sẻ thật trên Facebook hay Zalo.
// - Không lưu IP: chỉ giữ bản băm IP theo giờ để chặn bấm hàng loạt, xóa sau 2 giờ.
const LOAI = ['yeu', 'chia', 'luu'];
const RE_BAI = /^\/[A-Za-z0-9\-._~\/%]{0,280}(\?id=\d{1,9})?$/;
const RE_MAY = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const GHI_MOI_GIO = 120;

const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

export function chuanBai(s) {
  let d = String(s || '').trim();
  if (!RE_BAI.test(d)) return '';
  const [p, q] = d.split('?');
  let duong = p.replace(/\/index\.html$/, '/').replace(/\/{2,}/g, '/');
  return duong + (q ? '?' + q : '');
}

export class TuongTac {
  constructor(ctx) {
    this.sql = ctx.storage.sql;
    ctx.blockConcurrencyWhile(async () => {
      this.sql.exec(`CREATE TABLE IF NOT EXISTS dem (bai TEXT NOT NULL, loai TEXT NOT NULL, so INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (bai, loai))`);
      this.sql.exec(`CREATE TABLE IF NOT EXISTS bam (bai TEXT NOT NULL, loai TEXT NOT NULL, may TEXT NOT NULL, luc TEXT NOT NULL, PRIMARY KEY (bai, loai, may))`);
      this.sql.exec(`CREATE TABLE IF NOT EXISTS gioi (khoa TEXT PRIMARY KEY, gio INTEGER NOT NULL, n INTEGER NOT NULL)`);
    });
  }

  so(bai) {
    const o = { yeu: 0, chia: 0, luu: 0 };
    for (const r of this.sql.exec('SELECT loai, so FROM dem WHERE bai=?', bai)) o[r.loai] = r.so;
    return o;
  }
  toi(bai, may) {
    const o = { yeu: false, chia: false, luu: false };
    if (may) for (const r of this.sql.exec('SELECT loai FROM bam WHERE bai=? AND may=?', bai, may)) o[r.loai] = true;
    return o;
  }

  async fetch(req) {
    const url = new URL(req.url);
    if (req.method === 'GET') {
      const bai = chuanBai(url.searchParams.get('bai'));
      if (!bai) return json({ loi: 'Bài không hợp lệ.' }, 400);
      const may = RE_MAY.test(url.searchParams.get('may') || '') ? url.searchParams.get('may').toLowerCase() : '';
      return json({ so: this.so(bai), toi: this.toi(bai, may) });
    }
    if (req.method !== 'POST') return json({ loi: 'Không có chức năng này.' }, 405);
    let t = {};
    try { t = await req.json(); } catch (e) { return json({ loi: 'Dữ liệu không đọc được.' }, 400); }
    const bai = chuanBai(t.bai), loai = String(t.loai || ''), may = String(t.may || '').toLowerCase();
    if (!bai || !LOAI.includes(loai) || !RE_MAY.test(may)) return json({ loi: 'Dữ liệu không hợp lệ.' }, 400);
    // chặn bấm hàng loạt: tối đa GHI_MOI_GIO lần ghi mỗi giờ cho một IP (chỉ giữ bản băm)
    const gio = Math.floor(Date.now() / 3600000);
    const khoa = req.headers.get('x-ip-bam') || '';
    if (khoa) {
      this.sql.exec('DELETE FROM gioi WHERE gio < ?', gio - 1);
      const r = [...this.sql.exec('SELECT n FROM gioi WHERE khoa=? AND gio=?', khoa, gio)][0];
      if (r && r.n >= GHI_MOI_GIO) return json({ loi: 'Bạn bấm hơi nhiều, xin thử lại sau ít phút.', so: this.so(bai), toi: this.toi(bai, may) }, 429);
      this.sql.exec('INSERT INTO gioi(khoa,gio,n) VALUES(?,?,1) ON CONFLICT(khoa) DO UPDATE SET n = CASE WHEN gio = excluded.gio THEN n + 1 ELSE 1 END, gio = excluded.gio', khoa, gio);
    }
    const da = [...this.sql.exec('SELECT 1 FROM bam WHERE bai=? AND loai=? AND may=?', bai, loai, may)].length > 0;
    // chia sẻ chỉ cộng, không trừ; yêu thích và lưu bật/tắt được
    const bat = loai === 'chia' ? true : !!t.bat;
    if (bat && !da) {
      this.sql.exec('INSERT INTO bam(bai,loai,may,luc) VALUES(?,?,?,?)', bai, loai, may, new Date().toISOString());
      this.sql.exec('INSERT INTO dem(bai,loai,so) VALUES(?,?,1) ON CONFLICT(bai,loai) DO UPDATE SET so = so + 1', bai, loai);
    } else if (!bat && da) {
      this.sql.exec('DELETE FROM bam WHERE bai=? AND loai=? AND may=?', bai, loai, may);
      this.sql.exec('UPDATE dem SET so = MAX(so - 1, 0) WHERE bai=? AND loai=?', bai, loai);
    }
    return json({ so: this.so(bai), toi: this.toi(bai, may) });
  }
}
