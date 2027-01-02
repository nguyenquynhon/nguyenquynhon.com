// KHUNG ẢNH CHUNG cho mọi bài đăng (Thầy Nhơn giao 02/01/2027): cảnh thật phía sau, tấm giấy ngà viền vàng kép
// góc lõm, logo đặt trên đỉnh khung, tiêu đề bằng phông theo loại nội dung, ảnh trong khung vàng, lời dặn ở dải dưới.
// Từ trưa 02/01/2027 ảnh bài đăng dùng BỘ 7 KHUNG của Thầy (tao.js); tấm giấy ngà ở đây chỉ còn cho ảnh chia sẻ link (anh-goc/og/tao.js) và ảnh bìa trang.
const fs = require('fs'), path = require('path');
const GOC = path.join(__dirname, '../..');
const css = fs.readFileSync(GOC + '/site/assets/style.css', 'utf8');
const PHONG = [...css.matchAll(/@font-face\{[^}]*\}/g)].map(m => m[0]).filter(s => /"(Co|Hoai|Trang|Viet|Phat) DNT"/.test(s)).join('\n')
  + `@font-face{font-family:Phudu;font-weight:900;src:url(data:font/ttf;base64,${fs.readFileSync(__dirname + '/phong/Phudu-900.ttf').toString('base64')})}`;
