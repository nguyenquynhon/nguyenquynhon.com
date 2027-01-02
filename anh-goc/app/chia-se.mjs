// Ảnh hiện khi gửi link app (1200×630), chụp màn hình thật của app: NODE_PATH=$(npm root -g) node anh-goc/app/chia-se.mjs
// Đổi tên app hay logo thì sửa ở đây, và đổi TÊN TỆP (Zalo giữ ảnh cũ theo tên), rồi sửa og:image trong app-thu/app.html.
import { chay } from '../../kiem-thu/thuc-hanh/may-chu-gia.mjs'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright'), { sv } = await chay(8096), G = 'http://localhost:8096', b = await chromium.launch();
const p = await (await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, isMobile: true, serviceWorkers: 'block' })).newPage(), man = [];
await p.goto(G + '/app/'); await p.waitForTimeout(500); man.push(await p.screenshot());
await p.goto(G + '/app/#hom-nay'); await p.reload(); await p.waitForTimeout(400); await p.click('.chao__nut .nut'); await p.waitForTimeout(300);
for (const [k, v] of Object.entries({ ten: 'Người Mẫu', dn: '0912000001', diaChi: '12 Nguyễn Trãi', d: '5', m: '9', y: '1972', mk: 'matkhau99' })) await p.fill(`[name=${k}]`, v);
await p.selectOption('[name=tinh]', 'Quảng Ngãi'); await p.check('[value=cong-dong]'); await p.check('[name=dongy]'); await p.click('form .nut'); await p.waitForTimeout(1200); await p.click('[data-catma]'); await p.waitForTimeout(400);
await p.evaluate(() => { location.hash = 'tap'; }); await p.waitForTimeout(900); man.push(await p.screenshot());
const o = await (await b.newContext({ viewport: { width: 1200, height: 630 } })).newPage(), d = (x) => `data:image/png;base64,${x.toString('base64')}`;
await o.goto(G + '/app/'); await o.setContent(`<link rel="stylesheet" href="${G}/assets/font/tieu-de.css"><style>*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;position:relative;background:radial-gradient(circle at 24% 42%,#1d5c43,#0b3324 72%);font-family:"Garamond DNT",Georgia,serif}
.dt{position:absolute;width:290px;border:9px solid #06150f;border-radius:38px;overflow:hidden;box-shadow:0 22px 50px #0009}.dt img{display:block;width:100%}</style>
<div style="position:absolute;left:60px;top:58px;width:500px;text-align:center"><img src="${G}/assets/img/app/logo-sktt-dia.webp" width="200" height="200"><h1 style="font-size:92px;line-height:1.12;font-weight:700;color:#F8DC8E;margin-top:16px">Đồng Hành<br>Sức Khỏe</h1><p style="font-size:36px;font-weight:600;color:#FFF6DC;margin-top:16px">Mỗi ngày một chút, <br>tự chăm thân tâm</p></div>
<div class="dt" style="left:880px;top:62px"><img src="${d(man[1])}"></div><div class="dt" style="left:588px;top:26px"><img src="${d(man[0])}"></div>`, { waitUntil: 'networkidle' });
await o.evaluate(() => document.fonts.ready); await o.screenshot({ path: new URL('../../site/assets/img/app/dong-hanh-suc-khoe.jpg', import.meta.url).pathname, type: 'jpeg', quality: 86 });
await b.close(); sv.close();
