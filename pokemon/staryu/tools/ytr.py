import sys
from live import *
from bot import *
X=pickle.load(open('X_f3.p','rb')); e=Biz('ytr',secs=100); e.step(); e.load('/srv/bz/w/P3z1.State'); T=[]
for k,(b,x,y) in enumerate(X['I'][:388]):
    e.step(b,x,y); c=st(e); g=cart(e); T.append((k-3,c['T'],c['blk']+c['p'],c['at'],c['eye'],e.rf(0x802D2828),[(q['beh'],q['x'],q['y'],q['z'],q['yaw'],q['at'],q['pf']) for q in pokes(e,(120,))]))
pickle.dump(T,open('ytr.p','wb')); e.close()
for t in T:
    if 205<=t[0]<=250 or 308<=t[0]<=325 or 345<=t[0]<=362:
        d={q[0]:q for q in t[6]}; k=2 if t[0]<=250 else 1; q=d[k]; print(t[0],[round(v,1) for v in q[1:4]],'yaw %.3f t%.1f %x'%(q[4]%6.2832,q[5],q[6]),'d %.0f'%math.hypot(q[1]-t[4][0],q[3]-t[4][2]),'phi %.2f'%(t[5]%6.283))
