from drv import *
# stage A: p2 apple k10, long throw for f1 -> state N<tag>
tag,kc,KM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); d=D('b1'+tag,'S0',secs=100); r='R'
def rest(yy=None,pp=None):
    v=d.vel() if yy is None else d.vel(1700*np.array([math.sin(yy)*math.cos(pp),math.sin(pp),math.cos(yy)*math.cos(pp)])); return simthrow(d.E+.5*v,v,1,400)[-1][:3]
ok=lambda q: 2170<q[0]<2270 and 50<q[2]<100
while d.k<kc:
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    else: d.step(r)
for i in range(3): d.step(('C_Left '+r).strip())
while d.k<kc+16: d.step(r)
while d.k<48: d.steer(2.2,.2,r,mx=78,gain=600)
tg=(2.2,.2)
while d.k<76:
    q=rest()
    if d.k>=KM and ok(q): break
    if 0:
        G=[(abs(y-d.aim[0])+abs(p-d.aim[1]),y,p) for y in np.arange(d.aim[0]-.16,d.aim[0]+.17,.04) for p in np.arange(d.aim[1]-.16,d.aim[1]+.17,.04) if ok(rest(y,p))]
        if G: tg=min(G)[1:]
    d.steer(*tg,r,mx=78,gain=600)
print(d.info(),q.round()); d.sx=d.sy=0
for i in range(2): d.step(('A '+r).strip())
d.lt=d.k-2; d.save('U1'+tag)
while d.k<130: d.step(r)
while d.k<260: d.step('')
print([(round(i['p'][0]),round(i['p'][1]),round(i['p'][2])) for i in d.I]); print([v for v in d.ev if v[1]==0x270]); d.e.close()
