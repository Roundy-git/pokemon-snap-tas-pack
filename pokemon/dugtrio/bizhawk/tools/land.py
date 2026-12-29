# for each cart spot: land once, score every reachable aim, then land the best ones for real. args: idxs(comma) secs
import sys; ARG=sys.argv[:]; 
from fin1 import *
import numpy as np,random
sys.path[:0]=['/tmp/w/emu']
import oracle as orc
SP=pickle.load(open('/srv/bz/%s'%(ARG[3] if len(ARG)>3 else 'spot_dense.p'),'rb')); ids=[int(q) for q in ARG[1].split(',')]; SECS=float(ARG[2]); e=Gm('L%s'%ids[0],secs=SECS+60); T0=time.time(); HOLD=14; F2=1284
def curve(tot,lo,hi):
    N=hi-lo; w=np.array([math.sin(math.pi*(i+.5)/N) for i in range(N)]); w*=tot/w.sum(); r=[];a=0
    for i in range(N): q=int(round(sum(w[:i+1])-a)); r.append(q); a+=q
    return r
def ysteps(Yu):
    if not Yu: return []
    n=max(1,round(abs(Yu)/10)); t=abs(Yu); r=[t//n+(i<t%n) for i in range(n)]; return [int(math.copysign(q,Yu)) for q in r]
def go(s,X,fx,Yu,shots=()):
    b,z,n0,n,x,A,s2,pre,slog,yw=s[5]; f0=z+10; F1=f0+1
    e.load(s2); e.c={}; e.f=1224; e.log=[]; B=Bot(e)
    for q in slog: e.step(*q)
    e.f=f0; c=curve(X,F1,F2); ph0=e.rd(PH,60*0x3a0); ys=ysteps(Yu); xs=[(fx+1)//2,fx//2]
    while e.f<1301:
        f=e.f; xx=HOLD+(c[f-F1] if F1<=f<F2 else 0); bt='R Z A' if 1291<=f<1293 else 'R Z'
        if f in shots: e.shot('/srv/bz/w/L_%d.png'%f)
        c0=e.w(0x80040CF8)
        while e.w(0x80040CF8)==c0:
            yy=ys.pop(0) if ys and f>=F1+4 else 0; ex=xs.pop(0) if xs and f>=F2-6 else 0; e.step(bt,xx+ex,yy)
        e.f+=1
    n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=ph0[i*0x3a0:(i+1)*0x3a0]]; p=n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]
    return p,look(p),max(c)+14,list(e.log)
def look(p):
    q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; y0=math.atan2(1137-q[0],1462.78-q[2]); return wrap(math.atan2(d[0],d[2])-y0),math.asin(d[1]/20)
def setl(b,dy,p):
    E=struct.unpack('>3f',b[8:0x14]); Y=math.atan2(1137-E[0],1462.78-E[2])+dy; return b[:0x14]+struct.pack('>3f',E[0]+20*math.cos(p)*math.sin(Y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(Y))+b[0x20:]
best=[]
for i in ids:
    key,s,_=SP[i]; X,fx,Yu=410,0,-37; hist=[]
    for it in range(5):
        p,(a,pt),mx,lg=go(s,X,fx,Yu); hist.append((X,fx,Yu,a,pt)); u=(a+.0070)/.0003125
        if abs(u)<8: break
        X+=round((a+.0070)/.00078)
    # reachable lattice
    J=[];K=[]
    for m in range(-12,13):
        for j in range(-8,9): J.append(setl(p,a-m*.0003125,pt+j*.0001875)); K.append((m,j))
    sc=[x['score'] for x in orc.prun(J,n=1 if False else 2)]; top=sorted(zip(sc,K),key=lambda q:(-q[0],abs(q[1][0])+abs(q[1][1])))[:4]
    print(i,key,'landed',[round(q,6) for q in(a,pt)],'max stick',mx,'reachable',top,flush=True)
    for v,(m,j) in top:
        if v<4910 or time.time()-T0>SECS: break
        # small jitter check: how robust
        rb=[x['score'] for x in orc.prun([setl(p,a-m*.0003125+d,pt+j*.0001875+g) for d in(-3e-5,0,3e-5) for g in(-3e-5,0,3e-5)],n=2)]
        W=(a-m*.0003125,pt+j*.0001875); f2,y2=fx+m,Yu+j; seen={}
        for it in range(9):
            while (f2,y2) in seen: f2+=random.choice([-1,0,1]); y2+=random.choice([-1,0,1])
            q,l2,mx,lg=go(s,X,f2,y2); seen[(f2,y2)]=l2; x=orc.prun([q],n=1)[0]; du=round((l2[0]-W[0])/.0003125); dv=round((W[1]-l2[1])/.0001875)
            print('   try',f2,y2,'want',[round(w,6) for w in W],'got',[round(w,6) for w in l2],'nearby',min(rb),'REAL',x['score'],x['clr'][:5],x['tot'][:5],flush=True)
            best.append((x['score'],s,(X,f2,y2),q,lg)); pickle.dump(best,open('/srv/bz/land_%d.p'%ids[0],'wb'))
            if x['score']>=4910 or time.time()-T0>SECS or (du==0 and dv==0): break
            f2+=du; y2+=dv
    if time.time()-T0>SECS: break
e.close()
