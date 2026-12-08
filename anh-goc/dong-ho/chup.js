// Chụp hinh-chia-se.html thành ảnh 1080×1350 (cần Playwright). Ghi ra site/assets/img/dong-ho-sinh-hoc-tang-phu-1080.png
const {chromium} = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  await p.goto('file://' + path.join(__dirname, 'hinh-chia-se.html'), {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await (await p.$('#khung')).screenshot({path: path.join(__dirname, '../../site/assets/img/dong-ho-sinh-hoc-tang-phu-1080.png')});
  await b.close();
})();
