from pa import *; import time
PL.sp_score.restype=F
t=time.time(); print('sprites',PL.sp_build(),round(time.time()-t,1))
R=sum([pickle.load(open(f,'rb')) for f in ('pa_last.p','pa_x1.p')],[])
def cmpf(ey,ms):
    oy,op,om,o=F(),F(),I(),(I*10)(); v=PL.sp_score(ey,3,ms,C.byref(oy),C.byref(op),C.byref(om)); w=PL.pe_eval(ey,oy,op,3,ms,o); return v,w,oy.value,op.value,om.value
for r in R[:14]:
    s=Ps.from_buffer_copy(r[3]); E=EE(*r[4]); e=E[s.e]; ey=(F*3)(e[0],100+s.b,e[2]); q=cmpf(ey,s.m); print(round(r[0]),[round(x,2) for x in q],round(s.yaw,2),round(s.pit,2),[(m.a,m.t) for m in s.m[:3]])
t=time.time(); [PL.sp_score(ey,3,s.m,None,None,None) for _ in range(3000)]; print((time.time()-t)/3000*1e6,'us')
