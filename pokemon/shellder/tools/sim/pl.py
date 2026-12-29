# route planner on the exact cart simulator. params -> stick plan ; launches, spacing, place at photo, both throws
import sys,os,math,random,pickle,time; sys.path[:0]=['/srv/sim/s','/tmp/sh/s']
from cart import *; import numpy as np
import importlib.util
src=open('/tmp/sh/s/bnc.py').read().split("if __name__")[0]; exec(src)
exec(open('/tmp/sh/s/fol.py').read().split("def ride")[0])
SPP=[(4840,-3473),(4553,-3205),(4678,-3444),(4919,-2884)]
co=course('river'); Q0={}
def qst(l=None):
    if 0 not in Q0:
        q=co.start()
        while q.blk+q.m<1.4128: co.step(q,0x10,0,0)
        Q0[0]=q
    return cpy(Q0[0])
PK=int(os.environ.get('PK','141'))
def ang(q):
    e=q.eye[:]; t=[q.tgt[i]-e[i] for i in range(3)]; n=math.sqrt(sum(x*x for x in t)); return math.atan2(t[0],t[2]),math.asin(t[1]/n)
def vyaw(q): e=q.eye[:]; return math.atan2(q.at[0]-e[0],q.at[2]-e[2])
OB={0:(0,0,0),1:(3000.,0,-5000.),2:(6000.,0,-3500.)}
def wd(q): o=OB[q.blk]; return np.array([q.eye[i]+o[i] for i in range(3)])
def rel(q): return -wr(q.yaw+q.dir)
def sol(E,cv,i,ks):
    b=None
    for s in range(6,45):
        d=(cen(i,ks[i]+s)-E)/(.5*s); d[1]+=0.3*(s-1); u=d-cv; m=abs(math.sqrt(u@u)-50)
        if b is None or m<b[0]: b=(m,s,math.atan2(u[0],u[2]),math.asin(max(-1,min(1,u[1]/math.sqrt(u@u)))))
    return b
R=0x10
def cl(x): x=int(round(x)); return 0 if abs(x)<6 else max(-80,min(80,x))
def seg(q,n,x,y,rec=None,b=R):
    for _ in range(n):
        co.step(q,b,x,y)
        if rec is not None: rec.append((b,x,y))
def aimseg(q,n,i,ks,rec):
    """constant stick for n steps then throw at Shellder i: ks = steps now"""
    X=Y=0.; best=None; xl,xh,yl,yh=-80.,80.,-80.,80.
    for it in range(9):
        z=cpy(q); seg(z,n,cl(X),cl(Y)); a=ang(z); b=sol(wd(z),np.array(z.vel[:]),i,[k+n for k in ks]); ex=wr(b[2]-a[0]); ey=b[3]-a[1]; m=math.hypot(ex,ey)
        if best is None or m<best[0]: best=(m,cl(X),cl(Y),b,ex,ey)
        if m<.008: break
        if ex>0: xh=X
        else: xl=X
        if ey>0: yl=Y
        else: yh=Y
        X=(xl+xh)/2; Y=(yl+yh)/2
    seg(q,n,best[1],best[2],rec); return best
def run(p,rec=None,full=False):
    a,XA,hA,qB,XB,hB,tC,n1,n2=p; q=qst(); n=0; L=[None]*4; ph=0; T=[]
    rec=[] if rec is None else rec; ks=lambda: [n-v if v is not None else -99 for v in L]
    while True:
        x,_,z=wd(q)
        for i in range(4):
            if L[i] is None and (x-SPP[i][0])**2+(z-SPP[i][1])**2<1e6: L[i]=n
        k3=n-L[2] if L[2] is not None else -1
        if k3>=tC and L[0] is not None: break
        if n>500: return None
        r=rel(q); X=0
        if n>=a and ph==0: X=-XA; ph=1 if r>=hA else 0; X=X if ph==0 else 0
        if q.blk+q.m>=qB: ph=2 if ph<3 else ph
        if ph==2:
            X=XB
            if r<=hB: X=0; ph=3
        co.step(q,R,cl(X),0); rec.append((R,cl(X),0)); n+=1
    m=n1-k3; b1=aimseg(q,m,2,ks(),rec); n+=m; k=co.step(q,R|0x8000,0,0); rec.append((R|0x8000,0,0)); r1=rel(q); n+=1
    m=n2-n1-1; b2=aimseg(q,m,0,ks(),rec); n+=m; k=co.step(q,R|0x8000,0,0); rec.append((R|0x8000,0,0)); r2=rel(q); n+=1
    ro=[]; r0=None
    if L[3] is None:
        z=qst(); m4=0
        for b_,x_,y_ in rec:
            co.step(z,b_,x_,y_); m4+=1; e_=wd(z)
            if (e_[0]-4919)**2+(e_[2]+2884)**2<1e6: L[3]=m4; break
    while ks()[0]<145:
        co.step(q,R|0x2000,0,0); rec.append((R|0x2000,0,0)); n+=1
        if ks()[0]>=138: ro.append((*ks(),q.blk+q.m,q.cp,*wd(q)))
        if ks()[0]==PK: r0=(ks(),q.blk+q.m,q.cp)
    return dict(rows=ro,p=list(p),k=r0[0],q=r0[1],l=r0[2],m1=b1[0],m2=b2[0],s1=n1+b1[3][1],s2=n2+b2[3][1],r1=r1,r2=r2,E=wd(q).tolist(),L=L,n=n)
