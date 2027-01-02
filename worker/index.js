// Worker nhỏ cho web nguyenquynhon.com
// - /api/luot-xem: đếm lượt truy cập (số thật, lưu trong Durable Object của Cloudflare)
// - /api/cong-dong/*: bài Cộng đồng, ảnh, đăng ký tham gia, trang quản trị (Durable Object "CongDong")
// - /api/phap-lanh/*: Pháp Lành (Durable Object "PhapLanh"); quản trị dùng chung đăng nhập của /quan-tri/
// - /api/thuc-hanh/*: Practice Engine, tài khoản thành viên + đồng bộ (Durable Object "ThucHanh", Thầy bật 12/12/2026)
// - /api/tuong-tac: ba nút cuối bài (Yêu thích · Chia sẻ · Lưu), đếm số người theo thiết bị (Durable Object "TuongTac")
// - /api/asana/*: 84 Asana Yoga (Durable Object "Asana"): sửa hồ sơ, ảnh, xuất JSON; dùng chung đăng nhập /quan-tri/
// - /thuc-hanh/phap/<MÃ>/ (trước 12/12/2026 là /phap-lanh/phap/): trang một pháp đã đăng, worker điền nội dung vào khuôn
// - /cong-dong/bai?id=N: trang một bài, điền sẵn tiêu đề và ảnh để chia sẻ Zalo/Facebook đẹp
// - Mọi đường dẫn khác: trả các trang tĩnh trong thư mục site/
import { CongDong } from './cong-dong.js';
import { PhapLanh, veTrangPhap } from './phap-lanh.js';
import { Asana } from './asana.js';
import { ThucHanh, apiThucHanh } from './thuc-hanh.js';
import { TuongTac } from './tuong-tac.js';
export { CongDong, PhapLanh, Asana, ThucHanh, TuongTac };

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
function phapLanh(env) {
  return env.PHAP_LANH.get(env.PHAP_LANH.idFromName('phap-lanh'));
}

// Một hệ đăng nhập cho cả web: hỏi CongDong (nơi giữ phiên) xem ai đang đăng nhập
async function nguoiQuanTri(req, env, url) {
  const r = await congDong(env).fetch(new Request(`${url.origin}/api/cong-dong/qt/toi`, { headers: { cookie: req.headers.get('cookie') || '' } }));
  if (!r.ok) return null;
  return (await r.json()).nguoi;
}

async function apiPhapLanh(req, env, url) {
  const dau = new Headers(req.headers);
  for (const k of ['x-tk', 'x-ten', 'x-quyen']) dau.delete(k);  // không tin đầu do trình duyệt gửi
  if (url.pathname.startsWith('/api/phap-lanh/qt/')) {
    const nguoi = await nguoiQuanTri(req, env, url);
    if (nguoi) { dau.set('x-tk', nguoi.tk); dau.set('x-ten', encodeURIComponent(nguoi.ten)); dau.set('x-quyen', (nguoi.quyen || []).join(',')); }
    // Xem thử bản chưa đăng, đúng giao diện trang thật (chỉ người quản trị)
    const xt = url.pathname.match(/^\/api\/phap-lanh\/qt\/xem-thu\/([A-Za-z]\d{2})$/);
    if (xt && req.method === 'GET') {
      if (!nguoi) return new Response('Xin đăng nhập ở trang quản trị.', { status: 401, headers: { 'content-type': 'text/plain; charset=utf-8' } });
      const r = await phapLanh(env).fetch(new Request(`${url.origin}/api/phap-lanh/qt/phap/${xt[1].toUpperCase()}`, { headers: dau }));
      if (!r.ok) return r;
      return trangPhap(req, env, url, xt[1].toUpperCase(), (await r.json()).phap);
    }
  }
  return phapLanh(env).fetch(new Request(req, { headers: dau }));
}

