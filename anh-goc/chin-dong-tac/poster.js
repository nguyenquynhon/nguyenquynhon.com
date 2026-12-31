// Hình đứng cho bài Nhật ký (và đăng mạng xã hội): cd site && python3 -m http.server 8000, rồi node anh-goc/chin-dong-tac/poster.js
// Lấy đúng tên, số lần, hình từ trang bài nên bài đổi thì chạy lại là khớp.
const { chromium } = require('playwright'), { execFileSync } = require('child_process');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 675 }, deviceScaleFactor: 2.5 });
  await p.goto('http://127.0.0.1:8000/suc-khoe-tu-than/chin-dong-tac-buoi-sang/');
  await p.evaluate(() => {
    const o = [...document.querySelectorAll('.cdt [role=tab]')].slice(0, 9).map((n, i) => `<div class=o><i>${i + 1}</i>${n.querySelector('img').outerHTML.replace('loading="lazy"', '')}<b>${n.querySelector('b').innerHTML}</b><small>${n.querySelector('small').innerHTML}</small></div>`).join('');
    document.body.innerHTML = `<div class=pt><div class=pdau><h1><s>9</s><span>động tác<em>dưỡng sinh buổi sáng</em></span></h1><p>15–20 phút · Làm tại nhà</p></div><div class=pl9>${o}</div><p class=c>Làm chậm, nhẹ, vừa sức mình · nguyenquynhon.com</p></div>`;
  });
  await p.addStyleTag({ content: `body{margin:0;padding:0}.pt{position:fixed;inset:0;z-index:9;display:flex;flex-direction:column;background:#0C2A18}
.pdau{height:186px;flex:none;background:linear-gradient(transparent 84%,#0C2A18),url(/assets/img/chin-dong-tac/bia-sang.webp) 100% 0/auto 206px;padding:16px 0 0 14px;box-sizing:border-box}
.pdau h1{display:flex;align-items:center;gap:6px;margin:0;color:#14502B;font:700 34px/1.1 var(--serif);text-shadow:0 0 8px #fff,0 0 3px #fff}.pdau s{text-decoration:none;font:italic 700 104px/.95 var(--serif);color:#B4730F}.pdau em{display:block;width:max-content;margin-top:6px;padding:3px 10px 5px;border-radius:9px 16px 7px 15px;background:#14502B;color:#FFF6DC;font-size:19px;text-shadow:none}
.pdau p{margin:8px 0 0 14px;width:max-content;padding:5px 14px;border-radius:20px;background:#0E3320;color:#FFF6DC;font:600 16px/1.3 var(--sans)}
.pl9{flex:1;display:grid!important;grid-template-rows:repeat(3,minmax(0,1fr));grid-template-columns:repeat(3,1fr);gap:7px;padding:0 10px;min-height:0}.o{position:relative;display:flex;flex-direction:column;align-items:center;min-height:0;border-radius:12px;overflow:hidden;background:#FFF3D3;border:1.5px solid #E3C47F;text-align:center}
.o img{flex:1;min-height:0;width:100%;height:0;object-fit:contain;object-position:50% 100%}.o img[src$=svg]{object-fit:contain}.o b{font:700 15px/1.2 var(--serif);color:#8E1B14;padding-top:3px;white-space:nowrap}.o b br{display:none}.o small{font:600 14px/1.3 var(--sans);color:#2B2016;padding-bottom:4px}.o i{position:absolute;left:5px;top:5px;width:26px;height:26px;border-radius:50%;background:#8E1B14;color:#FFE9B5;font:italic 700 16px/26px var(--serif)}
.c{margin:0;padding:8px 0 10px;text-align:center;color:#F9E4A8;font:600 15.5px/1.3 var(--sans)}` });
  await p.waitForTimeout(700);
  await p.screenshot({ path: '/tmp/poster-cdt.png' });
  await b.close();
  execFileSync('python3', ['-c', `from PIL import Image
i=Image.open('/tmp/poster-cdt.png').convert('RGB').resize((1080,1350),Image.LANCZOS)
i.save('${__dirname}/../../site/assets/img/cong-dong/chin-dong-tac-buoi-sang.webp',quality=88,method=6)
i.save('${__dirname}/../../site/assets/img/cong-dong/xa-hoi/chin-dong-tac-buoi-sang.jpg',quality=90)`]);
})();
