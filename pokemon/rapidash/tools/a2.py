from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
tag,st,cl,kf=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); d=D('a2'+tag,st,secs=100); lt=[k for k,i in enumerate(d.inp) if 'A' in i[0].split()][-1]; print('last throw',lt)
while d.k<cl: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<cl+16: d.step('R')
def rest(yy=None,pp=None):
    v=d.vel() if yy is None else d.vel(1700*np.array([math.sin(yy)*math.cos(pp),math.sin(pp),math.cos(yy)*math.cos(pp)])); S=simthrow(d.E+.5*v,v,1,400); return S[-1][:3],S
ok=lambda q: 2170<q[0]<2300 and 45<q[2]<105
tg=(2.4,.15); n=0
while d.k<kf+22:
    q,S=rest(); C=d.contacts(S)
    if d.k>=max(kf,lt+47) and ok(q) and C and all(np.linalg.norm(p-np.array([1614,182,1747]))>0 for _,p in C): break
    if n%5==0 and d.k>=kf-14:
        G=[(abs(y-d.aim[0])+abs(p-d.aim[1])+.05*(4-sum(ok(rest(y+a,p+b)[0]) for a,b in ((.01,0),(-.01,0),(0,.01),(0,-.01)))),y,p) for y in np.arange(d.aim[0]-.3,d.aim[0]+.11,.03) for p in np.arange(max(0,d.aim[1]-.1),d.aim[1]+.25,.03) if ok(rest(y,p)[0])]
        if G: tg=min(G)[1:]
    n+=1; d.steer(*tg,'R',mx=78,gain=600)
print(d.info(),q.round(),[(int(a),p.astype(int).tolist()) for a,p in C]); d.sx=d.sy=0
for i in range(2): d.step('A R')
d.save('S2'+tag)
for i in range(3): d.step('C_Right R')
while d.k<230: d.step('R')
while d.k<330: d.step('')
print([(round(i['p'][0]),round(i['p'][1]),round(i['p'][2])) for i in d.I],d.info()); print([v for v in d.ev if v[1]==0x270 or v[1]==P2]); d.e.close()
