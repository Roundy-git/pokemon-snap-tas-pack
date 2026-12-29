import sys; sys.argv=['x']
from lib import *; from search import *
from cart import Course
rec=open('/srv/bz/w/gx2/ph','rb').read(); r=rec[0x3a0*2:0x3a0*3]; e,a,l,b,lk=view_of(r); s,m=compose(l,b,mons_of(r),e); prep(s)
print('TAS photo',fast(s,e,a,m).total,'eye',e,'block',b)
# every place of the road (3 lines across) in that block
co=Course(open('/srv/bz/w/rec_river/o.start.ram','rb').read()); E=[]
for cp in (0.,.25,.5,.75,1.):
    q=co.start(); q.cp=cp
    while q.blk<b: q.cp=cp; co.step(q,0x10,0,0)
    while q.blk==b: 
        q.cp=cp; co.step(q,0,0,0)
        d=np.linalg.norm(np.array(q.eye[:])-e)
        if q.blk==b and d<900: E.append(tuple(q.eye[:]))
E=E[::4]; print(len(E),'places'); t=time.time(); R=best_spot(s,m,E); print('sec',round(time.time()-t,1)); 
for z in R[:5]: print(z[0],np.round(np.degrees(z[1:3]),1),np.round(E[z[3]],1))
