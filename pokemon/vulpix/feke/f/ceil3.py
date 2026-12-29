# WR-like seeds: two sitting side by side, one lying/any in front (or behind)
import sys; exec(open('/srv/v/ceil2.py').read().split("if __name__=='__main__'")[0])
def new():
    e=E[rg.integers(len(E))][:3]; y=rg.uniform(0,6.28); d=rg.uniform(260,380); dp=(math.sin(y),math.cos(y)); rt=(-math.cos(y),math.sin(y))
    P=lambda u,w:(e[0]+u*rt[0]+w*dp[0],e[2]+u*rt[1]+w*dp[1]); j=lambda s:rg.normal(0,s); f=1 if rg.random()<.5 else -1; t=rg.uniform(-1,1)
    p=[P(55+j(20),d+j(20)),P(-60+j(20),d+20+j(25)),P(-15+j(25),d-80+j(25))]; ys=[(y+math.pi+t+j(.2))%6.2832,(y+math.pi+t+j(.3))%6.2832,(y+math.pi*rg.integers(2)+math.pi/2+j(.5))%6.2832]
    L=[q for q in A if q[0] in(4,5,6)] if 'low' in mode else A; a=[AM[rg.integers(len(AM))],A[rg.integers(len(A))] if rg.random()<.3 else AM[rg.integers(len(AM))],L[rg.integers(len(L))]]
    return dict(eye=tuple(e),p=p,y=ys,a=a,v=angles(e,(P(0,d-20)[0],gh(*P(0,d-20))+45+j(10),P(0,d-20)[1])))
exec("if 1:"+open('/srv/v/ceil2.py').read().split("if __name__=='__main__':")[1])
