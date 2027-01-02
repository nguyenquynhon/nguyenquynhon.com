"""Logo web từ 02/01/2027: ấn triện son đỏ "Ấn Tam Tài" NGUYỄN · QUÝ · NHƠN (Thầy Nhơn chọn mẫu 3).
Chạy từ thư mục gốc kho: python3 logo/an-tam-tai/tao_logo.py   (cần pillow, numpy, node + playwright)
ve.py = nét chữ (ba mẫu đã trình; web chỉ dùng viet), muc.py = vết son. Ấn có nền đỏ riêng nên dùng chung cho nền tối và nền ngà.
- an-tam-tai-nho-{96,192}: không khung, nét to, cho chỗ dưới 80px · an-tam-tai-{240,480}: đủ khung góc gấp, cho chỗ lớn."""
import os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import ve, muc
from PIL import Image
SON, NGA, A = '#B01E17', '#FFF6E6', 'site/assets/'
def svg(ruot, hop):
    n, d, _ = ve.viet()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{hop}">{ruot}<g fill="none" stroke="{NGA}" stroke-linecap="round" stroke-linejoin="round">'
            + ''.join(f'<path d="{p}" stroke-width="{w}"/>' for p, w in n) + '</g></svg>')
def khung(a, k): b = 1000 - a; return f'M{a+k} {a}H{b-k}V{a+k}H{b}V{b-k}H{b-k}V{b}H{a+k}V{b-k}H{a}V{a+k}H{a+k}Z'
NHO = svg(f'<rect x="40" y="40" width="920" height="920" rx="56" fill="{SON}"/>', '40 40 920 920')
LON = svg(f'<rect x="26" y="26" width="948" height="948" rx="26" fill="{SON}"/><path d="{khung(74, 26)}" fill="none" stroke="{NGA}" stroke-width="12"/>', '26 26 948 948')
DAY = svg(f'<rect width="1000" height="1000" fill="{SON}"/>', '0 0 1000 1000')   # đỏ tràn mép, cho biểu tượng điện thoại
def chup(s, z):
    f = tempfile.mktemp('.png')
    subprocess.run(['node', '-e', '''const{chromium}=require('playwright');(async()=>{const[s,f,z]=process.argv.slice(1);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+z,height:+z}});await p.setContent('<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+s);await p.screenshot({path:f,omitBackground:true});await b.close()})()''', s, f, str(z)], check=True)
    return f
def luu(f, ten, z): Image.open(f).resize((z, z), Image.LANCZOS).save(A + ten, optimize=True)
n = chup(NHO, 1536)
for z in (96, 192): luu(n, f'an-tam-tai-nho-{z}.png', z)
luu(n, 'favicon.png', 96)
l = chup(LON, 1920); son = tempfile.mktemp('.png'); muc.lam(l, son, dom=.6)
for z in (240, 480): Image.open(son).resize((z, z), Image.LANCZOS).save(A + f'an-tam-tai-{z}.webp', quality=88, method=6)
d = chup(DAY, 1440); luu(d, 'apple-touch-icon.png', 180); luu(d, 'icon-512.png', 512)
# ảnh hiện ra khi gửi link trang không có ảnh riêng
og = tempfile.mktemp('.png')
subprocess.run(['node', '-e', '''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const[s,f]=process.argv.slice(1);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
const F=t=>'data:font/woff2;base64,'+fs.readFileSync('site/assets/font/eb-garamond-'+t+'.woff2').toString('base64');
await p.setContent(`<style>@font-face{font-family:G;font-weight:400 800;src:url(${F('latin')})}@font-face{font-family:G;font-weight:400 800;src:url(${F('vietnamese')});unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9}
body{margin:0;width:1200px;height:630px;background:#F7F0DF;color:#17392A;font-family:G;display:flex;align-items:center;justify-content:center;gap:64px}img{width:440px}h1{font-size:84px;line-height:1.1;margin:0;font-weight:700}p{font-size:42px;line-height:1.35;margin:26px 0 0;padding-top:26px;border-top:3px solid #C79A3B;font-weight:600}</style><img src="data:image/png;base64,${fs.readFileSync(s).toString('base64')}"><div><h1>Thầy Nhơn<br>Yoga &amp; YHCT</h1><p>Hiểu mình · Biết chăm sóc<br>Sống tỉnh thức</p></div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:f});await b.close()})()''', son, og], check=True)
Image.open(og).convert('RGB').save(A + 'img/og-yoga-yhct.jpg', quality=88, optimize=True, progressive=True)
