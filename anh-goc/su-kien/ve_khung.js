// Khung hoa văn trang sự kiện (Thầy giao 31/12/2026: trang trọng, có chiều sâu như thiệp mời). Tự vẽ: hoa sen góc, mây cuộn, hồi văn.
// node anh-goc/su-kien/ve_khung.js → site/assets/img/su-kien/khung-thiep.webp, khung-tranh.webp (chín mảnh, góc 240/720). Cần playwright, python3 + pillow.
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), R = __dirname + '/../../site/assets/img/su-kien/';
const defs = `<defs>
<linearGradient id="v" x1="0" y1="0" x2="60" y2="60" spreadMethod="repeat" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F6DC95"/><stop offset=".5" stop-color="#B9852F"/><stop offset="1" stop-color="#F6DC95"/></linearGradient>
<radialGradient id="c" cx="50%" cy="85%" r="95%"><stop offset="0" stop-color="#FFF0BE"/><stop offset=".55" stop-color="#DDB054"/><stop offset="1" stop-color="#94651C"/></radialGradient>
<linearGradient id="go" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E1A10"/><stop offset="1" stop-color="#4E1A10"/></linearGradient>
<filter id="n" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="1.6" stdDeviation="1.3" flood-color="#3A1E06" flood-opacity=".55"/></filter></defs>`;
const canh = (g, d, r) => `<path transform="rotate(${g})" d="M0 0C${-r} ${-d * .35} ${-r * .8} ${-d * .75} 0 ${-d}C${r * .8} ${-d * .75} ${r} ${-d * .35} 0 0Z" fill="url(#c)" stroke="#7A4E14" stroke-width=".9"/><path transform="rotate(${g})" d="M0 ${-d * .2}V${-d * .78}" stroke="#7A4E14" stroke-width=".6" opacity=".6"/>`;
// sen nở theo đường chéo, hai dải mây cuộn chạy dọc hai cạnh
const sen = (x, y, k) => `<g transform="translate(${x} ${y}) rotate(135) scale(${k})">${[[-88, 36, 9], [88, 36, 9], [-62, 43, 11], [62, 43, 11]].map((a) => canh(...a)).join('')}${[[-34, 47, 12], [34, 47, 12], [0, 50, 13]].map((a) => canh(...a)).join('')}<path d="M-13 0A13 13 0 0 1 13 0Z" fill="url(#c)" stroke="#7A4E14"/><g fill="#7A4E14"><circle cx="-6" cy="-4" r="1.3"/><circle cy="-7" r="1.3"/><circle cx="6" cy="-4" r="1.3"/></g></g>`;
const may = (w) => `<g fill="none" stroke="url(#v)" stroke-width="${w}" stroke-linecap="round"><path d="M62 30C74 46 96 46 98 32C99 22 86 19 84 28C83 33 89 35 91 31"/><path d="M78 41C90 54 110 50 115 35"/><path d="M58 40C62 52 74 58 82 54"/></g>`;
const goc = (o) => [0, 1, 2, 3].map((i) => `<g transform="rotate(${i * 90} 180 180)">${o}</g>`).join('');
const canhBen = (o) => goc(o);
const hv = (y, h) => [0, 1, 2, 3, 4, 5].map((i) => `<path transform="translate(${120 + i * 20} ${y})" d="M1 ${h}V0H16V${h * .72}H7V${h * .36}H11"/>`).join('');
const thiep = `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360">${defs}<g filter="url(#n)">
<rect x="5" y="5" width="350" height="350" rx="10" fill="none" stroke="url(#v)" stroke-width="4"/>
<rect x="11.5" y="11.5" width="337" height="337" rx="7" fill="none" stroke="#8E2B22" stroke-width="1.4"/>
${goc(`<path d="M100 30H260" stroke="url(#v)" stroke-width="1.6"/><g fill="none" stroke="#A9752A" stroke-width="1.7">${hv(16.5, 9)}</g>${may(2.6)}<g transform="matrix(0 1 1 0 0 0)">${may(2.6)}</g>${sen(17, 17, .92)}`)}</g></svg>`;
const tranh = `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360">${defs}
<path fill-rule="evenodd" d="M2 2H358V358H2ZM56 56V304H304V56Z" fill="url(#go)"/>
${goc(`<path d="M2 2H358L304 56H56Z" fill="#fff" opacity="0"/>`)}
<path d="M2 2H358L304 56H56Z" fill="#fff" opacity=".10"/><path d="M2 2V358L56 304V56Z" fill="#fff" opacity=".05"/><path d="M2 358H358L304 304H56Z" fill="#000" opacity=".22"/><path d="M358 2V358L304 304V56Z" fill="#000" opacity=".12"/>
<g filter="url(#n)"><rect x="5" y="5" width="350" height="350" fill="none" stroke="url(#v)" stroke-width="7"/><rect x="53" y="53" width="254" height="254" fill="none" stroke="url(#v)" stroke-width="6"/><rect x="46" y="46" width="268" height="268" fill="none" stroke="url(#v)" stroke-width="1.4"/>
${goc(`<g fill="none" stroke="url(#v)" stroke-width="2.4">${hv(20, 15)}</g><g transform="translate(-4 -6)">${may(3)}</g><g transform="matrix(0 1 1 0 0 0) translate(-4 -6)">${may(3)}</g>${sen(16, 16, 1.02)}`)}</g></svg>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 360, height: 360 }, deviceScaleFactor: 2 });
  for (const [t, s] of [['khung-thiep', thiep], ['khung-tranh', tranh]]) {
    await p.setContent(`<style>*{margin:0}svg{display:block}</style>${s}`);
    await p.screenshot({ path: `/tmp/${t}.png`, omitBackground: true });
    execFileSync('python3', ['-I', '-c', 'import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2],quality=88,method=6)', `/tmp/${t}.png`, `${R}${t}.webp`]);
  }
  await p.setViewportSize({ width: 900, height: 700 });
  await p.setContent(`<body style="background:#dfe8d2;margin:20px"><div style="display:flex;gap:20px"><div style="width:350px;height:560px;background:#FBF5E4;position:relative"><i style="position:absolute;inset:0;border:92px solid transparent;border-image:url(data:image/png;base64,${require('fs').readFileSync('/tmp/khung-thiep.png').toString('base64')}) 240 / 92px round"></i></div><div style="width:440px;height:340px;background:#799;position:relative"><i style="position:absolute;inset:0;border:92px solid transparent;border-image:url(data:image/png;base64,${require('fs').readFileSync('/tmp/khung-tranh.png').toString('base64')}) 240 / 92px round"></i></div></div>`);
  await p.screenshot({ path: '/tmp/v/kh.png' }); await b.close();
})();
