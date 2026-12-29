# ceil2.py seed secs mode m0 m1 per : annealed ceiling, smooth objective, one terrain cell. main = mon 0
import sys,time,math,os,json; sys.path.insert(0,'/srv/sim/s'); sys.path.insert(0,'/srv/v')
import lib; from lib import *; from cart import *; import cart; from search import at_of,angles; import pickle
seed,secs,mode,m0,m1,per=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); rg=np.random.default_rng(seed)
TER=eval(os.environ.get('TER','(-500,100,0)')); BL=int(os.environ.get('BL','3'))
T0=lib.terrain('volcano',BL,TER); lib.terrain=lambda *a:T0
class Gr(C.Structure): _fields_=[('h',C.c_float),('n',C.c_float*3),('t',C.c_int)]
co=course('volcano')
def gh(x,z,b=BL): g=Gr(); cart.L.ground(co.c,b,C.c_float(x),C.c_float(z),C.byref(g)); return g.h
POSE={4:116,5:117,6:118,7:119}
T={0:np.arange(0,40,8),2:np.arange(0,37,4),3:np.arange(0,15,5),4:np.arange(0,52,4),5:np.arange(0,10,5),6:np.arange(0,45,5),7:np.arange(0,54,6)}
A=[(a,float(t)) for a in T for t in T[a]]
if 'nl' in mode: A=[q for q in A if q[0] not in(4,5,6)]
if 'eat' in mode: A=[q for q in A if q[0]==7]
AM=[q for q in A if q[0] in(0,7)] 
MIN=float(os.environ.get('MIN','0'))
E=np.load(f'/tmp/road{BL}.npy'); E=E[(E[:,3]>=m0)&(E[:,3]<=m1)]
def build(st):
    ms=[dict(id=37,anim=st['a'][i][0],time=st['a'][i][1],pos=(st['p'][i][0],gh(*st['p'][i]),st['p'][i][1]),yaw=st['y'][i],pose=POSE.get(st['a'][i][0],0)) for i in range(3)]
    s,m=compose('volcano',BL,ms,(0,0,0)); prep(s); return s,m
def val(c,t): return 0. if c<4 or not t else min(1,c/t)*(200+800*(min(c,768)-4)/764)
def obj(st,s,m):
    r=fast(s,st['eye'],at_of(st['eye'],*st['v']),m); v=[val(r.clr[i],r.tot[i]) for i in range(3)]
    pp=1000 if st['a'][0][0]==7 else (r.posepts if r.idx==0 else 700)
    x=2*v[0]+2*pp+v[1]+v[2]-(0 if r.idx==0 and r.framed else 400)
    if MIN: x-=sum(max(0,MIN-math.dist(st['p'][i],st['p'][j]))*5 for i,j in((0,1),(0,2),(1,2)))
    return x,r
def new():
    e=E[rg.integers(len(E))][:3]; y=rg.uniform(0,6.28); d=rg.uniform(170,330); c=(e[0]+d*math.sin(y),e[2]+d*math.cos(y)); ax=(math.cos(y),-math.sin(y)); dp=(math.sin(y),math.cos(y))
    p=[]
    for i in range(3): u,w=rg.normal(0,70),rg.normal(0,50); p.append((c[0]+u*ax[0]+w*dp[0],c[1]+u*ax[1]+w*dp[1]))
    return dict(eye=tuple(e),p=p,y=[(y+math.pi+rg.normal(0,.6))%6.2832]+[rg.uniform(0,6.28) for _ in range(2)],a=[AM[rg.integers(len(AM))]]+[A[rg.integers(len(A))] for _ in range(2)],v=angles(e,(c[0],gh(*c)+50,c[1])))
N=0
def run(t1):
    global N
    L=[]
    for _ in range(40): c=new(); s,m=build(c); L.append((obj(c,s,m)[0],c))
    v,c=max(L,key=lambda q:q[0]); s,m=build(c); b=(v,c); t0=time.time()
    while time.time()<t1:
        N+=1; f=(time.time()-t0)/(t1-t0); Te=120*(1-f)**2+3; k=dict(c); r=rg.random(); sz=1-.92*f; mv=[]; rb=False
        if r<.3: k['v']=(c['v'][0]+rg.normal(0,.07*sz),c['v'][1]+rg.normal(0,.07*sz))
        elif r<.42:
            d=((E[:,:3]-np.array(c['eye']))**2).sum(1); o=np.argsort(d)[:int(5+80*sz)]; e=tuple(E[o[rg.integers(len(o))]][:3]); de=[e[j]-c['eye'][j] for j in range(3)]; k['eye']=e
            if rg.random()<.7: k['p']=[(x+de[0],z+de[2]) for x,z in c['p']]; mv=[0,1,2]
        else:
            i=int(rg.integers(3))
            if r<.72: k['p']=list(c['p']); k['p'][i]=(c['p'][i][0]+rg.normal(0,35*sz),c['p'][i][1]+rg.normal(0,35*sz)); mv=[i]
            elif r<.9: k['y']=list(c['y']); k['y'][i]=(c['y'][i]+rg.normal(0,.7*sz))%6.2832; mv=[i]
            else: k['a']=list(c['a']); q=AM if i==0 else A; k['a'][i]=q[rg.integers(len(q))]; rb=True
        if rb: s2,m2=build(k)
        else:
            s2,m2=s,m
            for i in mv: move(s,m,i,(k['p'][i][0],gh(*k['p'][i]),k['p'][i][1]),k['y'][i])
        q=obj(k,s2,m2)[0]
        if q>=v or rg.random()<math.exp((q-v)/Te): c,v,s,m=k,q,s2,m2
        elif mv:
            for i in mv: move(s,m,i,(c['p'][i][0],gh(*c['p'][i]),c['p'][i][1]),c['y'][i])
        if v>b[0]: b=(v,c)
    return b
if __name__=='__main__':
    end=time.time()+secs; O=[]; print('ready',flush=True)
    while time.time()<end-per*.6:
        v,c=run(time.time()+per); s,m=build(c); r=obj(c,s,m)[1]; O.append((r.total,c)); w=lambda i:round(math.degrees((math.atan2(c['eye'][0]-c['p'][i][0],c['eye'][2]-c['p'][i][1])-c['y'][i]+math.pi)%(2*math.pi)-math.pi))
        print(mode,r.total,round(v),'size',r.size,'pose',r.posepts,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'turn',[w(i) for i in range(3)],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],'pit',round(c['v'][1],2),'eye',[round(x) for x in c['eye']],'N',N,flush=True)
        pickle.dump(O,open('/srv/v/c2_%s_%s_%d.p'%(mode,os.environ.get('TAG',''),seed),'wb'))
