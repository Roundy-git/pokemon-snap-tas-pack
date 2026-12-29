from T import *
g=G('w0',60); N='C3_106_175_102'; g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; n=60
for i in range(84):
    E,y,p=aim(g.e)
    if 20<=i<n: px,py=drive(px,py,wr(1.355-y),.52-p); g.step('R',px,py)
    else: g.step('R A' if i==n else 'R')
    if i>=66:
        m=mon(g,2); u=m['u']; O=off(g.e); it=items(g.e)
        if it: q=it[0]; print(i,g.T-g.ev[3][0],'it',[round(v) for v in q['p']],q['st'],'mon',[round(m[k]) for k in 'xyz'],'cp',[round(g.e.rf(u+0x1c+4*j)+O[j]) for j in range(3)],[round(g.e.rf(u+0x28+4*j)+O[j]) for j in range(3)],'d',round(math.dist(q['p'],[m['x'],m['y'],m['z']])), round(math.degrees(wr(m['yaw']-(g.T-g.ev[2][0])*math.pi/60)),1))
u=mon(g,2)['u']; print([(hex(o),hex(g.e.w(u+o)),round(g.e.rf(u+o),2)) for o in range(0,0x100,4)]); g.e.close()
