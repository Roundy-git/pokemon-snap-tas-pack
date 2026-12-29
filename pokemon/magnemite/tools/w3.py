from k3 import *
import time
# from saved state, sweep second waypoint (wy2,T2) then yp ; report score at given steps & distances
w,W3=int(sys.argv[1]),int(sys.argv[2]); base=sys.argv[3]; t0=int(base.split('_')[-1]); jobs=eval(sys.argv[4]); ns=eval(sys.argv[5]); mg.terrain(False); c=Run('w3%d'%w,base); e=c.e; L0=list(c.log); xy=(c.x,c.y); T0=time.time()
for wy,T,yp,pp in jobs[w::W3]:
    if time.time()-T0>85: print('time'); break
    e.load(S+base+'.State'); c.log=list(L0); c.x,c.y=xy; M=[]; res=[]
    for n in range(t0+1,max(ns)+1):
        c.trk(wy if n<=T else yp,pp,mx=60,dead=.012); s=st(e); r=raw(e); d=[math.dist((s['eye'][0],0,s['eye'][2]),getpos(e,r[i])) for i in(1,3)]; M.append((n,round(d[0],2),round(d[1],1)))
        if n in ns:
            R=[row(e,r[i]) for i in(1,2,3)]
            if R[0][2]!='run': res.append((n,'FLED')); break
            MM=[('hit',.7,*R[0][0],R[0][1]),('hit',.7,*R[1][0],R[1][1]),('pulse',R[2][3],*R[2][0],R[2][1])]; b=best(s['eye'],MM); res.append((n,b[0],round(float(b[1]),2),round(float(b[2]),2),M[-1][1]))
    print((wy,T,yp),'min lead',min((m[1],m[0]) for m in M),'M3',min((m[2],m[0]) for m in M if m[0]<130),'c',round(s['c'],3),'vy',round(s['yaw'],2),res,flush=True)
e.close()
