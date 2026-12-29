from drv import *
tag,cl=sys.argv[1],int(sys.argv[2]); V=eval(sys.argv[3]); d=D('g2v'+tag,'T1b',secs=115)
while d.k<cl: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<cl+16: d.step('R')
d.save('V'+tag)
for n,(kf,y,p) in enumerate(V):
    d.load('V'+tag)
    while d.k<kf: d.steer(y,p,'R',mx=78,gain=600)
    a=d.aim; d.sx=d.sy=0; v=d.vel(); q=simthrow(d.E+.5*v,v,1,400)[-1][:3]
    for i in range(2): d.step('A R')
    d.save('V%s%d'%(tag,n))
    for i in range(3): d.step('C_Right R')
    while d.k<200: d.step('R')
    while d.k<418: d.step('')
    f=[q for q in d.P if q['o']&0xfffff==0x270]; print(tag,n,kf,'aim %.3f %.3f'%a,q.round(),f and [round(f[0][c]) for c in 'xyz'],f and hex(f[0]['anim'])[-4:],[v[0] for v in d.ev if v[1]==0x270 and v[0]>150],flush=True)
d.e.close()
