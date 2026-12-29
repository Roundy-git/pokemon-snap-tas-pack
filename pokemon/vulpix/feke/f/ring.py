# ring.py seed secs mode per : ceiling with positions the apples can make. G1 one apple, all three 'hit' by gas; G2 same, each own spot; W two eating + one knocked over; G1e: one apple all eating(>=333)
import sys; sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],sys.argv[3],'.02','.42',sys.argv[4]]
src=open('/srv/v/ceil2.py').read().split("if __name__=='__main__'")[0].split('def build(st)')[0]; exec(src)
HIT=[round(.5*k,1) for k in range(1,30)]; EAT=[float(k) for k in range(0,54,3)]; LOW=[(4,float(t)) for t in range(3,52,3)]+[(5,0.),(5,5.)]+[(6,float(t)) for t in range(0,45,3)]
poses([(37,3,t) for t in HIT]+[(37,7,t) for t in EAT]+[(37,*q) for q in LOW],'volcano')
RUN=[float(k) for k in range(0,37,4)]
# state: eye, v, ap (apple), th[3], r[3], (own spots: p,y), a[3]
def fix(st):
    if mode=='W2':
        st['p']=[(st['ap'][0]+st['r'][i]*math.sin(st['th'][i]),st['ap'][1]+st['r'][i]*math.cos(st['th'][i])) for i in (0,1)]+[st['p'][2]]; st['y']=[(st['th'][i]+math.pi)%6.2832 for i in (0,1)]+[st['y'][2]]
    if mode[0]=='R': st['y']=[math.atan2(st['ap'][0]-q[0],st['ap'][1]-q[1])%6.2832 for q in st['p']]
    if mode[:2]=='G1' or mode[0]=='T':
        st['p']=[(st['ap'][0]+st['r'][i]*math.sin(st['th'][i]),st['ap'][1]+st['r'][i]*math.cos(st['th'][i])) for i in range(3)]; st['y']=[(st['th'][i]+math.pi)%6.2832 for i in range(3)]
    return st
def build(st):
    ms=[dict(id=37,anim=st['a'][i][0],time=st['a'][i][1],pos=(st['p'][i][0],gh(*st['p'][i]),st['p'][i][1]),yaw=st['y'][i],pose=POSE.get(st['a'][i][0],0)) for i in range(3)]
    s,m=compose('volcano',BL,ms,(0,0,0)); prep(s); return s,m
def val(c,t): return 0. if c<4 or not t else min(1,c/t)*(200+800*(min(c,768)-4)/764)
def obj(st,s,m):
    r=fast(s,st['eye'],at_of(st['eye'],*st['v']),m); v=[val(r.clr[i],r.tot[i]) for i in range(3)]; p=st['p'][0]
    if st['a'][0][0]==7: pp=1000
    else:
        d=abs((st['y'][0]-st['v'][0]-math.pi+math.pi)%(2*math.pi)-math.pi)*57.29578; pp=1000 if d<15 or 90<=d<105 else 1000-min(250,15*min(abs(d-15),abs(d-90),abs(d-105)))
        pp=min(pp,r.posepts) if r.idx==0 and r.posepts<1000 and pp>990 else pp
    x=2*v[0]+2*pp+v[1]+v[2]-(0 if r.idx==0 and r.framed else 300)
    for i in range(3):
        if st['a'][i][0]==7 and mode!='P':
            q=st['p'][i]; x-=max(0,333-math.dist((st['eye'][0],st['eye'][1]-100,st['eye'][2]),(q[0],gh(*q),q[1])))*8
    if mode!='P':
        for i,j in((0,1),(0,2),(1,2)): x-=max(0,101-math.dist(st['p'][i],st['p'][j]))*12
    return x,r
def pick(): r=rg.random(); return LOW[rg.integers(len(LOW))] if r<.45 else (3,HIT[rg.integers(len(HIT))]) if r<.75 or mode=='P' else (7,EAT[rg.integers(len(EAT))])
def new():
    e=E[rg.integers(len(E))][:3]; y=rg.uniform(0,6.28); d=rg.uniform(250,360); dp=(math.sin(y),math.cos(y)); rt=(-math.cos(y),math.sin(y)); j=lambda s:rg.normal(0,s)
    P=lambda u,w:(e[0]+u*rt[0]+w*dp[0],e[2]+u*rt[1]+w*dp[1]); f=1 if rg.random()<.5 else -1; side=rg.choice([0,1,-1])*1.65; c=P(0,d)
    y0=(y+math.pi+side+j(.08))%6.2832; lo=rg.random()<.5
    st=dict(eye=tuple(e),v=angles(e,(c[0],gh(*c)+50,c[1])),ap=P(j(30),d+j(20)),th=[(y0+math.pi)%6.2832]+[rg.uniform(0,6.28) for _ in range(2)],r=[50.]*3,p=[P(f*(50+j(25)),d+j(20)),P(-f*(60+j(25)),d+20+j(30)),P(-f*(5+j(40)),d+(-75 if lo else 70)+j(25))],y=[y0]+[rg.uniform(0,6.28) for _ in range(2)])
    t=HIT[rg.integers(len(HIT))]; e_=lambda:(7,EAT[rg.integers(len(EAT))])
    st['a']=[(2,RUN[rg.integers(10)])]*3 if mode=='Rr' else [(3,t)]*3 if mode=='Rh' else [(3,t)]*3 if mode in('G1','G2','TH') else [e_(),e_(),LOW[rg.integers(len(LOW))]] if mode in('W','TW','W2') else [e_()]*3 if mode in('G1e','TE') else [e_() if mode=='P' or rg.random()<.6 else (3,t)]+[pick() for _ in range(2)]
    if mode[0]=='T': a0=rg.uniform(0,6.28); st['th']=[a0,a0+2.094,a0+4.189]; st['r']=[60.]*3
    if mode[0]=='R': D=rg.uniform(60,500); st['ap']=(st['p'][0][0]+D*math.sin(y0),st['p'][0][1]+D*math.cos(y0))
    if mode=='W2': a0=rg.uniform(0,6.28); st['th']=[a0,a0+rg.uniform(2,4.28),0]; st['r']=[55.]*3; st['p'][2]=(st['ap'][0]-dp[0]*110+j(50)*rt[0],st['ap'][1]-dp[1]*110+j(50)*rt[1])
    if mode in 'WXP': st['y'][0]=rg.uniform(0,6.28)
    return fix(st)
