from ph import *
# sh.py tag state kr kz [(kA,yaw,pit),...]
tag,st,kr,kz=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); d=D('sh'+tag,st,secs=100); R=[]
def cam(): q=np.array(d.c['at'])-d.E; return math.atan2(q[0],q[2]),math.atan2(q[1],math.hypot(q[0],q[2]))
hist=eval(sys.argv[5])
for (kA,yw,pt) in hist:
    d.load(st)
    while d.k<kz: d.steer(yw,pt,'R' if d.k<kr else '',mx=60)
    a0=d.aim+cam(); d.sx=d.sy=0
    while d.k<kA:
        if d.k<kz+12: d.step('Z',0,0)
        else:
            ex=-(((yw-cam()[0]+math.pi)%(2*math.pi))-math.pi); ey=pt-cam()[1]
            x=max(-70,min(70,ex/.0003125)); y=max(-70,min(70,ey/.0001875)); d.step('Z',int(x) if abs(x)>=7 else 0,int(y) if abs(y)>=7 else 0)
    a1=cam(); 
    d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    b=d.e.rd(0x800B0598,0x3a0) if hasattr(d.e,'rd') else None
    R.append(bytes(b)); s=struct.unpack('>6f',bytes(b)[8:32]); print(kA,'aim %.3f %.3f cam %.3f %.3f -> %.3f %.3f'%(*a0,*a1),'photo %.3f %.3f'%(math.atan2(s[3]-s[0],s[5]-s[2]),math.asin((s[4]-s[1])/20)),[round(v,1) for v in s[:3]],'p%.3f'%(d.c['blk']+d.c['p']),flush=True)
    d.e.shot(W_+'sh%s%d.png'%(tag,kA))
d.e.close(); pickle.dump(R,open('sh_%s.p'%tag,'wb'))
if len(sys.argv)<7:
  for h,o in zip(hist,prun(R,n=2)): print(h,o['score'],o['same'],o['clr'][:5],o['tot'][:5])
