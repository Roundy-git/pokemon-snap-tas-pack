from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
tag,st,X,Z,Tc,X2,Z2=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]); d=D('g3'+tag,st,secs=100); d.lt=d.k-2; r='R'
for i in range(3): d.step('C_Right R')
k=d.k
while d.k<k+13: d.step(r)
print(d.info())
C=throw(d,X,Z,Tc,mx=78,tol=.07,late=45)
if C:
    d.sx=d.sy=0; d.save('T3'+tag)
    for i in range(3): d.step('C_Right R')
    k=d.k
    while d.k<k+13: d.step(r)
    print(d.info())
    C=throw(d,X2,Z2,int(sys.argv[8]),mx=78,tol=.08,late=20)
    if C:
        d.sx=d.sy=0; d.save('T4'+tag)
    while d.k<290: d.step(r); (d.k%10==0) and print(d.k,'%.3f %.2f'%(d.c['blk']+d.c['p'],d.c['lat']),[round(q['pp']) for q in d.P if q['beh']==1])
    print(d.info()); print([v for v in d.ev if v[0]>150 and v[1]!=1037704])
d.e.close()
