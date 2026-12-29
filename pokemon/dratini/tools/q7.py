from ctl import *
k=int(sys.argv[1]); st0,y0,p0=eval(sys.argv[2])[k]; TTS,DY,DP=eval(sys.argv[3])
e=Biz('p%d'%k); t0=time.time()
for _ in range(10): e.step()
def Yv(ob): return round(math.degrees(e.rf(e.w(e.w(ob+0x48)+0x4c)+0x20))%360,1)
e.load('/srv/bz/w/c_%s.State'%st0); e.step()
drive(e,[(3046,'A'),(3056,'C_Right')],3124,lambda T: None if T<3080 else y0,lambda T: None if T<3080 else p0); sv='/srv/bz/w/q7_%d.State'%k; e.save(sv); R=[]
import itertools
for TT,dy,dp in itertools.product(TTS,DY,DP):
    if time.time()-t0>105: break
    e.load(sv); drive(e,[(TT,'A')],TT+4,lambda T:y0+dy,lambda T:p0+dp); v=view(st(e))
    while e.w(0x80040CF4)<3222: e.step()
    a=e.rf(OB+0x4c); e.step();e.step(); r=e.rf(OB+0x4c)-a; S=full(e); th=[d for d in S['dr'] if abs(d[2][0]+5568.9)>1]
    x=(st0,TT,round(v[0],3),round(v[1],3),'M',[round(z) for z in th[0][2]] if th else None,'t0 %.1f'%(S['T']-th[0][1]/.5) if th else '', 'fixed rate %.2f yaw %.0f'%(r,Yv(OB)),'thrown yaw %.0f'%Yv(th[0][0]) if th else '','p%.4f'%S['p']); R.append(x); print(*x,flush=True)
e.close()
