// Ảnh hiện ra khi chia sẻ link sự kiện (1200×630): chụp chính trang bìa, bỏ đầu trang, nút và đồng hồ.
// Chạy sau build.py, khi đang mở web thử: NODE_PATH=$(npm root -g) node anh-goc/su-kien/chup_og.js http://localhost:8000 le-tot-nghiep-2027 le-tot-nghiep-2027-2   (tham số cuối = "og" trong tệp json)
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [web, ma, ten = ma] = process.argv.slice(2), b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(`${web}/su-kien/${ma}/`);
  await p.addStyleTag({ content: `header,.skb__nut,.skb__dem,.skb__muc,.skb__luu,.skn-tt,.noi,.nut-noi{display:none!important}
.skn1{--u:5.5px!important;padding-top:0!important;height:630px!important;min-height:0!important;position:fixed!important;inset:0;z-index:9999}.skn1 .skn-nen{top:0!important}.skb{justify-content:center!important;gap:12px!important;padding-bottom:62px!important}` });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  await p.screenshot({ path: path.join(__dirname, `../../site/assets/img/og/${ten}.jpg`), type: 'jpeg', quality: 86 });
  await b.close();
})();
