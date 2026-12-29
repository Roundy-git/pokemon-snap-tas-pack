# ceil.py seed secs mainidx(1..3 or 0=eat main anywhere) D per zmin
import time,pickle,os
from base import *
seed,secs,mi,D,per=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); rg=np.random.default_rng(seed)
SH=[(684.45,1529.9),(1934.2,865.9),(2661.3,601.7)]
P0=SH[mi-1] if mi else SH[[0,0,1,2][seed%4]]
E=np.load('/srv/v/road1.npy'); E=E[np.hypot(E[:,0]-P0[0],E[:,2]-P0[1])<(760 if mi else 1200)]
if os.environ.get('MR'):
    a_,b_=eval(os.environ['MR']); E=E[(E[:,3]>=a_)&(E[:,3]<=b_)&(E[:,4]>=.9)]
j=np.hypot(E[:,0]-P0[0],E[:,2]-P0[1]).argmin(); T0=lib.terrain('valley',1,tuple(E[j][:3])); lib.terrain=lambda *a:T0
MIN=130
AM=[(8,float(t)) for t in (28,30,32,33,34,35,36)] if mi else [(7,float(t)) for t in (0,4,8,12,16,56,60)]
A=[(7,float(t)) for t in (0,4,8,12,16,56,60)]+[(0,0.),(0,20.)]+[(2,float(t)) for t in (0,8,16,24)]
POSE={3:0,4:59,5:60,6:61,7:64,8:62,9:63}
def ok(x,z): 
    t,h=gt(x,z,1); return (t&0xffffff)==0x7f4c00
def build(st):
    ms=[dict(id=27,anim=st['a'][i][0],time=st['a'][i][1],pos=(st['p'][i][0],gh(*st['p'][i],1),st['p'][i][1]),yaw=st['y'][i],pose=POSE.get(st['a'][i][0],0)) for i in range(3)]
    s,m=compose('valley',1,ms,(0,0,0)); prep(s); return s,m
def val(c,t): return 0. if c<4 or not t else min(1,c/t)*(200+800*(min(c,768)-4)/764)
def obj(st,s,m):
    r=fast(s,st['eye'],at_of(st['eye'],*st['v']),m); v=[val(r.clr[i],r.tot[i]) for i in range(3)]
    pp=1350 if mi else 1000
    x=2*v[0]+2*pp+v[1]+v[2]-(0 if r.idx==0 and r.framed else 500)
    x-=sum(max(0,MIN-math.dist(st['p'][i],st['p'][j]))*8 for i,j in((0,1),(0,2),(1,2)))
    if mi: x-=max(0,math.dist(st['p'][0],P0)-D)*20
    x-=sum(0 if ok(*p) else 1500 for p in st['p'])
    return x,r
def new():
    while 1:
        e=E[rg.integers(len(E))][:3]
        if mi: c=P0
        else: a=rg.uniform(0,6.28); d=rg.uniform(200,350); c=(e[0]+d*math.sin(a),e[2]+d*math.cos(a))
        if ok(*c): break
    y=math.atan2(c[0]-e[0],c[1]-e[2]); d=math.dist((e[0],e[2]),c); p=[c]
    for i in (0,1): 
        for _ in range(50):
            dd=rg.uniform(200,450); aa=y+rg.normal(0,.35); q=(e[0]+dd*math.sin(aa),e[2]+dd*math.cos(aa))
            if ok(*q): break
        p.append(q)
    return dict(eye=tuple(e),p=p,y=[rg.uniform(0,6.28) for _ in range(3)],a=[AM[rg.integers(len(AM))]]+[A[rg.integers(len(A))] for _ in range(2)],v=angles(e,(c[0],gh(*c,1)+50,c[1])))
def run(t1):
    L=[]
    for _ in range(40): c=new(); s,m=build(c); L.append((obj(c,s,m)[0],c))
    v,c=max(L,key=lambda q:q[0]); s,m=build(c); b=(v,c); t0=time.time()
    while time.time()<t1:
        f=(time.time()-t0)/(t1-t0); Te=120*(1-f)**2+3; k=dict(c); r=rg.random(); sz=1-.92*f; mv=[]; rb=False
        if r<.3: k['v']=(c['v'][0]+rg.normal(0,.07*sz),c['v'][1]+rg.normal(0,.07*sz))
        elif r<.42:
            d=((E[:,:3]-np.array(c['eye']))**2).sum(1); o=np.argsort(d)[:int(5+80*sz)]; e=tuple(E[o[rg.integers(len(o))]][:3]); k['eye']=e; y0,p0=angles(c['eye'],(*[c['p'][0][0],gh(*c['p'][0],1)+50,c['p'][0][1]],)); y1,p1=angles(e,(c['p'][0][0],gh(*c['p'][0],1)+50,c['p'][0][1])); k['v']=(c['v'][0]+y1-y0,c['v'][1]+p1-p0)
        else:
            i=int(rg.integers(3))
            if r<.72: k['p']=list(c['p']); k['p'][i]=(c['p'][i][0]+rg.normal(0,35*sz),c['p'][i][1]+rg.normal(0,35*sz)); mv=[i]
            elif r<.9: k['y']=list(c['y']); k['y'][i]=(c['y'][i]+rg.normal(0,.7*sz))%6.2832; mv=[i]
            else: k['a']=list(c['a']); q=AM if i==0 else A; k['a'][i]=q[rg.integers(len(q))]; rb=True
        if rb: s2,m2=build(k)
        else:
            s2,m2=s,m
            for i in mv: move(s,m,i,(k['p'][i][0],gh(*k['p'][i],1),k['p'][i][1]),k['y'][i])
        q=obj(k,s2,m2)[0]
        if q>=v or rg.random()<math.exp((q-v)/Te): c,v,s,m=k,q,s2,m2
        elif mv:
            for i in mv: move(s,m,i,(c['p'][i][0],gh(*c['p'][i],1),c['p'][i][1]),c['y'][i])
        if v>b[0]: b=(v,c)
    return b
if __name__=='__main__':
    end=time.time()+secs; O=[]
    while time.time()<end-per*.6:
        v,c=run(time.time()+per); s,m=build(c); r=obj(c,s,m)[1]; O.append((r.total,c)); 
        print('main S%d D%d'%(mi,D),r.total,round(v),'size',r.size,'pose',r.posepts,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],'shift',round(math.dist(c['p'][0],P0)),'eye',[round(x) for x in c['eye']],'p',[(round(a),round(b)) for a,b in c['p']],flush=True)
    pickle.dump(O,open('/srv/v/cm_%d_%d_%d.p'%(mi,D,seed),'wb'))
