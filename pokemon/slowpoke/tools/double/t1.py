from lib import *
E2=(5479.7,19.6,-1544.5); G=1.24; V=50.
wrap=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def cur(e,E): g=[e.rf(0x80382C1C+4*i) for i in range(3)]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
def cv(e): return [e.rf(0x80382CA0+4*i) for i in range(3)]
def solve(e,s,T,high=False):
    E=s['E']; c=cv(e); dx,dy,dz=[T[i]-s['W'][i]-E[i] for i in range(3)]; tf=math.hypot(dx,dz)/42
    for _ in range(8):
        hx,hz=dx-c[0]*tf,dz-c[2]*tf; yy=dy-c[1]*tf; d=math.hypot(hx,hz); q=G*d*d/(2*V*V); disc=d*d-4*q*(q+yy)
        if disc<0: return math.atan2(hx,hz),None,d
        p=math.atan((d+(1 if high else -1)*math.sqrt(disc))/(2*q)); tf=d/(V*math.cos(p))
    return math.atan2(hx,hz),p,d
if __name__=='__main__':
    tag=sys.argv[1]; mt=float(sys.argv[2]); T=(float(sys.argv[3]),0,float(sys.argv[4])); e=Biz(tag,secs=112); e.step(); e.load('/srv/bz/w/r1N_2800.State'); e.c={}; e.log=[]; x=y=0.; thr=None; t0=time.time(); lk=None; n=0; hold=0; it=0
    while time.time()-t0<96:
        s=st(e); m=s['k']+s['p']; b=''; 
        if thr is None and m>mt-.06:
            w=solve(e,s,T); cy,cp=cur(e,s['E'])
            if w[1] is None: ey,ep=wrap(w[0]-cy),.75-cp
            else: ey,ep=wrap(w[0]-cy),w[1]-cp
            wx=max(-60,min(60,-ey*110)); wy=max(-60,min(60,ep*110)); wx+=math.copysign(12,wx) if abs(ey)>.01 else 0; wy+=math.copysign(8,wy) if abs(ep)>.01 else 0
            x+=max(-6,min(6,wx-x)); y+=max(-6,min(6,wy-y))
            if n%60==0: print('aim',round(m,3),'d',round(w[2]),'want',w[1] and round(w[1],2),'err',round(ey,3),round(ep,3),'cv',[round(v,1) for v in cv(e)],flush=True)
            if m>=mt and w[1] is not None and abs(ey)<.015 and abs(ep)<.015: thr=n; hold=3; e.shot('/srv/bz/w/%s_throw.png'%tag); print('throw',n,s['T'],round(m,3))
        else: x-=max(-6,min(6,x)); y-=max(-6,min(6,y))
        if hold: b='A'; hold-=1
        e.step(b,int(round(x)) if abs(x)>=7 else 0,int(round(y)) if abs(y)>=7 else 0); n+=1
        if thr is not None and (n-thr)%4==0:
            q=[p for p in pokes(e,(79,80)) ]; q=[p for p in q if p['P'][0]+s['W'][0]>5000 and p['P'][2]+s['W'][2]>-3000]
            if q:
                p=q[0]; k=(p['ud'][32]); 
                if k!=lk: lk=k; print('S2',n,s['T'],'m',round(m,3),hex(k),p['id'],[round(p['P'][i]+s['W'][i]) for i in range(3)],round(p['Y'],2),round(p['t'],1),flush=True)
            I=items(e)
            if I and n-thr in(8,40,60,80,100,120,140,160,200,240): print('  item',n-thr,[[round(i[1][j]+s['W'][j]) for j in range(3)] for i in I],flush=True)
        if m>2.97: break
    print('end',n,m,time.time()-t0); pickle.dump(list(e.log),open('/srv/bz/s/%s.log'%tag,'wb')); e.close()
