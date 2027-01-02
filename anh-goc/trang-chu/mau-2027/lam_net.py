import ncnn,cv2,numpy as np,sys,time
net=ncnn.Net();net.opt.num_threads=4;net.opt.use_fp16_packed=False;net.opt.use_fp16_storage=False;net.opt.use_fp16_arithmetic=False;net.opt.use_bf16_storage=False;net.opt.use_winograd_convolution=False;net.opt.use_sgemm_convolution=False;net.load_param('m/models/realesrgan-x4plus.param');net.load_model('m/models/realesrgan-x4plus.bin')
def sr(a,T=72,p=12):
    h,w=a.shape[:2];o=np.zeros((h*4,w*4,3),np.float32);b=cv2.copyMakeBorder(a,p,p+T,p,p+T,cv2.BORDER_REFLECT_101) if min(h,w)>p+T else cv2.copyMakeBorder(a,p,p+T,p,p+T,cv2.BORDER_REPLICATE)
    for y in range(0,h,T):
        for x in range(0,w,T):
            t=b[y:y+T+2*p,x:x+T+2*p][...,::-1].astype(np.float32).transpose(2,0,1)/255
            x0=np.ascontiguousarray(t)
            for lan in range(4):
                m=ncnn.Mat(x0).clone();e=net.create_extractor();e.input('data',m);_,q=e.extract('output');r=np.array(q).transpose(1,2,0)[...,::-1]
                d=np.abs(cv2.resize(r,(T+2*p,T+2*p),interpolation=cv2.INTER_AREA)-t.transpose(1,2,0)[...,::-1]).mean()*255
                if d<9: break
                print('lam lai',lan,d,flush=True)
            r=r[p*4:(p+T)*4,p*4:(p+T)*4];hh,ww=min(T*4,h*4-y*4),min(T*4,w*4-x*4);o[y*4:y*4+hh,x*4:x*4+ww]=r[:hh,:ww]
    return np.clip(o*255,0,255).astype(np.uint8)
if __name__=='__main__':
    t=time.time();a=cv2.imread('mau.png')[860:996,20:150];cv2.imwrite('thu.png',sr(a));print(time.time()-t)