// loại nội dung: [phông, nét, màu chữ tiêu đề, hệ số cỡ chữ]
const LOAI = {
  bai: ['"Hoai DNT"', 700, '#6A2F1B', 1], giaima: ['"Co DNT"', 800, '#14503B', .95], chieusinh: ['Phudu', 900, '#A3271B', 1.06],
  triet: ['"Trang DNT"', 800, '#7A4E0C', .84], nen: ['"Viet DNT"', 700, '#14503B', 1], phat: ['"Phat DNT"', 700, '#14503B', 1.04],
};
// logo theo chủ đề: Sức khỏe tự thân · Học viện Sức khỏe Tỉnh thức Việt · ấn triện cho mọi chỗ khác
const LOGO = {
  tt: ['img/app/logo-sktt-dia.webp', 'Thầy Nhơn · Sức khỏe tự thân', 1],
  hv: ['logo-sktt-dia-192.webp', 'Học viện Sức khỏe Tỉnh thức Việt', 1],
  an: ['an-tam-tai-480.webp', 'Thầy Nhơn – Yoga & Y học cổ truyền', 0],
};
// đường viền góc lõm
const lom = (x, y, w, h, r) => `M${x + r} ${y}H${x + w - r}A${r} ${r} 0 0 0 ${x + w} ${y + r}V${y + h - r}A${r} ${r} 0 0 0 ${x + w - r} ${y + h}H${x + r}A${r} ${r} 0 0 0 ${x} ${y + h - r}V${y + r}A${r} ${r} 0 0 0 ${x + r} ${y}Z`;
const nut = (x, y) => `<g transform="translate(${x} ${y})"><circle r="11" fill="#7d1c12" stroke="url(#v)" stroke-width="4"/><circle r="3.5" fill="#f6dc98"/></g>`;
const DEFS = `<defs><linearGradient id="v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8d6420"/><stop offset=".22" stop-color="#f0d48c"/><stop offset=".42" stop-color="#a97a2a"/><stop offset=".62" stop-color="#f7e3a8"/><stop offset=".8" stop-color="#9a6d22"/><stop offset="1" stop-color="#e2bf6c"/></linearGradient>
<radialGradient id="g" cx=".5" cy=".3" r=".9"><stop offset="0" stop-color="#fdf8ea"/><stop offset=".7" stop-color="#f6ead0"/><stop offset="1" stop-color="#e9d5ab"/></radialGradient>
<filter id="do" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".012 .5" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .32 0 0 0 0 .14 0 0 0 .55 -.2"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>`;
const giay = (x, y, w, h) => `<path d="${lom(x, y, w, h, 46)}" fill="url(#g)"/><path d="${lom(x, y, w, h, 46)}" filter="url(#do)" opacity=".34"/>
<path d="${lom(x + 9, y + 9, w - 18, h - 18, 46)}" fill="none" stroke="url(#v)" stroke-width="7"/><path d="${lom(x + 21, y + 21, w - 42, h - 42, 46)}" fill="none" stroke="#b08236" stroke-width="2"/>
${nut(x + 20, y + 20)}${nut(x + w - 20, y + 20)}${nut(x + 20, y + h - 20)}${nut(x + w - 20, y + h - 20)}`;
let _k = 0;
// ảnh trong khung vàng góc lõm; vi = vị trí lấy khung ảnh (object-position)
const anh = (src, x, y, w, h, vi = '50% 40%', fit = 'cover') => { const c = 'c' + (++_k); return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;filter:drop-shadow(0 12px 18px rgba(60,35,5,.42))"><svg width="${w}" height="${h}" style="position:absolute;inset:0"><clipPath id="${c}"><path d="${lom(0, 0, w, h, 34)}"/></clipPath></svg>
<div style="position:absolute;inset:0;clip-path:url(#${c});background:radial-gradient(circle at 50% 45%,#1d5738,#082014)"><img src="/assets/${src}" style="width:100%;height:100%;object-fit:${fit};object-position:${vi}"></div>
<svg width="${w}" height="${h}" style="position:absolute;inset:0;overflow:visible"><path d="${lom(0, 0, w, h, 34)}" fill="none" stroke="url(#v)" stroke-width="7"/><path d="${lom(12, 12, w - 24, h - 24, 34)}" fill="none" stroke="#f7e3a8" stroke-opacity=".75" stroke-width="2"/></svg></div>`; };
const logo = (l, x, y, d) => { const [s, t, tron] = LOGO[l]; return `<div style="position:absolute;left:${x - d / 2}px;top:${y - d / 2}px;width:${d}px;height:${d}px;filter:drop-shadow(0 8px 10px rgba(40,20,0,.45));${tron ? 'border-radius:50%;padding:6px;background:linear-gradient(135deg,#8d6420,#f7e3a8,#a97a2a,#f0d48c)' : ''}"><img src="/assets/${s}" style="width:100%;height:100%;${tron ? 'border-radius:50%;background:#fbf4e2' : ''}"></div>`; };
const nen = (src, toi) => `<img src="/assets/${src}" style="position:absolute;inset:-30px;width:calc(100% + 60px);height:calc(100% + 60px);object-fit:cover;filter:blur(2px) saturate(.95)"><div style="position:absolute;inset:0;background:${toi}"></div>`;
const trang = (w, h, ruot, loai) => { const [f, n, m, k] = LOAI[loai]; return `<!doctype html><meta charset=utf-8><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap"><style>${PHONG}
*{box-sizing:border-box;margin:0}body{position:relative;overflow:hidden;width:${w}px;height:${h}px;font-family:'Be Vietnam Pro',sans-serif;color:#2b2a20;background:#0b2415}
.ten{display:flex;align-items:center;justify-content:center;gap:16px;font-weight:600;color:#14503b;letter-spacing:.01em;white-space:nowrap}.ten:before,.ten:after{content:"";width:54px;height:2px;background:linear-gradient(90deg,transparent,#b08236)}.ten:after{transform:scaleX(-1)}
h1{font-family:${f},serif;font-weight:${n};color:${m};line-height:1.1;text-align:center;white-space:nowrap;font-size:calc(var(--c)*${k});font-variant-numeric:lining-nums}
.phu{font-family:"Hoai DNT",serif;font-style:italic;color:#4d3a22;text-align:center;line-height:1.25;text-wrap:balance;font-variant-numeric:lining-nums}
.dai{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;background:linear-gradient(#8e2418,#6f170e);color:#fdf0cf;font-weight:600;line-height:1.3;text-wrap:balance;clip-path:polygon(18px 0,calc(100% - 18px) 0,100% 50%,calc(100% - 18px) 100%,18px 100%,0 50%);padding:0 40px}
.buoc{position:absolute;display:grid}.b{position:relative;display:flex;align-items:center}.b .v{position:relative;flex:none;border-radius:50%;background:radial-gradient(circle at 40% 30%,#fffdf6,#f3e3bd);border:4px solid #b98a3a;box-shadow:0 0 0 3px #fbf3df,0 0 0 5px #d9b870,0 6px 12px rgba(70,40,0,.25);display:grid;place-items:center}.b .v img{position:absolute;border-radius:50%;object-fit:cover}
.b i{position:absolute;left:-10px;top:-6px;width:42px;height:42px;border-radius:9px;background:linear-gradient(#a8301f,#7d1c12);border:2px solid #e9c776;color:#fff3d2;font:700 25px/37px "Hoai DNT",serif;text-align:center;font-variant-numeric:lining-nums}
.b b{display:block;color:#14503b;font-weight:700;line-height:1.2;text-wrap:balance}.b small{display:block;color:#3d3828;line-height:1.3;text-wrap:balance}
.nh,[data-o],.buoc{z-index:2}.nh{display:inline-block;padding:7px 26px 8px;border:2px solid #b08236;border-radius:40px;color:#7a4e0c;font-weight:600}</style>
<svg width=0 height=0 style="position:absolute">${DEFS}</svg>${ruot}`; };
const svgGiay = (W, H, ...a) => `<svg width="${W}" height="${H}" style="position:absolute;inset:0;filter:drop-shadow(0 16px 30px rgba(0,0,0,.6))">${giay(...a)}</svg>`;
// mở trang, báo lỗi thiếu ảnh, tràn chữ, rồi chụp
async function chup(p, html, w, h, tep, chatLuong = 90) {
  await p.setViewportSize({ width: w, height: h });
  await p.goto('http://127.0.0.1:8000/404.html'); await p.setContent(html, { waitUntil: 'networkidle' });
  const loi = await p.evaluate(async () => { await document.fonts.ready;
    document.querySelectorAll('[data-o] :is(h1,.phu)').forEach(e => { const o = e.closest('[data-o]'), r = document.createRange(); r.selectNodeContents(e); let c = parseFloat(getComputedStyle(e).fontSize); while (c > 24 && r.getBoundingClientRect().width > o.getBoundingClientRect().width - 8) e.style.fontSize = --c + 'px'; });
    const r = [...document.images].filter(i => !i.naturalWidth).map(i => 'thiếu ' + i.src);
    document.querySelectorAll('.buoc').forEach(g => { const m = g.getBoundingClientRect().bottom + 2; g.querySelectorAll('.b').forEach(b => { const e = b.lastElementChild.getBoundingClientRect().bottom; if (e > m || b.scrollHeight > b.clientHeight + 3) r.push('bước tràn: ' + b.textContent.trim().slice(0, 24) + ` ${b.scrollHeight}>${b.clientHeight}`); }); });
    document.querySelectorAll('[data-o]').forEach(e => { if (e.scrollHeight > e.clientHeight + 3 || e.scrollWidth > e.clientWidth + 3) r.push('tràn: ' + e.textContent.trim().slice(0, 30) + ` ${e.scrollHeight}>${e.clientHeight}`); }); return r; });
  if (loi.length) console.log(path.basename(tep), 'LỖI', loi);
  fs.mkdirSync(path.dirname(tep), { recursive: true });
  await p.screenshot({ path: tep, type: 'jpeg', quality: chatLuong });
}
// LOGO CHÌM chống sao chép: một logo lớn mờ nằm vắt qua ảnh và phần nội dung, cùng hàng chữ tên web chéo mờ khắp tấm giấy
const CHIM = { tt: 'img/app/logo-sktt-hinh.webp', hv: 'img/su-kien/logo-sktt-hinh.webp', an: 'an-tam-tai-nho-192.png' };
const chim = (l, x, y, w, h, cx, cy, d) => `<img src="/assets/${CHIM[l]}" style="position:absolute;left:${cx - d / 2}px;top:${cy - d / 2}px;width:${d}px;height:${d}px;object-fit:contain;opacity:${l === 'an' ? .12 : .17};filter:saturate(.8) drop-shadow(0 0 5px #fff)">
<svg width="${w}" height="${h}" style="position:absolute;left:${x}px;top:${y}px"><defs><pattern id="ch" width="430" height="150" patternUnits="userSpaceOnUse" patternTransform="rotate(-24)"><text x="8" y="52" font-family="Be Vietnam Pro" font-size="24" font-weight="600" fill="#fff" fill-opacity=".2" stroke="#3c2405" stroke-opacity=".13" stroke-width="1">Thầy Nhơn · nguyenquynhon.com</text><text x="-207" y="127" font-family="Be Vietnam Pro" font-size="24" font-weight="600" fill="#fff" fill-opacity=".2" stroke="#3c2405" stroke-opacity=".13" stroke-width="1">Thầy Nhơn · nguyenquynhon.com</text><text x="223" y="127" font-family="Be Vietnam Pro" font-size="24" font-weight="600" fill="#fff" fill-opacity=".2" stroke="#3c2405" stroke-opacity=".13" stroke-width="1">Thầy Nhơn · nguyenquynhon.com</text></pattern></defs><rect width="100%" height="100%" fill="url(#ch)"/></svg>`;
// chỉ hàng chữ tên web mờ (bộ khung của Thầy đã có ấn triện và hình chìm)
const chuMo = (x, y, w, h) => chim('an', x, y, w, h, 0, 0, 0).replace(/<img[^>]*>/, '');
module.exports = { chuMo, chim, LOAI, LOGO, anh, logo, nen, trang, svgGiay, chup };
