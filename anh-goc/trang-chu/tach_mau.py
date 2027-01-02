# Ghép hình trang chủ từ hình mẫu Thầy gửi 02/01/2027 (đã làm nét) và ảnh thật của Thầy.
import cv2,numpy as np
from PIL import Image
R='/home/user/nguyenquynhon.com/'; D=R+'site/assets/img/trang-chu/'
mau=cv2.imread('/tmp/sr/mau.png')
X=lambda n:cv2.imread(f'/tmp/sr/x_{n}.png')
def luu(a,f,q=84):
    Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB)).save(D+f+'.webp',quality=q,method=6)
# 1. sáu cửa: nền giấy của thẻ -> trong suốt dần ở mép
for n,f in (('triet-ly','cua-triet-ly'),('nen-tang','cua-nen-tang'),('cham-soc','cua-cham-soc'),('suc-khoe','cua-tu-than'),('dao-tao','cua-dao-tao'),('nhat-ky','cua-nhat-ky')):
    a=X(n).astype(np.float32);h,w=a.shape[:2]
    nen=np.median(np.concatenate([a[:10].reshape(-1,3),a[-10:].reshape(-1,3),a[:,:10].reshape(-1,3),a[:,-10:].reshape(-1,3)]),0)
    d=np.abs(a-nen).max(2); al=np.clip((d-(20 if n in('cham-soc','suc-khoe','dao-tao') else 15))/30,0,1)
    q,lb,st,_=cv2.connectedComponentsWithStats((al>.05).astype(np.uint8));al=al*np.isin(lb,[i for i in range(1,q) if st[i,4]>2500])
    al=cv2.GaussianBlur(al.astype(np.float32),(0,0),1.2)
    # trong lòng hình thì đặc: lấp lỗ
    m=(al>.35).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    ff=m.copy();cv2.floodFill(ff:=np.pad(ff,1),None,(0,0),2); trong=(ff[1:-1,1:-1]!=2).astype(np.float32)
    trong=cv2.GaussianBlur(cv2.erode(trong,np.ones((9,9))),(0,0),4)
    al=np.maximum(al,trong)
    yy,xx=np.mgrid[0:h,0:w];me=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy])/10.;al*=np.clip(me,0,1)
    # bỏ màu nền khỏi viền bán trong
    c=np.clip((a-nen*(1-al[...,None]))/np.maximum(al[...,None],.15),0,255)
    o=np.dstack([c,al*255]).astype(np.uint8)
    s=max(h,w);k=np.zeros((s,s,4),np.uint8);k[(s-h)//2:(s-h)//2+h,(s-w)//2:(s-w)//2+w]=o
    luu(cv2.resize(k,(400,400),interpolation=cv2.INTER_AREA),f,86)
# 2. hai trụ cột
luu(cv2.resize(X('yoga')[40:-40,36:],(720,745),interpolation=cv2.INTER_AREA),'tru-yoga')
c=X('co-truyen');h,w=c.shape[:2];g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)
# xóa chữ Hán giả và chữ tiêu đề in sẵn trong tranh
nen=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8));m=((nen.astype(int)-g)>14).astype(np.uint8)
S=lambda x:(int((x[0]-512)*4),int((x[1]-583)*4),int((x[2]-512)*4),int((x[3]-583)*4))
vung=np.zeros((h,w),np.uint8)
for b in ((512,583,612,672),(512,660,562,738),(695,583,752,712),(678,664,704,724)):
    x0,y0,x1,y1=S(b);vung[max(0,y0):y1,max(0,x0):x1]=1
m=cv2.dilate(m*vung,np.ones((13,13),np.uint8))
np.save('/tmp/sr/m.npy',m)
c=cv2.inpaint(c,m,9,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(c,(0,0),9);mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),5)[...,None];c=(c*(1-mm)+bl*mm).astype(np.uint8)
luu(cv2.resize(c[40:-40,40:],(860,680),interpolation=cv2.INTER_AREA),'tru-yhct')
# 3. cảnh núi: phóng 2 lần, hai cụm lá dán bản nét
n=cv2.imread('/tmp/sr/nen1.png')
f=np.zeros(n.shape[:2],np.float32);f[225:590,480:900]=1;f[105:225,490:690]=1;f[350:590,470:940]=1;f=cv2.GaussianBlur(f,(0,0),12)[...,None];n=(n*(1-f)+cv2.GaussianBlur(n,(0,0),22)*f).astype(np.uint8)

