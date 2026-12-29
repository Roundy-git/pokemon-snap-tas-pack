from ai import *
OF=eval(sys.argv[1]) if len(sys.argv)>1 else (0,0,0)  # eye offset
def g2(a):
    x,z,T,my,fy=a; E,tm,tf=FR[T]; E=[E[0]+OF[0],E[1],E[2]+OF[1]]; s0,s1=ki(0,tm),ki(2,tf); D=(x,-189.,z,math.radians(my)); r=[]
    for y in np.arange(-.24,0,.02):
        for p in np.arange(-.25,.31,.05): r.append((sc(E,y,p,D,math.radians(fy),s0,s1)[0],y,p))
    r.sort(key=lambda q:-q[0]); s=.012
    for rnd in range(3):
        for v,y0,p0 in r[:3]:
            for dy in(-2,-1,0,1,2):
                for dp_ in(-2,0,2): r.append((sc(E,y0+dy*s/2,p0+dp_*s,D,math.radians(fy),s0,s1)[0],y0+dy*s/2,p0+dp_*s))
        r.sort(key=lambda q:-q[0]); s/=2
    return a,r[0]
FR.update({3276:([-5287.8,-84.2,-657.],55.5,24.8),3278:([-5284.05,-84.18,-654.3],56.5,25.6)}) if len(sys.argv)>3 else 0
if __name__=='__main__':
    P=mp.Pool(4)
    for T in eval(sys.argv[3]) if len(sys.argv)>3 else (3274,3276):
        A=[(x,z,T,238,int(sys.argv[2])) for z in range(-412,-356,8) for x in range(-5288,-5204,8)]; R=dict((a[:2],r) for a,r in P.map(g2,A,chunksize=4)); print(T,'x',[x for x in range(-5288,-5204,8)])
        for z in range(-412,-356,8): print(z,[int(R[x,z][0]) for x in range(-5288,-5204,8)])