// 84 Asana: ảnh công khai đọc thẳng; phần quản trị phải đăng nhập (không tin đầu x-* do trình duyệt gửi)
async function apiAsana(req, env, url) {
  const kho = env.ASANA.get(env.ASANA.idFromName('84-asana'));
  const dau = new Headers(req.headers);
  for (const k of ['x-tk', 'x-ten', 'x-quyen']) dau.delete(k);
  if (url.pathname.startsWith('/api/asana/qt/')) {
    const nguoi = await nguoiQuanTri(req, env, url);
    if (!nguoi) return Response.json({ loi: 'Xin đăng nhập lại.' }, { status: 401 });
    dau.set('x-tk', nguoi.tk); dau.set('x-quyen', (nguoi.quyen || []).join(','));
  }
  return kho.fetch(new Request(req, { headers: dau }));
}

// Practice Engine: phần quản trị (duyệt bài) phải đăng nhập chung /quan-tri/; không tin đầu x-* do trình duyệt gửi
async function apiThucHanhQT(req, env, url) {
  const dau = new Headers(req.headers);
  for (const k of ['x-tk', 'x-ten', 'x-quyen']) dau.delete(k);
  if (url.pathname.startsWith('/api/thuc-hanh/qt/')) {
    const nguoi = await nguoiQuanTri(req, env, url);
    if (!nguoi) return Response.json({ loi: 'Xin đăng nhập ở trang quản trị.' }, { status: 401 });
    dau.set('x-tk', nguoi.tk); dau.set('x-ten', encodeURIComponent(nguoi.ten)); dau.set('x-quyen', (nguoi.quyen || []).join(','));
  }
  return apiThucHanh(new Request(req, { headers: dau }), env);
}

// Bài thực hành Quý Nhơn đã bấm duyệt: bỏ nhãn "Chờ duyệt" và mở cho máy tìm kiếm (không cần dựng lại web)
async function trangBaiThucHanh(req, env, url, slug) {
  const trang = await env.ASSETS.fetch(req);
  if (!trang.ok || !env.THUC_HANH) return trang;
  let ds = [];
  try {
    const r = await apiThucHanh(new Request(`${url.origin}/api/thuc-hanh/duyet`), env);
    if (r.ok) ds = ((await r.json()).ds || []).filter(x => x.review_status === 'da_duyet');
  } catch (e) { return trang; }
  if (!ds.length) return trang;
  let rw = new HTMLRewriter();
  if (slug) {
    if (!ds.some(x => x.slug === slug)) return trang;
    rw = rw.on('meta[name="robots"]', new XoaThe()).on('.pe-duyet', new XoaThe());
  } else {
    for (const x of ds) rw = rw.on(`a.pe-bai-the[href="/thuc-hanh/bai-thuc-hanh/${x.slug}/"] em`, new XoaThe());
  }
  return rw.transform(trang);
}

class XoaThe { element(el) { el.remove(); } }
class DatHtml {
  constructor(gt) { this.gt = gt; }
  element(el) { el.setInnerContent(this.gt, { html: true }); }
}