w=n.astype(np.float32);tr=w.copy();tr[:,930:]=cv2.GaussianBlur(w[:,900:940].mean(1,keepdims=True),(0,0),12);al=np.clip((np.arange(1024)-952)/46.,0,1)[None,:,None];al=al*np.clip((np.arange(590)-240)/60.,0,1)[:,None,None]+(1-np.clip((np.arange(590)-240)/60.,0,1)[:,None,None]);n=(w*al+tr*(1-al)).astype(np.uint8)
b=cv2.resize(n,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(np.float32)
def dan(t,x0,y0,x1,y1,ben):
    t=cv2.resize(t,((x1-x0)*2,(y1-y0)*2),interpolation=cv2.INTER_AREA).astype(np.float32);h,w=t.shape[:2];yy,xx=np.mgrid[0:h,0:w]
    a=np.clip((w-1-xx if ben=='trai' else xx-118)/(24. if ben=='trai' else 90.),0,1)*np.clip((h-1-yy)/24.,0,1)*(np.clip(yy/24.,0,1) if y0 else 1)
    v=b[y0*2:y1*2,x0*2:x1*2];v[:]=v*(1-a[...,None])+t*a[...,None]
dan(X('nen-trai'),0,0,128,384,'trai');dan(X('nen-phai'),896,170,1024,554,'phai')
b=b.clip(0,255).astype(np.uint8);luu(b,'nui-som',80)
dt=b[0:1180,0:1000]; luu(cv2.resize(dt[:920],None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA),'nui-som-dt',80)
# 4. sen, ấm, vị thuốc: tách khỏi người phía sau
v=X('vat');sm=cv2.resize(v,(690,360),interpolation=cv2.INTER_AREA);gm=np.full((360,690),cv2.GC_PR_BGD,np.uint8)
P=lambda p:np.array([((x)*2,(y-402)*2) for x,y in p],np.int32)
cv2.fillPoly(gm,[P([(0,415),(40,425),(82,440),(85,482),(150,478),(155,515),(215,508),(245,525),(262,515),(300,545),(322,568),(300,576),(0,576)])],cv2.GC_PR_FGD)
cv2.fillPoly(gm,[P([(8,440),(75,440),(70,475),(10,478)])],cv2.GC_FGD);cv2.fillPoly(gm,[P([(20,495),(60,478),(95,490),(125,520),(110,560),(20,562)])],cv2.GC_FGD)
cv2.fillPoly(gm,[P([(150,522),(200,520),(235,548),(285,560),(225,570),(150,558)])],cv2.GC_FGD)
cv2.fillPoly(gm,[P([(95,402),(345,402),(345,560),(325,540),(290,530),(262,505),(240,515),(215,500),(160,505),(152,470),(95,470)])],cv2.GC_BGD)
cv2.fillPoly(gm,[P([(0,402),(100,402),(100,432),(70,434),(62,426),(22,426),(16,434),(12,420),(0,408)])],cv2.GC_BGD)
cv2.fillPoly(gm,[P([(0,414),(8,414),(14,440),(0,440)])],cv2.GC_PR_FGD)
cv2.grabCut(sm,gm,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK)
k=((gm==1)|(gm==3)).astype(np.uint8);q,lb,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(lb,[i for i in range(1,q) if st[i,4]>500]).astype(np.float32)
k=cv2.resize(k,(v.shape[1],v.shape[0]),interpolation=cv2.INTER_CUBIC);k=np.clip((cv2.GaussianBlur(k,(0,0),3)-.45)/.35,0,1)
h,w=k.shape;yy=np.arange(h)[:,None];k=k*np.clip((h-30-yy)/70.,0,1)
o=np.dstack([v,k*255]).astype(np.uint8);o=cv2.resize(o,(1000,int(h*1000/w)),interpolation=cv2.INTER_AREA);luu(o,'sen-thuoc');print('vat',o.shape)
# 5. ảnh thật của Thầy (không chỉnh mặt): bỏ mảnh lá dư ở góc dưới phải, viền mềm
p=np.array(Image.open(R+'anh-goc/trang-chu/chan-dung-tach-nen.png').convert('RGBA'))[...,[2,1,0,3]]
p[915:,470:,3]=0 if False else p[915:,470:,3]
p=p[11:935,9:648].copy();a=p[...,3].astype(np.float32);a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.8);p[...,3]=a.astype(np.uint8);luu(p,'thay-nhon-nui-som',88);print('thay',p.shape)
# 6. núi chân trang: xóa chữ in sẵn
t=mau[1400:1536].copy();g=cv2.cvtColor(t,cv2.COLOR_BGR2GRAY);m=np.zeros(g.shape,np.uint8);m[48:102,250:775]=1
m=cv2.dilate(((cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((19,19),np.uint8)).astype(int)-g)>10).astype(np.uint8)*m,np.ones((7,7),np.uint8))
t=cv2.inpaint(t,m,5,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(t,(0,0),6);f=np.zeros(g.shape,np.float32);f[44:106,245:780]=1;f=cv2.GaussianBlur(f,(0,0),6)[...,None];t=(t*(1-f)+bl*f).astype(np.uint8)
luu(cv2.resize(t,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC),'nui-chan-trang',78)
# 7. vườn An Bình: ảnh thật, phần không có người
a=cv2.imread(R+'site/assets/img/su-kien/an-binh-san.webp');luu(cv2.resize(a[380:800,0:560],(720,540),interpolation=cv2.INTER_CUBIC),'an-binh',82)
