# ceil4.py seed secs mode m0 m1 per ; modes: f2 (eat/idle need 330+ distance), hhh (all just hit), f1 (one eater at any distance, others hit/knocked/running), f2low
import sys; src=open('/srv/v/ceil2.py').read().split("if __name__=='__main__'")[0].replace('Te=120*(1-f)**2+3','Te=45*(1-f)**2+3'); exec(src)
HIT=[(3,float(t)) for t in range(0,15,3)]
A_={'f2':[q for q in A]+HIT,'hhh':HIT,'f1':[q for q in A if q[0] in(2,4,5,6)]+HIT}[mode]
AM_={'f2':[q for q in A if q[0] in(0,7,2)]+HIT,'hhh':HIT,'f1':[q for q in A if q[0]==7]}[mode]
A=A_; AM=AM_; obj0=obj
def obj(st,s,m):
    x,r=obj0(st,s,m)
    if mode=='f2':
        for i in range(3):
            if st['a'][i][0] in(0,7): x-=max(0,330-math.dist((st['eye'][0],st['eye'][2]),st['p'][i]))*6
    return x,r
def new():
    e=E[rg.integers(len(E))][:3]; y=rg.uniform(0,6.28); d=rg.uniform(250,360); dp=(math.sin(y),math.cos(y)); rt=(-math.cos(y),math.sin(y))
    P=lambda u,w:(e[0]+u*rt[0]+w*dp[0],e[2]+u*rt[1]+w*dp[1]); j=lambda s:rg.normal(0,s); f=1 if rg.random()<.5 else -1; lo=rg.random()<.5
    p=[P(f*(50+j(25)),d+j(20)),P(-f*(60+j(25)),d+20+j(30)),P(-f*(5+j(40)),d+(-75 if lo else 70)+j(25))]
    a=[AM[rg.integers(len(AM))]]+[A[rg.integers(len(A))] for _ in range(2)]
    y0=y+math.pi+(j(.15) if a[0][0]!=7 else j(1)); return dict(eye=tuple(e),p=p,y=[y0%6.2832]+[rg.uniform(0,6.283) for _ in range(2)],a=a,v=angles(e,(P(0,d-20)[0],gh(*P(0,d-20))+50+j(10),P(0,d-20)[1])))
exec("if 1:"+open('/srv/v/ceil2.py').read().split("if __name__=='__main__':")[1])
