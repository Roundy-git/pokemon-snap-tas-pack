from jp import *
p0s=[float(x) for x in sys.argv[2].split(',')]; tag=sys.argv[1]; want=int(sys.argv[3])
g=JG('t4'+tag,112); dT=1; t0=time.time(); J3=0xb438; g.load('k3')
while g.T()<3017: g.step()
P3=[m for m in g.jm() if m[1]==J3][0]; X=P3[4]; TJ=lambda t:(X[0],X[1]+50,X[2],58.); best=None
for p0 in p0s:
  for sd in range(3):
    if time.time()-t0>95: break
    g.load('k3')
    while g.z.m<p0: g.step('R')
    stall(g,int(sys.argv[4]),first=['C_Left','C_Right'][sd%2]); 
    while g.z.turn: g.step()
    h=ridethrow(g,'A',TJ,want-3-dT,want+3-dT,want-dT,seed=sd,secs=7,fl=(35,95)); print(getattr(plan,'miss',0),p0,sd,'pred',h and h+dT,'T',g.T(),'p',round(g.z.m,3),round(time.time()-t0),flush=True)
    if h is None: continue
    w=watch(g,J3,'8bf00',110,inp=lambda k:('',0,0)); print('  hit',w)
    if w==want: g.save('h6'+tag); print('exact, stop'); break
    if w and (best is None or abs(w-want)<best): best=abs(w-want); g.save('h6'+tag); print('saved')
g.e.close()