def run(t1,c=None,Te0=45):
    if c is None:
        L=[]
        for _ in range(40): c=new(); s,m=build(c); L.append((obj(c,s,m)[0],c))
        v,c=max(L,key=lambda q:q[0])
    s,m=build(c); v=obj(c,s,m)[0]; b=(v,c); t0=time.time(); lt=None; fa=0
    while time.time()<t1:
        f=(time.time()-t0)/(t1-t0); Te=Te0*(1-f)**2+3; k=dict(c); r=rg.random(); sz=(1-.93*f)*(Te0/45)**.5; mv=[]; rb=False
        if r<.3: k['v']=(c['v'][0]+rg.normal(0,.06*sz),c['v'][1]+rg.normal(0,.06*sz))
        elif r<.42:
            d=((E[:,:3]-np.array(c['eye']))**2).sum(1); o=np.argsort(d)[:int(5+80*sz)]; e=tuple(E[o[rg.integers(len(o))]][:3]); de=[e[j]-c['eye'][j] for j in range(3)]; k['eye']=e
            if rg.random()<.7: k['p']=[(x+de[0],z+de[2]) for x,z in c['p']]; k['ap']=(c['ap'][0]+de[0],c['ap'][1]+de[2]); mv=[0,1,2]
        elif r<.5:
            if mode=='Rr': k['a']=[(2,RUN[rg.integers(10)])]*3
            elif mode in('G1','G2','TH','Rh'): k['a']=[(3,float(np.clip(c['a'][0][1]+rg.choice([-1.5,-1,-.5,.5,1,1.5]),.5,14.5)))]*3
            elif mode in('W','TW','W2'):
                i=int(rg.integers(3)); k['a']=list(c['a']); k['a'][i]=LOW[rg.integers(len(LOW))] if i==2 else (7,EAT[rg.integers(len(EAT))])
            elif mode in('X','P'):
                i=int(rg.integers(3)); k['a']=list(c['a']); k['a'][i]=pick() if i else ((7,EAT[rg.integers(len(EAT))]) if mode=='P' or rg.random()<.5 else (3,HIT[rg.integers(len(HIT))]))
            else: k['a']=[(7,EAT[rg.integers(len(EAT))])]*3
            rb=True
        elif mode=='W2' and r<.75:
            if r<.62: k['ap']=(c['ap'][0]+rg.normal(0,25*sz),c['ap'][1]+rg.normal(0,25*sz)); mv=[0,1]
            else: i=int(rg.integers(2)); k['th']=list(c['th']); k['th'][i]+=rg.normal(0,.5*sz); k['r']=list(c['r']); k['r'][i]=float(rg.uniform(44.8,60)); mv=[i]
        elif mode[:2]=='G1' or mode[0]=='T':
            if r<.7: k['ap']=(c['ap'][0]+rg.normal(0,25*sz),c['ap'][1]+rg.normal(0,25*sz)); mv=[0,1,2]
            else: i=int(rg.integers(3)); k['th']=list(c['th']); k['th'][i]+=rg.normal(0,.6*sz); k['r']=list(c['r']); k['r'][i]=float(rg.uniform(44.8,75 if mode[0]=='T' else 55.2)); mv=[i]
        else:
            i=2 if mode=='W2' else int(rg.integers(3))
            if r<(.88 if mode=='W2' else .77): k['p']=list(c['p']); k['p'][i]=(c['p'][i][0]+rg.normal(0,30*sz),c['p'][i][1]+rg.normal(0,30*sz)); mv=[i]
            elif mode[0]=='R': k['ap']=(c['ap'][0]+rg.normal(0,60*sz),c['ap'][1]+rg.normal(0,60*sz)); mv=[0,1,2]
            else: k['y']=list(c['y']); k['y'][i]=(c['y'][i]+rg.normal(0,.6*sz))%6.2832; mv=[i]
        fix(k)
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
def show(c):
    s,m=build(c); r=obj(c,s,m)[1]; w=lambda i:round(math.degrees((c['y'][i]-c['v'][0])%(2*math.pi)-math.pi))
    print(mode,r.total,'size',r.size,'pose',r.posepts,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'turn',[w(i) for i in range(3)],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],'pit',round(c['v'][1],2),'eye',[round(x) for x in c['eye']],'gnd',round(gh(*c['p'][0])),flush=True); return r.total
if __name__=='__main__':
    end=time.time()+secs; O=[]
    while time.time()<end-per*2.2: O.append(run(time.time()+per)); 
    O.sort(key=lambda q:-q[0])
    for v,c in O[:2]:
        v,c=run(min(end,time.time()+per),c,12); O.append((show(c),c))
    pickle.dump(O,open('/srv/v/ring_%s_%d.p'%(mode,seed),'wb'))
