# first ball at G3 from the forward view (dir 2) near p .95-1.0; stalls between dir 1 and 2 until a hit moment with the right facing comes up
from p6 import *; import random
src,tag,seed,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); NT=int(sys.argv[5]) if len(sys.argv)>5 else 24; t=time.time(); random.seed(seed); D=0x80382BFC
W_=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def F3i(x,z,y): cd=math.atan2(-522-x,3790-z); e=abs(W_(y-cd)); return F3(x,z,cd)-(0 if e<.2 else (e-.2)*2000)
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=False; c.load(pickle.load(open(src+'.p','rb'))); S0=c.save('s0'); n0=len(c.ev); p=P5(c,W=300,H=10,skill=.9,nmax=1); nt=0; cnt={}
def tn(b,R=0):
    T0=c.T()
    while c.T()<T0+16: c.step((b if c.T()<T0+2 else '')+(' R' if c.T()<T0+R else ''),raw=True)
def best12():
    p.Tend={1:20340,2:20340,3:c.T()-1}; p.W=500; p.H=20; p.plan(); p.W=300; p.H=10; return p.best
def C(k): cnt[k]=cnt.get(k,0)+1
while time.time()-t<lim:
    c.load(S0); nt+=1; ok=0
    for k in range(NT):
        d=c.e.w(D); b='C_Right' if d in(0,1) else 'C_Left'
        tn(b,random.choice((0,0,2,16))); s=c.st[3]
        if s[0]>1 or c.p()>1.03: break
        if c.e.w(D)!=2: continue
        T=c.T(); td,ps=p.cur(3); ps=tuple(map(float,ps)); O=[]
        # still standing right: hit it before it decides
        if s[0]==0 and td-T>56 and F3i(*ps)>-32: O.append((F3i(*ps)+5,T+52,'stand'))
        if s[0]==1:   # hit on the current walk
            st=(float(s[3]),float(s[4]),float(s[5])); q=c.pose(3); e=T-s[2]+1; ch=min(range(3),key=lambda ch:math.hypot(*(np.array(c.w[3].walk(st,ch,min(max(e,1),144))[1][:2])-np.array(q[:2]))))
            for n in range(e+48,min(144,e+80),2): k_,v=c.w[3].walk(st,ch,n); O.append((F3i(*map(float,v)),s[2]+n,'cur'))
        for ch in range(3):
            for n in range(3,80,2):
                if 48<=td+n-T<=80: O.append((F3i(*map(float,c.w[3].walk(ps,ch,n)[1])),td+n,'next%d'%ch))
        O.sort(key=lambda o:-o[0])
        if O and O[0][0]>-32: ok=1; break
    if not ok: C('no'); continue
    T1=c.T(); p1=c.p(); r=shoot(c,p,3,verbose=0,tmin=O[0][1],maxn=70)
    if not r: C('nothrow'); continue
    while c.T()<r+3: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; q=c.pose(3); f=F3i(*q)
    if not h: C('miss'); continue
    C('hit '+O[0][2])
    e2=p.cur(2)[1]
    if F2N(*e2)<-24: C('g2 left'); continue
    if f>-60: print(nt,'F3i %.0f'%f,[round(v,2) for v in q],'hit',h[0][0],'plan',O[0],{k:round(v) for k,v in best12().items()},info(c),'%.0fs'%(time.time()-t),flush=True); pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
print('tries',nt,cnt); c.e.close()
