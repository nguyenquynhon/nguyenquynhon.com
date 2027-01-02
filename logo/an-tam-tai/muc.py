"""Làm dấu như ấn đóng bằng son thật: mép hơi mòn, lấm tấm chỗ son mỏng."""
import numpy as np,sys
from PIL import Image,ImageFilter
def nhieu(n,s,rng):
    return np.asarray(Image.fromarray(rng.normal(0,1,(n//s+2,n//s+2)).astype('f4')).resize((n,n),Image.BICUBIC))
def lam(vao,ra,mon=1.0,dom=1.0,seed=3):
    im=Image.open(vao).convert('RGBA');n=im.width;rng=np.random.default_rng(seed)
    a=np.asarray(im).astype('f4')/255
    mau=lambda ch:np.asarray(Image.fromarray((ch*255).astype('u1')).filter(ImageFilter.GaussianBlur(n/330)))/255.
    al=mau(a[...,3]); sang=mau(a[...,2]*a[...,3])           # chữ ngà có kênh lam cao
    k=n/2000
    nz=(.55*nhieu(n,int(14*k) or 1,rng)+.45*nhieu(n,int(44*k) or 1,rng))*.075*mon
    so=lambda v:np.clip((v+nz*(v>.02)*(v<.98)-.5)*7+.5,0,1)
    A=so(al); W=so(sang)
    den=nhieu(n,int(7*k) or 1,rng)*.6+nhieu(n,int(60*k),rng)*.75
    lo=np.clip((den-2.05/dom**.5)*3,0,1)*.85                     # đốm son mỏng
    dam=1+np.clip(nhieu(n,int(90*k),rng),-2,2)*.035
    son=np.array([176,30,23])/255; nga=np.array([255,246,230])/255
    rgb=son*dam[...,None]*(1-W[...,None])+nga*W[...,None]
    A=A*(1-lo*(1-W))
    Image.fromarray((np.clip(np.dstack([rgb,A]),0,1)*255).astype('u1')).save(ra)
if __name__=='__main__': lam(sys.argv[1],sys.argv[2])
