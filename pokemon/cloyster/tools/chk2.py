from B import *
from join import chain
w=int(sys.argv[1]); b=pickle.load(open('shots/F5310_1_y_-1_9_10_10_151.p','rb'))[2]; r,o,seg=chain('OAK3'); L=pickle.load(open('st/A1.root','rb')); e=Biz('ck%d'%w,secs=116)
Y=[('',0,0)]*w+list(L); mk=[(len(Y),'A1')]
for n,p,k in reversed(seg): Y+=list(pickle.load(open('st/%s.p'%n,'rb'))[0]); mk.append((len(Y),n))
D=dict(mk)
for i,x in enumerate(Y):
    e.step(*x)
    if i+1 in D and D[i+1] in('A1','B1_106_161','D3_106_161_116','Zy1'): c=cart(e); print(w,D[i+1],e.w(0x80040CF4),c['blk']+c['p'],c['lat'],hex(e.w(0x80040F40)),flush=True)
    if i>=mk[4][0]+33: break
P=e.rd(0x800B0598,0x3a0); print(w,'photo same',P[:32]==b[:32],sorted(P[32+24*i:56+24*i] for i in range(3))==sorted(b[32+24*i:56+24*i] for i in range(3)),flush=True); e.close()
