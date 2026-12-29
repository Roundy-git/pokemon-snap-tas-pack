import r1; from f2 import *
import io,contextlib,time,zb
# random real throws. tag state Tp Tph aimyaw aimpitch secs  T,sT yaw,syaw pitch,spitch
if __name__=='__main__': tag,S=sys.argv[1:3]; Tp,Tph,ay,ap,SEC=map(float,sys.argv[3:8]); D=[tuple(map(float,x.split(','))) for x in sys.argv[8:11]]
def bestaim(r,A,it=3000):
    E=np.array(struct.unpack('>3f',r[8:20]))-[1000,0,6000]; R=zb.RAIL[:,1:]; q=np.zeros(11); q[:3]=[A[0][k][0] for k in('HL','HR','LOW')]; q[3]=np.interp(E[2],R[:,2],np.arange(len(R))); q[4]=E[1]-np.interp(E[2],R[:,2],R[:,1]); q[7]=int(A[2])//2; q[8:]=[A[0][k][2] for k in('HL','HR','LOW')]
    rng=np.random.default_rng(1); b=(-1e9,)
    for y in np.arange(0,.3,.03):
        for p in np.arange(.38,.6,.03):
            q[5:7]=y,p; v,x,w=zb.score(2,q)
            if v>b[0]: b=(v,x,y,p)
    for i in range(it//10):
        s=.03*10**(-1.5*rng.random()); y,p=b[2]+rng.normal()*s,b[3]+rng.normal()*s; q[5:7]=y,p; v,x,w=zb.score(2,q)
        if v>b[0]: b=(v,x,y,p)
    return [round(float(x),3) for x in b],q
if __name__=='__main__':
    t0=time.time(); e=start('w2'+tag,S); rng=np.random.default_rng(sum(map(ord,tag))*7); rs=[]; e.zub=lambda:{}
    zb.L.setlim(0,len(zb.RAIL)-1)
    while time.time()-t0<SEC:
        t,y,p=[c+s*rng.uniform(-1,1) for c,s in D]; t=round(t); b=io.StringIO(); TR.clear()
        with contextlib.redirect_stdout(b): r,last=run(e,S,Tp,t,y,p,Tph,ay,ap)
        th=[l for l in b.getvalue().split('\n') if l.startswith('throw')][0].split(); 
        try: A=ages(r)
        except KeyError: print('no low'); continue
        if len(A[0])<3: print(t,'missing',list(A[0])); continue
        B,q=bestaim(r,A); rs.append((B,(Tp,t,y,p,Tph,ay,ap),A,r,list(e.log),th))
        print(round(B[0]),B[1],'aim',B[2:],'thr',th[2],th[6],th[8],'z',round(struct.unpack('>3f',r[8:20])[2]-6000),'dips',[A[0][k][2] for k in ('HL','HR','LOW')],'low',A[0]['LOW'][0],'ph',A[2]/2,round(time.time()-t0),flush=True)
        pickle.dump(rs,open('w2_%s.p'%tag,'wb'))
    e.close()
