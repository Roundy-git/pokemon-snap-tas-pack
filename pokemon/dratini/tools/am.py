from ai import *
def g(a):
    T,y=a; E,tm,tf=FR[T]; E=[-5323.06,-84.39,-682.58] if T==3274 else [-5319.25,-84.14,-679.75]; D=(-5280.6,-189.,-419.4,math.radians(238)); s0,s1=ki(0,tm),ki(2,tf)
    return a,[int(sc(E,y,p,D,math.radians(261),s0,s1)[0]) for p in np.arange(-.04,.06,.01)]
if __name__=='__main__':
    P=mp.Pool(4)
    for T in(3274,3276):
        print(T,'pit',[round(p,2) for p in np.arange(-.04,.06,.01)])
        for a,r in P.map(g,[(T,y) for y in np.arange(-.18,-.05,.004)]): print(round(a[1],3),r)
