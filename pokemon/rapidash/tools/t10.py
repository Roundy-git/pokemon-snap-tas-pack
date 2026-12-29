from drv import *
kf,yw,rr=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; d=D('t10'+sys.argv[4],'S0',secs=100); r='R' if rr=='R' else ''
while d.k<kf:
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    else: d.steer(yw,.5,r,mx=72,gain=400)
print(d.info()); d.save('L'+sys.argv[4]); res=[]
for yy in np.arange(yw-.5,yw+.6,.05):
    for pp in np.arange(.2,1.3,.05):
        S=d.vel(1700*np.array([math.sin(yy)*math.cos(pp),math.sin(pp),math.cos(yy)*math.cos(pp)])); T=simthrow(d.E+.5*S,S,1,400); C=d.contacts(T); e=T[-1]
        if C: res.append((round(yy,2),round(pp,2),int(C[0][0]),C[0][1].astype(int).tolist(),e[:3].astype(int).tolist(),len(T)+d.k,len(C)))
g=[x for x in res if 1950<x[4][0]<2350 and 0<x[4][2]<500]
print(len(res),len(g)); [print(x) for x in g[:25]]
print('far',sorted(res,key=lambda x:-x[4][0])[:5]); d.e.close()
