from ph import *
import time
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
Y0=3000.
# main M at origin feet (0,Y0,0); cart at horizontal dist h, height H above its feet
def unit(q,k,lo,hi): return lo+(hi-lo)*q[k]
def build(cfg,q):
    H=unit(q,0,-40,130); D=250+q[1]*150; h=math.sqrt(max(D*D-H*H,1)); eye=(0.,Y0+H+100,-h)
    my=unit(q,2,-math.pi,math.pi); tm=unit(q,3,0,1.4)
    yaw=unit(q,4,-.35,.35); pit=unit(q,5,-.6,.6)
    main=('hit',tm,0.,Y0,0.,my)
    F=lambda x,y,z,w,a,t:(a,t,x,y+115,z,w)
    AN=['pulse','idle','run','react']
    if cfg=='P': # single main, stacked pair >=300 away
        az=unit(q,6,-math.pi/2,math.pi/2); r=300+q[7]*250; dy=unit(q,8,-60,60); hr=math.sqrt(max(r*r-dy*dy,1))
        x,z=hr*math.sin(az),hr*math.cos(az); w=unit(q,9,-math.pi,math.pi); a='pulse'; t=unit(q,10,0,59)
        w=math.atan2(eye[0]-x,eye[2]-z) # zoomed ones turn to the player
        M=[main,(a,t,x,Y0+dy,z,w),F(x,Y0+dy,z,w,a,t)]
    elif cfg in('I','IF'): # pair is main, third flying in within 300
        az=unit(q,6,-math.pi,math.pi); r=20+q[7]*280; dy=unit(q,8,-60,60); hr=math.sqrt(max(r*r-dy*dy,1))
        x,z=hr*math.sin(az),hr*math.cos(az); w=az+math.pi; t=unit(q,10,0,28)
        f=('hit',tm,0.,Y0+115,0.,my); T=('pulse',t,x,Y0+dy,z,w)
        M=[main,f,T] if cfg=='I' else [f,main,T]
    return photo(eye,yaw,pit,M)
def run(cfg,pop=1600,gens=14):
    Q=rng.random((pop*2,11)); best=None
    for g in range(gens):
        R=prun([build(cfg,q) for q in Q]); s=np.array([r['score']+min(r['clr'][1]+r['clr'][2],2000)*.001 for r in R])
        if best is not None: Q=np.concatenate([Q,best[0]]); s=np.concatenate([s,best[1]])
        o=np.argsort(-s)[:160]; best=(Q[o],s[o]); print(cfg,g,s[o][:3],s[o][-1],flush=True)
        sg=.12*.8**g+.004; par=best[0][rng.integers(0,160,pop)]; mate=best[0][rng.integers(0,160,pop)]
        mk=rng.random(par.shape)<.25; Q=np.clip(np.where(mk,mate,par)+rng.normal(size=par.shape)*sg*(rng.random(par.shape)<.5),0,1)
    return best
if __name__=='__main__':
    import pickle; t0=time.time(); c=sys.argv[1]; b=run(c); print(time.time()-t0); pickle.dump(b,open('opt_%s.p'%c,'wb'))
    p=build(c,b[0][0]); r=prun([p])[0]; print(r['score'],r['same'],r['clr'][:3],r['tot'][:3]); print(np.round(b[0][0],3)); open('best_%s.bin'%c,'wb').write(p)
