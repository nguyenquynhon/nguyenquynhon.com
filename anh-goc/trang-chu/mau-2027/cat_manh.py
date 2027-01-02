import cv2,numpy as np,sys
import lam_net as sr
im=cv2.imread('mau.png')
def o(n,x0,y0,x1,y1,a=im):
    k=a[y0:y1,x0:x1];r=sr.sr(k);print('lech',np.abs(cv2.resize(r,(k.shape[1],k.shape[0]),interpolation=cv2.INTER_AREA).astype(int)-k).mean());cv2.imwrite(f'x_{n}.png',r);print(n,r.shape,r.mean(),flush=True)
o('triet-ly',22,862,148,990);
o('nen-tang',362,864,474,988);o('cham-soc',695,870,812,992);o('suc-khoe',24,1018,150,1142);o('dao-tao',364,1024,480,1140);o('nhat-ky',698,1016,826,1142)
o('yoga',24,585,206,784);o('co-truyen',512,583,752,785);o('vat',0,402,345,582)
n=cv2.imread('nen1.png');o('nen-trai',0,0,128,384,n);o('nen-phai',896,170,1024,554,n)
