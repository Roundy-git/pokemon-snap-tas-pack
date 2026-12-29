import sys,time,pickle,random; sys.path.insert(0,'/srv/bz/bfw')
from syn import *; from geo import T
base=open('/srv/bz/bfw/base4.bin','rb').read(); PT={}
class Tab:
    def __init__(s,k):
        p=Path(P[k][0],O4); s.q=np.linspace(0,.9999,1500); v=[p.at(q) for q in s.q]; s.x=np.array([a for a,_ in v]); s.y=np.unwrap([b for _,b in v])
    def at(s,q): return np.array([np.interp(q,s.q,s.x[:,i]) for i in range(3)]),float(np.interp(q,s.q,s.y))%(2*math.pi)
for k in 'ABC': PT[k]=Tab(k)
O=np.array([6000,0,2000.]); TT=np.array([t[2:] for t in T if t[0]==4]); arc=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(TT,axis=0),axis=1))])
def eye(s,lat=0):
    p=np.array([np.interp(s,arc,TT[:,i]) for i in range(3)]); q=np.array([np.interp(s+20,arc,TT[:,i]) for i in range(3)]); d=q-p; n=np.array([d[2],0,-d[0]]); n/=np.linalg.norm(n)+1e-9; return p+lat*n
def photo(g):
    """g: s,lat,yaw,pitch, then (q,h,anim,t) x3"""
    E=eye(g['s'],g['lat'])-O; cp=math.cos(g['pit']); at=E+20*np.array([math.sin(g['yaw'])*cp,math.sin(g['pit']),math.cos(g['yaw'])*cp])
    b=bytearray(base[:0x20]+b'\0'*0x380); b[8:32]=struct.pack('>6f',*E,*at)
    for i in range(12): b[0x20+24*i:0x24+24*i]=bytes.fromhex('fff80000')
    b[0x140:]=base[0x140:]
    for i,k in enumerate('ABC'):
        q,h,an,t=g[k]; pos,y=PT[k].at(q); pos=pos-O; pos[1]+=h
        b[0x20+24*i:0x38+24*i]=struct.pack('>I5f',(12<<19)|(an<<13),t,*pos,y)
    return bytes(b)
def aim(g):
    E=eye(g['s'],g['lat']); a=PT['A'].at(g['A'][0])[0]+[0,g['A'][1],0]; c=PT['C'].at(g['C'][0])[0]+[0,g['C'][1],0]; b=PT['B'].at(g['B'][0])[0]+[0,g['B'][1],0]
    m=[ (math.atan2(v[0],v[2]),math.asin(v[1]/np.linalg.norm(v))) for v in (a-E,b-E,c-E)]; return m
def rnd(lift):
    g=dict(s=random.uniform(0,arc[-1]),lat=random.uniform(-40,40))
    for k in 'ABC': g[k]=(random.uniform(*{'A':(.45,.78),'B':(.35,.75),'C':(0,1)}[k]),(random.uniform(0,400) if (lift==1 and k!='C' or lift==2 and k=='C' or lift==3) and random.random()<(1 if k=='C' else .5) else 0),random.randint(0,1),random.uniform(0,100))
    return g
def geo_ok(g):
    E=eye(g['s'],g['lat']); m=aim(g); d=[np.linalg.norm(PT[k].at(g[k][0])[0]+[0,g[k][1],0]-E) for k in 'AB']
    if min(d)<300 or min(d)>520 or max(d)>800: return False
    dy=(m[0][0]-m[1][0]+math.pi)%(2*math.pi)-math.pi
    if abs(dy)*math.cos(m[0][1])>.55 or abs(m[0][1]-m[1][1])>.42: return False
    g['yaw']=m[1][0]+dy/2; g['pit']=(m[0][1]+m[1][1])/2
    return True
def mut(g,w):
    h=dict(g); f=lambda s: random.gauss(0,s*w)
    for k in random.sample(['s','lat','yaw','pit','A','B','C'],random.randint(1,3)):
        if k=='s': h['s']=min(max(h['s']+f(60),0),arc[-1])
        elif k=='lat': h['lat']=min(max(h['lat']+f(15),-40),40)
        elif k in('yaw','pit'): h[k]+=f(.06)
        else:
            q,l,a,t=h[k]; q=min(max(q+f(.02),0),.9999); t=(t+f(12))%100
            if random.random()<.1: a=1-a
            if l>0: l=min(max(l+f(50),0),400)
            h[k]=(q,l,a,t)
    return h
if __name__=='__main__':
    sec=float(sys.argv[1]); lift=int(sys.argv[2]); needC=int(sys.argv[3]); out=sys.argv[4]; random.seed(int(sys.argv[5]) if len(sys.argv)>5 else 1); t0=time.time(); pop=[]
    def ev(gs):
        r=oracle.prun([photo(g) for g in gs],n=2); o=[]
        for g,x in zip(gs,r):
            c=x['clr']; soft=x['score']+min(c[2],3)*(30 if needC else 0)+.0001*sum(c)
            o.append((soft if not needC or True else 0,g,x))
        return o
    init=[]
    print('tables',time.time()-t0,flush=True)
    while len(init)<300 and time.time()-t0<12:
        g=rnd(lift)
        if geo_ok(g):
            m=aim(g); dy=(m[2][0]-g['yaw']+math.pi)%(2*math.pi)-math.pi
            if needC and (abs(dy)>.36 or abs(m[2][1]-g['pit'])>.36): continue
            init.append(g)
    print('init',len(init),time.time()-t0,flush=True); pop=ev(init); n=0; print('first',time.time()-t0,flush=True)
    while time.time()-t0<sec:
        pop.sort(key=lambda x:-x[0]); 
        if n%3==0: print(n,round(time.time()-t0),[p[2]['score'] for p in pop[:5]],pop[0][2]['clr'][:3],pop[0][2]['tot'][:3],flush=True)
        pop=pop[:150]; w=max(.15,1-(time.time()-t0)/sec); pop+=ev([mut((random.choice(pop[:60]) if random.random()<.7 else random.choice(pop))[1],w) for _ in range(300)]); n+=1
    pop.sort(key=lambda x:-x[0]); pickle.dump(pop,open(out,'wb'))
    b=pop[0]; print(b[2]['score'],b[2]['same'],b[2]['clr'][:3],b[2]['tot'][:3]); print(b[1]); E=eye(b[1]['s'],b[1]['lat']); print('eye',E,'dist',[round(np.linalg.norm(PT[k].at(b[1][k][0])[0]+[0,b[1][k][1],0]-E)) for k in 'ABC'])
