from win import *
A,B=3.16,.03
def f(a):
    l,x,z,Q=a; X,Z=pos(Q,l)
    m=[(2,55.6,x,12.,z,1.38),(0,49.3,2547,0,-3731,A),(0,47.6,3047.4,0,-3743.7,B),(0,40.2,2848.9,0,-3982.1,2.6)]
    return a,sv.opt((X,109.4,Z),m,y=1.80,p=.54,w=.12,n=4)
G=[(l,x,z,Q) for l in (.41,.44) for x in (2532,2540,2548,2556) for z in (-3667,-3660,-3653,-3646) for Q in (.406,.410,.414)]
if __name__=='__main__':
    with mp.Pool(2) as p: R=p.map(f,G,1)
    for l in (.41,.44):
        for x in (2532,2540,2548,2556): print(l,x,[(z,*max((round(b[0]),a[3]) for a,b in R if a[:3]==(l,x,z))) for z in (-3667,-3660,-3653,-3646)])
