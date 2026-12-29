import os,time,pickle,sys
from drv import *
from cl import view
from ref import frames
from rigm import recm,prun
def view_(P): return view(P.e)[1:] if 'view' in globals() else aim(P.e)[1:]
def tuneR(E,M,o,rounds=4):
    """game's own scorer, real state: best zoomed aim"""
    M=list(M); m=M.pop(int(o[3])); M=[m]+M; y,p=o[1],o[2]; w=.03; best=(0,)
    for r in range(rounds):
        A=[(y+w*i/3,min(.4,max(-.39,p+w*.7*j/3))) for i in range(-3,4) for j in range(-3,4)]; O=prun([recm(E,*a,M) for a in A],n=2)
        k=max(range(len(A)),key=lambda i:O[i]['score'])
        if O[k]['score']>best[0]: best=(O[k]['score'],A[k],O[k]['clr'][:6],O[k]['tot'][:6])
        y,p=best[1] if best[0] else (y,p); w*=.4
    return best
def prep(P,yaw,pit,Tz):
    q=capS(P)
    if q[0]['k']==0 and float(q[0]['yw'])<-.75: P.step('C_Left'); P.wait(18)
    return P.aimat(yaw,pit,Tz)
def scan(P,T1,T2,ev=2):
    R=[]
    while P.T()<T2:
        P.step('Z'); T=P.T()
        if T>=T1 and (not R or T-R[-1][0]>=ev):
            M=mons(capS(P)[0]); E=np.array(P.pe[0])
            if any(m[4]==8 for m in M):
                v,o=pano(E,M)
                if v>0: R.append((T,v,o,M,E,gp(P)))
    return R
def shoot(P,yaw,pit,Tp,Tz,png=None):
    px=py=0
    while P.T()<Tp:
        k=P.T()-Tz; y,p=view_(P)
        if k<9: P.step('Z'); continue
        ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; x=max(-70,min(70,ex*.5)); v=max(-70,min(70,ey*.5)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
        P.step('Z',int(x) if abs(x)>=7 else (int(math.copysign(7,ex)) if abs(ex)>5 else 0),int(v) if abs(v)>=7 else (int(math.copysign(7,ey)) if abs(ey)>5 else 0))
    y,p=view_(P); P.step('Z A'); P.step('Z A')
    for i in range(6): P.step('Z')
    b=bytes(P.e.rd(0x800B0598,0x3a0))
    if png: P.e.shot(png)
    return b,(wr(yaw-y),pit-p)
def do(tag,I,dz=(24,),secs=80,outs=None):
    t0=time.time(); inp,lt,rest,w=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[:4]; st='/srv/bz/w/%s_%d.State'%(tag,I); s=load('%s_%d.st'%(tag,I)) if os.path.exists('%s_%d.st'%(tag,I)) else np.frombuffer(pickle.load(open('%s_%d.p'%(tag,I),'rb'))[4],cr.SM).copy()
    f=final(s,[]); print('sim: photo',round(f[0]),f[2] and (f[2][0],f[2][1],f[2][2][1:4])); 
    if not f[2]: return
    Tp,_,o,_,_=f[2]; P=L('ph',st,secs+60); best=(0,)
    for d in dz:
        P.e.load(st); P.inp=list(inp); P.lt=lt; Tz=Tp-d; er=prep(P,o[1],max(-.38,o[2]),Tz); R=scan(P,Tp-12,Tp+26); R.sort(key=lambda r:-r[1]); print('zoom T%d'%Tz,'aim err',np.round(er,3),'scan',[(r[0],round(r[1])) for r in R[:6]],flush=True)
        for r in R[:3]:
            t=tuneR(r[4],r[3],r[2]); print('   T%d game scorer %d aim'%(r[0],t[0]),np.round(t[1],4) if t[0] else '',t[2:],flush=True)
            if t[0]>best[0]: best=(t[0],r[0],t[1],Tz,o)
    if not best[0]: return
    v,T,a,Tz,o=best; P.e.load(st); P.inp=list(inp); P.lt=lt; prep(P,a[0],max(-.38,a[1]),Tz); b,er=shoot(P,a[0],a[1],T,Tz); O=prun([b],n=1)[0]; print('SHOT T%d aim err %.4f %.4f'%(T,*er),'record score',O['score'],'same',O['same'],O['clr'][:6],O['tot'][:6],'%.0fs'%(time.time()-t0)); pickle.dump((P.inp,b,O),open('ph_%s%d.p'%(tag,I),'wb')); P.e.close()
if __name__=='__main__': do(sys.argv[1],int(sys.argv[2]))
