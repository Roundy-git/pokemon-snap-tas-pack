# from a real pre-throw state of the simple plan, predict where apple 3 / 4 bounce and who they catch; rank aims by robustness to noise
from drv import *
import rs2
d=D('s3','S0',secs=110); R2=int(sys.argv[1]); d.load('S0')
while d.k<242:
    r='R' if 9<=d.k<R2 else ''
    if d.k<7: d.step(r,0,60)
    elif d.k<9: d.step('A',0,0)
    else:
        q=[q for q in d.P if q['o']&0xfffff==0x8d30]; b=math.atan2(q[0]['x']-d.E[0],q[0]['z']-d.E[2]) if q and d.k<137 else (1.1 if d.k<235 else .5); d.steer(b,.07 if d.k<137 else -.2,r,mx=60,gain=250)
    if d.k==60: print([v for v in d.ev if v[1]==0x8d30][-2:])
    if d.k in range(222,241,2): globals().setdefault('KEEP',{})[d.k]=(d.E.copy(),d.PV.copy(),d.c['blk']+d.c['p'],d.c['lat'])
PT=rs2.PATH
def con(k,yw,pt,dk=0):
    E,PV,_,_=KEEP[k]; g=1700*np.array([math.sin(yw)*math.cos(pt),math.sin(pt),math.cos(yw)*math.cos(pt)])+np.array([0,100.,0]); v=50*g/np.linalg.norm(g)+PV; S=simthrow(E+PV*dk+.5*v,v,1,200); return [(k+dk+2+j,S[j][0],S[j][2]) for j in range(len(S)) if S[j][3]][:5]
def catch(C,m,s0=0):
    for t,x,z in C:
        i=t-4
        if i<len(PT[m]) and math.hypot(PT[m][i][0]-x,PT[m][i][2]-z)<600: return t
    return 999
print({k:[np.round(x,2).tolist() if hasattr(x,'__len__') else round(float(x),3) for x in v] for k,v in KEEP.items()})
out=[]; rng=np.random.RandomState(1); N=[(rng.randn()*.012,rng.randn()*.012,int(round(2*rng.randn()))) for _ in range(40)]
for k in range(222,241,2):
    for yw in np.arange(.8,1.4,.04):
        for pt in np.arange(-.42,.1,.015):
            C=con(k,yw,pt); a,c=catch(C,0),catch(C,2)
            if 241<=a<=254 and 294<=c<=298: out.append((k,yw,pt,a,c))
print(len(out)); W=[]
for k,yw,pt,a,c in out:
    v=[(catch(C,0),catch(C,2)) for n in N for C in [con(k,yw+n[0],pt+n[1],n[2])]]; ok=np.mean([max(0,1-abs(y-296)/9)*(x<262) for x,y in v]); W.append((ok,k,round(yw,2),round(pt,2),a,c,round(np.std([x for x,y in v]),1),round(np.std([y for x,y in v]),1)))
W.sort(reverse=True); [print(w) for w in W[:14]]
d.e.close()
