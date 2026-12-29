from drv import *
st=sys.argv[1]; kk=int(sys.argv[2]); d=D('t12c'+st+sys.argv[2],st,secs=100)
while d.k<kk: d.steer(2.3,.2,'R',mx=60,gain=300)
print(d.info()); 
for pp in np.arange(0,.66,.05):
    s='%.2f '%pp
    for yy in np.arange(2.0,2.46,.04):
        v=d.vel(1700*np.array([math.sin(yy)*math.cos(pp),math.sin(pp),math.cos(yy)*math.cos(pp)])); q=simthrow(d.E+.5*v,v,1,400)[-1]; s+=' %5d,%-4d'%(q[0],q[2])+('*' if 2090<q[0]<2290 and 30<q[2]<130 else ' ')
    print(s)
d.e.close()
