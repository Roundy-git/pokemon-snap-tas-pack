import sys; sys.argv=['x','.3']
exec(open('sn4.py').read().split("if __name__")[0])
for m0 in (.27118,.28213,.29315,.29331,.31552,.31652):
  a,J,n=spot(m0,1.0,'f'); O=[]
  for v in ('f','r'):
    if v=='r': a,J,n=spot(m0,1.0,'r')
    for yaw in (-.6,-.3,0,.3,.6):
        for pt in (-.2,0,.2,.4,.6):
            c=cpy(a); c.pitch=pt; c.yaw=yaw; co.step(c,0,0,0); o=(C.c_float*(5*2000))(); k=VL.rests(co.c,C.byref(c),o); H=np.array(o[:5*k]).reshape(-1,5)
            if k:
                d=np.hypot(H[:,2]-2661,H[:,3]-602); g=d<585; O.append((int(g.sum()),v,yaw,pt,k,int(d.min()),[round(x) for x in H[d.argmin()]]))
  print(m0,'jump %.0f'%J,'vel',[round(x) for x in c.vel],sorted(O,key=lambda q:-q[0])[:3],'closest',min(q[5] for q in O) if O else None,flush=True)
