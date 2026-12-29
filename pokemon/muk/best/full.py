import sys,pickle,time,struct; sys.path[:0]=['/srv/bz','/tmp/m']
from biz import Biz
tag,fb,idx=sys.argv[1],sys.argv[2],int(sys.argv[3])
L=pickle.load(open(fb,'rb'))[idx]; o=L[2]; n,xs,ys=o[:3]; src=pickle.loads(pickle.load(open(sys.argv[4]+'.p','rb')))
f=lambda b: ' '.join({'C_Left':'C_Left'}.get(z,z) for z in b.split())
I=[('',0,0)]*6+([('',0,-80)]*2+[('',0,0)]*4)*4+[('',0,0)]*10+[('A',0,0),('',0,0),('A',0,0)]+[('',0,0)]*201
m=len(I); I+=[tuple(q) if not isinstance(q,str) else (q,0,0) for q in src[1]]; k=len(I)
I+=[('Z',xs[i],ys[i]) for i in range(n)]+[('Z A',0,0)]*3+[('Z',0,0)]*11
e=Biz(tag,secs=1700); t=time.time(); print('steps',len(I),'menu',m,'ride',k,flush=True)
ref=Biz(tag+'r'); ref.step(); ref.load('/srv/bz/w/n200.State')
for i,q in enumerate(I):
    e.step(*q)
    if i==m-1: print('at n200: T',e.w(0x80040CF4),ref.w(0x80040CF4),'seed',hex(e.w(0x80040F40)),hex(ref.w(0x80040F40)),flush=True); ref.load(src[0])
    if i==k-1: print('at ride end: T',e.w(0x80040CF4),ref.w(0x80040CF4),'seed',hex(e.w(0x80040F40)),hex(ref.w(0x80040F40)),flush=True)
    if i%4000==0: print(i,'%.0fs'%(time.time()-t),flush=True)
P=e.rd(0x800B0598,8*0x3a0); print('photo identical',o[-1] in P,[j for j in range(8) if P[j*0x3a0:(j+1)*0x3a0]==o[-1]]); e.save('/srv/bz/w/%s_shot.State'%tag); e.shot('/srv/bz/w/%s_shot.png'%tag); pickle.dump((I,o[-1]),open(tag+'.p','wb')); e.close(); ref.close(); print('done %.0fs'%(time.time()-t))