def cost(r):
    d2=r['k'][1]-r['k'][0]; d3=r['k'][2]-r['k'][0]
    return 1.5*max(0,d2-DW)+max(0,DW-1-d2)+1.5*max(0,d3-27)+1.5*max(0,26-d3)+max(0,QW-r['q'])*700+max(0,r['q']-QW-.0012)*500+max(0,r['l']-.01)*40+.8*max(0,abs(r['k'][2]-r['s1']-44.5)-.6)+.8*max(0,abs(r['k'][2]-r['s2']-4.5)-1.6)+.6*max(0,r['p'][8]-150)+.01*(r['p'][1]+r['p'][4])+40*max(0,r['m1']-.02)+40*max(0,r['m2']-.02)
DW=47; QW=float(os.environ.get('QW','2.2222'))
def rnd(): return [random.randint(90,230),random.randint(45,75),random.uniform(.4,1.1),random.uniform(1.88,1.99),random.randint(45,75),random.uniform(-.05,.6),random.randint(60,75),random.randint(94,99),random.randint(149,154)]
SG=[6,5,.08,.012,5,.08,3,1,1]
def mut(p):
    p=list(p)
    for i in random.sample(range(9),random.randint(1,4)): p[i]+=random.gauss(0,SG[i])
    for i in (0,1,4,6,7,8): p[i]=int(round(p[i]))
    p[1]=max(20,min(80,p[1])); p[4]=max(20,min(80,p[4])); p[6]=min(p[6],p[7]-8); p[7]=max(92,min(100,p[7])); p[8]=max(p[7]+46,min(155,p[8])); return p
def climb(seed,secs=float(os.environ.get('SC','45'))):
    random.seed(seed); t=time.time(); P=[]; N=0
    while time.time()-t<secs:
        p=rnd() if N<120 or random.random()<.05 or not P else mut(random.choice(P[:int(os.environ.get('NB','30'))])[1]) if P else rnd(); N+=1
        try: r=run(p)
        except IndexError as e: continue
        if r is None: continue
        P.append((cost(r),p,r)); P.sort(key=lambda a:a[0]); P=P[:200]
    return N,P
if __name__=='__main__':
    import multiprocessing as mp
    DW=int(os.environ.get('DW','47')); S=int(sys.argv[1])
    t=time.time(); r=run([170,60,.9,1.95,60,.1,68,97,152]); print('one run %.3fs'%(time.time()-t),r)
    with mp.Pool(4) as p: O=p.map(climb,range(S,S+4))
    A=sorted([x for _,P in O for x in P],key=lambda a:a[0]); print('runs',[n for n,_ in O]); pickle.dump(A,open('PL_%s.p'%sys.argv[2],'wb'))
    sn=[]
    for c,p,r in A:
        if len(sn)>7 or any(abs(p[0]-z[0])<4 and abs(p[2]-z[2])<.05 and abs(p[3]-z[3])<.01 for z in sn): continue
        sn.append(p); print('%.2f'%c,[round(z,3) for z in p],'k',r['k'],'q %.4f l %.3f'%(r['q'],r['l']),'miss %.3f %.3f'%(r['m1'],r['m2']),'hit steps S3 %d S1(k3) %d'%(r['s1'],r['s2']),'rel %.2f %.2f'%(r['r1'],r['r2']))
