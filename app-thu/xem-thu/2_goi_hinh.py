import base64,pathlib,json,re,shutil
O=pathlib.Path('/tmp/xemthu'); N=pathlib.Path('/tmp/xemthu-gon'); shutil.rmtree(N,ignore_errors=True); N.mkdir()
L={'.svg':'image/svg+xml','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg'}
b=lambda f:base64.b64encode(f.read_bytes()).decode()
m={str(f.relative_to(O)):[L[f.suffix],b(f)] for f in sorted((O/'assets').rglob('*')) if f.suffix in L}
(N/'anh.js').write_text('''/* Hình của bản xem thử, gói chung một tệp; đổi đường dẫn assets/… sang hình trong gói */
(()=>{const K='''+json.dumps(m)+''',B={};for(const[k,[t,d]]of Object.entries(K))B[k]=URL.createObjectURL(new Blob([Uint8Array.from(atob(d),c=>c.charCodeAt(0))],{type:t}));
const doi=s=>String(s).replace(/assets\\/[\\w./-]+/g,x=>B[x]||x),va=(P,k)=>{const d=Object.getOwnPropertyDescriptor(P,k);Object.defineProperty(P,k,{...d,set(v){d.set.call(this,doi(v))}})};va(Element.prototype,'innerHTML');va(HTMLImageElement.prototype,'src');
window.BAI='''+(O/'bai.json').read_text()+'''})();
''')
css=re.sub(r'url\((assets/font/[\w.-]+)\)',lambda x:f'url(data:font/woff2;base64,{b(O/x[1])})',(O/'app.css').read_text()); (N/'app.css').write_text(css)
shutil.copy(O/'app.js',N/'app.js')
h=(O/'index.html').read_text().replace("return goc('bai.json')","return Promise.resolve(new Response(JSON.stringify(window.BAI)))").replace('<script>/* Chỉ','<script src="anh.js"></script>\n<script>/* Chỉ')
(N/'index.html').write_text(h)
for f in N.iterdir(): print(f.name,f.stat().st_size//1024)
