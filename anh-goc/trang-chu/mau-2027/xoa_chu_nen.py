import cv2,numpy as np
im=cv2.imread('mau.png'); H=im[:590].copy(); h,w=H.shape[:2]
g=cv2.cvtColor(H,cv2.COLOR_BGR2GRAY).astype(int)
loc=cv2.medianBlur(H,51); d=(cv2.cvtColor(loc,cv2.COLOR_BGR2GRAY).astype(int)-g)
m=np.zeros((h,w),np.uint8)
def chu(x0,y0,x1,y1,t=14,n=9):
    z=(np.abs(d[y0:y1,x0:x1])>t).astype(np.uint8)*255
    m[y0:y1,x0:x1]|=cv2.dilate(z,np.ones((n,n)))
chu(430,112,640,190);chu(640,112,775,190,30);chu(430,185,960,365,18,13);chu(470,362,960,445,12)
def o(x0,y0,x1,y1): m[y0:y1,x0:x1]=255
o(70,0,495,104); o(845,15,1000,70); o(424,455,996,556)
# người và đồ đặt phía trước
cv2.fillPoly(m,[np.array([(172,175),(190,120),(238,105),(290,120),(312,190),(300,250),(345,285),(385,350),(398,470),(350,520),(352,590),(0,590),(0,400),(40,400),(72,430),(70,380),(95,300),(160,262),(195,250)])],255)
m[560:]=255
# điền bằng nội suy mượt nhiều tầng
def dien(a,m):
    a=a.astype(np.float32);W=(m==0).astype(np.float32)
    P=[(a*W[...,None],W)]
    while min(P[-1][1].shape)>2:
        c,v=P[-1];P.append((cv2.pyrDown(c),cv2.pyrDown(v)))
    f=P[-1][0]/np.maximum(P[-1][1],1e-3)[...,None]
    for c,v in reversed(P[:-1]):
        u=cv2.resize(f,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC)
        k=np.clip(v,0,1)[...,None]; f=np.where(k>1e-3,c/np.maximum(k,1e-3),0)*k+u*(1-k)
    return f
f=dien(H,m)
# vùng lớn: lấy màu sương theo từng hàng
T=np.median(f[:,430:640],axis=1);T=cv2.GaussianBlur(T.reshape(-1,1,3),(1,61),0)
f0=f.copy()
# làm mờ vùng người
n=np.repeat(T,w,axis=1)
big=np.zeros_like(m);big[:, :]=0
cv2.fillPoly(big,[np.array([(172,175),(190,120),(238,105),(290,120),(312,190),(300,250),(345,285),(398,350),(410,590),(0,590),(0,400),(70,380),(95,300)])],255);big[455:556,424:996]=255
big[0:106,66:500]=255;big[560:]=255;big[12:74,840:1004]=255
big=cv2.dilate(big,np.ones((15,15)))
k=cv2.GaussianBlur(big,(0,0),11)[...,None]/255.
f=f*(1-k)+n*k
cv2.imwrite('nen1.png',np.clip(f,0,255).astype(np.uint8));cv2.imwrite('m.png',m)
