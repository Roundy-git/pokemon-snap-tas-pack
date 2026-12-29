exec(open('tb.py').read().split("print('time'")[0])
def off(rel,x,D=450.,d=-.88,t=62.6):
    e=(P0[0]-D*math.sin(d),1290.,P0[1]-D*math.cos(d)); M=[dict(id=132,anim=7,time=t,pose=14,pos=(P0[0],1000.,P0[1]),yaw=(d+rel)%(2*math.pi))]; s,m=compose('cave',1,M,e); r=fast(s,e,at_of(e,d+x,-.35),m); return r.clr[0],r.ctr[:3] if 0 else r.clr[0]
for rel in (3.1,4.7): print(rel,[(round(x,2),off(rel,x)[0]) for x in np.arange(0,.6,.04)])
def two(gap,r1,r2,D=450.,d=-.88):
    e=(P0[0]-D*math.sin(d),1290.,P0[1]-D*math.cos(d)); M=[]
    for k,(dd,rr,D_) in enumerate(((0,r1,D),(gap,r2,D+15))): M.append(dict(id=132,anim=7,time=62.6,pose=14,pos=(e[0]+D_*math.sin(d+dd),1000.,e[2]+D_*math.cos(d+dd)),yaw=(d+rr)%(2*math.pi)))
    s,m=compose('cave',1,M,e); r=fast(s,e,at_of(e,d,-.35),m); return r.clr[0],r.clr[1],r.tot[1]
for a,b in ((3.1,3.1),(3.1,4.7),(4.7,4.7),(4.7,1.6)): print(a,b,[(round(g,2),two(g,a,b)) for g in np.arange(.14,.32,.02)])
