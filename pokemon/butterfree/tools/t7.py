from solve2 import *
w=int(sys.argv[1]); tstep=int(sys.argv[2]); dp=float(sys.argv[3]); r=Thr('p%d'%w,112); r.load('/srv/bz/w/R43D_5_0.State'); s0=r.steps()
r.step('C_Right')
while r.steps()-s0<tstep-28: r.step()
src='/srv/bz/w/U%d.State'%w; r.step(); r.step(); r.save(src); y=r.view()[0]; print('base yaw %.3f'%y,r.steps()-s0,flush=True)
h=solve(r,'l%d'%w,src,s0,30,dp,22,tstep,secs=80)
if h: trial(r,src,s0,h[0],h[1],22,tstep,watch=h[2]+4); r.save('/srv/bz/w/L1_%d.State'%w); print(w,'saved step',r.steps()-s0,cart(r.e)[0],h)
r.e.close()
