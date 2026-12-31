// Ảnh tin lớn trong khung tin nổi trang chủ (1200×630): chụp bìa trang sự kiện, chừa chỗ cho dấu tiếng Việt trên tiêu đề.
// Chạy khi đang mở web thử: node anh-goc/tin-noi/chup_bia_su_kien.js http://127.0.0.1:8000 le-tot-nghiep-2027, rồi chạy cat.py
const { chromium } = require('playwright');
(async () => {
  const [web, ma] = process.argv.slice(2), b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(`${web}/su-kien/${ma}/`, { waitUntil: 'domcontentloaded' });
  await p.addStyleTag({ content: `header,.skb__nut,.skb__dem,.skb__muc,.skb__luu,.skn-tt,.noi,.nut-noi{display:none!important}
.skn1{--u:6.4px!important;padding-top:0!important;height:630px!important;min-height:0!important;position:fixed!important;inset:0;z-index:9999}.skn1 .skn-nen{top:0!important}.skb{justify-content:center!important;gap:10px!important;padding-bottom:20px!important}
.skn .skb h1{padding-top:.4em!important;margin-top:-.4em!important}` });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  await p.screenshot({ path: `${__dirname}/${ma}.jpg`, type: 'jpeg', quality: 92 });
  await b.close();
})();
