// Ảnh chia sẻ link của trang Chín động tác: chụp phần bìa. Chạy: cd site && python3 -m http.server 8000, rồi node anh-goc/chin-dong-tac/og.js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('http://127.0.0.1:8000/suc-khoe-tu-than/chin-dong-tac-buoi-sang/');
  await p.addStyleTag({ content: 'body>*:not(main){display:none!important}.vet,.noi{display:none!important}.cdt-bia{padding-top:0!important}.cdt-bia picture img{height:630px!important;aspect-ratio:auto!important;object-position:100% 0!important}.cdt-bia__chu{top:0!important;left:1%!important;right:49%!important}.cdt-bia__9{font-size:190px!important}.cdt-bia__ten{font-size:72px!important}.cdt-bia__ten em{font-size:39px!important}.cdt-bia li{font-size:20px!important}.cdt-bia__nhan{font-size:32px!important}.cdt-bia__chu>p:last-child{display:none}' });
  await p.waitForTimeout(600);
  await p.locator('.cdt-bia').screenshot({ path: __dirname + '/../../site/assets/img/og/chin-dong-tac-don-nang.jpg', type: 'jpeg', quality: 86 });
  await b.close();
})();
