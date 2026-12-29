# live optimiser: args tag seed seconds json{mt,cp,anims,start,sig}
from fast import *; import time,json
from emu import Emu
tag,seed,TL=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); A=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
random.seed(seed); P=[(1137,1463),(1334,1488),(1355.6,983)]; AM={0:19.9,1:49,3:17.4}; MT=A.get('mt',[3.45,4.6]); AN=A.get('an',[0,1,3])
def rnd():
    while 1:
        mt=random.uniform(*MT); cp=random.random(); E=eye(mt,cp); k=random.randrange(3); d=math.hypot(P[k][0]-E[0],P[k][1]-E[2])
        if 180<d<650:
            an=random.choice(AN); return (mt,cp,math.atan2(P[k][0]-E[0],P[k][1]-E[2])+random.uniform(-.28,.28),math.atan2(480-E[1],d)+random.uniform(-.2,.15),an,random.uniform(0,AM[an]))
SG=(.006,.04,.03,.02,0,1.5)
AM={0:19.5,1:69.3,3:24.5}; SX={0:.65,1:.7,3:.7}
def fix(p): return (p[0],min(1,max(0,p[1])),p[2],p[3],p[4],round(min(AM[p[4]],max(0,p[5]))/SX[p[4]])*SX[p[4]])
CPF=A.get('cpf')
_fx=fix
def fix(p):
    p=_fx(p)
    if CPF: p=(p[0],min(CPF,key=lambda c:abs(c-p[1])))+p[2:]
    if A.get('odd'): k=int(round(p[5]/.65)); k=k if k&1 else (k+1 if random.random()<.5 or k==0 else k-1); p=p[:5]+(k*.65,)
    return p
def mut(p):
    s=A.get('s',1)*10**random.uniform(-2.2,0); m=[x+random.gauss(0,g*s) if (random.random()<.6) else x for x,g in zip(p,SG)]; m[4]=p[4]; return fix(m)
class S: pass
st=S(); pop=[]; st.n=0; best=[]; ALL=[]; BN=100
if A.get('uni'):
    U=pickle.load(open('/tmp/w/uni.p','rb')); U=U[:A.get('n',300)]; random.shuffle(U); seeds=[fix(tuple(q[1])) for q in U[:90]]
elif A.get('ver'):
    Z=pickle.load(open('/tmp/w/'+A['ver'],'rb')); seeds=[topar(q[2]) if A['ver'][:2]=='ga' else topar(q[3]) for q in Z[:A.get('n',80)]]
elif A.get('start'): seeds=[tuple(x) for x in A['start']]
else: seeds=None
def gen():
    if seeds and st.n==0: return (seeds*BN)[:len(seeds)]+[mut(random.choice(seeds)) for _ in range(max(0,BN-len(seeds)))]
    if not seeds and st.n<A.get('init',700): return [rnd() for _ in range(BN)]
    out=[]
    for _ in range(BN):
        q=random.choice(pop[:max(4,int(len(pop)*random.random()**1.5))])[1]
        if random.random()<.35:
            a,b=random.sample(pop,2)
            if a[1][4]==b[1][4]==q[4]: f=random.uniform(.2,.9); out.append(fix(tuple(x+f*(y-z) for x,y,z in zip(q,a[1],b[1]))[:4]+(q[4],q[5]+f*(a[1][5]-b[1][5])))); continue
        out.append(mut(q))
    return out
e=Emu('/tmp/w/snap.z64',tag); import shutil; shutil.copy('/tmp/w/stub.st',e.R+'state/'); t0=time.time()
def feed():
    st.cur=gen()
    for i,p in enumerate(st.cur): e.wr(0x80510000+i*0x3a0,photo(*p))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,len(st.cur))
def cb(e):
    global pop
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==len(st.cur):
        for i,p in enumerate(st.cur):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); v,s=val(r)
            f=v if r['score']>3000 and abs(v-r['score'])<30 else r['score']; pop.append((max(f,r['score']-6)+ (r['score']>=max([4600]+[b[0] for b in best]))*0,p,r['score'],r['same'],r['clr'][:5],r['tot'][:5])); ALL.append((r['score'],r['same'],p))
        st.n+=len(st.cur)
        # crowding: keep distinct regions early
        pop.sort(key=lambda x:-x[0]); keep=[]; cnt={}
        for q in pop:
            c=(int(q[1][0]*40),int(q[1][1]*5),q[1][4]); 
            if cnt.get(c,0)<A.get('crowd',12): keep.append(q); cnt[c]=cnt.get(c,0)+1
            if len(keep)>=A.get('pop',80): break
        pop=keep
        if time.time()-t0>TL: e.stop(); return
        feed()
e.run(cb); pickle.dump((pop,ALL),open(f'/tmp/w/evo_{tag}.p','wb')); T=sorted(ALL,key=lambda a:-a[0]); print(tag,st.n,'frames',e.f,'best',T[0][0],[sum(a[0]==v for a in ALL) for v in range(4860,5000,10)])
for q in sorted(pop,key=lambda q:-q[2])[:5]: print(q[2],q[3],[round(float(x),4) for x in q[1]],q[4],q[5])
