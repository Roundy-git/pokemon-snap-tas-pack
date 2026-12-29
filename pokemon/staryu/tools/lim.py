from final3 import *
def f(a):
    st_,E,ph,dd,t3,yo=a; ms=[]
    for k in (1,2):
        az=ph+(k-1)*math.pi/9; x=E[0]+500*math.sin(az); z=E[2]+500*math.cos(az); ms.append((x,gnd(x,z)[1]-50,z,az+math.pi+yo,0,50))
    q=st_[2]; Q=pickle.loads(QQ); dx,dz=q[0]-Q[0],q[2]-Q[2]; d=math.hypot(dx,dz); x=Q[0]+dx/d*dd; z=Q[2]+dz/d*dd; ms.append((x,gnd(x,z)[1]+100,z,q[3],0,t3)); b=max((best(E,ms,120,rng=np.random.default_rng(s),main=2) for s in (1,2)),key=lambda q:q[0]); return b[0],b[3][2][:,3].tolist(),math.hypot(x-E[0],z-E[2])
G=pickle.load(open('G_P3c1_0.0814.p','rb')); g=G[1]; sp=getspot(5,.0814,0); lat=.265; Q=np.array(g[13])-np.array((sp[3]-sp[4])*(1-lat)); QQ=pickle.dumps(Q)
if __name__=='__main__':
    q=g[14][2]; print('true d3',math.hypot(q[0]-Q[0],q[2]-Q[2]),'az3 %.2f'%(math.atan2(q[0]-Q[0],q[2]-Q[2])%6.283),'E',[round(v) for v in g[13]],'main t',q[5])
    J_=[(ph,dd,t3) for ph in (4.2,4.35,4.5,4.65,4.8) for dd in (500,530,560) for t3 in (90,)]
    with mp.Pool(4) as p:
        for a,r in zip(J_,p.map(f,[(g[14],g[13],*a,0.) for a in J_])): print(a,round(r[0]),r[1],round(r[2]))
        for yo in (-.8,-.4,.4,.8): print('yaw off',yo,round(p.map(f,[(g[14],g[13],4.5,530,90,yo)])[0][0]))
        for t3 in (75,82,2,10): print('t3',t3,round(p.map(f,[(g[14],g[13],4.5,530,t3,0)])[0][0]))
