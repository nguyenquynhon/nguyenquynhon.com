// Worker nhỏ cho web nguyenquynhon.com
// - /api/luot-xem: đếm lượt truy cập (số thật, lưu trong Durable Object của Cloudflare)
// - Mọi đường dẫn khác: trả các trang tĩnh trong thư mục site/
export class LuotXem {
  constructor(ctx) { this.ctx = ctx; }
  async fetch(req) {
    let so = (await this.ctx.storage.get('so')) || 0;
    if (req.method === 'POST') { so += 1; await this.ctx.storage.put('so', so); }
    return Response.json({ so }, { headers: { 'cache-control': 'no-store' } });
  }
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/api/luot-xem') {
      if (req.method !== 'GET' && req.method !== 'POST') return new Response('', { status: 405 });
      const dt = env.LUOT_XEM.get(env.LUOT_XEM.idFromName('toan-trang'));
      return dt.fetch(new Request(req.url, { method: req.method }));
    }
    return env.ASSETS.fetch(req);
  },
};
