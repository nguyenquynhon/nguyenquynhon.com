// Ảnh hiện ra khi chia sẻ link sự kiện (1200×630). Trong Zalo ảnh chỉ còn rộng chừng 290 điểm, nên chữ quan trọng phải từ 38px trở lên.
// Cảnh: canh-chia-se.jpg (tach_bia.py xuất ra). Chạy sau build.py, khi đang mở web thử:
//   NODE_PATH=$(npm root -g) node anh-goc/su-kien/chup_og.js http://localhost:8000 le-tot-nghiep-2027
// Tên ảnh ra = "og" trong tệp json; đổi bìa thì đổi tên này để Zalo, Facebook không giữ ảnh cũ.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const [web, ma] = process.argv.slice(2), e = JSON.parse(fs.readFileSync(path.join(__dirname, `../../noi-dung/su-kien/${ma}.json`), 'utf8'));
  const canh = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(__dirname, 'canh-chia-se.jpg')).toString('base64'), A = '/assets/img/su-kien/';
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(`${web}/su-kien/${ma}/`);
  await p.evaluate(({ e, canh, A }) => {
    document.body.innerHTML = `<style>
*{box-sizing:border-box}body{margin:0;overflow:hidden}
.o{position:fixed;inset:0;overflow:hidden;background:#F8EFD2;text-align:center;font-family:var(--sans)}
.c{position:absolute;inset:0;background:url(${canh}) 0 calc(100% - 66px)/1500px no-repeat;filter:saturate(1.22) contrast(1.05)}
.c1{-webkit-mask:linear-gradient(90deg,#000 34%,transparent 58%)}.c2{background-position-x:100%;-webkit-mask:linear-gradient(270deg,#000 34%,transparent 58%)}
.s{position:absolute;inset:0;background:radial-gradient(ellipse 46% 74% at 50% 36%,#FFFCEE 0 48%,#FFF6D8D9 66%,#FFE9A85C 84%,transparent)}
.t{position:absolute;left:-16px;top:-14px;width:250px}.t2{left:auto;right:-16px;transform:scaleX(-1);width:215px}
.g{position:absolute;left:50%;top:8px;transform:translateX(-50%);height:104px}
.m{position:absolute;left:0;right:0;top:104px;font:700 44px/1.2 "Dancing DNT";color:#073B28}
.m::before,.m::after{content:"";display:inline-block;vertical-align:middle;width:90px;height:3px;margin:0 20px;background:linear-gradient(90deg,transparent,#B9852F)}.m::after{transform:scaleX(-1)}
h1{position:absolute;left:0;right:0;top:150px;margin:0;padding:36px 0 26px;font:700 118px/1.12 "Playfair DNT";letter-spacing:-.025em;white-space:nowrap;text-transform:uppercase;background:linear-gradient(180deg,#C9812A 20%,#7A3A10 48%,#4A1E08 60%,#B06A22 84%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 1px #FFF3CF) drop-shadow(0 2px 0 #FFF3CF) drop-shadow(0 4px 8px #7A4A0C66)}
.mu{position:absolute;right:62px;top:100px;width:158px;transform:rotate(6deg);filter:drop-shadow(0 6px 6px #1B120866)}
.k{position:absolute;left:50%;top:329px;width:860px;transform:translateX(-50%);padding:18px 40px 20px;background:url(${A}co-xanh.webp) 0 0/100% 100%;font:italic 700 42px/1.24 var(--serif);color:#FFF8E2;text-wrap:balance}
.d{position:absolute;left:50%;top:474px;transform:translateX(-50%);padding:9px 40px 11px;border-radius:99px;white-space:nowrap;font:700 47px/1.2 var(--serif);color:#FFF6DC;background:linear-gradient(180deg,#C63A28,#9C1B17 55%,#7F1210);box-shadow:inset 0 2px 0 #FFD9A8,0 0 0 3px #F9E3A4,0 0 0 6px #C08A2D,0 12px 26px #4A170F80}
.n{position:absolute;left:0;right:0;bottom:0;height:68px;display:flex;align-items:center;justify-content:center;gap:14px;background:linear-gradient(#0F4630,#07291B);border-top:4px solid #D9AE55;color:#FFE9B0;font:700 38px/1 var(--sans);letter-spacing:.005em}
.n svg{width:38px;height:38px;fill:#F3CF7A}
</style><div class="o"><i class="c c1"></i><i class="c c2"></i><i class="s"></i><img class="t" src="/assets/img/giai-ma/tre.webp"><img class="t t2" src="/assets/img/giai-ma/tre.webp">
<img class="g" src="${A}logo-sktt.webp"><p class="m" style="margin:0">Trân trọng kính mời</p><h1>${e.ten}</h1><img class="mu" src="${A}mu.webp">
<p class="k" style="margin:0">${e.ten_phu.replace(' sức khỏe', '<br>sức khỏe')}</p>
<p class="d" style="margin:0">${e.ngay_chu.replace(', ', ' ')} · ${e.gio_chu.split(' ')[0]}</p>
<p class="n" style="margin:0"><svg viewBox="0 0 24 24"><path d="M12 22S4.500 14.800 4.500 9.400a7.500 7.500 0 0 1 15 0C19.500 14.800 12 22 12 22zm0-9.600a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/></svg>${e.noi}, ${e.noi_phu.split(', ').pop()}</p></div>`;
  }, { e, canh, A });
  await p.evaluate(() => Promise.all(['700 40px "Dancing DNT"', '700 40px "Playfair DNT"', '700 40px "Be Vietnam Pro"'].map((f) => document.fonts.load(f, 'LỄ TỐT ệ')))); await p.waitForTimeout(1200);
  await p.screenshot({ path: path.join(__dirname, `../../site/assets/img/og/${e.og}.jpg`), type: 'jpeg', quality: 90 });
  await b.close();
})();
