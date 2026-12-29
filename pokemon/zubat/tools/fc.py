import r1; from w2 import *
import io,contextlib
# final aim: one state just after the throw, then one smooth push. tag file hl lw  SECS  yaw,syaw pitch,spitch
tag,f,hl,lw,SEC=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]); D=[tuple(map(float,q.split(','))) for q in sys.argv[6:8]]
S='V6_3_32_6'; x=[x for x in sorted(pickle.load(open(f,'rb')),key=lambda x:-x[0][1]) if abs(x[2][0]['HL'][2]-hl)<1 and abs(x[2][0]['LOW'][2]-lw)<1][0]; a=x[1]
e=start('fa'+tag,S); e.zub=lambda:{}; TPH=4036; t0=time.time()
class Stop(Exception): pass
og=e.go; st={'z':0}
def go(b='',n=1,*k):
    if b=='Z': raise Stop
    r=og(b,n,*k)
    if b=='Z' and st['z']==0: raise Stop
    if b=='Z':
        st['z']+=1
        if st['z']==4: raise Stop
    return r
e.go=go
try: run(e,S,a[0],a[1],a[2],a[3],TPH,a[5],a[6],v=0)
except Stop: pass
e.go=og; e.save('/srv/bz/w/fa%s.State'%tag); L0=list(e.log); n=0
while T(e)<TPH: og('Z',2); n+=1
lo(e,'fa'+tag); print('steps',n,'T',T(e),[round(v,4) for v in ang(cam(e))],flush=True)
w=np.sin(np.pi*(np.arange(n)+.5)/n)**2; w[-2:]=0
def seq(tot):
    if abs(tot)<8: return [0]*n
    for m in range(min(n-2,14),1,-1):   # as long a push as the stick deadzone lets us
        w=np.sin(np.pi*(np.arange(m)+1)/(m+1)); w/=w.sum(); s=np.round(np.abs(tot)*w).astype(int)
        if s.min()>=8: break
    else: s=np.array([abs(int(tot))//2,abs(int(tot))-abs(int(tot))//2]); m=2
    s[m//2]+=abs(int(round(tot)))-s.sum(); s=(s*int(math.copysign(1,tot))).tolist(); return [0]*(n-len(s)-1)+s+[0]
def fin(tx,ty):
    lo(e,'fa'+tag); X,Y=seq(tx),seq(ty)
    for i in range(n): e.go('Z',2,X[i],Y[i])
    c=ang(cam(e)); t=T(e); e.go('Z A',2); e.go('Z',10); return photo_rec(e),c,t,(X,Y),list(e.log)
r,c0,t,_,_=fin(0,0); r,c1,_,_,_=fin(-60,-120); gx=(c1[0]-c0[0])/-60; gy=(c1[1]-c0[1])/-120; print('rest',c0,'T',t,'gain',gx,gy,flush=True)
rng=np.random.default_rng(sum(map(ord,tag))); rs=[]
while time.time()-t0<SEC:
    y,p=[c+s*rng.uniform(-1,1) for c,s in D]; r,c,t,sq,l=fin(round((y-c0[0])/gx),round((p-c0[1])/gy)); rs.append((r,(y,p),ang(struct.unpack('>6f',r[8:32])),sq,L0+l))
e.close(); from oracle import prun
o=sorted(zip(prun([x[0] for x in rs],n=1),rs),key=lambda q:-q[0]['score'])
for q,x in o[:9]: print(q['score'],q['same'],'want',[round(v,4) for v in x[1]],'got',[round(v,4) for v in x[2]],q['clr'][:3],x[3] if q is o[0][0] else '')
print(len(rs)); pickle.dump(o,open('fa_%s.p'%tag,'wb'))
