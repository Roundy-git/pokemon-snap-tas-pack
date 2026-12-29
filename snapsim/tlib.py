from lib import *
import time
N=[];Rr=[];Tr=[]
for D in ['gr1','gx0','gx1','gx2','gx3']:
    rec=open(f'/srv/bz/w/{D}/ph','rb').read(); res=[list(map(int,l.split()))[1:] for l in open(f'/srv/bz/w/{D}/res')]
    for i in range(len(rec)//0x3a0): Rr.append(rec[0x3a0*i:0x3a0*(i+1)]); Tr.append(res[i][86]); N.append(f'{D}/{i}')

if len(__import__('sys').argv)>1:
    for l in range(7): print(l,sorted({(view_of(r)[3],q['id'],q['anim']) for r in Rr if view_of(r)[2]==l for q in mons_of(r)}))
    raise SystemExit
t=time.time(); terrains([(view_of(r)[2],view_of(r)[3],view_of(r)[0]) for r in Rr]); print('terrain',round(time.time()-t,1)); t=time.time(); [poses([(q['id'],q['anim'],q['time']) for r in Rr if view_of(r)[2]==l for q in mons_of(r)],l) for l in range(7)]; print('poses',round(time.time()-t,1))
for n,r,t in zip(N,Rr,Tr):
    e,a,l,b,lk=view_of(r); s,m=compose(l,b,mons_of(r),e); m.lock=int(lk); s['_s']=s['seg']; q=shoot(s,e,a,m,seg=s['seg']); print(n,'lvl',l,b,'game',t,'mine',q.total,'' if abs(q.total-t)<=20 else '<<<',list(q.clr)[:m.n] if abs(q.total-t)>20 else '')
