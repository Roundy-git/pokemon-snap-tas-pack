# respn.py part parts : read the saved starts again with the walk count, and the true direction of those that have just begun to walk
from ds import *; import glob
a,b=map(int,sys.argv[1:]); F=sorted(glob.glob('sp/*.wb'))[a::b]; g=G('rs%d'%a,58); t0=time.time(); n=c=0
for f in F:
    if time.time()-t0>50: print('time out at',f); break
    nm=os.path.basename(f)[:-3]; g.load(nm); g.e.c={}; w=world(g); M=mons3(g); L=[k for k in range(3) if w.v[k].st==WALK and M[k]['lc']==0 and w.v[k].at<45]
    if L:
        p0=[(m['x'],m['z']) for m in M]
        for _ in range(8): g.e.step()
        g.e.c={}; M1=mons3(g)
        for k in L:
            dx,dz=M1[k]['x']-p0[k][0],M1[k]['z']-p0[k][1]; q=math.hypot(dx,dz)
            if q<1: continue
            v=w.v[k]; v.bd=(math.atan2(dx,dz)-math.pi/2-q/1000)%(2*math.pi); v.cx=v.x-500*math.sin(v.bd); v.cz=v.z-500*math.cos(v.bd); c+=1
    open(f,'wb').write(bytes(w)); n+=1
print(a,n,'of',len(F),'fixed direction',c); g.e.close()
