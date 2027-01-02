"""Vẽ ba ấn triện Nguyễn Quý Nhơn. Chữ tự vẽ bằng nét, đối chiếu tự dạng từng chữ.
Mỗi chữ là danh sách đường; một bề dày nét chung cho cả ấn, đúng lối khắc ấn xưa."""
import math, json
def L(*p): return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)
def R(*p, r=26):
    """đường gấp khúc, góc bo r"""
    o=f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(1,len(p)-1):
        a,b,c=p[i-1],p[i],p[i+1]
        d1=math.dist(a,b);d2=math.dist(b,c);k=min(r,d1/2,d2/2)
        s=(b[0]+(a[0]-b[0])*k/d1,b[1]+(a[1]-b[1])*k/d1);e=(b[0]+(c[0]-b[0])*k/d2,b[1]+(c[1]-b[1])*k/d2)
        o+=f' L{s[0]:.1f} {s[1]:.1f} Q{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f}'
    return o+f' L{p[-1][0]:.1f} {p[-1][1]:.1f}'
def C(x,y,r): return f'M{x-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0Z'

# ---------- 1. PALI, chữ Brahmi: ṅu yeṃ / ku vī / ñoṃ, trong vành bánh xe Pháp tám nhịp ----------
def cung(x,y,r): return f'M{x-2*r} {y} a{r} {r} 0 0 0 {2*r} 0 a{r} {r} 0 0 0 {2*r} 0'
def pali():
    n=[];dot=[]
    a,b=384,612
    n+=[R((a+76,206),(a-78,206),(a-78,350),(a+76,350),(a+76,392),r=8)]                       # ṅu
    n+=[L((b-6,206),(b-6,352)),L((b-6,206),(b-88,206)),cung(b-6,308,47)]                       # ye
    dot+=[(b+84,236)]                                                                         # ṃ
    a,b=350,640
    n+=[L((a,440),(a,594)),L((a-98,514),(a+98,514)),L((a,594),(a+92,594))]                     # ku
    n+=[C(b-30,552,44),R((b-30,508),(b-30,478),(b+88,478),(b+88,432),r=4),L((b+28,478),(b+28,432))]  # vī
    c=488
    n+=[L((c,664),(c,836)),L((c,664),(c-80,664)),L((c-80,726),(c,726)),L((c,696),(c+84,696)),
        R((c,758),(c+84,758),(c+84,826),r=46)]                                                # ño
    dot+=[(c+142,690)]
    return n,dot,37

# ---------- 2. HÁN: 阮 (cột phải) · 貴 仁 (cột trái), đọc từ phải sang ----------
def han():
    n=[]
    # 阮 = 阜 + 元
    x,x2=548,668
    n+=[R((x2-8,158),(x,158),(x,842),r=30)]
    for y in (232,378,524):
        n+=[L((x,y),(x2,y)),R((x2-26,y),(x2-26,y+73),(x,y+73),r=14)]
    n+=[L((734,158),(826,158)),L((718,232),(842,232)),
        R((780,232),(780,305),(728,305),(728,842),r=26),
        R((780,305),(838,305),(838,452),(788,452),(788,842),(846,842),r=26)]
    # 貴: hai bàn tay nâng, mái che, 貝
    c=306
    n+=[L((c,140),(c,322))]
    for s in (-1,1):
        n+=[R((c+s*152,140),(c+s*152,272),(c+s*52,272),r=30),L((c+s*152,172),(c+s*52,172)) ,L((c+s*152,222),(c+s*52,222)),
            R((c,322),(c+s*152,322),(c+s*152,368),r=26),
            L((c+s*56,548),(c+s*56,600))]
    n+=[R((c,376),(c+100,376),(c+100,548),(c-100,548),(c-100,376),(c,376),r=30),L((c-100,433),(c+100,433)),L((c-100,490),(c+100,490))]
    # 仁
    n+=[R((158,652),(158,706),(250,706),(250,842),r=28),L((176,706),(176,842)),L((318,706),(454,706)),L((304,808),(458,808))]
    return n,[],37

# ---------- 3. VIỆT: NGUYỄN / QUÝ / NHƠN. N úp, U ngửa ----------
def viet():
    n=[];dot=[]
    def N(x,y,X,Y): return [R((x,Y),(x,y),(X,y),(X,Y),r=36)]
    def U(x,y,X,Y): return [R((x,y),(x,Y),(X,Y),(X,y),r=36)]
    def Yy(x,y,X,Y,m): return [R((x,y),(x,m),(X,m),(X,y),r=34),L(((x+X)/2,m),((x+X)/2,Y))]
    x0,x1=134,866
    t,b=140,412
    w=80;g=(x1-x0-6*w)/5
    xs=[x0+i*(w+g) for i in range(6)]
    n+=N(xs[0],t,xs[0]+w,b)
    G=xs[1]; n+=[R((G+w,t+44),(G+w,t),(G,t),(G,b),(G+w,b),(G+w,t+138),(G+44,t+138),r=32)]
    n+=U(xs[2],t,xs[2]+w,b)
    n+=Yy(xs[3],t,xs[3]+w,b,t+140)
    E=xs[4]; e=272
    n+=[R((E+w,e),(E,e),(E,b),(E+w,b),r=6),L((E,(e+b)/2),(E+w-8,(e+b)/2))]
    n+=[R((E,226),(E+w/2,194),(E+w,226),r=2)]
    n+=[f'M{E-2} 156 C{E+22} 122 {E+w-22} 172 {E+w+2} 138']
    n+=N(xs[5],t,xs[5]+w,b)
    m1=len(n)
    # QUÝ
    t,b=484,638
    w=190;g=(x1-x0-3*w)/2
    xs=[x0+i*(w+g) for i in range(3)]
    Q=xs[0]; n+=[R((Q+w/2,t),(Q+w,t),(Q+w,b),(Q,b),(Q,t),(Q+w/2,t),r=36),R((Q+w*.52,t+76),(Q+w*.74,t+76),(Q+w*.74,b+26),r=14)]
    n+=U(xs[1],t,xs[1]+w,b)
    Y=xs[2]; n+=Yy(Y,t,Y+w,b,t+92); n+=[L((Y+w/2-16,t+38),(Y+w/2+22,t-6))]
    m2=len(n)
    # NHƠN
    t,b=712,866
    w=136;g=(x1-x0-4*w)/3
    xs=[x0+i*(w+g) for i in range(4)]
    n+=N(xs[0],t,xs[0]+w,b)
    H=xs[1]; n+=[L((H,t),(H,b)),L((H+w,t),(H+w,b)),L((H,(t+b)/2),(H+w,(t+b)/2))]
    O=xs[2]; n+=[R((O+w/2,t),(O+w,t),(O+w,b),(O,b),(O,t),(O+w/2,t),r=40),R((O+w-8,t+10),(O+w+32,t+10),(O+w+32,t-24),r=14)]
    n+=N(xs[3],t,xs[3]+w,b)
    return [(p,28 if i<m1 else 36 if i<m2 else 33) for i,p in enumerate(n)],dot,28
