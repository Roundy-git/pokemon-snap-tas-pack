from G import *
g=P('a1'); e=g.e
def cb(): pass
menu(e,3); g.inp=list(e.log[1:]); g.par='menu'
while not e.w(0x80366BAC): g.step()
while g.T<230: g.step()
i=0
while g.q()[0]<.02: 
    g.step(); i+=1
    if i%40==0: print(g.desc(),flush=True)
g.save('s0'); print(len(g.inp),g.desc())
while g.q()[0]<.75:
    g.step('R'); i+=1
    if abs(g.q()[0]*20-round(g.q()[0]*20))<.02: print(g.desc(),flush=True)
    for k in(.2,.35,.5,.6): 
        if abs(g.q()[0]-k)<.001 and not os.path.exists(Q+'r%d.p'%(k*100)): g.save('r%d'%(k*100))
e.shot('/srv/bz/w/bb1.png'); e.close()
