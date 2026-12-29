import sys; sys.path[:0]=['/srv/g']
import os; os.chdir('/srv/g'); from ann import *
from multiprocessing import Pool
def one(a):
    an,t,f=a; e=(300.,395.,-900.); d=450.; pos=(e[0]-d,300.,e[2]); yw=-math.pi/2+f*math.pi/6   # facing f: yaw minus direction from camera
    s,m=compose('volcano',5,[G(an,t,pos,yw)],e); pt=math.atan2(300+60-395,d); y0=-math.pi/2
    F=lambda dy,dp=0:fast(s,e,at_of(e,y0+dy,pt+dp),m); r=F(0); c=[F(0,q).clr[0] for q in (-.05,-.025,.025,.05)]; tot=max(c+[r.clr[0]])
    def edge(sg,fr):
        lo,hi=0.,.8
        for _ in range(9):
            q=(lo+hi)/2
            if F(sg*q).clr[0]>fr*tot: lo=q
            else: hi=q
        return lo
    A=[edge(1,.9),edge(1,.5),edge(1,.1),edge(-1,.9),edge(-1,.5),edge(-1,.1)]
    return a,tot,A,r.total
if __name__=='__main__':
    J=[(an,min(TOP[an],k*STEP[an]),f) for an in (5,6) for k in range(int(TOP[an]/STEP[an])+1) for f in range(12)]; print(len(J),flush=True)
    with Pool(4) as p: R=p.map(one,J,4)
    pickle.dump(R,open('/srv/gw/tab.p','wb'))
    for r in R[::37]: print(r[0],r[1],np.round(r[2],3),r[3])
