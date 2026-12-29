import dfs,pickle
from dfs import *
base=[c for c in C if c[0]==7308][0][2]
def spots(n0=0,n1=1300,myr=(222,268),fyr=(184,234)):
    s=base; R=[]
    for N in range(n1):
        q,a=r(s,100)
        if 10<=a<20 and N>=n0:
            q,b=r(q,100)
            if b<20:
                q,y=r(q,360)
                if myr[0]<=y<=myr[1]:
                    V=[]
                    for am in [None]+list(range(3,52)):
                        for d in range(46,54):
                            for o in(0,1):
                                if am and am>=d+o: continue
                                z=spray(q,0,d,[(am,1)] if am else [],o); z,c=r(z,100); z,f_=r(z,360)
                                if c>=50 and fyr[0]<=f_<=fyr[1]: V.append((am,d,o,f_))
                    if V: R.append((N,y,V))
        s=f(s)
    return R
if __name__=='__main__':
    for N,y,V in spots():
        print(N,'my',y,'noamb',[v[1:] for v in V if v[0] is None],'amb',sorted({(v[1],v[2],v[3]) for v in V if v[0]})[:8], 'n',len(V))
