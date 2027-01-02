// Ảnh chia sẻ trang chủ 1200×630: chụp bìa trang chủ (chạy máy chủ thử ở cổng 8000 trước) → site/assets/img/og-nui-som.jpg
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.route('**/api/**', (r) => r.abort());
  await p.goto('http://127.0.0.1:8000/');
  await p.addStyleTag({ content: '.dau,.tin-noi{display:none!important}.tm .tm__bia{height:630px!important;margin:0!important}.tm .tm__canh{-webkit-mask:none!important;mask:none!important}.tm .tm__di small{display:none}.tm .tm__hieu b{font-size:34px!important}.tm .tm__hieu small{font-size:20px!important}.tm .tm__hieu img{width:62px!important;height:62px!important}.tm .tm__bia{grid-template-columns:minmax(0,38fr) minmax(0,62fr)!important}.tm .tm__loi{width:100%!important;max-width:640px}.tm .tm__ba li{font-size:21px}' });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: 'site/assets/img/og-nui-som.jpg', type: 'jpeg', quality: 88 });
  await b.close();
})();
