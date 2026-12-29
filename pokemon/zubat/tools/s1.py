from ph1 import *
# stage 1: two red-dot photos with still camera, then R through to block 3 p>=.80. args T1 T2 d
S0=pickle.load(open('s0.p','rb')); ZT={}
for x in S0:
    for z in x[5]: ZT[(z['beh'],x[1])]=(z['x'],z['y'],z['z'])
EY={x[1]:x[4][:3] for x in S0 if x[4]}
near=lambda d,T:d[min(d,key=lambda t:abs(t-T))]
def aimat(b,T): 
    p=ZT[min((k for k in ZT if k[0]==b),key=lambda k:abs(k[1]-T))]; E=near(EY,T); d=[p[i]-E[i]+(30 if i==1 else 0) for i in range(3)]; return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
T1,T2=int(sys.argv[1]),int(sys.argv[2]); go=len(sys.argv)>3; e=Biz('s1_%d'%T1,secs=900); e.step(); e.load('/srv/bz/w/start.State'); e.log=[]; e.step()
DD=int(os.environ.get('DD','4')); A=[0,0]; fl=0; done=0; G=[aimat(1,T1),aimat(2,T2)]; print(G,flush=True)
def move(cur,err,g,mx=45,sl=3):
    w=err/g; s=math.copysign(math.sqrt(2*sl*abs(w))*.55,w); s=max(-mx,min(mx,s)); s=cur+max(-sl,min(sl,s-cur)); return s
out=lambda v:0 if abs(v)<4 else int(round(v)) if abs(v)>=8 else int(math.copysign(8,v))
sh=[]
while 1:
    T=e.w(0x80040CF4); k=0 if T<T1+9 else 1; y,p=ang(cam(e)); g=G[k]; A[0]=move(A[0],-wrap(g[0]-y),.0003125); A[1]=move(A[1],g[1]-p,.0001875)
    if abs(g[0]-y)<.002: A[0]=0
    if abs(g[1]-p)<.002: A[1]=0
    if T>T2+12: break
    b='Z' if T>=300 else ''
    if T in(T1+4,T1+5,T2+DD,T2+DD+1): b='Z A'
    e.step(b,out(A[0]) if b else 0,out(A[1]) if b else 0); f=e.w(0x8033E138)
    if f!=fl: print('FLAG',hex(f),'T',T,flush=True); fl=f
    if T2-4<=T<=T2+14:
        e.shot('/srv/bz/w/t%d.png'%T); print(T,b if 'b' in dir() else '',round(wrap(g[0]-y),4),round(g[1]-p,4))
if go and fl>>30==3:
    while 1:
        b=e.w(0x80366BAC); bi=e.w(b); q=e.rf(0x80366BA4); T=e.w(0x80040CF4)
        if bi==3 and q>=.78: break
        e.step('R')
    e.save('/srv/bz/w/b78.State'); print('b78 T',T,'n',len(e.log)); pickle.dump(e.log,open('b78.log','wb'))
e.close()
