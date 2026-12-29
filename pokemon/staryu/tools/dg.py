from final3 import *
D=pickle.load(open('D_P3y2.p','rb')); sp=getspot(5,.0814,0)
with mp.Pool(4) as p: H=list(set(sum(p.map(ps3,[(D,sp,5,382,392,s+50,8.) for s in range(4)],1),[])))
import collections; cc=collections.Counter()
for n,iv in H:
    c=load(D); s=D['sm']; pd=s; q=D['stars'][3]; x,z=q['x'],q['z']; r='ok'; mv=0
    for i in range(n):
        X.cstep(ct.byref(c),s,D['lat']); s=pd; pd=D['sR'] if any(a<=i<b for a,b in iv) else D['sm']; e=rail(c.blk,c.m,D['lat']); d=math.hypot(e[0]-x,e[2]-z)
        if d-19.8<500 and i<n-1: r='s3 at %d m%.2f'%(i//20*20,c.blk+c.m); r='s3 n%d i%d'%(n,i//30*30); break
        x+=19.8*(e[0]-x)/d; z+=19.8*(e[2]-z)/d
    if r=='ok' : r='ok n%d d%d'%(n,d)
    cc[r]+=1
for k,v in sorted(cc.items()): print(k,v)
