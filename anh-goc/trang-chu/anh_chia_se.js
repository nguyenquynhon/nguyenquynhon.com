// Ảnh hiện ra khi gửi link trang chủ và các trang chưa có ảnh riêng (1200×630), theo bảng màu Tĩnh Mộc 2027.
// cd site && python3 -m http.server 8000, rồi: NODE_PATH=$(npm root -g) node anh-goc/trang-chu/anh_chia_se.js
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('http://127.0.0.1:8000/404.html');
  await p.setContent(`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500&display=swap"><link rel="stylesheet" href="/assets/style.css"><style>body{margin:0;width:1200px;height:630px;overflow:hidden;background:#F7F4EF;color:#38463F;font-family:"Be Vietnam Pro"}
.a{position:absolute;right:56px;top:49px;width:532px;border-radius:50%;box-shadow:0 0 0 1.5px #DED5C8}.c{position:absolute;left:72px;top:0;height:630px;display:flex;flex-direction:column;justify-content:center}
.c img{width:118px}.c b{font:600 76px/1.15 var(--tn-lora);margin-top:26px}.c span{font-size:35px;line-height:1.4;color:#6B523D;font-weight:500;margin-top:6px}.c i{font:italic 400 28px/1.4 var(--tn-lora);margin-top:30px;padding-top:26px;border-top:1.5px solid #AD9279}</style>
<img class="a" src="/assets/img/trang-chu/thay-nhon-tinh-moc-1174.webp"><div class="c"><img src="/assets/an-tam-tai-480.webp"><b>Thầy Nhơn</b><span>Yoga &amp; Y học cổ truyền</span><i>Hiểu mình · Biết chăm sóc · Sống tỉnh thức</i></div>`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(__dirname, '../../site/assets/img/og-tinh-moc.jpg'), type: 'jpeg', quality: 90 }); await b.close(); })();
