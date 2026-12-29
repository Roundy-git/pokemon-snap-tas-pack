from bot import *
from cs import *
import k4
src,out,f=sys.argv[1],sys.argv[2],float(sys.argv[3]); m1=float(sys.argv[4]) # m1: progress from which beh1 may be shot
q0=pickle.load(open('P3%s.p'%src,'rb')); c=newblk(3,1.0,1e-4); X.cstep(c,.000375,.4)
while c.blk+c.m<q0['m']: X.cstep(c,.000375,.4)
PL=[c.blk+c.m]; acc=0.
for i in range(700):
    acc+=f; r=acc>=1; acc-=r; X.cstep(c,.001125 if r else .000375,.4); PL.append(c.blk+c.m)
e=Biz('p4'+out,secs=110); e.step(); e.load('/srv/bz/w/P3%s.State'%src); n0=e.n; LG=[]; Rr=[False]
def R():
    m=e.w(e.w(0x80366BAC))+e.rf(0x80366BA4); t=PL[min(len(PL)-1,e.n-n0)]
    if m<t-.012: Rr[0]=True
    if m>t+.008: Rr[0]=False
    return 'R' if Rr[0] else ''
def lead(y,box=[None]):
    p=box[0]; box[0]=y
    return y if p is None or abs(wr(y-p))>.05 else y+2*wr(y-p)
def aim(beh,wait,tmax):
    n=0; last=-99; s=star(e,beh); d0=None
    while n<tmax:
        c=st(e); s=star(e,beh); y,p,d=ang(c,mid(s)); x,yy=stick(c,lead(y),p); an=wr(s['yaw']-c['yaw']); b='Z '+R()
        near=abs(wr(y-c['yaw']))<.02+30/d and abs(p-c['pit'])<.02+30/d
        if n>=wait and s['pf']&3 and near and abs(math.cos(an))>.55 and n-last>12: b+=' A'; last=n
        e.step(b.strip(),x,yy); n+=1; s=star(e,beh)
        if last>0 and s['pf']&3==0: return n,d
        if beh==1 and n%6==0: print(n,round(wr(y-c['yaw']),3),round(p-c['pit'],3),round(d),'an%.2f'%an,b,x,yy,'mid',e.w(e.w(0x80382D10)) if 0 else '')
    return None
def pr(t):
    c=st(e); print(out,t,e.n-n0,'T',c['T'],'m%.4f lat%.3f'%(c['blk']+c['p'],c['lat']),'phi%.2f'%e.rf(0x802D2828),[(p['beh'],round(math.hypot(p['x']-c['eye'][0],p['z']-c['eye'][2])),'az%.2f'%(math.atan2(p['x']-c['eye'][0],p['z']-c['eye'][2])%6.283),hex(p['st']),hex(p['pf'])) for p in pokes(e,(120,))],flush=True); return c
c=pr('start'); e.step('Z C_Up'); 
for i in range(34): e.step(('Z '+R()).strip())
pr('turned')
while e.w(e.w(0x80366BAC))+e.rf(0x80366BA4)<m1:
    c=st(e); s=star(e,1); y,p,d=ang(c,mid(s)); x,yy=stick(c,lead(y),p); e.step(('Z '+R()).strip(),x,yy)

for k in range(150):
    c=st(e); s=star(e,1); y,p,d=ang(c,mid(s)); x,yy=stick(c,lead(y),p); e.step(('Z '+R()).strip(),x,yy)
    if k%30==29: e.shot('/tmp/s_%d.png'%k); print(k,'m%.3f'%(c['blk']+c['p']),round(d))
    if k==60: e.save('/srv/bz/w/P4m.State')
e.step('Z'); e.close(); sys.exit()
print(out,'beh2',aim(2,4,110)); c=pr('s2')
if star(e,1)['pf']&3==0 and star(e,2)['pf']&3==0: e.save('/srv/bz/w/P4%s.State'%out); pickle.dump(e.log,open('P4%s.p'%out,'wb'))
e.close()
