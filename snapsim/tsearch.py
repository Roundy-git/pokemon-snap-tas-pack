import sys; sys.argv=['x']
from lib import *; from search import *
X=[]
for D in ['gr1','gx0','gx1','gx2','gx3']:
    rec=open(f'/srv/bz/w/{D}/ph','rb').read(); X+=[(f'{D}/{i}',rec[0x3a0*i:0x3a0*(i+1)]) for i in range(len(rec)//0x3a0)]
def one(x):
    n,r=x; e,a,l,b,lk=view_of(r)
    try: s,m=compose(l,b,mons_of(r),e)
    except Exception as ex: return n,str(ex)[:60]
    base=shoot(s,e,a,m,seg=s['seg']).total; prep(s); st=[]; t=time.time(); z=best_aim(s,m,e,stat=st); dt=time.time()-t; return n,l,'photo aim',base,'found',z[0],'views',st[0],'ms',round(dt*1000)
have=set(os.listdir(CACHE)); X=[x for x in X if all(key(q['id'],q['anim'],q['time'])+'.pkl' in have for q in mons_of(x[1]))]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(one,X))
for r in R: print(*r)
