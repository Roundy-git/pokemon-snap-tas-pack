from gfast import *; import time,json
A=json.loads(sys.argv[1]); seed=A['seed']; random.seed(seed); TL=A.get('t',50); mode=A.get('mode','free'); MT=A.get('mt',[.2,.99]); CPM=A.get('cp',1.)
TAU=2*math.pi; nK=len(KEYS)
SG=[.03,.1,3,.15,.03,.03,1.5,.3,.3,.3]
def rnd():
    mt=random.uniform(*MT); cp=random.choice([0,random.random()*CPM]); th=random.uniform(*A.get('th',[0,TAU])); E=eye(mt,cp,100); D=ring(th); m=min(D,key=lambda d:math.dist(d[:3],E))
    return [mt,cp,random.uniform(91,109),th,math.atan2(m[0]-E[0],m[2]-E[2])+random.uniform(-.25,.25),random.uniform(-.05,.2),random.randrange(43 if mode=='real' else nK)]+[random.uniform(0,TAU) for _ in range(3)]
def fix(p):
    if mode=='joe': p[8]=p[9]=0
    p[0]=min(MT[1],max(MT[0],p[0])); p[1]=min(CPM,max(0,p[1])); 
    if 'tw' in A: p[6]=min(A['tw'][1],max(A['tw'][0],p[6]))
    if 'kf' in A: p[8]=(A['kf']+.5)/3
    if 'th' in A: p[3]=min(A['th'][1],max(A['th'][0],p[3]))
    p[2]=min(109,max(91,p[2])); p[6]=min((KEYS.index((5,25.2))) if mode=='real' else nK-1,max(0,int(round(p[6])))); return p
def D_of(p):
    D=ring(p[3])
    for k in range(3):
        if mode=='free': D[k][3]=p[7+k]
        elif mode=='real':
            t=KEYS[p[6]][1]; sp=math.radians(9*max(0,min(40,round(t/.3)-1)))
            if p[7]<A.get('pj',.5)*TAU: kk=max(1,int(p[8]*3)); D=ring(math.radians(.5*kk)); y=[346.35,292.52,293.44]; H=[]
            else: kk=0; phi=math.pi/2+min(1,max(0,(p[9]%TAU)/TAU*1.1-.05))*math.pi/2; return [d[:3]+[p[3]+k*TAU/3+phi+sp] for k,d in enumerate(D)]
            for i in range(3):
                h=y[i]
                for q in range(1,kk+1):
                    tg=.5*q+120*i+90; dl=(tg-h+180)%360-180; h+=max(-4,min(4,dl))
                H.append(math.radians(h)+sp)
            return [d[:3]+[h] for d,h in zip(D,H)]
        elif mode in('jc','ja'):
            t=KEYS[p[6]][1]; c=max(0,int(round(t/.3))-1)+(A.get('c0',24) if mode=='jc' and KEYS[p[6]][0]==6 else A.get('c5',0)); th=.5*(c if mode=='ja' else 1); n=int((p[7]%TAU)/TAU*40) if mode=='jc' else 0; D=ring(math.radians(th))
            for i in range(3):
                h=[350.35,288.52,297.44][i]+9*n if mode=='jc' else [346.35,292.52,293.44][i]
                for q in range(1,c+1):
                    tg=(.5*q+90 if mode=='ja' else 180.5)+120*i; dl=(tg-h+180)%360-180; h+=max(-4,min(4,dl))
                D[i][3]=math.radians(h)
            return D
        elif mode=='sym': D[k][3]=p[3]+k*TAU/3+p[7]       # synchronised: same offset from own ring angle
        elif mode=='joe': D[k][3]=p[7]+[0,-1.079,-.924][k]  # offsets in Roundy's photo
    return D
def f(p):
    E=eye(p[0],p[1],p[2]); D=D_of(p); o=feval(E,p[4],p[5],p[6],D); s=score(o,D,p[4]); return s[1],s[0],p,o
conv=lambda p:list(p)
if __name__=='__main__':
    t0=time.time(); n=0; isl=[]
    while time.time()-t0<TL:
        # restart islands
        pop=[]
        if A.get('seeds'):
            for sf in A['seeds']:
                for i in pickle.load(open(sf,'rb'))[::3]: pop.append(f(fix(conv(i[2]))))
            random.shuffle(pop); pop=pop[:A.get('ns',25)]
        pop=sorted(pop+[f(fix(rnd())) for _ in range(A.get('init',1500))],key=lambda x:-x[0])[:60]; ti=time.time()
        while time.time()-ti<A.get('ti',8):
            for _ in range(200):
                a=random.choice(pop[:max(3,int(len(pop)*random.random()))])[2]; s=10**random.uniform(-2,0)
                if random.random()<.35:
                    b,c=random.sample(pop,2); g=random.uniform(.2,.9); q=fix([x+g*(y-z) for x,y,z in zip(a,b[2],c[2])])
                else: q=fix([x+random.gauss(0,g*s) if random.random()<.5 else x for x,g in zip(a,SG)])
                v=f(q); n+=1
                if v[0]>pop[-1][0]: pop[-1]=v; pop.sort(key=lambda x:-x[0])
        isl+=pop[:10]
    isl.sort(key=lambda x:-x[0]); pickle.dump(isl,open(f"/tmp/w/go_{A['tag']}_{seed}.p",'wb')); print(A['tag'],seed,n)
    for i in isl[::10][:6]: print(round(i[0]),i[1],[round(float(x),3) for x in i[2]],KEYS[i[2][6]],i[3][:,3].tolist(),i[3][:,2].tolist())
