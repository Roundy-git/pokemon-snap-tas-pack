# ap.py tag state x z : lure Sb so it rests at (x,z); corrects the throw from where the shrew really stops
from st import *
sys.path.insert(0,'/tmp/w'); from sh1 import ground
tag,st,X,Z=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); T0=time.time(); e=Biz('ap'+tag,secs=95); r=RT(e,st); r.last=0; e.log=[]; t1=T(e)
def sb(): 
    q=[p for p in r.L[-1][3] if p[1].endswith('9bd8')]; return q[0][2] if q else None
def g1(): return [p for p in r.L[-1][3] if p[1].endswith('d068')][0][2]
AX,AZ=X,Z; WT=int(sys.argv[5]); E=ang(e)[2]; d=math.hypot(AX-E[0],AZ-E[2]); D=((AX-E[0])/d,(AZ-E[2])/d); W=[AX-100*D[0],0,AZ-100*D[1]]
settle(r); face(r,(AX,100,AZ)); r.st(); e.save('/srv/bz/w/AT%s.State'%tag); B=(list(e.log),list(r.L),r.last); b=None
for k in range(4):
    if time.time()-T0>62: break
    if k: e.load('/srv/bz/w/AT%s.State'%tag); e.log=list(B[0]); r.L=list(B[1]); r.last=B[2]
    W[1]=ground(W[0],W[2])[0]-20; r.am=A2(); th=r.fire(W,btn='A',tmax=T(e)+90,tol=.006); hold(r,th+int(d/25)+WT); s=[p[2] for p in r.L[-1][3] if p[1].endswith('5eb0')][0]; sB=sb(); it=[(round(q[0]),round(q[2])) for q in r.L[-1][4]]
    er=min([math.hypot(q[0]-AX,q[1]-AZ) for q in it] or [999]); e.save('/srv/bz/w/A%s_%d.State'%(tag,k)); print('plan',tag,k,'th',th-t1,r.th[-1][2:4],'apple',it,'Sa',[round(q) for q in s],'Sb',[round(q) for q in sB],'G1',[round(q) for q in g1()],'err %.0f'%er,'m %.3f t %d'%(cart(e)[1],r.t()-t1),flush=True)
    if b is None or er<b: b=er; e.save('/srv/bz/w/A%s.State'%tag); pickle.dump(list(e.log),open('/srv/bz/j/A%s.p'%tag,'wb'))
    if er<12: break
    c=min(it,key=lambda q:math.hypot(q[0]-AX,q[1]-AZ)) if it else (AX,AZ); W[0]-=.8*(c[0]-AX); W[2]-=.8*(c[1]-AZ)
e.close()
