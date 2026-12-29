from ph import *
c=Ctl('t2','/srv/bz/w/n200.State',{}); t=time.time()
Tz=int(sys.argv[1]) if len(sys.argv)>1 else 560
while c.T()<310: c.step()
c.st={}; c.look()
while c.T()<Tz: c.step()
for i in range(3): c.step('C_Left')
for i in range(16): c.step()
g=lambda T:(c.P[1]['x'],1090,c.P[1]['z'])
for x,y in ramp(46,0,-62): c.step('',x,y)
print('T',c.T(),view(c.e),'want',want(view(c.e)[0],g(0)),flush=True)
print('pan',panz(c,g,90),c.T(),view(c.e),want(view(c.e)[0],g(0)),'%.4f'%c.p()); c.e.shot('/srv/bz/w/t2a.png')
S=c.save('z'); s3=[q['fl'] for q in [c.P[3]]]
c.step('Z A',raw=True); c.step('Z A',raw=True)
for i in range(12): c.step('Z',raw=True); 
c.e.shot('/srv/bz/w/t2b.png')
for i in range(20): c.step(raw=True)
print('G3 hidden',c.P[3]['fl'],'G4',c.P[4]['fl'],'G1',c.st[1],c.T()); pickle.dump(c.save('ph'),open('t2.p','wb')); c.e.close()
