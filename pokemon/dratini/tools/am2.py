from ai import *
def g(a):
    y,=a; E=[-5287.8,-84.2,-657.]; D=(-5257.,-189.,-388.,4.154); s0,s1=ki(0,55.5),ki(2,24.8)
    return y,[int(sc(E,y,p,D,math.radians(261),s0,s1)[0]) for p in np.arange(-.12,.24,.02)]
if __name__=='__main__':
    print([round(p,2) for p in np.arange(-.12,.24,.02)])
    for y,r in mp.Pool(4).map(g,[(y,) for y in np.arange(-.26,-.06,.01)]): print(round(y,3),r)
