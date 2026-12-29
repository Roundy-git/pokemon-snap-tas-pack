# compare the crowd simulator with the recorded 6010 ride from step a on
from ds import *; sys.path.insert(0,'/srv/bb'); from join import *
LL,_=full('N2_11','/srv/bb/shots/N2_11_6010.p'); LOG={r[0]:r for r in pickle.load(open('log_full.p','rb'))}
class FG: pass
def fake(k):
    r=LOG[k]; g=FG(); m=(k+1)//200*200; i,z,u=pickle_load('m%d'%m)
    for q in range(m,k+1): co.step(z,*(lambda t:(bits(t[0]),t[1],t[2]))(LL[q-LAG]))
    g.z=z; g.mons=lambda:r[5]; g.items=lambda:r[6]; return g
# which input does step k use?
for LAG in (0,1):
    i,z,u=pickle_load('m1600'); i,z2,u2=pickle_load('m1800')
    for q in range(1600,1800): co.step(z,bits(LL[q-LAG][0]),*LL[q-LAG][1:])
    print('lag',LAG,abs(z.m-z2.m),abs(z.yaw-z2.yaw),max(abs(a-b) for a,b in zip(z.eye,z2.eye)))
    if abs(z.yaw-z2.yaw)<1e-4: break
def cmpr(a,b,pr=0):
    g=fake(a); w=world(g); bad=None; D=[]
    for k in range(a+1,b+1):
        u=LL[k-LAG]; wstep(w,bits(u[0]),u[1],u[2]); R=LOG[k][5][:3]; of=OFFW[w.c.blk]; e=[math.hypot(v.x+of[0]-m['x'],v.z+of[1]-m['z']) for v,m in zip(w.v,R)]; an=[(v.an,AK.get(m['an'])) for v,m in zip(w.v,R)]; dt=[abs(v.at-m['at']) for v,m in zip(w.v,R)]
        D.append((k,max(e),an,dt))
        if bad is None and (max(e)>1 or any(x!=y for x,y in an)): bad=(k,[round(q,1) for q in e],an,[round(q,1) for q in dt])
    print(a,b,'max pos err %.2f'%max(d[1] for d in D),'at err %.1f'%max(max(d[3]) for d in D),'first bad',bad,'nrand',w.nrand); return D
if __name__=='__main__':
    print('EAT centre',[(t,CTA[9,t,1]) for t in (0,100,107)])
    for a,b in ((2650,2925),(2560,2925),(2450,2925),(2250,2925),(2050,2400),(1650,2050)): cmpr(a,b)
