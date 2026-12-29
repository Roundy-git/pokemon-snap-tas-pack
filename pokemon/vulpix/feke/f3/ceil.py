# ceil.py seed secs mode m0 m1 R : annealed ceiling of 3-Vulpix photos. mode: free = anywhere; ends = positions fixed at path ends (yaw+pose free); fr4 = no lying poses
import sys,time,math,os; sys.path.insert(0,'/srv/sim/s'); sys.path.insert(0,'/srv/v')
from lib import *; from cart import *; from search import at_of,angles
import pickle
seed,secs,mode,m0,m1=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); rg=np.random.default_rng(seed)
class Gr(C.Structure): _fields_=[('h',C.c_float),('n',C.c_float*3),('t',C.c_int)]
co=course('volcano')
def gh(x,z,b=3): g=Gr(); L_.ground(co.c,b,C.c_float(x),C.c_float(z),C.byref(g)); return g.h
import cart; L_=cart.L
POSE={4:116,5:117,6:118,7:119}
T={0:np.arange(0,40,8),2:np.arange(0,37,4),3:np.arange(0,15,5),4:np.arange(0,52,4),5:np.arange(0,10,5),6:np.arange(0,45,5),7:np.arange(0,54,6)}
A=[(a,float(t)) for a in T for t in T[a]]
if mode=='fr4': A=[q for q in A if q[0] not in(4,5,6)]
if mode=='eat': A=[q for q in A if q[0]==7]
rf='/tmp/road3.npy'
if os.path.exists(rf): E=np.load(rf)
else: E=co.road(3,lines=9,every=6); np.save(rf,E)
E=E[(E[:,3]>=m0)&(E[:,3]<=m1)]
ends=[(-929,126),(-700,-222),(-1009,-173)]
ps={q:poses([(37,*q)],'volcano')[0] for q in A}
def build(st):
    e=st['eye']; ms=[dict(id=37,anim=st['a'][i][0],time=st['a'][i][1],pos=(st['p'][i][0],gh(*st['p'][i]),st['p'][i][1]),yaw=st['y'][i],pose=POSE.get(st['a'][i][0],0)) for i in range(3)]
    s,m=compose('volcano',3,ms,e); prep(s); return s,m
def sc(st,s,m): r=fast(s,st['eye'],at_of(st['eye'],st['v'][0],st['v'][1]),m); return r.total,r
def new():
    e=E[rg.integers(len(E))][:3]; 
    if mode=='ends': p=[tuple(x) for x in ends]
    else:
        y=rg.uniform(0,6.28); d=rg.uniform(200,420); c=(e[0]+d*math.sin(y),e[2]+d*math.cos(y)); p=[(c[0]+rg.normal(0,60),c[1]+rg.normal(0,60)) for _ in range(3)]
    cx=np.mean([q[0] for q in p]); cz=np.mean([q[1] for q in p]); v=angles(e,(cx,gh(cx,cz)+50,cz))
    return dict(eye=tuple(e),p=p,y=[rg.uniform(0,6.28) for _ in range(3)],a=[A[rg.integers(len(A))] for _ in range(3)],v=v)
def run(t1):
    best=(0,None)
    for _ in range(6):
        c=new(); s,m=build(c); v=sc(c,s,m)[0]
        if v>best[0] or best[1] is None: best=(v,c)
    v,c=best; s,m=build(c); b=(v,c); t0=time.time(); 
    while time.time()<t1:
        f=(time.time()-t0)/(t1-t0); Te=150*(1-f)**2+4; k=dict(c); r=rg.random(); sz=1-.9*f; rebuild=False
        if r<.3: k['v']=(c['v'][0]+rg.normal(0,.08*sz),c['v'][1]+rg.normal(0,.08*sz))
        elif r<.4:
            i=int(np.clip(np.searchsorted(E[:,0]*0+np.arange(len(E)),0),0,0)); d=((E[:,:3]-np.array(c['eye']))**2).sum(1); o=np.argsort(d)[:int(5+60*sz)]; e=tuple(E[o[rg.integers(len(o))]][:3]); de=[e[j]-c['eye'][j] for j in range(3)]; k['eye']=e
            if mode!='ends' and rg.random()<.7: k['p']=[(x+de[0],z+de[2]) for x,z in c['p']]
            rebuild=True
        else:
            i=rg.integers(3)
            if r<.6 and mode!='ends': k['p']=list(c['p']); k['p'][i]=(c['p'][i][0]+rg.normal(0,40*sz),c['p'][i][1]+rg.normal(0,40*sz))
            elif r<.85: k['y']=list(c['y']); k['y'][i]=(c['y'][i]+rg.normal(0,.8*sz))%6.2832
            else: k['a']=list(c['a']); k['a'][i]=A[rg.integers(len(A))]
            rebuild=True
        if rebuild: s2,m2=build(k)
        else: s2,m2=s,m
        q=sc(k,s2,m2)[0]
        if q>=v or rg.random()<math.exp((q-v)/Te): c,v,s,m=k,q,s2,m2
        if v>b[0]: b=(v,c)
    return b
end=time.time()+secs; O=[]; per=float(sys.argv[6]) if len(sys.argv)>6 else secs/3
while time.time()<end-3:
    v,c=run(min(end,time.time()+per)); s,m=build(c); r=sc(c,s,m)[1]; O.append((v,c)); print(mode,v,'size',r.size,'pose',r.posepts,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],'pit',round(c['v'][1],2),'eye',[round(x) for x in c['eye']],flush=True)
pickle.dump(O,open('/srv/v/ceil_%s_%d.p'%(mode,seed),'wb'))
