# r3.py planfile tag [stop] : ride a plan in the game up to `stop` steps before the photo; compare; save
import sys,sr2; sys.modules['sr']=sr2
from feed import *
f,tag=sys.argv[1:3]; back=int(sys.argv[3]) if len(sys.argv)>3 else 0; n='_'.join(os.path.basename(f).split('_')[1:3]); r=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0
L,z=steps(w,r[1],r[2],r[3]); back=len(L)+back if back<0 else back; L=L[:len(L)-back]; ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
g=G('r3'+tag,100); g.load(n); t0=time.time(); i=0
while i<len(L) and time.time()-t0<80:
    m=min(len(L),i+80)
    ZE,j,note=feed(g,ZS[i],L[i:m],tag,40); i+=j
    if j<m-(i-j): print('stopped at',i,note[-3:]); break
    a,b=dsc(ZS[i]),gsc(g); print(i,P(ZS[i]),round(time.time()-t0),[(p[0]-q[0],p[1]-q[1],p[3]-q[3],round(p[4]-q[4],1)) for p,q in zip(a,b)],[x for x in note if len(x)==3 and x[1]=='throw'],flush=True)
LL=steps(w,r[1],r[2],r[3])[0]
for _ in range(6):
    if g.last<.02: break
    if g.step(bn(LL[i][0]),*LL[i][1:])==1: q=cpw(ZS[i]); wstep(q,*LL[i]); ZS.append(q); i+=1
back=len(LL)-i; L=LL[:i]; a,b=dsc(ZS[i]),gsc(g); print('back',back); open('st/back_%s'%tag,'w').write(str(back))
print('sim ',a,'\ngame',b); g.save(tag); Z_=cpw(ZS[i]); C.memmove(C.byref(Z_.c),C.byref(g.z),C.sizeof(g.z)); M=mons3(g); of=OFFW[Z_.c.blk]; V=sorted(range(3),key=lambda k:Z_.v[k].seq)
for k,m in zip(V,M):
    v=Z_.v[k]; v.x,v.y,v.z=m['x']-of[0],m['y'],m['z']-of[1]; v.yaw=m['yaw']; v.at=m['at']; a=AK[m['an']]
    if a!=v.an: print('fix',k,v.an,a); v.an=a; v.st={10:IDLE,11:WALK,12:APP,17:EAT}.get(a,IDLE); v.path=2 if a==17 else 0; v.turn=v.loops=v.endf=0; v.lt=1; v.tg=m and max(Z_.id[:],key=lambda q:q)
print('last err',g.last); open('st/w_%s.wb'%tag,'wb').write(bytes(Z_)); pickle.dump((n,r,L[:i]),open('st/plan_%s.p'%tag,'wb')); g.e.close()

# start for more searching from here
g2=None
import shutil; nm='%s_%d'%(tag,i); open('sp/%s.wb'%nm,'wb').write(bytes(Z_)); [shutil.copy('st/%s.%s'%(tag,e),'st/%s.%s'%(nm,e)) for e in('State','p')]
pickle.dump((n,r,LL[:i]),open('st/plan_%s.p'%nm,'wb'))
