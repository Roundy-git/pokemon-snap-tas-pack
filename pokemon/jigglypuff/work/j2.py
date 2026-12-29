from jp import *
g=JG('t2',108); g.load('h1'); dT=1; J2=0x9378; T1=lambda t:(-877.,1632.,-1359.,60.); t0=time.time()
g.save('w'); 
def hit(name,src,want,lo,hi,stT,sds=4):
    best=None
    for sd in range(sds):
        g.load(src); stall(g,stT,first=['C_Left','C_Right'][sd%2]); 
        if g.z.turn: 
            while g.z.turn: g.step()
        h=ridethrow(g,'A',T1,lo-dT,hi-dT,want-dT,seed=sd,secs=3,fl=(6,70)); print(name,sd,'pred',h and h+dT,'T',g.T(),'p',round(g.z.m,3),round(time.time()-t0),flush=True)
        if h is None: continue
        w=watch(g,J2,'8bf00',110); print('  hit',w,[ (m[2],round(m[3],1)) for m in g.jm() if m[1]==J2])
        if w and (best is None or abs(w-want)<best): best=abs(w-want); g.save(name)
        if best==0: break
    return best
print(hit('h2','h1',2300,2295,2306,2215)); print(hit('h3','h2',2621,2618,2626,2535)); g.e.close()
