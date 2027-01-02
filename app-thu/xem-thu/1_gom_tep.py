import re,json,shutil,pathlib
S=pathlib.Path('site'); O=pathlib.Path('/tmp/xemthu'); shutil.rmtree(O,ignore_errors=True); O.mkdir()
js=(S/'app/app.js').read_text(); css=(S/'app/app.css').read_text(); h=(S/'app/index.html').read_text()
ds=json.load(open('/tmp/bai.json'))['bai']; ds=sorted(ds,key=lambda x:x['tao_luc'],reverse=True)[:8]
bai=[{k:x.get(k) for k in('id','tieu_de','tom_tat','ngay','tao_luc')}|{'anh':(x.get('anh') or [])[:1]} for x in ds]
T=js+css+h+json.dumps(bai)
tep=set(re.findall(r'/assets/[\w./-]+\.(?:svg|webp|png|jpg|woff2)',T))
tep|={f'/assets/img/hinh/{x}.svg' for x in re.findall(r"\bH\('([\w-]+)'\)",js)}
for i in range(1,40):
    if (S/f'assets/img/app/bia/{i}.webp').exists(): tep.add(f'/assets/img/app/bia/{i}.webp')
thieu=[t for t in tep if not (S/t[1:]).exists()]; print('thiếu',thieu)
for t in tep-set(thieu):
    d=O/t[1:]; d.parent.mkdir(parents=True,exist_ok=True); shutil.copy(S/t[1:],d)
R=lambda s:s.replace('/assets/','assets/')
js=R(js); css=R(css); js=re.sub(r"  if \('serviceWorker' in navigator\)[^\n]*\n",'',js)
(O/'app.js').write_text(js); (O/'app.css').write_text(css); (O/'bai.json').write_text(R(json.dumps({'bai':bai},ensure_ascii=False)))
h=re.sub(r'<link rel="manifest"[^>]*>\n|<meta property="og[^>]*>\n|<link rel="(?:apple-touch-)?icon"[^>]*>\n|<meta name="robots"[^>]*>\n','',h)
h=re.sub(r'/app/app\.(css|js)\?v=\w+',r'app.\1',h); h=re.sub(r'<title>.*?</title>','<title>Sức khỏe Tỉnh thức Việt, bản xem thử</title>\n<meta name="claude:search" content="Bản xem thử ứng dụng chăm sóc sức khỏe tiếng Việt với năm khu: Hôm nay, Khám phá, Thực hành, Nhật ký, Của tôi. Người xem đặt tên gọi, tập bài có hẹn giờ, ghi cảm nhận. Nền giấy ngà, nút xanh đậm, chữ Lora.">',h)
shim='''<script>/* Chỉ có ở bản xem thử: link trang web mở nguyenquynhon.com; phần cần máy chủ thì báo rõ */
const goc=window.fetch.bind(window);window.fetch=(u,o)=>{u=String(u);if(u==='/api/cong-dong/bai')return goc('bai.json');if(u.startsWith('/api/'))return Promise.resolve(new Response(JSON.stringify({loi:'Bản xem thử chưa nối máy chủ. Phần này dùng được khi đưa lên web.'}),{status:503,headers:{'content-type':'application/json'}}));return goc(u,o)};
new MutationObserver(()=>document.querySelectorAll('a[href^="/"]').forEach(a=>{a.href='https://nguyenquynhon.com'+a.getAttribute('href');a.target='_blank';a.rel='noopener'})).observe(document.documentElement,{childList:true,subtree:true});</script>
'''
h=h.replace('<script src="app.js"',shim+'<script src="app.js"'); (O/'index.html').write_text(h)
f=[x for x in O.rglob('*') if x.is_file()]; print(len(f),sum(x.stat().st_size for x in f)//1024,'KB'); print(re.findall(r'["\'`(]/(?:app|assets)/[^"\'`)]*',js+css+h)[:10])
json.dump([{'as':str(x.relative_to(O)),'path':str(x)} for x in sorted(f)],open('/tmp/ds.json','w'))
