// Tự sinh từ app-thu/sw.js. Giữ app chạy được khi mất mạng; chỉ lo các trang trong /app/.
const KHO = 'app-tinh-thuc-__V__', TEP = __TEP__;
self.addEventListener('install', (e) => e.waitUntil(caches.open(KHO).then((c) => c.addAll(TEP.map((u) => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', (e) => e.waitUntil(caches.keys().then((ds) => Promise.all(ds.filter((k) => k.startsWith('app-tinh-thuc-') && k !== KHO).map((k) => caches.delete(k)))).then(() => self.clients.claim()).then(() => self.clients.matchAll({ type: 'window' })).then((ds) => ds.forEach((c) => c.postMessage({ moi: '__V__' })))));
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/app/nhac/')) return;
  // Trang app: có mạng thì lấy bản mới, chậm quá 4 giây hoặc mất mạng thì dùng bản đã giữ
  if (e.request.mode === 'navigate') {
    if (u.pathname !== '/app/' && u.pathname !== '/app') return;
    const giu = () => caches.match('/app/', { cacheName: KHO });
    e.respondWith(Promise.race([fetch(e.request), new Promise((_, loi) => setTimeout(loi, 4000))]).then((r) => (r.ok ? r : giu().then((g) => g || r))).catch(() => giu().then((g) => g || fetch(e.request))));
    return;
  }
  // Hình lớn (năm trụ cột, cảnh theo buổi): xem tới đâu giữ tới đó. Mất mạng mà chưa có thì dùng bản nhỏ đã giữ sẵn
  const m = /^\/assets\/img\/app\/(bia|tru|buoi|canh)\/([\w-]*\d)\.webp$/.exec(u.pathname);
  if (m) {
    const nho = `/assets/img/app/tru/${m[1] === 'tru' ? m[2] : 'hoi-tho-2'}-nho.webp`;
    e.respondWith(caches.open('app-bia').then((c) => c.match(u.pathname).then((g) => g || fetch(e.request).then((r) => { if (r.ok) c.put(u.pathname, r.clone()); return r; }).catch(() => caches.match(nho).then((n) => n || Response.error())))));
    return;
  }
  e.respondWith(caches.match(e.request, { cacheName: KHO }).then((g) => g || fetch(e.request)));
});
