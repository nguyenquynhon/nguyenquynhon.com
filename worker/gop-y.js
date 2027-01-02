// Góp ý và đánh giá app 1 đến 5 sao (Thầy Nhơn giao 02/01/2027). Chạy trong Durable Object ThucHanh.
// Người dùng tự gửi, không cần tài khoản. Chỉ Admin đọc ở /quan-tri/#app, KHÔNG công khai. Không lưu tài khoản, IP, nhật ký hay thông tin máy.
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const loi = (m, s = 400) => json({ loi: m }, s);
const chu = (v, n) => (typeof v === 'string' ? v : '').replace(/[\u0000-\u0009\u000b-\u001f]/g, '').trim().slice(0, n);

export async function guiGopY(kho, t, chan) {
  if (!Number.isInteger(t.sao) || t.sao < 1 || t.sao > 5) return loi('Xin chọn từ 1 đến 5 sao.');
  if (await chan()) return loi('Bạn đã gửi nhiều góp ý liền nhau. Xin thử lại sau.', 429);
  await kho.run('INSERT INTO app_gop_y(sao,noi_dung,ten,lien_he,luc) VALUES(?,?,?,?,?)', t.sao, chu(t.y, 1000), chu(t.ten, 60), chu(t.lien_he, 60), new Date().toISOString());
  return json({ ok: true });
}
export async function qtGopY(kho, phuong, t) {
  if (phuong === 'GET') return json({ ds: await kho.all('SELECT id,sao,noi_dung,ten,lien_he,doc,luc FROM app_gop_y ORDER BY id DESC LIMIT 500'), dem: await kho.all('SELECT sao, COUNT(*) AS so FROM app_gop_y GROUP BY sao') });
  if (!Number.isInteger(t.id)) return loi('Thiếu mã góp ý.');
  if (t.viec === 'doc') await kho.run('UPDATE app_gop_y SET doc=? WHERE id=?', t.doc ? 1 : 0, t.id);
  else if (t.viec === 'xoa') await kho.run('DELETE FROM app_gop_y WHERE id=?', t.id);
  else return loi('Không có chức năng này.', 404);
  return json({ ok: true });
}
