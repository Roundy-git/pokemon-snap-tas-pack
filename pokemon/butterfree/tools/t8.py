from solve2 import *
w,src,t2,px,dp,out=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
r=Thr('l%d'%w,112); s0=2230; r.load(src); print(w,'at',r.steps()-s0,{k:(round(a['q'],3),a['hov'],a['c'],round(a['y'])) for k,a in r.abc().items()},flush=True)
na=max(6,t2-(r.steps()-s0)-4)
h=solve(r,'l%d'%w,src,s0,px,dp,na,t2,cross=(4,22),secs=82)
if h: trial(r,src,s0,h[0],h[1],na,t2,watch=h[2]+6); r.save(out); print(w,'saved step',r.steps()-s0,cart(r.e)[0],h,{k:(round(a['q'],3),a['hov'],a['c'],round(a['y'])) for k,a in r.abc().items()})
r.e.close()