async function trangPhap(req, env, url, ma, ban_nhap = null) {
  const khuon = await env.ASSETS.fetch(new Request(new URL('/thuc-hanh/phap/', url)));
  if (!khuon.ok) return khuon;
  let p = ban_nhap;
  if (!p && /^[A-Z]\d{2}$/.test(ma)) {
    try {
      const r = await phapLanh(env).fetch(new Request(`${url.origin}/api/phap-lanh/phap/${ma}`));
      if (r.ok) p = (await r.json()).phap;
    } catch (e) { p = null; }
  }
  if (!p) return new Response(khuon.body, { status: 404, headers: khuon.headers });
  const tieuDe = `${p.ten} · ${ma} · Pháp Lành · Đức Nghiêm Trí`;
  const moTa = (p.phu_de || p.gioi_thieu || '').replace(/\s+/g, ' ').slice(0, 180);
  const dauUrl = `${url.origin}/thuc-hanh/phap/${ma}/`;
  let ra = new HTMLRewriter();
  if (!ban_nhap) ra = ra.on('meta[name="robots"]', new XoaThe());
  const nhan = { nhap: 'Bản nháp', cho_duyet: 'Chờ duyệt', da_dang: 'Đã đăng', luu_tru: 'Lưu trữ' };
  ra = ra
    .on('title', new DatChu((ban_nhap ? '[Xem thử] ' : '') + tieuDe))
    .on('script[type="application/ld+json"]', new XoaThe())
    .on('meta[property="og:title"]', new DatThuocTinh(tieuDe))
    .on('meta[name="description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:url"]', new DatThuocTinh(dauUrl))
    .on('link[rel="canonical"]', new DatHref(dauUrl))
    .on('.vet li[aria-current]', new DatChu(p.ten))
    .on('[data-pl-phap]', new DatHtml((ban_nhap ? `<p class="pl-canh-bao">Bản xem thử, chỉ người quản trị thấy. Trạng thái: ${nhan[p.trang_thai] || ''}.</p>` : '') + veTrangPhap(p)));
  const ket_qua = ra.transform(khuon);
  const h = new Headers(ket_qua.headers);
  h.set('cache-control', ban_nhap ? 'no-store' : 'public, max-age=60');
  return new Response(ket_qua.body, { status: 200, headers: h });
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

function rutGon(t, n) {
  const s = t.replace(/\s+/g, ' ').trim();
  if (s.length <= n) return s;
  return s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…';
}

// Sơ đồ các bài Nhật ký cho Google: bài nằm trong Durable Object nên không có trong sitemap.xml tĩnh
async function sitemapNhatKy(env, url) {
  let ds = [];
  try {
    const r = await congDong(env).fetch(new Request(`${url.origin}/api/cong-dong/bai`));
    if (r.ok) ds = (await r.json()).bai || [];
  } catch (e) { ds = []; }
  const dong = ds.filter(b => b.tieu_de !== 'Trang Cộng đồng đã mở')
    .map(b => `  <url><loc>${url.origin}/cong-dong/bai?id=${parseInt(b.id, 10)}</loc>${/^\d{4}-\d{2}-\d{2}/.test(b.tao_luc || '') ? `<lastmod>${b.tao_luc.slice(0, 10)}</lastmod>` : ''}</url>`);
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${dong.join('\n')}\n</urlset>\n`,
    { headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, max-age=3600' } });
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
  const ten = bai.tieu_de.replace(/\s+/g, ' ');
  const tieuDe = ten.length > 48 ? ten : `${ten} · Thầy Nhơn`;  // Google chỉ hiện khoảng 60 ký tự
  const moTa = rutGon(bai.tom_tat || bai.noi_dung || '', 155);
  const dauUrl = `${url.origin}/cong-dong/bai?id=${id}`;
  let rw = new HTMLRewriter()
    .on('title', new DatChu(tieuDe))
    .on('meta[property="og:title"]', new DatThuocTinh(tieuDe))
    .on('meta[name="description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:description"]', new DatThuocTinh(moTa))
    .on('meta[property="og:url"]', new DatThuocTinh(dauUrl))
    .on('link[rel="canonical"]', new DatHref(dauUrl));
  const hinh = (bai.anh || []).map(a => (a.startsWith('/') ? url.origin + a : `${url.origin}/api/cong-dong/anh/${a}`));
  if (hinh.length) rw = rw.on('meta[property="og:image"]', new DatThuocTinh(hinh[0]));
  // Dữ liệu bài viết cho Google. "<" đổi thành mã để chữ trong bài không đóng được thẻ script.
  const ld = JSON.stringify({ '@context': 'https://schema.org', '@type': 'BlogPosting', headline: rutGon(ten, 110), description: moTa, inLanguage: 'vi', url: dauUrl, mainEntityOfPage: dauUrl,
    datePublished: bai.tao_luc || undefined, image: hinh.length ? hinh : undefined,
    author: { '@type': 'Person', '@id': `${url.origin}/#nguoi`, name: 'Nguyễn Quý Nhơn', url: `${url.origin}/ve-toi/` } }).replace(/</g, '\\u003c');
  rw = rw.on('head', { element(el) { el.append(`<script type="application/ld+json">${ld}</script>`, { html: true }); } });
  return rw.transform(trang);
}

async function apiTuongTac(req, env, url) {
  if (!env.TUONG_TAC) return Response.json({ loi: 'Chưa mở.' }, { status: 503 });
  if (req.method !== 'GET' && req.method !== 'POST') return new Response('', { status: 405 });
  const dau = new Headers({ 'content-type': 'application/json' });
  if (req.method === 'POST') {
    const nguon = req.headers.get('origin');
    if (nguon && new URL(nguon).host !== url.host) return Response.json({ loi: 'Yêu cầu không hợp lệ.' }, { status: 403 });
    const ip = req.headers.get('cf-connecting-ip') || '';
    if (ip) {
      const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('tuong-tac|' + ip + '|' + Math.floor(Date.now() / 3600000))));
      dau.set('x-ip-bam', [...h.slice(0, 12)].map(x => x.toString(16).padStart(2, '0')).join(''));
    }
  }
  const kho = env.TUONG_TAC.get(env.TUONG_TAC.idFromName('tuong-tac'));
  return kho.fetch(new Request(url.toString(), { method: req.method, headers: dau, body: req.method === 'POST' ? await req.text() : undefined }));
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    // Luôn dùng HTTPS (17/12/2026): GET chuyển sang https, gửi dữ liệu qua http thì từ chối (trừ máy thử localhost)
    if (url.protocol === 'http:' && !['localhost', '127.0.0.1'].includes(url.hostname)) {
      if (req.method === 'GET' || req.method === 'HEAD') { url.protocol = 'https:'; return Response.redirect(url.toString(), 301); }
      return new Response('Cần kết nối HTTPS.', { status: 403 });
    }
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
    if (url.pathname.startsWith('/api/phap-lanh/')) return apiPhapLanh(req, env, url);
    if (url.pathname.startsWith('/api/asana/')) return apiAsana(req, env, url);
    if (url.pathname.startsWith('/api/thuc-hanh/')) return apiThucHanhQT(req, env, url);
    // Trang xác thực thẻ (mã QR trên thẻ do Học viện cấp): worker/the.js
    const mxt = url.pathname.match(/^\/the\/xac-thuc\/([^/]*)\/?$/);
    if (mxt && (req.method === 'GET' || req.method === 'HEAD')) return apiThucHanh(new Request(`${url.origin}/api/thuc-hanh/the/xac-thuc/${mxt[1] || '-'}`, { headers: { 'cf-connecting-ip': req.headers.get('cf-connecting-ip') || '' } }), env);
    const mpe = url.pathname.match(/^\/thuc-hanh\/bai-thuc-hanh\/(?:([a-z0-9-]+)\/)?$/);
    if (mpe && req.method === 'GET') return trangBaiThucHanh(req, env, url, mpe[1]);
    if (url.pathname === '/api/tuong-tac') return apiTuongTac(req, env, url);
    // Thực hành dời từ /phap-lanh/ sang /thuc-hanh/ (Thầy duyệt 12/12/2026): trang pháp cũ chuyển 301
    const mcu = url.pathname.match(/^\/phap-lanh\/phap\/(.*)$/);
    if (mcu) return Response.redirect(`${url.origin}/thuc-hanh/phap/${mcu[1]}${url.search}`, 301);
    const mp = url.pathname.match(/^\/thuc-hanh\/phap\/([A-Za-z]\d{2})\/?$/);
    if (mp && req.method === 'GET') {
      if (!url.pathname.endsWith('/')) return Response.redirect(`${url.origin}${url.pathname}/`, 301);
      return trangPhap(req, env, url, mp[1].toUpperCase());
    }
    if (url.pathname === '/sitemap-nhat-ky.xml' && req.method === 'GET') return sitemapNhatKy(env, url);
    if (url.pathname === '/cong-dong/bai' && req.method === 'GET') return trangBai(req, env, url);
    return env.ASSETS.fetch(req);
  },
};
