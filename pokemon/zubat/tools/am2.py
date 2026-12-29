import r1; from w2 import *
import io,contextlib
# exact best throw, several aims. tag file dips idx aims
tag,f,hl,lw,off=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),0
x=[x for x in sorted(pickle.load(open(f,'rb')),key=lambda x:-x[0][1]) if abs(x[2][0]['HL'][2]-hl)<1 and abs(x[2][0]['LOW'][2]-lw)<1][0]; a=x[1]; print('throw',a)
AIM=[tuple(map(float,q.split(","))) for q in sys.argv[6:]]
e=start('am'+tag,'V6_3_32_6'); rs=[]
for ay,ap in AIM:
    b=io.StringIO(); TR.clear()
    with contextlib.redirect_stdout(b): r,last=run(e,'V6_3_32_6',a[0],a[1],a[2],a[3],4036,ay,ap)
    E=struct.unpack('>6f',r[8:32]); rs.append((r,(ay,ap),ang(E),ages(r)[0],list(e.log)))
e.close(); from oracle import prun
for x,o in zip(rs,prun([x[0] for x in rs],n=1)): print(o['score'],o['same'],'aim',x[1],'got',[round(v,4) for v in x[2]],{k:v[2] for k,v in x[3].items()},o['clr'][:3])
pickle.dump((a,rs),open('am_%s.p'%tag,'wb'))
