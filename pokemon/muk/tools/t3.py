from ph import *
Tz=int(sys.argv[1]); c=Ctl('t3_%d'%Tz,'/srv/bz/w/n200.State',{})
while c.T()<310: c.step()
c.st={}; c.look()
while c.T()<Tz: c.step()
E0=view(c.e)[0]; a,b=want(E0,(c.P[1]['x'],1090,c.P[1]['z']))
for i in range(3): c.step('C_Left')
for i in range(17): c.step()
g=lambda T:(c.P[1]['x'],1085,c.P[1]['z'])
foc=lambda: c.e.rd(0x80382C3C,4)
print('T',c.T(),'p%.3f'%c.p(),[round(v,3) for v in view(c.e)[1:]],'want',[round(v,3) for v in want(view(c.e)[0],g(0))],'G',[(q['beh'],round(q['x']),round(q['z']),hex(q['anim'])) for q in c.P.values()])
# unzoomed closed loop first
x=y=0
for i in range(50):
    E,yaw,pit=view(c.e); a,b=want(E,g(0)); ex,ey=-wrap(a-yaw),b-pit
    if abs(ex)<.03 and abs(ey)<.03 and i>5: break
    gx=max(-66,min(66,ex*400)); gy=max(-66,min(66,ey*600)); x+=max(-12,min(12,gx-x)); y+=max(-12,min(12,gy-y))
    c.step('',int(x) if abs(x)>=7 else 0,int(y) if abs(y)>=7 else 0)
print('coarse',i,c.T(),ex,ey)
ok=panz(c,g,70,tol=.003); print('pan',ok,c.T(),'p%.4f'%c.p(),view(c.e)[1:],want(view(c.e)[0],g(0)),'dist %.0f'%math.dist(view(c.e)[0],g(0)))
c.e.shot('/srv/bz/w/t3_%d.png'%Tz); S=c.save('z')
c.step('Z A',raw=True); c.step('Z A',raw=True)
for i in range(30): c.step('Z' if i<6 else '',raw=True)
print('G3 hidden',c.P[3]['fl'],c.T()); pickle.dump(c.save('ph'),open('t3_%d.p'%Tz,'wb')); c.e.close()
