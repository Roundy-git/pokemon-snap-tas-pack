# pl.py seed secs mode H  : free placement ceiling. mode F free yaw / G all face one apple. H least ground distance
from cm import *
sd,secs,mode,H=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3],float(sys.argv[4]); JR=sys.argv[5] if len(sys.argv)>5 else 'any'   # any | j2 (two jumping) 
SEPR=180.
E=RD[(RD[:,3]>.12)&(RD[:,3]<.58)&(RD[:,4]<.4)]; r=np.random.default_rng(sd)
CELL=sorted({(int(round(e[0]/200)*200),100,int(round(e[2]/200)*200)) for e in E}); setcells(CELL)
TE=[float(t) for t in range(176)]; TR=[float(t) for t in range(0,80,2)]
def cen(s,k):
    x,z=s['p'][k]; a,t=s['a'][k]; return x+2.5*math.sin(s['y'][k]),grd(1,x,z)[1]+44+(.1*EY[int(t)] if a==9 else 0),z+2.5*math.cos(s['y'][k])
def fix(s):
    if mode=='G':
        for k in range(3): s['y'][k]=math.atan2(s['ap'][0]-s['p'][k][0],s['ap'][1]-s['p'][k][1])
def geo(s):
    fix(s)
    for k in range(3):
        if grd(1,*s['p'][k])[0]: return False
        if mode=='G':
            d=math.dist(s['p'][k],s['ap'])
            if s['a'][k][0]==9 and not 66<=d<=150 or s['a'][k][0]==4 and d<70: return False
    c=[cen(s,k) for k in range(3)]
    for k in range(3):
        for j in range(k):
            if math.dist(c[k],c[j])<SEPR-.5 or math.dist(s['p'][k],s['p'][j])<(H if s['a'][k][0]==s['a'][j][0]==9 else 90): return False
    if JR=='j2' and not all(s['a'][k][0]==9 and 92<=s['a'][k][1]<=114 for k in(0,1)): return False
    return True
C_={}
def ev(s,raw=False):
    e=E[s['e']]; eye=(float(e[0]),100+s['b'],float(e[2]))
    if min(math.dist((e[0],e[2]),p) for p in s['p'])<200: return 0
    M=[dict(id=1,anim=a,time=float(t),pose=99 if a==9 else 0,pos=(x,grd(1,x,z)[1],z),yaw=y%6.283185) for (a,t),(x,z),y in zip(s['a'],s['p'],s['y'])]
    key=(tuple(s['a']),min(CELLS,key=lambda c:math.dist(c,eye)))
    if C_.get('k')!=key: C_['k']=key; C_['v']=compose('river',1,M,eye)
    sc,m=C_['v']
    for k,x in enumerate(M): move(sc,m,k,x['pos'],x['yaw'])
    q=fast(sc,eye,at_of(eye,s['w'],s['t']),m)
    if raw: return q,M,eye
    return q.total+sum(min(1,q.clr[i]/768)*q.clr[i]/max(1,q.tot[i])*9 for i in range(3))
def rt(k):
    if JR=='j2' and k<2: return (9,float(r.integers(92,115)))
    if r.random()<.75 or k==0: return (9,float(r.integers(92,115)) if r.random()<.5 else float(r.integers(176)))
    return (4,float(r.choice(TR)))
def new():
    while 1:
        i=int(r.integers(len(E))); e=E[i]; w=r.uniform(-3.14,3.14); d=r.uniform(250,480); x,z=e[0]+math.sin(w)*d,e[2]+math.cos(w)*d; P=[(x,z)]
        for _ in(1,2): a=w+r.uniform(-1.8,1.8); f=r.uniform(182,215); P.append((x+math.sin(a)*f,z+math.cos(a)*f))
        ap=(x+r.uniform(-110,110),z+r.uniform(-110,110)); s=dict(e=i,b=r.uniform(-14,14),p=P,ap=ap,w=w,t=0.,y=list(r.uniform(0,6.28,3)),a=[rt(k) for k in range(3)]); s['t']=math.atan2(grd(1,x,z)[1]+60+(60 if 95<s['a'][0][1]<112 else 0)-100-s['b'],d)
        if geo(s): return s
t0=time.time(); B=[]; N=6000
while time.time()-t0<secs:
    v,_,s=max(((ev(s),i,s) for i,s in enumerate(new() for _ in range(40))),key=lambda q:q[:2]); bv,bs=v,s
    for it in range(N):
        if time.time()-t0>secs: break
        f=1-it/N; g=.08+f; n=dict(s,a=list(s['a']),y=list(s['y']),p=list(s['p'])); c=r.random()
        if c<.2: n['w']+=r.normal()*.05*g; n['t']+=r.normal()*.05*g
        elif c<.42: k=r.integers(3); n['p'][k]=(n['p'][k][0]+r.normal()*25*g,n['p'][k][1]+r.normal()*25*g)
        elif c<.52:
            dx,dz=r.normal(size=2)*25*g; n['p']=[(p[0]+dx,p[1]+dz) for p in n['p']]; n['ap']=(n['ap'][0]+dx,n['ap'][1]+dz)
        elif c<.62:
            if mode=='G': n['ap']=(n['ap'][0]+r.normal()*25*g,n['ap'][1]+r.normal()*25*g)
            else: k=r.integers(3); n['y'][k]+=r.normal()*.8*g
        elif c<.68:  # turn the group about its middle
            q=r.normal()*.2*g; cx,cz=np.mean(n['p'],0); R_=lambda p:(cx+(p[0]-cx)*math.cos(q)+(p[1]-cz)*math.sin(q),cz-(p[0]-cx)*math.sin(q)+(p[1]-cz)*math.cos(q)); n['p']=[R_(p) for p in n['p']]; n['ap']=R_(n['ap']); n['y']=[y+q for y in n['y']]
        elif c<.82:
            k=int(r.integers(3)); a,t=n['a'][k]; n['a'][k]=rt(k) if r.random()<.25 else (a,float((t+r.integers(-3,4)*(2 if a==4 else 1))%(176 if a==9 else 80)))
        else: n['e']=int(np.clip(n['e']+r.integers(-6,7),0,len(E)-1)); n['b']=float(np.clip(n['b']+r.normal()*8*g,-14.5,14.5))
        if not geo(n): continue
        v2=ev(n)
        if v2>=v or r.random()<math.exp((v2-v)/(60*f+2)): v,s=v2,n
        if v>bv: bv,bs=v,s
    B.append((bv,bs))
B.sort(key=lambda q:-q[0]); pickle.dump(B,open('pl_%s%g%s_%d.p'%(mode,H,JR,sd),'wb'))
for v,s in B[:2]:
    q,M,eye=ev(s,True); print(mode,H,JR,q.total,'size',q.size,'same',q.same,list(q.clr)[:3],list(q.tot)[:3],s['a'],'m%.3f'%E[s['e']][3],[tuple(np.round(p).astype(int)) for p in s['p']],'d',[round(math.dist(p,(eye[0],eye[2]))) for p in s['p']],'n',len(B),flush=True)
