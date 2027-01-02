# nét chữ cọ -> SVG
import cv2,numpy as np,potrace
im=cv2.imread('/tmp/sr/mau.png')
K=6
def _net(x0,y0,x1,y1,kenh,xoa=()):
    a=im[y0:y1,x0:x1].astype(np.float32)
    f=a.min(2) if kenh=='toi' else (a[...,2]-a[...,0])   # tối | vàng
    f=cv2.resize(f,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4);f=cv2.GaussianBlur(f,(0,0),K*.28)
    b=(f<150) if kenh=='toi' else (f>62)
    for (p,q,r,s) in xoa: b[(q-y0)*K:(s-y0)*K,(p-x0)*K:(r-x0)*K]=0
    pl=potrace.Bitmap(~b).trace(turdsize=60 if kenh=='toi' else 40,alphamax=1.15,opttolerance=.6)
    F=lambda p:f'{p.x/K:.1f} {p.y/K:.1f}'
    d=''
    for c in pl:
        d+='M'+F(c.start_point)
        for g in c.segments: d+=('L'+F(g.c)+'L'+F(g.end_point)) if g.is_corner else ('C'+F(g.c1)+' '+F(g.c2)+' '+F(g.end_point))
        d+='Z'
    return d

import json
x0,y0,x1,y1=430,184,960,344
a=im[y0:y1,x0:x1].astype(np.float32).min(2)
f=cv2.GaussianBlur(cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4),(0,0),K*.28)
b=(f<150).astype(np.uint8)
n,lb,st,ce=cv2.connectedComponentsWithStats(b,connectivity=8)
G={'khoe':[], 'gach':[], 'an':[], 'thuc':[]}
for i in range(1,n):
    x,y,w,h,A=st[i]; x,y,w,h=[v/K for v in (x,y,w,h)]
    if A<300: continue
    cx,cy=x+w/2+x0,y+h/2+y0
    g='?'
    if (cx>895 and cy>262) or (w>100 and h<20): continue
    if h<12 and w>20 and cy<250 and 690<cx<750: g='gach'
    elif cy>262 or (cy>255 and w>30): g='thuc'
    elif cx<725: g='khoe'
    else: g='an'
    G[g].append(i); print(g,round(x+x0),round(y+y0),round(w),round(h),A)
def ve(m):
    pl=potrace.Bitmap(~m).trace(turdsize=60,alphamax=1.15,opttolerance=.6)
    ys,xs=np.where(m); X,Y=xs.min()/K,ys.min()/K
    F=lambda p:f'{p.x/K-X:.1f} {p.y/K-Y:.1f}'
    d=''
    for c in pl:
        d+='M'+F(c.start_point)
        for g in c.segments: d+=('L'+F(g.c)+'L'+F(g.end_point)) if g.is_corner else ('C'+F(g.c1)+' '+F(g.c2)+' '+F(g.end_point))
        d+='Z'
    return [round(X+x0,1),round(Y+y0,1),round(xs.max()/K-X+.5,1),round(ys.max()/K-Y+.5,1),d]
out={g:ve(np.isin(lb,v)) for g,v in G.items() if v}
v=(656,324,888,360); aa=im[v[1]:v[3],v[0]:v[2]].astype(np.float32)
f=cv2.GaussianBlur(cv2.resize(aa[...,2]-aa[...,0],None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4),(0,0),K*.28)
x0,y0=v[:2]; out['vet']=ve(f>62)
json.dump(out,open('/tmp/sr/net.json','w'))
h='<body style="background:#f7f4ef;margin:20px">'+''.join(f'<svg viewBox="0 0 {w} {hh}" width="{w*2}" style="outline:1px dotted #ccc"><path fill="{"#B08B4A" if n=="vet" else "#24452F"}" fill-rule="evenodd" d="{d}"/></svg><br>' for n,(x,y,w,hh,d) in out.items())
open('/tmp/sr/net.html','w').write(h)
