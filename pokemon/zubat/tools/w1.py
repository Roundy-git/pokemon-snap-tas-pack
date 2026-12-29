import r1; from f2 import *
# throws grid: tag state Tp aimyaw aimpitch Tph  then T,yaw,pitch ...
tag,S=sys.argv[1:3]; Tp,ay,ap,Tph=map(float,sys.argv[3:7]); e=start('w1'+tag,S); rs=[]
import io,contextlib
for a in sys.argv[7:]:
    t,y,p=map(float,a.split(',')); b=io.StringIO(); TR.clear()
    with contextlib.redirect_stdout(b): r,last=run(e,S,Tp,t,y,p,Tph,ay,ap)
    th=[l for l in b.getvalue().split('\n') if l.startswith('throw')][0]; A=ages(r); rs.append((a,th,A,r,list(e.log),list(TR),last,(Tp,t,y,p,Tph,ay,ap)))
    print(a,th[6:52],'dips',[A[0].get(k,(0,0,0))[2] for k in ('HL','HR','LOW')],A[2],A[0].get('LOW'),flush=True)
e.close(); pickle.dump(rs,open('w1_%s.p'%tag,'wb')); from oracle import prun
for r,o in zip(rs,prun([x[3] for x in rs],n=1)): print('SCORE',r[0],o['score'],o['same'],o['clr'][:4],struct.unpack('>I',r[3][0x20:0x24])[0]>>19)
