const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1528 } });
await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
await p.screenshot({ path: process.argv[3], type: process.argv[3].endsWith('jpg') ? 'jpeg' : 'png', quality: process.argv[3].endsWith('jpg') ? 92 : undefined }); await b.close(); })();
