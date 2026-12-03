// Worker nhỏ cho web nguyenquynhon.com
// - /api/luot-xem: đếm lượt truy cập (số thật, lưu trong Durable Object của Cloudflare)
// - /api/cong-dong/*: bài Cộng đồng, ảnh, đăng ký tham gia, trang quản trị (Durable Object "CongDong")
// - /cong-dong/bai?id=N: trang một bài, điền sẵn tiêu đề và ảnh để chia sẻ Zalo/Facebook đẹp
// - Mọi đường dẫn khác: trả các trang tĩnh trong thư mục site/
import { CongDong } from './cong-dong.js';
export { CongDong };

export class LuotXem {
  constructor(ctx) { this.ctx = ctx; }
  async fetch(req) {
    let so = (await this.ctx.storage.get('so')) || 0;
    if (req.method === 'POST') { so += 1; await this.ctx.storage.put('so', so); }
    return Response.json({ so }, { headers: { 'cache-control': 'no-store' } });
  }
}

function congDong(env) {
  return env.CONG_DONG.get(env.CONG_DONG.idFromName('cong-dong'));
}

class DatThuocTinh {
  constructor(gt) { this.gt = gt; }
  element(el) { el.setAttribute('content', this.gt); }
}
class DatHref {
  constructor(gt) { this.gt = gt; }
  element(el) { el.setAttribute('href', this.gt); }
}
class DatChu {
  constructor(gt) { this.gt = gt; }
  element(el) { el.setInnerContent(this.gt); }
}

async function trangBai(req, env, url) {
  const trang = await env.ASSETS.fetch(new Request(new URL('/cong-dong/bai', url), req));
  const id = parseInt(url.searchParams.get('id') || '', 10);
  if (!id || !trang.ok) return trang;
  let bai = null;
  try {
    const r = await congDong(env).fetch(new Request(`${url.origin}/api/cong-dong/bai/${id}`));
    if (r.ok) bai = (await r.json()).bai;
  } catch (e) { bai = null; }
  if (!bai) return trang;
  const tieuDe = `${bai.tieu_de} · Cộng đồng · Đức Nghiêm Trí`;
  const moTa = (bai.tom_tat || bai.noi_dung || '').slice(0, 180);
  const dauUrl = `${url.origin}/cong-dong/bai?id=${id}`;
  let rw = new HTMLRewriter()
    .on('title', new DatChu(tieuDe))
    .on('meta[property="og:title"]', new DatThuocTinh(tieuDe))
    .on('meta[name="description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:url"]', new DatThuocTinh(dauUrl))
    .on('link[rel="canonical"]', new DatHref(dauUrl));
  if (bai.anh && bai.anh.length) rw = rw.on('meta[property="og:image"]', new DatThuocTinh(`${url.origin}/api/cong-dong/anh/${bai.anh[0]}`));
  return rw.transform(trang);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/api/luot-xem') {
      if (req.method !== 'GET' && req.method !== 'POST') return new Response('', { status: 405 });
      const dt = env.LUOT_XEM.get(env.LUOT_XEM.idFromName('toan-trang'));
      return dt.fetch(new Request(req.url, { method: req.method }));
    }
    if (url.pathname.startsWith('/api/cong-dong/')) {
      const dau = new Headers(req.headers);
      dau.set('x-ip', req.headers.get('cf-connecting-ip') || '');
      return congDong(env).fetch(new Request(req, { headers: dau }));
    }
    if (url.pathname === '/cong-dong/bai' && req.method === 'GET') return trangBai(req, env, url);
    return env.ASSETS.fetch(req);
  },
};
