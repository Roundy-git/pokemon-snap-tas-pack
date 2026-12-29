import sys; B_=sys.argv[1:]; sys.argv=['x','.3']
exec(open('sn4.py').read().split("if __name__")[0])
import itertools
m0=float(B_[0]); mon=int(B_[1])
for lat in (1.0,.7,.4):
  for v in ('f','r'):
    a,J,n=spot(m0,lat,v); R_=[]
    for yaw in (-.9,-.6,-.3,0,.3,.6):
        for pt in (.1,.3,.5,.7):
            c=cpy(a); c.pitch=pt; c.yaw=yaw; co.step(c,0,0,0); k=hs(c,mon)
            if k: R_.append((k,yaw,pt))
    print(m0,NMN[mon],'lat',lat,v,'jump %.0f'%J,'vel',[round(x) for x in c.vel],sorted(R_)[::-1][:4],flush=True)
