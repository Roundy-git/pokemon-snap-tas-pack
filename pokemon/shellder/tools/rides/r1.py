from B import *
sys.path.insert(0,'/tmp/sh/s'); import fol
# G for group 1
class G1(G):
    def mons(s): return pokes(s.e,(90,))
    def watch(s):
        for m in s.mons():
            if not m['fl']&1 and m['o'] not in [v[2] for v in s.ev.values()]:
                k={(4840,-3473):1,(4553,-3205):2,(4678,-3444):3,(4919,-2884):4}; p=min(k,key=lambda a:math.hypot(a[0]-m['x'],a[1]-m['z'])); s.ev[k[p]]=(s.T,m['id'],m['o'],round(s.q()[0],4),round(s.q()[1],3))
from T import drive,mon

KS=os.environ.get('KS','K1')
def ride(g,a,h1,b,cap,tag,sv=(),kend=143,h0=0,secs=60,h2=None,ks=None):
    g.e.load('/srv/st/%s.State'%(ks or KS)); g.e.c={}; g.inp=[]; g.par=ks or KS; g.ev={}; T0=g.T; Q0=g.q()[0]; px=py=0; lg=[]; t0=time.time(); done=set(); out=[]
    while time.time()-t0<secs:
        n=round((g.q()[0]-Q0)*1e6); n=g.T-T0; g.watch(); q,l=g.q(); E,y,p=view(g.e); d=fol.cyaw(q); th=wr(y-d); k3=g.T-g.ev[3][0] if 3 in g.ev else -1; k1=g.T-g.ev[1][0] if 1 in g.ev else -1
        lg.append((n,q,l,th,p,E,k1,k3))
        if n<a:
            v=0; ty=wr(d+h0); x=0
            if h0 and abs(wr(ty-y))>.015 and n<a-12: x,v=drive(px,py,wr(ty-y),0,cap=30,k=300,ac=5); v=0
        else:
            ty=wr(d+h1); tp=0
            if k3>b and mon(g,3): m=mon(g,3); ty=math.atan2(m['x']-E[0],m['z']-E[2]); tp=math.atan2(m['y']-E[1]+60,math.hypot(m['x']-E[0],m['z']-E[2]))
            if h2 is not None and k1>=0: ty=wr(d+h2); tp=0
            x,v=drive(px,py,wr(ty-y),tp-p,cap=cap,k=250 if k3>b else 400,ac=5)
            if k3<=b: v=0
        px,py=x,v; g.step('R',x,v)
        if k3 in sv and k3 not in done: done.add(k3); g.save('%s_%d'%(tag,k3))
        if k1>=kend-6 and k1<=kend+3: out.append(row(g))
        if k1>=kend+3: break
    return lg,out
def row(g):
    k={i:g.T-v[0] for i,v in g.ev.items()}; q,l=g.q(); E,y,p=view(g.e); m=mon(g,3); return dict(k=[k.get(i,0) for i in (1,2,3,4)],q=q,l=l,E=E,view=(y,p),at=m['at'],T=g.T,P={i:(z['x'],z['y'],z['z'],z['yaw'],z['at']) for z in g.mons() for i,v in g.ev.items() if v[2]==z['o']})
if __name__=='__main__':
    w=int(sys.argv[1]); tag=sys.argv[2]; g=G1('%s%d'%(tag,w),110); t0=time.time(); R=[]
    for j,c in enumerate(eval(sys.argv[3])):
        if j%4!=w or time.time()-t0>85: continue
        lg,o=ride(g,*c[:4],tag,h0=c[4] if len(c)>4 else 0); R.append((c,lg,o,list(g.inp),dict(g.ev))); r=o[5]; print(c,r['k'],round(r['q'],4),round(r['l'],3),[round(z) for z in r['E']],'at',r['at'],'%.0fs'%(time.time()-t0),flush=True); pickle.dump(R,open('st/%s%d.r'%(tag,w),'wb'))
    g.e.close()
