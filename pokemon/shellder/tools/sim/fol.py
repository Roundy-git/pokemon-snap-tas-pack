# rides from K0 (q1.413,l.5,T1058): forward R, at step a turn (rate) to heading h1, then follow S3 (or fixed), photo at best k ; print closeness
import pickle,numpy as np,math
q0,dq,RL=pickle.load(open('/tmp/sh/s/rail.p','rb')); PP=pickle.load(open('/tmp/sh/s/paths.p','rb')); SP=np.array([[4840,-3473],[4553,-3205],[4678,-3444],[4919,-2884]],'f8')
def pos(q,l):
    f=(q-q0)/dq;i=int(f);f-=i;a=RL[i]*(1-f)+RL[i+1]*f;return a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l
def tdir(q):
    i=int((q-q0)/dq);a=RL[i+1]-RL[i];return math.atan2(a[0]+a[2],a[1]+a[3])
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
RT=.018
CQ,CY=pickle.load(open('/tmp/sh/s/cyaw.p','rb'))
cyaw=lambda q:float(np.interp(q,CQ,CY))
LAT=16
def ride(a,h1,mode='S3',rt=RT,h0=0,kend=143,log=False,b=30):
    q,l,th=1.413,.5,0; L=[None]*4; n=0; W=[]
    while n<700 and q<2.5:
        x,z=pos(q,l)
        for i in range(4):
            if L[i] is None and (x-SP[i][0])**2+(z-SP[i][1])**2+1e4<1e6: L[i]=n
        if L[0] is not None and n-L[0]>=kend: break
        d=cyaw(q); tg=h0 if n<a+LAT else h1
        if mode!='fix' and L[2] is not None and n-L[2]>b:
            p=PP[2][min(len(PP[2])-1,n-L[2])]; tg=wr(math.atan2(p[0]-x,p[2]-z)-d)
        th+=max(-rt,min(rt,tg-th))
        if log: W.append((n,q,l,th,x,z,d))
        q+=.0015*(1+.25*math.cos(th)); l=min(1,max(0,l-.005*math.sin(th))); n+=1
    return [None if v is None else n-v for v in L],q,l,n,W
if __name__=='__main__':
    out=[]
    for a in range(150,260,5):
        for h1 in (.2,.3,.4,.5,.6,.7,.8,.9,1.1,1.3):
            for h0 in (0,):
              for b in (0,20,40,60,80):
                k,q,l,n,_=ride(a,h1,h0=h0,b=b)
                if None in k[:3]: continue
                c=abs(k[1]-189)+1.5*abs(k[2]-169)+abs(q-2.223)*500+l*40; out.append((round(c,1),a,h1,h0,b,k,round(q,4),round(l,3)))
    out.sort(key=lambda a:a[0]); [print(o) for o in out[:15]]
    c,a,h1,h0,b,*_=out[0]; k,q,l,n,W=ride(a,h1,h0=h0,b=b,log=True)
    for w in W[-220::15]:
        r=[]
        for i in range(4):
            j=w[0]-(n-k[i])
            if j>=0: p=PP[i][min(len(PP[i])-1,j)]; r.append((i+1,j,'th %.2f'%wr(math.atan2(p[0]-w[4],p[2]-w[5])-w[6]),'d %d y %d'%(math.hypot(p[0]-w[4],p[2]-w[5]),p[1])))
        print(w[0],'q %.3f l %.2f th %.2f'%w[1:4],r)
